"""Track only genuine current original010 verification, then activate original011."""
from team import *
from track_progress import CMD,PLAN,AUTH
import time
import argparse
parser=argparse.ArgumentParser()
parser.add_argument('--task-revision',required=True,type=int)
parser.add_argument('--inspection-sha256',required=True)
parser.add_argument('--artifact-sha256',required=True)
parser.add_argument('--assessment-sha256',required=True)
args=parser.parse_args()
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'))
import orchestration_state as owner
s=state();o=s['orchestration'];a=o['assignments']['G5-PUBLICATION-INPUTS']
assert s['revision']==args.task_revision and o['writer']=='/root/migration_manager_g5' and o['stage']=='active'
assert a['native_id']=='/root/migration_manager_g5/publication_inputs'
assert a['state']=='completed' and a['round']==7
v=owner.verified_current(o,'PUBLICATION-INPUTS',s,ROOT,TASKDIR)
assert v['round']==7 and v['result_id']=='G5-RESULT-PUBLICATION-INPUTS-R7' and v['baseline']==o['subtasks']['PUBLICATION-INPUTS']['digest']
inspection=ref(BASE/'publication-four-module-r7-final-manager-inspection.json');assert inspection in v['inspection'] and inspection['sha256']==args.inspection_sha256
artifact=artifact_ref('G5-PUBLICATION-INPUTS-R7-RESULT');assert artifact['sha256']==args.artifact_sha256;assert artifact in [ref(TASKDIR/o['artifacts'][x]['path']) for x in v['artifacts']]
assert ref(BASE/'publication-four-module-r7-manager-assessment.json')['sha256']==args.assessment_sha256
assessment=json.loads((BASE/'publication-four-module-r7-manager-assessment.json').read_bytes());assert assessment['eligible'] and not assessment['pending']
sequence=0
def call(label,args,payload=None):
 global sequence
 sequence+=1;argv=CMD+args;t=time.monotonic();r=subprocess.run(argv,input=json.dumps(payload) if payload is not None else None,capture_output=True,text=True)
 p=BASE/('publication-r7-plan-'+str(sequence).zfill(2)+'-'+label+'.json')
 with p.open('x') as f:json.dump(dict(argv=argv,payload=payload,returncode=r.returncode,seconds=time.monotonic()-t,stdout=r.stdout,stderr=r.stderr),f,indent=2);f.write('\n')
 d=json.loads(r.stdout);assert r.returncode==0 and d['status']=='ok',ref(p)
 return d
def update(label,command,target,payload):
 before=call(label+'-before',['show',PLAN]);meta=before['plan']
 call(label+'-apply',[command,PLAN,target,'--expect-revision',str(meta['revision']),'--expect-sha256',meta['sha256'],'--input','-'],dict(payload,authority_basis=AUTH))
 after=call(label+'-after',['show',PLAN]);call(label+'-validate',['validate',PLAN]);assert after['plan']['revision']==meta['revision']+1
 print(json.dumps(dict(command=command,unit=target,revision=after['plan']['revision'],sha256=after['plan']['sha256'])),flush=True)
 return after
initial=call('initial',['show',PLAN]);plan=initial['data']['canonical'];assert plan['revision']==418
assert initial['plan']['sha256']=='9a87039519338223990310705d993cf9a84182235d82f213761bdb418a372a0d'
units={t['task_id']:t for t in plan['tasks']};unit=units['TASK-010']
assert unit['status']=='in_progress' and units['TASK-011']['status']=='blocked'
assert [x['criterion'] for x in v['criteria']]==unit['acceptance_criteria'] and len(v['criteria'])==3
for i,(row,step) in enumerate(zip(v['criteria'],unit['verification_steps']),1):
 update('criterion'+str(i),'record-evidence','TASK-010',dict(evidence_type='inspection',result_status='passed',description='Criterion: '+row['criterion']+' Planned verification: '+step,locator_or_command=artifact['path']+' SHA256 '+artifact['sha256']+'; '+inspection['path']+' SHA256 '+inspection['sha256'],observed_result=row['evidence']+' The runtime metadata successor retains original source/citation meaning and historical actual page evidence. Current PDF/combined delivery qualification, independent production consumer, scientific pilot and full nine-paper publication remain separately required.',verification_level='static_checks_passed',observation_source='agent',summary='Record current source preservation and exact runtime-reference applicability under all original010 criteria.'))
update('complete010','update-task','TASK-010',dict(patch=dict(status='completed',blocker_reason=None),summary='All three original source-input criteria are current with exact runtime reference, protected source identity and attributable historical native/page evidence. No new PDF or scientific acceptance inferred.'))
final=update('activate011','update-task','TASK-011',dict(patch=dict(status='in_progress',blocker_reason=None),summary='Activate original011 for the same delivery owner and distinct consumer to renew genuinely affected PDF/runtime acceptance and retain all original lifecycle/publication criteria. No assignment or native operation occurs in this plan event.'))
final_plan=final['data']['canonical']
assert len(final_plan['requirements'])==33 and len(final_plan['tasks'])==34
definition_keys=('task_id','title','action','acceptance_criteria','dependencies','design_basis','parallel_group','phase_id','requirement_ids','risks','target_artifacts','verification_steps')
requirement_keys=('requirement_id','title','outcome','intent','dependencies','acceptance_criteria','negative_requirements','source_ids')
for field,keys in [('tasks',definition_keys),('requirements',requirement_keys)]:
 assert [{key:row[key] for key in keys} for row in final_plan[field]]==[{key:row[key] for key in keys} for row in plan[field]]
assert state()['revision']==args.task_revision
print(json.dumps(dict(task_revision=state()['revision'],plan_revision=final['plan']['revision'],next='Observe actual tracker terminal, then existing delivery/target owner admissions under the complete original sequence.')),flush=True)
