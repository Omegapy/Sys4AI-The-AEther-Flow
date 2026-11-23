"""Isolated file and owner checks for the local edition publication route."""
from contextlib import ExitStack, nullcontext, redirect_stdout
from copy import deepcopy
import importlib.util
from io import StringIO
import json
from multiprocessing import get_context
import os
from pathlib import Path
import shutil
import sys
import tempfile
import unittest
from unittest.mock import patch

import test_changed_research_adapter as fixtures
import build as cli
import edition_delivery as builds
import edition_records as ed
import edition_review as review
import native_delivery as native
import records_v2 as records
import source_records as sources
import validate_delivery as delivery
import validate_research as research

ROOT = fixtures.ROOT
EVIDENCE = ROOT / 'Verification/aether-human-readable-workflow/TASK-20261115-13533EC8/work'
SUPPORT = EVIDENCE / 'edition-admission-worker/test_staged_admission.py'
COMPANION = Path(os.environ.get('PHYSICS_EDITION_PUBLICATION_SOURCE',
                                ROOT / 'tools/physics/edition_publication.py'))
FIXTURE_ID = '1' * 32


def retain(name, value):
    directory = os.environ.get('PHYSICS_EDITION_PUBLICATION_READBACKS')
    if directory is not None:
        (Path(directory) / (name + '.json')).write_text(json.dumps(value, indent=2) + '\n')


def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


admission_fixture = load_module('publication_admission_fixture', SUPPORT)
admission_fixture.STAGED = ROOT


