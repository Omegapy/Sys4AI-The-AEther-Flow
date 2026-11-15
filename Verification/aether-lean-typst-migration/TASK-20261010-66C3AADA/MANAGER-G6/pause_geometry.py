"""Settle the authorized pause and save the exact verified Geometry handoff."""

from datetime import datetime, timezone
import json
import os
from pathlib import Path
import subprocess
import sys

from geometry_initial_stop import latest_roster
from prepare_geometry import PLAN, SID, UNIT, load, rel
from task_operations import ACTOR, ASSIGNMENT, MANAGER, OWNER, ROOT, TASK, TASK_ID, artifact, encoded, event, keep, read, ref, state, task_state


PLAN_ID = 'PLAN-20261010-626FC890'
PLAN_OWNER = ROOT / '.agents/skills/to-implementation-plan/scripts/plan_state.py'
CAPACITY = MANAGER / 'task-capacity-geometry'
REASON = 'The user explicitly requested a graceful stop, then Git add, commit and push after verified quiescence.'
NEXT = 'Await explicit user continuation from the saved Geometry checkpoint before recording the sealed candidates and releasing mapped review.'
STOP = MANAGER / 'geometry-solver-stop-inspection-r1833.json'


def exact_command(label, command, payload=None, *, scope='geometry'):
    attempt = 1
    while (MANAGER / f'pause-{scope}-{label}-attempt{attempt}-stdout.json').exists():
        attempt += 1
    prefix = f'pause-{scope}-{label}-attempt{attempt}'
    request = keep(prefix + '-request.json', encoded({'argv': command, 'payload': payload}))
    run = subprocess.run(command, cwd=ROOT, input=None if payload is None else encoded(payload), capture_output=True, check=False)
    stdout = keep(prefix + '-stdout.json', run.stdout)
    stderr = keep(prefix + '-stderr', run.stderr)
    observed = keep(prefix + '-execution.json', encoded({'request': request, 'stdout': stdout, 'stderr': stderr, 'exit': run.returncode}))
    if run.returncode:
        print(json.dumps({'failed': label, 'evidence': observed, 'exit': run.returncode}), flush=True)
        print(run.stdout.decode('utf-8', 'replace')[-3500:], flush=True)
        print(run.stderr.decode('utf-8', 'replace')[-2000:], flush=True)
        raise SystemExit(run.returncode)
    parsed = json.loads(run.stdout)
    expected = {'task-pause': 'recorded', 'task-open': 'recorded', 'task-validate': 'valid'}.get(label, 'ok')
    assert parsed['status'] == expected, parsed['status']
    print(json.dumps({'operation': label, 'receipt': observed}), flush=True)
    return observed


def one_event(current, kind, data, summary):
    revision = current['revision']
    attempt = 1
    while (MANAGER / f'r{revision}-{kind}-attempt{attempt}.request.json').exists():
        attempt += 1
    return event(revision, kind, data, summary, f'Both exact solver stops and immutable handoffs were inspected at SHA-256 {ref(STOP)["sha256"]}.',
                 NEXT, attempt=attempt)


def commands():
    task_cmd = [sys.executable, '-B', str(OWNER), '--project-root', str(ROOT), '--format', 'json']
    plan_cmd = [sys.executable, '-B', str(PLAN_OWNER), '--project-root', str(ROOT)]
    return task_cmd, plan_cmd


