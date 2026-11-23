"""Native lifecycle guards and retained historical checks; no corpus builds."""
from contextlib import redirect_stdout
import copy
import hashlib
from io import StringIO
from importlib.util import find_spec
import json
import os
from pathlib import Path
import sys
import tempfile
from threading import Event
import time
from types import SimpleNamespace
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'tools/physics'))
from validate_delivery import DeliveryError, embedded_bibliography, validate_review
from source_records import local_path, RecordError
from build import unchanged_document
from run_confined import scratch_usage, clear_scratch, ConfinementError


class ChangedDeliveryAdapter(unittest.TestCase):
    def test_exact_embedded_bibliography_and_review_version(self):
        source = ROOT / 'aether-flow-ontology/aether_flow_ontology.tex'
        raw = source.read_bytes(); lines = raw.splitlines(keepends=True)
        row = {'path': 'document.bib', 'source': {
            'path': str(source.relative_to(ROOT)), 'sha256': hashlib.sha256(raw).hexdigest(),
            'start_line': 6, 'end_line': 80,
            'span_sha256': hashlib.sha256(b''.join(lines[5:80])).hexdigest()}}
        self.assertEqual(embedded_bibliography(row),
                         (ROOT / 'aether-flow-ontology/aether_flow_manuscript-sets/TeX/shared/references.bib').read_bytes())
        changed = copy.deepcopy(row); changed['source']['span_sha256'] = '0' * 64
        with self.assertRaisesRegex(DeliveryError, 'generated_span_changed'):
            embedded_bibliography(changed)
        # This is only a gate assertion. These hashes do not claim a built or viewed PDF.
        record = {'documents': [{'id': 'gate-check', 'outputs': [{'sha256': 'a' * 64}],
                                'page_count': 2, 'page_previews': [{'sha256': 'b' * 64}, {'sha256': 'c' * 64}]}]}
        review = {'candidate_record_sha256': 'd' * 64, 'reviewer': 'unit gate assertion',
                  'method': 'test data, no visual observation', 'documents': [{
                      'id': 'gate-check', 'pdf_sha256': 'a' * 64,
                      'page_preview_sha256': ['b' * 64, 'c' * 64], 'pages_inspected': [1, 2],
                      'material_clipping': False, 'context_sufficient': True, 'findings': 'Gate test only.'}]}
        self.assertTrue(validate_review(record, review, 'd' * 64))
        with self.assertRaisesRegex(DeliveryError, 'layout_review_version'):
            validate_review(record, review, 'e' * 64)
        review['documents'][0]['pages_inspected'] = [1]
        with self.assertRaisesRegex(DeliveryError, 'layout_review_failed_or_incomplete'):
            validate_review(record, review, 'd' * 64)

    def test_publication_parent_rejects_symlink(self):
        work = ROOT / 'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/work/G5-NATIVE-DELIVERY'
        with tempfile.TemporaryDirectory(prefix='publication-path-', dir=work) as temporary:
            base = Path(temporary)
            (base / 'outside').mkdir()
            (base / 'publications').symlink_to(base / 'outside', target_is_directory=True)
            with self.assertRaisesRegex(RecordError, 'symlink'):
                # This is the same pre-mkdir expression used by publish().
                local_path(base / 'publications' / ('a' * 64))
            self.assertEqual(list((base / 'outside').iterdir()), [])

    def test_resume_selects_only_exact_unchanged_document(self):
        path = 'aether-flow-ontology/aether_flow_ontology.tex'
        declaration = {'id': 'source-version-gate', 'source_version': 'retained'}
        document = {'document_contract': declaration, 'sources': [{
            'path': path, 'sha256': hashlib.sha256((ROOT / path).read_bytes()).hexdigest()}]}
        self.assertTrue(unchanged_document(document, copy.deepcopy(declaration)))
        self.assertFalse(unchanged_document(document, dict(declaration, source_version='changed')))
        changed = copy.deepcopy(document); changed['sources'][0]['sha256'] = '0' * 64
        self.assertFalse(unchanged_document(changed, declaration))

    def test_biber_scratch_inventory_and_cleanup(self):
        work = ROOT / 'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/work/G5-NATIVE-DELIVERY'
        with tempfile.TemporaryDirectory(prefix='scratch-guard-v7-', dir=work) as temporary:
            scratch = Path(temporary) / 'scratch'; scratch.mkdir()
            nested = scratch / 'temporary'; nested.mkdir()
            (nested / 'input').write_bytes(b'1234')
            self.assertEqual(scratch_usage(scratch), {'entries': 2, 'bytes': 4})
            with self.assertRaisesRegex(ConfinementError, 'scratch_entry_limit'):
                scratch_usage(scratch, entry_limit=1)
            link = scratch / 'alias'; link.symlink_to(nested, target_is_directory=True)
            with self.assertRaisesRegex(ConfinementError, 'scratch_alias'):
                scratch_usage(scratch)
            link.unlink(); clear_scratch(scratch)
            self.assertFalse(scratch.exists())


