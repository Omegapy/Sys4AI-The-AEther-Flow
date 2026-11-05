from team import *
import time

def keep(name,o):
 p=BASE/name
 with p.open('x') as f:json.dump(o,f,indent=2);f.write('\n')
 return ref(p)
s=state();assert s['revision']==1302
checkpoint=ref(BASE/'projector-round8-senior-manager-start-interface-checkpoint.json');d=json.loads((ROOT/checkpoint['path']).read_bytes())
assert len(d['items'])==1 and not d['pending']['requests']
item=d['items'][0];message=item['message'];assert message['message_id']=='MANAGER-G5.projector_r4_timing_disposition' and message['version']==1
for rr in [item['source'],*message['evidence'],*message['targets']]:assert ref(rr['path'])==rr
rows=[]
for letter,target in zip('AB',message['targets']):
 rows.append(dict(message_id=message['message_id'],target=target,disposition='addressed',owner='MANAGER-G5',decision_kind='review',decision_id='G5-REVIEW-PROJECTOR-'+letter+'-R8',evidence=[ref(BASE/('projector-R'+letter+'-four-module-r8-final-inspection.json')),ref(BASE/'projector-four-module-r8-first-assessment-barrier.json'),ref(BASE/'projector-four-module-r8-manager-candidate-inspection.json')],reason='Historical R4 early Director page timing and original no-scientific-relay report remain attributable. Current R8 complete-set and genuine mapped continuations preceded manager candidate inspection; comparative conclusions were withheld until both immutable first assessments. Both actual mapped passes and stops are now registered. No new initial-independence or pristine-context claim. Same senior receives both current reviews, explicit historical administrative memory exposure, and separate current/old caller failures. No mandatory incompatible commitment found; actual integrated positive, genuine RB review, causal negatives, exact restoration and current resource judgment remain.'))
policy=artifact_ref('G5-POLICY-PROJECTOR');prefix=[PYTHON,'-B','.agents/skills/collaborate/scripts/collaborate.py','--project-root',str(ROOT),'--task-path',str((TASKDIR/'task.json').relative_to(ROOT)),'--assignment','MANAGER-G5','--actor','/root/migration_manager_g5','--execution','EXEC-LEAN-TYPST-20261010','--generation','5','--policy-path',policy['path'],'--policy-sha256',policy['sha256']]
for command,payload in [('assess',dict(subtask='PROJECTOR',assessments=rows)),('snapshot',dict(operation_id='projector_senior_four_module_r8_manager',selected_ids=[message['message_id']],assessments=rows))]:
 p=keep('projector-senior-four-module-r8-manager-'+command+'-payload.json',payload);argv=prefix+[command,'--payload-file',p['path']];start=time.monotonic();r=subprocess.run(argv,capture_output=True,text=True)
 ret=keep('projector-senior-four-module-r8-manager-'+command+'-return.json',dict(argv=argv,returncode=r.returncode,stdout=r.stdout,stderr=r.stderr,seconds=time.monotonic()-start));assert r.returncode==0,r.stderr+r.stdout
 v=json.loads(r.stdout);vr=keep('projector-senior-four-module-r8-manager-'+command+'.json',v)
 if command=='assess':assert v['eligible'] is True
 print(json.dumps(dict(command=command,result=vr,return_evidence=ret,revision=state()['revision'])),flush=True)
