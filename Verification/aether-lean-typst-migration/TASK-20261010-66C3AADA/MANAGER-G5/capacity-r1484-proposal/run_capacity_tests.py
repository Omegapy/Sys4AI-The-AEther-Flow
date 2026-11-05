"""Run only the existing affected selected-capacity cases in owned fixtures."""
from pathlib import Path
import hashlib
import json
import os
import subprocess
import time
STAGE=Path(__file__).resolve().parent
ROOT=STAGE.parents[4]
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def ref(p): return {'path':p.relative_to(ROOT).as_posix(),'sha256':sha(p)}
manifest=json.loads((STAGE/'candidate-manifest.json').read_bytes())
for row in manifest['changes']:
    assert sha(ROOT/row['candidate']['path'])==row['candidate']['sha256']
    assert sha(ROOT/row['target'])==row['preimage']['sha256']
task=ROOT/'Tasks/Task-full-lean-4-and-typst-migration-2026-10-10--66C3AADA/task.json'
assert sha(task)==manifest['task_preimage']['sha256']
admitted=STAGE.parent/'admitted-revision268.json'
assert sha(admitted)=='3bad129365c22e48a92692344b8bdeb6d1639334b8446caebf84c1c33385e08d'
scratch=STAGE/'scratch';scratch.mkdir()
env=dict(os.environ)
env['AETHER_MIGRATION_CAPACITY_SNAPSHOT']=str(admitted)
env['AETHER_CAPACITY_SCRATCH']=str(scratch)
argv=['/usr/bin/time','-l',str(ROOT/'.venv/bin/python'),'-B',str(STAGE/'final/.agents/skills/agent-task/tests/test_migration_task_capacity_exception.py')]
started=time.monotonic()
p=subprocess.run(argv,cwd=ROOT,env=env,capture_output=True,text=True,timeout=300)
result={'argv':argv,'returncode':p.returncode,'seconds':time.monotonic()-started,'stdout':p.stdout,'stderr':p.stderr,
        'manifest':ref(STAGE/'candidate-manifest.json'),'admitted_snapshot':ref(admitted),
        'scope':'Existing six selected migration-capacity cases at candidate8M/9M in disposable own fixtures. No live Task/Plan/source mutation, guard invocation or scientific/native call. These are not full-current-complexity or whole-guard performance results.',
        'current_task_preserved':sha(task)==manifest['task_preimage']['sha256'],'scratch_remaining':[x.name for x in scratch.iterdir()]}
out=STAGE/'selected-capacity-tests-result.json'
with out.open('x') as f:json.dump(result,f,indent=2);f.write('\n')
print(json.dumps({'result':ref(out),'returncode':p.returncode,'seconds':result['seconds'],'stderr':p.stderr,'preserved':result['current_task_preserved']}),flush=True)
assert p.returncode==0 and result['current_task_preserved'] and not result['scratch_remaining']