class NativeDeliveryGuards(unittest.TestCase):
    """Deterministic record/recovery cases, not real admission or page review."""
    def setUp(self):
        import native_delivery as delivery
        self.delivery = delivery
        self.temporary = tempfile.TemporaryDirectory(prefix='native-gates-', dir=
            ROOT / 'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/work/G5-NATIVE-DELIVERY')
        self.folder = Path(self.temporary.name)
        self.addCleanup(self.temporary.cleanup)

    def test_exact_declared_source_and_logical_path(self):
        d = self.delivery
        first = self.folder / 'first.data'; second = self.folder / 'second.data'
        first.write_bytes(b'identical fixture bytes'); second.write_bytes(first.read_bytes())
        source = self.folder / 'sources'; source.mkdir(); staged = source / 'first.data'; staged.write_bytes(first.read_bytes())
        declaration = {'dependencies': [{'source': d.ref(first), 'logical_path': 'first.data', 'role': 'data'}]}
        bundle = [{'original': d.ref(first), 'staged': d.ref(staged), 'role': 'data'}]
        self.assertEqual(d._source_bundle(bundle, declaration, source), [d.ref(staged)])
        swapped = copy.deepcopy(bundle); swapped[0]['original'] = d.ref(second)
        with self.assertRaisesRegex(RecordError, 'staged_source_declaration_binding'):
            d._source_bundle(swapped, declaration, source)
        changed = copy.deepcopy(declaration); changed['dependencies'][0]['logical_path'] = 'elsewhere.data'
        with self.assertRaisesRegex(RecordError, 'staged_source_declaration_binding'):
            d._source_bundle(bundle, changed, source)

    def test_labels_require_exact_unique_observations(self):
        d = self.delivery; inventory = {'labels': [{'label': 'claim-one'}, {'label': 'claim-two'}]}
        good = [{'label': 'claim-one', 'matches': 1}, {'label': 'claim-two', 'matches': 1}]
        self.assertEqual(d.query_result(json.dumps(good), inventory), good)
        for count in (0, 2, True):
            bad = copy.deepcopy(good); bad[1]['matches'] = count
            with self.assertRaisesRegex(RecordError, 'rendered_label_not_unique'):
                d.query_result(json.dumps(bad), inventory)

    def test_declared_limits_cannot_select_unenforced_smaller_caps(self):
        import native_pdf
        d = self.delivery
        native = dict(native_pdf.LIMITS, observed_processes=16, staging_output_bytes=256 << 20)
        exact = {'total_milliseconds': 300000, 'memory_bytes': 4 << 30, 'processes': 16,
                 'diagnostic_bytes': 65536, 'staging_output_bytes': 128 << 20}
        with patch('run_confined.native_profile', return_value={'limits': native}), \
             patch('native_pdf.profile', return_value={'limits': native_pdf.LIMITS}):
            self.assertEqual(d._limits({'limits': exact}, {'native_profile': {}, 'pdf_profile': {}}), exact)
            for key in exact:
                bad = dict(exact); bad[key] = 1
                with self.assertRaisesRegex(RecordError, 'unsupported_delivery_limits'):
                    d._limits({'limits': bad}, {'native_profile': {}, 'pdf_profile': {}})
        row = {'elapsed_seconds': 1, 'peak_sampled_rss_bytes': 1024, 'peak_sampled_processes': 1,
               'peak_sampled_staging_bytes': 1024, 'stdout': '', 'stderr': ''}
        d._run_limits(row, exact)
        row['peak_sampled_staging_bytes'] = (128 << 20) + 1
        with self.assertRaisesRegex(RecordError, 'declared_delivery_limit_exceeded'): d._run_limits(row, exact)

    def test_exact_all_page_review_binding(self):
        d = self.delivery
        fake = lambda n: {'path': 'fixture-' + n + '.data', 'sha256': hashlib.sha256(n.encode()).hexdigest()}
        pages = [fake('page1'), fake('page2')]; candidate = fake('candidate'); pdf = fake('pdf')
        record = {'documents': [{'id': 'fixture', 'outputs': [pdf], 'page_count': 2, 'page_previews': pages}]}
        review = {'schema_version': 1, 'candidate': candidate, 'reviewer': 'unit fixture', 'method': 'No visual observation claimed',
                  'documents': [{'id': 'fixture', 'pdf': pdf, 'pages': pages, 'pages_inspected': [1, 2],
                                 'context_sufficient': True, 'material_clipping': False, 'findings': 'Gate fixture only'}]}
        self.assertTrue(d.validate_review(record, review, candidate))
        for field, value in [('pages_inspected', [1]), ('pages', list(reversed(pages))), ('material_clipping', True)]:
            bad = copy.deepcopy(review); bad['documents'][0][field] = value
            with self.assertRaisesRegex(RecordError, 'layout_review_incomplete'): d.validate_review(record, bad, candidate)

    def test_document_total_includes_all_three_native_durations(self):
        d = self.delivery; limits = {'total_milliseconds': 300000}
        d._document_duration(250000, [{'elapsed_seconds': n} for n in (80, 80, 80)], limits)
        for elapsed, durations in [(300000, (101, 101, 101)), (100000, (40, 40, 40)), (300001, (1, 1, 1))]:
            with self.assertRaisesRegex(RecordError, 'document_total_time_limit'):
                d._document_duration(elapsed, [{'elapsed_seconds': n} for n in durations], limits)

    def test_accounting_limit_and_reused_job_cannot_be_omitted(self):
        d = self.delivery; staging = self.folder / 'new'; staging.mkdir()
        old = self.folder / 'old/documents/fixture'; old.mkdir(parents=True)
        detail = old / 'document.json'; detail.write_text('{}')
        runtime = d.ref(detail)
        manifest = {'runtime_profile': runtime, 'limits': {'staging_output_bytes': 128 << 20}}
        record = {'documents': [{'detail': d.ref(detail)}], 'accounting': {'limit': 128 << 20,
            'external_metadata': [runtime, *[d.ref(ROOT / p) for p in d.IMPLEMENTATION]],
            'reused_jobs': [{'root': str(old.relative_to(ROOT))}]}}
        d._accounting(record, manifest, staging)
        bad = copy.deepcopy(record); bad['accounting']['limit'] *= 2
        with self.assertRaisesRegex(RecordError, 'accounting_manifest_binding'): d._accounting(bad, manifest, staging)
        bad = copy.deepcopy(record); bad['accounting']['reused_jobs'] = []
        with self.assertRaisesRegex(RecordError, 'reuse_accounting_coverage'): d._accounting(bad, manifest, staging)

    def test_relocated_document_leaf_cannot_hide_old_outputs(self):
        d = self.delivery; job = self.folder / 'old/documents/fixture'; job.mkdir(parents=True)
        detail = job / 'document.json'; detail.write_text('{}')
        source = job.parent.parent / 'sources/fixture'
        paths = {'compile_run': job / 'compile-run.json', 'query_run': job / 'query-run.json',
                 'pdf_run': job / 'pdf-run.json', 'inspection': job / 'pages/inspection.json',
                 'dependencies': job / 'dependencies.json'}
        doc = {'id': 'fixture', 'source_root': str(source.relative_to(ROOT)),
               'outputs': [{'path': str((job / 'document.pdf').relative_to(ROOT))}],
               'page_previews': [{'path': str((job / 'pages/page-0001.png').relative_to(ROOT))}],
               **{k: {'path': str(p.relative_to(ROOT))} for k, p in paths.items()}}
        d._document_layout({'detail': d.ref(detail)}, doc)
        relocated = self.folder / 'new/documents/fixture/document.json'; relocated.parent.mkdir(parents=True)
        relocated.write_bytes(detail.read_bytes())
        with self.assertRaisesRegex(RecordError, 'document_job_layout'):
            d._document_layout({'detail': d.ref(relocated)}, doc)

    def test_reuse_budget_counts_original_source_tree(self):
        d = self.delivery; stage = self.folder / 'new'; stage.mkdir()
        job = self.folder / 'old/documents/fixture'; job.mkdir(parents=True)
        source = self.folder / 'old/sources/fixture'; source.mkdir(parents=True)
        (job / 'output.data').write_bytes(b'1' * 70); (source / 'input.data').write_bytes(b'2' * 70)
        metadata = self.folder / 'metadata.json'; metadata.write_text('{}')
        reused = [{'root': str(job.relative_to(ROOT)), 'record': d.ref(metadata), 'admission': d.ref(metadata), 'review': None}]
        self.assertEqual(d._budget(stage, metadata, 200, reused=reused)['retained_bytes'], 140)
        with self.assertRaisesRegex(RecordError, 'complete_retained_staging_budget'):
            d._budget(stage, metadata, 100, reused=reused)

    def test_reuse_validates_only_exact_unchanged_document(self):
        d = self.delivery; p = self.folder / 'input.data'; p.write_bytes(b'fixture')
        declaration = {'id': 'fixture'}; summary = {'id': 'fixture'}
        detail = {'sources': [d.ref(p)], 'document_contract': declaration}
        with patch('native_delivery._detail', return_value=detail), \
             patch('native_delivery._inspect_document') as inspect, \
             patch('run_confined.NativeSession.run', side_effect=AssertionError('reuse launched tool')), \
             patch('native_pdf.PDFSession.run', side_effect=AssertionError('reuse launched renderer')):
            self.assertEqual(d._reusable_document({'documents': [summary]}, declaration, {}, self.folder, {}), summary)
            inspect.assert_called_once()
            self.assertIsNone(d._reusable_document({'documents': [summary]}, dict(declaration, changed=True), {}, self.folder, {}))
            self.assertEqual(inspect.call_count, 1)

    def test_acceptance_mapping_requires_closed_existing_references(self):
        d = self.delivery; fake = {'path': 'fixture.json', 'sha256': 'a' * 64}
        value = {'schema_version': 1, 'kind': 'native_delivery_acceptance', 'problems': [
            {'problem_id': 'fixture', 'question': fake, 'register': fake}], 'support_documents': []}
        self.assertEqual(d._shape(value, 'acceptance_context'), value)
        value['approved'] = True
        with self.assertRaisesRegex(RecordError, 'unknown_field'): d._shape(value, 'acceptance_context')

    def test_exact_pdf_replace_recovery_and_later_edit_rejection(self):
        d = self.delivery
        step = {'expected_sha256': 'old', 'candidate_sha256': 'new', 'previous_mode': 0o644, 'state': 'prepared'}
        self.assertEqual(d._publication_step_state(step, 'old', 0o644, 'old', 'new'), 'prepared')
        self.assertEqual(d._publication_step_state(step, 'new', 0o644, 'old', 'new'), 'published')
        with self.assertRaisesRegex(RecordError, 'publication_target_changed'):
            d._publication_step_state(step, 'later-user-edit', 0o644, 'old', 'new')
        with self.assertRaisesRegex(RecordError, 'publication_step_changed'):
            d._publication_step_state(step, 'new', 0o600, 'old', 'new')

    def test_orphan_immutable_checkpoint_resumes_without_overwrite(self):
        d = self.delivery
        initial = {'schema_version': 1, 'state': 'prepared', 'request': {'path': 'fixture.json', 'sha256': 'a' * 64},
                   'owner': {'fixture': True}, 'record': {'path': 'fixture-record.json', 'sha256': 'b' * 64},
                   'steps': [], 'family': None, 'family_pending': None, 'family_mode': 0o644, 'sequence': 0, 'failure': None}
        failed = copy.deepcopy(initial)
        with patch('native_delivery.atomic', side_effect=OSError('simulated interruption after durable leaf')):
            with self.assertRaises(OSError): d._checkpoint(self.folder, failed)
        original = (self.folder / 'journal-0001.json').read_bytes()
        recovered = d._recover_checkpoints(self.folder, initial)
        self.assertEqual(recovered['sequence'], 1)
        d._checkpoint(self.folder, recovered)
        self.assertEqual((self.folder / 'journal-0001.json').read_bytes(), original)
        self.assertEqual(json.loads((self.folder / 'journal.json').read_text())['sequence'], 2)

    def test_preflight_pointer_mismatch(self):
        d = self.delivery
        record = {'path': 'record.json', 'sha256': 'a' * 64}; manifest = {'path': 'manifest.json', 'sha256': 'b' * 64}
        pointer = self.folder / 'current.json'
        d.save(pointer, {'state': 'current', 'record': record, 'manifest': manifest, 'publication': None, 'latest_failure': None})
        d._publication_pointer(pointer, {'record': record, 'manifest': manifest})
        with self.assertRaisesRegex(RecordError, 'publication_pointer_changed'):
            d._publication_pointer(pointer, {'record': dict(record, sha256='c' * 64), 'manifest': manifest})

    def test_historical_and_missing_native_reads_execute_no_tools(self):
        import validate_delivery
        p = self.folder / 'manifest.json'; p.write_text('{"schema_version":1}')
        with patch('run_confined.NativeSession.run', side_effect=AssertionError('native tool from read')), \
             patch('native_pdf.PDFSession.run', side_effect=AssertionError('PDF tool from read')):
            self.assertEqual(validate_delivery.freshness(p, {})['status'], 'historical')
            p.write_text('{"schema_version":2}')
            self.assertEqual(validate_delivery.freshness(p, {})['status'], 'stale_or_blocked')

    def test_existing_metadata_refresh_import_and_byte_format(self):
        import refresh_publication
        from build import atomic_json, encoded_json
        self.assertIs(refresh_publication.encoded_json, encoded_json)
        value = {'z': 'retained', 'a': 1}
        original = b'{\n  "z": "retained",\n  "a": 1\n}\n'
        self.assertEqual(encoded_json(value), original)
        path = self.folder / 'metadata.json'
        atomic_json(path, value)
        self.assertEqual(path.read_bytes(), original)


