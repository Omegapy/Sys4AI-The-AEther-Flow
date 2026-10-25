"""Record current runtime applicability and reopen the next original execution gate."""
from track_progress import *
s=state();v=s['orchestration']['subtasks']['RUNTIME']['verified'][-1];assert v['result_id']=='G5-RESULT-RUNTIME-R4'
r=json.loads((ROOT/'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/work/G5-RUNTIME/round4/result.json').read_bytes())
t=next(x for x in call(['show',PLAN])['data']['canonical']['tasks'] if x['task_id']=='TASK-006')
for c,step in zip(r['criteria'],t['verification_steps']):
 progress('record-evidence','TASK-006',dict(evidence_type='inspection',result_status='passed',description='Criterion: '+c['criterion']+' Planned verification step: '+step,locator_or_command='Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/MANAGER-G5/runtime-reader-r4-inspection.json',observed_result=c['disposition']+' Current manager verification644 follows exact117-reference check; no provisioning/native rerun.',verification_level='static_checks_passed',observation_source='agent',summary='Record unchanged runtime applicability under current provider/dependencies.'))
progress('update-task','TASK-007',dict(patch=dict(status='in_progress',blocker_reason=None),summary='Original prerequisites are current; begin genuine affected qualification of already-installed native runner and pilot profile. No source adoption or scientific acceptance.'))
