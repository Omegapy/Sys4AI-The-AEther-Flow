"""Run unchanged selected capacity tests against the complete staged module."""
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

manifest = json.loads((STAGE / 'manifest.json').read_bytes())
for key in ('source', 'candidate', 'task', 'plan'):
    assert ref(ROOT / manifest[key]['path']) == manifest[key]
assert ref(STAGE / 'pure-helper-result.json')['sha256'] == '88a91f7f5c58c1a367710aba3d59ba58bbe15e26c933df4d072e65575bd0564d'
inputs = []

def copy(source, target):
    inputs.append(ref(source))
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open('xb') as stream:
        stream.write(source.read_bytes())
    assert target.read_bytes() == source.read_bytes()

skill = MIRROR / '.agents/skills/agent-task'
copy(STAGE / 'task_state.candidate.py', skill / 'scripts/task_state.py')
for raw in ('scripts/orchestration_state.py', 'scripts/native_observations.py',
            'assets/task-capacity-exceptions.json', 'assets/task-capacity-TASK-20261010-66C3AADA.json',
            'tests/test_migration_task_capacity_exception.py', 'tests/test_task_capacity_exception.py'):
    copy(ROOT / '.agents/skills/agent-task' / raw, skill / raw)
snapshot = ROOT / 'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/work/G5-CAPACITY/round2/fixtures/admitted268.json'
assert ref(snapshot)['sha256'] == '3bad129365c22e48a92692344b8bdeb6d1639334b8446caebf84c1c33385e08d'
copy(snapshot, MIRROR / 'admitted268.json')
old_evidence = MIRROR / 'old-evidence'
for raw in ('project.json', 'Tasks/Task-qualify-the-aether-flow-physics-research-workflow-2026-10-02--B64A749D/task.json'):
    copy(BASE / 'retained-capacity-fixtures/original' / raw, old_evidence / 'original' / raw)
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
for item in inputs:
    assert ref(ROOT / item['path']) == item
for key in ('source', 'task', 'plan'):
    assert ref(ROOT / manifest[key]['path']) == manifest[key]
result = {'status': 'passed' if len(checks) == 2 and all(row['exit_code'] == 0 for row in checks) else 'failed',
          'checks': checks, 'inputs': inputs, 'test_source': ref(Path(__file__)),
          'scope': 'Complete staged Task module with unchanged current migration and older selected-capacity tests in isolated fixtures.',
          'installed_and_canonical_inputs_preserved': True,
          'limitations': 'No guard/Task event, current-role admission, scientific/native validation or installed publication performed.'}
with (STAGE / 'whole-module-result.json').open('x') as stream:
    json.dump(result, stream, indent=2); stream.write('\n')
print(json.dumps({'status': result['status'], 'result': ref(STAGE / 'whole-module-result.json')}), flush=True)
sys.exit(0 if result['status'] == 'passed' else 1)
