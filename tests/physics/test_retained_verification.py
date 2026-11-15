"""Regression checks for the selected read-only native record editions."""

from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'tools/physics'))

import formal_check
import native_delivery
import records_v2
import retained_evidence
import run_confined
from source_records import RecordError, load_json, reference
from validate_delivery import freshness


WORK = ROOT / 'Verification/aether-retained-verification/TASK-20261115-6BB3C85A/work/retained-verification-worker'
BASELINE = WORK.parents[1] / 'bootstrap/live-reproduction.json'


class RetainedVerification(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.record_ref = native_delivery._RETAINED_FAMILY
        cls.manifest = reference(native_delivery._RETAINED_FAMILY_MANIFEST)
        cls.record = load_json(reference(cls.record_ref))
        cls.binding = cls.record['owner']
        cls.inventory = load_json(reference(formal_check.RETAINED_INVENTORY))
        cls.baseline = load_json(BASELINE)

    def read_family(self, *, explicit=True, binding=None, path=None):
        if explicit and path is None:
            path = ROOT / self.record_ref['path']
        return freshness(self.manifest, self.binding if binding is None else binding,
                         checkpoint='final_delivery', record_path=path)

    def test_exact_family_reads_verify_original_lineage(self):
        with patch('subprocess.Popen', side_effect=AssertionError('historical reader launched a process')):
            explicit = self.read_family()
            implicit = self.read_family(explicit=False)
        self.assertEqual(explicit, implicit)
        self.assertEqual(explicit['record'], self.record_ref)
        self.assertEqual((explicit['status'], explicit['documents'], explicit['reviewed_pages']), ('historical', 9, 118))
        self.assertEqual(explicit['runner'], retained_evidence.PRE_CLEANUP_RUNNER)
        self.assertEqual(explicit['pdf_adapter'], retained_evidence.PRE_CLEANUP_PDF)
        self.assertFalse(explicit['current_qualification'])
        self.assertFalse(explicit['write_lease'])

    def test_unselected_family_file_and_wrong_owner_fail(self):
        with tempfile.TemporaryDirectory(dir=WORK) as directory:
            clone = Path(directory) / 'accepted.json'
            clone.write_bytes(reference(self.record_ref).read_bytes())
            self.assertEqual(self.read_family(path=clone)['status'], 'stale_or_blocked')
        wrong = dict(self.binding, generation=self.binding['generation'] + 1)
        self.assertEqual(self.read_family(binding=wrong)['code'], 'historical_family_binding')

    def test_changed_pdf_adapter_archive_fails(self):
        original = retained_evidence.PRE_CLEANUP_PDF
        key = (original['path'], original['sha256'])
        with tempfile.TemporaryDirectory(dir=WORK) as directory:
            changed = Path(directory) / 'native_pdf.py.preimage'
            changed.write_bytes(b'# different archived adapter bytes\n')
            with patch.dict(retained_evidence._PREIMAGES, {key: changed.relative_to(ROOT).as_posix()}):
                result = self.read_family()
        self.assertEqual(result['status'], 'stale_or_blocked')
        self.assertIn('changed_reference:', result['code'])

    def test_changed_archived_page_fails(self):
        page = self.record['documents'][0]['page_previews'][0]
        original = reference(page)
        with tempfile.TemporaryDirectory(dir=WORK) as directory:
            changed = Path(directory) / 'page.png'
            changed.write_bytes(original.read_bytes() + b'different')
            other_path = changed.relative_to(ROOT).as_posix()

            def read(ref, reads=None):
                return reference(dict(ref, path=other_path) if ref == page else ref, reads)

            with patch.object(native_delivery, 'reference', read):
                result = self.read_family()
        self.assertEqual(result['status'], 'stale_or_blocked')
        self.assertIn('changed_reference:', result['code'])

    def test_explicit_history_is_independent_of_a_changed_canonical_pdf(self):
        manifest = load_json(self.manifest)
        pdf = self.record['documents'][0]['outputs'][0]
        canonical = {'path': manifest['documents'][0]['canonical_pdf'], 'sha256': pdf['sha256']}

        def read(ref, reads=None):
            if ref == canonical:
                raise RecordError('changed_reference:' + canonical['path'])
            return reference(ref, reads)

        with patch.object(native_delivery, 'reference', read):
            explicit = self.read_family()
            implicit = self.read_family(explicit=False)
        self.assertEqual(explicit['status'], 'historical')
        self.assertEqual(implicit['status'], 'stale_or_blocked')
        self.assertEqual(implicit['code'], 'changed_reference:' + canonical['path'])

    def test_historical_delivery_cannot_produce_current_readiness(self):
        picked = load_json(ROOT / 'Research/manuscript-family.json')['documents'][0]
        with self.assertRaisesRegex(RecordError, '^document_delivery_not_current$'):
            records_v2.current_delivery(picked['current_delivery'], [picked['entrypoint'], *picked['fragments']])
        with self.assertRaisesRegex(RecordError, '^native_owner_changed$'):
            native_delivery.runtime(self.record['runtime'])

    def test_missing_archived_runner_fails_selected_formal_read(self):
        original = retained_evidence.PRE_CLEANUP_RUNNER
        key = (original['path'], original['sha256'])
        with tempfile.TemporaryDirectory(dir=WORK) as directory:
            missing = Path(directory) / 'run_confined.py.preimage'
            with patch.dict(retained_evidence._PREIMAGES, {key: missing.relative_to(ROOT).as_posix()}):
                with self.assertRaises(FileNotFoundError):
                    formal_check.validate_record(self.inventory['calls'][0]['receipt'])

    def test_unselected_formal_ref_does_not_get_archival_resolution(self):
        picked = self.inventory['calls'][0]['receipt']
        wrong = dict(picked, sha256='0' * 64)
        with patch.object(formal_check, '_transition', side_effect=AssertionError('record is not selected')):
            with self.assertRaisesRegex(RecordError, '^changed_reference:'):
                formal_check.validate_record(wrong)

    def test_current_runtime_keeps_the_qualified_sixty_second_runner(self):
        self.assertEqual(run_confined.NATIVE_CLEANUP_SECONDS, 60)
        for item in self.baseline['protected_runner_pins']:
            reference(item)
        self.assertEqual(native_delivery.runtime(self.baseline['runtime'])['kind'], 'native_delivery_runtime')
