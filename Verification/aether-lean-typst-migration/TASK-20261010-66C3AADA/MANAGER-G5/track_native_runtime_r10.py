"""Track current original007/008 engineering, preserving later scientific gates."""
from team import *
from track_progress import CMD,PLAN,AUTH
import time
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'))
import orchestration_state as owner
s=state();o=s['orchestration'];assert s['revision']==1076 and o['assignments']['G5-NATIVE']['state']=='completed'
v=owner.verified_current(o,'NATIVE-TRUST',s,ROOT,TASKDIR)
assert v['round']==10 and v['result_id']=='G5-RESULT-NATIVE-R10' and v['baseline']==o['subtasks']['NATIVE-TRUST']['digest']
inspection=ref(BASE/'native-runtime-r10-final-manager-inspection.json');assert inspection in v['inspection'] and inspection['sha256']=='341fa285c4bc4879896333f1eaf8166ffefd365b2b4cd748b5c39e9a7d6231d3'
artifact=artifact_ref('G5-NATIVE-R10-RESULT');assert artifact['sha256']=='d03e653a133569439de80bffffc6d6fb56974f00e18f4894e1b9207786188b46'
assessment=json.loads((BASE/'native-runtime-r10-manager-assessment03.json').read_bytes());assert assessment['eligible'] and not assessment['pending']
sequence=0
def call(label,args,payload=None):
    global sequence
    sequence+=1;argv=CMD+args;t=time.monotonic();r=subprocess.run(argv,input=json.dumps(payload) if payload is not None else None,capture_output=True,text=True)
    path=BASE/('native-r10-plan-'+str(sequence).zfill(2)+'-'+label+'.json')
    with path.open('x') as f:json.dump(dict(argv=argv,payload=payload,returncode=r.returncode,seconds=time.monotonic()-t,stdout=r.stdout,stderr=r.stderr),f,indent=2);f.write('\n')
    d=json.loads(r.stdout);assert r.returncode==0 and d['status']=='ok',ref(path)
    return d
def update(label,command,target,payload):
    before=call(label+'-before',['show',PLAN]);meta=before['plan']
    call(label+'-apply',[command,PLAN,target,'--expect-revision',str(meta['revision']),'--expect-sha256',meta['sha256'],'--input','-'],dict(payload,authority_basis=AUTH))
    after=call(label+'-after',['show',PLAN]);call(label+'-validate',['validate',PLAN]);assert after['plan']['revision']==meta['revision']+1
    print(json.dumps(dict(command=command,unit=target,revision=after['plan']['revision'],sha256=after['plan']['sha256'])),flush=True)
    return after
initial=call('initial',['show',PLAN]);plan=initial['data']['canonical'];assert plan['revision']==336
units={t['task_id']:t for t in plan['tasks']}
assert units['TASK-006']['status']=='completed' and units['TASK-007']['status']=='in_progress' and units['TASK-008']['status']==units['TASK-010']['status']=='blocked'
for unit_id,rows in [('TASK-007',v['criteria'][:3]),('TASK-008',v['criteria'][3:])]:
    unit=units[unit_id];assert [x['criterion'] for x in rows]==unit['acceptance_criteria']
    if unit['status']=='blocked':update('activate008','update-task',unit_id,dict(patch=dict(status='in_progress',blocker_reason=None),summary='Current original007 engineering prerequisite is complete; record the genuinely affected current formal-import mechanism under unchanged implementation and limits.'))
    for i,(row,step) in enumerate(zip(rows,unit['verification_steps']),1):
        update(unit_id+'-criterion'+str(i),'record-evidence',unit_id,dict(evidence_type='inspection',result_status='passed',description='Criterion: '+row['criterion']+' Planned verification: '+step,
          locator_or_command=artifact['path']+' SHA256 '+artifact['sha256']+'; '+inspection['path']+' SHA256 '+inspection['sha256'],
          observed_result=row['evidence']+' Current original framework engineering only. The actual scientific pilot and intended Gate A negatives named in original009 remain a separate required current-owner step. Historical scientific/negative observations are not relabeled to this runtime; neither qualifying this mechanism nor plan tracking discharges that later production verification.',
          verification_level='runtime_observed',observation_source='agent',summary='Record current R10 boundary/import evidence and exact unchanged engineering applicability with explicit downstream scientific limits.'))
    update('complete'+unit_id[-3:],'update-task',unit_id,dict(patch=dict(status='completed',blocker_reason=None),summary='Original engineering criteria are current under actual R10 qualification and manager verification. Independent target, scientific positive/negative/calibration and PDF/delivery evidence remain separately required.'))
final=update('activate010','update-task','TASK-010',dict(patch=dict(status='in_progress',blocker_reason=None),summary='Activate original010 for the same publication-input owner to reconcile current runtime pin applicability while preserving source, citation, font and metadata meaning. No owner dispatch or source change occurs in this plan event.'))
assert len(final['data']['canonical']['requirements'])==33 and len(final['data']['canonical']['tasks'])==34
print(json.dumps(dict(task_revision=state()['revision'],plan_revision=final['plan']['revision'],next='Observe actual tracker terminal, then same publication-input owner material admission.')),flush=True)