class IsolatedRelease(admission_fixture.Fixture):
    def save_task(self):
        # Keep the earlier synthetic revision in the isolated store. Its compact
        # fixture encoding is separate from the live capacity admission.
        state = self.provider.canonical_state(self.task)
        raw = self.provider.task_json_encoding(state).encode()
        self.file(self.binding['task_path'], raw)

    def __init__(self, root, provider, publication, operand, target, question, draft):
        super().__init__(root, provider, operation='publication')
        self.p = publication
        self.target = target
        self.writes = self.a['fit']['writes']
        self.question = question
        self.draft = draft
        self.original = operand
        self.verdicts = {}
        self.review_calls = []
        self.rollup = {}
        self.anchors = {}
        self.admitted = self.o['subtasks'][self.a['subtask_id']]
        self.admitted['baseline']['requirements'] = [
            review.PLAN_STEP + ('024' if target == publication.FAMILY else '016')]
        self.reads = ['Research', 'aether-flow-ontology', 'Verification', 'tools', 'Tasks']
        for assignment in (self.a, self.prior, self.promoter):
            assignment['fit']['reads'] = self.reads
        alias_paths = self.p.ALIASES[target]
        for identity, alias in alias_paths.items():
            product = ed.package_root('manuscript' if target == self.p.FAMILY else 'research_pilot',
                                      identity, '2' * 32)
            self.writes.extend(path for path in (target, alias, product) if path not in self.writes)
        if target == self.p.PILOT:
            self.writes.append(self.p.PILOT.rsplit('/', 1)[0] + '/results-v3.json')
        self.admitted['baseline']['writes'] = self.writes.copy()
        self.admitted['digest'] = self.a['baseline'] = self.orch.hash_json(self.admitted['baseline'])
        baseline = self.admitted['baseline']
        baseline_path = self.folder.relative_to(root).as_posix() + '/artifacts/orchestration'
        self.a['context'][0] = self.file(baseline_path + '/baseline_' + self.a['baseline'] + '.json',
                                     json.dumps(baseline, ensure_ascii=False, sort_keys=True,
                                                separators=(',', ':')).encode())
        self.save_task()
        snapshot = (root / self.binding['task_path']).read_bytes()
        for ident, scope in (('builder', self.prior_scope), ('promoter', self.promoter_scope),
                             ('publisher', self.scope + '/publications/' + FIXTURE_ID)):
            self.anchors[ident] = self.file(scope + '/admission.json', snapshot)
        self.exact_manifest = None
        self.part_rows = []
        self.records = {}
        self.prior_docs = []
        self.documents = []
        self.release_rows = []
        self.alias_rows = []
        self.old_register = self.json(self.p.ed.PILOT_ROOT + '/results.json',
                                      {'schema_version': 2, 'problem_id': 'observer-rest-projector',
                                       'version': 'fixture-r10', 'results': [self.draft]})
        self.old_source = self.unique({'schema_version': 2, 'owner': self.prior_binding})
        self.old_summary = {}
        for key, alias in alias_paths.items():
            payload = b'%PDF-old-' + key.encode() + b'\n'
            self.file(alias, payload, mode=0o640)
            self.old_summary[key] = self.file(f'{self.scope}/old-build/{key}.pdf', payload, mode=0o640)
        old_delivery = [{'id': key, 'outputs': [row]} for key, row in self.old_summary.items()]
        self.old_record = self.unique({'documents': old_delivery, 'owner': self.prior_binding,
                                      'manifest': self.old_source, 'state': 'accepted'})
        for ordinal, (work, alias) in enumerate(alias_paths.items(), 1):
            self.prior_docs.append(self.old_document(work, alias, self.old_summary[work]))
        self.before = self.old_pointer()
        for ordinal, (work, alias) in enumerate(alias_paths.items(), 1):
            self.new_member(work, alias, ordinal=ordinal, count=2 if ordinal == 1 else 1)
        self.prospective = self.pointer()
        self.request = self.request_for(self.prospective, self.release_rows, self.alias_rows)

    def old_document(self, work, alias, pdf):
        root = ed.PILOT_ROOT if self.target == self.p.PILOT else 'aether-flow-ontology'
        source = self.file(f'{root}/{work}.typ', f'= {work} <claim>\n'.encode())
        span = {'source': source, 'start_line': 1, 'end_line': 1, 'span_sha256': source['sha256']}
        label = self.unique({'claim': span})
        composition = self.unique({'schema_version': 2, 'document_id': work, 'entrypoint': source,
                                   'includes': [], 'bibliography': [], 'figures': [], 'templates': [],
                                   'fonts': [], 'packages': [], 'data': [], 'label_inventory': label})
        selected = {'document_id': work, 'record': self.old_record, 'manifest': self.old_source, 'pdf': pdf}
        if self.target == self.p.PILOT:
            return {'document_id': work, 'entrypoint': source, 'fragments': [],
                    'delivery': selected, 'composition': composition, 'formal_evidence': [],
                    'correspondence': [], 'channel': 'research_draft'}
        original = self.file(f'Verification/aether-initialization/research-records/original-pdfs/{work}.pdf',
                             b'%PDF-original')
        tex = self.file(f'{root}/{work}.tex', b'Historical source.\n')
        previous = self.file(f'{self.scope}/earliest-{work}.pdf', b'%PDF-earlier')
        return {'document_id': work, 'role': 'Fixture manuscript', 'role_source': span, 'audience': 'Physicists',
                'entrypoint': source, 'fragments': [], 'dependencies': [], 'original_pdf': original,
                'original_pdf_status': 'historical_unqualified', 'current_delivery': selected,
                'scientific_status': 'not_audited', 'build_status': 'current_compatible_build',
                'visual_status': 'every_page_reviewed_current', 'task_status': 'linked_target_local_execution',
                'distribution_status': 'unchanged_existing_distribution', 'pdf_path': alias,
                'original_source': tex, 'accepted_predecessor': previous, 'formal_coverage': self.operand,
                'correspondence': [], 'composition': composition}

    def researcher(self):
        return {'binding': self.binding, 'admission': self.anchors['publisher'],
                'baseline': self.a['baseline']}

    def old_pointer(self):
        if self.target == self.p.PILOT:
            self.prior_docs.append({**self.prior_docs[0], 'document_id': 'observer-rest-projector-incomplete-note',
                                    'delivery': None})
            old = {'schema_version': 2, 'schema': dict(zip(('path', 'sha256'), records.SCHEMAS['research'])),
                   'problem_id': 'observer-rest-projector', 'root': ed.PILOT_ROOT, 'version': 'fixture-r10',
                   'owner': self.researcher(), 'results': self.old_register, 'question': self.question,
                   'documents': self.prior_docs, 'related_work': None,
                   'update': {'mode': 'versioned_replace_preserve_prior', 'previous': []}}
            self.previous = self.json(self.p.PILOT_V2, old)
            return {'path': self.target, 'expected': 'absent'}
        template = json.loads((ROOT / self.p.FAMILY).read_bytes())
        if template['schema_version'] == 3:
            prior = template['previous_family']
            retained = ROOT / prior['path']
            assert sources.sha(retained) == prior['sha256']
            template = json.loads(retained.read_bytes())
        conventions = {key: self.operand if isinstance(val, dict) else val
                       for key, val in template['conventions'].items()}
        old = {**template, 'documents': self.prior_docs, 'shared_dependencies': [],
               'bibliography_evidence': self.operand, 'conventions': conventions,
               'overlap': {**template['overlap'], 'source': self.prior_docs[0]['role_source'],
                           'correspondence_review': self.operand}}
        body = native.encoded(old)
        self.previous = self.file(self.scope + '/prior-family.json', body)
        original = self.file(self.target, body, mode=0o640)
        return {**original, 'mode': 0o640}

    def new_member(self, work, alias, *, ordinal, count):
        old = self.prior_docs[ordinal - 1]
        old_pdf = self.old_summary[work]
        retained_pdf = self.file(f'{self.scope}/retained/{work}.pdf',
                                 (self.root / old_pdf['path']).read_bytes(), mode=0o640)
        predecessor = self.unique(builds._value('retained_edition', work_id=work,
            family_snapshot=self.previous, source_delivery=self.old_record, legacy_path=alias,
            installed_parts=self.table('installed_part', self.old_record, [
                {'position': 1, 'part_id': 'part-0001', 'pdf': retained_pdf,
                 'bytes': (self.root / retained_pdf['path']).stat().st_size, 'mode': 0o640}]),
            reading_guide=old['entrypoint'], status='historical'))
        kind = 'manuscript' if self.target == self.p.FAMILY else 'research_pilot'
        product = ed.package_root(kind, work, '2' * 32)
        composition = old['composition']
        companions = self.table('source', composition, [])
        explanation = self.unique({'question': self.unique(self.question)})
        stage = f'{self.prior_scope}/stage-{work}'
        declarations = [
            {'position': i, 'part_id': ed.part_identifier(i), 'title': f'Part {i}', 'composition': composition,
             'inputs': self.operand, 'label_inventory': self.operand, 'prerequisites': self.operand,
             'content_map': self.operand, 'destination': f'{product}/{ed.part_identifier(i)}.pdf'}
            for i in range(1, count + 1)]
        manifest = self.unique({'schema_version': 3, 'kind': 'edition_manifest',
            'schema': ed.schema_ref('artifact'), 'owner': self.prior_binding, 'work_kind': kind,
            'work_id': work, 'edition_id': '2' * 32, 'title': work, 'reader_profile': self.operand,
            'stage_root': stage, 'logical_composition': composition, 'explanation': explanation,
            'guide': old['entrypoint'], 'companions': companions, 'predecessor_edition': predecessor,
            'runtime_profile': self.operand, 'parts': self.table('part', composition, declarations)},
            scope=self.prior_scope)
        self.exact_manifest = self.exact_manifest or manifest
        results, ordered = [], []
        for row in declarations:
            pos, name = row['position'], row['part_id']
            payload = f'%PDF-reviewed-{work}-{pos}\n'.encode()
            pdf = self.file(f'{stage}/{name}/{name}.pdf', payload)
            part = self.json(f'{stage}/{name}/candidate.json', builds._value('part_candidate',
                owner=self.prior_binding, owner_admission=self.anchors['builder'], manifest=manifest,
                position=pos, part_id=name, declaration=self.unique(row),
                implementation=self.operand, runtime=self.operand, observed_inputs=self.operand,
                compile_run=self.operand, label_query_run=self.operand, pdf=pdf, pdf_bytes=len(payload),
                page_count=1, page_index=self.operand, accounting=self.operand,
                state='pending_review', failure=None))
            results.append({'position': pos, 'part_id': name, 'candidate': part})
            ordered.append({'position': pos, 'part_id': name, 'pdf': pdf})
        part_results = self.table('part_result', manifest, results)
        candidate = self.unique(builds._value('edition_candidate', owner=self.prior_binding,
            owner_admission=self.anchors['builder'], manifest=manifest, work_id=work, edition_id='2' * 32,
            part_results=part_results, accounting=self.operand), scope=self.prior_scope)
        package = self.unique(builds._value('review_package', manifest=manifest, candidate=candidate,
            reader_profile=self.operand, ordered_pdfs=self.table('ordered_pdf', candidate, ordered),
            guide=old['entrypoint'], companions=companions, declared_context=self.operand))
        note = self.file(f'{self.scope}/assessment-{work}.typ', b'= Fixture observation\n')
        span = {**self.draft['statement']['span']}
        locator = {'kind': 'source_span', 'span': span}
        findings = self.table('source', package, [])
        def assessment(function, coverage, *, prior=None):
            actor = {**self.prior_binding, 'actor': f'/fixture/{function}'}
            return self.unique(builds._value('review', function=function, package=package,
                candidate=candidate, reviewer=actor, admission=self.operand,
                role_reads={'agents_sha256': '1' * 64, 'role_sha256': '2' * 64, 'evidence': 'Mock role lineage.'},
                prior_review=prior, context_isolation=self.operand,
                coverage=self.table(function, package, coverage), findings=findings, note=note,
                corrections_rechecked=findings, disposition='passed', limitations=[]))
        reconstruction = assessment('reconstruction', [{'position': 1, 'locator': locator,
            'basis': 'paper', 'source': old['entrypoint'], 'account': note, 'finding': None}])
        fidelity = assessment('fidelity', [{'position': 1, 'locator': locator, 'check': 'Evidence fixture.',
            'evidence': note, 'finding': None, 'disposition': 'passed'}], prior=reconstruction)
        layout = assessment('layout', [{**pdf, 'page': 1, 'preview': self.operand,
            'observer': {**self.prior_binding, 'actor': '/fixture/layout'}, 'findings': note,
            'disposition': 'passed'} for pdf in ordered])
        internal = self.unique(builds._value('internal_acceptance', manager={**self.binding, 'actor': '/manager'},
            manager_admission=self.operand, package=package, candidate=candidate,
            reconstruction=reconstruction, fidelity=fidelity, layout=layout, criteria=self.operand))
        accepted = builds._value('accepted_edition', owner=self.promoter_binding,
            owner_admission=self.anchors['promoter'], manifest=manifest, work_id=work, edition_id='2' * 32,
            part_results=part_results, reconstruction=reconstruction, fidelity=fidelity, layout=layout,
            internal_acceptance=internal, reading_guide=old['entrypoint'], companions=companions)
        accepted_ref = self.unique(accepted, scope=self.promoter_scope)
        self.verdicts[accepted_ref['path']] = (manifest, accepted_ref)
        prepared = self.p.prepare_descriptor(self.binding, accepted_ref)
        self.part_rows.extend(declarations)
        self.records[work] = prepared
        self.release_rows.append({'position': ordinal, 'work_id': work, 'accepted_edition': accepted_ref,
                                  'expected_installed_descriptor': prepared['staged'],
                                  'predecessor_edition': predecessor})
        self.alias_rows.append({'position': ordinal, 'work_id': work, 'path': alias,
                                'expected_sha256': old_pdf['sha256'], 'mode': 0o640,
                                'candidate_pdf': ordered[0]['pdf'], 'predecessor_pdf': retained_pdf})
        if kind == 'research_pilot':
            selected = {k: v for k, v in old.items() if k != 'delivery'}
            selected.update(edition=prepared['selected'], explanation=explanation)
        else:
            fields = ed.schema('research')['family_document']['required']
            selected = {key: old[key] for key in fields if key in old}
            selected.update(current_edition=prepared['selected'], predecessor_edition=predecessor)
        self.documents.append(selected)

    def pointer(self):
        if self.target == self.p.PILOT:
            doc = self.documents[0]
            result = deepcopy(self.draft)
            result['document_id'] = ed.PILOT_WORK
            result['narrative'] = {'kind': 'typst_label', 'document_id': ed.PILOT_WORK, 'label': 'claim',
                'composition': doc['composition'], 'span': {'source': doc['entrypoint'], 'start_line': 1,
                    'end_line': 1, 'span_sha256': doc['entrypoint']['sha256']}}
            result['statuses']['build'] = 'linked_delivery_owner'
            result['statuses']['visual'] = {'state': 'every_page_reviewed', 'evidence': [self.operand]}
            ref = self.json(ed.PILOT_ROOT + '/results-v3.json',
                            {'schema_version': 2, 'problem_id': 'observer-rest-projector',
                             'version': 'fixture-r10', 'results': [result]})
            value = {'schema_version': 3, 'kind': 'research_manifest', 'schema': ed.schema_ref('research'),
                     'root': ed.PILOT_ROOT, 'problem_id': 'observer-rest-projector', 'version': 'fixture-r10',
                     'update': {'mode': 'versioned_replace_preserve_prior', 'previous': [self.previous]},
                     'owner': self.researcher(), 'results': ref, 'related_work': None,
                     'question': self.question, 'documents': self.documents}
        else:
            prior = self.read(self.previous)
            value = {key: prior[key] for key in ('root', 'role', 'family_id', 'conventions',
                                                 'overlap', 'bibliography_evidence')}
            value.update(schema_version=3, kind='family', schema=ed.schema_ref('research'),
                         version='fixture-r11', documents=self.documents, previous_family=self.previous,
                         publication_id=FIXTURE_ID, reading_guide=self.operand,
                         shared_dependencies=self.table('dependency', self.operand, []))
        return self.unique(value)

    def read(self, ref):
        return json.loads((self.root / ref['path']).read_bytes())

    def request_for(self, pointer, rows, aliases, *, claimed=None):
        args = {'publication_id': FIXTURE_ID, 'owner': self.binding, 'baseline': self.a['baseline'],
                'round': self.a['round'], 'target': self.target, 'expected_pointer': self.before,
                'family_candidate': pointer, 'release_set': self.table('release', pointer, rows),
                'aliases': self.table('alias', pointer, aliases)}
        approval = self.unique({'schema_version': 1, 'kind': 'edition_publication_approval',
                                **(claimed(args) if claimed else args)})
        self.approval = approval
        return self.unique(builds._value('publication_request', **args,
                            owner_admission=self.anchors['publisher'], internal_acceptance=approval))

    def gate(self, manifest, binding, accepted_ref):
        # Native reviews are independently established by the review owner. Use
        # the real typed acceptance reader here with simulated Task reviewer events.
        if binding != self.binding or self.verdicts.get(accepted_ref['path']) != (manifest, accepted_ref):
            raise sources.RecordError('fixture_current_review')
        self.review_calls.append(accepted_ref)
        value = ed.read_record(accepted_ref, 'accepted_edition', self.reads)
        ed.inspect_accepted_reviews(value, self.reads)
        return {'status': 'current', 'record': accepted_ref, 'accepted': value}


