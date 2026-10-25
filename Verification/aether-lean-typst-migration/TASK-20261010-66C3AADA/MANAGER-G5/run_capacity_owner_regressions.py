"""Run existing real-owner regression cases with exact staged modules loaded."""
import importlib.util
import json
from pathlib import Path
import sys
import unittest

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[4]
BASE = Path(__file__).resolve().parent
CANDIDATES = BASE / 'capacity-owner-readers-r603-v2/candidates'
family = sys.argv[1]
if family not in ('ontology', 'memory'):
    raise ValueError('family')
sys.path.insert(0, str(ROOT / '.agents/skills' / family / 'scripts'))
names = ['ontology_authority'] if family == 'ontology' else ['memory_evidence', 'memory_publish']
for name in names:
    path = CANDIDATES / '.agents/skills' / family / 'scripts' / (name + '.py')
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec); sys.modules[name] = module
    spec.loader.exec_module(module)
sys.path.insert(0, str(ROOT / '.agents/skills' / family / 'tests'))
selection = ['test_authority.ConfirmedManagerAuthorityTests'] if family == 'ontology' else [
    'test_publication.PublicationTests.test_real_task_helper_manager_scope_generation_and_current_role']
suite = unittest.defaultTestLoader.loadTestsFromNames(selection)
result = unittest.TextTestRunner(verbosity=2).run(suite)
print(json.dumps(dict(family=family, selected=selection, tests=result.testsRun,
    failures=len(result.failures), errors=len(result.errors), passed=result.wasSuccessful(),
    scope='Existing complete-module owner fixtures; synthetic fixture native receipts only, no live publication.')))
sys.exit(0 if result.wasSuccessful() else 1)
