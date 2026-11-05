"""Current manager board checkpoint only; no Task or implementation mutation."""
from team import *
import time
assert state()['revision'] == 1370
def keep(name, v):
    p = BASE / name
    with p.open('x') as f: json.dump(v, f, indent=2); f.write('\n')
    return ref(p)
policy = artifact_ref('G5-POLICY-CORPUS-INVENTORY')
prefix = [PYTHON,'-B','.agents/skills/collaborate/scripts/collaborate.py','--project-root',str(ROOT),'--task-path',str((TASKDIR/'task.json').relative_to(ROOT)),'--assignment','MANAGER-G5','--actor','/root/migration_manager_g5','--execution','EXEC-LEAN-TYPST-20261010','--generation','5','--policy-path',policy['path'],'--policy-sha256',policy['sha256']]
def call(label, args):
    start = time.monotonic(); r = subprocess.run(prefix+args,capture_output=True,text=True)
    rr = keep('corpus-manager-IMPL-round4-'+label+'.json',{'argv':r.args,'returncode':r.returncode,'seconds':time.monotonic()-start,'stdout':r.stdout,'stderr':r.stderr})
    assert r.returncode == 0 and not r.stderr, rr
    return json.loads(r.stdout),rr
items=[]; pages=[]; offset=0
while True:
    v,r=call('release-digest-page-'+str(offset),['digest','--subtask','CORPUS-INVENTORY','--items','20','--offset',str(offset)])
    items.extend(v['items']);pages.append(r)
    if v['remaining']==0:break
    assert v['returned']>0;offset+=v['returned']
assert len(items)==v['total']
digest=keep('corpus-manager-IMPL-round4-release-digest-aggregate.json',dict(v,items=items,returned=len(items),remaining=0,offset=0,pages=pages))
pp=keep('corpus-manager-IMPL-round4-release-pending-payload.json',{'recipient':'MANAGER-G5'})
pending,pr=call('release-pending',['pending','--payload-file',pp['path']])
result=keep('corpus-manager-IMPL-round4-release-checkpoint.json',{'task_revision':1370,'task':ref(TASKDIR/'task.json'),'digest':digest,'digest_pages':pages,'pending_receipt':pr,'pending':pending,'message_ids':[i['message']['message_id'] for i in items],'scope':'Actual current public manager calls; returned content still requires actual manager reading and attributable disposition before substantive release.'})
assert state()['revision']==1370
print(json.dumps({'result':result,'message_ids':[i['message']['message_id'] for i in items],'pending':pending}),flush=True)
