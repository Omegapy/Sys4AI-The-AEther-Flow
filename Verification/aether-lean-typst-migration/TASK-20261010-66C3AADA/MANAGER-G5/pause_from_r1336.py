"""Single stop-only settlement; a failed public call stops this helper without retry."""
from operate import *
from track_progress import CMD, PLAN, AUTH
from pause_from_r903 import run

reason = 'Human explicitly requested: Come to a graceful stop. No further corpus read retries, checkpoint/substantive releases, dispatch or implementation.'
s = state()
assert s['revision'] == 1336 and s['orchestration']['writer'] == '/root/migration_manager_g5' and s['orchestration']['generation'] == 5
terminal = ref(BASE / 'pause-r1336-terminal-observation.json')
assert terminal['sha256'] == 'd8eedd5ba28cea47519d2e02ebe300863afbbf94a0935e281fd61d3cd1f87e55'
v = json.loads((ROOT / terminal['path']).read_bytes())
assert v['all_children_terminal'] and not v['unresolved_handles'] and not v['manager_helpers']
assert [a['assignment'] for a in v['owners']] == ['G5-CORPUS-A', 'G5-CORPUS-B']
for rr in v['bounded_preservation'] + [r for a in v['owners'] for r in a['changes']]:
    assert ref(rr['path']) == rr
events = [('stop.request', dict(action='pause', reason=reason))]
events += [('assignment.observe', dict(assignment_id=a['assignment'], receipt=a['receipt'], changes=a['changes'])) for a in v['owners']]
events += [('stop.finish', dict(reason='Both same corpus A/B owners actually completed after required reads only; final writers fc0abc and984ee0 exited0. No live owned handles or writes. A reads committed1336; B reads uncommitted after two preserved guard timeouts. No substantive release.'))]
for i, (kind, data) in enumerate(events, 1):
    s = state()
    if kind == 'stop.finish':
        assert all(a['state'] in ['completed', 'stopped', 'failed', 'revoked'] for a in s['orchestration']['assignments'].values() if a['function'] != 'manager')
    payload = dict(event=dict(event_id='G5-' + str(s['revision'] + 1), actor='/root/migration_manager_g5', execution_id='EXEC-LEAN-TYPST-20261010', generation=5, kind=kind, data=data), response=dict(work_completed=['Stop-only ' + kind + '.'], verification_evidence=[terminal['path'] + ' SHA256 ' + terminal['sha256']], user_response_summary='Graceful-stop reconciliation; both corpus owners stopped at required-read boundary.', current_summary='Preserve completed009/012/013, genuine G5 common Research validation, exact R4 inputs/acknowledgements and both B guard failures. All33requirements/34units/ninepapers remain.', next_step='Finish supported pause and exact checkpoint, then wait for explicit human resume.', blockers=[], open_questions=[], relevant_files=[]))
    result = run('pause-r1336-event-%02d-execution.json' % i, [PYTHON, '-B', str(ROOT / '.agents/skills/agent-task/scripts/task_state.py'), '--project-root', str(ROOT), '--format', 'json', 'orchestrate', TASK, '--expected-revision', str(s['revision'])], payload)
    assert state()['revision'] == s['revision'] + 1
    print(json.dumps(dict(event=kind, revision=state()['revision'], status=result['status'])), flush=True)
