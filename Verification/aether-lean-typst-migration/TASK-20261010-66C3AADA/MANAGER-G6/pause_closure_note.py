"""Settle the user-requested pause at the Closure Note correction boundary."""

from datetime import datetime, timezone
import json
import os
import subprocess
import sys

from collect_dynamics_candidates import process_identities
from collect_geometry_reviews import put, references
from dynamics_solver_admission import aid, contract
from geometry_board import preserve
from geometry_initial_stop import latest_roster
from geometry_integration_release import last_stop
from pause_geometry import PLAN_ID, REASON, commands, exact_command
from prepare_exact_closure_note import SID, UNIT
from prepare_geometry import PLAN, load, rel
from task_operations import ACTOR, ASSIGNMENT, MANAGER, ROOT, TASK, TASK_ID, artifact, keep, read, ref, state, task_state


FIXED = 2156
STOP_NAME = f'closure-note-pause-native-stops-r{FIXED}.json'
SETTLED_NAME = 'closure-note-pause-settled.json'
NEXT = ('After explicit continuation, reopen the exact V2 correction evidence at its retained admitted Task. '
        'Collect completed corrections, resume any verified partial through its originating solver, and run the mapped current-version reviews.')


def stopped_roster():
    roster = latest_roster()
    rows = {row['agent_name']: row['agent_status'] for row in roster['receipt']['result']['agents']}
    assert rows['/root'] == rows[ACTOR] == 'running'
    others = {key: value for key, value in rows.items() if key not in {'/root', ACTOR}}
    assert all(isinstance(value, dict) and set(value) == {'completed'} for value in others.values())
    return roster, rows


def snapshot(path, name):
    original = ref(path)
    saved = MANAGER / name
    evidence = ref(saved) if saved.exists() else keep(saved.name, read(original))
    assert original['sha256'] == evidence['sha256']
    return evidence


def reconcile():
    sys.path.insert(0, str(ROOT / 'tools/physics'))
    from run_confined import native_processes
    from source_records import retained_scope

    roster, states = stopped_roster()
    head, plan = ref(TASK), ref(PLAN)
    task = state()
    orchestration = task['orchestration']
    assert task['revision'] == FIXED and task['status'] == 'open' and orchestration['stage'] == 'active'
    assert load(plan)['revision'] == 499
    assert {item['assignment_id'] for item in task_state.orch.unresolved(orchestration, manager=False)} == {aid(slot, SID) for slot in 'AB'}
    task_snapshot = snapshot(TASK, f'closure-note-pause-previous-task-r{FIXED}.json')
    plan_snapshot = snapshot(PLAN, 'closure-note-pause-previous-plan-r499.json')
    live = native_processes()
    solvers = {}
    for slot in 'AB':
        assignment = aid(slot, SID)
        details = load(contract(slot, SID))
        native = details['native_id']
        assert set(states[native]) == {'completed'}
        release_ref = ref(ROOT / details['release_directory'] / f'closure-note-mapped-correction-release-r{FIXED}.json')
        release = load(release_ref)
        assert release['task'] == head and release['plan'] == plan
        packet = load(release['packet'])
        scope = ROOT / details['work']
        evidence_scope = ROOT / packet['evidence_scope']
        stop = last_stop(native, release['native_identity'])
        handoff_path = ROOT / release['handoff']
        handoff_ref = ref(handoff_path) if handoff_path.is_file() else None
        terminal = None
        retained = []
        if handoff_ref:
            handoff = load(handoff_ref)
            assert handoff['task'] == head and handoff['plan'] == plan and handoff['release'] == release_ref
            assert handoff['binding'] == release['binding'] and handoff['status'] == 'sealed_and_stopped'
            assert handoff['originating_candidate'] == packet['candidate'] and handoff['packet'] == release['packet']
            admission = handoff['retained_admission']
            assert admission['sha256'] == head['sha256'] and retained_scope(handoff['binding'], admission) == scope
            terminal = handoff['terminal']
            observation = load(terminal)
            assert observation['task'] == head and observation['plan'] == plan and observation['binding'] == handoff['binding']
            assert observation['all_native_runs_reaped']
            terminal_context = observation['current_matching']
            if terminal_context:
                assert set(terminal_context) == {'task', 'plan', 'source', 'record', 'build_parent_returns',
                                                 'additional_board_checkpoints', 'prior_terminal'}
                assert terminal_context['task'] == head and terminal_context['plan'] == plan
                draft = handoff['current_draft']
                assert terminal_context['source'] == draft['source'] and terminal_context['record'] == draft['record']
                for result in terminal_context['build_parent_returns']:
                    assert result['exit_code'] == 0 and result['terminal_chunk']
                    assert load(result['observed_return']) == result['result']
                assert terminal_context['build_parent_returns'][-1]['result']['record'] == draft['record']
            for item in references(handoff):
                if item['path'] not in {head['path'], plan['path']}:
                    read(item)
        else:
            for item in sorted(evidence_scope.rglob('*.json')):
                if not any(word in item.name for word in ('pause', 'partial', 'terminal', 'source-delta', 'shared-source', 'all-page')):
                    continue
                if item.stat().st_size <= 250_000:
                    retained.append(ref(item))
        draft_records = [ref(item) for item in sorted(evidence_scope.glob('**/attempts/*/record.json'))]
        runs = []
        identities = set()
        for item in draft_records:
            draft = load(item)
            assert draft['owner'] == release['binding'] and draft['state'] == 'pending_review'
            assert draft['owner_admission']['sha256'] == head['sha256']
            assert retained_scope(release['binding'], draft['owner_admission']) == scope
            for document in draft['documents']:
                detail = load(document['detail'])
                for key in ('compile_run', 'query_run', 'pdf_run'):
                    runs.append(detail[key])
        for item in sorted(evidence_scope.glob('**/attempts/*/documents/*/*-run.json')):
            observed = ref(item)
            if observed not in runs:
                runs.append(observed)
        assert draft_records and runs
        for item in runs:
            run = load(item)
            assert run['terminal_reaped'] and run['descendants_terminal'] and not run['descendant_inventory_unknown']
            assert not run['remaining_processes']
            identities.update(process_identities(run))
        if terminal:
            identities.update(process_identities(load(terminal)))
        for item in retained:
            identities.update(process_identities(load(item)))
        matching = [pid for pid, started in sorted(identities) if pid in live and tuple(live[pid]['start']) == started]
        assert identities and not matching
        solvers[slot] = {'assignment': assignment, 'native': native, 'stop': stop, 'release': release_ref,
                         'correction_packet': release['packet'], 'previous_candidate': packet['candidate'], 'handoff': handoff_ref,
                         'terminal': terminal, 'retained_partial_records': retained, 'native_drafts': draft_records,
                         'native_runs': runs, 'owned_process_identity_count': len(identities), 'current_matching': matching}
    assert ref(TASK) == head and ref(PLAN) == plan
    stopped = preserve(STOP_NAME, {'task': head, 'plan': plan, 'task_snapshot': task_snapshot, 'plan_snapshot': plan_snapshot,
                                   'roster': roster, 'solvers': solvers, 'checked_before_any_pause_mutation': True})
    print(json.dumps({'stopped': stopped, 'sealed': {slot: bool(row['handoff']) for slot, row in solvers.items()}}), flush=True)


