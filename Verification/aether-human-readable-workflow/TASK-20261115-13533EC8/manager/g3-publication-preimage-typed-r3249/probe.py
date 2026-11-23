"""Exercise the staged publication evidence reader in a confined Task fixture."""

from copy import deepcopy
import importlib.util
import json
from pathlib import Path
import shutil
from tempfile import TemporaryDirectory
from time import perf_counter
from types import SimpleNamespace
from unittest.mock import patch

from compact_g2_exact_read_fit import checked
from coordinate_g3 import DELEGATION, owner
import edition_delivery as builds
import edition_publication as publication
import edition_records as ed
import native_delivery as native
import source_records as sources


AREA = Path(__file__).resolve().relative_to(Path.cwd()).parent
PROTOTYPE = AREA / 'prototype'
ORCHESTRATION = Path('.agents/skills/agent-task/scripts/orchestration_state.py')
SOURCE = AREA / 'task-r3249.json'
SOURCE_SHA = 'e415273ce5653f222cf248e90ccd68082f8ad58d94f7fba4817831cdea93ccb8'
PUBLISHER = 'family-local-publisher'
STAGE = 'FAMILY-LOCAL-PUBLICATION'
SCOPE = owner.worker_area(PUBLISHER)
PUBLICATION_ID = '1' * 32
REGISTRY = 'artifacts/orchestration'


