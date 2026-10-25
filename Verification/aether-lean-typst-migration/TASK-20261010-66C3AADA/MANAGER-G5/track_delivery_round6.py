"""Track all four original011 criteria after both current pure owner returns."""
from track_progress import *
s=state()
assert s['orchestration']['subtasks']['NATIVE-DELIVERY']['verified'][-1]['result_id']=='G5-RESULT-NATIVE-DELIVERY-R6'
assert s['orchestration']['subtasks']['DELIVERY-CHECK']['verified'][-1]['result_id']=='G5-RESULT-DELIVERY-CHECK-R3'
i=json.loads((BASE/'native-delivery-r6-integration-inspection.json').read_bytes());assert i['status']=='passed'
t=next(x for x in call(['show',PLAN])['data']['canonical']['tasks'] if x['task_id']=='TASK-011')
assert t['status']=='in_progress' and [c['requirement'] for c in i['criteria']]==t['acceptance_criteria']
assert len(i['criteria'])==4 and len(t['verification_steps'])==3
mapping={1:[0,1],2:[0,1,2],3:[0],4:[2]}
for c in i['criteria']:
 steps=[t['verification_steps'][n] for n in mapping[c['criterion']]]
 progress('record-evidence','TASK-011',dict(evidence_type='inspection',result_status='passed',description='Criterion: '+c['requirement']+' Applicable planned verification: '+'; '.join(steps),locator_or_command='Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/MANAGER-G5/native-delivery-r6-integration-inspection.json; Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/MANAGER-G5/delivery-consumer-r3-inspection.json',observed_result=c['disposition']+' Current distinct ConsumerR3 also passes real provider admission, independent qualification-write exclusion and public retained accepted-pointer/source/native/visual/promotion checks with zero native/process attempts. Original R2 executions and nineteen lifecycle fixtures remain exact attributed history. Affected scientific pilot rebuild and final real nine-paper batch remain their later units; no unchanged native or test rerun.',verification_level='static_checks_passed',observation_source='agent',summary='Record current pure applicability for each original delivery criterion without conflating four criteria with three verification steps.'))
progress('update-task','TASK-011',dict(patch=dict(status='completed'),summary='All four original engineering criteria current after genuine same-owner pure qualification/runtime and distinct-consumer applicability; original native evidence retained, scientific/corpus gates remain later.'))
progress('update-task','TASK-009',dict(patch=dict(status='in_progress',blocker_reason=None),summary='Current delivery dependency restored. Continue the original complete six-role team for affected source/evidence bindings while preserving exact science and actual positive/negative/resource evidence.'))
