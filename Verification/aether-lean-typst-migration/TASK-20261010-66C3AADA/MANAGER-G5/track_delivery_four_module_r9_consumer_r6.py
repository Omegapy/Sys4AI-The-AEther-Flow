"""Conditional original 011 tracking after both genuinely current owner results."""
from team import *
from track_progress import CMD,PLAN,AUTH
import time
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'));import orchestration_state as owner
s=state();o=s['orchestration'];dv=owner.verified_current(o,'NATIVE-DELIVERY',s,ROOT,TASKDIR);cv=owner.verified_current(o,'DELIVERY-CHECK',s,ROOT,TASKDIR)
assert dv['round']==9 and dv['result_id']=='G5-RESULT-NATIVE-DELIVERY-R9'
assert cv['round']==6 and cv['result_id']=='G5-RESULT-DELIVERY-CHECK-R6'
for aid,round_ in [('G5-NATIVE-DELIVERY',9),('G5-DELIVERY-CHECK',6)]:assert o['assignments'][aid]['state']=='completed' and o['assignments'][aid]['round']==round_
di=ref(BASE/'delivery-four-module-r9-final-manager-inspection.json');ci=ref(BASE/'consumer-four-module-r6-final-manager-inspection.json')
assert di in dv['inspection'] and ci in cv['inspection']
for name in ['delivery-four-module-r9-integration-terminal.json','consumer-four-module-r6-integration-terminal.json']:
 terminal=json.loads((BASE/name).read_bytes());assert terminal['actual_terminal']['exit_code']==0
for name in ['delivery-four-module-r9-manager-assessment.json','consumer-four-module-r6-manager-assessment.json']:
 assessment=json.loads((BASE/name).read_bytes());assert assessment['eligible'] and not assessment['pending']
da=artifact_ref('G5-NATIVE-DELIVERY-R9-RESULT');ca=artifact_ref('G5-DELIVERY-CHECK-R6-RESULT')
assert da in [ref(TASKDIR/o['artifacts'][x]['path']) for x in dv['artifacts']]
assert ca in [ref(TASKDIR/o['artifacts'][x]['path']) for x in cv['artifacts']]
assert len(cv['criteria'])==3 and [x['criterion'] for x in cv['criteria']]==o['subtasks']['DELIVERY-CHECK']['baseline']['criteria']
sequence=0
def call(label,args,payload=None):
 global sequence
 sequence+=1;argv=CMD+args;t=time.monotonic();r=subprocess.run(argv,input=json.dumps(payload) if payload is not None else None,capture_output=True,text=True)
 p=BASE/('delivery-r9-consumer-r6-plan-'+str(sequence).zfill(2)+'-'+label+'.json')
 with p.open('x') as f:json.dump(dict(argv=argv,payload=payload,returncode=r.returncode,seconds=time.monotonic()-t,stdout=r.stdout,stderr=r.stderr),f,indent=2);f.write('\n')
 d=json.loads(r.stdout);assert r.returncode==0 and d['status']=='ok',ref(p)
 return d
def update(label,command,target,payload):
 before=call(label+'-before',['show',PLAN]);meta=before['plan']
 call(label+'-apply',[command,PLAN,target,'--expect-revision',str(meta['revision']),'--expect-sha256',meta['sha256'],'--input','-'],dict(payload,authority_basis=AUTH))
 after=call(label+'-after',['show',PLAN]);call(label+'-validate',['validate',PLAN]);assert after['plan']['revision']==meta['revision']+1
 print(json.dumps(dict(command=command,unit=target,revision=after['plan']['revision'],sha256=after['plan']['sha256'])),flush=True)
 after_plan=after['data']['canonical']
 assert after_plan['requirements']==before['data']['canonical']['requirements']
 for old,new in zip(before['data']['canonical']['tasks'],after_plan['tasks']):
  for key in ['task_id','title','description','requirements','depends_on','acceptance_criteria','verification_steps','target_artifacts']:assert old.get(key)==new.get(key),(old['task_id'],key)
 return after
initial=call('initial',['show',PLAN]);plan=initial['data']['canonical'];units={t['task_id']:t for t in plan['tasks']};unit=units['TASK-011']
assert plan['revision']==427 and unit['status']=='in_progress' and units['TASK-009']['status']=='blocked'
assert [x['criterion'] for x in dv['criteria']]==unit['acceptance_criteria'] and len(dv['criteria'])==4
consumer=' Current separate consumer R6 evidence: '+' '.join(x['evidence'] for x in cv['criteria'])
for n,row in enumerate(dv['criteria'],1):
 update('criterion'+str(n),'record-evidence','TASK-011',dict(evidence_type='runtime',result_status='passed',description='Criterion: '+row['criterion']+' Applicable planned verification: '+'; '.join(unit['verification_steps']),locator_or_command=da['path']+' SHA256 '+da['sha256']+'; '+di['path']+' SHA256 '+di['sha256']+'; '+ca['path']+' SHA256 '+ca['sha256']+'; '+ci['path']+' SHA256 '+ci['sha256'],observed_result=row['evidence']+consumer+' The distinct current consumer condition is now discharged by its genuine verified result; old qualification/lifecycle outcomes retain their historical attribution. No family publication or scientific/nine-paper acceptance is inferred.',verification_level='runtime_observed',observation_source='agent',summary='Record original 011 exact lifecycle criterion with current PDF renewal and genuinely independent current engineering delivery.'))
update('complete011','update-task','TASK-011',dict(patch=dict(status='completed',blocker_reason=None),summary='All four original lifecycle criteria retain current engineering evidence and actual independent consumer qualification/delivery; historical fixture, proof and family boundaries remain explicit.'))
final=update('activate009','update-task','TASK-009',dict(patch=dict(status='in_progress',blocker_reason=None),summary='Activate original 009 for same independent target runtime renewal and full original proof-team current review, acceptance and implementation. This plan event launches no agent or native operation.'))
assert len(final['data']['canonical']['requirements'])==33 and len(final['data']['canonical']['tasks'])==34
print(json.dumps(dict(task_revision=state()['revision'],plan_revision=final['plan']['revision'],next='Observe actual tracker terminal, then current same-target admission; retain full six-function scientific team and later plan.')),flush=True)
