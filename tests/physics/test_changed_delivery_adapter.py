"""Native lifecycle guards and retained historical checks; no corpus builds."""
import copy
import hashlib
import json
from pathlib import Path
import sys
import tempfile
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


if __name__ == '__main__':
    unittest.main()


