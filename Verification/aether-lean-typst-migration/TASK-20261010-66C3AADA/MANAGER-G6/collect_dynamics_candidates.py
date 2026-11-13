"""Reconcile both stopped Dynamics solvers and register their complete sealed pair."""

import json
import sys

from collect_geometry_reviews import put, references
from dynamics_solver_admission import aid, contract
from geometry_board import preserve
from geometry_initial_stop import latest_roster
from geometry_integration_release import last_stop
from prepare_dynamics import SID
from prepare_geometry import PLAN, load
from task_operations import ACTOR, MANAGER, ROOT, TASK, TASK_DIR, artifact, ref, state, task_state


FIXED = 1909
STOP_INSPECTION = f'dynamics-solver-stop-inspection-r{FIXED}.json'


def process_identities(value):
    if isinstance(value, dict):
        if type(value.get('pid')) is int and isinstance(value.get('start'), (tuple, list)):
            yield value['pid'], tuple(value['start'])
        for child in value.values():
            yield from process_identities(child)
    elif isinstance(value, list):
        for child in value:
            yield from process_identities(child)


def inspect(task):
    sys.path.insert(0, str(ROOT / 'tools/physics'))
    from run_confined import native_processes
    from source_records import reference, retained_scope

    assert task['revision'] == FIXED
    head, plan = ref(TASK), ref(PLAN)
    roster = latest_roster()
    native_status = {row['agent_name']: row['agent_status'] for row in roster['receipt']['result']['agents']}
    assert native_status['/root'] == native_status[ACTOR] == 'running'
    assignments = task['orchestration']['assignments']
    for slot in ('A', 'B'):
        a = assignments[aid(slot)]
        assert a['state'] == 'active' and set(native_status[a['native_id']]) == {'completed'}
    processes = native_processes()
    candidates = {}
    for slot in ('A', 'B'):
        details = load(contract(slot))
        scope = ROOT / details['work']
        release_ref = ref(ROOT / details['release_directory'] / f'dynamics-scientific-release-r{FIXED}.json')
        release = load(release_ref)
        assert release['task'] == head and release['plan'] == plan
        assert retained_scope(release['binding'], load(release['solver_checkpoint'])['retained_admission']) == scope
        handoff_ref = ref(release['handoff'])
        handoff = load(handoff_ref)
        assert handoff['task'] == head and handoff['plan'] == plan
        assert handoff['release'] == release_ref and handoff['binding'] == release['binding']
        assert handoff['status'] == 'sealed_and_stopped'
        coverage = handoff['coverage_counts' if slot == 'A' else 'counts']
        expected = load(details['common_packet'])['counts']
        assert {key: coverage[key] for key in expected} == expected
        ready = load(release['actual_verified_ready'])['observed']
        stopped = last_stop(details['native_id'], ready)
        terminal_ref = handoff['terminal']
        terminal = load(terminal_ref)
        assert terminal['task'] == head and terminal['plan'] == plan and terminal['binding'] == release['binding']
        assert len(terminal['native_runs']) == (38 if slot == 'A' else 35)
        known = set(process_identities(terminal))
        failures = []
        for run in terminal['native_runs']:
            observed_ref = run['receipt' if slot == 'A' else 'run']
            observed = load(observed_ref)
            assert observed['status'] == run['status'] and observed['terminal_reaped'] and observed['descendants_terminal']
            assert not observed['remaining_processes'] and not observed['descendant_inventory_unknown']
            known.update(process_identities(observed))
            if observed['status'] != 'passed':
                failures.append(observed_ref)
        assert len(failures) == 2
        if slot == 'A':
            assert len(terminal['wrappers']) == 7 and all(not row['matching_current_process'] for row in terminal['wrappers'])
            assert 'unverified' in handoff['public_proof_status']
        else:
            assert len(terminal['supervisors']) == 7 and terminal['all_native_runs_reaped'] and not terminal['current_matching']
            assert handoff['public_formal_acceptance'] == 'unverified'
        for board in handoff['board_checkpoints'].values():
            assert load(board)['remaining'] == 0
        for revision in handoff.get('before_candidate_revisions', []):
            for board in references(revision):
                assert load(board)['remaining'] == 0
        for leaf in references(terminal):
            reference(leaf)
        assert known and not [(pid, start) for pid, start in known if pid in processes and tuple(processes[pid]['start']) == start]
        for leaf in references(handoff):
            reference(leaf)
        candidates[slot] = {'handoff': handoff_ref, 'terminal': terminal_ref, 'release': release_ref,
                            'native_stop': stopped, 'matching_scoped_processes': [], 'checked_process_identities': len(known),
                            'checked_terminal_runs': len(terminal['native_runs']), 'retained_refusals': failures, 'coverage': expected}
    assert ref(TASK) == head and ref(PLAN) == plan
    return {'status': 'both_exact_Dynamics_solvers_reconciled', 'task': head, 'plan': plan, 'actual_roster': roster, 'solvers': candidates}


