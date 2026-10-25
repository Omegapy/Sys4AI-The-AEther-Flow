"""Restore original008 with current name repair; downstream gates stay held."""
from track_progress import *

p = call(['show', PLAN])['data']['canonical']; assert p['revision'] == 150
s = state(); assert s['orchestration']['subtasks']['NATIVE-TRUST']['verified'][-1]['result_id'] == 'G5-RESULT-NATIVE-R7'
assert json.loads((BASE / 'native-round7-manager-assessment.json').read_text())['eligible']
v = 'Verification/aether-lean-typst-migration/' + TASK + '/'
r = json.loads((ROOT / (v + 'work/G5-NATIVE/result-round7.json')).read_text())
unit = next(t for t in p['tasks'] if t['task_id'] == 'TASK-008')
for i, criterion in enumerate(unit['acceptance_criteria']):
    row = r['criteria'][i + 3]; assert row['requirement'] == criterion
    progress('record-evidence', 'TASK-008', {'evidence_type': 'inspection', 'result_status': 'passed',
        'description': 'Current repaired exporter/adapter criterion: ' + criterion,
        'locator_or_command': v + 'MANAGER-G5/native-round7-inspection.json; ' + v + 'MANAGER-G5/native-round7-manager-assessment.json; ' + v + 'work/G5-NATIVE/result-round7.json',
        'observed_result': row['observation'] + ' Exact independently reviewed three-file repair verified542 after71 direct/91 preserved references,20 focused checks and genuine current qualification-owner exports/import validation; root zero-native pure reopen passed. Complete29-message/32-target current assessment is eligible. Retained OS/PDF/profile contexts are unchanged. Proper qualified target/manager graph refresh and original009 scientific team remain outstanding.',
        'verification_level': 'static_checks_passed', 'observation_source': 'agent',
        'summary': 'Record bounded current implementation evidence and exact downstream limits; no repeated native check.'})
progress('update-task', 'TASK-008', {'patch': {'status': 'completed'},
    'summary': 'Original exporter/adapter implementation criteria restored after exact name-identity correction and current engineering/import evidence. Downstream delivery dependency and independent target refresh continue through their existing owners.'})
print(json.dumps({'plan': call(['show', PLAN])['plan'], 'task_revision': state()['revision']}), flush=True)
