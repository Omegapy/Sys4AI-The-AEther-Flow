"""Conditional current senior context; all current mapped passes must exist first."""
from team import *
from datetime import datetime, timezone

live = TASKDIR / 'task.json'
task_before = ref(live)
s = state(); o = s['orchestration']
assert s['status'] == 'open' and o['stage'] == 'active'
assert o['writer'] == '/root/migration_manager_g5' and o['generation'] == 5
sys.path.insert(0, str(ROOT / '.agents/skills/agent-task/scripts'))
import orchestration_state as owner
st = owner.current_subtask(o, 'CORPUS-INVENTORY', s, ROOT, TASKDIR)
assert st['round'] == 5 and len(st['baseline']['criteria']) == 3
cids = owner.candidate_set(o, 'CORPUS-INVENTORY', s, ROOT, TASKDIR)
rids = owner.review_set(o, 'CORPUS-INVENTORY', cids, ROOT, TASKDIR)
assert set(cids) == {'G5-CANDIDATE-CORPUS-A-R5-C1', 'G5-CANDIDATE-CORPUS-B-R5'}
assert len(rids) == 2
for slot in ['A','B','RA','RB','SEN']:
    a=o['assignments']['G5-CORPUS-'+slot]
    assert a['state']=='completed' and a['observations']
inspection_ref=ref(BASE/'corpus-reviewer-current-inspections-reader-round5.json')
ins=json.loads((ROOT/inspection_ref['path']).read_bytes())
assert ins['full_manager_inspection_complete'] and ins['baseline']==st['digest']
assert set(ins['candidate_ids'])==set(cids) and set(ins['review_ids'])==set(rids)
assert ins['first_assessment_barrier']==ref(BASE/'corpus-first-assessment-barrier-reader-round5.json')
W=TASKDIR/'artifacts/orchestration/work'; evidence={}
def add(r):
    r={k:r[k] for k in ('path','sha256')};assert ref(r['path'])==r,r
    evidence[(r['path'],r['sha256'])]=r;return r
def p(path):return add(ref(path))
current_candidates=[add(artifact_ref(o['candidates'][cid]['artifact_id'])) for cid in cids]
current_reviews=[]
for rid in rids:
    review=o['reviews'][rid]; assert review['outcome']=='passed'
    slot=o['assignments'][review['assignment_id']]['slot']; row=ins['reviewers'][slot]
    assert row['outcome']=='passed' and row['review_id']==rid and row['candidate_id']==review['candidate_id']
    canonical=artifact_ref(review['findings']); current_reviews.append(add(canonical))
    assert canonical['sha256']==row['source']['sha256']
    assert (ROOT/canonical['path']).read_bytes()==(ROOT/row['source']['path']).read_bytes()
    for k in ['source','inspection','terminal_observation','first_assessment']:add(row[k])
    for prior_round in [2,3,4,5]:p(W/('G5-CORPUS-'+slot)/('round'+str(prior_round))/'first-assessment.json')
# Copy historical incident data only from the exact context already bound to the
# retained same senior; keep the source context itself, not merely copied leaves.
parent_path=str((BASE/'corpus-current-senior-context-round4.json').relative_to(ROOT))
parents=[r for r in o['assignments']['G5-CORPUS-SEN']['context'] if r['path']==parent_path]
assert len(parents)==1
parent_ref=add(parents[0]);parent=json.loads((ROOT/parent_ref['path']).read_bytes())
incidents=copy.deepcopy(parent['historical_incidents'])
assert {i['incident'] for i in incidents}=={'solver_B_round2','reviewer_RB_round2','reviewer_RA_round3'}
for item in incidents:
    for rr in item['evidence']:add(rr)
for name in ['corpus-first-assessment-barrier-reader-round5.json','corpus-reader-round5-candidate-inspection.json',
             'corpus-reader-round5-private-candidate-inspection.json','corpus-reader-round5-reviewer-page-inspection.json',
             'corpus-reviewer-final-inspections-reader-round5.json','corpus-reader-round5-review-registration-terminal.json',
             'corpus-manager-review-RA-reader-round5.json','corpus-A-reader-round5-correction1-source-inspection.json',
             'corpus-A-reader-round5-correction1-page-inspection.json','corpus-A-reader-round5-correction1-final-inspection.json',
             'corpus-A-reader-round5-correction1-registration-terminal.json','corpus-reader-round5-common-reader/common-observation.json',
             'corpus-reader-round5-common-reader/result.json','corpus-reader-round5-common-reader/terminal.json',
             'corpus-reader-round5-foundations-export-boundary.json','corpus-plan-context-reader-round5.json']:
    p(BASE/name)
