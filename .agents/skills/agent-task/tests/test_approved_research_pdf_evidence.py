"""Test the Task PDF rule in scratch. AETHER_RESEARCH_PDF_EVIDENCE_ROOT selects the full C6/C7 archive."""
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import shutil
import tempfile
import unittest


SKILL = Path(__file__).resolve().parents[1]
PROJECT = next((parent for parent in SKILL.parents if (parent / 'ontology.yaml').is_file()), SKILL.parents[2])
ARCHIVE = os.environ.get('AETHER_RESEARCH_PDF_EVIDENCE_ROOT')
ROOT = Path(ARCHIVE).resolve() if ARCHIVE else PROJECT
OWNER = Path('.agents/skills/agent-task/scripts')
RELEASE = ROOT / 'Verification/research-pdf-evidence-2m/2026-12-03'
BUNDLE = ROOT / 'Verification/magnetized-affine-clock-comparison/TASK-20261202-FFDE31F1/manager/normal-event-replay-bundle-r109.json'
R109 = 'd543aafe1153126b90e66752a74dbf3a1671d83d6d258760ac8164ae7e78c188'


def load_json(path):
    return json.loads(path.read_bytes())


def digest(content):
    return hashlib.sha256(content).hexdigest()


def pinned(root, ref):
    raw = (root / ref['path']).read_bytes()
    if digest(raw) != ref['sha256']:
        raise ValueError('Qualification input changed: ' + ref['path'])
    return json.loads(raw)


def paper_bytes(size):
    """A one-page PDF with a bounded whitespace gap preceding its cross-reference table."""
    data = bytearray(b'%PDF-1.4\n')
    offsets = []
    for number, obj in enumerate((b'<< /Type /Catalog /Pages 2 0 R >>',
                                  b'<< /Type /Pages /Count 1 /Kids [3 0 R] >>',
                                  b'<< /Type /Page /Parent 2 0 R /MediaBox [0 0 36 36] >>'), 1):
        offsets.append(len(data))
        data.extend(f'{number} 0 obj\n'.encode() + obj + b'\nendobj\n')
    table = b'xref\n0 4\n0000000000 65535 f \n'
    table += b''.join(f'{offset:010d} 00000 n \n'.encode() for offset in offsets)
    table += b'trailer\n<< /Size 4 /Root 1 0 R >>\nstartxref\n'
    trailer = b'\n%%EOF\n'
    location = size - len(table) - 10 - len(trailer)
    return bytes(data) + b'\n' * (location - len(data)) + table + f'{location:010d}'.encode() + trailer


