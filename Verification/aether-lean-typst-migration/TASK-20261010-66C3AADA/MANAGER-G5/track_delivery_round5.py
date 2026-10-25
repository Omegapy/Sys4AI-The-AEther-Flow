"""Restore original011 from current independently owned producer and consumer."""
from track_progress import *
s=state();v=s['orchestration']['subtasks']['NATIVE-DELIVERY']['verified'][-1];assert v['result_id']=='G5-RESULT-NATIVE-DELIVERY-R5'
i=json.loads((BASE/'native-delivery-r5-integration-inspection.json').read_bytes());assert i['status']=='passed_original_four_engineering_criteria'
t=next(x for x in call(['show',PLAN])['data']['canonical']['tasks'] if x['task_id']=='TASK-011');assert t['status']=='in_progress'
assert [c['criterion'] for c in i['criteria']]==t['acceptance_criteria']
for c,step in zip(i['criteria'],t['verification_steps']):
 progress('record-evidence','TASK-011',dict(evidence_type='inspection',result_status='passed',description='Criterion: '+c['criterion']+' Planned verification step: '+step,locator_or_command='Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/MANAGER-G5/native-delivery-r5-integration-inspection.json; Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/work/G5-DELIVERY-CHECK/round2/result.json',observed_result=c['evidence'],verification_level='runtime_observed',observation_source='agent',summary='Record current exact native delivery implementation, genuine qualification and independent actual consumer evidence.'))
progress('update-task','TASK-011',dict(patch=dict(status='completed'),summary='Original four engineering criteria current; separately owned genuine PDF qualification and actual independent compile/query/render/review/promotion/freshness verified. Scientific/corpus gates remain.'))
progress('update-task','TASK-009',dict(patch=dict(status='in_progress',blocker_reason=None),summary='Current delivery prerequisites and independent qualified target/witness context restored. Continue original full six-role current-version team, exact selected science and actual negative/calibration implementation.'))
