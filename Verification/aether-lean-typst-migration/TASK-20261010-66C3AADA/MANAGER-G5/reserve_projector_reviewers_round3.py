"""Reserve distinct mapped reviewers before importing any scientific bodies."""
from team import *
s=state();assert s['revision']==570
assert set(s['orchestration']['candidates']) >= {'G5-CANDIDATE-PROJECTOR-A-R3','G5-CANDIDATE-PROJECTOR-B-R3'}
for aid in ['G5-PROJECTOR-A','G5-PROJECTOR-B']:assert s['orchestration']['assignments'][aid]['state']=='completed'
common=(BASE/'projector-reviewer-instructions-round3.md').read_text()
review_ref=ref(str((BASE/'projector-reviewer-instructions-round3.md').relative_to(ROOT)))
for letter,slots in [('A',2),('B',1)]:
 aid='G5-PROJECTOR-REVIEW-'+letter
 candidate='G5-CANDIDATE-PROJECTOR-'+letter+'-R3'
 candidate_ref=artifact_ref('G5-PROJECTOR-'+letter+'-R3-CANDIDATE')
 instructions=common+'\nExact mapping: review only '+candidate+' from G5-PROJECTOR-'+letter+'. Canonical exact candidate '+json.dumps(candidate_ref)+'. Do not read the other solver candidate or any other reviewer verdict before independently preserving your own first assessment. The baseline remains original009 round3; no reduction of proof/model/nonvacuity/negative/calibration duties.\n'
 reserve('PROJECTOR',aid,'REVIEWER-'+letter,'physics-mathematics-researcher',
  'Independent mathematical-physics adversarial verification of the complete assigned proposal, both exact proofs, concrete model and adopted-GR scope; own first assessment and native PDF handoff, no automatic physical acceptance from formal success.',
  extra_context=[candidate_ref,review_ref],instructions=instructions,available_slots=slots)
print(json.dumps({'revision':state()['revision'],'status':'both_reserved_no_candidate_body_read'}),flush=True)
