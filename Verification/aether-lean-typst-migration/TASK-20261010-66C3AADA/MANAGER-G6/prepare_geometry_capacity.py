"""Prepare and measure the Geometry-sized selected Task policy in isolation."""

from datetime import datetime, timezone
from pathlib import Path
from types import SimpleNamespace
import json
import subprocess
import sys
import tempfile
import time


MANAGER = Path(__file__).resolve().parent
STAGE = MANAGER / 'task-capacity-geometry'
sys.path.insert(0, str(MANAGER / 'task-capacity-r1751'))
import guard_bundle
import prepare as prior
import verify_guards as guards
import verify_owners as owners
from prepare import ADAPTER, APP, CONTRACT, HELPER, INSTALLER, OTHER_POLICY, PLAN, POLICY, ROOT, SKILL, TASK, TEST, encoded, exact, profiles, profiles_digest, ref, replace_once, sha


OLD_STATE, OLD_INTENT = 9_500_000, 10_500_000
STATE, INTENT = 10_000_000, 11_000_000
CONFIG, ENGINE = guard_bundle.CONFIG, guard_bundle.ENGINE
prior.STAGE = guards.STAGE = owners.STAGE = guard_bundle.STAGE = STAGE
owners.NEW_STATE, owners.NEW_INTENT = STATE, INTENT
save = prior.save


def stage_sources(forecast_path=None, *, scope='Geometry', guard_candidate=None):
    forecast = ref(forecast_path or MANAGER / 'geometry-task-capacity-forecast-r1824.json')
    sizing = json.loads(exact(forecast))
    assert (sizing['candidate_state_bytes'], sizing['candidate_intent_bytes']) == (STATE, INTENT)
    old_policy = (ROOT / POLICY).read_bytes()
    policy = json.loads(old_policy)
    selected = policy['exceptions'][0]
    assert (selected['state_max_bytes'], selected['intent_max_bytes']) == (OLD_STATE, OLD_INTENT)
    selected.update(state_max_bytes=STATE, intent_max_bytes=INTENT)
    new_policy = encoded(policy)
    old_policy_sha, new_policy_sha = sha(old_policy), sha(new_policy)
    owners.OLD_POLICY_SHA = old_policy_sha

    old_helper = (ROOT / HELPER).read_text()
    new_helper = replace_once(old_helper, old_policy_sha, new_policy_sha).encode()
    old_helper_sha, new_helper_sha = sha(old_helper.encode()), sha(new_helper)
    constant = f'MIGRATION_CAPACITY_POLICY_SHA256 = "{old_policy_sha}"'
    bridge = replace_once(old_helper, constant, constant + f'\nMIGRATION_CAPACITY_SUCCESSOR_SHA256 = "{new_policy_sha}"')
    bridge = replace_once(bridge, '    if len(raw) > 16_384 or hashlib.sha256(raw).hexdigest() != expected:\n',
                          '    accepted = {expected}\n'
                          '    if task_id == "TASK-20261010-66C3AADA":\n'
                          '        accepted.add(MIGRATION_CAPACITY_SUCCESSOR_SHA256)\n'
                          '    if len(raw) > 16_384 or hashlib.sha256(raw).hexdigest() not in accepted:\n')
    old_adapter = (ROOT / ADAPTER).read_text()
    new_adapter = replace_once(replace_once(old_adapter, old_helper_sha, new_helper_sha), old_policy_sha, new_policy_sha)
    install = replace_once((ROOT / INSTALLER).read_text(), profiles_digest(profiles(old_adapter)), profiles_digest(profiles(new_adapter)))
    app = replace_once(replace_once((ROOT / APP).read_text(), old_helper_sha, new_helper_sha), old_policy_sha, new_policy_sha)
    doc = replace_once((ROOT / CONTRACT).read_text(), f'{OLD_STATE:,} canonical state bytes and {OLD_INTENT:,} intent bytes.',
                       f'{STATE:,} canonical state bytes and {INTENT:,} intent bytes.')
    test = (ROOT / TEST).read_text()
    assert test.count(str(OLD_STATE)) == test.count(str(OLD_INTENT)) == 2
    test = test.replace(str(OLD_STATE), str(STATE)).replace(str(OLD_INTENT), str(INTENT))
    changes = []
    for path, edition, raw in [(POLICY, 'final', new_policy), (HELPER, 'bridge', bridge.encode()), (HELPER, 'final', new_helper),
                               (ADAPTER, 'final', new_adapter.encode()), (INSTALLER, 'final', install.encode()),
                               (APP, 'final', app.encode()), (CONTRACT, 'final', doc.encode()), (TEST, 'final', test.encode())]:
        before = (ROOT / path).read_bytes()
        archive = STAGE / 'preimages' / path
        preimage = ref(archive) if archive.exists() else save('preimages/' + path, before)
        assert exact(preimage) == before
        if path.endswith('.py'):
            compile(raw, path, 'exec')
        diff = guard_bundle.render_diff(path, before, raw)
        changes.append({'target': path, 'edition': edition, 'preimage': preimage,
                        'candidate': save(edition + '/' + path, raw), 'diff': save(f'diffs/{len(changes):02}.diff', diff.encode())})
    support = [OTHER_POLICY, f'{SKILL}/scripts/orchestration_state.py', f'{SKILL}/scripts/native_observations.py',
               f'{SKILL}/tests/test_task_capacity_exception.py']
    for edition in ('bridge', 'final'):
        for path in support:
            save(edition + '/' + path, (ROOT / path).read_bytes())
    save('bridge/' + POLICY, old_policy)
    material = {
        'status': f'staged_selected_{scope}_capacity', 'forecast': forecast, 'changes': changes,
        'old_policy': old_policy_sha, 'successor_policy': new_policy_sha, 'final_helper': new_helper_sha,
        'limits': [STATE, INTENT], 'prior_limits': [OLD_STATE, OLD_INTENT],
        'unchanged_guard': ref(ENGINE), 'current_guard_configuration': ref(CONFIG),
        'current_collaboration_installation': ref('control_records/collaboration-installation.json'),
        'formal_consumer': ref('tools/physics/source_records.py'),
        'boundary': 'Staged only. Supported guarded bridge and final pin adoption and an ordinary Director collaboration renewal follow review of exact runtime evidence at a compatible stopped boundary.',
    }
    if guard_candidate is not None:
        exact(guard_candidate)
        material['refined_guard_candidate'] = guard_candidate
    candidate = save('source-candidate.json', encoded(material))
    print(json.dumps(candidate), flush=True)