def settle(installation_sha):
    native = latest_roster()
    others = [row for row in native['receipt']['result']['agents'] if row['agent_name'] not in {'/root', ACTOR}]
    assert all(isinstance(row['agent_status'], dict) and set(row['agent_status']) == {'completed'} for row in others)
    inspected = load(ref(STOP))
    assert inspected['status'] == 'both_exact_native_solvers_stopped'
    for row in inspected['solvers'].values():
        assert not row['fresh_native_pid_start_matches']
        for key in ('sealed_handoff', 'terminal', 'before_final_board'):
            read(row[key])

    capacity_ref = ref(CAPACITY / 'live-selected-adoption-verification.json')
    capacity = load(capacity_ref)
    assert capacity['status'] == 'exact_live_capacity_verified'
    assert capacity['renewed_installation']['sha256'] == installation_sha
    read(capacity['renewed_installation'])
    current = state()
    o = current['orchestration']
    assert not task_state.orch.unresolved(o, manager=False)
    assert set(inspected['solvers']) == {aid for aid, a in o['assignments'].items() if a['subtask_id'] == SID}
    assert all(o['assignments'][aid]['state'] == 'completed' for aid in inspected['solvers'])
    assert not any(c['assignment_id'] in inspected['solvers'] for c in o['candidates'].values())
    assert current['revision'] in range(1835, 1839)
    if o['stage'] == 'active':
        assert current['revision'] == 1835
        current = one_event(current, 'stop.request', {'reason': REASON, 'action': 'pause'},
                            'Recorded the explicit pause request at the completed Geometry solver boundary.')
    if current['orchestration']['stage'] == 'stopping':
        current = one_event(current, 'stop.finish', {'reason': 'Both exact Geometry solver owners and their confined processes are stopped.'},
                            'Confirmed the worker stops and ended active Task execution.')
    assert current['orchestration']['stage'] == 'stopped'
    task_cmd, plan_cmd = commands()
    if current['status'] == 'open':
        payload = {'actor': ACTOR, 'execution_id': o['execution_id'], 'generation': 6, 'user_authorized': True,
                   'status_reason': REASON, 'work_completed': ['Completed original TASK-015 Foundations.', 'Preserved both sealed independent TASK-016 Geometry handoffs with verified stopped workers.'],
                   'verification_evidence': [f"Exact worker and process inspection SHA-256 {ref(STOP)['sha256']}.",
                                             f"Exact selected owner capacity and enabled guard verification SHA-256 {capacity_ref['sha256']}."],
                   'user_response_summary': 'Paused the Task at the sealed Geometry handoffs. The Director owns the requested Git publication.',
                   'current_summary': 'Generation 6 stopped after both initial independent Geometry solvers returned.',
                   'next_step': NEXT, 'blockers': [], 'open_questions': [],
                   'relevant_files': [{'path': rel(STOP), 'note': 'Both exact independent stopped handoffs.'}]}
        exact_command('task-pause', [*task_cmd, 'pause', TASK_ID, '--expected-revision', str(current['revision']), '--payload-file', '-'], payload)
        current = state()
    assert (current['status'], current['revision']) == ('paused', 1838)

    plan_ref = ref(PLAN)
    plan = load(plan_ref)
    unit = next(row for row in plan['tasks'] if row['task_id'] == UNIT)
    if unit['status'] == 'in_progress':
        assert plan['revision'] == 483
        exact_command('plan-unit-pause', [*plan_cmd, 'update-task', PLAN_ID, UNIT, '--expect-revision', str(plan['revision']),
                      '--expect-sha256', plan_ref['sha256'], '--input', '-'], {
            'patch': {'status': 'paused', 'pause_reason': REASON}, 'confirmed': True,
            'summary': 'Pause original TASK-016 at the complete independent solver handoffs before mapped review.',
            'authority_basis': 'The current user explicitly requested the graceful pause. The confirmed generation 6 manager records it through the selected managed Plan owner.',
        })
        plan_ref = ref(PLAN)
        plan = load(plan_ref)
    if plan['status'] == 'in_progress':
        assert plan['revision'] == 484
        exact_command('plan-pause', [*plan_cmd, 'set-status', PLAN_ID, '--expect-revision', str(plan['revision']),
                      '--expect-sha256', plan_ref['sha256'], '--status', 'paused', '--reason', REASON, '--confirmed'])
        plan_ref = ref(PLAN)
        plan = load(plan_ref)
    assert (plan['status'], plan['revision']) == ('paused', 485)
    unit = next(row for row in plan['tasks'] if row['task_id'] == UNIT)
    assert unit['status'] == 'paused'
    assert len(plan['requirements']) == 33 and len(plan['tasks']) == 34
    assert sum(row['status'] == 'completed' for row in plan['tasks']) == 15
    assert all(row['status'] == 'planned' for row in plan['tasks'] if int(row['task_id'].split('-')[-1]) > 16)
    validations = [exact_command('task-validate', [*task_cmd, 'validate', TASK_ID]),
                   exact_command('plan-validate', [*plan_cmd, 'validate', PLAN_ID]),
                   exact_command('plan-show', [*plan_cmd, 'show', PLAN_ID])]
    changes = []
    for revision, kind in ((1835, 'stop.request'), (1836, 'stop.finish')):
        successful = [ref(path) for path in MANAGER.glob(f'r{revision}-{kind}-attempt*.stdout.json')
                      if json.loads(path.read_bytes())['status'] == 'recorded']
        assert len(successful) == 1
        changes.extend(successful)
    for label in ('task-pause', 'plan-unit-pause', 'plan-pause'):
        successful = [ref(path) for path in MANAGER.glob(f'pause-geometry-{label}-attempt*-execution.json')
                      if json.loads(path.read_bytes())['exit'] == 0]
        assert len(successful) == 1
        changes.extend(successful)
    task_ref = ref(TASK)
    settle_ref = keep('geometry-pause-settled-r1838.json', encoded({
        'status': 'canonical_task_and_plan_paused', 'task': task_ref, 'plan': plan_ref, 'task_revision': current['revision'],
        'plan_revision': plan['revision'], 'settlement_pid': os.getpid(), 'at': datetime.now(timezone.utc).isoformat(),
        'actual_roster_before_settlement': native, 'native_worker_inspection': ref(STOP), 'capacity_verification': capacity_ref,
        'validations': validations, 'owner_mutations': changes,
    }))
    print(json.dumps(settle_ref), flush=True)


