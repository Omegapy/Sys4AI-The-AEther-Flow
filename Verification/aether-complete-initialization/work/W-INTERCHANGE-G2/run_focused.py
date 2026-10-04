from pathlib import Path
import os,sys,json,unittest
root=Path(__file__).resolve().parents[4]
work=Path(__file__).resolve().parent
os.environ['TMPDIR']=str(work)
os.environ['PYTHONDONTWRITEBYTECODE']='1'
sys.dont_write_bytecode=True
sys.path.insert(0,str(root/'.agents/skills/ontology/tests'))
import test_advanced_standards as tests
from ontology_profiles import setup_profile
from ontology_core import canonical_bytes
original=tests.StandardsAcceptance.setUpClass.__func__
@classmethod
def setup(cls):
    original(cls)
    result=setup_profile(cls.base,'standards',provision=False)
    (work/'fixture-certification-result.json').write_bytes(canonical_bytes(result))
    print('Isolated fixture certified:',result.get('status'))
tests.StandardsAcceptance.setUpClass=setup
names=['test_07_interchange_roundtrips','test_08_import_security','test_09_real_shacl_overlap_and_failure','test_21_inferred_provenance_interchange','test_23_selected_records_preserve_semantics_and_provenance','test_24_record_selection_rejects_unapproved_and_payload_replacement']
suite=unittest.TestSuite(tests.StandardsAcceptance(name) for name in names)
result=unittest.TextTestRunner(verbosity=2).run(suite)
(work/'focused-test-summary.json').write_text(json.dumps({'tests':names,'run':result.testsRun,'failures':len(result.failures),'errors':len(result.errors),'skipped':len(result.skipped),'success':result.wasSuccessful()},indent=2)+'\n')
raise SystemExit(0 if result.wasSuccessful() else 1)
