"""One bounded check of actual-shaped inputs and stale-source rejection."""
import copy
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'tools/physics'))
import source_records
import validate_research
from validate_research import RecordError, validate_family


class ChangedResearchAdapter(unittest.TestCase):
    def test_actual_family_and_stale_source(self):
        manifest = 'Research/manuscript-family.json'
        current = json.loads((ROOT / manifest).read_text())
        # This isolated case tests historical recovery, without copying live
        # current-delivery records or inventing a native owner in the fixture.
        for row in current['documents']:
            row['current_delivery'] = None
            row['build_status'] = 'not_built_in_initialization'
            row['visual_status'] = 'not_reviewed_in_initialization'
            row['task_status'] = 'no_target_local_execution_link'
        evidence = ROOT / 'Verification/aether-initialization/research-records'
        with tempfile.TemporaryDirectory(prefix='stale-source-', dir=evidence) as temporary:
            fixture = Path(temporary)
            # Copy only exact references used by this actual inventory. Canonical
            # PDFs are not references: changing one must not stale its recovery copy.
            def copy_refs(value):
                if isinstance(value, dict):
                    if 'path' in value and 'sha256' in value:
                        dest = fixture / value['path']
                        dest.parent.mkdir(parents=True, exist_ok=True)
                        dest.write_bytes((ROOT / value['path']).read_bytes())
                    for item in value.values():
                        copy_refs(item)
                elif isinstance(value, list):
                    for item in value:
                        copy_refs(item)
            copy_refs(current)
            path = fixture / manifest
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(json.dumps(current))
            canonical = fixture / current['documents'][0]['pdf_path']
            canonical.parent.mkdir(parents=True, exist_ok=True)
            canonical.write_bytes(b'%PDF-canonical-replacement-for-record-test-only\n')
            with patch.object(source_records, 'ROOT', fixture), \
                 patch.object(validate_research, 'ROOT', fixture), \
                 patch.object(validate_research, 'SCHEMA_PATH', fixture / current['schema']['path']):
                result = validate_family(manifest)
                self.assertEqual(result['documents'], 9)
                self.assertEqual(result['current_deliveries'], 0)
                inconsistent = copy.deepcopy(current)
                inconsistent['documents'][0]['build_status'] = 'current_compatible_build'
                path.write_text(json.dumps(inconsistent))
                with self.assertRaisesRegex(RecordError, '^family_lifecycle_mismatch$'):
                    validate_family(manifest)
                stale = copy.deepcopy(current)
                stale['documents'][0]['entrypoint']['sha256'] = '0' * 64
                path.write_text(json.dumps(stale))
                with self.assertRaisesRegex(RecordError, '^changed_reference:'):
                    validate_family(manifest)


if __name__ == '__main__':
    unittest.main(verbosity=2)
