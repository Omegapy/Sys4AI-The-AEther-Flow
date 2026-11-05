"""Track original013 only after genuine current six-criterion verification."""
from team import *
from track_progress import CMD, PLAN, AUTH
import argparse
import time

parser = argparse.ArgumentParser()
parser.add_argument('--inspection-sha256', required=True)
parser.add_argument('--task-revision', required=True, type=int)
parser.add_argument('--plan-revision', required=True, type=int)
parser.add_argument('--plan-sha256', required=True)
args = parser.parse_args()
s = state()
assert s['revision'] == args.task_revision and s['status'] == 'open'
integration_terminal = json.loads((BASE / 'pilot-stage013-integration-terminal-round5.json').read_bytes())
assert integration_terminal['actual_terminal']['exit_code'] == 0 and 'session_id' not in integration_terminal['actual_terminal']
assert integration_terminal['revision_after'] == s['revision']
assert s['orchestration']['assignments']['G5-PILOT-DELIVERY']['state'] == 'completed'
subtask = s['orchestration']['subtasks']['PILOT-DELIVERY']
assert subtask['round'] == 5
sys.path.insert(0, str(ROOT / '.agents/skills/agent-task/scripts'))
import orchestration_state as owner
verified = owner.verified_current(s['orchestration'], 'PILOT-DELIVERY', s, ROOT, TASKDIR)
assert verified['result_id'] == 'G5-RESULT-PILOT-DELIVERY-R5'
assert verified['round'] == subtask['round'] and verified['baseline'] == subtask['digest']
assert set(verified['artifacts']) == {'G5-PILOT-DELIVERY-R5-RESULT',
                                    'G5-PILOT-DELIVERY-FINAL-SNAPSHOT-R5'}
inspection = ref(BASE / 'pilot-stage013-manager-inspection-round5.json')
assert inspection['sha256'] == args.inspection_sha256
observed = json.loads((ROOT / inspection['path']).read_bytes())
artifact = artifact_ref('G5-PILOT-DELIVERY-R5-RESULT')
assert observed['handoff']['sha256'] == artifact['sha256']
assert (ROOT / observed['handoff']['path']).read_bytes() == (ROOT / artifact['path']).read_bytes()
assert inspection in verified['inspection']
h = json.loads((ROOT / artifact['path']).read_bytes())
assert h['all_six_criteria_supported'] is True
assert [c['criterion'] for c in h['criteria']] == subtask['baseline']['criteria']
assessment = json.loads((BASE / 'pilot-r5-final-manager-assessment.json').read_bytes())
assert assessment['eligible'] and not assessment['pending']
sequence = 0


def call_exact(label, arguments, payload=None):
    global sequence
    sequence += 1
    argv = CMD + arguments
    start = time.monotonic()
    result = subprocess.run(argv, input=json.dumps(payload) if payload is not None else None,
                            capture_output=True, text=True)
    path = BASE / ('pilot-r5-013-plan-' + str(sequence).zfill(2) + '-' + label + '.json')
    with path.open('x') as stream:
        json.dump({'argv': argv, 'payload': payload, 'returncode': result.returncode,
                   'seconds': time.monotonic() - start, 'stdout': result.stdout,
                   'stderr': result.stderr}, stream, indent=2)
        stream.write('\n')
    value = json.loads(result.stdout)
    assert result.returncode == 0 and value['status'] == 'ok', ref(path)
    return value


def progress_exact(label, command, unit_id, payload):
    before = call_exact(label + '-before', ['show', PLAN])
    metadata = before['plan']
    call_exact(label + '-apply', [command, PLAN, unit_id,
               '--expect-revision', str(metadata['revision']),
               '--expect-sha256', metadata['sha256'], '--input', '-'],
               dict(payload, authority_basis=AUTH))
    after = call_exact(label + '-after', ['show', PLAN])
    assert after['plan']['revision'] == metadata['revision'] + 1
    call_exact(label + '-validate', ['validate', PLAN])
    print(json.dumps({'operation': command, 'unit': unit_id,
                      'revision': after['plan']['revision'],
                      'validation': after['plan']['validation_status']}), flush=True)
    return after


initial = call_exact('initial', ['show', PLAN])
plan = initial['data']['canonical']
assert plan['revision'] == args.plan_revision and plan['status'] == 'in_progress'
assert initial['plan']['sha256'] == args.plan_sha256
units = {row['task_id']: row for row in plan['tasks']}
unit = units['TASK-013']
assert unit['status'] == 'in_progress'
assert units['TASK-009']['status'] == units['TASK-012']['status'] == 'completed'
assert units['TASK-014']['status'] == 'blocked'
assert unit['acceptance_criteria'] == subtask['baseline']['criteria'][3:]
assert len(unit['verification_steps']) == 3
for index, (criterion, step, disposition) in enumerate(
        zip(unit['acceptance_criteria'], unit['verification_steps'], observed['criteria'][3:]), 1):
    assert disposition['criterion'] == criterion
    progress_exact('criterion-' + str(index), 'record-evidence', 'TASK-013', {
        'evidence_type': 'inspection', 'result_status': 'passed',
        'description': 'Criterion: ' + criterion + ' Planned verification: ' + step,
        'locator_or_command': artifact['path'] + ' SHA256 ' + artifact['sha256'] +
                              '; ' + inspection['path'] + ' SHA256 ' + inspection['sha256'],
        'observed_result': disposition['finding'],
        'verification_level': 'runtime_observed', 'observation_source': 'agent',
        'summary': 'Record current original013 criterion ' + str(index) +
                   ' from the genuine scientific promotion, separate final freshness and exact manager inspection.'
    })
progress_exact('complete013', 'update-task', 'TASK-013', {
    'patch': {'status': 'completed', 'blocker_reason': None},
    'summary': 'The current scientific pilot and separate unproved draft note passed all three original013 criteria after real promotion, freshness, every-page inspection, permitted non-TeX route checks and terminal owner handoff. Previous outcomes remain preserved; the full migration remains incomplete.'
})
final = progress_exact('activate014', 'update-task', 'TASK-014', {
    'patch': {'status': 'in_progress', 'blocker_reason': None},
    'summary': 'Resume original014 through its unchanged full originating team after genuine current pilot verification. Refresh exact affected corpus evidence links while preserving all nine papers, individual obligations, mandatory earlier corrections and later mathematical work. No solver is dispatched by this plan event.'
})
assert len(final['data']['canonical']['requirements']) == 33
assert len(final['data']['canonical']['tasks']) == 34
requirement_keys = ['requirement_id','title','intent','outcome','dependencies','acceptance_criteria','negative_requirements','source_ids']
unit_keys = ['task_id','title','action','dependencies','acceptance_criteria','verification_steps','target_artifacts','requirement_ids','design_basis','parallel_group','phase_id','risks']
for old_row, new_row in zip(plan['requirements'], final['data']['canonical']['requirements']):
    assert {k:old_row[k] for k in requirement_keys} == {k:new_row[k] for k in requirement_keys}
for old_row, new_row in zip(plan['tasks'], final['data']['canonical']['tasks']):
    assert {k:old_row[k] for k in unit_keys} == {k:new_row[k] for k in unit_keys}
assert state()['revision'] == s['revision']
print(json.dumps({'task_revision': state()['revision'], 'plan_revision': final['plan']['revision'],
                  'next': 'Observe this wrapper terminal, then run the conditional original014 preparation and fresh same-owner role/input/admission workflow.'}), flush=True)