def _fixture_pdf(path, *texts):
    import pymupdf

    with pymupdf.open() as pdf:
        for words in texts:
            pdf.new_page(width=150, height=100).insert_text((10, 25), words, fontsize=10)
        pdf.save(path)


def _fixture_terminal():
    return {'status': 'passed', 'exit_code': 0, 'terminal_reaped': True, 'descendants_terminal': True,
            'descendant_inventory_unknown': False, 'observed_processes': [], 'remaining_processes': [],
            'killed': [], 'peak_sampled_rss_bytes': 1024, 'peak_sampled_processes': 1,
            'peak_sampled_staging_bytes': 2048, 'stop_reason': None, 'errors': [], 'stdout': '', 'stderr': ''}


@unittest.skipUnless(find_spec('pymupdf'), 'These focused range checks require the selected PyMuPDF.')
class ChangedPdfRange(unittest.TestCase):
    def setUp(self):
        import native_pdf
        import native_pdf_range

        self.owner, self.base = native_pdf_range, native_pdf
        self.temp = tempfile.TemporaryDirectory(dir=os.environ['PHYSICS_TEST_WORK'], prefix='delivery-range-')
        self.addCleanup(self.temp.cleanup)
        self.work = Path(self.temp.name)
        self.source = self.work / 'case.pdf'
        _fixture_pdf(self.source, 'Page one', 'Page two', 'Page three')
        self.ref = native_pdf._ref(self.source)
        self.stage = self.work / 'job'
        self.stage.mkdir()
        self.profile = {
            'schema_version': 2, 'kind': 'native_pdf_profile', 'adapter': native_pdf.ADAPTER,
            'range_adapter': {'path': 'tools/physics/native_pdf_range.py', 'sha256': 'a' * 64},
            'limits': native_pdf.LIMITS, 'render': self.owner.RENDER,
            'python': {'binary': sys.executable}, 'runtime': [{'root': sys.base_prefix}],
            'package': str(ROOT / '.venv/lib/python3.12/site-packages/pymupdf')}
        self.session = SimpleNamespace(binding={'assignment': 'fixture'}, scope=self.work,
                                       profile_ref={}, profile=self.profile, qualification_ref={'fixture': True})
        self.task = {'orchestration': {'assignments': {'fixture': {'fit': {
            'reads': [str(self.work.relative_to(ROOT))]}}}}}
        self.request = {'operation': 'inspect-range', 'pdf': str(self.source),
                        'pdf_sha256': self.ref['sha256'], 'first_page': 2, 'page_count': 1}

    def production(self, request, supervisor, *args, **kwargs):
        with patch.object(self.owner, 'profile', return_value=self.profile),              patch('source_records.admitted_scope', return_value=self.work),              patch('source_records.task_record', return_value=self.task),              patch('run_confined._supervise_native', side_effect=supervisor):
            return self.owner.run(self.session, request, inputs=[self.ref], staging=self.stage, *args, **kwargs)

    def render(self, command, environment, **kwargs):
        # Execute only the deterministic renderer as a fixture. The injected
        # process observations confer no qualification.
        self.assertEqual(command[8], '_child')
        request, package, stage, render, project = command[9:]
        self.owner._child(json.loads(request), package, Path(stage), json.loads(render), Path(project))
        return _fixture_terminal(), time.monotonic()

    def test_exact_window_and_typed_observations(self):
        row = self.production(self.request, self.render)
        with patch.object(self.owner, 'profile', return_value=self.profile):
            result = self.owner.inspect_result(self.stage, row)
            self.assertEqual((result['page_count'], result['first_page'], result['returned']), (3, 2, 1))
            self.assertEqual(result['pages'][0]['page'], 2)
            self.assertEqual((self.stage / 'page-0002.txt').read_text(), 'Page two\n')
            self.assertFalse((self.stage / 'page-0001.png').exists())
            self.assertEqual(row['limits']['staging_output_bytes'] + self.source.stat().st_size, 128 << 20)
            self.assertEqual(row['cleanup_seconds'], 60)
            self.assertEqual(row['timeout'], 300)
            tampered = {**row, 'descendants_terminal': False}
            with self.assertRaisesRegex(ValueError, 'pdf_range_run_unsuccessful'):
                self.owner.inspect_result(self.stage, tampered)
            leaf = self.stage / 'page-0002.txt'
            leaf.write_text('Page six\n')
            with self.assertRaisesRegex(ValueError, 'pdf_range_asset_digest'):
                self.owner.inspect_result(self.stage, row)

    def test_range_rejects_invalid_bound_and_out_of_scope_before_launch(self):
        def never(*args, **kwargs):
            self.fail('invalid request reached the supervisor')

        for request, code in [({**self.request, 'page_count': 33}, 'pdf_range_request_bounds'),
                              ({**self.request, 'first_page': True}, 'pdf_range_request_bounds'),
                              ({**self.request, 'pdf_sha256': '9' * 64}, 'pdf_range_input_digest'),
                              ({**self.request, 'pdf': str(self.work / 'other.pdf')}, 'pdf_range_input_scope')]:
            with self.subTest(code=code), self.assertRaisesRegex(ValueError, code):
                self.production(request, never)
        self.task['orchestration']['assignments']['fixture']['fit']['reads'] = ['Research']
        with self.assertRaisesRegex(ValueError, 'pdf_range_input_read_grant'):
            self.production(self.request, never)
        with self.assertRaisesRegex(ValueError, 'pdf_session_changed'):
            with patch('source_records.admitted_scope', return_value=ROOT),                  patch.object(self.owner, 'profile', return_value=self.profile):
                self.owner.run(self.session, self.request, inputs=[self.ref], staging=self.stage)

    def test_range_rejects_job_bytes_and_actual_missing_page(self):
        with patch.dict(self.profile, limits={**self.base.LIMITS, 'staging_output_bytes': 100}):
            with self.assertRaisesRegex(ValueError, 'pdf_range_asset_budget_or_type'):
                self.production(self.request, lambda *args, **kwargs: self.fail('oversized file reached launch'))
        with self.assertRaisesRegex(ValueError, 'pdf_range_page_window'):
            self.owner._child({**self.request, 'first_page': 3, 'page_count': 2},
                              str(Path(self.profile['package']).parent), self.stage, self.owner.RENDER, ROOT)

    def test_range_checks_actual_pixels_and_explicit_cleanup(self):
        with self.assertRaisesRegex(ValueError, 'pdf_range_page_pixels'):
            self.owner._child(self.request, str(Path(self.profile['package']).parent), self.stage,
                              {**self.owner.RENDER, 'max_page_pixels': 20}, ROOT)
        stop = Event()
        stop.set()

        def cancelled(*args, cancel, **kwargs):
            self.assertTrue(cancel.is_set())
            return {**_fixture_terminal(), 'status': 'cancelled', 'stop_reason': 'cancelled',
                    'exit_code': -9, 'killed': [120]}, time.monotonic()

        row = self.production(self.request, cancelled, cancel=stop)
        self.assertEqual((row['status'], row['result_status'], row['terminal_reaped']),
                         ('cancelled', 'not_available', True))
        with patch.object(self.owner, 'profile', return_value=self.profile),              self.assertRaisesRegex(ValueError, 'pdf_range_result_unavailable'):
            self.owner.inspect_result(self.stage, row)

    def test_selected_font_inventory_uses_exact_ref_identity(self):
        import edition_delivery
        from source_records import load_json, reference

        prepared = load_json(reference(self.base.SELECTION))
        fonts = load_json(reference(prepared['typst']['fonts']))
        exact = [{key: row[key] for key in ('path', 'sha256')} for row in fonts]
        self.assertTrue(exact)
        with patch.object(edition_delivery, 'native_profile', return_value={'selection': self.base.SELECTION}):
            edition_delivery._fonts({'fonts': exact}, {'native_profile': {}})
            with self.assertRaisesRegex(RecordError, 'delivery_font_closure'):
                edition_delivery._fonts({'fonts': exact[:-1]}, {'native_profile': {}})

    def test_range_profile_and_facade_reject_stale_compatibility(self):
        bad = {'path': '../native_pdf_range.py', 'sha256': 'a' * 64}
        with self.assertRaisesRegex(ValueError, 'pdf_range_adapter_binding'):
            self.base.prepare_profile(self.work / 'profile.json', {'assignment': 'fixture'},
                                      schema_version=2, range_adapter=bad)
        with patch('source_records._task_bytes', return_value=b'fixture'), \
             patch('pathlib.Path.is_file', return_value=True),              self.assertRaisesRegex(ValueError, 'pdf_range_adapter_changed'):
            self.base._range_adapter(self.profile['range_adapter'])


