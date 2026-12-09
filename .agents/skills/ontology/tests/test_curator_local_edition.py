"""Project-local Curator edition curator-ontology-1.0.0-aether.1: pin, semantics, one-time migration, recovery.

Fixtures are disposable projects built from this installation's recipe and sources. Grants carry
synthetic fixture receipts, as in test_curator_integration.py; they are never production evidence.
"""
from support import *
import tempfile
import unittest
from unittest import mock
from ontology_core import OntologyError, decode_json, CONTEXT_PATH
from ontology_integration import (EDITION, LOCAL_EDITION, EDITIONS, GRAPH, BINDINGS, COMPETENCY, TARGETS,
                                  resources, source_paths, check_proposal, _migrated, _owned)
from ontology_publication import integration_preview, integration_publish, integration_recover, publish as ordinary_publish
from ontology_explorer_snapshot import open_store
from check_ontology import run_checks

CONTEXT = fixture_context()
INSTALL = CONTEXT['root']
LOCAL_ROOT = EDITIONS[LOCAL_EDITION]['root']
AVAILABLE = CONTEXT['layout'] == 'installed' and (INSTALL / LOCAL_ROOT / 'manifest.json').is_file()
LEGACY_OP = 'ONTOP-legacy-curator-targets'
SETUP_OP = 'project-setup-' + '0' * 32
SETUP_CONTRACT = 'governance-starter-fixture'


def local_fixture(path):
    root = make_project(path)
    shutil.copytree(INSTALL / LOCAL_ROOT, root / LOCAL_ROOT)
    for name in source_paths(resources(INSTALL, LOCAL_EDITION)):
        if name in ('SOUL.md', 'AGENTS.md', 'ROLE.md'):
            continue
        target = root / name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(INSTALL / name, target)
    cfg = read_json(root / 'curator.yaml')
    cfg['project'].update(id='example', coordination_root=str(root))
    write_json(root / 'curator.yaml', cfg)
    bind_director(root)
    return root


def write_recipe(root, **changes):
    """Replace recipe files in a fixture and rewrite its manifest; return the new manifest digest."""
    folder = root / LOCAL_ROOT
    for name, value in changes.items():
        (folder / name).write_bytes(value if isinstance(value, bytes) else canonical_bytes(value))
    manifest = read_json(folder / 'manifest.json')
    manifest['files'] = {name: sha256(folder / name) for name in sorted(manifest['files'])}
    raw = canonical_bytes(manifest)
    (folder / 'manifest.json').write_bytes(raw)
    return sha256(raw)


