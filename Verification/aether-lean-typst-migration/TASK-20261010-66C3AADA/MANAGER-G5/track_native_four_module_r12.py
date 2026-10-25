"""Track current original007/008 engineering, preserving later scientific gates."""
from team import *
from track_progress import CMD,PLAN,AUTH
import time
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'))
import orchestration_state as owner
s=state();o=s['orchestration'];assert s['revision']==1243 and o['assignments']['G5-NATIVE']['state']=='completed'
v=owner.verified_current(o,'NATIVE-TRUST',s,ROOT,TASKDIR)
assert v['round']==12 and v['result_id']=='G5-RESULT-NATIVE-R12' and v['baseline']==o['subtasks']['NATIVE-TRUST']['digest']
inspection=ref(BASE/'native-four-module-r12-final-manager-inspection.json');assert inspection in v['inspection'] and inspection['sha256']=='c3c8c9adda3841dfc16bd2dd9d9cb5f00ec669238a5b762b81105a9a8c546271'
artifact=artifact_ref('G5-NATIVE-R12-RESULT');assert artifact['sha256']=='ef90c3c597273e022a2fb168a4381406c6351626dac652f7500f2759428a51af'
assessment_ref=ref(BASE/'native-four-module-r12-manager-assessment.json');assert assessment_ref['sha256']=='23548e198781bf4863a9cd149cf14569622666ffec8879fc81f2a8e7b8ec9b23'
assessment=json.loads((ROOT/assessment_ref['path']).read_bytes());assert assessment['eligible'] and not assessment['pending'] and len(assessment['assessments'])==42
assert assessment['assessments']==json.loads((BASE/'native-four-module-r12-assessment-payload02.json').read_bytes())['assessments']
assert all(x['owner']=='MANAGER-G5' and x['decision_kind']=='verification' and x['decision_id']=='NATIVE-TRUST' for x in assessment['assessments'])
sequence=0
def call(label,args,payload=None):
    global sequence
    sequence+=1;argv=CMD+args;t=time.monotonic();r=subprocess.run(argv,input=json.dumps(payload) if payload is not None else None,capture_output=True,text=True)
    path=BASE/('native-r12-plan-'+str(sequence).zfill(2)+'-'+label+'.json')
    with path.open('x') as f:json.dump(dict(argv=argv,payload=payload,returncode=r.returncode,seconds=time.monotonic()-t,stdout=r.stdout,stderr=r.stderr),f,indent=2);f.write('\n')
    d=json.loads(r.stdout);assert r.returncode==0 and d['status']=='ok',ref(path)
    return d
def update(label,command,target,payload):
    before=call(label+'-before',['show',PLAN]);meta=before['plan']
    call(label+'-apply',[command,PLAN,target,'--expect-revision',str(meta['revision']),'--expect-sha256',meta['sha256'],'--input','-'],dict(payload,authority_basis=AUTH))
    after=call(label+'-after',['show',PLAN]);call(label+'-validate',['validate',PLAN]);assert after['plan']['revision']==meta['revision']+1
    print(json.dumps(dict(command=command,unit=target,revision=after['plan']['revision'],sha256=after['plan']['sha256'])),flush=True)
    return after
initial=call('initial',['show',PLAN]);plan=initial['data']['canonical'];assert plan['revision']==408
assert initial['plan']['sha256']=='9c809d7903fdd8ff6069e3e5909eff7a7df2a8b2971f7c5b31f1c92f0a4e8320'
units={t['task_id']:t for t in plan['tasks']}
assert len(v['criteria'])==6 and [x['criterion'] for x in v['criteria']]==o['subtasks']['NATIVE-TRUST']['baseline']['criteria']
assert units['TASK-006']['status']=='completed' and units['TASK-007']['status']=='in_progress' and units['TASK-008']['status']==units['TASK-010']['status']=='blocked'
for unit_id,rows in [('TASK-007',v['criteria'][:3]),('TASK-008',v['criteria'][3:])]:
    unit=units[unit_id];assert [x['criterion'] for x in rows]==unit['acceptance_criteria']
    if unit['status']=='blocked':update('activate008','update-task',unit_id,dict(patch=dict(status='in_progress',blocker_reason=None),summary='Current original007 engineering prerequisite is complete; record the genuinely affected current formal-import mechanism under unchanged implementation and limits.'))
    for i,(row,step) in enumerate(zip(rows,unit['verification_steps']),1):
        update(unit_id+'-criterion'+str(i),'record-evidence',unit_id,dict(evidence_type='inspection',result_status='passed',description='Criterion: '+row['criterion']+' Planned verification: '+step,
          locator_or_command=artifact['path']+' SHA256 '+artifact['sha256']+'; '+inspection['path']+' SHA256 '+inspection['sha256'],
          observed_result=row['evidence']+' Current original framework engineering only. The actual scientific pilot and intended Gate A negatives named in original009 remain a separate required current-owner step. Historical scientific/negative observations are not relabeled to this runtime; neither qualifying this mechanism nor plan tracking discharges that later production verification.',
          verification_level='runtime_observed',observation_source='agent',summary='Record current R12 boundary/import evidence and exact unchanged engineering applicability with explicit downstream scientific limits.'))
    update('complete'+unit_id[-3:],'update-task',unit_id,dict(patch=dict(status='completed',blocker_reason=None),summary='Original engineering criteria are current under actual R12 qualification and manager verification. Independent target, scientific positive/negative/calibration and PDF/delivery evidence remain separately required.'))
final=update('activate010','update-task','TASK-010',dict(patch=dict(status='in_progress',blocker_reason=None),summary='Activate original010 for the same publication-input owner to reconcile current runtime pin applicability while preserving source, citation, font and metadata meaning. No owner dispatch or source change occurs in this plan event.'))
final_plan=final['data']['canonical']
assert len(final_plan['requirements'])==33 and len(final_plan['tasks'])==34
definition_keys=('task_id','title','action','acceptance_criteria','dependencies','design_basis','parallel_group','phase_id','requirement_ids','risks','target_artifacts','verification_steps')
requirement_keys=('requirement_id','title','outcome','intent','dependencies','acceptance_criteria','negative_requirements','source_ids')
for field,keys in [('tasks',definition_keys),('requirements',requirement_keys)]:
    assert [{key:row[key] for key in keys} for row in final_plan[field]]==[{key:row[key] for key in keys} for row in plan[field]]
assert state()['revision']==1243
print(json.dumps(dict(task_revision=state()['revision'],plan_revision=final['plan']['revision'],next='Observe actual tracker terminal, then same publication-input owner material admission.')),flush=True)
