from pathlib import Path
import os,sys,json,unittest
root=Path(__file__).resolve().parents[4];work=Path(__file__).resolve().parent
os.environ['TMPDIR']=str(work);os.environ['PYTHONDONTWRITEBYTECODE']='1';sys.dont_write_bytecode=True
sys.path.insert(0,str(root/'.agents/skills/ontology/tests'))
import test_advanced_standards as tests
from ontology_profiles import setup_profile
original=tests.StandardsAcceptance.setUpClass.__func__
@classmethod
def setup(cls):
 original(cls);setup_profile(cls.base,'standards',provision=False)
tests.StandardsAcceptance.setUpClass=setup
result=unittest.TextTestRunner(verbosity=2).run(unittest.TestSuite([tests.StandardsAcceptance('test_25_cli_record_selection_retains_bound_manifest')]))
(work/'cli-test-summary.json').write_text(json.dumps({'run':result.testsRun,'failures':len(result.failures),'errors':len(result.errors),'skipped':len(result.skipped),'success':result.wasSuccessful()},indent=2)+'\n')
raise SystemExit(0 if result.wasSuccessful() else 1)