def migrating_fixture(path):
    """Existing reserved targets owned by no integration receipt, with exact owner evidence."""
    root = local_fixture(path)
    cfg = read_json(root / 'ontology.yaml')
    cfg['project_files'].append(GRAPH)
    cfg['binding_files'].append(BINDINGS)
    cfg['competency_files'].append(COMPETENCY)
    write_json(root / 'ontology.yaml', cfg)
    for relative in (GRAPH, BINDINGS):
        (root / relative).parent.mkdir(parents=True, exist_ok=True)
        write_json(root / relative, {'@context': CONTEXT_PATH, '@graph': []})
    write_json(root / COMPETENCY, {'schema_version': 1, 'questions': []})
    legacy = record('curator-legacy-process')
    legacy_binding = record('curator-binding-legacy', kind='binding', type_name='SourceBinding',
                            entity=project_id('curator-legacy-process'), binding_type='artifact')
    changes = []
    for relative, items in ((GRAPH, [legacy]), (BINDINGS, [legacy_binding])):
        content = canonical_bytes({'@context': CONTEXT_PATH, '@graph': items}).decode()
        changes.append({'path': relative, 'expected_sha256': sha256(root / relative), 'content': content, 'sha256': sha256(content.encode())})
    prop = {'schema_version': 1, 'operation_id': LEGACY_OP, 'operation': 'publish',
            'reason': 'Fixture: ordinary edits to the depot-edition targets.', 'changes': changes}
    g = grant(root, prop)
    assert ordinary_publish(root, prop, g, expected_preview_sha256=g['preview_sha256'])['status'] == 'complete'
    digest = sha256(root / COMPETENCY)
    write_json(root / 'control_records/project-setup.json', {
        'schema_version': 1, 'setup_contract': SETUP_CONTRACT, 'operation_id': SETUP_OP, 'status': 'completed',
        'completed_stages': ['assets', 'registration', 'verification'], 'project_root': str(root), 'identity': {'project_id': 'example'},
        'curator_integration': {'edition': EDITION, 'mode': 'setup-generated', 'status': 'completed', 'files': {COMPETENCY: digest}},
        'owned_files': {COMPETENCY: digest}, 'generated_files': {COMPETENCY: {'sha256': digest}}})
    migration = decode_json((root / LOCAL_ROOT / 'migration.json').read_bytes())
    migration['ownership'] = [
        {'path': GRAPH, 'sha256': sha256(root / GRAPH), 'evidence': {'kind': 'ontology-publication', 'operation_id': LEGACY_OP}},
        {'path': BINDINGS, 'sha256': sha256(root / BINDINGS), 'evidence': {'kind': 'ontology-publication', 'operation_id': LEGACY_OP}},
        {'path': COMPETENCY, 'sha256': digest,
         'evidence': {'kind': 'project-setup', 'setup_contract': SETUP_CONTRACT, 'operation_id': SETUP_OP}}]
    return root, write_recipe(root, **{'migration.json': migration})


def selection(operation_id, **extra):
    return {'schema_version': 1, 'operation_id': operation_id, 'reason': 'Integrate the project-local Curator edition.',
            'edition': LOCAL_EDITION, **extra}


def integration_grant(root, pre):
    now = datetime.now(timezone.utc)
    prop = pre['proposal']
    cfg = read_json(root / 'ontology.yaml')
    actor = cfg['publication']['binding']['actor_id']
    return {'schema_version': 1, 'grant_id': 'ONTIGRANT-fixture', 'operation': 'integrate-curator', 'project_id': cfg['project']['id'],
            'actor_id': actor, 'actor_kind': 'director',
            'native_receipt': {'tool': 'collaboration.list_agents', 'result': {'agents': [{'agent_name': actor, 'agent_status': 'running'}]}},
            'observed_at': now.isoformat(), 'expires_at': (now + timedelta(minutes=5)).isoformat(), 'task': None,
            'payload_sha256': pre['payload_sha256'], 'preview_sha256': pre['preview_sha256'],
            'config_sha256': next(c['expected_sha256'] for c in prop['changes'] if c['path'] == 'ontology.yaml'),
            'scope': list(TARGETS), 'reviewed_records': [{k: c[k] for k in ('path', 'expected_sha256', 'sha256')} for c in prop['changes']],
            'resources': prop['resources'], 'sources': prop['sources'], 'helpers': pre['before']['helpers']}


def publish_local(root, operation_id, fault=None):
    pre = integration_preview(root, selection(operation_id))
    g = integration_grant(root, pre)
    return pre, g, integration_publish(root, pre['proposal'], g, expected_preview_sha256=pre['preview_sha256'], fail_at=fault)


def graph_records(root, relative):
    return read_json(root / relative)['@graph']


@unittest.skipUnless(AVAILABLE, 'The project-local Curator edition is installed only in its own project.')
class InstalledRecipeTests(unittest.TestCase):
    def test_installed_recipe_matches_the_code_pin(self):
        raw = (INSTALL / LOCAL_ROOT / 'manifest.json').read_bytes()
        self.assertEqual(sha256(raw), EDITIONS[LOCAL_EDITION]['manifest_sha256'])
        recipe = resources(INSTALL, LOCAL_EDITION)
        self.assertEqual(set(recipe), {'manifest.json', *EDITIONS[LOCAL_EDITION]['files']})
        migration = decode_json(recipe['migration.json'])
        self.assertEqual((migration['edition'], migration['from_edition']), (LOCAL_EDITION, EDITION))
        self.assertFalse(set(migration['retire_sources']) & set(source_paths(recipe)))
        functions = [f['id'] for f in decode_json(recipe['recipe.json'])['functions']]
        self.assertEqual(functions, ['validate', 'log-register', 'log-list', 'log-summary', 'log-query'])
        self.assertNotIn('curator-session.yaml', source_paths(recipe))


