from team import *
raw=(TASKDIR/'task.json').read_bytes();assert state()['revision']==1524
policy=artifact_ref('G5-POLICY-PROJECTOR')
prefix=[PYTHON,'-B','.agents/skills/collaborate/scripts/collaborate.py','--project-root',str(ROOT),'--task-path',str((TASKDIR/'task.json').relative_to(ROOT)),'--assignment','MANAGER-G5','--actor','/root/migration_manager_g5','--execution','EXEC-LEAN-TYPST-20261010','--generation','5','--policy-path',policy['path'],'--policy-sha256',policy['sha256']]
records=[];items=[];offset=0
while True:
 args=prefix+['digest','--items','20','--offset',str(offset)]
 r=subprocess.run(args,capture_output=True,text=True)
 rec={'argv':args,'returncode':r.returncode,'stdout':r.stdout,'stderr':r.stderr};records.append(rec);
 with (BASE/('projector-reader-r9-integrated-rb-manager-digest-process-'+str(offset)+'.json')).open('x') as f:json.dump(rec,f,indent=2);f.write('\n')
 assert r.returncode==0
 v=json.loads(r.stdout);items+=v['items'];print(json.dumps({'offset':offset,'returned':v['returned'],'remaining':v['remaining'],'total':v['total']}),flush=True)
 if not v['remaining']:break
 assert v['returned']>0;offset+=v['returned']
args=prefix+['pending','--payload-file',str((BASE/'projector-reader-r9-integrated-rb-manager-pending-payload.json').relative_to(ROOT))];r=subprocess.run(args,capture_output=True,text=True);rec={'argv':args,'returncode':r.returncode,'stdout':r.stdout,'stderr':r.stderr};records.append(rec)
with (BASE/'projector-reader-r9-integrated-rb-manager-pending-process.json').open('x') as f:json.dump(rec,f,indent=2);f.write('\n')
assert r.returncode==0
pending=json.loads(r.stdout);assert pending['remaining']==0 and pending['requests']==[]
assert (TASKDIR/'task.json').read_bytes()==raw
p=BASE/'projector-reader-r9-integrated-rb-manager-start-interface-checkpoint.json'
with p.open('x') as f:json.dump({'task_revision':1524,'task_sha256':hashlib.sha256(raw).hexdigest(),'policy':policy,'actual_children':records,'items':items,'pending':pending,'scope':'Actual manager before-start/shared-interface board reading. No scientific acceptance or canonical mutation; full content inspection/dispositions follow.'},f,indent=2);f.write('\n')
print(json.dumps({'checkpoint':ref(p),'items':len(items),'pending':0}),flush=True)
