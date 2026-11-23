"""Load the exact staged files into the real read-only project provider."""
import importlib.util
import os
from pathlib import Path
import sys
import tempfile
from unittest.mock import patch
import unittest

root = Path.cwd()
verification = Path(__file__).resolve().parent
scratch = verification / 'scratch'
os.environ['PHYSICS_TEST_WORK'] = str(scratch)
os.environ['TMPDIR'] = str(scratch)
tempfile.tempdir = str(scratch)
source = verification / 'staged' if '--staged' in sys.argv else root
sys.path.insert(0, str(root / 'tests/physics'))
sys.path.insert(0, str(root / 'tools/physics'))
import source_records
import run_confined


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


for owner in ('native_pdf_range', 'native_delivery', 'build', 'edition_delivery'):
    load(owner, source / 'tools/physics' / (owner + '.py'))
test = load('test_changed_delivery_adapter', source / 'tests/physics/test_changed_delivery_adapter.py')
test.ROOT = root
import test_changed_research_adapter

original = tempfile.TemporaryDirectory
def confined_scratch(*args, **kwargs):
    target = kwargs.get('dir')
    if target is None or not Path(target).is_relative_to(scratch):
        kwargs['dir'] = scratch
    return original(*args, **kwargs)

loader = unittest.TestLoader()
suites = [loader.loadTestsFromModule(test), loader.loadTestsFromModule(test_changed_research_adapter)]
with patch.object(tempfile, 'TemporaryDirectory', side_effect=confined_scratch):
    result = unittest.TextTestRunner(verbosity=2).run(unittest.TestSuite(suites))
raise SystemExit(not result.wasSuccessful())
