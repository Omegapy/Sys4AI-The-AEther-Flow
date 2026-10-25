"""Record current original011 engineering verification and release original009."""
from track_progress import *

assert state()['revision'] == 478
assert state()['orchestration']['subtasks']['NATIVE-DELIVERY']['verified']
v = 'Verification/aether-lean-typst-migration/' + TASK + '/'
r = json.loads((ROOT / (v + 'work/G5-NATIVE-DELIVERY/result-round2.json')).read_text())
a = json.loads((BASE / 'native-delivery-round2-manager-assessment.json').read_text())
assert a['eligible'] and not a['pending']
p = call(['show', PLAN])['data']['canonical']
assert p['revision'] == 131
t = next(x for x in p['tasks'] if x['task_id'] == 'TASK-011')
assert t['status'] == 'in_progress'
locator = '; '.join([v + 'MANAGER-G5/native-delivery-round2-inspection.json',
    v + 'MANAGER-G5/native-delivery-round2-manager-assessment.json',
    str((TASKDIR / 'artifacts/orchestration/G5-NATIVE-DELIVERY-R2-RESULT.json').relative_to(ROOT))])
for row, criterion in zip(r['criteria'], t['acceptance_criteria']):
    assert row['criterion'] == criterion
    progress('record-evidence', 'TASK-011', {'evidence_type': 'inspection', 'result_status': 'passed',
        'description': 'Original implementation criterion: ' + criterion,
        'locator_or_command': locator,
        'observed_result': row['evidence'] + ' Current same-owner implementation is verified at Task478 after complete source/guide/schema/test inspection,114 current reference checks,46 bounded live source/profile checks and zero-native-call query-context validation. Nineteen focused tests, genuine pinned PDF boundary/render qualification and complete pure runtime inventory reads passed. Protected upstream sources and all original science/publication gates are preserved.',
        'verification_level': 'static_checks_passed', 'observation_source': 'agent',
        'summary': 'Record bounded current native-delivery implementation evidence and exact criterion limits.'})
progress('record-evidence', 'TASK-011', {'evidence_type': 'not_exercised', 'result_status': 'not_exercised',
    'description': 'Planned verification step: ' + t['verification_steps'][1],
    'locator_or_command': locator,
    'observed_result': 'Actual real pilot/native-YAML citation and every-page manuscript layout, accepted scientific assembly, full production build/reuse/promotion and exact nine-document canonical PDF/family publication remain assigned later original units. Current011 evidence is engineering implementation, deterministic recovery/input guards, one retained engineering PDF qualification and fixed label query; it does not substitute for those real-pilot/final-batch observations.',
    'verification_level': 'not_exercised', 'observation_source': 'agent',
    'summary': 'Preserve original later pilot/final-batch observation requirement without claiming it from fixtures.'})
progress('update-task', 'TASK-011', {'patch': {'status': 'completed'},
    'summary': 'All original011 implementation criteria verified under current bindings; actual later pilot/content/layout/publication gates remain explicitly unexercised.'})
progress('update-task', 'TASK-009', {'patch': {'status': 'in_progress', 'blocker_reason': None},
    'summary': 'Approved sequencing prerequisite011 is verified. Refresh same independent target owner against current R5 framework, then rebind the full original009 team with current delivery inputs; old target runs remain historical.'})
print(json.dumps({'plan': call(['show', PLAN])['plan'], 'task_revision': state()['revision']}))
