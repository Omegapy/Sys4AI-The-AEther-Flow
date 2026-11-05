"""Current manager checkpoint with bounded message metadata first; no payload display."""
from team import *
assert state()['revision']==1379
def keep(n,v):
 p=BASE/n
 with p.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
 return ref(p)
policy=artifact_ref('G5-POLICY-FOUNDATIONS')
prefix=[PYTHON,'-B','.agents/skills/collaborate/scripts/collaborate.py','--project-root',str(ROOT),'--task-path',str((TASKDIR/'task.json').relative_to(ROOT)),'--assignment','MANAGER-G5','--actor','/root/migration_manager_g5','--execution','EXEC-LEAN-TYPST-20261010','--generation','5','--policy-path',policy['path'],'--policy-sha256',policy['sha256']]
def call(label,args):
 r=subprocess.run(prefix+args,capture_output=True,text=True)
 rr=keep('foundations-round3-manager-'+label+'.json',{'argv':r.args,'returncode':r.returncode,'stdout':r.stdout,'stderr':r.stderr})
 assert r.returncode==0 and not r.stderr,rr
 return json.loads(r.stdout),rr
pages=[];items=[];offset=0
while True:
 v,rr=call('pre-release-digest-'+str(offset),['digest','--subtask','FOUNDATIONS','--items','20','--offset',str(offset)])
 pages.append(rr);items.extend(v['items'])
 if v['remaining']==0:break
 assert v['returned']>0;offset+=v['returned']
assert len(items)==v['total']
digest=keep('foundations-round3-manager-pre-release-digest-aggregate.json',dict(v,items=items,returned=len(items),remaining=0,offset=0,pages=pages))
pp=keep('foundations-round3-manager-pre-release-pending-payload.json',{'recipient':'MANAGER-G5'})
pending,pr=call('pre-release-pending',['pending','--payload-file',pp['path']])
summary=keep('foundations-round3-manager-pre-release-checkpoint.json',{'task_revision':1379,'task':ref(TASKDIR/'task.json'),'digest':digest,'pages':pages,'message_metadata':[{'message_id':x['message']['message_id'],'version':x['message']['version'],'type':x['message']['type'],'phase':x['message']['phase'],'source':x['source']} for x in items],'pending':pending,'pending_receipt':pr,'scope':'Actual current public manager calls. Only administrative message metadata emitted; no solver private argument/diagnostic/export/page payload inspected. Any actual permitted current material notice requires separate bounded reading/disposition before release.'})
assert state()['revision']==1379
print(json.dumps({'checkpoint':summary,'message_metadata':[{'id':x['message']['message_id'],'version':x['message']['version'],'type':x['message']['type'],'phase':x['message']['phase'],'source':x['source']} for x in items],'pending':pending}),flush=True)
