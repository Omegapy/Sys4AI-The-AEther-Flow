"""Changed Biber/source and all-page review assertions; no corpus builds."""
import copy
import hashlib
from pathlib import Path
import sys
import tempfile
import unittest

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
        work = ROOT / 'Verification/aether-initialization/TASK-20261002-B64A749D/work/AETHER-DELIVERY'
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
        work = ROOT / 'Verification/aether-initialization/TASK-20261002-B64A749D/work/AETHER-DELIVERY'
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


if __name__ == '__main__':
    unittest.main()