def finalize():
    record_ref = ref(MANAGER / 'geometry-pause-settled-r1838.json')
    saved = load(record_ref)
    assert saved['status'] == 'canonical_task_and_plan_paused'
    task_ref, plan_ref = ref(TASK), ref(PLAN)
    assert (task_ref, plan_ref) == (saved['task'], saved['plan'])
    task, plan = state(), load(plan_ref)
    o = task['orchestration']
    assert (task['revision'], task['status'], o['stage'], plan['revision'], plan['status']) == (1838, 'paused', 'stopped', 485, 'paused')
    assert not task_state.orch.unresolved(o, manager=False)
    pid = saved['settlement_pid']
    ended = subprocess.run(['ps', '-p', str(pid), '-o', 'pid='], capture_output=True, check=False)
    assert ended.returncode == 1 and not ended.stdout.strip(), (ended.returncode, ended.stdout)
    roster = latest_roster()
    assert all(isinstance(a['agent_status'], dict) and set(a['agent_status']) == {'completed'} for a in roster['receipt']['result']['agents']
               if a['agent_name'] not in {'/root', ACTOR})
    terminal = keep('geometry-pause-settlement-terminal-r1838.json', encoded({'settled': record_ref, 'settlement_pid': pid,
                    'process_lookup_exit': ended.returncode, 'actual_stopped_roster': roster, 'observed_at': datetime.now(timezone.utc).isoformat()}))
    task_saved = keep('paused-task-r1838.json', read(task_ref))
    plan_saved = keep('paused-plan-r485.json', read(plan_ref))
    assert task_saved['sha256'] == task_ref['sha256'] and plan_saved['sha256'] == plan_ref['sha256']
    stops = load(saved['native_worker_inspection'])
    geometry = o['subtasks'][SID]
    baseline = artifact(task, 'baseline_' + geometry['digest'])
    policy, common, memory = load(baseline)['inputs']
    assert not geometry['verified'] and geometry['round'] == 1
    adopted = load(saved['capacity_verification'])
    selected = task_state.capacity_policy(TASK.parent)
    checkpoint = {
        'kind': 'paused_implementation_handoff', 'created_at': datetime.now(timezone.utc).isoformat(), 'human_instruction': REASON,
        'canonical_pause_complete': True, 'full_plan_complete': False,
        'task': {'id': TASK_ID, 'revision': task['revision'], 'status': task['status'], 'stage': o['stage'],
                 'current': task_ref, 'preserved': task_saved, 'bytes': TASK.stat().st_size},
        'plan': {'id': PLAN_ID, 'revision': plan['revision'], 'status': plan['status'], 'current': plan_ref, 'preserved': plan_saved,
                 'selected_unit': UNIT, 'selected_unit_status': 'paused', 'requirements': 33, 'units': 34, 'papers': 9,
                 'completed_units': [row['task_id'] for row in plan['tasks'] if row['status'] == 'completed']},
        'authority': {'execution_id': o['execution_id'], 'generation': o['generation'], 'manager': ASSIGNMENT,
                      'canonical_writer': ACTOR, 'selected_model': 'gpt-6.1-sol', 'selected_reasoning': 'max',
                      'native_observation': ref(MANAGER.parent / 'bootstrap-g6/actual-manager-settings.json')},
        'geometry': {'baseline': baseline, 'round': geometry['round'], 'common_packet': common, 'registered_policy': policy,
                     'registered_memory': memory, 'solver_handoffs': stops['solvers'], 'canonical_candidate_imports': 0,
                     'reviewers_dispatched': 0, 'next_pending': 'Register both exact independent candidates, then perform their distinct mapped reviews.'},
        'foundations': {'status': 'verified_complete', 'result_id': 'G6-RESULT-FOUNDATIONS-INTEGRATED-R6',
                        'result': artifact(task, 'G6-FOUNDATIONS-IMPL-R6-FINAL-DRAFT'),
                        'qualification': ref(MANAGER / 'native-proof-memory-r1697/foundations-final-manager-verification-r1820.json')},
        'settlement': record_ref, 'settlement_terminal': terminal, 'canonical_validations': saved['validations'],
        'canonical_owner_mutations': saved['owner_mutations'],
        'selected_capacity': {'state_bytes': selected['state_max_bytes'], 'intent_bytes': selected['intent_max_bytes'],
                              'manager_adoption': adopted['manager_adoption'], 'enabled_guard_verification': saved['capacity_verification'],
                              'renewed_collaboration_installation': adopted['renewed_installation']},
        'current_limits': {'guard_seconds': 5, 'guard_inventory_bytes': 128 * 1024 * 1024, 'proof_seconds': 300,
                           'proof_memory_bytes': 8 << 30, 'native_output_bytes': 2_000_000_000, 'export_row_bytes': 8 << 20,
                           'delivery_memory_bytes': 4 << 30},
        'next_resume_action': [
            'Reopen this checkpoint and confirm the exact paused Task and Plan with the same generation 6 authority and selected model and reasoning.',
            'After explicit continuation, resume the same Task execution and reopen the Task, Plan and Geometry unit through their installed owners.',
            'Reopen both exact sealed candidate handoffs and their immutable r1833 admissions. Record the complete candidate set before mapped first assessments.',
            'Complete separate mapped reviews, senior synthesis, manager acceptance, separate implementation and actual formal and native verification for Geometry, then the rest of the full original plan.',
        ],
        'git_boundary': 'The Project Director owns the separately requested Git add, commit and push after verifying this pause.',
        'native_goal_boundary': 'The Project Director owns the separate native goal pause.',
    }
    for evidence in [*saved['validations'], *saved['owner_mutations']]:
        read(evidence)
    assert ref(TASK) == task_ref and ref(PLAN) == plan_ref
    checkpoint_ref = keep('PAUSED-HANDOFF-r1838.json', encoded(checkpoint))
    print(json.dumps(checkpoint_ref), flush=True)


if __name__ == '__main__':
    if sys.argv[1] == 'settle':
        settle(sys.argv[2])
    elif sys.argv[1] == 'finalize':
        finalize()
    else:
        raise ValueError(sys.argv[1])
