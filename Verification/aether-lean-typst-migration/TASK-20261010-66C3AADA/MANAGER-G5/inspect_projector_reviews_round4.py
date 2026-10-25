from team import *
from unittest.mock import patch
sys.path.insert(0,str(ROOT/'tools/physics'));import formal_check as f;import run_confined as rc
s=state();assert s['revision']==704
refs={};rows={}
def collect(v):
 if isinstance(v,dict):
  if isinstance(v.get('path'),str) and isinstance(v.get('sha256'),str) and len(v['sha256'])==64:refs[(v['path'],v['sha256'])]={'path':v['path'],'sha256':v['sha256']}
  for x in v.values():collect(x)
 elif isinstance(v,list):
  for x in v:collect(x)
def load(r):assert ref(r['path'])==r;return json.loads((ROOT/r['path']).read_bytes())
expected={'A':'ec560704f7b85cdcdc04da5375a4e922cef4cac23396e379dfec48d0ff928751','B':'730a1b296ecb3a83d8b25947ce978e3940d6fc0e2e5023812e2d73050e2a71e8'}
with patch.object(rc.NativeSession,'run',side_effect=AssertionError('No native review verification')) as native,patch.object(rc,'_supervise_native',side_effect=AssertionError('No supervisor review verification')) as supervisor:
 for letter in 'AB':
  aid='G5-PROJECTOR-R'+letter;rr=ref(str((TASKDIR/'artifacts/orchestration/work'/aid/'review-round4.json').relative_to(ROOT)));assert rr['sha256']==expected[letter];r=load(rr);collect(r)
  assert r['assignment_id']==aid and r['outcome']=='passed' and r['round']==4 and r['candidate']==artifact_ref('G5-PROJECTOR-'+letter+'-R4-CANDIDATE')
  baseline=r['baseline']['sha256'] if isinstance(r['baseline'],dict) else r['baseline'];assert baseline==s['orchestration']['subtasks']['PROJECTOR']['digest']
  criteria=r['criteria'] if letter=='A' else r['criterion_findings'];assert [c['requirement'] for c in criteria]==s['orchestration']['subtasks']['PROJECTOR']['baseline']['criteria']
  assert not r.get('mandatory_corrections',r.get('mandatory_defects'))
  first=r['current_first_assessment'] if letter=='A' else r['independence']['first_assessment'];firstdata=load(first);collect(firstdata);assert firstdata['candidate']==r['candidate']
  assert not r['independence']['other_current_candidate_access'] and not r['independence']['other_current_verdict_access'] and not r['independence']['current_senior_access']
  check=r['operational_evidence']['pure_check'] if letter=='A' else r['performed_checks']['pure_current_audit'];d=load(check);collect(d);assert d['status']=='passed' and d['native_calls']==0 and not d['native_entry_attempts']
  delivery=r['review_delivery'];assert delivery['channel']=='research_draft'
  current=delivery['freshness'] if letter=='A' else delivery['current_handoff'];assert current['status']=='current'
  accepted=delivery.get('accepted_draft_record',delivery.get('accepted_draft'));p=load(accepted);collect(p)
  assert len(delivery['pages'])==(3 if letter=='A' else 2)
  if letter=='B':
   final=load(r['performed_checks']['final_current_checks']);collect(final);assert final['status']=='passed' and final['native_calls']==0
   for key in ['scientific_review','nonvacuity_review']:
    leaf=f._leaf(r[key],key);f._exact(leaf);a,_=f._owned(r[key],leaf);assert a['assignment_id']==aid and a['function']=='reviewer' and leaf['decision']=='approved'
    candidate=load(r['candidate']);assert leaf['target']==candidate['formal']['target'] and leaf['exports']==candidate['formal']['declaration_exports'];collect(leaf)
  rows[aid]={'review':rr,'candidate':r['candidate'],'first_assessment':first,'outcome':'passed_current_proposal','criteria':[{'criterion':c['requirement'],'finding':c['finding']} for c in criteria],'pure_check':check,'accepted_research_draft':accepted,'pdf':delivery['pdf'],'pages':delivery['pages'],'manager_visual_observation':'Manager directly viewed all3 RA and both RB actual PDF-derived pages. Equations/model/claims/status and remaining duties are readable; no clipping, overlap or missing-glyph boxes. RA paragraph crosses page2/3 normally; no repair required.','limits':'Current proposal review only, not final integrated formal acceptance, negatives or measured sufficiency.'}
 assert native.call_count==supervisor.call_count==0
size=0
for r in refs.values():
 raw=(ROOT/r['path']).read_bytes();assert hashlib.sha256(raw).hexdigest()==r['sha256'],r['path'];size+=len(raw)
barrier=ref(save('projector-round4-first-assessment-barrier.json',{'status':'current_mapped_first_assessments_preserved','actual_native':ref(str((BASE/'projector-r4-mapped-native-roster.json').relative_to(ROOT))),'records':{aid:row['first_assessment'] for aid,row in rows.items()},'finding':'Distinct same-native mapped reviewers bind only own exact current candidate and affirm no peer current verdict/candidate/senior exposure before their immutable current first assessments. No new initial-independent-pass claim.','early_director_exposure':ref(str((BASE/'projector-r4-director-read-timing-disposition.json').relative_to(ROOT))),'disposition':'Earlier Director-only A PDF exposure remains recorded. No argument/comparative verdict was transmitted to the current solvers/reviewers; actual same-native contracts/read receipts and preserved first assessments support continuing the originating review sequence. Director layout evidence is not a scientific review substitute.'}))
p=save('projector-reviews-manager-inspection-round4.json',{'status':'passed_current_review_handoffs','reviews':rows,'hash_check':{'references':list(refs.values()),'count':len(refs),'bytes':size,'mismatches':[]},'direct_inspection':'Both full current review JSON packets and semantic pure-check results, complete pure-check/finalization drivers, exact typed RB scientific/nonvacuity leaves, original candidate source/proposals and all5 reviewer PDF pages inspected. Reference-only arrays checked computationally in full. No repeated native or full semantic validation run by manager; current reviewer pure evidence is attributed exactly.','candidate_inspection':ref(str((BASE/'projector-r4-candidate-byte-inspection.json').relative_to(ROOT))),'candidate_page_observations':ref(str((BASE/'projector-r4-manager-page-observations.json').relative_to(ROOT))),'first_assessment_barrier':barrier,'native_calls':0,'remaining':'Current distinct senior synthesis/manager decision, separate implementation, genuine final integrated source scientific/model/formal leaves, positive/two intended negatives/restorations/measured sufficiency. Original012/013 and every later unit remain.','editorial_observation':ref(str((BASE/'pilot-apa-particle-observation-for-task013.json').relative_to(ROOT)))});print(json.dumps({'inspection':ref(p),'first_assessment_barrier':barrier,'references':len(refs),'bytes':size}),flush=True)