def settle():
    sys.path.insert(0, str(ROOT / 'tools/physics'))
    from run_confined import native_processes

    current = state()
    stopped_ref = ref(MANAGER / STOP_NAME)
    stopped = load(stopped_ref)
    if current['revision'] == FIXED:
        assert stopped['task'] == ref(TASK)
    roster, _ = stopped_roster()
    for item in stopped['solvers'].values():
        assert not item['current_matching']
        for leaf in (item['release'], item['handoff'], item['terminal']):
            if leaf:
                read(leaf)
        assignment = current['orchestration']['assignments'][item['assignment']]
        if assignment['state'] == 'completed':
            continue
        changes = [stopped_ref, *[leaf for leaf in (item['handoff'], item['terminal']) if leaf]]
        current = put(current, 'assignment.observe', {'assignment_id': item['assignment'], 'receipt': roster['receipt'], 'changes': changes},
                      f'Reconciled the stopped original Closure Note solver {item["assignment"][-1]}.',
                      f'Exact native and process observation SHA-256 {stopped_ref["sha256"]}.', NEXT)
    orchestration = current['orchestration']
    assert not task_state.orch.unresolved(orchestration, manager=False)
    if orchestration['stage'] == 'active':
        current = put(current, 'stop.request', {'reason': REASON, 'action': 'pause'},
                      'Recorded the explicit graceful pause at the stopped Closure Note correction boundary.',
                      f'Exact stopped solver evidence SHA-256 {stopped_ref["sha256"]}.', NEXT)
    if current['orchestration']['stage'] == 'stopping':
        current = put(current, 'stop.finish', {'reason': 'Both exact current Closure Note solver turns and all owned native processes are stopped.'},
                      'Completed the verified Task stop.', f'Exact stopped solver evidence SHA-256 {stopped_ref["sha256"]}.', NEXT)
    assert current['orchestration']['stage'] == 'stopped'
    task_cmd, plan_cmd = commands()
    if current['status'] == 'open':
        payload = {'actor': ACTOR, 'execution_id': orchestration['execution_id'], 'generation': 6, 'user_authorized': True,
                   'status_reason': REASON, 'work_completed': ['Verified the first 19 original Plan units.',
                    'Preserved two exact Closure Note candidates, both independent first assessments and the stopped V2 correction evidence.'],
                   'verification_evidence': [f'Exact original solver and process stop SHA-256 {stopped_ref["sha256"]}.'],
                   'user_response_summary': 'Paused at the Closure Note correction boundary with both workers stopped.',
                   'current_summary': 'Generation 6 stopped. Original TASK-020 awaits its remaining exact current mapped review and integration.',
                   'next_step': NEXT, 'blockers': [], 'open_questions': [],
                   'relevant_files': [{'path': stopped_ref['path'], 'note': 'Exact V2 and terminal evidence.'}]}
        exact_command('task-pause', [*task_cmd, 'pause', TASK_ID, '--expected-revision', str(current['revision']), '--payload-file', '-'],
                      payload, scope='closure-note')
        current = state()
    assert (current['revision'], current['status']) == (FIXED + 5, 'paused')
    plan_ref = ref(PLAN)
    plan = load(plan_ref)
    unit = next(row for row in plan['tasks'] if row['task_id'] == UNIT)
    if unit['status'] == 'in_progress':
        assert plan['revision'] == 499
        exact_command('plan-unit-pause', [*plan_cmd, 'update-task', PLAN_ID, UNIT, '--expect-revision', str(plan['revision']),
                      '--expect-sha256', plan_ref['sha256'], '--input', '-'], {
            'patch': {'status': 'paused', 'pause_reason': REASON}, 'confirmed': True,
            'summary': 'Pause original TASK-020 at the exact stopped mapped correction evidence.',
            'authority_basis': 'The current user requested the graceful pause. The confirmed manager records it through the selected Plan owner.',
        }, scope='closure-note')
        plan_ref, plan = ref(PLAN), load(ref(PLAN))
    if plan['status'] == 'in_progress':
        assert plan['revision'] == 500
        exact_command('plan-pause', [*plan_cmd, 'set-status', PLAN_ID, '--expect-revision', str(plan['revision']),
                      '--expect-sha256', plan_ref['sha256'], '--status', 'paused', '--reason', REASON, '--confirmed'], scope='closure-note')
        plan_ref, plan = ref(PLAN), load(ref(PLAN))
    assert (plan['revision'], plan['status']) == (501, 'paused')
    assert next(row for row in plan['tasks'] if row['task_id'] == UNIT)['status'] == 'paused'
    validations = [exact_command(label, command, scope='closure-note') for label, command in (
        ('task-validate', [*task_cmd, 'validate', TASK_ID]), ('plan-validate', [*plan_cmd, 'validate', PLAN_ID]),
        ('plan-show', [*plan_cmd, 'show', PLAN_ID]))]
    mutations = []
    for revision, kind in ((FIXED, 'assignment.observe'), (FIXED + 1, 'assignment.observe'),
                           (FIXED + 2, 'stop.request'), (FIXED + 3, 'stop.finish')):
        match, = [ref(path) for path in MANAGER.glob(f'r{revision}-{kind}-attempt*.stdout.json') if load(ref(path))['status'] == 'recorded']
        mutations.append(match)
    for label in ('task-pause', 'plan-unit-pause', 'plan-pause'):
        match, = [ref(path) for path in MANAGER.glob(f'pause-closure-note-{label}-attempt*-execution.json') if load(ref(path))['exit'] == 0]
        mutations.append(match)
    settlement = preserve(SETTLED_NAME, {'task': ref(TASK), 'plan': plan_ref, 'task_revision': current['revision'],
                     'plan_revision': plan['revision'], 'stopped': stopped_ref, 'settlement_process': native_processes()[os.getpid()],
                     'owner_mutations': mutations, 'validations': validations})
    print(json.dumps({'settled': settlement}), flush=True)


