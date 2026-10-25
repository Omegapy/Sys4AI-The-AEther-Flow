"""Two retained isolated owner regressions plus one reverse-order timing pair."""
from pathlib import Path
import hashlib
import importlib.util
import json
import sys
import time
import unittest

STAGE = Path(__file__).resolve().parent
ROOT = STAGE.parents[4]
def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module

fixture = load('retained_snapshot_fixture', STAGE / 'retained_snapshot_fixture.py')
selected = ['test_explicit_work_input_survives_own_target_filter_and_deletion',
            'test_valid_task_generation_staleness']
with (STAGE / 'owner-regressions.log').open('x') as stream:
    started = time.monotonic()
    result = unittest.TextTestRunner(stream=stream, verbosity=2).run(
        unittest.TestSuite(fixture.SnapshotTests(name) for name in selected))
    seconds = time.monotonic() - started
report = {'status': 'passed' if result.wasSuccessful() else 'failed',
          'tests': selected, 'run': result.testsRun, 'errors': len(result.errors),
          'failures': len(result.failures), 'seconds': seconds,
          'scope': 'Disposable real owner fixtures; mocked standards observations, synthetic fixture native records only.'}
with (STAGE / 'owner-regressions.json').open('x') as stream:
    json.dump(report, stream, indent=2); stream.write('\n')
assert result.wasSuccessful()

sys.path.insert(0, str(ROOT / '.agents/skills/ontology/scripts'))
old = load('reverse_pair_preimage', STAGE / 'ontology_guards.preimage.py')
new = load('reverse_pair_candidate', STAGE / 'ontology_guards.py')
task = ROOT / 'Tasks/Task-full-lean-4-and-typst-migration-2026-10-10--66C3AADA/task.json'
before = task.read_bytes()
assert hashlib.sha256(before).hexdigest() == '00328bcbef39f1d30f903ce0850153583f147e1b38ee856668f43c544f9e1634'
timings, snapshots = {}, []
for name, module in [('staged', new), ('installed', old)]:
    started = time.monotonic()
    snapshots.append(module._snapshot(ROOT, ['Tasks'], task_store=True))
    timings[name] = time.monotonic() - started
assert snapshots[0] == snapshots[1] and task.read_bytes() == before
assert (ROOT / '.agents/skills/ontology/scripts/ontology_guards.py').read_bytes() == (STAGE / 'ontology_guards.preimage.py').read_bytes()
pair = {'status': 'passed', 'elapsed_seconds': timings, 'entries': len(snapshots[0]),
        'digest': old.digest(snapshots[0]), 'task_sha256': hashlib.sha256(before).hexdigest(),
        'order': ['staged', 'installed'], 'canonical_mutations': 0,
        'semantic_validation_invoked': False, 'guard_dispatch_invoked': False,
        'limit': 'Second and final ordered pair, reversing order; not a whole-guard timing or acceptance result.'}
with (STAGE / 'reverse-pair.json').open('x') as stream:
    json.dump(pair, stream, indent=2); stream.write('\n')
print(json.dumps({'owner_regressions': report, 'reverse_pair': pair}))
