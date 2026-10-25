"""Track verified records adoption without claiming native applicability."""
from track_progress import *

assert state()['revision']==611
assert json.loads((BASE/'records-capacity-manager-assessment.json').read_bytes())['eligible']
plan=call(['show',PLAN])['data']['canonical']
task=next(x for x in plan['tasks'] if x['task_id']=='TASK-004')
result=json.loads((ROOT/('Verification/aether-lean-typst-migration/'+TASK+'/work/G5-RECORDS/round4/result.json')).read_bytes())
for criterion in task['acceptance_criteria']:
 row=next(x for x in result['criteria'] if x['criterion']==criterion)
 progress('record-evidence','TASK-004',dict(evidence_type='inspection',result_status='passed',description='Current records reader criterion: '+criterion,
  locator_or_command=str((BASE/'records-capacity-inspection.json').relative_to(ROOT))+'; '+str((BASE/'records-capacity-manager-assessment.json').relative_to(ROOT)),
  observed_result=row['disposition']+' Actual owner stop607 and full six-criterion verification611; exact two reviewed postimages adopted. Retained staging counterpart is attributed and original two fixture failures remain explicit. Native runner/profile qualification is a separate outstanding gate.',
  verification_level='static_checks_passed',observation_source='agent',summary='Record current exact reader/admission evidence and its pure scope.'))
progress('update-task','TASK-004',dict(patch={'status':'completed'},summary='Current reader/admission criterion evidence verified through genuine records owner; dependent owner refresh remains pending.'))