def finalize():
    sys.path.insert(0, str(ROOT / 'tools/physics'))
    from run_confined import native_processes

    settlement_ref = ref(MANAGER / SETTLED_NAME)
    settled = load(settlement_ref)
    task, plan = state(), load(settled['plan'])
    orchestration = task['orchestration']
    assert settled['task'] == ref(TASK) and settled['plan'] == ref(PLAN)
    assert (task['revision'], task['status'], orchestration['stage'], plan['revision'], plan['status']) == (2161, 'paused', 'stopped', 501, 'paused')
    assert not task_state.orch.unresolved(orchestration, manager=False)
    completed = [row['task_id'] for row in plan['tasks'] if row['status'] == 'completed']
    assert len(completed) == 19 and len(plan['tasks']) == 34 and len(plan['requirements']) == 33
    pid = settled['settlement_process']['pid']
    processes = native_processes()
    assert pid not in processes or processes[pid]['start'] != settled['settlement_process']['start']
    roster, _ = stopped_roster()
    stopped = load(settled['stopped'])
    terminal = preserve('closure-note-pause-settlement-terminal-r2161.json', {'settlement': settlement_ref, 'stopped_roster': roster,
                        'settlement_pid': pid, 'matching_settlement_process': False, 'at': datetime.now(timezone.utc).isoformat()})
    capacity = task_state.capacity_policy(TASK.parent)
    capacity_check = ref(MANAGER / 'task-capacity-remaining/live-selected-adoption-verification.json')
    assert (capacity['state_max_bytes'], capacity['intent_max_bytes']) == (24_000_000, 25_000_000)
    installed = ref('control_records/collaboration-installation.json')
    assert installed['sha256'] == 'fc7000a52fd0bb4abccdfb2d8bbb9bed150856a34f7bb90ea9f5b242c71ff53d'
    baseline = artifact(task, 'baseline_' + orchestration['subtasks'][SID]['digest'])
    policy, common, memory = load(baseline)['inputs']
    status = {slot: 'sealed_correction' if row['handoff'] else 'preserved_partial' for slot, row in stopped['solvers'].items()}
    previous_results = {scope: orchestration['subtasks'][scope]['verified'][-1]['inspection'][0] for scope in
                        ('FOUNDATIONS', 'GEOMETRY', 'DYNAMICS', 'CONSISTENCY', 'RELATIVISTIC')}
    record = {
        'kind': 'paused_implementation_handoff', 'created_at': datetime.now(timezone.utc).isoformat(), 'human_instruction': REASON,
        'canonical_pause_complete': True, 'full_plan_complete': False,
        'task': {'id': TASK_ID, 'revision': 2161, 'status': 'paused', 'stage': 'stopped', 'current': settled['task'],
                 'preserved': snapshot(TASK, 'paused-task-r2161.json'), 'bytes': TASK.stat().st_size},
        'plan': {'id': PLAN_ID, 'revision': 501, 'status': 'paused', 'current': settled['plan'],
                 'preserved': snapshot(PLAN, 'paused-plan-r501.json'), 'selected_unit': UNIT, 'selected_unit_status': 'paused',
                 'requirements': 33, 'units': 34, 'papers': 9, 'completed_units': completed},
        'authority': {'execution_id': orchestration['execution_id'], 'generation': 6, 'manager': ASSIGNMENT,
                      'canonical_writer': ACTOR, 'selected_model': 'gpt-6.1-sol', 'selected_reasoning': 'max',
                      'native_observation': ref(MANAGER.parent / 'bootstrap-g6/actual-manager-settings.json')},
        'closure_note': {'baseline': baseline, 'round': 1, 'common_packet': common, 'registered_policy': policy, 'registered_memory': memory,
                         'admitted_task': stopped['task_snapshot'], 'admitted_plan': stopped['plan_snapshot'], 'admitted_revision': FIXED,
                         'previous_candidate_set': ref(MANAGER / 'closure-note-current-candidate-set-r2142.json'),
                         'first_mapped_reviews': ref(MANAGER / 'closure-note-mapped-reviews-r2154.json'),
                         'correction_boundary': ref(MANAGER / 'closure-note-mapped-corrections-bound-r2156.json'),
                         'stopped_solvers': stopped['solvers'], 'candidate_status': status,
                         'current_v2_candidate_imports': 0, 'current_v2_reviewers_dispatched': 0},
        'prior_verified_results': previous_results, 'settlement': settlement_ref, 'settlement_terminal': terminal,
        'canonical_validations': settled['validations'], 'canonical_owner_mutations': settled['owner_mutations'],
        'selected_capacity': {'state_bytes': capacity['state_max_bytes'], 'intent_bytes': capacity['intent_max_bytes'],
                              'enabled_guard_verification': capacity_check, 'renewed_collaboration_installation': installed},
        'current_limits': {'guard_seconds': 5, 'guard_inventory_bytes': 128 << 20, 'proof_seconds': 300, 'proof_memory_bytes': 8 << 30,
                           'native_output_bytes': 2_000_000_000, 'export_row_bytes': 8 << 20, 'delivery_memory_bytes': 4 << 30},
        'next_resume_action': ['Reopen exact paused Task and Plan, verify current native settings, then resume the same generation through installed owners.',
                               NEXT, 'Preserve the two exact prior first assessments. Complete separate senior, manager acceptance, implementation and verification.',
                               'After original TASK-020, continue all remaining original Plan scope.'],
        'git_boundary': 'The Project Director owns the requested Git add, commit and push after manager stop.',
        'native_goal_boundary': 'The Project Director owns the user-authorized native goal pause.',
    }
    for item in references(record):
        read(item)
    selected = preserve('PAUSED-HANDOFF-r2161.json', record)
    print(json.dumps({'checkpoint': selected, 'task': record['task'], 'plan': record['plan'], 'candidate_status': status}), flush=True)


if __name__ == '__main__':
    {'reconcile': reconcile, 'settle': settle, 'finalize': finalize}[sys.argv[1]]()
