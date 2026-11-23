"""Observed current-byte and compatibility checks for the isolated candidate provider."""
import copy
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

WORK = Path(__file__).resolve().parent
ROOT = Path.cwd()
WORK_REL = WORK.relative_to(ROOT).as_posix()
STAGED = WORK / 'staged'
SCRIPTS = '.agents/skills/agent-task/scripts'
COLLAB = '.agents/skills/collaborate'
ROLE_CATALOG = '.agents/skills/manage-subagent-roles/scripts/role_catalog.py'
T = 'Tasks/Task-ther-flow-human-readable-research-workflow-plan-20261115-106-2026-11-15--13533EC8'
ACTUAL_PDF = 'aether-flow-ontology/aether_flow_ontology.pdf'
ACTUAL_BYTES = 979380
ACTUAL_SHA = 'dd24efecfb1d7aeb8d5bb9b6916c3c071ec2f2e0451c1c0bde56393f067a95a4'
BASE_TASK = json.loads((WORK / 'active-task-r79.json').read_bytes())
WORKER = 'edition-admission-worker'


def encode(value):
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':')) + '\n').encode()


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


class Fixture:
    def __init__(self, root, provider, operation='part_build'):
        self.root = root
        self.provider = provider
        self.orch = provider.orch
        self.task = copy.deepcopy(BASE_TASK)
        self.o = self.task['orchestration']
        self.a = self.o['assignments'][WORKER]
        self.folder = root / T
        self.binding = {'task_path': T + '/task.json', 'assignment': WORKER,
                        'actor': self.a['native_id'], 'execution': self.o['execution_id'],
                        'generation': self.o['generation']}
        self.operation = operation
        self.scope = WORK_REL
        self.file_counter = 0
        self.policy = self.json(T + '/artifacts/orchestration/edition-asset-policy-fixture.json', {
            'schema_version': 1, 'kind': 'edition_asset_policy', 'project': 'sys4ai-the-aether-flow',
            'plan': self.o['source_refs'][0], 'task_path': self.binding['task_path'], 'task_id': self.task['task_id'],
            'execution': self.binding['execution'], 'generation': self.binding['generation'],
            'manager_assignment': self.o['manager_id'], 'manager_actor': self.o['writer'],
            'subtask': self.a['subtask_id'], 'operation': operation, 'allowed_roles': [self.a['role']['name']],
        })
        self.o['artifacts']['edition-asset-policy-fixture'] = {
            'path': self.policy['path'][len(T) + 1:], 'sha256': self.policy['sha256'],
            'size': (self.root / self.policy['path']).stat().st_size,
            'assignment_id': self.o['manager_id'], 'generation': self.o['generation'],
        }
        selected = self.o['subtasks'][self.a['subtask_id']]
        selected['baseline']['inputs'] = [self.policy, self.o['source_refs'][0]]
        selected['baseline']['dependencies'] = []
        selected['dependency_versions'] = {}
        if operation == 'publication':
            product = self.orch._edition_product_root('research_pilot', self.orch._EDITION_PILOT_ID, '2' * 32)
            targets = [product, self.orch._EDITION_PILOT_POINTER, self.orch._EDITION_PILOT_PDF]
            self.a['fit']['writes'].extend(targets)
            selected['baseline']['writes'].extend(targets)
            self._add_prior_producer()
        selected['digest'] = self.orch.hash_json(selected['baseline'])
        baseline = self.json(T + f"/artifacts/orchestration/baseline_{selected['digest']}.json", selected['baseline'], raw=(
            json.dumps(selected['baseline'], ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode()))
        assert baseline['sha256'] == selected['digest']
        self.a['baseline'] = selected['digest']
        self.a['context'] = [baseline, self.policy, self.o['source_refs'][0]]
        self.load_roles()
        self.save_task()
        self.admission = self.file(self.scope + '/admission.json', (self.root / self.binding['task_path']).read_bytes())
        self.operand = self.json(self.scope + '/metadata.json', {'fixture': 'shape only'})

    def _add_prior_producer(self):
        self.prior = self.o['assignments']['edition-records-worker']
        self.prior['fit']['writes'] = [self.prior['fit']['writes'][0]]
        self.prior['state'] = 'active'
        self.prior_scope = self.prior['fit']['writes'][0]
        self.prior_binding = dict(self.binding, assignment=self.prior['assignment_id'], actor=self.prior['native_id'])
        self.promoter = self.o['assignments']['guidance-worker']
        self.promoter['fit']['writes'] = [self.promoter['fit']['writes'][0]]
        self.promoter['state'] = 'active'
        self.promoter_scope = self.promoter['fit']['writes'][0]
        self.promoter_binding = dict(self.binding, assignment=self.promoter['assignment_id'], actor=self.promoter['native_id'])

    def load_roles(self):
        result = subprocess.run([sys.executable, '-B', str(self.root / ROLE_CATALOG), '--repo-root', str(self.root),
                                 'list', '--format', 'json'], check=True, text=True, capture_output=True)
        catalog = json.loads(result.stdout)
        assert catalog['index_status'] == 'current'
        rows = [self.a, self.o['assignments'][self.o['manager_id']]]
        if self.operation == 'publication':
            rows.extend([self.prior, self.promoter])
        for assignment in rows:
            assignment['role']['catalog'] = self.json(assignment['role']['catalog']['path'], catalog)

    def save_task(self):
        data = self.provider.task_json_text(self.provider.canonical_state(self.task), self.folder).encode()
        self.file(self.binding['task_path'], data)

    def file(self, path, raw, *, mode=0o644):
        dest = self.root / path
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(raw)
        dest.chmod(mode)
        return {'path': path, 'sha256': sha(raw)}

    def json(self, path, value, *, raw=None):
        return self.file(path, encode(value) if raw is None else raw)

    def unique(self, value, *, scope=None):
        self.file_counter += 1
        return self.json(f'{scope or self.scope}/records/{self.file_counter:04d}.json', value)

    def table(self, kind, subject, rows, *, scope=None, leaf_items=16):
        nodes = []
        for i in range(0, len(rows), leaf_items):
            part = rows[i:i + leaf_items]
            ref = self.unique({'kind': 'leaf', 'first': i + 1, 'count': len(part), 'rows': part}, scope=scope)
            nodes.append({'first': i + 1, 'count': len(part), 'node': ref})
        while len(nodes) > 1:
            branches = []
            for i in range(0, len(nodes), 32):
                children = nodes[i:i + 32]
                if len(children) == 1:
                    branches.extend(children)
                    continue
                first = children[0]['first']
                count = sum(item['count'] for item in children)
                ref = self.unique({'kind': 'branch', 'first': first, 'count': count, 'children': children}, scope=scope)
                branches.append({'first': first, 'count': count, 'node': ref})
            nodes = branches
        latest = None if not nodes else nodes[0]['node']
        return self.unique({'schema_version': 2, 'kind': 'ordered_table', 'row_kind': kind,
                            'subject': subject, 'count': len(rows), 'root_node': latest}, scope=scope)

    def parts(self, count, *, measured=False, retained=False):
        owner = self.prior_binding if retained else self.binding
        scope = self.prior_scope if retained else self.scope
        admission = self.admission
        if retained:
            self.save_task()
            admission = self.file(scope + '/admission.json', (self.root / self.binding['task_path']).read_bytes())
            self.prior['state'] = 'completed'
            self.save_task()
        kind = 'research_pilot'
        work = self.orch._EDITION_PILOT_ID
        edition = '2' * 32
        product = self.orch._edition_product_root(kind, work, edition)
        rows = []
        for position in range(1, count + 1):
            part = f'part-{position:04d}'
            rows.append({'position': position, 'part_id': part, 'title': f'Test part {position}',
                         'composition': self.operand, 'inputs': self.operand, 'label_inventory': self.operand,
                         'prerequisites': self.operand, 'content_map': self.operand, 'destination': f'{product}/{part}.pdf'})
        parts = self.table('part', self.operand, rows, scope=scope)
        stage = scope + '/stage'
        manifest = self.unique({'schema_version': 3, 'kind': 'edition_manifest',
                                'schema': self.orch._EDITION_MANIFEST_SCHEMA,
                                'owner': owner, 'work_kind': kind, 'work_id': work, 'edition_id': edition,
                                'title': 'Isolated owner fixture', 'reader_profile': self.operand, 'stage_root': stage,
                                'parts': parts, 'logical_composition': self.operand, 'explanation': self.operand,
                                'guide': self.operand, 'companions': self.operand, 'predecessor_edition': None,
                                'runtime_profile': self.operand}, scope=scope)
        assets, results = [], []
        for row in rows:
            pos, part = row['position'], row['part_id']
            pdf = (ROOT / ACTUAL_PDF).read_bytes() if measured and pos == 1 else f'%PDF-1.7\nfixture {pos}\n'.encode()
            if measured and pos == 1:
                assert len(pdf) == ACTUAL_BYTES and sha(pdf) == ACTUAL_SHA
            ref = self.file(f'{stage}/{part}/{part}.pdf', pdf)
            candidate = self.json(f'{stage}/{part}/candidate.json', {
                'schema_version': 2, 'kind': 'part_candidate', 'owner': owner, 'owner_admission': admission,
                'manifest': manifest, 'position': pos, 'part_id': part, 'declaration': self.unique(row, scope=scope),
                'implementation': self.operand, 'runtime': self.operand, 'observed_inputs': self.operand,
                'compile_run': self.operand, 'label_query_run': self.operand, 'pdf': ref, 'pdf_bytes': len(pdf),
                'page_count': 1, 'page_index': self.operand, 'accounting': self.operand,
                'state': 'pending_review', 'failure': None,
            })
            results.append({'position': pos, 'part_id': part, 'candidate': candidate})
            assets.append({'position': pos, 'role': 'part_pdf', **ref, 'bytes': len(pdf), 'mode': 0o644})
        part_results = self.table('part_result', manifest, results, scope=scope)
        result = self.unique({'schema_version': 2, 'kind': 'edition_candidate', 'owner': owner,
                              'owner_admission': admission, 'manifest': manifest, 'work_id': work,
                              'edition_id': edition, 'part_results': part_results, 'accounting': self.operand}, scope=scope)
        return manifest, result, assets

    def asset_table(self, request, assets):
        return self.table('asset', request, assets)

    def coverage(self, request, record, table, ranges, *, boundary, state, previous=None, changed=None):
        intervals = []
        binding = {'owner': self.binding, 'baseline': self.a['baseline'], 'round': self.a['round']}
        for position, (first, count) in enumerate(ranges, 1):
            receipt = dict(binding, schema_version=1, kind='physics_edition_asset_interval',
                           table=table, subject=record, request=request, first=first, count=count)
            if changed and position == changed[0]:
                receipt.update(changed[1])
            ref = self.unique(receipt)
            intervals.append({'position': position, 'first': first, 'count': count, 'receipt': ref})
        refs = self.table('coverage_interval', table, intervals)
        return self.unique(dict(binding, schema_version=2, kind='coverage_checkpoint', operation=self.operation,
                                subject=record, table=table, next_position=boundary, verified_intervals=refs,
                                previous=previous, state=state))

    def receipt(self, request, record, checkpoint, *, partial=False, journal=None, changed=None):
        self.file_counter += 1
        data = {'schema_version': 1, 'kind': 'physics_edition_asset_set', 'policy': self.policy,
                'binding': self.binding, 'purpose': 'partial_observation' if partial else self.operation,
                'baseline': self.a['baseline'], 'round': self.a['round'],
                'request': request, 'owner_record': record, 'journal': journal, 'coverage': checkpoint}
        return self.json(f'{self.scope}/asset-sets/fixture-{self.file_counter}.json', dict(data, **(changed or {})))

    def complete(self, receipt, *, retained=False):
        result = {'result_id': 'fixture-result', 'assignment_id': WORKER, 'acceptance_id': None,
                  'baseline': self.a['baseline'], 'round': self.a['round'], 'artifact_ids': [],
                  'changes': [receipt], 'checks': [self.operand], 'limitations': ['isolated fixture']}
        self.orch.result_changes(result, self.task, self.o, self.a,
                                 self.root, self.folder, True, retained=retained)

    def observed(self, receipt):
        self.orch.observed_changes([receipt], self.task, self.o, self.a, self.root, self.folder)

    def published_example(self):
        manifest, result, staged = self.parts(2, measured=True, retained=True)
        candidate = json.loads((self.root / result['path']).read_bytes())
        promoter_admission = self.file(self.promoter_scope + '/admission.json',
                                       (self.root / self.binding['task_path']).read_bytes())
        self.promoter['state'] = 'completed'
        self.save_task()
        review = {key: self.operand for key in ('reconstruction', 'fidelity', 'layout')}
        approval = self.unique(dict(review, schema_version=2, kind='internal_acceptance',
                                    manager=self.operand, manager_admission=self.operand,
                                    package=self.operand, candidate=result, criteria=[]))
        accepted = self.unique(dict(review, schema_version=2, kind='accepted_edition',
                                    owner=self.promoter_binding, owner_admission=promoter_admission,
                                    manifest=manifest, work_id=candidate['work_id'], edition_id=candidate['edition_id'],
                                    part_results=candidate['part_results'], internal_acceptance=approval,
                                    reading_guide=self.operand, companions=self.operand), scope=self.promoter_scope)
        product = self.orch._edition_product_root('research_pilot', candidate['work_id'], candidate['edition_id'])
        published_rows = []
        for source in staged:
            part_id = f"part-{source['position']:04d}"
            pdf = {'path': f'{product}/{part_id}.pdf', 'sha256': source['sha256']}
            published_rows.append({'position': source['position'], 'part_id': part_id, 'pdf': pdf,
                                   'bytes': source['bytes'], 'mode': source['mode']})
        table = self.table('installed_part', accepted, published_rows)
        descriptor = self.unique({'schema_version': 2, 'kind': 'published_edition', 'owner': self.binding,
                                  'accepted_edition': accepted, 'work_id': candidate['work_id'],
                                  'edition_id': candidate['edition_id'], 'package_root': product,
                                  'installed_parts': table, 'reading_guide': self.operand,
                                  'companions': self.operand, 'predecessor_edition': None})
        target_descriptor = {'path': product + '/edition.json', 'sha256': descriptor['sha256']}
        pointer = self.unique({'schema_version': 3, 'kind': 'research_manifest', 'problem_id': 'observer-rest-projector',
                               'documents': [{'document_id': candidate['work_id'], 'edition': target_descriptor}]})
        aliases = self.orch._EDITION_PILOT_PDF
        predecessor = self.file(self.scope + '/prior.pdf', b'%PDF-1.7\nretained alias\n')
        original = self.file(aliases, (self.root / predecessor['path']).read_bytes())
        alias_table = self.table('alias', pointer, [{'position': 1, 'work_id': candidate['work_id'],
            'path': aliases, 'expected_sha256': original['sha256'], 'mode': 0o644,
            'candidate_pdf': published_rows[0]['pdf'], 'predecessor_pdf': predecessor}])
        release = self.table('release', pointer, [{'position': 1, 'work_id': candidate['work_id'],
            'accepted_edition': accepted, 'expected_installed_descriptor': descriptor, 'predecessor_edition': None}])
        target = self.orch._EDITION_PILOT_POINTER
        publication_id = '1' * 32
        prior = {'path': target, 'expected': 'absent'}
        request = self.unique({'schema_version': 2, 'kind': 'publication_request', 'publication_id': publication_id,
                               'owner': self.binding, 'owner_admission': self.admission, 'baseline': self.a['baseline'],
                               'round': self.a['round'], 'target': target, 'expected_pointer': prior,
                               'family_candidate': pointer, 'release_set': release, 'aliases': alias_table,
                               'internal_acceptance': approval})
        base = f'{self.scope}/publications/{publication_id}'
        previous, sequence = None, 0

        def journal(phase, operation, position, preimage=None, postimage=None):
            nonlocal previous, sequence
            sequence += 1
            previous = self.json(f'{base}/journal-{sequence:08d}.json', {
                'schema_version': 2, 'kind': 'publication_checkpoint', 'request': request,
                'owner': self.binding, 'sequence': sequence, 'previous': previous, 'phase': phase,
                'unit': {'operation': operation, 'position': position}, 'preimage': preimage,
                'postimage': postimage, 'observation': self.operand,
            })
            self.json(f'{base}/head.json', {'schema_version': 2, 'kind': 'publication_head', 'request': request,
                                           'latest': previous})
            return previous

        journal('prepared', 'prepare', 0)
        installed = []
        for source, destination in zip(staged, published_rows, strict=True):
            ref = self.file(destination['pdf']['path'], (self.root / source['path']).read_bytes())
            installed.append({'position': source['position'], 'role': 'installed_pdf', **ref,
                              'bytes': source['bytes'], 'mode': source['mode']})
            head = journal('installing', 'install_part', source['position'],
                           {'path': ref['path'], 'expected': 'absent'}, dict(ref, mode=0o644))
            if len(installed) == 1:
                table = self.asset_table(request, installed)
                cp = self.coverage(request, pointer, table, [(1, 1)], boundary=2, state='pending')
                self.observed(self.receipt(request, pointer, cp, partial=True, journal=head))
        self.file(target_descriptor['path'], (self.root / descriptor['path']).read_bytes())
        post = {'path': target, 'sha256': pointer['sha256'], 'mode': 0o644}
        journal('pointer_prepared', 'prepare_pointer', 0, prior, post)
        self.file(target, (self.root / pointer['path']).read_bytes())
        journal('pointer_committed', 'commit_pointer', 0, prior, post)
        new_alias = self.file(aliases, (self.root / staged[0]['path']).read_bytes())
        installed.append({'position': 3, 'role': 'legacy_pdf', **new_alias,
                          'bytes': staged[0]['bytes'], 'mode': 0o644})
        journal('synchronizing_aliases', 'sync_alias', 3, dict(original, mode=0o644), dict(new_alias, mode=0o644))
        head = journal('published', 'finish', 0)
        table = self.asset_table(request, installed)
        cp = self.coverage(request, pointer, table, [(1, 3)], boundary=4, state='complete')
        return self.receipt(request, pointer, cp, journal=head), target


def copy_owner(root):
    scripted = [f'{SCRIPTS}/{name}' for name in ('task_state.py', 'orchestration_state.py', 'native_observations.py')]
    paths = [*scripted, ROLE_CATALOG, 'project.json', 'SOUL.md', 'AGENTS.md', 'ROLE.md',
             BASE_TASK['orchestration']['source_refs'][0]['path'],
             'tools/physics/schema/artifact-manifest-v3.json',
             '.agents/skills/task/SKILL.md', '.agents/skills/agent-task/SKILL.md']
    for local in (ROOT / '.agents/skills/agent-task/assets').iterdir():
        if local.is_file() and not local.is_symlink():
            paths.append(local.relative_to(ROOT).as_posix())
    for p in (ROOT / COLLAB).rglob('*'):
        if p.is_file() and '__pycache__' not in p.parts:
            paths.append(p.relative_to(ROOT).as_posix())
    for path in paths:
        dest = root / path
        dest.parent.mkdir(parents=True, exist_ok=True)
        source = STAGED / path if (STAGED / path).is_file() else ROOT / path
        shutil.copy2(source, dest)
    shutil.copytree(ROOT / 'Roles', root / 'Roles', ignore=shutil.ignore_patterns('__pycache__'))
    subprocess.run([sys.executable, '-B', str(root / ROLE_CATALOG), '--repo-root', str(root),
                    'reindex', '--format', 'json'], check=True, capture_output=True)
    sys.path.insert(0, str(root / COLLAB / 'scripts'))
    from collaboration_task import task_module
    return task_module(root)


class AdmissionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = tempfile.TemporaryDirectory(dir=WORK, prefix='admission-fixture-')
        cls.addClassCleanup(cls.temp.cleanup)
        cls.root = Path(cls.temp.name)
        cls.provider = copy_owner(cls.root)

    def setUp(self):
        self.f = Fixture(self.root, self.provider)

    def one_part(self, measured=False):
        f = self.f
        manifest, record, rows = f.parts(1, measured=measured)
        root = f.asset_table(manifest, rows)
        cp = f.coverage(manifest, record, root, [(1, 1)], boundary=2, state='complete')
        return manifest, record, rows, f.receipt(manifest, record, cp)

    def reject(self, call, phrase=None):
        with self.assertRaises(self.f.orch.OrchestrationError) as error:
            call()
        if phrase is not None:
            self.assertIn(phrase, str(error.exception))
        return error.exception.code

    def test_large_bytes_normal_rejection_and_current_hook_reads(self):
        manifest, record, rows, receipt = self.one_part(measured=True)
        f = self.f
        self.assertEqual(self.reject(lambda: f.orch.evidence({k: rows[0][k] for k in ('path', 'sha256')}, self.root)),
                         'ORCH_FILE')
        f.observed(receipt)
        f.complete(receipt)
        f.a['state'] = 'completed'
        f.save_task()
        f.complete(receipt, retained=True)
        self.assertEqual(self.reject(lambda: f.orch.edition_work_scope(f.task, f.o, f.a, self.root, f.folder)), 'ORCH_EDITION_ASSET')
        print(f'Measured source {ACTUAL_BYTES} bytes and SHA-256 {ACTUAL_SHA} through the staged provider.')

    def test_more_than_two_windows_and_exact_recovery(self):
        f = self.f
        manifest, record, rows = f.parts(41)
        root = f.asset_table(manifest, rows)
        first = f.coverage(manifest, record, root, [(1, 20)], boundary=21, state='pending')
        f.observed(f.receipt(manifest, record, first, partial=True))
        self.reject(lambda: f.complete(f.receipt(manifest, record, first, partial=True)), 'allowed operation')
        good = f.coverage(manifest, record, root, [(1, 20), (21, 20), (41, 1)], boundary=42, state='complete')
        f.complete(f.receipt(manifest, record, good))
        for ranges, phrase in [([(1, 20), (20, 20), (40, 2)], 'duplicates'),
                               ([(1, 20), (22, 20)], 'duplicates'),
                               ([(1, 20), (21, 20)], 'checkpoint prefix')]:
            cp = f.coverage(manifest, record, root, ranges, boundary=42, state='complete')
            self.reject(lambda: f.complete(f.receipt(manifest, record, cp)), phrase)
        stale = f.coverage(manifest, record, root, [(1, 20), (21, 20), (41, 1)], boundary=42,
                           state='complete', changed=(2, {'table': {'path': root['path'], 'sha256': '0' * 64}}))
        self.reject(lambda: f.complete(f.receipt(manifest, record, stale)), 'detached')
        self.reject(lambda: f.complete(f.receipt(manifest, record, good, changed={'request': f.operand})))
        # Extend a fixed table, retaining byte-identical initial interval receipts.
        old = json.loads((f.root / first['path']).read_bytes())
        previous_table = json.loads((f.root / old['verified_intervals']['path']).read_bytes())
        prefix = json.loads((f.root / previous_table['root_node']['path']).read_bytes())['rows']
        current = json.loads((f.root / good['path']).read_bytes())
        current_table = json.loads((f.root / current['verified_intervals']['path']).read_bytes())
        upper = json.loads((f.root / current_table['root_node']['path']).read_bytes())['rows']
        current['previous'] = first
        current['verified_intervals'] = f.table('coverage_interval', root, prefix + upper[1:])
        f.complete(f.receipt(manifest, record, f.unique(current)))
        current['verified_intervals'] = json.loads((f.root / good['path']).read_bytes())['verified_intervals']
        self.reject(lambda: f.complete(f.receipt(manifest, record, f.unique(current))), 'previously credited')

    def test_indexed_single_part_partial_path(self):
        f = self.f
        manifest, record, rows = f.parts(2)
        part = f.scope + '/stage/part-0002/candidate.json'
        part_ref = {'path': part, 'sha256': sha((f.root / part).read_bytes())}
        table = f.asset_table(manifest, [dict(rows[1], position=1)])
        checkpoint = f.coverage(manifest, part_ref, table, [(1, 1)], boundary=2, state='pending')
        f.observed(f.receipt(manifest, part_ref, checkpoint, partial=True))

    def test_cross_owner_publication_and_current_pointer(self):
        self.f = Fixture(self.root, self.provider, 'publication')
        f = self.f
        receipt, target = f.published_example()
        f.complete(receipt)
        f.json(target, {'changed': True})
        self.reject(lambda: f.complete(receipt), 'bytes changed')

    def test_wrong_scope_policy_and_missing_receipt(self):
        f = self.f
        _, _, _, receipt = self.one_part()
        self.reject(lambda: f.complete(f.operand), 'requires its exact receipt')
        policy = json.loads((f.root / f.policy['path']).read_bytes())
        original = (f.root / f.policy['path']).read_bytes()
        f.json(f.policy['path'], dict(policy, manager_actor='/fixture/wrong'))
        self.reject(lambda: f.complete(receipt), 'bytes changed')
        f.file(f.policy['path'], original)
        f.a['fit']['writes'] = [f.scope.rsplit('/', 1)[0]]
        f.save_task()
        self.reject(lambda: f.complete(receipt), 'No exact current edition work grant')

    def test_forged_retained_history(self):
        f = self.f
        historical = copy.deepcopy(f.task)
        historical['orchestration']['events'][0]['kind'] = 'block'
        self.reject(lambda: f.orch.edition_admission_history(f.task, historical, WORKER), 'event history')

    def test_substituted_pdf_and_symlink(self):
        f = self.f
        manifest, record, rows, receipt = self.one_part()
        wrong = [dict(rows[0], path=f.scope + '/substitute.pdf')]
        table = f.asset_table(manifest, wrong)
        cp = f.coverage(manifest, record, table, [(1, 1)], boundary=2, state='complete')
        self.reject(lambda: f.complete(f.receipt(manifest, record, cp)), 'substituted')
        output = self.root / rows[0]['path']
        duplicate = output.with_name('duplicate.pdf')
        duplicate.write_bytes(output.read_bytes())
        output.unlink()
        output.symlink_to(duplicate.name)
        self.reject(lambda: f.complete(receipt), 'Cannot reopen confined')
        output.unlink()
        os.link(duplicate, output)
        self.reject(lambda: f.complete(receipt), 'bounded regular-file grant')
        output.unlink()

    def test_replaced_and_mid_read_assets(self):
        f = self.f
        _, _, rows, receipt = self.one_part(measured=True)
        path = self.root / rows[0]['path']
        initial = path.read_bytes()
        f.file(rows[0]['path'], initial[:-1] + bytes([initial[-1] ^ 1]))
        self.reject(lambda: f.complete(receipt), 'bytes changed')
        f.file(rows[0]['path'], initial)
        original_read = os.read
        inode = path.stat().st_ino
        replaced = False

        def observed_read(fd, limit):
            nonlocal replaced
            answer = original_read(fd, limit)
            if answer and os.fstat(fd).st_ino == inode and not replaced:
                replacement = path.with_name('queued.pdf')
                replacement.write_bytes(initial)
                replacement.chmod(0o644)
                os.replace(replacement, path)
                replaced = True
            return answer

        with patch.object(os, 'read', observed_read):
            self.reject(lambda: f.complete(receipt), 'changed during current-file inspection')
        self.assertTrue(replaced)


if __name__ == '__main__':
    unittest.main(verbosity=2)