class LedgerFixture:
    def __init__(self, fixture, binding):
        self.fixture = fixture
        self.binding = binding
        self.completed = False
        self.task, self.o, self.orch, self.folder = fixture.task, fixture.o, fixture.orch, fixture.folder
        self.actor = self.o['assignments'][binding['assignment']]
        self.reads = fixture.reads
        if self.actor['native_id'] != binding['actor'] or binding['generation'] != self.o['generation']:
            raise sources.RecordError('fixture_native_binding')

    def stage(self, allowed):
        review._step(self.fixture.admitted, allowed)
        return self.fixture.root / self.fixture.scope

    def unchanged(self):
        pass

    def read_admissions(self):
        return nullcontext()

    def state(self, operation, *arguments):
        if operation != 'current_subtask':
            raise AssertionError(operation)
        return self.fixture.admitted

    def call(self, function, *arguments, **keywords):
        return self.orch.versioned(lambda task: function(*arguments, **keywords))(self.task)

    def historical(self, binding, admission):
        self.assert_ref(admission)
        return self.fixture.read(admission)

    def artifact(self, ref, actor):
        if ref != self.fixture.approval or actor != self.o['manager_id']:
            raise sources.RecordError('fixture_manager_approval')
        return 'fixture-approval', {'revision': self.task['revision'] + 1}

    def assert_ref(self, ref):
        sources.reference(ref)


