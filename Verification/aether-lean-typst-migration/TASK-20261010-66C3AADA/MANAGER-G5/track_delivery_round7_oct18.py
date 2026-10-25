"""One ordinary plan operation for the verified current delivery refresh."""
from track_progress import *

sys.path.insert(0, str(ROOT / '.agents/skills/agent-task/scripts'))
import orchestration_state as owner

step = sys.argv[1]
s = state()
for sid, rid in [
    ('NATIVE-DELIVERY', 'G5-RESULT-NATIVE-DELIVERY-R7'),
    ('DELIVERY-CHECK', 'G5-RESULT-DELIVERY-CHECK-R4'),
    ('PROJECTOR-TARGETS', 'G5-RESULT-PROJECTOR-TARGETS-R8'),
]:
    assert owner.verified_current(s['orchestration'], sid, s, ROOT, TASKDIR)['result_id'] == rid
inspection = json.loads((BASE / 'native-delivery-r7-integration-inspection-oct18-v2.json').read_bytes())
assert inspection['status'] == 'passed'
plan = call(['show', PLAN])['data']['canonical']
t = next(x for x in plan['tasks'] if x['task_id'] == 'TASK-011')
assert [c['criterion'] for c in inspection['criteria']] == t['acceptance_criteria']
assert len(inspection['criteria']) == 4 and len(t['verification_steps']) == 3
mapping = {1: [0, 1], 2: [0, 1, 2], 3: [0], 4: [2]}
if step.startswith('criterion-'):
    assert t['status'] == 'in_progress'
    number = int(step.removeprefix('criterion-'))
    c = inspection['criteria'][number - 1]
    steps = [t['verification_steps'][i] for i in mapping[number]]
    progress('record-evidence', 'TASK-011', {
        'evidence_type': 'inspection', 'result_status': 'passed',
        'description': 'Criterion: ' + c['criterion'] + ' Applicable planned verification: ' + '; '.join(steps),
        'locator_or_command': str((BASE / 'native-delivery-r7-integration-inspection-oct18-v2.json').relative_to(ROOT)) + '; ' + str((BASE / 'consumer-r4-manager-inspection-oct18.json').relative_to(ROOT)),
        'observed_result': c['evidence'] + ' Current Native R9 reader adoption is separately verified. The distinct consumer uses its genuine current admission and runtime binding, qualification-write exclusion and unchanged public freshness reader. Original native/page and lifecycle-fixture evidence remains attributable history. No new native execution, page review, promotion or test run is inferred; current scientific pilot and nine-paper acceptance remain later units.',
        'verification_level': 'static_checks_passed', 'observation_source': 'agent',
        'summary': 'Record current delivery criterion ' + str(number) + ' after actual original-owner and distinct-consumer pure checks.'
    })
elif step == 'complete':
    assert t['status'] == 'in_progress'
    for criterion in t['acceptance_criteria']:
        assert any(e['result_status'] == 'passed' and e['description'].startswith('Criterion: ' + criterion + ' Applicable planned verification:') and 'native-delivery-r7-integration-inspection-oct18-v2.json' in e['locator_or_command'] for e in t['evidence'])
    progress('update-task', 'TASK-011', {'patch': {'status': 'completed'}, 'summary': 'All four original delivery criteria are current after actual same-owner and distinct-consumer applicability checks; preserved native history and later scientific/corpus duties remain separate.'})
elif step == 'activate-projector':
    assert t['status'] == 'completed'
    current = next(x for x in plan['tasks'] if x['task_id'] == 'TASK-009')
    assert current['status'] == 'blocked'
    progress('update-task', 'TASK-009', {'patch': {'status': 'in_progress', 'blocker_reason': None}, 'summary': 'Current Native R9, target R8 and delivery prerequisites are verified. Resume the complete original six-role projector team for adapter-bound current evidence while preserving exact mathematics, native positive/negative/restoration/resource history and all original criteria.'})
else:
    raise SystemExit('Unknown finite step')
