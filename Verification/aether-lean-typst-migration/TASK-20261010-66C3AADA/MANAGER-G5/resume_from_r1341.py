"""Resume the same paused execution through current public Task and Plan owners."""
from operate import *
from track_progress import CMD, PLAN, AUTH
from resume_from_r958 import run, keep

s = state(); o = s['orchestration']
assert s['revision'] == 1341 and s['status'] == 'paused' and o['stage'] == 'stopped'
assert o['writer'] == '/root/migration_manager_g5' and o['generation'] == 5 and o['execution_id'] == 'EXEC-LEAN-TYPST-20261010'
cp = json.loads((BASE / 'PAUSED-HANDOFF-r1341.json').read_bytes())
assert ref(BASE / 'PAUSED-HANDOFF-r1341.json')['sha256'] == 'cb8d2629113de6d018900252d19b04a4a5b47f9552e5e04cb76a96e3ebc053ef'
for key in ['task', 'plan']:
    assert ref(cp[key]['current']['path']) == cp[key]['current']
pre = ref(BASE / 'resume-r1341-read-only-preflight.json')
assert pre['sha256'] == 'e808efa0d24317179594865d525663dc10d6821d4b0b38e964621e0bc622f3ee'
pv = json.loads((ROOT / pre['path']).read_bytes())
assert pv['status'] == 'passed' and not pv['mismatches'] and pv['native_equality'] and pv['effective_effort'] == 'xhigh'
reason = 'Human explicitly resumed PAUSED-HANDOFF-r1341.json. Retain same MANAGER-G5 execution/generation5, original team and actual inherited gpt-6-astra/xhigh settings; full approved scope remains.'
response = dict(work_completed=['Reopened exact paused checkpoint and all78 direct references with no mismatch; current Task1341/Plan450 and sole manager ownership match.', 'Refreshed required guidance/manager role/delegation, valid role catalog, clear scoped awareness and actual root/G5 native settings/parent identity.'], verification_evidence=[pre['path'] + ' SHA256 ' + pre['sha256']], user_response_summary='Resume the same full migration at corpus R4 required reads.', current_summary='Completed009/012/013 and genuine common Research observation preserved. A reads committed1336; B reads remain uncommitted after two pre-dispatch guard timeouts. Both original corpus owners stopped; no current candidate or substantive release. All33requirements/34units/ninepapers retained.', next_step='Diagnose the genuine current guard latency before any eligible missing-only B read commitment. Preserve A commit and exact R4 inputs/acks; then same-owner assignment.resume, current admission/checkpoints and NEW releases. No pause-only replay of completed validation or native work.', blockers=['B current required-read commitment remains uncommitted after two preserved guard_timeout refusals; bounded normal-owner diagnosis is pending.'], open_questions=[], relevant_files=[])
cmd = [PYTHON, '-B', str(ROOT / '.agents/skills/agent-task/scripts/task_state.py'), '--project-root', str(ROOT), '--format', 'json']
run('resume-r1341-execution-exec.json', cmd + ['orchestrate', TASK, '--expected-revision', '1341'], dict(event=dict(event_id='G5-1342', actor=o['writer'], execution_id=o['execution_id'], generation=5, kind='execution.resume', data=dict(settings=o['settings'], reason=reason)), response=response))
assert state()['revision'] == 1342
print(json.dumps(dict(operation='execution.resume', task_revision=1342)), flush=True)
run('resume-r1341-task-exec.json', cmd + ['record-response', TASK, '--expected-revision', '1342'], dict(response, actor=o['writer'], execution_id=o['execution_id'], generation=5, status_after='open', status_reason=reason))
assert state()['revision'] == 1343
print(json.dumps(dict(operation='Task open', task_revision=1343)), flush=True)
current = run('resume-r1341-plan-before.json', CMD + ['show', PLAN]); m = current['plan']; before = current['data']['canonical']
assert m['revision'] == 450 and m['plan_status'] == 'paused'
run('resume-r1341-plan-exec.json', CMD + ['set-status', PLAN, '--expect-revision', str(m['revision']), '--expect-sha256', m['sha256'], '--status', 'in_progress', '--reason', reason, '--confirmed'])
current = run('resume-r1341-plan-after-status.json', CMD + ['show', PLAN]); m = current['plan']
run('resume-r1341-unit-exec.json', CMD + ['update-task', PLAN, 'TASK-014', '--expect-revision', str(m['revision']), '--expect-sha256', m['sha256'], '--input', '-'], dict(patch=dict(status='in_progress', pause_reason=None), summary='Resume original014 with exact current R4 inputs/common Research success and both stopped original owners. A reads committed; B current read commitment and all substantive/current review/implementation gates remain pending.', authority_basis=AUTH))
run('resume-r1341-task-validation.json', cmd + ['validate', TASK]); run('resume-r1341-plan-validation.json', CMD + ['validate', PLAN])
s = state(); p = json.loads((ROOT / cp['plan']['current']['path']).read_bytes())
assert s['revision'] == 1343 and s['status'] == 'open' and s['orchestration']['stage'] == 'active'
assert p['revision'] == 452 and p['status'] == 'in_progress' and len(p['requirements']) == 33 and len(p['tasks']) == 34
assert before['requirements'] == p['requirements']
for old, new in zip(before['tasks'], p['tasks']):
    for key in ('task_id', 'title', 'action', 'requirement_ids', 'dependencies', 'design_basis', 'acceptance_criteria', 'verification_steps', 'target_artifacts', 'phase_id', 'parallel_group', 'risks'):
        assert old[key] == new[key], (old['task_id'], key)
out = dict(task=ref(TASKDIR / 'task.json'), task_revision=s['revision'], task_status=s['status'], stage=s['orchestration']['stage'], writer=s['orchestration']['writer'], generation=5, plan=ref(cp['plan']['current']['path']), plan_revision=p['revision'], plan_status=p['status'], unit014=next(t['status'] for t in p['tasks'] if t['task_id'] == 'TASK-014'), preflight=pre, workers='Both same A/B still completed; no dispatch or current substantive release.', root_session='Existing21399/40eead exit0 collection preserved; no duplicate.', next='Bounded guard diagnosis before eligible missing-only B read event; full existing scope continues.')
assert out['unit014'] == 'in_progress'
print(json.dumps(dict(outcome=keep('resume-r1341-outcome.json', out), **out)), flush=True)
