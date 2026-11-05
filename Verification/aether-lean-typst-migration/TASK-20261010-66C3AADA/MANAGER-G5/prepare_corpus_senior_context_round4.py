"""Construct complete senior context only after genuine current mapped registrations."""
from team import *
from datetime import datetime, timezone
s=state();o=s['orchestration'];assert s['status']=='open' and o['stage']=='active'
assert o['writer']=='/root/migration_manager_g5' and o['generation']==5
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'));import orchestration_state as owner
st=owner.current_subtask(o,'CORPUS-INVENTORY',s,ROOT,TASKDIR);assert st['round']==4
cids=owner.candidate_set(o,'CORPUS-INVENTORY',s,ROOT,TASKDIR);rids=owner.review_set(o,'CORPUS-INVENTORY',cids,ROOT,TASKDIR)
assert len(cids)==len(rids)==2
inspection=ref(BASE/'corpus-reviewer-final-inspections-round4.json');ins=json.loads((ROOT/inspection['path']).read_bytes())
assert ins['full_manager_inspection_complete'] is True and ins['baseline']==st['digest']
assert ins['first_assessment_barrier']==ref(BASE/'corpus-first-assessment-barrier-round4.json')
W=TASKDIR/'artifacts/orchestration/work';evidence={}
def add(r):
 r={k:r[k] for k in ('path','sha256')};assert ref(r['path'])==r,r;evidence[(r['path'],r['sha256'])]=r;return r
def p(path):return add(ref(path))
current_candidates=[];current_reviews=[]
for cid in cids:current_candidates.append(add(artifact_ref(o['candidates'][cid]['artifact_id'])))
for rid in rids:
 rr=o['reviews'][rid];assert rr['outcome']=='passed';current_reviews.append(add(artifact_ref(rr['findings'])))
for slot in ['A','B','RA','RB','SEN']:
 a=o['assignments']['G5-CORPUS-'+slot];assert a['state']=='completed' and a['observations']
for slot in ['RA','RB']:
 row=ins['reviewers'][slot];assert row['outcome']=='passed'
 add(row['source']);add(row['inspection']);add(row['terminal_observation'])
 canonical=artifact_ref('G5-CORPUS-'+slot+'-R4-REVIEW');assert canonical['sha256']==row['source']['sha256']
 assert (ROOT/canonical['path']).read_bytes()==(ROOT/row['source']['path']).read_bytes()
 p(W/('G5-CORPUS-'+slot)/'round4/first-assessment.json')
 p(W/('G5-CORPUS-'+slot)/'round3/first-assessment.json')
 p(W/('G5-CORPUS-'+slot)/'round2/first-assessment.json')
for name in ['corpus-first-assessment-barrier-round4.json','corpus-round4-candidate-inspection.json','corpus-round4-owner-map-inspection-addendum.json','corpus-round4-review-content-inspection.json','corpus-round4-reviewer-page-inspection.json','corpus-reviewer-final-inspections-round4.json','corpus-round4-reviewer-reads-terminal.json','corpus-round4-reviewer-read-inspector-alignment.json','corpus-round4-private-inspector-statement-alignment.json','corpus-round4-common-reader/common-observation.json','corpus-round4-common-reader/result.json','corpus-round4-common-reader/terminal.json']:
 p(BASE/name)
incidents=[]
for label,paths in [
 ('solver_B_round2',[W/'G5-CORPUS-B/round2/input-boundary-exception.json',W/'G5-CORPUS-B/round2/input-boundary-exception-addendum.json',BASE/'corpus-B-round2-input-boundary-disposition.json']),
 ('reviewer_RB_round2',[W/'G5-CORPUS-RB/round2/checkpoint-search-exposure.json',W/'G5-CORPUS-RB/round2/checkpoint-search-exposure-addendum.json',BASE/'corpus-RB-round2-checkpoint-exposure-disposition.json']),
 ('reviewer_RA_round3',[W/'G5-CORPUS-RA/round3/historical-summary-exposure.json',W/'G5-CORPUS-RA/round3/historical-summary-exposure-tool-addendum.json',BASE/'corpus-RA-round3-historical-summary-disposition.json'])]:
 incidents.append({'incident':label,'evidence':[p(x) for x in paths]})