def bind():
    source_ref = ref(STAGE / 'source-candidate.json')
    source = json.loads(exact(source_ref))
    for row in source['changes']:
        assert exact(row['preimage']) == (ROOT / row['target']).read_bytes()
        exact(row['candidate'])
    task_ref = ref(TASK)
    raw = exact(task_ref)
    current = json.loads(raw)
    assert current['status'] == 'open' and current['orchestration']['stage'] == 'active'
    assert current['orchestration']['generation'] == 6 and current['revision'] >= 1824
    saved = save('task-boundary.json', raw)
    manifest = save('candidate-manifest.json', encoded({**source, 'source_candidate': source_ref, 'task': task_ref,
                    'retained_task': saved, 'current_snapshot': saved, 'revision': current['revision'], 'plan': ref(PLAN),
                    'order': ['guarded bridge pin', 'selected policy', 'guarded final pin', 'reviewed companion pins', 'Director installation renewal']}))
    assert ref(TASK) == task_ref
    print(json.dumps(manifest), flush=True)


def test_readers():
    manifest = json.loads((STAGE / 'candidate-manifest.json').read_bytes())
    owners.OLD_POLICY_SHA = manifest['old_policy']
    target = 'G6-GEOMETRY-A'
    namespace.update(STAGE=STAGE, NEW_STATE=STATE, NEW_INTENT=INTENT, OLD_POLICY_SHA=manifest['old_policy'], TARGET=target)
    prior_task = json.loads(exact(manifest['retained_task']))
    prior_scope = prior_task['orchestration']['assignments'][target]['fit']['writes'][0]
    worker_snapshot = ref(f"{prior_scope}/round1/checkpoints/task-r{manifest['revision']}.json")
    assert exact(worker_snapshot) == exact(manifest['retained_task'])
    with tempfile.TemporaryDirectory(dir=STAGE, prefix='owner-fixture-') as temporary:
        fixture = Path(temporary).resolve()
        existing = owners.selected_tests(fixture)
        tested = owners.isolated_owners(fixture / 'current', {**manifest, 'retained_task': worker_snapshot},
                                         target=target, actor='/root/migration_manager_g6/geometry_a', prior_state=OLD_STATE)
    result = save('owner-tests.json', encoded({'manifest': ref(STAGE / 'candidate-manifest.json'), 'existing_tests': existing,
                  'actual_reader_checks': tested, 'exact_active_origin_admission': worker_snapshot,
                  'installed_changes': 0, 'canonical_changes': 0}))
    print(json.dumps(result), flush=True)


