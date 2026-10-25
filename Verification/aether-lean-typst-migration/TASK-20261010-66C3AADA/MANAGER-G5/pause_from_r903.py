"""Stop-only canonical reconciliation after explicit human graceful stop."""
from operate import *
from track_progress import CMD, PLAN, AUTH
import time

reason = 'Human explicitly requested: come to a graceful stop. Stop further releases, dispatch and implementation; preserve all original scope and current evidence.'

def keep(name, value):
    path = BASE / name
    with path.open('x') as handle:
        json.dump(value, handle, indent=2)
        handle.write('\n')
    return ref(path)

def run(name, args, payload=None):
    start = time.monotonic()
    result = subprocess.run(args, input=json.dumps(payload) if payload is not None else None,
                            capture_output=True, text=True)
    keep(name, {'argv': args, 'payload': payload, 'returncode': result.returncode,
                'duration_seconds': time.monotonic() - start, 'stdout': result.stdout, 'stderr': result.stderr})
    assert result.returncode == 0, (result.stdout, result.stderr)
    return json.loads(result.stdout)

if __name__ == '__main__':
    assert state()['revision'] == 903
    terminal = ref(BASE / 'pause-r903-terminal-observation.json')
    assert terminal['sha256'] == '2b554a4a28ae71da3312bc96a4c2a9346a5d8d7a8c12b39911dd856c82d6a726'
    stopped = json.loads((ROOT / terminal['path']).read_bytes())
    for item in stopped['bounded_preservation']:
        assert ref(item['path']) == item
    for actor in stopped['owners']:
        for item in actor['changes']:
            assert ref(item['path']) == item
    events = [('stop.request', {'action': 'pause', 'reason': reason})]
    events += [('assignment.observe', dict(assignment_id=row['assignment'], receipt=row['receipt'], changes=row['changes'])) for row in stopped['owners']]
    events += [('stop.finish', {'reason': 'Both actual active owners are now natively completed with checkpoint-only work and no live helpers; all other workers are reconciled and the consumer stayed queued.'})]
    for number, (kind, data) in enumerate(events, 1):
        s = state()
        if kind == 'stop.finish':
            assert not [a for a in s['orchestration']['assignments'].values() if a['function'] != 'manager' and a['state'] not in ['completed', 'stopped', 'failed', 'revoked']]
        payload = {'event': {'event_id': 'G5-' + str(s['revision'] + 1), 'actor': '/root/migration_manager_g5',
                   'execution_id': 'EXEC-LEAN-TYPST-20261010', 'generation': 5, 'kind': kind, 'data': data},
            'response': {'work_completed': ['Stop-only ' + kind + '.'],
                'verification_evidence': [terminal['path'] + ' SHA256 ' + terminal['sha256']],
                'user_response_summary': 'Graceful-stop reconciliation; current target and delivery applicability remain incomplete.',
                'current_summary': 'Stopping the full migration at the explicit human request. All 33 requirements, 34 units and nine papers remain in scope.',
                'next_step': 'Finish supported pause settlement, then wait for explicit continuation.',
                'blockers': [], 'open_questions': [], 'relevant_files': []}}
        args = [PYTHON, '-B', str(ROOT / '.agents/skills/agent-task/scripts/task_state.py'), '--project-root', str(ROOT),
                '--format', 'json', 'orchestrate', TASK, '--expected-revision', str(s['revision'])]
        receipt = run('pause-r903-event-%02d-execution.json' % number, args, payload)
        print(json.dumps({'event': kind, 'revision': state()['revision'], 'status': receipt['status']}), flush=True)
    before = run('pause-r903-plan-before.json', CMD + ['show', PLAN])
    assert before['plan']['revision'] == 275
    assert next(t for t in before['data']['canonical']['tasks'] if t['task_id'] == 'TASK-011')['status'] == 'in_progress'
    run('pause-r903-plan-unit-execution.json', CMD + ['update-task', PLAN, 'TASK-011', '--expect-revision', str(before['plan']['revision']),
        '--expect-sha256', before['plan']['sha256'], '--input', '-'],
        {'patch': {'status': 'paused', 'pause_reason': reason}, 'summary': 'Explicit human stop at admitted checkpoint boundary; no current delivery applicability was performed. Preserve all prior evidence and four original criteria.', 'authority_basis': AUTH})
    current = run('pause-r903-plan-after-unit.json', CMD + ['show', PLAN])
    run('pause-r903-plan-status-execution.json', CMD + ['set-status', PLAN, '--expect-revision', str(current['plan']['revision']),
        '--expect-sha256', current['plan']['sha256'], '--status', 'paused', '--reason', reason, '--confirmed'])
    after = run('pause-r903-plan-after.json', CMD + ['show', PLAN])
    run('pause-r903-plan-validation.json', CMD + ['validate', PLAN])
    assert after['data']['canonical']['status'] == 'paused'
    s = state()
    assert s['orchestration']['stage'] == 'stopped'
    payload = {'actor': '/root/migration_manager_g5', 'execution_id': 'EXEC-LEAN-TYPST-20261010', 'generation': 5,
        'user_authorized': True, 'status_reason': reason,
        'work_completed': ['Reconciled both actual active owners as completed at checkpoint-only boundaries, with no live processes or substantive successor work.',
                           'Preserved installed and verified Native R9 reader correction, all original scientific/native evidence, exact queued consumer and full original scope.'],
        'verification_evidence': [terminal['path'] + ' SHA256 ' + terminal['sha256'],
                                  'Supported stop request, actual terminal observations and stop finish committed. Plan ' + str(after['plan']['revision']) + ' paused and valid.'],
        'user_response_summary': 'Gracefully paused. Both active workers stopped; target and delivery current-reference work remains incomplete.',
        'current_summary': 'Paused full Lean/Typst migration under the same MANAGER-G5 and generation 5. Native R9 engineering is verified; current target, delivery, original proof-team, pilot, corpus-link and Foundations prerequisites remain explicitly incomplete.',
        'next_step': 'Wait for explicit resume. Revalidate this exact checkpoint and current authority/settings, resume the same manager through public execution/Task/Plan helpers, then resume or materially rebind the same target and delivery owners under current admission. The prior target release is superseded by this stop. Preserve the queued distinct consumer and all originating-team current-version gates; do not redo unchanged native proof/build/qualification.',
        'blockers': [], 'open_questions': [], 'relevant_files': []}
    run('pause-r903-task-execution.json', [PYTHON, '-B', str(ROOT / '.agents/skills/agent-task/scripts/task_state.py'),
        '--project-root', str(ROOT), '--format', 'json', 'pause', TASK, '--expected-revision', str(s['revision'])], payload)
    run('pause-r903-task-validation.json', [PYTHON, '-B', str(ROOT / '.agents/skills/agent-task/scripts/task_state.py'),
        '--project-root', str(ROOT), '--format', 'json', 'validate', TASK])
    print(json.dumps({'task_revision': state()['revision'], 'status': state()['status'], 'stage': state()['orchestration']['stage'],
                      'task': ref(TASKDIR / 'task.json'), 'plan_revision': after['plan']['revision'], 'plan_sha256': after['plan']['sha256'], 'terminal': terminal}), flush=True)
