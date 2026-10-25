"""Record only inspected original012 completion, then release its original successor."""
from team import *
from track_progress import call, progress, PLAN

s=state();assert s['revision']==810
artifact=artifact_ref('G5-PILOT-DELIVERY-STAGE012-R2')
assert artifact['sha256']=='d914d42c1fcb4d262a54546fd68f0381985b6b9e36e9a36352c1b9b7ae8d4e09'
assert s['orchestration']['assignments']['G5-PILOT-DELIVERY']['state']=='active'
inspection=ref(str((BASE/'pilot-stage012-manager-inspection-round2.json').relative_to(ROOT)))
assert inspection['sha256']=='493d45c930473f433ccee9de5f50b234bf64ed0a88bfdb43a0cd0d0d67247878'
assessment=ref(str((BASE/'pilot-stage012-manager-assessment-round2.json').relative_to(ROOT)))
assert json.loads((ROOT/assessment['path']).read_bytes())['eligible']
plan=call(['show',PLAN])['data']['canonical']
assert plan['revision']==239
t=next(t for t in plan['tasks'] if t['task_id']=='TASK-012')
assert t['status']=='in_progress' and next(t for t in plan['tasks'] if t['task_id']=='TASK-013')['status']=='planned'
observations=[
 'Actual current owner read the complete communication parent, pinned physics specialization, adapter and material evidence in order with exact provenance. Manager read both complete native sources and current semantic review. The unchanged account explains the real-vector-space question, c>0 normalization, ordered bilinear cancellation, idempotence, concrete model, physical interpretation and exact pointwise limits without a tactic transcript; actual2-page draft reviewed.',
 'Same accountable owner freshly compared all8dimensions and repeated abstract/body/conclusion claims to exact accepted Lean source and genuine independent scientific/model evidence. Manager inspected that comparison and exact register/correspondence/context. Actual native query uniquely resolved all15pilot and4note labels. Idempotence retains its orthogonality proof dependency; no symmetry, nondegeneracy, universal dimension, global foliation, source recovery or formal units proof is added. Corrected van Elst is visible in current citation/reference.',
 'Actual current validator accepts the unchanged unresolved-specification note and rejects its preserved attempted proof disposition with formal_disposition_without_proof. Its sole current PDF page visibly says research_draft/not accepted proof, with no counterexample or impossibility claim. All3draft pages, exact source/label/citation links, blank author metadata and complete visible credit were checked; both draft promotions are current. This completes012 only; genuine013 accepted_result and final six-criterion verification remain pending.'
]
for i in range(3):
 progress('record-evidence','TASK-012',{'evidence_type':'inspection','result_status':'passed','description':'Criterion: '+t['acceptance_criteria'][i]+' Planned verification step: '+t['verification_steps'][i],'locator_or_command':artifact['path']+' SHA256 '+artifact['sha256']+'; '+inspection['path']+' SHA256 '+inspection['sha256']+'; '+assessment['path'],'observed_result':observations[i],'verification_level':'runtime_observed','observation_source':'agent','summary':'Record original012 criterion '+str(i+1)+' from exact current narrative/correspondence and actual draft evidence.'})
progress('update-task','TASK-012',{'patch':{'status':'completed'},'summary':'All3 original012 criteria and planned checks pass with current draft delivery and explicit incomplete-note boundary; scientific013 remains separate.'})
progress('update-task','TASK-013',{'patch':{'status':'in_progress'},'summary':'Activate the original scientific pilot acceptance after actual012 completion; same current worker and authorized contract continue without a new scope or permission decision.'})
print(json.dumps({'task_revision':state()['revision'],'plan':call(['show',PLAN])['plan']}),flush=True)
