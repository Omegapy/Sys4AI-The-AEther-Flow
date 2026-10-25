"""Conditional projection of genuine round 9 engineering verification only."""
from operate import *
from track_progress import CMD, PLAN, AUTH
import time

def run(name, args, payload=None):
    start = time.monotonic()
    result = subprocess.run(args, input=json.dumps(payload) if payload is not None else None,
                            capture_output=True, text=True)
    with (BASE / name).open('x') as handle:
        json.dump({'argv': args, 'payload': payload, 'returncode': result.returncode,
                   'elapsed_seconds': time.monotonic() - start,
                   'stdout': result.stdout, 'stderr': result.stderr}, handle, indent=2)
        handle.write('\n')
    value = json.loads(result.stdout)
    assert result.returncode == 0 and value['status'] == 'ok', (result.stdout, result.stderr)
    return value

if __name__ == '__main__':
    s = state()
    sys.path.insert(0, str(ROOT / '.agents/skills/agent-task/scripts'))
    import orchestration_state as owner
    verified = owner.verified_current(s['orchestration'], 'NATIVE-TRUST', s, ROOT, TASKDIR)
    assert verified['round'] == 9 and verified['result_id'] == 'G5-RESULT-NATIVE-R9'
    assert s['orchestration']['assignments']['G5-NATIVE']['state'] == 'completed'
    shown = run('native-reader-r9-plan-acceptance-before.json', CMD + ['show', PLAN])
    task = next(t for t in shown['data']['canonical']['tasks'] if t['task_id'] == 'TASK-008')
    assert task['status'] == 'in_progress'
    rows = verified['criteria'][3:]
    assert [row['criterion'] for row in rows] == task['acceptance_criteria']
    events = []
    for row, step in zip(rows, task['verification_steps']):
        events.append(('record-evidence', 'TASK-008', {
            'evidence_type': 'inspection', 'result_status': 'passed',
            'description': 'Criterion: ' + row['criterion'] + ' Planned verification step: ' + step,
            'locator_or_command': '; '.join(r['path'] + ' SHA256 ' + r['sha256'] for r in verified['inspection']),
            'observed_result': row['evidence'] + ' Current framework engineering only. Retained actual production positive and causal negatives keep their original attribution. Whole-adapter pin rejection remains enforced; genuine successor target and original team formal/scientific acceptance remain unit 009 work.',
            'verification_level': 'targeted_tests_passed', 'observation_source': 'agent',
            'summary': 'Record current installed reader tests and genuine retained execution/qualification applicability with exact scope.'}))
    events.extend([
        ('update-task', 'TASK-008', {'patch': {'status': 'completed'},
         'summary': 'Current formal-adapter engineering criteria verified after the exact two-file correction. All affected originating-owner evidence refreshes remain required; no new scientific or PDF acceptance is claimed.'}),
        ('update-task', 'TASK-011', {'patch': {'status': 'in_progress', 'blocker_reason': None},
         'summary': 'Current Native engineering prerequisite restored. Continue same delivery owner and distinct consumer pure applicability; retain unchanged qualifications and actual delivery observations.'}),
    ])
    for number, (command, unit, payload) in enumerate(events, 1):
        prefix = 'native-reader-r9-plan-acceptance-%02d' % number
        before = run(prefix + '-before.json', CMD + ['show', PLAN])
        payload['authority_basis'] = AUTH
        run(prefix + '-execution.json', CMD + [command, PLAN, unit, '--expect-revision', str(before['plan']['revision']),
            '--expect-sha256', before['plan']['sha256'], '--input', '-'], payload)
        after = run(prefix + '-after.json', CMD + ['show', PLAN])
        run(prefix + '-validation.json', CMD + ['validate', PLAN])
        print(json.dumps({'revision': after['plan']['revision'], 'command': command,
                          'unit': unit, 'validation': after['plan']['validation_status']}), flush=True)
