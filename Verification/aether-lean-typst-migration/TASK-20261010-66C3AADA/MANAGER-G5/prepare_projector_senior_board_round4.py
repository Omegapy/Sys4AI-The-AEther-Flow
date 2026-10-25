from team import *
assert state()['revision']==710
refs=[ref(str((BASE/n).relative_to(ROOT))) for n in ['projector-r4-director-read-timing-disposition.json','projector-round4-first-assessment-barrier.json','projector-reviews-manager-inspection-round4.json']]
p={'operation_id':'projector_r4_timing_disposition','thread_id':'projector_r4_independence_timing','reply_to':None,'supersedes':None,'subtask':'PROJECTOR','type':'finding','title':'Current review timing and bounded independence disposition','body':'The Director viewed A current draft pages before the complete current canonical candidate set. Preserve that actual timing: it was not an untouched Director barrier. The Director was neither solver nor mapped reviewer; no argument, comparison or scientific verdict was transmitted to those participants. Current A/B and mapped RA/RB continued their same original native identities with exact own inputs; both current first assessments preceded peer current verdicts. The manager inspected current candidate bodies only after both actual mapped reviewer continuations. Current review passes and actual native draft handoffs are now canonical at revision710. No mandatory defect or observed participant contamination warrants a restart; do not describe this as a new independent initial pass. The separate final integrated-source RB review and full original negative/calibration gates remain.','phase':'peer-exchange','visibility':'findings','recipients':['MANAGER-G5','G5-PROJECTOR-SEN'],'requested_response':'Senior: preserve exact timing and attributable disposition in the current synthesis, and identify any actual unresolved consequence. Stop this exchange after that disposition unless new evidence changes it.','urgency':'routine','targets':[artifact_ref('G5-PROJECTOR-A-R4-CANDIDATE'),artifact_ref('G5-PROJECTOR-B-R4-CANDIDATE')],'evidence':refs,'limitations':['No new initial-independence claim; Director layout observation is not mapped scientific acceptance.'],'material':True}
r=collab('G5-POLICY-PROJECTOR','post',p);save('projector-senior-r4-timing-post-result.json',r)
pages=[];offset=0
while True:
 d=collab('G5-POLICY-PROJECTOR','digest',extra=('--items','20','--offset',str(offset)));pages.append(d)
 if d['remaining']==0:break
 offset+=len(d['items'])
save('projector-before-senior-digest-round4.json',pages)
items=[i for page in pages for i in page['items']]
snap=collab('G5-POLICY-PROJECTOR','snapshot',{'operation_id':'projector_senior_r4_manager','selected_ids':[i['message']['message_id'] for i in items]});save('projector-before-senior-snapshot-round4.json',snap)
print(json.dumps({'post':r,'messages':len(items),'snapshot':snap}),flush=True)
