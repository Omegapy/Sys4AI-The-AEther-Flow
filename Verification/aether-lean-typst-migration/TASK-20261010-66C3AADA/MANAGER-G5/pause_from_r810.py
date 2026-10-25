"""Settle the explicit human pause without scientific acceptance or further work."""
from operate import *
from track_progress import call, progress, PLAN

reason = 'Human explicitly requested: come to a graceful stop. No new dispatch, freshness, completion, original014 activation or implementation.'
q = 'Verification/aether-lean-typst-migration/' + TASK + '/work/G5-PILOT-DELIVERY/round2/stage013/'
partial = ref(q + 'graceful-stop-handoff.json')
assert partial['sha256'] == '9ce5d85e066240d93223d05fa1b1b898d99acd139a7c3eb5acce09447bb4bd27'
h = json.loads((ROOT / partial['path']).read_bytes())
assert h['terminal_exit_code'] == 130 and h['session_id'] == 35310
assert not h['process_state']['remaining_owned_pid']
assert not h['process_state']['observed_descendants_by_current_ppid']
assert not h['process_state']['remaining_owned_delivery_helpers']
for name, observation in h['stage013_pointer_and_receipt_state'].items():
    assert observation['exists'] is False and not (ROOT / q / name).exists()
refs = {}
def collect(value):
    if isinstance(value, dict):
        if set(value) == {'path', 'sha256'}:
            refs[(value['path'], value['sha256'])] = value
        else:
            for item in value.values(): collect(item)
    elif isinstance(value, list):
        for item in value: collect(item)
collect(h)
for item in refs.values():
    assert ref(item['path']) == item
actual_receipt = {'tool': 'collaboration.list_agents', 'result': {'agents': [
    {'agent_name': '/root/migration_manager_g5/pilot_delivery', 'agent_status': 'completed'}]}}
terminal = ref(save('pause-r810-terminal-observation.json', {
    'reason': reason, 'partial': partial, 'actual_native_receipt': actual_receipt,
    'native_observation': 'Manager directly observed completed pilot in collaboration.list_agents after its native final return; prior implementer also completed. Manager remains running only for this pause settlement.',
    'actual_shells': {'promotion': {'session_id': 35310, 'terminal_chunk': '3f7765', 'exit_code': 130},
                     'minimal_stop_helper': {'chunk_id': 'd45486', 'exit_code': 0}},
    'preservation_check': {'direct_refs': len(refs), 'bytes': sum((ROOT / x['path']).stat().st_size for x in refs.values()), 'mismatches': []},
    'scope': 'Stop/preservation reconciliation only. No new criterion review, formal validator, native execution, freshness, promotion retry or completion claim.'
}))
assert state()['revision'] == 811

def stop_event(kind, data):
    s = state()
    payload = {'event': {'event_id': 'G5-' + str(s['revision'] + 1), 'actor': '/root/migration_manager_g5',
               'execution_id': 'EXEC-LEAN-TYPST-20261010', 'generation': 5, 'kind': kind, 'data': data},
        'response': {'work_completed': ['Stop-only ' + kind + '.'],
            'verification_evidence': ['Actual terminal/preservation observation ' + terminal['path'] + ' SHA256 ' + terminal['sha256']],
            'user_response_summary': 'Graceful stop reconciliation; scientific pilot acceptance remains incomplete.',
            'current_summary': 'Stopping the full migration at explicit human request. All original scope and partial evidence preserved.',
            'next_step': 'Finish supported pause settlement, then wait for explicit continuation.',
            'blockers': [], 'open_questions': [], 'relevant_files': []}}
    argv = [PYTHON, str(ROOT / '.agents/skills/agent-task/scripts/task_state.py'), '--project-root', str(ROOT),
            '--format', 'json', 'orchestrate', TASK, '--expected-revision', str(s['revision'])]
    run = subprocess.run(argv, input=json.dumps(payload), capture_output=True, text=True)
    save('pause-r810-' + kind.replace('.', '-') + '-exec.json', {'argv': argv, 'returncode': run.returncode, 'stdout': run.stdout, 'stderr': run.stderr})
    result = json.loads(run.stdout)
    if run.returncode: raise RuntimeError(run.stdout + run.stderr)
    print(json.dumps({'kind': kind, 'status': result['status'], 'revision': state()['revision']}), flush=True)

stop_event('assignment.observe', {'assignment_id': 'G5-PILOT-DELIVERY', 'receipt': actual_receipt, 'changes': [partial]})
remaining = [key for key, x in state()['orchestration']['assignments'].items()
             if x['function'] != 'manager' and x['state'] not in ['completed', 'stopped', 'failed', 'revoked']]
