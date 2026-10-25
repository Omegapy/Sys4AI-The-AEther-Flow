"""Stop-only canonical settlement for the user's October 20 graceful stop."""
from operate import *
from track_progress import CMD, PLAN, AUTH
from pause_from_r903 import run

reason = 'Human explicitly requested: come to a graceful stop. Stop new substantive work, dispatch, releases and runtime repair; preserve sealed partial candidates and all original scope.'
assert state()['revision'] == 1032
assert state()['orchestration']['writer'] == '/root/migration_manager_g5'
assert state()['orchestration']['generation'] == 5
terminal = ref(BASE / 'pause-r1032-terminal-observation.json')
stopped = json.loads((ROOT / terminal['path']).read_bytes())
assert stopped['task_revision'] == 1032 and stopped['all_children_terminal'] is True
assert {r['assignment'] for r in stopped['owners']} == {'G5-FOUNDATIONS-A', 'G5-FOUNDATIONS-B'}
for row in stopped['owners']:
    for r in row['changes']:
        assert ref(r['path']) == r
for r in stopped['bounded_preservation']:
    assert ref(r['path']) == r

events = [('stop.request', {'action': 'pause', 'reason': reason})]
events += [('assignment.observe', {'assignment_id': row['assignment'], 'receipt': row['receipt'], 'changes': row['changes']}) for row in stopped['owners']]
events += [('stop.finish', {'reason': 'Both original Foundations solvers are actually natively completed with partial-stop handoffs, all owned operations terminal and writes stopped. Candidate contents remain sealed; no runtime repair or review/implementation dispatch occurred.'})]
for number, (kind, data) in enumerate(events, 1):
    s = state()
    if kind == 'stop.finish':
        assert not [a for a in s['orchestration']['assignments'].values() if a['function'] != 'manager' and a['state'] not in ['completed', 'stopped', 'failed', 'revoked']]
    payload = {'event': {'event_id': 'G5-' + str(s['revision'] + 1), 'actor': '/root/migration_manager_g5', 'execution_id': 'EXEC-LEAN-TYPST-20261010', 'generation': 5, 'kind': kind, 'data': data},
        'response': {'work_completed': ['Stop-only ' + kind + '.'], 'verification_evidence': [terminal['path'] + ' SHA256 ' + terminal['sha256']],
        'user_response_summary': 'Graceful-stop reconciliation; Foundations candidates remain partial and sealed.',
        'current_summary': 'Stopping at the user request. All 33 requirements, 34 units and nine papers remain in scope. Prepared Mathlib object availability remains an unresolved engineering issue, not a mathematical obstruction.',
        'next_step': 'Finish supported canonical pause and exact handoff, then wait for explicit resume.', 'blockers': [], 'open_questions': [], 'relevant_files': []}}
    args = [PYTHON, '-B', str(ROOT / '.agents/skills/agent-task/scripts/task_state.py'), '--project-root', str(ROOT), '--format', 'json', 'orchestrate', TASK, '--expected-revision', str(s['revision'])]
    result = run('pause-r1032-event-%02d-execution.json' % number, args, payload)
    assert state()['revision'] == s['revision'] + 1
    print(json.dumps({'event': kind, 'revision': state()['revision'], 'status': result['status']}), flush=True)

before = run('pause-r1032-plan-before.json', CMD + ['show', PLAN])
assert before['plan']['revision'] == 309
assert next(t for t in before['data']['canonical']['tasks'] if t['task_id'] == 'TASK-015')['status'] == 'in_progress'
assert len(before['data']['canonical']['requirements']) == 33 and len(before['data']['canonical']['tasks']) == 34
run('pause-r1032-plan-unit-execution.json', CMD + ['update-task', PLAN, 'TASK-015', '--expect-revision', str(before['plan']['revision']), '--expect-sha256', before['plan']['sha256'], '--input', '-'],
    {'patch': {'status': 'paused', 'pause_reason': reason}, 'summary': 'Explicit user stop with two partial sealed Foundations candidates. Preserve actual successful and failed native evidence; no final candidate, mapped review, senior synthesis, integrated implementation or runtime repair is claimed.', 'authority_basis': AUTH})
current = run('pause-r1032-plan-after-unit.json', CMD + ['show', PLAN])
run('pause-r1032-plan-status-execution.json', CMD + ['set-status', PLAN, '--expect-revision', str(current['plan']['revision']), '--expect-sha256', current['plan']['sha256'], '--status', 'paused', '--reason', reason, '--confirmed'])
after = run('pause-r1032-plan-after.json', CMD + ['show', PLAN])
run('pause-r1032-plan-validation.json', CMD + ['validate', PLAN])
assert after['data']['canonical']['status'] == 'paused'
s = state(); assert s['orchestration']['stage'] == 'stopped'
payload = {'actor': '/root/migration_manager_g5', 'execution_id': 'EXEC-LEAN-TYPST-20261010', 'generation': 5, 'user_authorized': True, 'status_reason': reason,
    'work_completed': ['Reconciled both actual Foundations solvers at partial-stop boundaries with no live owned operations or writes.', 'Preserved sealed partial candidates, actual native successes/failures, missing prepared Mathlib objects and bounded unresolved runtime-route inspection.'],
    'verification_evidence': [terminal['path'] + ' SHA256 ' + terminal['sha256'], 'Supported stop request, two real native observations and stop finish committed. Plan ' + str(after['plan']['revision']) + ' is paused and valid.'],
    'user_response_summary': 'Gracefully paused. Both Foundations solvers stopped; their partial work remains sealed and the runtime dependency gap remains unresolved.',
    'current_summary': 'Paused under the same MANAGER-G5 execution and generation 5. Original units 001 through 014 retain their current evidence; Foundations and later units remain incomplete. All 33 requirements, 34 units and nine papers remain in scope.',
    'next_step': 'Wait for explicit resume. Revalidate checkpoint, authority/settings and exact inputs, then resume this execution/Task/Plan/TASK-015 through public helpers. Assess the unresolved prepared-dependency route through the existing runtime/formal owners before any shared change; generic NativeSession overlay support does not establish a supported formal chain. Preserve sealed partial versions, actual successful native evidence and failures. Unchanged solver continuation requires same assignment resume, fresh checkpoints and a new release; a real shared-input change requires stopped-team reconciliation and identical current material rebinds. Retain all six original logical roles and full later scientific/native/implementation gates.',
    'blockers': [], 'open_questions': [], 'relevant_files': []}
run('pause-r1032-task-execution.json', [PYTHON, '-B', str(ROOT / '.agents/skills/agent-task/scripts/task_state.py'), '--project-root', str(ROOT), '--format', 'json', 'pause', TASK, '--expected-revision', str(s['revision'])], payload)
run('pause-r1032-task-validation.json', [PYTHON, '-B', str(ROOT / '.agents/skills/agent-task/scripts/task_state.py'), '--project-root', str(ROOT), '--format', 'json', 'validate', TASK])
print(json.dumps({'task_revision': state()['revision'], 'status': state()['status'], 'stage': state()['orchestration']['stage'], 'task': ref(TASKDIR / 'task.json'), 'plan_revision': after['plan']['revision'], 'plan_sha256': after['plan']['sha256'], 'terminal': terminal}), flush=True)
