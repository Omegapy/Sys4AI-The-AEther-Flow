"""Dependency-ordered currentness tracking for the exact authorized output cap."""
from operate import *
from track_progress import CMD,PLAN,AUTH
from resume_from_r958 import run,keep

pf=ROOT/'Implementation_Plans/Plan_aether-flow-full-lean-4-and-typst-migration_2026-10-10_626FC890/plan.json'
s=state();o=s['orchestration'];assert s['revision']==1207 and o['writer']=='/root/migration_manager_g5' and o['stage']=='active'
assert all(a['state'] in ['completed','revoked'] for a in o['assignments'].values() if a['function']!='manager')
assert ref(BASE/'foundations-round2-cap-stop-inspection.json')['sha256']=='45a9715ee1081afe1e6a30953f054bb745698da5ee5f36b4cfcde7d4461075ca'
authority=ref(BASE/'export-ceiling-2000000000-human-authority.json');assert authority['sha256']=='3634008f44b08465c1d914aa0963fa8534cf8f8f7fb60ebbba834d48c5d9a194'
old=load_json(pf) if 'load_json' in globals() else json.loads(pf.read_bytes())
assert old['revision']==381 and old['status']=='in_progress' and ref(pf)['sha256']=='77369f41df91aa2623663ed21c9dfb60ad3853dcd5014d8beb624f596843ea08'
pre=BASE/'native-output-r11-plan-preimage-r381.json'
with pre.open('xb') as f:f.write(pf.read_bytes())
operations=[('TASK-015','blocked')]
for n in [14,13,12,9,11,8]:operations.extend([(f'TASK-{n:03d}','in_progress'),(f'TASK-{n:03d}','blocked')])
operations.append(('TASK-007','in_progress'))
reason='Await exact human-authorized native selected export/staging ceiling2000000000 and genuinely affected current-evidence owner dispositions. All prior successful evidence and stopped sealed Foundations partial work are preserved; missing prepared objects remain separate. Recheck only actually affected bindings, not blanket proof/source campaigns.'
receipts=[]
for i,(unit,status) in enumerate(operations,1):
 current=json.loads(pf.read_bytes());rev=current['revision'];digest=ref(pf)['sha256']
 assert current['status']=='in_progress' and len(current['requirements'])==33 and len(current['tasks'])==34
 patch={'status':status}
 if status=='blocked':patch['blocker_reason']=reason
 payload={'patch':patch,'confirmed':True,'summary':('Reopen original native supervisor unit for the exact human-authorized decimal output ceiling, preserving all other limits and original criteria.' if unit=='TASK-007' else 'Reconcile downstream currentness before the native runner/profile change; preserve complete scope and all historical evidence.'),'authority_basis':AUTH+' Exact new human authority '+authority['path']+' SHA256 '+authority['sha256']+'.'}
 name=f'native-output-r11-plan-{i:02d}-{unit}-{status}-execution.json'
 run(name,CMD+['update-task',PLAN,unit,'--expect-revision',str(rev),'--expect-sha256',digest,'--input','-'],payload)
 after=json.loads(pf.read_bytes());assert after['revision']==rev+1 and next(x for x in after['tasks'] if x['task_id']==unit)['status']==status
 receipts.append(ref(BASE/name));print(json.dumps(dict(operation=i,unit=unit,status=status,plan_revision=after['revision'])),flush=True)
run('native-output-r11-plan-final-validation.json',CMD+['validate',PLAN])
new=json.loads(pf.read_bytes());assert new['requirements']==old['requirements']
mutable={'status','blocker_reason','pause_reason','skip_reason','skip_authority','completed_at'}
for a,b in zip(old['tasks'],new['tasks']):assert {k:v for k,v in a.items() if k not in mutable}=={k:v for k,v in b.items() if k not in mutable}
assert state()['revision']==1207
for unit in ['TASK-006','TASK-010']:assert next(x for x in new['tasks'] if x['task_id']==unit)==next(x for x in old['tasks'] if x['task_id']==unit)
out=dict(preimage=ref(pre),current=ref(pf),plan_revision=new['revision'],operations=receipts,requirements=33,units=34,all_definitions_preserved=True,unchanged_runtime006_and_publication_assets010=True,states={x['task_id']:x['status'] for x in new['tasks']},Task_unchanged=ref(TASKDIR/'task.json'),scope='Currentness tracking only. No installed source/profile/qualification, ceiling validation or scientific result changed by this helper; native goal stays active.')
print(json.dumps(dict(outcome=keep('native-output-r11-plan-reopened.json',out))),flush=True)
