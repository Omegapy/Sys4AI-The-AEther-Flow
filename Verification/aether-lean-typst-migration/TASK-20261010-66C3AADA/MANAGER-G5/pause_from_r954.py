"""Stop-only settlement for the explicit current human graceful-stop request."""
from operate import *
from track_progress import CMD, PLAN, AUTH
from pause_from_r903 import run

reason = 'Human explicitly requested: come to a graceful stop. No new dispatch, synthesis production, promotion, validation or implementation; preserve the exact partial state and full original scope.'
assert state()['revision'] == 954
terminal = ref(BASE / 'pause-r954-terminal-observation.json')
assert terminal['sha256'] == '3f93bc190bfb8bd39cb5d8e03b97af9b23ec3d4100db4a9aec7b522d6555e459'
stopped = json.loads((ROOT / terminal['path']).read_bytes())
assert len(stopped['owners']) == 1
for row in stopped['owners']:
    for r in row['changes']:
        assert ref(r['path']) == r
events = [('stop.request', {'action': 'pause', 'reason': reason})]
events += [('assignment.observe', {'assignment_id': row['assignment'], 'receipt': row['receipt'], 'changes': row['changes']}) for row in stopped['owners']]
events += [('stop.finish', {'reason': 'The only active child, the same senior, is actually natively completed with a partial handoff, no live handles and writes stopped. All other workers are already reconciled; no implementer continuation was dispatched.'})]
for number, (kind, data) in enumerate(events, 1):
    s = state()
    if kind == 'stop.finish':
        assert not [a for a in s['orchestration']['assignments'].values() if a['function'] != 'manager' and a['state'] not in ['completed', 'stopped', 'failed', 'revoked']]
    payload = {'event': {'event_id': 'G5-' + str(s['revision'] + 1), 'actor': '/root/migration_manager_g5',
                        'execution_id': 'EXEC-LEAN-TYPST-20261010', 'generation': 5, 'kind': kind, 'data': data},
               'response': {'work_completed': ['Stop-only ' + kind + '.'],
                            'verification_evidence': [terminal['path'] + ' SHA256 ' + terminal['sha256']],
                            'user_response_summary': 'Graceful-stop reconciliation; the current senior synthesis is partial and unaccepted.',
                            'current_summary': 'Stopping at the human request. Current candidates and mapped reviews are preserved; all 33 requirements, 34 units and nine papers remain in scope.',
                            'next_step': 'Finish supported canonical pause and exact handoff, then wait for explicit resume.',
                            'blockers': [], 'open_questions': [], 'relevant_files': []}}
    args = [PYTHON, '-B', str(ROOT / '.agents/skills/agent-task/scripts/task_state.py'), '--project-root', str(ROOT),
            '--format', 'json', 'orchestrate', TASK, '--expected-revision', str(s['revision'])]
    result = run('pause-r954-event-%02d-execution.json' % number, args, payload)
    print(json.dumps({'event': kind, 'revision': state()['revision'], 'status': result['status']}), flush=True)

before = run('pause-r954-plan-before.json', CMD + ['show', PLAN])
assert before['plan']['revision'] == 285
assert next(t for t in before['data']['canonical']['tasks'] if t['task_id'] == 'TASK-009')['status'] == 'in_progress'
run('pause-r954-plan-unit-execution.json', CMD + ['update-task', PLAN, 'TASK-009', '--expect-revision', str(before['plan']['revision']),
    '--expect-sha256', before['plan']['sha256'], '--input', '-'],
    {'patch': {'status': 'paused', 'pause_reason': reason},
     'summary': 'Explicit human stop after current mapped reviews and a successful five-page senior draft build; senior core, promotion, final synthesis and current integrated acceptance remain incomplete. Preserve every original criterion and all evidence.',
     'authority_basis': AUTH})
current = run('pause-r954-plan-after-unit.json', CMD + ['show', PLAN])
run('pause-r954-plan-status-execution.json', CMD + ['set-status', PLAN, '--expect-revision', str(current['plan']['revision']),
    '--expect-sha256', current['plan']['sha256'], '--status', 'paused', '--reason', reason, '--confirmed'])
after = run('pause-r954-plan-after.json', CMD + ['show', PLAN])
run('pause-r954-plan-validation.json', CMD + ['validate', PLAN])
assert after['data']['canonical']['status'] == 'paused'
s = state()
assert s['orchestration']['stage'] == 'stopped'
payload = {'actor': '/root/migration_manager_g5', 'execution_id': 'EXEC-LEAN-TYPST-20261010', 'generation': 5,
           'user_authorized': True, 'status_reason': reason,
           'work_completed': ['Reconciled the actual same senior stop and partial handoff; no live child processes or writes remain.',
                              'Preserved both current originating candidates and mapped passes, current typed target/delivery evidence, exact senior source/build/pages and the full original migration scope.'],
           'verification_evidence': [terminal['path'] + ' SHA256 ' + terminal['sha256'],
                                     'Supported stop request, actual native observation and stop finish committed. Plan ' + str(after['plan']['revision']) + ' paused and valid.'],
           'user_response_summary': 'Gracefully paused. The senior draft build is preserved, but core/final synthesis, promotion and freshness are incomplete.',
           'current_summary': 'Paused under the same MANAGER-G5, execution and generation 5. PROJECTOR round6 has current mapped passes but no current senior acceptance or integrated formal acceptance. Later pilot, corpus-link, Foundations and remaining units stay incomplete.',
           'next_step': 'Wait for explicit resume. Revalidate exact checkpoint, authority/settings and inputs, resume the same execution/Task/Plan/TASK-009 through public helpers, then resume the same senior unchanged assignment or materially rebind only if actual inputs changed. Require fresh checkpoints and a new substantive release. Preserve the successful build and all pages; finish saved layout/core, supported promotion/freshness and final synthesis without an unchanged build/proof/qualification rerun. Genuine senior acceptance precedes the separate IMPL typed stop, final RB review and same IMPL formal acceptance. No new worker is dispatched by this pause.',
           'blockers': [], 'open_questions': [], 'relevant_files': []}
run('pause-r954-task-execution.json', [PYTHON, '-B', str(ROOT / '.agents/skills/agent-task/scripts/task_state.py'),
    '--project-root', str(ROOT), '--format', 'json', 'pause', TASK, '--expected-revision', str(s['revision'])], payload)
run('pause-r954-task-validation.json', [PYTHON, '-B', str(ROOT / '.agents/skills/agent-task/scripts/task_state.py'),
    '--project-root', str(ROOT), '--format', 'json', 'validate', TASK])
print(json.dumps({'task_revision': state()['revision'], 'status': state()['status'], 'stage': state()['orchestration']['stage'],
                  'task': ref(TASKDIR / 'task.json'), 'plan_revision': after['plan']['revision'],
                  'plan_sha256': after['plan']['sha256'], 'terminal': terminal}), flush=True)
