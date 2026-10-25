"""Track the separate observed runtime gaps after actual R11 verification."""
from operate import *
from track_progress import CMD,PLAN,AUTH
from resume_from_r958 import run,keep
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'))
import orchestration_state as owner

pf=ROOT/'Implementation_Plans/Plan_aether-flow-full-lean-4-and-typst-migration_2026-10-10_626FC890/plan.json'
s=state();o=s['orchestration'];assert s['revision']==1215 and o['writer']=='/root/migration_manager_g5' and o['stage']=='active'
assert all(a['state'] in ['completed','revoked'] for a in o['assignments'].values() if a['function']!='manager')
v=owner.verified_current(o,'NATIVE-TRUST',s,ROOT,TASKDIR);assert v['result_id']=='G5-RESULT-NATIVE-R11' and v['round']==11
intake=ref(BASE/'foundations-round2-four-missing-modules-runtime-intake.json');assert intake['sha256']=='a4ed4359578cae50aef02546a2afb73a84f34364ec74e309bcdd0a237e86a1e7'
old=json.loads(pf.read_bytes());assert old['revision']==395 and old['status']=='in_progress'
pre=BASE/'runtime-four-modules-plan-preimage-r395.json'
with pre.open('xb') as f:f.write(pf.read_bytes())
operations=[('TASK-007','blocked'),('TASK-010','in_progress'),('TASK-010','blocked'),('TASK-006','in_progress')]
reason='R11 exact human-authorized2000000000-byte native output ceiling is installed and engineering-verified at Task1215/G5-RESULT-NATIVE-R11. Four separately observed missing prepared Mathlib objects require the original runtime owner; retain old successful evidence and renew only actual final-dependency bindings. Original-consumer complete export remains pending. All33requirements/34units/ninepapers preserved.'
receipts=[]
for i,(unit,status) in enumerate(operations,1):
    current=json.loads(pf.read_bytes());rev=current['revision'];digest=ref(pf)['sha256']
    patch={'status':status}
    if status=='blocked':patch['blocker_reason']=reason
    payload={'patch':patch,'confirmed':True,'summary':'Reconcile the actual four-module runtime dependency repair before final downstream renewals; preserve verifiedR11cap and all original definitions.','authority_basis':AUTH+' Existing full-plan local provisioning authority for actual observed gaps, exact intake '+intake['path']+' SHA256 '+intake['sha256']+'. No extra output-limit change.'}
    name=f'runtime-four-modules-plan-{i:02d}-{unit}-{status}-execution.json'
    run(name,CMD+['update-task',PLAN,unit,'--expect-revision',str(rev),'--expect-sha256',digest,'--input','-'],payload)
    after=json.loads(pf.read_bytes());assert after['revision']==rev+1 and next(x for x in after['tasks'] if x['task_id']==unit)['status']==status
    receipts.append(ref(BASE/name));print(json.dumps({'operation':i,'unit':unit,'status':status,'plan_revision':after['revision']}),flush=True)
run('runtime-four-modules-plan-final-validation.json',CMD+['validate',PLAN])
new=json.loads(pf.read_bytes());assert new['revision']==399 and new['requirements']==old['requirements']
mutable={'status','blocker_reason','pause_reason','skip_reason','skip_authority','completed_at'}
for a,b in zip(old['tasks'],new['tasks']):assert {k:v for k,v in a.items() if k not in mutable}=={k:v for k,v in b.items() if k not in mutable}
assert len(new['requirements'])==33 and len(new['tasks'])==34 and state()['revision']==1215
result=dict(preimage=ref(pre),current=ref(pf),plan_revision=399,operations=receipts,requirements=33,units=34,definitions_and_evidence_preserved=True,native_r11_verification=v,intake=intake,states={x['task_id']:x['status'] for x in new['tasks']},scope='Currentness tracking only; installed2b and its actual engineering result preserved. No runtime files/qualification/scientific payload changed or new native dispatch.')
print(json.dumps({'result':keep('runtime-four-modules-plan-reopened.json',result)}),flush=True)
