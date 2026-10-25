"""Serialize the existing plan's affected runtime prerequisite transitions."""
from operate import *
from track_progress import CMD, PLAN, AUTH
from resume_from_r958 import run, keep
import copy

pf=ROOT/'Implementation_Plans/Plan_aether-flow-full-lean-4-and-typst-migration_2026-10-10_626FC890/plan.json'
s=state();o=s['orchestration']
assert s['revision']==1043 and o['writer']=='/root/migration_manager_g5' and o['generation']==5 and o['stage']=='active'
assert all(a['state'] in ['completed','revoked'] for a in o['assignments'].values() if a['function']!='manager')
old=json.loads(pf.read_bytes())
assert old['revision']==313 and old['status']=='in_progress'
assert ref(pf)['sha256']=='0e7f091a8c44ee0f7216668809a1284862e01cfced570c819b6eda334fe8beef'
assert ref(BASE/'native-dependency-stage-manager-final-inspection.json')['sha256']=='fd14344b1e067732221f64fcd92053fa9ad49cfcfe79934fd7ea13445d1c8086'
pre=BASE/'runtime-dependency-plan-preimage-r313.json'
with pre.open('xb') as f:f.write(pf.read_bytes())
operations=[('TASK-015','blocked')]
for n in [14,13,12,9,11,8,10,7]:
 operations.extend([(f'TASK-{n:03d}','in_progress'),(f'TASK-{n:03d}','blocked')])
operations.append(('TASK-006','in_progress'))
reason='Await the exact two-root prepared-runtime successor and affected current-evidence renewal. The existing runtime is unchanged at this staging boundary; prior successful evidence remains preserved and attributable. Foundations partial candidates stay stopped and sealed.'
receipts=[]
for i,(unit,status) in enumerate(operations,1):
 current=json.loads(pf.read_bytes());rev=current['revision'];digest=ref(pf)['sha256']
 assert current['status']=='in_progress' and len(current['requirements'])==33 and len(current['tasks'])==34
 patch={'status':status}
 if status=='blocked':patch['blocker_reason']=reason
 payload={'patch':patch,'confirmed':True,'summary':('Reopen the existing runtime preparation prerequisite for its versioned two-root successor.' if unit=='TASK-006' else 'Reconcile the existing downstream unit before changing its runtime prerequisite; preserve its full scope and prior evidence.'),'authority_basis':AUTH}
 name=f'runtime-dependency-plan-{i:02d}-{unit}-{status}-execution.json'
 result=run(name,CMD+['update-task',PLAN,unit,'--expect-revision',str(rev),'--expect-sha256',digest,'--input','-'],payload)
 after=json.loads(pf.read_bytes());assert after['revision']==rev+1
 assert next(x for x in after['tasks'] if x['task_id']==unit)['status']==status
 receipts.append(ref(BASE/name))
 print(json.dumps({'operation':i,'unit':unit,'status':status,'plan_revision':after['revision']}),flush=True)
run('runtime-dependency-plan-final-validation.json',CMD+['validate',PLAN])
new=json.loads(pf.read_bytes())
assert new['requirements']==old['requirements']
mutable={'status','blocker_reason','pause_reason','skip_reason','skip_authority','completed_at'}
for a,b in zip(old['tasks'],new['tasks']):
 assert {k:v for k,v in a.items() if k not in mutable}=={k:v for k,v in b.items() if k not in mutable}
assert state()['revision']==1043
out={'preimage':ref(pre),'current':ref(pf),'plan_revision':new['revision'],'status':new['status'],'operations':receipts,'all_requirements_and_task_definitions_preserved':True,'requirements':33,'units':34,'Task_unchanged':ref(TASKDIR/'task.json'),'stage':'Runtime staging prerequisite only; no installed mutation or worker dispatch','states':{t['task_id']:t['status'] for t in new['tasks']}}
print(json.dumps({'outcome':keep('runtime-dependency-plan-reopened.json',out)}),flush=True)
