"""Conditional serial original012 completion/013 activation; exact future evidence required."""
from team import *
from track_progress import CMD, PLAN, AUTH
import time

binding_path=BASE/'pilot-stage012-tracking-bindings-round4.json'
b=json.loads(binding_path.read_bytes())
def exact(r):
 assert ref(r['path'])==r,r
 return json.loads((ROOT/r['path']).read_bytes())
inspection=exact(b['inspection']);handoff=exact(b['handoff']);terminal=exact(b['registration_terminal'])
assessment=exact(b['assessment']);s=state();o=s['orchestration'];a=o['assignments']['G5-PILOT-DELIVERY']
assert s['revision']==b['expected_task_revision'] and o['writer']=='/root/migration_manager_g5' and o['generation']==5
assert a['state']=='active' and a['round']==4 and a['baseline']==b['baseline']
assert a['native_id']==handoff['native_id']=='/root/migration_manager_g5/pilot_delivery'
assert handoff['stage']=='012' and not handoff['all_six_criteria_complete'] and not handoff['original013_released']
assert inspection['handoff']==b['handoff'] and inspection['round']==4 and inspection['original_unit']=='TASK-012'
assert terminal['actual_terminal']['exit_code']==0 and 'session_id' not in terminal['actual_terminal']
assert terminal['revision_after']==s['revision'] and assessment['eligible'] and not assessment['pending']
assert artifact_ref('G5-PILOT-DELIVERY-STAGE012-R4')==b['registered_artifact']
assert b['registered_artifact']['sha256']==b['handoff']['sha256']
assert (ROOT/b['registered_artifact']['path']).read_bytes()==(ROOT/b['handoff']['path']).read_bytes()
assert len(b['criterion_observations'])==3 and all(isinstance(v,str) and v for v in b['criterion_observations'])
assert [r['criterion'] for r in handoff['criteria']]==o['subtasks']['PILOT-DELIVERY']['baseline']['criteria']
assert [r['criterion'] for r in inspection['criteria']]==o['subtasks']['PILOT-DELIVERY']['baseline']['criteria'][:3]
assert all(r['outcome']=='passed within original012' for r in inspection['criteria'])
sequence=0

def call_exact(label,args,payload=None):
 global sequence
 sequence+=1;argv=CMD+args;started=time.monotonic()
 result=subprocess.run(argv,input=json.dumps(payload) if payload is not None else None,capture_output=True,text=True)
 p=BASE/('pilot-r4-012-plan-'+str(sequence).zfill(2)+'-'+label+'.json')
 with p.open('x') as f:
  json.dump({'argv':argv,'payload':payload,'returncode':result.returncode,'seconds':time.monotonic()-started,'stdout':result.stdout,'stderr':result.stderr},f,indent=2);f.write('\n')
 value=json.loads(result.stdout)
 assert result.returncode==0 and value['status']=='ok',ref(p)
 return value

def apply(label,command,target,payload):
 before=call_exact(label+'-before',['show',PLAN]);metadata=before['plan']
 call_exact(label+'-apply',[command,PLAN,target,'--expect-revision',str(metadata['revision']),'--expect-sha256',metadata['sha256'],'--input','-'],dict(payload,authority_basis=AUTH))
 after=call_exact(label+'-after',['show',PLAN]);assert after['plan']['revision']==metadata['revision']+1
 call_exact(label+'-validate',['validate',PLAN])
 print(json.dumps({'operation':command,'task':target,'revision':after['plan']['revision'],'validation':after['plan']['validation_status']}),flush=True)
 return after

initial=call_exact('initial',['show',PLAN]);plan=initial['data']['canonical']
assert plan['revision']==b['expected_plan_revision'] and plan['status']=='in_progress'
assert initial['plan']['sha256']==b['expected_plan_sha256']
assert len(plan['requirements'])==33 and len(plan['tasks'])==34
units={x['task_id']:x for x in plan['tasks']};unit=units['TASK-012']
assert units['TASK-009']['status']=='completed' and unit['status']=='in_progress' and units['TASK-013']['status']=='blocked'
assert unit['acceptance_criteria']==o['subtasks']['PILOT-DELIVERY']['baseline']['criteria'][:3]
assert len(unit['verification_steps'])==3
for i,(criterion,step,observation) in enumerate(zip(unit['acceptance_criteria'],unit['verification_steps'],b['criterion_observations']),1):
 apply('criterion-'+str(i),'record-evidence','TASK-012',{'evidence_type':'inspection','result_status':'passed','description':'Criterion: '+criterion+' Planned verification: '+step,'locator_or_command':b['registered_artifact']['path']+' SHA256 '+b['registered_artifact']['sha256']+'; '+b['inspection']['path']+' SHA256 '+b['inspection']['sha256'],'observed_result':observation,'verification_level':'runtime_observed','observation_source':'agent','summary':'Record actual current original012 criterion '+str(i)+' from inspected round4 source/correspondence and draft handoff.'})
apply('complete012','update-task','TASK-012',{'patch':{'status':'completed','blocker_reason':None},'summary':'All three original012 criteria are current after inspected semantic/source work, actual native draft promotion, every-page inspection and separate terminal handoff. Scientific013 remains distinct.'})
final=apply('activate013','update-task','TASK-013',{'patch':{'status':'in_progress','blocker_reason':None},'summary':'Activate original013 after actual current012 completion. Same active pilot awaits a NEW second-stage release for scientific accepted-result promotion/freshness and admitted non-TeX evidence. All later corpus/Foundations/nine-paper work remains.'})
f=final['data']['canonical']
assert len(f['requirements'])==33 and len(f['tasks'])==34
requirement_keys=['requirement_id','title','intent','outcome','dependencies','acceptance_criteria','negative_requirements','source_ids']
for old,new in zip(plan['requirements'],f['requirements']):
 assert {k:old[k] for k in requirement_keys}=={k:new[k] for k in requirement_keys}
keys=['task_id','title','action','dependencies','acceptance_criteria','verification_steps','target_artifacts','requirement_ids','design_basis','parallel_group','phase_id','risks']
for old,new in zip(plan['tasks'],f['tasks']):
 assert {k:old[k] for k in keys}=={k:new[k] for k in keys}
assert state()['revision']==s['revision']
print(json.dumps({'task_revision':s['revision'],'plan_revision':final['plan']['revision'],'next':'Observe this tracker outer terminal, then NEW013 release to same active pilot. No native dispatch in this script.'}),flush=True)