def stage_guard(scope='GEOMETRY'):
    manifest = json.loads((STAGE / 'candidate-manifest.json').read_bytes())
    tests = ref(STAGE / 'owner-tests.json')
    current = (ROOT / CONFIG).read_bytes()
    assert sha(current) == manifest['current_guard_configuration']['sha256']
    config = json.loads(current)
    selected = config['profiles']['guards']
    assert selected['enabled'] and ref(ENGINE) == manifest['unchanged_guard']
    old_adapters, old_boot = (json.loads(exact(selected[key])) for key in ('adapters', 'bootstrap'))
    assert old_boot['engine'] == ref(ENGINE)
    old_helper = (ROOT / HELPER).read_bytes()
    original_engine = manifest['unchanged_guard']
    new_engine = None
    if manifest.get('refined_guard_candidate'):
        refined = json.loads(exact(manifest['refined_guard_candidate']))
        assert refined['preimage'] == original_engine
        engine_row, = [row for row in refined['changes'] if row['target'] == ENGINE]
        assert engine_row['expected_sha256'] == original_engine['sha256']
        new_engine = engine_row['candidate']
    selected_engine = {'path': ENGINE, 'sha256': (new_engine or original_engine)['sha256']}
    verification = save('guard-verification-input.json', encoded({'actual_owner_tests': tests,
                        'manifest': ref(STAGE / 'candidate-manifest.json'), 'guard_engine': selected_engine}))
    bundles = {}
    helper_before, config_before = old_helper, current
    for name in ('bridge', 'final'):
        operation = f'ONTGUARD-AETHER-CAPACITY-{scope}-{name.upper()}-G6'
        rows = []

        def change(path, raw, before):
            candidate = save(f'guard-editions/{name}/{path}', raw)
            preimage = None if before is None else save(f'guard-preimages/{name}/{path}', before)
            rows.append({'path': path, 'expected_sha256': preimage['sha256'] if preimage else None,
                         'sha256': candidate['sha256'], 'candidate': candidate, 'preimage': preimage})
            return {'path': path, 'sha256': candidate['sha256']}

        helper = exact(next(row['candidate'] for row in manifest['changes'] if row['target'] == HELPER and row['edition'] == name))
        change(HELPER, helper, helper_before)
        if name == 'bridge' and new_engine is not None:
            assert change(ENGINE, exact(new_engine), exact(original_engine)) == selected_engine
        adapters = json.loads(encoded(old_adapters))
        adapter = [entry for family in adapters['families'].values() for entry in family if entry['path'] == HELPER]
        assert len(adapter) == 1 and adapter[0]['sha256'] == sha(old_helper)
        adapter[0]['sha256'] = sha(helper)
        adapter_ref = change(f'{guard_bundle.CONTROL}/{operation}-adapters.json', guard_bundle.config_bytes(adapters), None)
        bootstrap_ref = change(f'{guard_bundle.CONTROL}/{operation}-bootstrap.json', guard_bundle.config_bytes({
            **old_boot, 'operation_id': operation, 'adapters': adapter_ref, 'verification': verification,
            'engine': selected_engine}), None)
        next_config = json.loads(current)
        next_config['profiles']['guards'].update(adapters=adapter_ref, bootstrap=bootstrap_ref)
        config_bytes = guard_bundle.config_bytes(next_config)
        change(CONFIG, config_bytes, config_before)
        patch = ''.join(guard_bundle.render_diff(row['path'], exact(row['preimage']) if row['preimage'] else None,
                                                  exact(row['candidate'])) for row in rows)
        bundles[name] = {'operation_id': operation, 'changes': rows, 'patch': save(f'guard-editions/{name}.diff', patch.encode())}
        helper_before, config_before = helper, config_bytes

    companions = [row for row in manifest['changes'] if row['target'] != HELPER]
    patch = ''.join(guard_bundle.render_diff(row['target'], exact(row['preimage']), exact(row['candidate'])) for row in companions)
    result = save('guard-bundle.json', encoded({'manifest': ref(STAGE / 'candidate-manifest.json'), 'task_boundary': manifest['task'],
                  'plan_boundary': manifest['plan'], 'guard_verification_input': verification, 'editions': bundles,
                  'companions': companions, 'companions_patch': save('companions.diff', patch.encode()), 'order': manifest['order']}))
    print(json.dumps(result), flush=True)


