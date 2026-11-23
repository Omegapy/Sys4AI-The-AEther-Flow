"""Capture the exact active reconstruction admission without showing other records."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys


task_arg, assignment, native_id = sys.argv[1:]
task_path = Path(task_arg)
assert task_path.parts[0] == 'Tasks' and len(task_path.parts) == 3 and task_path.name == 'task.json'
assert task_path.as_posix() == task_arg and not any(path.is_symlink() for path in (task_path,*task_path.parents))
raw = task_path.read_bytes()
value = json.loads(raw)
o = value['orchestration']
own = o['assignments'][assignment]
assert own['native_id'] == native_id and own['assignment_id'] == assignment
assert assignment in ('pilot-analytical-reconstruct-math','pilot-analytical-reconstruct-physics')
assert own['function'] == 'solver' and own['subtask_id'] == 'PILOT-INDEPENDENT-REVIEW'
assert o['stage'] == 'active' and own['state'] == 'active' and own['role_reads']
assert (own['generation'],own['round'],own['baseline']) == (o['generation'],3,
    o['subtasks'][own['subtask_id']]['digest'])
for source in own['context']:
    path = Path(source['path'])
    assert path.as_posix() == source['path'] and not path.is_absolute() and '..' not in path.parts
    assert any(source['path'] == grant or source['path'].startswith(grant.rstrip('/')+'/') for grant in own['fit']['reads'])
    assert not any(item.is_symlink() for item in (path,*path.parents))
    assert hashlib.sha256(path.read_bytes()).hexdigest() == source['sha256']

round_dir = task_path.parent/'artifacts/orchestration/work'/assignment/'candidate-r3'
assert own['fit']['writes'] == [str(round_dir.parent)]
assert not any(path.is_symlink() for path in (round_dir,*round_dir.parents))
shown = subprocess.run([sys.executable,'-B','.agents/skills/agent-task/scripts/task_state.py',
    '--project-root','.','show',value['task_id']],capture_output=True,check=True,timeout=90,text=True)
receipt = json.loads(shown.stdout)
assert receipt['status'] == 'ok' and receipt['task'] == value and task_path.read_bytes() == raw
round_dir.mkdir(parents=True,exist_ok=True)
target = round_dir/'admission.json'
assert not target.is_symlink()
if target.exists():
    assert target.read_bytes() == raw
else:
    with target.open('xb') as file:
        os.fchmod(file.fileno(),0o600)
        file.write(raw)
selection = ('assignment_id','native_id','function','subtask_id','round','baseline','generation',
             'state','role_reads','native_receipt','context','fit','role')
print(json.dumps({'task':value['task_id'],'execution':o['execution_id'],'revision':value['revision'],
    'binding':{key:own[key] for key in selection},
    'admission':{'path':target.as_posix(),'sha256':hashlib.sha256(raw).hexdigest()}}))
