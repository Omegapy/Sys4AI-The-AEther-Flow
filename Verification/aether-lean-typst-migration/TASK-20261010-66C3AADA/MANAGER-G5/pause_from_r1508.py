"""Human graceful stop only; exact current prefix, no automatic retry."""
from operate import *
from track_progress import CMD, PLAN, AUTH
from pause_from_r903 import run
import argparse

parser = argparse.ArgumentParser()
parser.add_argument('--terminal-sha256', required=True)
args = parser.parse_args()
reason = 'Human explicitly requested: come to a graceful stop. No new implementation, synthesis, native work, release or dispatch until explicit resume.'
s = state(); o = s['orchestration']
assert s['revision'] == 1508 and s['status'] == 'open' and o['stage'] == 'active'
assert o['writer'] == '/root/migration_manager_g5' and o['generation'] == 5
assert ref(TASKDIR / 'task.json')['sha256'] == 'ed89348560f1895776fb2d9deaa13db2264d07a89e1dac6c004a40c9af07eaa6'
terminal = ref(BASE / 'pause-r1508-terminal-observation.json')
assert terminal['sha256'] == args.terminal_sha256
v = json.loads((ROOT / terminal['path']).read_bytes())
assert v['all_children_terminal'] and not v['unresolved_handles'] and not v['manager_helpers']
assert [a['assignment'] for a in v['owners']] == ['G5-PROJECTOR-SEN']
for r in v['bounded_preservation'] + [r for a in v['owners'] for r in a['changes']]:
    assert ref(r['path']) == r
pp = ROOT / 'Implementation_Plans/Plan_aether-flow-full-lean-4-and-typst-migration_2026-10-10_626FC890/plan.json'
assert ref(pp)['sha256'] == 'a33ea25479069fc1ec6ea863d542edee55a57c013c7b475dc0ebd9a2dab56d97'
for source, name in [(TASKDIR / 'task.json', 'stop-preimage-task-r1508.json'), (pp, 'stop-preimage-plan-r468.json')]:
    with (BASE / name).open('xb') as stream:
        stream.write(source.read_bytes())
events = [('stop.request', {'action': 'pause', 'reason': reason})]
events += [('assignment.observe', {'assignment_id': row['assignment'], 'receipt': row['receipt'], 'changes': row['changes']}) for row in v['owners']]
events += [('stop.finish', {'reason': 'Same senior actually stopped with partial reads and visual observations preserved, no R9 synthesis/draft/native operation started. Every known helper and writer is terminal; all other original owners already reconciled. No implementer was awakened.'})]
for index, (kind, data) in enumerate(events, 1):
    before = state()
    if kind == 'stop.finish':
        assert all(a['state'] in ('completed', 'stopped', 'failed', 'revoked') for a in before['orchestration']['assignments'].values() if a['function'] != 'manager')
    payload = {'event': {'event_id': 'G5-' + str(before['revision'] + 1), 'actor': '/root/migration_manager_g5', 'execution_id': 'EXEC-LEAN-TYPST-20261010', 'generation': 5, 'kind': kind, 'data': data},
               'response': {'work_completed': ['Stop-only ' + kind + '.'], 'verification_evidence': [terminal['path'] + ' SHA256 ' + terminal['sha256']], 'user_response_summary': 'Graceful stop after both current projector mapped passes; same senior partial work preserved.', 'current_summary': 'Preserve selected8M/9M capacity maintenance, verified R13/R11 engineering, both R9 candidates and mapped reviews, all33requirements/34units/ninepapers. Current senior synthesis and remaining full scope are incomplete.', 'next_step': 'Finish supported canonical pause and exact handoff, then wait for explicit human resume.', 'blockers': [], 'open_questions': [], 'relevant_files': []}}
    result = run('pause-r1508-event-%02d-execution.json' % index, [PYTHON, '-B', str(ROOT / '.agents/skills/agent-task/scripts/task_state.py'), '--project-root', str(ROOT), '--format', 'json', 'orchestrate', TASK, '--expected-revision', str(before['revision'])], payload)
    assert state()['revision'] == before['revision'] + 1
    print(json.dumps({'event': kind, 'revision': state()['revision'], 'status': result['status']}), flush=True)