def worker(fixture):
    assert fixture.is_relative_to(STAGE) and fixture.name.startswith('guard-fixture-')
    manifest = json.loads((STAGE / 'candidate-manifest.json').read_bytes())
    bundle = json.loads((STAGE / 'guard-bundle.json').read_bytes())
    sys.path.insert(0, str((fixture / ENGINE).parent))
    import ontology_guards as engine
    from ontology_guard_setup import preview_repair
    from project_app_work import owner_read

    assert Path(engine.__file__) == fixture / ENGINE and engine.ENGINE_SOURCE_SHA256 == manifest['unchanged_guard']['sha256']
    policy = next(row for row in bundle['companions'] if row['target'] == POLICY)
    previews = []
    for name, edition in bundle['editions'].items():
        preview = preview_repair(fixture, operation_id=edition['operation_id'], changes=guard_bundle.changes(edition))
        guards.install_fixture_edition(fixture, preview)
        previews.append({'edition': name, 'preview_sha256': preview['preview_sha256']})
        if name == 'bridge':
            assert (fixture / POLICY).read_bytes() == exact(policy['preimage'])
            owners.put(fixture, POLICY, exact(policy['candidate']))
    for row in bundle['companions']:
        if row['target'] != POLICY:
            owners.put(fixture, row['target'], exact(row['candidate']))
    owner = owners.load(fixture / HELPER, 'geometry_selected_guard_owner')
    path = fixture / TASK
    initial = path.read_bytes()
    large, padding = owners.make_larger(owner, json.loads(initial), path.parent, STATE)
    app = SimpleNamespace(root=fixture, package_root=fixture / guards.ONTOLOGY, project_id='sys4ai-the-aether-flow')
    old_request = guards.owner_request

    def request(root, label):
        result = old_request(root, label)
        result['expected_revision'] = manifest['revision']
        return result

    guards.owner_request = request
    outcomes = []
    for label, raw in [('GEOMETRYCURRENT', initial), ('GEOMETRYCEILINGA', large), ('GEOMETRYCEILINGB', large)]:
        path.write_bytes(raw)
        measured = guards.measure(fixture, engine, owner, label)
        start = time.monotonic()
        live = owner_read(app, 'task', 'continue', guards.SELECTOR)['continuation']
        assert (live['revision'], live['canonical_bytes'], live['sha256']) == (manifest['revision'], len(raw), sha(raw))
        assert 'orchestration' not in live and path.read_bytes() == raw
        outcomes.append({'guard': measured, 'app_reader_seconds': round(time.monotonic() - start, 5)})
    print(json.dumps({'preview': previews, 'synthetic_same_history_padding_rows': padding, 'outcomes': outcomes}), flush=True)


def test_guard():
    manifest = json.loads((STAGE / 'candidate-manifest.json').read_bytes())
    bundle = json.loads((STAGE / 'guard-bundle.json').read_bytes())
    assert ref(TASK) == manifest['task'] and ref(PLAN) == manifest['plan']
    with tempfile.TemporaryDirectory(dir=STAGE, prefix='guard-fixture-') as temporary:
        fixture = Path(temporary).resolve()
        inventory = guards.copy_fixture(fixture, manifest, bundle)
        command = [sys.executable, '-B', '-u', str(Path(__file__)), 'worker', str(fixture)]
        result = subprocess.run(command, cwd=ROOT, capture_output=True, text=True, timeout=55, check=False)
    assert ref(TASK) == manifest['task'] and ref(PLAN) == manifest['plan']
    observed = json.loads(result.stdout) if result.returncode == 0 else None
    receipt = save('guard-and-app-tests.json', encoded({'at': datetime.now(timezone.utc).isoformat(), 'bundle': ref(STAGE / 'guard-bundle.json'),
                   'actual_inventory': inventory, 'actual_process_exit': result.returncode, 'actual_stderr': result.stderr,
                   'observations': observed, 'installed_changes': 0, 'canonical_changes': 0, 'fixture_removed': True}))
    print(json.dumps({'receipt': receipt, 'observations': observed, 'stderr': result.stderr[-1500:]}), flush=True)
    assert result.returncode == 0 and all(item['guard']['status'] == 'conformant' for item in observed['outcomes'])


if __name__ == '__main__':
    action = sys.argv[1]
    if action == 'worker':
        worker(Path(sys.argv[2]))
    else:
        {'sources': stage_sources, 'bind': bind, 'readers': test_readers, 'guard': stage_guard, 'verify': test_guard}[action]()