class ArticleFixture:
    """Independent synthetic identities and artifacts, written into a distinct temporary project."""
    def __init__(self, root, owner, size, *, content=None, change_reviews=None):
        self.root, self.owner = root, owner
        slug, edition = 'vacuum-standing-wave', 'edition-blue'
        scope, build = 'Research/Problems/' + slug, 'Verification/wave-final'
        self.folder = root / 'Tasks/Task-wave-study-2099-01-01--ABCDEF01'
        self.folder.mkdir(parents=True)
        self.task = {'task_id': 'TASK-20990101-ABCDEF01', 'folder_name': self.folder.name, 'schema_version': 2}
        self.o = {'manager_id': 'chair', 'execution_id': 'exec-wave', 'generation': 1, 'version': 1,
                  'stage': 'active', 'writer': '/root/chair', 'bootstrap': '/root', 'events': [], 'assignments': {},
                  'subtasks': {'study': {'digest': 'a' * 64, 'round': 1, 'verified': []}}}
        self.task['orchestration'] = self.o
        self.put('project.json', {'project_id': 'sys4ai-the-aether-flow'})
        for aid, function, grants in [('chair', 'manager', ['Verification/chair']), ('writer', 'implementer', [scope, build]),
                                      ('fresh', 'worker', ['Verification/fresh']), ('fidelity', 'reviewer', ['Verification/fidelity']),
                                      ('science', 'senior', ['Verification/science'])]:
            actor = '/root/chair' if aid == 'chair' else '/root/chair/' + aid
            role = {'role_sha256': 'b' * 64, 'agents_sha256': 'c' * 64}
            self.o['assignments'][aid] = {
                'assignment_id': aid, 'function': function, 'fit': {'writes': grants}, 'context': [], 'observations': [],
                'native_id': actor, 'role_reads': role.copy(), 'role': role, 'generation': 1,
                'native_receipt': {'tool': 'collaboration.spawn_agent', 'result': {'task_name': actor}},
                'state': 'active' if aid == 'chair' else 'completed', 'subtask_id': 'study', 'round': 1,
                'baseline': 'a' * 64, 'acceptance_id': 'science-ok'}
        binding = {'task_path': (self.folder.relative_to(root) / 'task.json').as_posix(), 'actor': '/root/chair/writer',
                   'assignment': 'writer', 'generation': 1, 'execution': 'exec-wave'}
        contents = paper_bytes(size) if content is None else content
        self.pdf = self.put(scope + '/article.pdf', contents)
        native_pdf = self.put(build + '/delivery/edition/article.pdf', contents)
        entry = self.put(scope + '/article.typ', b'= Standing wave\n')
        manifest = self.put(build + '/manifest.json', {'schema_version': 2, 'owner': binding, 'delivery_root': build + '/delivery',
                            'documents': [{'owner': 'writer', 'id': slug, 'canonical_pdf': self.pdf['path']}]})
        native = self.put(build + '/delivery/edition/accepted.json', {'kind': 'native_delivery', 'state': 'accepted',
                          'owner': binding, 'manifest': manifest, 'documents': [{'id': slug, 'outputs': [native_pdf]}]})
        pointer = self.put(build + '/delivery/current.json', {'record': native, 'manifest': manifest,
                           'state': 'current', 'latest_failure': None})
        inspection = self.put('Verification/chair/science.json', {'status': 'accepted'})
        accepted = {'acceptance_id': 'science-ok', 'synthesis_id': 'synthesis', 'inspection': [inspection]}
        self.o['acceptances'] = {'science-ok': accepted}
        self.o['syntheses'] = {'synthesis': {'assignment_id': 'science', 'baseline': 'a' * 64, 'round': 1}}
        revision = self.event('acceptance.record', accepted)
        science = {'id': 'science-ok', 'inspection': inspection, 'task_revision': revision}
        first = self.put('Verification/fresh/first.json', {'first_account': True})
        reading = {'actor': '/root/chair/fresh', 'article': self.pdf, 'edition': edition,
                   'scientific_disposition': 'Resolved after checking the printed article.'}
        fidelity = {'actor': '/root/chair/fidelity', 'paper': self.pdf, 'edition': edition, 'verdict': 'passed'}
        if change_reviews:
            change_reviews(reading, fidelity)
        reader = self.put('Verification/fresh/review.json', reading)
        judge = self.put('Verification/fidelity/review.json', fidelity)
        self.observed('fresh', [reader])
        self.observed('fidelity', [judge])
        approval = self.put('Verification/chair/approved.json', {'kind': 'local_scientific_article_acceptance',
                            'accepted_local_research_draft': True, 'manager': '/root/chair', 'task': self.task['task_id'],
                            'execution': 'exec-wave', 'generation': 1, 'edition': edition, 'scientific_acceptance': 'science-ok',
                            'science_acceptance_inspection': inspection, 'native_delivery': native,
                            'fixed_edition_core': [self.pdf, entry], 'unresolved_material_findings': [],
                            'reader_first': first, 'reader_current_affected_review': reader, 'technical_fidelity': judge,
                            'current_native_final_check': {'checkpoint': 'final_delivery', 'status': 'current', 'record': native}})
        self.o['assignments']['writer']['context'] = [approval]
        self.event('assignment.inputs', {'assignment_id': 'writer', 'context': [approval]})
        self.delivery = {'kind': 'qualified_local_research_delivery', 'status': 'accepted_local_research_draft', 'article_id': slug,
                         'edition': edition, 'pdf': self.pdf, 'entrypoint': entry, 'local_acceptance': approval,
                         'scientific_acceptance': science, 'binding': binding, 'current_pointer': pointer, 'validator_status': 'current',
                         'validation_checkpoint': 'final_delivery', 'unresolved_material_findings': [],
                         'delivery': {'document_id': slug, 'manifest': manifest, 'record': native, 'pdf': native_pdf},
                         'final_reader': {'observer': '/root/chair/fresh', 'status': 'passed', 'pdf': self.pdf,
                                          'edition': edition, 'first_account': first, 'affected_recheck': reader},
                         'final_technical_fidelity': {'observer': '/root/chair/fidelity', 'status': 'passed', 'pdf': self.pdf,
                                                      'edition': edition, 'report': judge}}
        release = self.put(scope + '/delivery.json', self.delivery)
        self.observed('writer', [self.pdf, release])
        self.result = {'assignment_id': 'writer', 'result_id': 'wave-report', 'baseline': 'a' * 64,
                       'round': 1, 'acceptance_id': 'science-ok', 'changes': [self.pdf, entry, release]}

    def put(self, path, data):
        raw = data if isinstance(data, bytes) else json.dumps(data, sort_keys=True, ensure_ascii=False).encode()
        location = self.root / path
        location.parent.mkdir(parents=True, exist_ok=True)
        location.write_bytes(raw)
        return {'path': path, 'sha256': digest(raw)}

    def event(self, kind, data):
        revision = len(self.o['events']) + 1
        event = {'event_id': f'event-{revision}', 'generation': 1, 'execution_id': 'exec-wave',
                 'actor': self.o['writer'], 'kind': kind, 'data': data}
        self.o['events'].append({**event, 'revision': revision, 'sha256': self.owner.hash_json(event)})
        return revision

    def observed(self, aid, changes):
        participant = self.o['assignments'][aid]
        observation = {'receipt': {'tool': 'collaboration.list_agents', 'result': {'agents': [
            {'agent_name': participant['native_id'], 'agent_status': {'completed': 'Returned assigned evidence.'}}]}},
            'changes': changes}
        participant['observations'].append(observation)
        self.event('assignment.observe', {'assignment_id': aid, **observation})

    def check(self):
        self.owner.evidence_list([self.pdf], self.root, True, research=(self.task, self.o, self.folder, (self.result,)))


class ApprovedResearchPDFTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        # An uninstalled candidate contains the two changed modules. Overlay these on the signed companion in scratch.
        scratch = tempfile.TemporaryDirectory()
        cls.addClassCleanup(scratch.cleanup)
        base = Path(scratch.name)
        for name in ('orchestration_state.py', 'publication_evidence.py'):
            shutil.copyfile(SKILL / 'scripts' / name, base / name)
        companion = SKILL / 'scripts/native_observations.py'
        if not companion.is_file():
            companion = PROJECT / OWNER / 'native_observations.py'
        shutil.copyfile(companion, base / 'native_observations.py')
        spec = importlib.util.spec_from_file_location('tested_approved_research_pdf_owner', base / 'orchestration_state.py')
        cls.owner = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(cls.owner)

    def archive_files(self, *paths):
        missing = [str(path) for path in paths if not path.is_file()]
        if missing:
            message = 'Requires the immutable C6/C7 qualification archive, missing ' + missing[0]
            if ARCHIVE:
                self.fail(message)
            self.skipTest(message)

    def archived_delivery(self, article):
        path = ROOT / 'Research/Problems' / article / 'delivery.json'
        self.archive_files(path)
        d = load_json(path)
        self.archive_files(ROOT / d['binding']['task_path'], *(ROOT / ref['path'] for ref in (
            d['local_acceptance'], d['scientific_acceptance']['inspection'], d['final_reader']['affected_recheck'],
            d['final_reader']['first_account'], d['final_technical_fidelity']['report'], d['delivery']['record'],
            d['delivery']['manifest'], d['delivery']['pdf'], d['current_pointer'], d['pdf'])))
        return d

    def basis(self):
        self.archive_files(RELEASE / 'scope/task-r109.json', BUNDLE)
        self.archived_delivery('magnetized-affine-clock-comparison')
        raw = (RELEASE / 'scope/task-r109.json').read_bytes()
        self.assertEqual(digest(raw), R109)
        task = json.loads(raw)
        bundle = load_json(BUNDLE)
        self.assertEqual(bundle['task']['sha256'], R109)
        return task, ROOT / 'Tasks' / task['folder_name'], [pinned(ROOT, ref) for ref in bundle['events']]

    def predicate(self, task, folder, result, pdf, record=None):
        owner = self.owner
        return owner._publication_evidence.approved_research_pdf(
            pdf, ROOT, task, task['orchestration'], folder, (result,), record=record or owner._edition_json,
            read=owner._edition_read, need=owner.need, receipt=owner.receipt, hash_json=owner.hash_json)

    def test_real_events_and_retained_owner(self):
        task, folder, events = self.basis()
        for event in events:
            orch, writes = self.owner.apply(task, event, ROOT, folder)
            self.assertEqual(writes, [])
            task['orchestration'], task['revision'] = orch, task['revision'] + 1
        self.assertEqual(task['revision'], 111)
        self.assertEqual(self.owner.verified_current(orch, 'science', task, ROOT, folder), events[-1]['data'])

    def test_pdf_in_checks_inspection_and_completed_delivery(self):
        task, folder, events = self.basis()
        pdf = load_json(ROOT / 'Research/Problems/magnetized-affine-clock-comparison/delivery.json')['pdf']
        events[0]['data']['checks'].append(pdf)
        events[1]['data']['inspection'].append(pdf)
        finish = {**events[-1], 'event_id': 'qualification-finish-selected-pdf', 'kind': 'execution.finish',
                  'data': {'outcome': 'delivered', 'inspection': [pdf], 'criteria': [
                      {'criterion': c, 'evidence': 'Isolated verification of the already reviewed article.'}
                      for c in task['definition_of_done']]}}
        for event in [*events, finish]:
            orch, changes = self.owner.apply(task, event, ROOT, folder)
            self.assertEqual(changes, [])
            task['orchestration'], task['revision'] = orch, task['revision'] + 1
        self.assertEqual(orch['stage'], 'finished')
        self.assertEqual(self.owner.verified_current(orch, 'science', task, ROOT, folder), events[-1]['data'])

    def test_previous_paper_and_normal_bound(self):
        delivery = self.archived_delivery('vacuum-chronology-clock-rigidity')
        folder = (ROOT / delivery['binding']['task_path']).parent
        task = load_json(folder / 'task.json')
        pdf = delivery['pdf']
        result = next(r for r in task['orchestration']['results'].values() if pdf in r['changes'])
        self.assertEqual((ROOT / pdf['path']).stat().st_size, 249395)
        self.owner.evidence(pdf, ROOT)
        self.assertTrue(self.predicate(task, folder, result, pdf))

    def test_exact_sizes_on_independently_bound_native_and_public_files(self):
        for size in (250_000, 250_001, 1_999_999, 2_000_000, 2_000_001):
            with self.subTest(size=size), tempfile.TemporaryDirectory() as tmp:
                fixture = ArticleFixture(Path(tmp), self.owner, size)
                self.assertEqual((fixture.root / fixture.pdf['path']).stat().st_size, size)
                if size <= 250_000:
                    self.owner.evidence(fixture.pdf, fixture.root)
                else:
                    with self.assertRaises(self.owner.OrchestrationError):
                        self.owner.evidence(fixture.pdf, fixture.root)
                if size <= 2_000_000:
                    fixture.check()
                else:
                    with self.assertRaises(self.owner.OrchestrationError) as caught:
                        fixture.check()
                    self.assertEqual(caught.exception.code, 'ORCH_EDITION_ASSET')

    def test_missing_approval_or_non_pdf(self):
        with tempfile.TemporaryDirectory() as tmp:
            fixture = ArticleFixture(Path(tmp), self.owner, 250_001)
            fixture.o['assignments']['writer']['context'].clear()
            with self.assertRaises(self.owner.OrchestrationError) as caught:
                fixture.check()
            self.assertEqual(caught.exception.code, 'ORCH_RESEARCH_PDF')
            ordinary = fixture.put('Research/Problems/vacuum-standing-wave/report.txt', b'x' * 250_001)
            fixture.result['changes'].append(ordinary)
            with self.assertRaises(self.owner.OrchestrationError) as caught:
                self.owner.evidence_list([ordinary], fixture.root, research=(fixture.task, fixture.o, fixture.folder, (fixture.result,)))
            self.assertEqual(caught.exception.code, 'ORCH_FILE')

    def test_separate_reviewers_must_approve_the_primary_subject(self):
        for field in ('reader subject', 'technical subject', 'reader rejection', 'technical rejection',
                      'technical verdict missing', 'wrong actor'):
            def change(reader, technical):
                if field.endswith('subject'):
                    doc, key = (reader, 'article') if field.startswith('reader') else (technical, 'paper')
                    doc['supplementary_comparison'] = [doc[key]]
                    doc[key] = {**doc[key], 'sha256': 'b' * 64}
                elif field == 'reader rejection':
                    reader['scientific_disposition'] = 'rejected'
                elif field == 'technical rejection':
                    technical['status'] = 'failed'
                elif field == 'technical verdict missing':
                    del technical['verdict']
                else:
                    technical['actor'] = reader['actor']
            with self.subTest(field=field), tempfile.TemporaryDirectory() as tmp:
                fixture = ArticleFixture(Path(tmp), self.owner, 250_001, change_reviews=change)
                with self.assertRaises(self.owner.OrchestrationError) as caught:
                    fixture.check()
                self.assertEqual(caught.exception.code, 'ORCH_RESEARCH_PDF')

    def test_completed_native_returns_and_current_scientific_acceptance(self):
        for missing in ('fresh', 'fidelity', 'writer', 'current science'):
            with self.subTest(missing=missing), tempfile.TemporaryDirectory() as tmp:
                fixture = ArticleFixture(Path(tmp), self.owner, 250_001)
                if missing == 'current science':
                    newer = {**fixture.o['acceptances']['science-ok'], 'acceptance_id': 'superseding-science'}
                    fixture.o['acceptances'][newer['acceptance_id']] = newer
                    fixture.event('acceptance.record', newer)
                else:
                    fixture.o['events'] = [e for e in fixture.o['events'] if not
                                           (e['kind'] == 'assignment.observe' and e['data']['assignment_id'] == missing)]
                with self.assertRaises(self.owner.OrchestrationError) as caught:
                    fixture.check()
                self.assertEqual(caught.exception.code, 'ORCH_RESEARCH_PDF')

    def test_header_and_native_public_integrity(self):
        with tempfile.TemporaryDirectory() as tmp:
            fixture = ArticleFixture(Path(tmp), self.owner, 250_001, content=b'plain' * 50_001)
            with self.assertRaises(self.owner.OrchestrationError) as caught:
                fixture.check()
            self.assertEqual(caught.exception.code, 'ORCH_EDITION_ASSET')
        with tempfile.TemporaryDirectory() as tmp:
            fixture = ArticleFixture(Path(tmp), self.owner, 250_001)
            native = fixture.root / fixture.delivery['delivery']['pdf']['path']
            native.write_bytes(native.read_bytes() + b' ')
            with self.assertRaises(self.owner.OrchestrationError) as caught:
                fixture.check()
            self.assertEqual(caught.exception.code, 'ORCH_EVIDENCE_CHANGED')

    def test_review_is_for_the_selected_paper_and_passes(self):
        task, folder, events = self.basis()
        d = load_json(ROOT / 'Research/Problems/magnetized-affine-clock-comparison/delivery.json')
        for section, field, subject in [('final_reader', 'affected_recheck', 'article'),
                                        ('final_technical_fidelity', 'report', 'paper')]:
            reviewer_ref = d[section][field]
            for change in ('different paper', 'nonpassing', 'incomplete technical verdict', 'wrong actor'):
                if change == 'incomplete technical verdict' and section != 'final_technical_fidelity':
                    continue
                def variant(root, ref, **kwargs):
                    doc = self.owner._edition_json(root, ref, **kwargs)
                    if ref == reviewer_ref:
                        if change == 'different paper':
                            doc['supplementary'] = [doc[subject]]
                            doc[subject] = {**doc[subject], 'sha256': 'a' * 64}
                        elif change == 'nonpassing':
                            doc['scientific_disposition' if section == 'final_reader' else 'status'] = 'rejected'
                        elif change == 'incomplete technical verdict':
                            for key in ('verdict', 'passed', 'accepted', 'technical_verdict', 'status'):
                                doc.pop(key, None)
                        else:
                            doc['actor'] = d['binding']['actor']
                    return doc
                with self.subTest(section=section, change=change), self.assertRaises(self.owner.OrchestrationError) as caught:
                    self.predicate(task, folder, events[0]['data'], d['pdf'], record=variant)
                self.assertEqual(caught.exception.code, 'ORCH_RESEARCH_PDF')


if __name__ == '__main__':
    unittest.main()