@unittest.skipUnless(AVAILABLE, 'The project-local Curator edition is installed only in its own project.')
class LocalEditionTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(dir='/private/tmp')
        self.addCleanup(self.temp.cleanup)
        self.base = Path(self.temp.name)

    def pin(self, digest):
        patcher = mock.patch.dict(EDITIONS[LOCAL_EDITION], {'manifest_sha256': digest})
        patcher.start()
        self.addCleanup(patcher.stop)

    def assert_code(self, code, function):
        with self.assertRaises(OntologyError) as error:
            function()
        self.assertEqual(error.exception.code, code, str(error.exception))

    def test_changed_recipe_is_refused(self):
        root = local_fixture(self.base / 'project')
        contract = root / LOCAL_ROOT / 'contract.md'
        contract.write_bytes(contract.read_bytes() + b'\n')
        self.assert_code('integration_recipe_changed', lambda: resources(root, LOCAL_EDITION))
        write_recipe(root)
        self.assert_code('integration_recipe', lambda: resources(root, LOCAL_EDITION))
        self.assert_code('integration_selection', lambda: integration_preview(root, selection('ONTOP-unknown-edition', edition='curator-ontology-9')))

    def test_retired_source_cannot_be_selected_again(self):
        root = local_fixture(self.base / 'project')
        migration = read_json(root / LOCAL_ROOT / 'migration.json')
        migration['retire_sources'] = sorted(migration['retire_sources'] + ['CURATOR.md'])
        self.pin(write_recipe(root, **{'migration.json': migration}))
        self.assert_code('integration_recipe', lambda: integration_preview(root, selection('ONTOP-retired-reselected')))

    def test_fresh_integration_semantics_and_config(self):
        root = local_fixture(self.base / 'project')
        cfg = read_json(root / 'ontology.yaml')
        retired = read_json(root / LOCAL_ROOT / 'migration.json')['retire_sources']
        cfg['source_allowlist'] += retired
        write_json(root / 'ontology.yaml', cfg)
        pre, _, receipt = publish_local(root, 'ONTOP-local-fresh')
        self.assertEqual((pre['proposal']['edition'], receipt['status'], receipt['edition']), (LOCAL_EDITION, 'complete', LOCAL_EDITION))
        self.assertTrue(all(key.startswith(LOCAL_ROOT + '/') for key in pre['proposal']['resources']))
        checks = run_checks(root)
        self.assertTrue(checks['valid'], [r for r in checks['competency']['results'] if not r['valid']])
        records = graph_records(root, GRAPH) + graph_records(root, BINDINGS)
        functions = sorted(r['@id'].split(':curator-function-')[1] for r in records if ':curator-function-' in r['@id'])
        self.assertEqual(functions, ['log-list', 'log-query', 'log-register', 'log-summary', 'validate'])
        cited = {s['path'] for r in records for s in r['sources']}
        self.assertFalse(cited & set(retired))
        role = read_json(root / LOCAL_ROOT / 'recipe.json')['owners']['curate']['role']
        self.assertTrue({'Roles/' + role + '/AGENTS.md', 'Roles/' + role + '/ROLE.md'} <= cited)
        questions = read_json(root / COMPETENCY)['questions']
        self.assertEqual(len(questions), 5)
        after = read_json(root / 'ontology.yaml')
        self.assertFalse(set(after['source_allowlist']) & set(retired))
        self.assertEqual({k: v for k, v in after.items() if k not in ('source_allowlist', 'project_files', 'binding_files', 'competency_files')},
                         {k: v for k, v in cfg.items() if k not in ('source_allowlist', 'project_files', 'binding_files', 'competency_files')})
        prior = {p: (p.read_bytes(), p.stat().st_mtime_ns) for p in root.rglob('*') if p.is_file()}
        run_checks(root)
        self.assertEqual(prior, {p: (p.read_bytes(), p.stat().st_mtime_ns) for p in prior})

    def test_edition_swap_is_refused(self):
        root = local_fixture(self.base / 'project')
        pre = integration_preview(root, selection('ONTOP-edition-swap'))
        swapped = copy.deepcopy(pre['proposal'])
        swapped['edition'] = EDITION
        with self.assertRaises(OntologyError):
            check_proposal(root, swapped)

    def test_one_time_migration_then_receipt_ownership(self):
        root, digest = migrating_fixture(self.base / 'project')
        self.pin(digest)
        before = {path: sha256(root / path) for path in TARGETS[:3]}
        for path, value in before.items():
            self.assertTrue(_owned(root, path, value, LOCAL_EDITION), path)
            self.assertFalse(_owned(root, path, value, EDITION), path)
        _, _, receipt = publish_local(root, 'ONTOP-local-migration')
        self.assertEqual(receipt['status'], 'complete')
        checks = run_checks(root)
        self.assertTrue(checks['valid'], [r for r in checks['competency']['results'] if not r['valid']])
        for path, value in before.items():
            self.assertFalse(_migrated(root, path, value, LOCAL_EDITION), path)
            self.assertTrue(_owned(root, path, sha256(root / path), LOCAL_EDITION), path)
        again = integration_preview(root, selection('ONTOP-local-after-receipt'))
        self.assertTrue(again['valid'])

    def test_migration_refuses_changed_or_unproven_targets(self):
        def third_state(root):
            value = read_json(root / GRAPH)
            (root / GRAPH).write_bytes(json.dumps(value, sort_keys=True).encode())
        def missing_receipt(root):
            (root / 'control_records/ontology/receipts' / (LEGACY_OP + '.json')).unlink()
        def setup_identity(root):
            value = read_json(root / 'control_records/project-setup.json')
            value['operation_id'] = 'project-setup-' + '1' * 32
            write_json(root / 'control_records/project-setup.json', value)
        def setup_root(root):
            value = read_json(root / 'control_records/project-setup.json')
            value['project_root'] = str(root.parent / 'another')
            write_json(root / 'control_records/project-setup.json', value)
        cases = {'third_state': (third_state, 'integration_unowned'), 'missing_receipt': (missing_receipt, 'integration_unowned'),
                 'setup_identity': (setup_identity, 'integration_unowned'), 'setup_root': (setup_root, 'integration_unowned')}
        for name, (change, code) in cases.items():
            with self.subTest(case=name):
                root, digest = migrating_fixture(self.base / name)
                with mock.patch.dict(EDITIONS[LOCAL_EDITION], {'manifest_sha256': digest}):
                    change(root)
                    snapshot = {p: p.read_bytes() for p in root.rglob('*') if p.is_file()}
                    self.assert_code(code, lambda: integration_preview(root, selection('ONTOP-local-refused')))
                    self.assertEqual(snapshot, {p: p.read_bytes() for p in root.rglob('*') if p.is_file()})

    def test_tampered_evidence_receipt_conflicts(self):
        root, digest = migrating_fixture(self.base / 'project')
        self.pin(digest)
        path = root / 'control_records/ontology/receipts' / (LEGACY_OP + '.json')
        value = read_json(path)
        value['intent_sha256'] = '0' * 64
        write_json(path, value)
        self.assert_code('receipt_conflict', lambda: integration_preview(root, selection('ONTOP-local-tampered')))

    def test_recovery_and_explorer_snapshot(self):
        # Both codes refuse the read. With the targets already configured, a mid-commit state cites
        # sources the not-yet-written ontology.yaml does not allow, and the reader's canonical check
        # runs before its journal check; this order does not depend on the edition.
        for fault, refused in (('after_commit:2', 'canonical_invalid'), ('receipt', 'knowledge_updating')):
            with self.subTest(fault=fault):
                root, digest = migrating_fixture(self.base / fault.replace(':', '-'))
                with mock.patch.dict(EDITIONS[LOCAL_EDITION], {'manifest_sha256': digest}):
                    pre, g, partial = publish_local(root, 'ONTOP-local-recovery', fault)
                    self.assertEqual(partial['status'], 'partial')
                    scripts = self.base / ('scripts-' + fault.replace(':', '-'))
                    scripts.mkdir()
                    for p in (PACKAGE / 'scripts').glob('ontology*.py'):
                        shutil.copyfile(p, scripts / p.name)
                    schema = CONTEXT['contracts'] / 'schema/explorer-v1.json'
                    store = open_store(root, schema_path=schema, scripts=scripts)
                    try:
                        with self.assertRaises(ValueError) as error:
                            with store.lease():
                                pass
                        self.assertEqual(getattr(error.exception, 'code', None), refused)
                        one = integration_recover(root, 'ONTOP-local-recovery', g)
                        two = integration_recover(root, 'ONTOP-local-recovery', g)
                        self.assertEqual(one, two)
                        self.assertEqual((one['status'], one['edition']), ('complete', LOCAL_EDITION))
                        with store.lease() as view:
                            self.assertTrue(any(':curator-function-validate' in r['@id'] for r in view.project.records))
                    finally:
                        if not store._readers:
                            store.close()