before = run('pause-r1336-plan-before.json', CMD + ['show', PLAN])
assert before['plan']['revision'] == 448 and before['plan']['sha256'] == '365cb74d98a9035c01b5c2b4cf78bd1d5c25d47a97e479f62c7aac7f282ba4ec'
canonical = before['data']['canonical']
assert len(canonical['requirements']) == 33 and len(canonical['tasks']) == 34
assert next(t for t in canonical['tasks'] if t['task_id'] == 'TASK-014')['status'] == 'in_progress'
run('pause-r1336-plan-unit-execution.json', CMD + ['update-task', PLAN, 'TASK-014', '--expect-revision', str(before['plan']['revision']), '--expect-sha256', before['plan']['sha256'], '--input', '-'], dict(patch=dict(status='paused', pause_reason=reason), summary='Explicit human stop at current corpus R4 required-read boundary; both actual owners stopped, A reads committed and B reads uncommitted after two guarded refusals. Preserve current common observation and all criteria/later scope.', authority_basis=AUTH))
current = run('pause-r1336-plan-after-unit.json', CMD + ['show', PLAN])
run('pause-r1336-plan-status-execution.json', CMD + ['set-status', PLAN, '--expect-revision', str(current['plan']['revision']), '--expect-sha256', current['plan']['sha256'], '--status', 'paused', '--reason', reason, '--confirmed'])
after = run('pause-r1336-plan-after.json', CMD + ['show', PLAN])
run('pause-r1336-plan-validation.json', CMD + ['validate', PLAN])
assert after['data']['canonical']['status'] == 'paused'
assert canonical['requirements'] == after['data']['canonical']['requirements']
for a, b in zip(canonical['tasks'], after['data']['canonical']['tasks']):
    for key in ('task_id', 'title', 'action', 'requirement_ids', 'dependencies', 'design_basis', 'acceptance_criteria', 'verification_steps', 'target_artifacts', 'phase_id', 'parallel_group', 'risks'):
        assert a[key] == b[key], (a['task_id'], key)
s = state()
assert s['orchestration']['stage'] == 'stopped'
payload = dict(actor='/root/migration_manager_g5', execution_id='EXEC-LEAN-TYPST-20261010', generation=5, user_authorized=True, status_reason=reason, work_completed=['Reconciled both actual completed corpus owners and final writer exits with no live helpers or substantive round4 work.', 'Preserved current completed009/012/013, common public Research observation, identical current corpus inputs, both acknowledgements and both exact B guard failures.'], verification_evidence=[terminal['path'] + ' SHA256 ' + terminal['sha256'], 'Supported stop sequence committed; Plan ' + str(after['plan']['revision']) + ' paused and valid with all33/34 definitions preserved.'], user_response_summary='Gracefully paused at corpus required reads. A reads are committed; B reads remain uncommitted after two preserved guard timeouts.', current_summary='Same MANAGER-G5/execution/generation5 paused; full33requirements/34units/ninepapers retained. No current R4 candidates, checkpoints or substantive releases. Original Foundations sixfunctions/COMPLETE export and later units remain pending.', next_step='Wait for explicit user resume. Reopen exact checkpoint/current ownership/settings/inputs. Use same-manager public execution.resume, Task open and Plan/TASK014 resume. Retain completed owner observations and A reads; B read commitment is missing with unresolved guard_timeout, requiring bounded normal-route diagnosis before any eligible missing-only retry. No consumed recovery or automatic limit changes. If inputs remain exact, use same A/B assignment.resume, retained read evidence, fresh current admission/checkpoints and NEW release; no pause-only replay of common public validation or prior scientific work. Continue actual corpus complete-set/mapped-first-assessment/SEN/separateIMPL, then original Foundations and every later unit.', blockers=['B assignment.reads remains uncommitted: two pre-dispatch guard_timeout outcomes, recovery_required false. No repair or retry during this stop.'], open_questions=[], relevant_files=[])
run('pause-r1336-task-execution.json', [PYTHON, '-B', str(ROOT / '.agents/skills/agent-task/scripts/task_state.py'), '--project-root', str(ROOT), '--format', 'json', 'pause', TASK, '--expected-revision', str(s['revision'])], payload)
run('pause-r1336-task-validation.json', [PYTHON, '-B', str(ROOT / '.agents/skills/agent-task/scripts/task_state.py'), '--project-root', str(ROOT), '--format', 'json', 'validate', TASK])
print(json.dumps(dict(task_revision=state()['revision'], status=state()['status'], stage=state()['orchestration']['stage'], task=ref(TASKDIR / 'task.json'), plan_revision=after['plan']['revision'], plan_sha256=after['plan']['sha256'], terminal=terminal)), flush=True)
