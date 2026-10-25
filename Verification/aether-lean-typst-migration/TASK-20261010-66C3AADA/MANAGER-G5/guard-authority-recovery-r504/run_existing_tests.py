"""Run unchanged installed tests against isolated copies of the candidate."""
import test_snapshot_recovery as h
import unittest,sys
h.gs.load(h.STAGE/'candidates/ontology_guards.py','ontology_guards')
import test_guard_engine
suite=unittest.defaultTestLoader.loadTestsFromModule(test_guard_engine)
result=unittest.TextTestRunner(verbosity=2).run(suite)
raise SystemExit(not result.wasSuccessful())
