"""Original006 completion and original007 activation from current owner evidence."""
from team import *
from track_progress import CMD,PLAN,AUTH
import time
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'))
import orchestration_state as owner
s=state();o=s['orchestration'];assert s['revision']==1068
assert o['assignments']['G5-RUNTIME']['state']=='completed'
v=owner.verified_current(o,'RUNTIME',s,ROOT,TASKDIR)
assert v['round']==6 and v['result_id']=='G5-RESULT-RUNTIME-R6'
assert v['baseline']==o['subtasks']['RUNTIME']['digest']
inspection=ref(BASE/'runtime-dependency-round6-final-manager-inspection.json')
assert inspection['sha256']=='7a896c954103563bf7c2c8af563405cc6bdcf80979ec6ea0302824b79707ab15' and inspection in v['inspection']
artifact=artifact_ref('G5-RUNTIME-R6-RESULT');assert artifact['sha256']=='5e71036138f1b6421d5be78bd4a7ad23bb767f4ec7448622d7e6a8a2cfb90a83'
evidence={x['criterion']:x['evidence'] for x in v['criteria']}
sequence=0
def call(label,args,payload=None):
    global sequence
    sequence+=1;argv=CMD+args;t=time.monotonic()
    r=subprocess.run(argv,input=json.dumps(payload) if payload is not None else None,capture_output=True,text=True)
    p=BASE/('runtime-r6-plan-'+str(sequence).zfill(2)+'-'+label+'.json')
    with p.open('x') as f:json.dump(dict(argv=argv,payload=payload,returncode=r.returncode,seconds=time.monotonic()-t,stdout=r.stdout,stderr=r.stderr),f,indent=2);f.write('\n')
    d=json.loads(r.stdout);assert r.returncode==0 and d['status']=='ok',ref(p)
    return d
def update(label,command,target,payload):
    before=call(label+'-before',['show',PLAN]);m=before['plan']
    call(label+'-apply',[command,PLAN,target,'--expect-revision',str(m['revision']),'--expect-sha256',m['sha256'],'--input','-'],dict(payload,authority_basis=AUTH))
    after=call(label+'-after',['show',PLAN]);call(label+'-validate',['validate',PLAN])
    assert after['plan']['revision']==m['revision']+1
    print(json.dumps(dict(operation=command,target=target,revision=after['plan']['revision'],sha256=after['plan']['sha256'])),flush=True)
    return after
initial=call('initial',['show',PLAN]);p=initial['data']['canonical'];units={t['task_id']:t for t in p['tasks']}
assert p['revision']==331 and p['status']=='in_progress'
assert units['TASK-006']['status']=='in_progress' and units['TASK-007']['status']=='blocked'
assert units['TASK-006']['acceptance_criteria']==o['subtasks']['RUNTIME']['baseline']['criteria']
for i,(c,step) in enumerate(zip(units['TASK-006']['acceptance_criteria'],units['TASK-006']['verification_steps']),1):
    update('criterion'+str(i),'record-evidence','TASK-006',dict(evidence_type='inspection',result_status='passed',description='Criterion: '+c+' Planned verification: '+step,
      locator_or_command=artifact['path']+' SHA256 '+artifact['sha256']+'; '+inspection['path']+' SHA256 '+inspection['sha256'],observed_result=evidence[c],verification_level='runtime_observed',observation_source='agent',
      summary='Record original006 criterion '+str(i)+' against current runtime R6 installation, actual offline compatibility and preserved original provenance. Distinct consumer qualification remains pending.'))
update('complete006','update-task','TASK-006',dict(patch=dict(status='completed',blocker_reason=None),summary='All three original runtime criteria are current after separately admitted installed dependency closure, genuine offline imports, preserved Python/exclusions, actual stopped owner and manager verification.'))
final=update('activate007','update-task','TASK-007',dict(patch=dict(status='in_progress',blocker_reason=None),summary='Activate original007 for the same native owner to adopt the exact selection-only runner reference and renew genuinely affected boundary/import qualification under unchanged limits. No native assignment or source mutation occurs in this tracking event.'))
assert len(final['data']['canonical']['requirements'])==33 and len(final['data']['canonical']['tasks'])==34
print(json.dumps(dict(task_revision=state()['revision'],plan_revision=final['plan']['revision'],next='Observe actual tracker terminal before current same-native admission.')),flush=True)