@unittest.skipUnless(find_spec('pymupdf'), 'These focused part checks require the selected PyMuPDF.')
class ChangedEditionParts(unittest.TestCase):
    """Exercise real record shapes and staged bytes with injected authority and runner observations."""
    def setUp(self):
        from test_changed_research_adapter import EditionRecords
        import edition_delivery
        import native_delivery
        import native_pdf
        import native_pdf_range

        self.fixture = fixture = EditionRecords()
        fixture.setUp()
        self.addCleanup(fixture.tearDown)
        self.ed, self.native, self.pdf = edition_delivery, native_delivery, native_pdf
        self.ranges = native_pdf_range
        self.work, self.binding, self.scope = fixture.root, fixture.binding, fixture.scope
        self.fixture_runs = []
        self.layout = []
        self.compile_status = 'passed'
        value, declarations = fixture.edition(2)
        for declaration in declarations:
            c = fixture.v.composition(declaration['composition'])
            labels = fixture.leaf({'schema_version': 1, 'document_id': value['work_id'],
                                   'labels': [{'label': 'claim', 'span': fixture.span(c['entrypoint'])}]})
            c['label_inventory'] = labels
            source = fixture.leaf(c)
            rows = fixture.e._open_table(declaration['inputs'], None, 'input', declaration['composition'])
            inputs = [rows.row_at(n) for n in (1, 2)]
            declaration.update(composition=source, label_inventory=labels,
                               inputs=fixture.table('input', source, inputs),
                               prerequisites=fixture.table('source', source, []),
                               content_map=fixture.indexed('content', 'unit_id', source, []))
        value['parts'] = fixture.table('part', value['logical_composition'], declarations)
        self.manifest, self.declarations = value, declarations
        self.path = self.work / fixture.leaf(value)['path']
        for name in self.ed.IMPLEMENTATION:
            source = ROOT / name
            if not source.exists():
                source = Path(self.ed.__file__).with_name(Path(name).name)
            dest = self.work / name
            dest.parent.mkdir(parents=True, exist_ok=True)
            if not dest.exists():
                dest.write_bytes(source.read_bytes())
        fonts = fixture.leaf([])
        selection = fixture.leaf({'typst': {'fonts': fonts}})
        self.profile = {'selection': selection, 'limits': self.ed.PART_LIMITS}
        self.runtime = {key: fixture.leaf({'fixture': key}) for key in (
            'native_profile', 'native_qualification', 'pdf_profile', 'pdf_qualification')}
        self.assignment = {'baseline': '1' * 64, 'round': 1,
                           'fit': {'reads': ['Research', 'tools']}}
        self.task = {'orchestration': {'assignments': {'fixture': self.assignment}}}
        for module in (self.ed, self.native, self.pdf):
            self.patch(module, 'ROOT', self.work)
        self.patch(self.ed, 'admitted_scope', self.scope)
        self.patch(self.ed, 'retained_scope', self.scope)
        self.patch(self.ed, 'task_record', self.task)
        self.patch(self.native, 'admitted_scope', self.scope)
        self.patch(self.native, 'task_record', self.task)
        self.patch(self.native, 'snapshot', side_effect=lambda binding, path: self.native.save(path, {'fixture': binding}))
        self.patch(self.native, 'runtime', self.runtime)
        self.patch(self.ed, 'native_profile', self.profile)
        self.patch(self.ed, 'NativeSession', side_effect=lambda *args, **kw: SimpleNamespace(run=self.typst))
        self.patch(self.pdf, 'PDFSession', side_effect=lambda *args, **kw: SimpleNamespace(
            run=self.render, profile={'schema_version': 2, 'render': self.ranges.RENDER}))
        self.patch(self.pdf, 'inspect_result', side_effect=self.ranges.inspect_result)
        self.patch(self.ranges, 'observation', self.profile)
        owner = patch('run_confined.native_observation_context', return_value=self.profile)
        owner.start()
        self.addCleanup(owner.stop)

    def patch(self, owner, attribute, value=None, **kwargs):
        if attribute == 'ROOT':
            patcher = patch.object(owner, attribute, value)
        else:
            patcher = patch.object(owner, attribute, return_value=value, **kwargs)
        mock = patcher.start()
        self.addCleanup(patcher.stop)
        return mock

    def typst(self, tool, arguments, *, inputs, staging, cwd, **kwargs):
        self.fixture_runs.append((tool, arguments[0]))
        metrics = _fixture_terminal()
        if arguments[0] == 'compile' and self.compile_status == 'passed':
            target = Path(arguments[-1])
            _fixture_pdf(target, 'Declared part one', 'Declared part two')
            Path(arguments[-3]).write_text(json.dumps({'inputs': [str(self.work / r['path']) for r in inputs],
                                                       'outputs': [str(target)]}))
        elif arguments[0] == 'eval':
            metrics['stdout'] = '[{"label":"claim","matches":1}]'
        else:
            metrics.update(status=self.compile_status, exit_code=1)
            if self.compile_status == 'blocked_owned_process':
                metrics.update(terminal_reaped=False, descendants_terminal=False)
        return {**metrics, 'tool': tool, 'staging': str(staging.relative_to(self.work)),
                'cwd': str(cwd.relative_to(self.work)), 'inputs': inputs,
                'requested_arguments': arguments, 'elapsed_seconds': 0.0001,
                'qualification': self.runtime['native_qualification']}

    def render(self, request, *, inputs, staging, **kwargs):
        self.layout.append((request['first_page'], request['page_count']))
        (staging / 'empty').mkdir()
        self.ranges._child(request, str(ROOT / '.venv/lib/python3.12/site-packages'), staging,
                           self.ranges.RENDER, self.work)
        return {**_fixture_terminal(), 'status': 'passed', 'result_status': 'passed', 'request': request,
                'staging': str(staging.relative_to(self.work)), 'inputs': inputs,
                'owner_scope': str(self.scope.relative_to(self.work)), 'profile': self.runtime['pdf_profile'],
                'qualification': self.runtime['pdf_qualification'],
                'pdf_input_bytes': Path(request['pdf']).stat().st_size,
                'limits': {'staging_output_bytes': 128 << 20}}

    def build(self, **kwargs):
        from build import build

        return build(self.path, self.binding, **kwargs)

    def test_build_cli_runs_one_selected_part(self):
        import build

        args = ['build.py', 'build', self.path.relative_to(self.work).as_posix(),
                '--binding-json', json.dumps(self.binding), '--part-position', '2']
        output = StringIO()
        with patch.object(sys, 'argv', args), patch.object(build, 'ROOT', self.work), redirect_stdout(output):
            self.assertEqual(build.main(), 0)
        selected = json.loads(output.getvalue())
        self.assertEqual((selected['status'], selected['next_position']), ('part_pending_review', 1))
        self.assertEqual(self.fixture.e._read_ref(selected['part_record'])['part_id'], 'part-0002')
        self.assertEqual(self.fixture_runs, [('typst', 'compile'), ('typst', 'eval')])

    def test_ordered_explicit_build_and_exact_resume(self):
        second = self.build(part_position=2)
        self.assertEqual((second['status'], second['next_position']), ('part_pending_review', 1))
        self.assertIsNone(second['record'])
        self.assertEqual(self.fixture_runs, [('typst', 'compile'), ('typst', 'eval')])
        stopped = Event()
        stopped.set()
        result = self.build(cancel=stopped, prior_record_path=self.work / second['checkpoint']['path'])
        self.assertEqual((result['status'], result['next_position']), ('cancelled', 1))
        self.assertEqual(self.fixture_runs, [('typst', 'compile'), ('typst', 'eval')])
        first = self.build(prior_record_path=self.work / result['part_record']['path'])
        self.assertEqual(first['status'], 'awaiting_all_page_review')
        candidate = self.work / first['record']['path']
        versioned = self.fixture.d.freshness(self.path, self.binding, record_path=candidate)
        self.assertEqual(versioned['status'], 'current', versioned)
        review = self.fixture.d.freshness(self.path, self.binding, checkpoint='review_handoff', record_path=candidate)
        self.assertEqual(review['status'], 'stale_or_blocked')
        self.assertEqual(self.layout, [(1, 1), (2, 1), (1, 1), (2, 1)])
        assembled = self.fixture.e._read_ref(first['record'])
        parts = self.fixture.e._open_table(assembled['part_results'], None, 'part_result', assembled['manifest'])
        self.assertEqual(parts.row_at(1)['candidate'], first['part_record'])
        self.assertEqual(parts.row_at(2)['candidate'], second['part_record'])
        self.assertEqual(len(self.fixture_runs), 4)
        self.build(part_position=2)
        self.assertEqual(len(self.fixture_runs), 4)
        target = self.fixture.e._read_ref(second['part_record'])['pdf']
        (self.work / target['path']).chmod(0o600)
        stale = self.fixture.d.freshness(self.path, self.binding, record_path=candidate)
        self.assertEqual(stale['status'], 'stale_or_blocked')

    def test_stale_prior_wrong_position_and_missing_declared_input(self):
        for position in (0, 3, True):
            with self.assertRaisesRegex(RecordError, 'edition_part_position'):
                self.build(part_position=position)
        foreign = self.work / self.fixture.leaf({'unrelated': True})['path']
        with self.assertRaisesRegex(RecordError, 'edition_build_prior_not_current'):
            self.build(prior_record_path=foreign)
        part = self.declarations[0]
        row = self.fixture.e._open_table(part['inputs'], None, 'input', part['composition']).row_at(1)
        (self.work / row['source']['path']).unlink()
        failed = self.build()
        self.assertEqual((failed['status'], failed['next_position']), ('failed', 1))
        observation = self.fixture.e._read_ref(failed['failure'])
        self.assertEqual((observation['operation'], observation['expected_parts']), ('admit_part_inputs', self.manifest['parts']))
        self.assertEqual(self.fixture_runs, [])

    def test_native_expected_member_failure_and_unconfirmed_cleanup(self):
        self.compile_status = 'tool_failure'
        failed = self.build()
        self.assertEqual((failed['status'], failed['next_position']), ('failed', 1))
        evidence = self.fixture.e._read_ref(failed['failure'])
        self.assertEqual(evidence['operation'], 'compile_run')
        self.assertEqual(len(evidence['retained_native']), 1)
        self.compile_status = 'blocked_owned_process'
        stopped = self.build()
        self.assertEqual(stopped['code'], 'edition_part_native_cleanup_unproven')
        blocked = self.build()
        self.assertEqual(blocked['code'], 'edition_prior_cleanup_unconfirmed')
        self.assertEqual(self.fixture_runs, [('typst', 'compile'), ('typst', 'compile')])

    def test_aggregate_part_budget_and_v3_cross_owner_dispatch(self):
        limited = {**self.profile, 'limits': {**self.ed.PART_LIMITS, 'staging_output_bytes': 100}}
        with patch.object(self.ed, 'native_profile', return_value=limited):
            failed = self.build()
        self.assertEqual(failed['status'], 'failed')
        self.assertEqual(failed['next_position'], 1)
        self.assertEqual(self.fixture_runs, [])
        receiver = self.scope / 'other-assignment'
        publication = self.work / self.fixture.leaf({'fixture': 'publication request'})['path']
        with patch.object(self.native, 'admitted_scope', return_value=receiver),              patch.object(self.native, '_edition_delegate') as route:
            self.native.publish(self.path, self.binding, publication)
            route.assert_called_once_with('edition_publication', 'publish')
            route.reset_mock()
            self.native.promote(self.path, self.binding, publication, publication, edition_evidence=publication)
            route.assert_called_once_with('edition_review', 'promote')
            route.reset_mock()
            old = self.work / self.fixture.leaf({'schema_version': 2})['path']
            with self.assertRaisesRegex(RecordError, 'manifest_owner_scope'):
                self.native.publish(old, self.binding, publication)
            with patch.dict(self.assignment['fit'], reads=['tools']):
                with self.assertRaisesRegex(RecordError, 'manifest_owner_scope'):
                    self.native.publish(self.path, self.binding, publication)
            route.assert_not_called()

    def test_logical_input_first_covered_in_second_assembly_window(self):
        fixture = self.fixture
        manifest = copy.deepcopy(self.manifest)
        part = self.declarations[0]
        logical = fixture.v.composition(manifest['logical_composition'])
        late = fixture.write(f'{fixture.base}/late.typ', '= Last part contribution\n')
        logical['includes'].append(late)
        manifest['logical_composition'] = fixture.leaf(logical)
        manifest['explanation'], manifest['reader_profile'], manifest['companions'] = fixture.explanation(
            manifest['logical_composition'])
        product = fixture.e.package_root(manifest['work_kind'], manifest['work_id'], manifest['edition_id'])
        parts = [{**part, 'position': n, 'part_id': fixture.e.part_identifier(n),
                  'destination': f'{product}/{fixture.e.part_identifier(n)}.pdf'} for n in range(1, 22)]
        manifest['parts'] = fixture.table('part', manifest['logical_composition'], parts)
        manifest_path = self.work / fixture.leaf(manifest)['path']
        edition = self.ed.Edition(manifest_path, self.binding)
        with self.ed._lock(edition.folder):
            state_ref = self.ed._initial(edition)
            state = self.ed._state(edition, state_ref)
            observed = {}
            source_row = fixture.e._open_table(part['inputs'], None, 'input', part['composition']).row_at(2)
            for n, declaration in enumerate(parts, 1):
                candidate_path = edition.folder / 'attempts' / str(n) / 'native/job/part.json'
                declaration_ref = fixture.leaf(declaration)
                row = source_row if n < 21 else {**source_row, 'source': late, 'logical_path': late['path']}
                inputs = fixture.table('input', declaration_ref, [{**row, 'position': 1}])
                candidate = self.ed._value('part_candidate', owner=self.binding, owner_admission=state['admission'],
                    manifest=edition.ref, position=n, part_id=declaration['part_id'], declaration=declaration_ref,
                    implementation=state['implementation'], runtime=manifest['runtime_profile'],
                    observed_inputs=inputs, compile_run=None, label_query_run=None, pdf=None, pdf_bytes=None,
                    page_count=None, page_index=None, accounting=declaration_ref, state='pending_review', failure=None)
                ref = self.ed._keep(candidate_path, candidate)
                self.ed._keep(self.ed._slot(edition, n), self.ed._value('edition_part_selection',
                              manifest=edition.ref, position=n, candidate=ref))
                observed[ref['path']] = candidate
            with patch.object(self.ed, '_inspect_part', side_effect=lambda ed, ref, state: observed[ref['path']]):
                state_ref, state = self.ed._result_table(edition, state_ref, state)
                self.assertEqual((state['assembled_through'], state['missing_logical_inputs']), (20, [late]))
                self.assertIsNone(state['candidate'])
                _, state = self.ed._result_table(edition, state_ref, state)
                self.assertEqual((state['assembled_through'], state['missing_logical_inputs']), (21, []))
                self.assertIsNotNone(state['candidate'])

    def test_table_appends_across_multiple_bounded_windows(self):
        subject = self.native.ref(self.path)
        rows = [{'position': n, 'first': n, 'count': 1, 'receipt': subject}
                for n in range(1, 70)]
        ref = self.ed._append(self.scope / 'windows', None, 'coverage_interval', subject, rows)
        self.assertEqual(list(self.fixture.e.iter_rows(ref, self.fixture.e.table_binding(
            subject, self.scope.relative_to(self.work)), row_kind='coverage_interval', subject=subject)), rows)


if __name__ == '__main__':
    unittest.main()
