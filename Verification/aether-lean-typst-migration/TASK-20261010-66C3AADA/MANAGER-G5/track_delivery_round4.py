"""Restore original011 current applicability and continue the original009 pilot."""
from track_progress import *
p = call(['show', PLAN])['data']['canonical']; assert p['revision'] == 154
assert state()['orchestration']['subtasks']['NATIVE-DELIVERY']['verified'][-1]['result_id'] == 'G5-RESULT-NATIVE-DELIVERY-R4'
assert json.loads((BASE / 'native-delivery-round4-manager-assessment.json').read_text())['eligible']
v = 'Verification/aether-lean-typst-migration/' + TASK + '/'
r = json.loads((ROOT / (v + 'work/G5-NATIVE-DELIVERY/round4/result-round4.json')).read_text())
progress('update-task', 'TASK-011', {'patch': {'status': 'in_progress', 'blocker_reason': None}, 'summary': 'Current original011 dependency refresh verified554; record exact retained implementation applicability without repeating native evidence.'})
unit = next(t for t in p['tasks'] if t['task_id'] == 'TASK-011')
for criterion, row in zip(unit['acceptance_criteria'], r['criteria']):
    assert row['requirement'] == criterion
    progress('record-evidence', 'TASK-011', {'evidence_type': 'inspection', 'result_status': 'passed',
        'description': 'Current retained delivery criterion: ' + criterion,
        'locator_or_command': v + 'MANAGER-G5/native-delivery-round4-inspection.json; ' + v + 'MANAGER-G5/native-delivery-round4-manager-assessment.json; ' + v + 'work/G5-NATIVE-DELIVERY/round4/result-round4.json',
        'observed_result': row['current_applicability'] + ' Canonical554 verifies all four original criteria;104 current exact refs and complete5-message/12-target eligible assessment. Pure current admission and retained accepted engineering draft freshness pass with native/process execution forbidden. Prior actual10054ms compile/query/PDF/all-page/promotion and19 lifecycle tests retain their own attribution. No new product/runtime/test operation, scientific/corpus or final calibration acceptance.',
        'verification_level': 'static_checks_passed', 'observation_source': 'agent', 'summary': 'Record current applicability after R7 name repair; preserve original criteria and evidence boundaries.'})
progress('update-task', 'TASK-011', {'patch': {'status': 'completed'}, 'summary': 'Original011 implementation is current after exact same-owner pure dependency refresh; original scientific/corpus publication remains later work.'})
progress('update-task', 'TASK-009', {'patch': {'status': 'in_progress', 'blocker_reason': None}, 'summary': 'Both demonstrated engineering gates are repaired and verified. Continue independent target approval and same sealed solver identities under fresh identical inputs, preserving full original six-role team, model/nonvacuity, negative cases and final calibration.'})
print(json.dumps({'plan': call(['show', PLAN])['plan'], 'task_revision': state()['revision']}), flush=True)