@unittest.skipUnless(AVAILABLE and standards_available(), 'Select the installed local edition and a certified standards runtime.')
class LocalEditionGuardTests(unittest.TestCase):
    def test_guarded_preview_publish_and_recovery(self):
        import importlib
        from guard_support import install_adapters, fixture_selection, preserve_imports
        preserve_imports(self)
        temporary = tempfile.TemporaryDirectory(dir='/private/tmp')
        self.addCleanup(temporary.cleanup)
        root = local_fixture(Path(temporary.name) / 'project')
        install_adapters(root)
        shutil.copytree(standards_environment(), root / '.venv-ontology-standards', symlinks=True,
                        ignore=shutil.ignore_patterns('__pycache__', '*.pyc'))
        for name in list(sys.modules):
            if name.startswith('ontology_'):
                del sys.modules[name]
        sys.path.insert(0, str(root / '.agents/skills/ontology/scripts'))
        fixture_selection(root)
        owner = importlib.import_module('ontology_publication')
        pre = owner.integration_preview(root, selection('ONTOP-guarded-local-curator'))
        g = integration_grant(root, pre)
        partial = owner.integration_publish(root, pre['proposal'], g, expected_preview_sha256=pre['preview_sha256'], fail_at='after_commit:4')
        self.assertEqual(partial['status'], 'partial')
        self.assertEqual(partial['ontology_guard']['semantic_status'], 'conformant')
        completed = owner.integration_recover(root, pre['proposal']['operation_id'], g)
        self.assertEqual((completed['status'], completed['edition']), ('complete', LOCAL_EDITION))
        self.assertTrue(completed['ontology_guard']['lock_rechecked'])
        before = {name: (root / name).read_bytes() for name in TARGETS}
        contract = json.loads((root / 'reference-assets/ONTOLOGY-depo/actions/contracts-v1.json').read_text())
        action = next(r for r in contract['actions'] if r['family'] == 'ontology' and r['operation'] == 'integration_preview')
        action['target_type'] = 'memory-owned-artifact'
        fixture_selection(root, contract=contract)
        error_class = importlib.import_module('ontology_core').OntologyError
        with self.assertRaises(error_class) as rejected:
            owner.integration_preview(root, selection('ONTOP-guard-negative-local'))
        self.assertEqual(rejected.exception.code, 'guard_violation')
        self.assertEqual(before, {name: (root / name).read_bytes() for name in TARGETS})

if __name__ == '__main__':
    unittest.main()