class EditionPublication(fixtures.NativeRecordFixture):
    def setUp(self):
        super().setUp()
        self.stack = ExitStack()
        self.addCleanup(self.stack.close)
        collab = ROOT / admission_fixture.COLLAB / 'scripts'
        with patch.object(sys, 'path', [str(collab), *sys.path]):
            from collaboration_task import provider_buffers

            for source, data in provider_buffers(ROOT).items():
                path = self.root / Path(source).relative_to(ROOT)
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(data)
        self.provider = admission_fixture.copy_owner(self.root)
        orch = self.provider.orch
        completed = {'task_id': orch._EDITION_TASK, 'status': 'completed'}
        finished = {'stage': 'finished'}
        approved = orch._publication_evidence.approved_plan_ref(
            orch._EDITION_PLAN, completed, finished, 'result',
        )
        shutil.copy2(ROOT / approved['path'], self.root / orch._EDITION_PLAN['path'])
        archive = ROOT / orch._publication_evidence.retained_reader(completed, finished, 'result')
        shutil.copytree(archive / 'Roles', self.root / 'Roles', dirs_exist_ok=True)
        adapter = Path('.agents/skills/communication-physics-writing/references/lean-typst-publication.md')
        (self.root / adapter).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(archive / adapter, self.root / adapter)
        for relative, _ in ed.SCHEMAS.values():
            target = self.root / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(ROOT / relative, target)
        target = self.root / 'tools/physics/edition_publication.py'
        shutil.copy2(COMPANION, target)
        self.stack.enter_context(patch.dict(sys.modules))
        for module in (cli, ed, builds, native, review, delivery):
            self.stack.enter_context(patch.object(module, 'ROOT', self.root))
        self.pub = load_module('edition_publication', target)
        self.f = IsolatedRelease.__new__(IsolatedRelease)
        for module in (native, sources):
            self.stack.enter_context(patch.object(module, 'admitted_scope', lambda binding:
                                     self.root / self.f.o['assignments'][binding['assignment']]['fit']['writes'][0]))
        self.stack.enter_context(patch.object(native, 'task_record', lambda binding: self.f.task))
        self.stack.enter_context(patch.object(review, '_Ledger', lambda binding, **_: LedgerFixture(self.f, binding)))
        self.stack.enter_context(patch.object(review, 'inspect_accepted', lambda *args: self.f.gate(*args)))
        self.stack.enter_context(patch.object(native, 'freshness', return_value={'status': 'historical'}))
        self.stack.enter_context(patch.object(records, 'owner', lambda *a, **kw: self.f.a))
        self.stack.enter_context(patch.object(records, 'task_record', lambda binding: self.f.task))
        self.stack.enter_context(patch.object(ed, 'inspect_explanation', lambda ref, *a, **kw: self.f.read(ref)))

    def init(self, target):
        operand = {'path': self.source['path'], 'sha256': self.source['sha256']}
        self.f.__init__(self.root, self.provider, self.pub, operand, target, self.question, self.result)
        return self.f

    def run_cli(self, request=None):
        f = self.f
        command = ['build.py', 'publish', f.exact_manifest['path'], '--binding-json', json.dumps(f.binding),
                   '--publication-request', (request or f.request)['path']]
        out = StringIO()
        with patch.object(sys, 'argv', command), redirect_stdout(out):
            code = cli.main()
        return code, json.loads(out.getvalue())

    def stop(self, boundary):
        f = self.f
        through_facade = native._edition_delegate('edition_publication', 'publish')
        return through_facade(self.root / f.exact_manifest['path'], f.binding,
                              self.root / f.request['path'], stop_after=boundary)

    def read_current(self):
        f = self.f
        return delivery.freshness(self.root / f.exact_manifest['path'], f.prior_binding,
                                  checkpoint='final_delivery')

    def assert_retained(self, request):
        for row in self.f.alias_rows:
            exact = row['predecessor_pdf']
            ref = sources.reference(exact)
            self.assertEqual(sources.sha(ref), row['expected_sha256'])
            self.assertEqual(ref.stat().st_mode & 0o777, row['mode'])
        sources.reference(request['previous'])

    def worker_process(self, operation):
        context = get_context('fork')
        receive, send = context.Pipe(duplex=False)
        def run():
            send.send((os.getpid(), operation()))
        child = context.Process(target=run)
        child.start()
        send.close()
        try:
            self.assertTrue(receive.poll(25), 'isolated publication process did not return')
            pid, result = receive.recv()
            self.assertNotEqual(pid, os.getpid())
        finally:
            receive.close()
            child.join(1)
            if child.is_alive():
                child.terminate()
                child.join(3)
        self.assertEqual(child.exitcode, 0)
        return pid, result

    def test_pilot_part_and_pointer_gap_recover_through_fixed_facade(self):
        f = self.init(self.pub.PILOT)
        part_stop = self.stop('part_installed')
        self.assertEqual(part_stop['status'], 'publication_pending')
        self.assertEqual(part_stop['pointer'], {'path': self.pub.PILOT, 'expected': 'absent'})
        self.assertTrue((self.root / f.part_rows[0]['destination']).is_file())
        self.assertFalse((self.root / f.part_rows[1]['destination']).exists())
        self.assertEqual(f.read(part_stop['asset_set'])['purpose'], 'partial_observation')
        self.assert_retained(part_stop)

        pointer_stop = self.stop('pointer_replaced')
        journal = f.read(pointer_stop['journal'])
        self.assertEqual(journal['phase'], 'pointer_prepared')
        self.assertEqual(pointer_stop['pending'], {'operation': 'commit_pointer', 'path': self.pub.PILOT})
        self.assertEqual(pointer_stop['pointer']['sha256'], f.prospective['sha256'])
        self.assert_retained(pointer_stop)
        reader_pid, read = self.worker_process(self.read_current)
        self.assertEqual(read['status'], 'current', read)
        self.assertEqual(read['publication_state'], 'alias_synchronization_pending')
        self.assertEqual(read['journal'], pointer_stop['journal'])
        self.assertEqual(read['pending']['operation'], 'commit_pointer')
        self.assertEqual(read['editions'][ed.PILOT_WORK]['legacy_alias']['selected'], 'predecessor')
        self.assertEqual(read['editions'][ed.PILOT_WORK]['part_count'], 2)
        self.assertEqual(f.read(pointer_stop['journal']), journal)
        old = f.read(pointer_stop['previous'])
        self.assertIn('observer-rest-projector-incomplete-note', {row['document_id'] for row in old['documents']})

        writer_pid, (code, completed) = self.worker_process(self.run_cli)
        self.assertEqual(code, 0, completed)
        self.assertEqual(completed['status'], 'published')
        self.assertEqual(f.read(completed['journal'])['unit']['operation'], 'finish')
        self.assertEqual(f.read(completed['asset_set'])['journal'], completed['journal'])
        self.assertEqual(self.read_current()['publication_state'], 'published')
        self.assertEqual(self.run_cli(), (0, completed))
        self.assert_retained(completed)
        record = research.validate([self.pub.PILOT])
        self.assertEqual(record['results'][0]['statuses']['visual']['state'], 'every_page_reviewed')
        self.assertEqual(record['results'][0]['build_observation'], 'current')
        self.assertTrue(f.review_calls)
        retain('pilot-recovery', {
            'part_stop': part_stop, 'pointer_stop': pointer_stop, 'pure_read': read,
            'reader_pid': reader_pid, 'writer_pid': writer_pid, 'complete': completed,
            'partial_marker': f.read(part_stop['asset_set']), 'complete_marker': f.read(completed['asset_set']),
            'predecessors': f.alias_rows, 'prior_documents': [row['document_id'] for row in old['documents']],
            'linked_build': record['results'][0]['build_observation'],
        })

    def test_rejected_missing_and_mixed_release_preserves_all_old_bytes(self):
        f = self.init(self.pub.PILOT)
        missing = f.request_for(f.prospective, [], f.alias_rows)
        code, result = self.run_cli(missing)
        self.assertEqual(code, 78)
        self.assertIn(result['code'], ('edition_table_incomplete', 'publication_release_coverage'))
        ref = f.release_rows[0]['expected_installed_descriptor']
        installed = f.read(ref)
        rows = list(ed.iter_rows(installed['installed_parts'], ed._record_binding(ref)))
        rows[1]['pdf']['sha256'] = rows[0]['pdf']['sha256']
        altered = f.unique({**installed, 'installed_parts':
                           f.table('installed_part', installed['accepted_edition'], rows)})
        selection = {**f.records[ed.PILOT_WORK]['selected'], 'sha256': altered['sha256']}
        value = f.read(f.prospective)
        value['documents'][0]['edition'] = selection
        mixed = f.request_for(f.unique(value), [
            {**f.release_rows[0], 'expected_installed_descriptor': altered}], f.alias_rows)
        code, result = self.run_cli(mixed)
        self.assertEqual((code, result['code']), (78, 'publication_part_binding'))
        self.assertFalse((self.root / self.pub.PILOT).exists())
        self.assertFalse((self.root / f.part_rows[0]['destination']).exists())
        sources.reference(f.old_summary[ed.PILOT_WORK])
        retain('incomplete-mixed-rejected', {'mixed': result, 'fixed_pointer_absent': True})

    def test_rejected_decision_different_request_and_exact_third_alias_mode(self):
        f = self.init(self.pub.PILOT)
        valid_approval = f.approval
        wrong = f.request_for(f.prospective, f.release_rows, f.alias_rows,
                              claimed=lambda args: {**args, 'round': args['round'] + 1})
        code, rejected = self.run_cli(wrong)
        self.assertEqual((code, rejected['code']), (78, 'publication_release_approval'))
        f.approval = valid_approval
        accepted = f.release_rows[0]['accepted_edition']
        verdict = f.verdicts.pop(accepted['path'])
        code, rejected = self.run_cli()
        self.assertEqual((code, rejected['code']), (78, 'fixture_current_review'))
        f.verdicts[accepted['path']] = verdict
        gap = self.stop('pointer_replaced')
        alias = self.root / self.pub.PILOT_ALIAS
        alias.chmod(0o644)
        code, rejected = self.run_cli()
        self.assertEqual((code, rejected['code']), (78, 'publication_alias_third_state:' + self.pub.PILOT_ALIAS))
        self.assertEqual(f.read(gap['journal'])['phase'], 'pointer_prepared')
        self.assertEqual(self.read_current()['code'], 'publication_alias_third_state:' + self.pub.PILOT_ALIAS)
        alias.chmod(0o640)
        # A new exact approval for different request bytes cannot take over this ID.
        new_request = f.request_for(f.prospective, f.release_rows, f.alias_rows)
        code, rejected = self.run_cli(new_request)
        self.assertEqual((code, rejected['code']), (78, 'publication_journal_request_changed'))
        f.approval = valid_approval
        self.assertEqual(self.run_cli()[0], 0)
        retain('changed-request-rejected', {'blocked': rejected, 'pointer_gap': gap})

    def test_exclusive_first_pointer_refuses_late_file(self):
        f = self.init(self.pub.PILOT)
        install = self.pub._install_exclusive
        path = self.root / self.pub.PILOT
        def collide(temporary, destination):
            if destination == path:
                destination.write_bytes(b'late independent third version\n')
            return install(temporary, destination)
        with patch.object(self.pub, '_install_exclusive', collide):
            code, rejected = self.run_cli()
        self.assertEqual((code, rejected['code']), (78, 'publication_target_changed:' + self.pub.PILOT))
        self.assertEqual(path.read_bytes(), b'late independent third version\n')
        self.assertEqual((self.root / self.pub.PILOT_ALIAS).read_bytes(),
                         (self.root / f.old_summary[ed.PILOT_WORK]['path']).read_bytes())
        retain('late-file-rejected', rejected)

    def test_full_family_has_current_only_after_complete_parts_and_explicit_alias_sync(self):
        f = self.init(self.pub.FAMILY)
        old_digest = f.before['sha256']
        stop = self.stop('part_installed')
        self.assertEqual(stop['pointer']['sha256'], old_digest)
        self.assert_retained(stop)
        stop = self.stop('pointer_replaced')
        self.assertNotEqual(stop['pointer']['sha256'], old_digest)
        self.assertEqual(stop['pointer']['mode'], 0o640)
        opened = research.validate_family(self.pub.FAMILY)
        self.assertEqual(opened['publication_state'], 'alias_synchronization_pending')
        self.assertEqual(tuple(opened['editions']), tuple(records.FAMILY_OUTPUTS))
        self.assertTrue(all(row['legacy_alias']['selected'] == 'predecessor'
                            for row in opened['editions'].values()))
        code, published = self.run_cli()
        self.assertEqual(code, 0, published)
        reopened = research.validate_family(self.pub.FAMILY)
        self.assertEqual(reopened['publication_state'], 'published')
        self.assertEqual(reopened['editions']['aether-flow-foundations']['part_count'], 1)
        self.assertEqual(reopened['editions']['aether-flow-ontology']['part_count'], 2)
        self.assertTrue(all(row['legacy_alias']['selected'] == 'selected'
                            for row in reopened['editions'].values()))
        checkpoint = f.read(f.read(published['asset_set'])['coverage'])
        self.assertEqual(checkpoint['next_position'], 20)
        self.assert_retained(published)
        retain('family-recovery', {'old_pointer': f.before, 'pending': opened, 'selected': reopened,
                                   'complete': published, 'coverage': checkpoint,
                                   'marker': f.read(published['asset_set'])})

    def test_exact_durable_commit_leaf_repairs_the_head_on_resume(self):
        f = self.init(self.pub.PILOT)
        before = self.stop('pointer_replaced')
        atomic = native.atomic
        orphan = {}
        def stop_head(path, value):
            latest = value['latest']
            if f.read(latest)['unit']['operation'] == 'commit_pointer':
                orphan.update(latest)
                raise OSError('isolated stop after commit leaf fsync')
            return atomic(path, value)
        with patch.object(native, 'atomic', stop_head):
            code, held = self.run_cli()
        self.assertEqual((code, held['code']), (78, 'isolated stop after commit leaf fsync'))
        self.assertEqual(f.read(orphan)['previous'], before['journal'])
        self.assertEqual(self.read_current()['journal'], before['journal'])
        code, completed = self.run_cli()
        self.assertEqual(code, 0, completed)
        current = completed['journal']
        while current != orphan:
            current = f.read(current)['previous']
            self.assertIsNotNone(current)
        retain('orphan-commit-recovery', {'selected_before': before, 'durable_leaf': orphan,
                                          'complete': completed})


if __name__ == '__main__':
    unittest.main(verbosity=2)