assert not remaining, remaining
stop_event('stop.finish', {'reason': 'Actual sole live child is now completed; promotion exited130 and its minimal stop helper exited0. All owned processes/writes stopped; no scientific acceptance inferred.'})

before = call(['show', PLAN]); save('pause-r810-plan-before.json', before)
assert before['plan']['revision'] == 244
assert next(x for x in before['data']['canonical']['tasks'] if x['task_id'] == 'TASK-013')['status'] == 'in_progress'
progress('update-task', 'TASK-013', {'patch': {'status': 'paused', 'pause_reason': reason},
    'summary': 'Explicit human graceful stop. Actual promotion was interrupted after intermediate edition save and before current pointer; freshness and final acceptance remain pending. Preserve all original criteria.'})
current = call(['show', PLAN]); meta = current['plan']
result = call(['set-status', PLAN, '--expect-revision', str(meta['revision']), '--expect-sha256', meta['sha256'],
               '--status', 'paused', '--reason', reason, '--confirmed'])
save('pause-r810-plan-receipt.json', result)
after = call(['show', PLAN]); save('pause-r810-plan-after.json', after)
validated = call(['validate', PLAN]); save('pause-r810-plan-validation.json', validated)
assert after['data']['canonical']['status'] == 'paused'
print(json.dumps({'plan_revision': after['plan']['revision'], 'status': 'paused', 'validation': after['plan']['validation_status']}), flush=True)

s = state(); assert s['orchestration']['stage'] == 'stopped'
payload = {'actor': '/root/migration_manager_g5', 'execution_id': 'EXEC-LEAN-TYPST-20261010', 'generation': 5,
    'user_authorized': True, 'status_reason': reason,
    'work_completed': ['Stopped actual pilot promotion35310/PID9461 through owned SIGINT; actual exit130 and minimal stop-helper exit0 observed. All child processes and writes stopped.',
                       'Preserved original012 completion, its accepted draft/pointer, actual013 build/page evidence and intermediate edition. Original013 is paused and unverified; no new work or completion was started.'],
    'verification_evidence': ['Actual partial handoff ' + partial['path'] + ' SHA256 ' + partial['sha256'],
                              'Terminal/preservation reconciliation ' + terminal['path'] + ' SHA256 ' + terminal['sha256'],
                              'Supported stop.request811, actual assignment observation and stop.finish committed. Plan' + str(after['plan']['revision']) + ' paused/valid with original013 paused.'],
    'user_response_summary': 'Gracefully paused. All processes and writes are stopped; scientific pilot promotion remains incomplete. Full original scope is preserved.',
    'current_summary': 'Paused full Lean/Typst migration with12 of34 original units completed, original013 paused and21 units planned. Same MANAGER-G5/generation5 retained. Intermediate edition27f90fc0 has no current pointer or successful promotion/freshness receipt.',
    'next_step': 'Wait for explicit resume. Revalidate exact checkpoint/current sources and resume the same manager execution/Task/plan through owners. Rebind or resume same pilot with current admission as supported, inspect preserved promotion state and use only the public recovery/promotion route. Reuse unchanged actual build/pages if current; preserve intermediate edition and previous draft. Finish actual promotion, freshness and six-criterion verification before original014 activation and full remaining scope.',
    'blockers': [], 'open_questions': [], 'relevant_files': []}
path = save('pause-r810-task-payload.json', payload)
argv = [PYTHON, str(ROOT / '.agents/skills/agent-task/scripts/task_state.py'), '--project-root', str(ROOT), '--format', 'json',
        'pause', TASK, '--expected-revision', str(s['revision']), '--payload-file', str(ROOT / path)]
run = subprocess.run(argv, capture_output=True, text=True)
save('pause-r810-task-exec.json', {'argv': argv, 'returncode': run.returncode, 'stdout': run.stdout, 'stderr': run.stderr})
if run.returncode: raise RuntimeError(run.stdout + run.stderr)
argv = [PYTHON, str(ROOT / '.agents/skills/agent-task/scripts/task_state.py'), '--project-root', str(ROOT), '--format', 'json', 'validate', TASK]
run = subprocess.run(argv, capture_output=True, text=True)
save('pause-r810-task-validation.json', json.loads(run.stdout))
if run.returncode: raise RuntimeError(run.stdout + run.stderr)
print(json.dumps({'task_revision': state()['revision'], 'status': state()['status'], 'stage': state()['orchestration']['stage'],
                  'task': ref(str((TASKDIR / 'task.json').relative_to(ROOT))), 'plan_revision': after['plan']['revision'],
                  'plan_sha256': after['plan']['sha256'], 'terminal': terminal, 'partial': partial}), flush=True)