before = run('pause-r1508-plan-before.json', CMD + ['show', PLAN])
assert before['plan']['revision'] == 468 and before['plan']['sha256'] == 'a33ea25479069fc1ec6ea863d542edee55a57c013c7b475dc0ebd9a2dab56d97'
original = before['data']['canonical']
assert len(original['requirements']) == 33 and len(original['tasks']) == 34
assert next(t for t in original['tasks'] if t['task_id'] == 'TASK-015')['status'] == 'in_progress'
run('pause-r1508-plan-unit-execution.json', CMD + ['update-task', PLAN, 'TASK-015', '--expect-revision', str(before['plan']['revision']), '--expect-sha256', before['plan']['sha256'], '--input', '-'], {'patch': {'status': 'paused', 'pause_reason': reason}, 'summary': 'Human graceful stop after current projector R9 mapped passes and same senior admission. Preserve partial senior reads, current installed reader/capacity, all completed work and remaining scientific renewals; no new substantive work.', 'authority_basis': AUTH})
cur = run('pause-r1508-plan-after-unit.json', CMD + ['show', PLAN])
run('pause-r1508-plan-status-execution.json', CMD + ['set-status', PLAN, '--expect-revision', str(cur['plan']['revision']), '--expect-sha256', cur['plan']['sha256'], '--status', 'paused', '--reason', reason, '--confirmed'])
after = run('pause-r1508-plan-after.json', CMD + ['show', PLAN])
run('pause-r1508-plan-validation.json', CMD + ['validate', PLAN])
assert after['data']['canonical']['status'] == 'paused'
for key in ('requirements', 'objective', 'scope', 'sources', 'coverage'):
    assert original[key] == after['data']['canonical'][key]
for a, b in zip(original['tasks'], after['data']['canonical']['tasks']):
    for key in ('task_id', 'title', 'action', 'requirement_ids', 'dependencies', 'design_basis', 'acceptance_criteria', 'verification_steps', 'target_artifacts', 'phase_id', 'parallel_group', 'risks'):
        assert a[key] == b[key], (a['task_id'], key)
s = state(); assert s['revision'] == 1511 and s['orchestration']['stage'] == 'stopped'
payload = {'actor': '/root/migration_manager_g5', 'execution_id': 'EXEC-LEAN-TYPST-20261010', 'generation': 5, 'user_authorized': True, 'status_reason': reason,
           'work_completed': ['Preserved supported selected8M/9M Task capacity maintenance and actual successful guarded continuations, current R11 target verification, both current R9 candidates and mapped passes.', 'Same senior stopped after required reads/admission and bounded post-release evidence/page reading only. No current synthesis, draft, proof/native/publication operation or implementer continuation started.'],
           'verification_evidence': [terminal['path'] + ' SHA256 ' + terminal['sha256'], 'Supported stop events and valid paused Plan' + str(after['plan']['revision']) + ' preserve all33/34 definitions.'],
           'user_response_summary': 'Gracefully paused with both current mapped reviews complete and the same senior partial work preserved.',
           'current_summary': 'Same MANAGER-G5/execution/generation5 paused.14 original units complete,015paused,19planned. Current R9 senior synthesis and full downstream implementation remain incomplete.',
           'next_step': 'Require explicit human resume. Reopen exact handoff/current Task/Plan/identity/settings/affected inputs; use same-manager execution.resume, Task open and Plan/TASK015 resume. If inputs remain exact, SAME projector_senior assignment.resume retains committed1508 reads and actual partial evidence/page observations; obtain fresh current admission/checkpoints and a NEW substantive release. Do not repeat completed capacity/R13/R11/solver/mapped/native evidence. Finish actual coherent senior synthesis/current draft/final stop, exact registration and manager acceptance, then original separate IMPL positive handoff, genuine sameRB integrated review, sameIMPL actual positive/intended causal negatives/restorations/resource acceptance and all affected Pilot/shared-edition/Research/corpus/Foundations and later full-plan gates. No replacement, guard bypass, automatic cap increase or consumed recovery reuse.',
           'blockers': [], 'open_questions': [], 'relevant_files': []}
run('pause-r1508-task-execution.json', [PYTHON, '-B', str(ROOT / '.agents/skills/agent-task/scripts/task_state.py'), '--project-root', str(ROOT), '--format', 'json', 'pause', TASK, '--expected-revision', str(s['revision'])], payload)
run('pause-r1508-task-validation.json', [PYTHON, '-B', str(ROOT / '.agents/skills/agent-task/scripts/task_state.py'), '--project-root', str(ROOT), '--format', 'json', 'validate', TASK])
print(json.dumps({'task_revision': state()['revision'], 'status': state()['status'], 'stage': state()['orchestration']['stage'], 'task': ref(TASKDIR / 'task.json'), 'plan_revision': after['plan']['revision'], 'plan_sha256': after['plan']['sha256'], 'terminal': terminal}), flush=True)