def collect(inspect_candidates=inspect, *, scope=SID, inspection_name=STOP_INSPECTION):
    task = state()
    assert task['status'] == 'open' and task['orchestration']['stage'] == 'active'
    label = scope.title()
    path = MANAGER / inspection_name
    if not path.exists():
        preserve(inspection_name, inspect_candidates(task))
    inspection = ref(path)
    stopped = load(inspection)
    assert stopped['plan'] == ref(PLAN)
    s = task['orchestration']['subtasks'][scope]
    assert s['round'] == 1 and not s['verified']
    for slot, evidence in stopped['solvers'].items():
        assignment = aid(slot, scope)
        if task['orchestration']['assignments'][assignment]['state'] != 'completed':
            task = put(task, 'assignment.observe', {'assignment_id': assignment, 'receipt': stopped['actual_roster']['receipt'],
                       'changes': [evidence['handoff'], evidence['terminal'], inspection]},
                       f'Reconciled the exact stopped {label} solver {slot}.', f'Actual terminal inspection SHA-256 {inspection["sha256"]}.',
                       'Record both independent candidates before opening mapped review.')
    registered = {}
    for slot, evidence in stopped['solvers'].items():
        assignment = aid(slot, scope)
        leaf = f'{assignment}-R1-CANDIDATE-LEAF'
        if leaf not in task['orchestration']['artifacts']:
            task = put(task, 'artifact.register', {'artifact_id': leaf, 'assignment_id': assignment, 'source_path': evidence['handoff']['path']},
                       f'Registered the exact sealed {label} solver {slot} candidate.', f'Handoff SHA-256 {evidence["handoff"]["sha256"]}.',
                       'Bind the exact two current candidates before disclosing either to its mapped reviewer.')
        registered[slot] = artifact(task, leaf)
        assert registered[slot]['sha256'] == evidence['handoff']['sha256']
    for slot in stopped['solvers']:
        cid = f'G6-CANDIDATE-{scope}-{slot}-R1'
        if cid not in task['orchestration']['candidates']:
            task = put(task, 'candidate.record', {'candidate_id': cid, 'assignment_id': aid(slot, scope),
                       'artifact_id': f'{aid(slot, scope)}-R1-CANDIDATE-LEAF', 'baseline': s['digest'], 'round': 1,
                       'supersedes': None, 'findings': None, 'revalidation': None},
                       f'Recorded the exact independent {label} solver {slot} candidate.', f'Registered handoff SHA-256 {registered[slot]["sha256"]}.',
                       'Open mapped review only after the complete current candidate set is verified.')
    o = task['orchestration']

    @task_state.orch.versioned
    def candidates(value):
        with task_state.orch.using_retained_verifications(task_state.retained_task_verifications(value, TASK_DIR)):
            return task_state.orch.candidate_set(o, scope, value, ROOT, TASK_DIR)

    ids = candidates(task)
    assert set(ids) == {f'G6-CANDIDATE-{scope}-{slot}-R1' for slot in ('A', 'B')}
    result = preserve(f'{scope.lower()}-current-candidate-set-r{task["revision"]}.json', {
        'status': f'complete_current_sealed_{label}_pair_registered', 'task': ref(TASK), 'plan': ref(PLAN),
        'inspection': inspection, 'candidates': {cid: artifact(task, o['candidates'][cid]['artifact_id']) for cid in ids},
        'baseline': s['digest'], 'round': s['round']})
    print(json.dumps({'task': ref(TASK), 'revision': task['revision'], 'candidate_set': result}), flush=True)


if __name__ == '__main__':
    collect()
