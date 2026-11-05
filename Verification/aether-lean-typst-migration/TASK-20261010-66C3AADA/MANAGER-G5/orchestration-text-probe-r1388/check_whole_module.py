"""Evidence-only complete-module tests of the prospective text predicate."""
from pathlib import Path
import hashlib
import json
import os
import subprocess
import sys
import time

STAGE = Path(__file__).resolve().parent
ROOT = STAGE.parents[4]
BASE = STAGE.parent
MIRROR = STAGE / 'module-fixture'
assert not MIRROR.exists()
MIRROR.mkdir()

def ref(path):
    raw = path.read_bytes()
    return {'path': path.relative_to(ROOT).as_posix(), 'sha256': hashlib.sha256(raw).hexdigest(), 'bytes': len(raw)}

probe = json.loads((STAGE / 'probe-result.json').read_bytes())
assert ref(STAGE / 'probe-result.json')['sha256'] == '936fee65a0b72b97f96fca57ed3e964c49eab3ad72ab4a33cb03dd5809fa72a4'
manifest = {key: ref(ROOT / path) for key,path in [('source','.agents/skills/agent-task/scripts/orchestration_state.py'),('task','Tasks/Task-full-lean-4-and-typst-migration-2026-10-10--66C3AADA/task.json'),('plan','Implementation_Plans/Plan_aether-flow-full-lean-4-and-typst-migration_2026-10-10_626FC890/plan.json')]}
assert manifest['source']['sha256'] == '4558413785f2135e4103a18dc7d140059af53a27928cabf71beeba13a3d7fcc9'
assert manifest['task']['sha256'] == 'fb8cf614d8002b6fea8f10b6c9bbe2674f4c8b055afb25e7f78b5ba3d2002658'
assert ref(STAGE / 'orchestration_state.candidate.py')['sha256'] == probe['candidate']['sha256']
inputs = []

def copy(source, target):
    inputs.append(ref(source))
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open('xb') as stream:
        stream.write(source.read_bytes())
    assert target.read_bytes() == source.read_bytes()

skill = MIRROR / '.agents/skills/agent-task'
copy(ROOT / '.agents/skills/agent-task/scripts/task_state.py', skill / 'scripts/task_state.py')
copy(STAGE / 'orchestration_state.candidate.py', skill / 'scripts/orchestration_state.py')
for raw in ('scripts/native_observations.py',
            'assets/task-capacity-exceptions.json', 'assets/task-capacity-TASK-20261010-66C3AADA.json',
            'tests/test_migration_task_capacity_exception.py', 'tests/test_task_capacity_exception.py'):
    copy(ROOT / '.agents/skills/agent-task' / raw, skill / raw)
snapshot = ROOT / 'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/work/G5-CAPACITY/round2/fixtures/admitted268.json'
assert ref(snapshot)['sha256'] == '3bad129365c22e48a92692344b8bdeb6d1639334b8446caebf84c1c33385e08d'
copy(snapshot, MIRROR / 'admitted268.json')
old_evidence = MIRROR / 'old-evidence'
for raw in ('project.json', 'Tasks/Task-qualify-the-aether-flow-physics-research-workflow-2026-10-02--B64A749D/task.json'):
    copy(BASE / 'retained-capacity-fixtures/original' / raw, old_evidence / 'original' / raw)
for name in ('historical155.json', 'child255.json'):
    copy(BASE / 'retained-capacity-fixtures/historical-repair/original' / name, old_evidence / 'historical-repair/original' / name)
scratch = MIRROR / 'scratch'
scratch.mkdir()
env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1', TMPDIR=str(scratch),
           AETHER_CAPACITY_SCRATCH=str(scratch), AETHER_MIGRATION_CAPACITY_SNAPSHOT=str(MIRROR / 'admitted268.json'),
           AETHER_CAPACITY_EVIDENCE=str(old_evidence))
checks = []
for name in ('test_migration_task_capacity_exception.py', 'test_task_capacity_exception.py'):
    path = skill / 'tests' / name
    started = time.monotonic()
    completed = subprocess.run([sys.executable, '-B', str(path)], cwd=MIRROR, env=env,
                               capture_output=True, timeout=120)
    output = completed.stdout + completed.stderr
    assert len(output) <= 65536
    log = STAGE / (name.removesuffix('.py') + '.log')
    with log.open('xb') as stream:
        stream.write(output)
    row = {'test': name, 'exit_code': completed.returncode, 'seconds': time.monotonic() - started,
           'log': ref(log), 'process_joined': True}
    checks.append(row)
    print(json.dumps(row), flush=True)
    if completed.returncode != 0:
        break
import importlib.util
spec = importlib.util.spec_from_file_location('text_probe_complete_owner', skill / 'scripts/task_state.py')
owner = importlib.util.module_from_spec(spec); spec.loader.exec_module(owner)
task_path = ROOT / manifest['task']['path']
current_state, current_raw = owner.read_task_json(task_path.parent)
assert current_state['revision'] == 1388
assert owner.validate_state_shape(current_state, task_path.parent, current_raw) == []
assert owner.task_json_text(owner.canonical_state(current_state), task_path.parent).encode() == task_path.read_bytes()
for item in inputs:
    assert ref(ROOT / item['path']) == item
for key in ('source', 'task', 'plan'):
    assert ref(ROOT / manifest[key]['path']) == manifest[key]
result = {'status': 'passed' if len(checks) == 2 and all(row['exit_code'] == 0 for row in checks) else 'failed',
          'checks': checks, 'inputs': inputs, 'test_source': ref(Path(__file__)),
          'scope': 'Complete current Task helper plus staged orchestration text predicate with unchanged migration and older capacity tests in isolated fixtures. Installed orchestration writes remain outside manager scope.',
          'installed_and_canonical_inputs_preserved': True, 'current_Task1388_full_shape_and_bytes': 'passed',
          'limitations': 'No guard/Task event, current-role admission, scientific/native validation or installed publication performed.'}
with (STAGE / 'whole-module-result.json').open('x') as stream:
    json.dump(result, stream, indent=2); stream.write('\n')
print(json.dumps({'status': result['status'], 'result': ref(STAGE / 'whole-module-result.json')}), flush=True)
sys.exit(0 if result['status'] == 'passed' else 1)