p(W/'G5-CORPUS-A/round5/candidate.json')
p(W/'G5-CORPUS-RA/round5/review-result.json')
p(W/'G5-CORPUS-A/round5/correction1/correction-lineage.json')
p(BASE/'corpus-RA-reader-round5-correction1-review-chronology-note.json')
p(W/'G5-CORPUS-RA/round5/correction1/readable-v2/source-correction.json')
p(W/'G5-CORPUS-SEN/round4/material-dispositions.json')
add(inspection_ref)
snapshot=BASE/'corpus-SEN-reader-round5-pre-input-task.json'
raw=live.read_bytes(); assert hashlib.sha256(raw).hexdigest()==task_before['sha256'] and json.loads(raw)==s
with snapshot.open('xb') as f:f.write(raw)
assert ref(snapshot)['sha256']==task_before['sha256']
v={'kind':'current_complete_mapped_senior_context','created_at':datetime.now(timezone.utc).isoformat(),
   'source_task_revision':s['revision'],'source_task_identity':ref(snapshot),
   'observed_live_task_path':task_before['path'],'observed_sha256':task_before['sha256'],
   'source_identity_scope':'Exact historical construction snapshot only. Later input/read events require their own current lease; raw Task is provenance-only and does not require embedded history expansion.',
   'round':5,'baseline':st['digest'],'candidate_ids':cids,'review_ids':rids,
   'current_candidates':current_candidates,'current_reviews':current_reviews,
   'current_final_inspection':inspection_ref,'historical_context_source':parent_ref,
   'historical_incidents':incidents,'evidence':list(evidence.values()),
   'current_material_dispositions_needed':[
     'Reconcile current A correction1 producer/version/lineage versus B explicitly retained origin metadata. The G06/G07 current_result objects agree; full rows are not byte-identical merely because their science is unchanged. Select coherent metadata without erasing either contribution or original paths.',
     'Retain mandatory RA-R5-01, the original rejected A-R5/RA review and first assessment, actual immutable A-R5-C1 correction/diff/source/delivery, and the genuine same-RA current successor verdict. Current remaining-work metadata must agree across selected index/source/synthesis/implementation. Both original representative COMPLETE exports succeeded; completed Plan012/013/014 history remains distinct from this renewal under active015 and all remaining individual mathematical duties.',
     'Use the actual G5 common public Research observation only for exact unchanged covered checks, attributed to original Task1543 invocation and terminal. It is not the senior current lease or a new reviewer invocation. Actual uncovered legacy checks and current owner semantic/source/relationship/draft duties remain distinct.',
     'Preserve all three originating historical exposure incident/addendum/disposition chains, current and prior first/final assessments, omitted-content unknowns and actual continuation bounds. The exact parent R4 context remains historical source; its former pending-export shorthand is not current. No pristine-context claim or recovery of omitted history.',
     'Retain actual R5 caller/producer failures and narrow corrections with their actual scope, including original A promotion/read failure, B administrative version correction and manager schema-display corrections. No failure becomes a passing observation. Preserve actual completed native evidence with correct source/version applicability rather than rerunning it solely for ownership.',
     'Preserve RA correction1 own readable chronology clarification: its immutable affected first assessment preceded ACCESS to peer verdict/comparative feedback, not the prior existence of those verdicts. The exact post-assessment manager note supplied operational chronology only, not peer verdict content; retain both source/edition histories, unchanged first assessment and actual current readable successor.',
     'Preserve every source qualification, 138canonical items, all452mirrors/16nonowner routes/106open duties, separate G04M/G05T TASK016 homes, D02 specification and G48 support-only. Full33requirements/34units/ninepapers remain; no blanket scientific deferral or new physical law.',
     'Select exact current synthesis/version/status and material dispositions. Preserve original map4bf7ac62 preimage, all nine ordered document rows and separate accepted implementer. Proposed homes and current inventory do not grant an actor write authority or complete later scientific/publication work.'
   ],
   'manager_comparison_limit':'Initial current candidate comparison plus exact A correction1 affected field/source/delivery checks and direct all-page inspections are retained at their stated versions. Current mapped review inspection records supply their actual scope; no new full manual corpus reread, proof/native qualification or long public Research invocation is claimed.',
   'authority':'Context preparation only after actual current mapped passes/stops. No canonical mutation, senior wake, acceptance or map write. Fresh same-owner role/settings/capacity, material message, inputs, reads/admission/checkpoints and NEW release remain required.'}
assert ref(live)==task_before and state()==s
out=BASE/'corpus-current-senior-context-reader-round5.json'
with out.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
assert out.stat().st_size<250000
print(json.dumps({'context':ref(out),'evidence_count':len(evidence),'canonical_mutations':0,'native_wakes':0}),flush=True)