def load_owner():
    target = PROTOTYPE / ORCHESTRATION
    dependency = ORCHESTRATION.with_name('native_observations.py')
    assert owner.ref(dependency)['sha256'] == owner.ref(target.with_name(dependency.name))['sha256']
    spec = importlib.util.spec_from_file_location('aether_staged_publication_evidence_probe', target.resolve())
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class Fixture:
    def __init__(self, root, orch, task):
        self.root = root.resolve()
        self.folder = self.root / owner.TASK_DIR
        self.orch = orch
        self.task = deepcopy(task)
        self.wire(self.root / owner.TASK_PATH, self.task)
        state = self.task['orchestration']
        self.scope = state['assignments'][owner.MANAGER]['fit']['reads']
        self.source_actor = state['assignments']['family-round-eight-package-g3']
        for sid in orch._publication_evidence._BASELINES:
            for obj in state['subtasks'][sid]['baseline']['inputs']:
                self.copy(obj)
        proof = state['subtasks']['FAMILY-SEQUENCE-ATTRIBUTION-SOURCE-G3']['verified'][-1]
        for ref in proof['inspection']:
            self.copy(ref)
        for ref in (DELEGATION['approved_plan'], owner.ref('project.json'), orch._publication_evidence._ARCHIVE,
                    orch._publication_evidence._SELECTION):
            self.copy(ref)
        for item in Path('Roles').rglob('*'):
            if item.is_file():
                self.copy(owner.ref(checked(item.as_posix(), self.scope)))
        for path in ('SOUL.md', '.agents/skills/communication-physics-writing/references/lean-typst-publication.md'):
            self.copy(owner.ref(path))
        for path, digest in ed.SCHEMAS.values():
            self.copy({'path': path, 'sha256': digest})
        self.copy(owner.ref('.agents/skills/manage-subagent-roles/scripts/role_catalog.py'))
        for actor in (state['assignments'][owner.MANAGER], self.source_actor):
            self.copy(actor['role']['catalog'])
        for ref in (*self.source_actor['runtime']['evidence'], *state['settings']['evidence']):
            self.copy(ref)
        self.add_publisher()

    @property
    def state(self):
        return self.task['orchestration']

    def copy(self, ref):
        live = checked(ref['path'], self.scope)
        assert owner.ref(live) == ref and live.is_file() and live.stat().st_nlink == 1
        target = self.root / live
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(live, target)

    def ref(self, path):
        name = Path(path).relative_to(self.root).as_posix()
        return {'path': name, 'sha256': owner.ref(path)['sha256']}

    def wire(self, path, value):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(native.encoded(value))
        path.chmod(0o644)
        return self.ref(path)

    def event(self, kind, identifier, data):
        payload = {'event_id': identifier, 'actor': self.state['writer'], 'execution_id': self.state['execution_id'],
                   'generation': self.state['generation'], 'kind': kind, 'data': data}
        state, writes = self.orch.apply(self.task, payload, self.root, self.folder)
        for item in writes:
            file = self.folder / item['path']
            file.parent.mkdir(parents=True, exist_ok=True)
            assert not file.exists()
            file.write_bytes(item['content'])
        self.task['orchestration'] = state
        self.task['revision'] += 1
        self.wire(self.root / owner.TASK_PATH, self.task)

    def add_publisher(self):
        plan = DELEGATION['approved_plan']
        actor = self.source_actor
        read_owner = self.orch._publication_evidence
        path = self.root / AREA / 'fixture-asset-policy.json'
        policy = self.wire(path, {
            'schema_version': 1, 'kind': 'edition_asset_policy', 'project': 'sys4ai-the-aether-flow',
            'plan': plan, 'task_path': str(owner.TASK_PATH), 'task_id': owner.TASK, 'execution': owner.EXECUTION,
            'generation': 3, 'manager_assignment': owner.MANAGER, 'manager_actor': owner.ACTOR,
            'subtask': STAGE, 'operation': 'publication', 'allowed_roles': [actor['role']['name']],
        })
        policy_id = 'edition-asset-policy-publication-evidence-fixture'
        self.event('artifact.register', 'fixture-typed-policy', {
            'artifact_id': policy_id, 'assignment_id': owner.MANAGER, 'source_path': policy['path'],
        })
        policy = self.ref(self.folder / self.state['artifacts'][policy_id]['path'])
        reads = [str(owner.TASK_PATH), str(SCOPE), read_owner._APPROVAL_SOURCE, read_owner._SELECTION['path'],
                 read_owner._ARCHIVE['path'], plan['path'], policy['path']]
        writes = [str(SCOPE), read_owner._PREIMAGE['path']]
        baseline = {
            'objective': 'Exercise the selected local publication evidence reader in an isolated fixture.',
            'requirements': ['PLAN-20261115-1065D00E r2 / TASK-024'],
            'inputs': [plan, policy], 'dependencies': [], 'criteria': ['Observe the exact detached transition.'],
            'category': 'generic', 'rationale': 'Use the ordinary publisher authorization fields.',
            'reads': reads, 'writes': writes, 'protected': ['Tasks', 'Roles'],
            'authority': 'Isolated publication reader qualification.', 'implementation_required': True,
            'deliverable': 'Confined publication evidence fixture.', 'stop': 'Stop at the fixture boundary.',
            'slots': [{'slot': 'publisher', 'function': 'worker', 'solver_slot': None,
                       'perspective': 'Exact isolated publication authority'}],
        }
        self.event('subtask.define', 'fixture-publisher-baseline', {'subtask_id': STAGE, 'baseline': baseline})
        version = self.state['subtasks'][STAGE]
        base_ref = self.ref(self.folder / REGISTRY / f'baseline_{version["digest"]}.json')
        lease_fit = {key: baseline[key] for key in ('objective', 'deliverable', 'authority', 'stop', 'rationale', 'writes')}
        lease_fit.update(reads=[base_ref['path'], *reads], tools=['exec_command'], skills=['collaborate'],
                         capabilities=['Isolated publication reader verification'], risk='Confined fixture only.')
        self.event('assignment.reserve', 'fixture-publisher-reserved', {
            'assignment_id': PUBLISHER, 'subtask_id': STAGE, 'slot': 'publisher', 'role': actor['role'],
            'fit': lease_fit, 'runtime': actor['runtime'], 'settings': self.state['settings'],
            'context': [base_ref, *baseline['inputs']],
        })
        self.binding = {'task_path': str(owner.TASK_PATH), 'assignment': PUBLISHER,
                        'actor': owner.ACTOR + '/family_local_publisher', 'execution': owner.EXECUTION,
                        'generation': 3}
        self.event('assignment.receipt', 'fixture-publisher-receipt', {
            'assignment_id': PUBLISHER,
            'receipt': {'tool': 'collaboration.spawn_agent', 'result': {'task_name': self.binding['actor']}},
        })
        self.event('assignment.reads', 'fixture-publisher-roles', {'assignment_id': PUBLISHER,
                                                                 'role_reads': actor['role_reads']})

    def offer(self):
        read_owner = self.orch._publication_evidence
        self.output = self.root / SCOPE / 'publications' / PUBLICATION_ID
        self.pointer = self.root / read_owner._PREIMAGE['path']
        archive = read_owner._ARCHIVE
        self.prior = self.pointer.read_bytes()
        current = self.state['assignments'][PUBLISHER]
        admission = self.wire(self.output / 'admission.json', self.task)
        candidate = {'schema_version': 3, 'kind': 'family', 'publication_id': PUBLICATION_ID,
                     'documents': [{'document_id': work} for work in read_owner._WORKS], 'previous_family': archive}
        self.staged = self.wire(self.output / 'family-pointer-candidate.json', candidate)
        release_ref = self.wire(self.output / 'release-table.json', {'fixture': 'release selections'})
        alias_ref = self.wire(self.output / 'alias-table.json', {'fixture': 'alias selections'})
        self.expected = {**read_owner._PREIMAGE, 'mode': 0o644}
        self.offer_fields = {
            'publication_id': PUBLICATION_ID, 'owner': self.binding, 'baseline': current['baseline'],
            'round': current['round'], 'target': read_owner._PREIMAGE['path'], 'expected_pointer': self.expected,
            'family_candidate': self.staged, 'release_set': release_ref, 'aliases': alias_ref,
        }
        self.approval = self.wire(self.root / read_owner._APPROVAL_SOURCE,
                                  {'schema_version': 1, 'kind': 'edition_publication_approval', **self.offer_fields})
        self.event('artifact.register', 'fixture-publisher-approved', {
            'artifact_id': read_owner._APPROVAL, 'assignment_id': owner.MANAGER,
            'source_path': self.approval['path'],
        })
        self.request = self.wire(self.output / 'publication-request.json', {
            'schema_version': 2, 'kind': 'publication_request', **self.offer_fields, 'owner_admission': admission,
            'internal_acceptance': self.approval,
        })

    def real_journal(self):
        read_owner = self.orch._publication_evidence
        members, aliases, first = {}, {}, {}
        for index, work in enumerate(read_owner._WORKS):
            product = Path('aether-flow-ontology/editions') / work / ('2' * 32)
            descriptor = self.wire(self.output / f'{work}-descriptor.json', {'fixture': work})
            chosen = {**descriptor, 'path': str(product / 'edition.json')}
            parts = []
            for position in range(1, (4 if index == 0 else 1) + 1):
                pdf = self.output / f'{work}-{position}.pdf'
                data = f'%PDF-isolated {work} {position}\n'.encode()
                pdf.write_bytes(data)
                staged = self.ref(pdf)
                installed = {**staged, 'path': str(product / f'part-{position:04d}.pdf')}
                parts.append(({'pdf': installed, 'bytes': len(data), 'mode': 0o644}, staged))
            members[work] = SimpleNamespace(parts=lambda _, values=parts: values,
                                            descriptor_ref=descriptor, selected=chosen,
                                            descriptor={'package_root': str(product)})
            aliases[work] = {'path': f'Research/fixture-alias-{index + 1}.pdf', 'expected_sha256': 'a' * 64, 'mode': 0o644}
            first[work] = parts[0][0]
        release = publication.Release.__new__(publication.Release)
        release.ledger = SimpleNamespace(binding=self.binding)
        release.ref, release.request = self.request, self.offer_fields
        release.members, release.aliases, release.first, release.reads = members, aliases, first, []
        release.folder, release.head_path = self.output, self.output / 'head.json'
        release.post = {**self.staged, 'path': str(self.pointer.relative_to(self.root)), 'mode': 0o644}
        release.raw = (self.root / self.staged['path']).read_bytes()
        release.reopen = lambda: None
        steps = list(release.checkpoint_plan())
        assert [(row.phase, row.operation, row.position) for row in steps] == list(read_owner._selection_steps())
        journal = publication.Journal(release)
        while journal.pending.operation != 'commit_pointer':
            journal.append()
        return journal

    def baselines(self, orchestration=None):
        current = self.state if orchestration is None else orchestration
        for sid in self.orch._publication_evidence._BASELINES:
            result = self.orch.current_subtask(current, sid, self.task, self.root, self.folder, dependencies=False)
            assert result == current['subtasks'][sid]

    def inspection(self, orchestration):
        scoped = self.orch._publication_evidence
        sid = 'FAMILY-SEQUENCE-ATTRIBUTION-SOURCE-G3'
        latest = orchestration['subtasks'][sid]['verified'][-1]
        values = self.orch._publication_references(latest['inspection'], self.task, orchestration,
                                                   sid, self.root, self.folder, latest['result_id'])
        assert values == [scoped._ARCHIVE if value == scoped._PREIMAGE else value for value in latest['inspection']]
        assert scoped._PREIMAGE in latest['inspection']
        self.orch._current_result_references(values, orchestration['results'][latest['result_id']],
                                             self.task, orchestration, self.root, self.folder,
                                             field='inspection', nonempty=True)


