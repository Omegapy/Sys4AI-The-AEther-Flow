"""Retain verified delivery repair and reopen only the actual formal adapter gate."""
from track_progress import *

s = state()
assert s['revision'] == 530
assert s['orchestration']['subtasks']['NATIVE-DELIVERY']['verified'][-1]['result_id'] == 'G5-RESULT-NATIVE-DELIVERY-R3'
assert json.loads((BASE / 'native-delivery-round3-manager-assessment.json').read_text())['eligible']
p = call(['show', PLAN])['data']['canonical']
assert p['revision'] == 144
v = 'Verification/aether-lean-typst-migration/' + TASK + '/'
unit = next(x for x in p['tasks'] if x['task_id'] == 'TASK-011')
for criterion in unit['acceptance_criteria']:
    progress('record-evidence', 'TASK-011', {'evidence_type': 'inspection', 'result_status': 'passed',
        'description': 'Current corrected delivery engineering criterion: ' + criterion,
        'locator_or_command': v + 'MANAGER-G5/native-delivery-round3-integration-inspection.json; ' + v + 'MANAGER-G5/native-delivery-round3-manager-assessment.json; ' + v + 'work/G5-DELIVERY-CHECK/result.json',
        'observed_result': 'Original unchanged source/schema/profile and retained19 lifecycle checks remain verified. Measured Task traversal defect was adopted through its proper owner with52 full-module and focused invalidation checks. Distinct genuine consumer own admission0.235s,10054ms whole document under unchanged300000ms, actual compile/query/PDF/all-page review, normal local draft promotion and pure current reader passed. Canonical Task530 verifies all four original011 criteria. Scientific candidates/corpus publication and preserved engineering punctuation remain outside this bounded result.',
        'verification_level': 'static_checks_passed', 'observation_source': 'agent',
        'summary': 'Record current original011 repair and independent actual engineering delivery without repeating qualification.'})
progress('update-task', 'TASK-011', {'patch': {'status': 'blocked', 'blocker_reason': 'Delivery timing defect is verified repaired at Task530. Current shared formal adapter dependency TASK-008 is being reopened for the independently observed Lean request/name representation defect; retain exact delivery/source/PDF evidence and refresh only affected final bindings after owner correction.'},
    'summary': 'Hold current dependency eligibility during bounded formal adapter correction; delivery repair itself is verified and retained.'})
progress('update-task', 'TASK-008', {'patch': {'status': 'in_progress'}, 'confirmed': True,
    'summary': 'Reopen original exporter/acceptance-adapter implementation for actual formal_missing_declaration_report interface defect. Same native owner, synthetic reproducer, preserved structural authentication; unchanged OS/PDF boundary qualifications retained.'})
print(json.dumps({'plan': call(['show', PLAN])['plan'], 'task_revision': state()['revision']}), flush=True)