for path in [W/'G5-CORPUS-RA/round4/implementation-check-failure.json',W/'G5-CORPUS-RA/round4/implementation-check-correction.json',W/'G5-CORPUS-RA/round4/implementation-check-correction.diff',W/'G5-CORPUS-RB/round4/applicability-check-failure.json',W/'G5-CORPUS-RB/round4/common-applicability-failure.json',W/'G5-CORPUS-RB/round4/check_complete_applicability_v2.py',W/'G5-CORPUS-RB/round4/check_common_applicability_v2.py',W/'G5-CORPUS-RA/round2/audit-wrapper-correction.json',W/'G5-CORPUS-RA/round2/audit-wrapper-correction.diff',W/'G5-CORPUS-RB/round2/inventory-check-failure.json',W/'G5-CORPUS-RB/round2/coverage-and-preservation.json',W/'G5-CORPUS-RB/round2/terminal-observations.json',W/'G5-CORPUS-SEN/round3/material-dispositions.json',W/'G5-CORPUS-SEN/round2/material-dispositions.json',W/'G5-CORPUS-SEN/r1/material-dispositions.json',W/'G5-CORPUS-SEN/r1v2/notice-disposition.json']:
 p(path)
snapshot=BASE/'corpus-SEN-round4-pre-input-task.json'
with snapshot.open('xb') as f:f.write((TASKDIR/'task.json').read_bytes())
assert ref(snapshot)['sha256']==ref(TASKDIR/'task.json')['sha256']
p(W/'G5-CORPUS-RB/round4/assessment-process-time-addendum.json')
v={'kind':'current_complete_mapped_senior_context','created_at':datetime.now(timezone.utc).isoformat(),'source_task_revision':s['revision'],'source_task_identity':ref(snapshot),'observed_live_task_path':str((TASKDIR/'task.json').relative_to(ROOT)),'observed_sha256':ref(snapshot)['sha256'],'source_identity_scope':'Historical construction observation only; later input/read events change current Task and do not rewrite this source identity. Raw Task is provenance-only, no full embedded history reading requirement.','round':4,'baseline':st['digest'],'candidate_ids':cids,'review_ids':rids,'current_candidates':current_candidates,'current_reviews':current_reviews,'current_final_inspection':inspection,'historical_incidents':incidents,'evidence':list(evidence.values()),'current_material_dispositions_needed':[
 'Reconcile actual current producer/version/lineage versus explicitly retained origin metadata. Both G06/G07 current_result objects agree including actual empty/nonnull dependencies; full rows are not byte-identical. Preserve both contributions and exact predecessor paths.',
 'Use the genuine G5 common public observation only in its unchanged covered scope with current applicability; its Task1332 is historical producer observation, not current senior lease. Current RA/RB outcomes, uncovered legacy readers and own draft gates remain separate.',
 'Preserve all three distinct historical exposure incident/addendum/disposition chains, both current and prior first/final assessments, unknown omitted content and actual continuation bounds. RB assigned B semantic source embeds accepted R3 historical summaries; that supplied historical context is attributable and not a current peer verdict. No pristine-context claim.',
 'Retain RA current exact pending-status checker failure/correction and RB current route-container/external-runtime-path checker failures/corrected scripts, plus original R2 assumption failures and all genuine successful terminals. Do not relabel failures or replay completed checks just for ownership transfer.',
 'Keep B affected-source correspondence attribution for descriptive round4 pilot successor wording versus exact round5 preimages/current records; use coherent actual current labels and preserve historical bytes. The exact final RB asynchronous observation addendum is included: an unconsumed handle did not establish a still-running process.',
 'Preserve every source qualification, canonical obligation, all452mirrors/16nonowner routes/106open duties, G04M/G05T separate016homes, D02specification and G48support-only. Full33requirements/34units/ninepapers and original Foundations COMPLETE-export duty remain.',
 'Select exact actual senior version/status and current decision references; preserve all old current_* metadata as history, exact map3215d67c preimage, all nine document rows and separate accepted implementer. No proposal grants a write or future actor.'
 ],'manager_comparison_limit':'Finite current comparison and all11candidate/all8review page inspections with exact reference/row checks; no new full manual source reread, native proof/qualification or expensive public-reader invocation. Actual mapped final reasoning remains independently attributable.','authority':'Context preparation only. No canonical mutation, native continuation, senior acceptance, map write or completion. Existing fresh role/settings/capacity, exact material message then committed inputs then same-native followup/read/checkpoints/NEW release remain required.'}
assert state()['revision']==s['revision']
pth=BASE/'corpus-current-senior-context-round4.json'
with pth.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
assert pth.stat().st_size<250000
print(json.dumps({'context':ref(pth),'evidence_count':len(evidence),'canonical_mutations':0,'native_wakes':0}),flush=True)
