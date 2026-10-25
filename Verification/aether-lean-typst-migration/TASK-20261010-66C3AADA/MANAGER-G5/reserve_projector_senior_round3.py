from team import *
s=state();assert s['revision']==590
for x in 'AB':
 assert s['orchestration']['assignments']['G5-PROJECTOR-R'+x]['state']=='completed'
 assert s['orchestration']['reviews']['G5-REVIEW-PROJECTOR-'+x+'-R3']['outcome']=='passed'
aid='G5-PROJECTOR-SEN';policy=json.loads((ROOT/artifact_ref('G5-POLICY-PROJECTOR')['path']).read_text())
assert policy['participants'][aid]=={'namespace':str((TASKDIR/'artifacts/orchestration/work'/aid/'collaboration').relative_to(ROOT)),'subtask_id':'PROJECTOR'}
p=BASE/'projector-senior-instructions-round3.md'
context=[artifact_ref('G5-PROJECTOR-'+x+'-R3-CANDIDATE') for x in 'AB']+[artifact_ref('G5-PROJECTOR-R'+x+'-R3-REVIEW') for x in 'AB']+[ref(str(p.relative_to(ROOT))),ref(str((BASE/'projector-reviews-manager-inspection-round3.json').relative_to(ROOT))),ref(str((BASE/'projector-round3-first-assessment-barrier.json').relative_to(ROOT)))]
reserve('PROJECTOR',aid,'SENIOR','physics-mathematics-researcher','Coherent mathematical-physics synthesis of both complete current proposals and their distinct mapped reviews, exact fixed hypotheses/model scope, justified source selection and bounded full original Gate A/calibration implementation design.',extra_context=context,instructions=p.read_text(),available_slots=2)
print(json.dumps({'revision':state()['revision'],'contract':ref(str((BASE/('contract-'+aid+'.json')).relative_to(ROOT)))}),flush=True)