def main():
    orch = load_owner()
    assert owner.ref(SOURCE)['sha256'] == SOURCE_SHA
    tests = []
    started = perf_counter()
    with TemporaryDirectory(prefix='aether-detached-family-pointer-') as temporary:
        fixture = Fixture(Path(temporary), orch, owner.read(SOURCE))
        fixture.baselines()
        tests.append('unchanged_preimage')
        fixture.offer()
        fixture.baselines()
        tests.append('approval_before_pointer_replacement')
        staged = (fixture.root / fixture.staged['path']).read_bytes()
        attempts = 0

        def refused(label, operation, code):
            nonlocal attempts
            try:
                operation()
            except orch.OrchestrationError as error:
                assert error.code == code, (label, error.code, str(error))
                tests.append(label)
                attempts += 1
            else:
                raise AssertionError(label)

        fixture.pointer.write_bytes(staged)
        refused('approved_pointer_without_journal', fixture.baselines, 'ORCH_EDITION_ASSET')
        fixture.pointer.write_bytes(fixture.prior)
        with patch.object(publication, 'ROOT', fixture.root), patch.object(builds, 'ROOT', fixture.root), \
                patch.object(ed, 'ROOT', fixture.root), patch.object(native, 'ROOT', fixture.root), \
                patch.object(sources, 'ROOT', fixture.root):
            journal = fixture.real_journal()
            fixture.pointer.write_bytes(staged)
            clone = deepcopy(fixture.state)
            fixture.baselines(clone)
            fixture.inspection(clone)
            tests.append('actual_publisher_journal_gap_in_deep_copy')
            fixture.pointer.write_bytes(b'{"wrong":"isolated current pointer"}\n')
            refused('unapproved_live_successor', fixture.baselines, 'ORCH_EDITION_ASSET')
            fixture.pointer.write_bytes(staged)
            archive = fixture.root / orch._publication_evidence._ARCHIVE['path']
            previous = archive.read_bytes()
            archive.write_bytes(b'{"wrong":"isolated archive"}\n')
            refused('tampered_archived_predecessor', fixture.baselines, 'ORCH_EVIDENCE_CHANGED')
            archive.write_bytes(previous)
            original = deepcopy(fixture.state)
            approval_path = fixture.root / fixture.approval['path']
            approval_exact = approval_path.read_bytes()
            malformed = ed._decode(approval_exact)
            malformed['schema_version'] = True
            wrong = fixture.wire(approval_path, malformed)
            artifact = deepcopy(fixture.state['artifacts'][orch._publication_evidence._APPROVAL])
            registry = fixture.folder / artifact['path']
            saved = registry.read_bytes()
            registry.write_bytes(approval_path.read_bytes())
            boolean = deepcopy(fixture.state)
            boolean['artifacts'][orch._publication_evidence._APPROVAL]['sha256'] = wrong['sha256']
            refused('boolean_approval_version_refused', lambda: fixture.baselines(boolean), 'ORCH_EDITION_ASSET')
            registry.write_bytes(saved)
            approval_path.write_bytes(approval_exact)
            request_path = fixture.root / fixture.request['path']
            original_request = request_path.read_bytes()
            request = ed._decode(original_request)
            request['owner_admission'] = fixture.wire(fixture.output / 'late-admission.json', fixture.task)
            fixture.wire(request_path, request)
            refused('approval_that_did_not_follow_admission_refused', fixture.baselines, 'ORCH_EDITION_ASSET')
            request_path.write_bytes(original_request)
            assert fixture.state == original
            unapproved = deepcopy(fixture.state)
            del unapproved['artifacts'][orch._publication_evidence._APPROVAL]
            refused('unregistered_approval_stays_strict', lambda: fixture.baselines(unapproved),
                    'ORCH_EVIDENCE_CHANGED')
            unrelated = deepcopy(fixture.state)
            unrelated['subtasks']['UNRELATED-FAMILY-PREIMAGE'] = deepcopy(
                unrelated['subtasks']['FAMILY-SEQUENCE-ATTRIBUTION-SOURCE-G3'])
            refused('unrelated_subtask_stays_strict',
                    lambda: orch.current_subtask(unrelated, 'UNRELATED-FAMILY-PREIMAGE', fixture.task,
                                                fixture.root, fixture.folder, dependencies=False),
                    'ORCH_EVIDENCE_CHANGED')
            leaf, observation_path, observation = journal.expected(journal.pending)
            builds._keep(observation_path, observation)
            orphan = journal.leaf(journal.sequence + 1)
            builds._keep(orphan, ed.shape(leaf, 'publication_checkpoint'))
            fixture.baselines(deepcopy(fixture.state))
            tests.append('exact_commit_leaf_before_head_advance')
            correct = orphan.read_bytes()
            invalid = {**leaf, 'schema_version': 2.0}
            orphan.write_bytes(native.encoded(invalid))
            refused('noninteger_unlinked_checkpoint_version_refused', fixture.baselines, 'ORCH_EDITION_ASSET')
            invalid = {**leaf, 'postimage': {**leaf['postimage'], 'sha256': 'b' * 64}}
            orphan.write_bytes(native.encoded(invalid))
            refused('wrong_pending_commit_refused', fixture.baselines, 'ORCH_EDITION_ASSET')
            orphan.write_bytes(correct)
            journal.update(journal.pending, fixture.ref(orphan))
            journal.link_head()
            journal.pending = next(journal.steps)
            while journal.pending is not None:
                journal.append()
            fixture.baselines(deepcopy(fixture.state))
            tests.append('complete_linked_publisher_journal')
            fixture.event('assignment.observe', 'fixture-publisher-terminal', {
                'assignment_id': PUBLISHER, 'receipt': {'tool': 'collaboration.list_agents', 'result': {'agents': [
                    {'agent_name': fixture.binding['actor'], 'agent_status': 'completed'}]}}, 'changes': [],
            })
            fixture.state['stage'] = 'finished'
            fixture.wire(fixture.root / owner.TASK_PATH, fixture.task)
            fixture.baselines(deepcopy(fixture.state))
            fixture.inspection(deepcopy(fixture.state))
            tests.append('finished_execution_reads')
            assert attempts == 9 and journal.sequence == 82
    print(json.dumps({'mode': 'isolated_task_and_real_journal_builder_fixture', 'passed': tests,
                      'elapsed_seconds': round(perf_counter() - started, 3)}), flush=True)


if __name__ == '__main__':
    main()
