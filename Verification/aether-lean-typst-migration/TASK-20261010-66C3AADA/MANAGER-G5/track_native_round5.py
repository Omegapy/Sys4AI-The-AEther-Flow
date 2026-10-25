"""Append current native framework applicability after genuine round5 verification."""
from track_progress import *

s = state()
assert s['revision'] == 469
assert s['orchestration']['subtasks']['NATIVE-TRUST']['verified']
p = call(['show', PLAN])['data']['canonical']
assert p['revision'] == 121
v = 'Verification/aether-lean-typst-migration/' + TASK + '/'
r = json.loads((ROOT / (v + 'work/G5-NATIVE/result-round5.json')).read_text())
inspection = ref(v + 'MANAGER-G5/native-round5-inspection.json')
assessment = ref(v + 'MANAGER-G5/native-round5-manager-assessment.json')
assert json.loads((ROOT / assessment['path']).read_text())['eligible']
locator = '; '.join([inspection['path'], assessment['path'],
    str((TASKDIR / 'artifacts/orchestration/G5-NATIVE-R5-RESULT.json').relative_to(ROOT))])
for identity, offset in [('TASK-007', 0), ('TASK-008', 3)]:
    unit = next(x for x in p['tasks'] if x['task_id'] == identity)
    if unit['status'] == 'blocked':
        progress('update-task', identity, {'patch': {'status': 'in_progress', 'blocker_reason': None},
            'summary': 'Current runner-bound native framework qualification and affected export/replay evidence are verified at Task469.'})
    for index, criterion in enumerate(unit['acceptance_criteria']):
        observed = r['criteria'][offset + index]
        assert observed['requirement'] == criterion
        progress('record-evidence', identity, {'evidence_type': 'inspection', 'result_status': 'passed',
            'description': 'Current round5 framework criterion: ' + criterion,
            'locator_or_command': locator,
            'observed_result': observed['observation'] + ' Manager independently inspected complete current evidence, rehashed69 direct and257 preserved references, reopened current pure validators with0 native calls, and verified all six criteria at Task469. Complete27-message/30-target collaboration assessment is eligible with no pending threads. Old projector-specific target graph and old profile-bound native leaves remain historical; actual independent target refresh, scientific Gate A and final pilot calibration remain TASK-009 after delivery stabilizes.',
            'verification_level': 'static_checks_passed', 'observation_source': 'agent',
            'summary': 'Record affected current framework applicability without rerunning unchanged native observations.'})
    progress('update-task', identity, {'patch': {'status': 'completed'},
        'summary': 'Original framework implementation criteria restored with genuine current runner-bound qualification and manager verification; original009 scientific gates remain open.'})
progress('update-task', 'TASK-011', {'patch': {'status': 'in_progress', 'blocker_reason': None},
    'summary': 'Reviewed private supervisor is adopted and native framework freshly verified. Resume same delivery owner through material-input and read admission gates for original011.'})
print(json.dumps({'plan': call(['show', PLAN])['plan'], 'task_revision': state()['revision']}))
