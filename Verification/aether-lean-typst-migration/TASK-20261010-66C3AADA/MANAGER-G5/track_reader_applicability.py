"""Record current pure record/format evidence, preserving approved plan scope."""
from track_progress import *

assert json.loads((BASE/'format-reader-r5-manager-assessment.json').read_bytes())['eligible']
for task_id,work,inspection in [('TASK-005','G5-FORMAT/round5','format-reader-r5-inspection.json'),('TASK-003','G5-RECORDS/round4','records-capacity-inspection.json')]:
 task=next(x for x in call(['show',PLAN])['data']['canonical']['tasks'] if x['task_id']==task_id)
 result=json.loads((ROOT/('Verification/aether-lean-typst-migration/'+TASK+'/work/'+work+'/result.json')).read_bytes())
 for criterion in task['acceptance_criteria']:
  row=next(x for x in result['criteria'] if x['criterion']==criterion)
  progress('record-evidence',task_id,dict(evidence_type='inspection',result_status='passed',description='Current pure applicability criterion: '+criterion,
   locator_or_command=str((BASE/inspection).relative_to(ROOT)),observed_result=row['disposition']+' Current original-owner verification and manager inspection retain attribution and explicit native/scientific limits; no unchanged successful runtime check was repeated.',
   verification_level='static_checks_passed',observation_source='agent',summary='Record the current exact reader/format evidence without changing original scope.'))
 if task_id=='TASK-005':
  progress('update-task',task_id,dict(patch={'status':'completed'},summary='All original format criteria currently verified627; runtime/role and later native/delivery qualification remain separate.'))
