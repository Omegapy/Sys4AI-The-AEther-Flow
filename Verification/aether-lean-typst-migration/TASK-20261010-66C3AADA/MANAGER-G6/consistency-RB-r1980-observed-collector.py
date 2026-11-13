"""Reconcile and register both current Consistency mapped review results."""

from functools import partial
import sys

from collect_dynamics_candidates import process_identities
from collect_dynamics_reviews import collect
from collect_geometry_reviews import references
from dynamics_solver_admission import aid, contract
from geometry_initial_stop import latest_roster
from geometry_integration_release import last_stop
from prepare_consistency import SID
from prepare_geometry import PLAN, load
from task_operations import ACTOR, ROOT, TASK, artifact, read, ref


def inspect(task, fixed):
    sys.path.insert(0, str(ROOT / 'tools/physics'))
    from run_confined import native_processes
    from source_records import retained_scope

    assert task['revision'] == fixed
    current, plan = ref(TASK), ref(PLAN)
    o = task['orchestration']
    criteria = o['subtasks'][SID]['baseline']['criteria']
    roster = latest_roster()
    statuses = {row['agent_name']: row['agent_status'] for row in roster['receipt']['result']['agents']}
    assert statuses['/root'] == statuses[ACTOR] == 'running'
    native = native_processes()
    reviewers = {}
    for slot in ('RA', 'RB'):
        a = o['assignments'][aid(slot, SID)]
        details = load(contract(slot, SID))
        assert a['state'] == 'active' and a['native_id'] == details['native_id']
        assert set(statuses[details['native_id']]) == {'completed'}
        scope = ROOT / details['work']
        release_ref = ref(ROOT / details['release_directory'] / f'consistency-review-scientific-release-r{fixed}.json')
        release = load(release_ref)
        handoff_ref = ref(release['handoff'])
        handoff = load(handoff_ref)
        assert release['task'] == handoff['task'] == current and release['plan'] == handoff['plan'] == plan
        assert handoff['release'] == release_ref and handoff['binding'] == release['binding']
        admitted = load(release['reviewer_checkpoint'])['retained_admission']
        assert handoff['retained_admission'] == admitted and admitted['sha256'] == current['sha256']
        assert retained_scope(release['binding'], admitted) == scope
        candidate_id = release['mapped_candidate_id']
        selected = artifact(task, o['candidates'][candidate_id]['artifact_id'])
        assert handoff['mapped_candidate_id'] == candidate_id and handoff['mapped_candidate'] == release['mapped_candidate'] == selected
        assert handoff['outcome'] in ('passed', 'rejected')
        findings = handoff['criteria_findings']
        assert len(findings) == len(criteria) and {row['criterion'] for row in findings} == set(criteria)
        first_ref = handoff['first_assessment']
        assert (ROOT / first_ref['path']).is_relative_to(scope)
        first = load(first_ref)
        assert first['mapped_candidate'] == selected and first['task'] == current
        assert first['outcome'] == handoff['outcome'] and first['criteria_findings'] == findings
        checkpoints = handoff['board_checkpoints']
        assert {'before_start', 'before_shared_interface', 'before_candidate_revision', 'before_final_handoff'} <= set(checkpoints)
        for checkpoint in checkpoints.values():
            assert load(checkpoint)['remaining'] == 0
        terminal_ref = handoff['terminal']
        terminal = load(terminal_ref)
        assert terminal['task'] == current and terminal['plan'] == plan and terminal['binding'] == release['binding']
        assert terminal['new_native_runs'] == 0 and not terminal['current_matching']
        assert not [(pid, start) for pid, start in process_identities(terminal)
                    if pid in native and tuple(native[pid]['start']) == start]
        for leaf in references(handoff):
            read(leaf)
        stopped = last_stop(details['native_id'], load(release['actual_verified_ready'])['observed'])
        reviewers[slot] = {'handoff': handoff_ref, 'terminal': terminal_ref, 'first_assessment': first_ref,
                           'candidate_id': candidate_id, 'outcome': handoff['outcome'], 'native_stop': stopped,
                           'retained_admission': admitted}
    assert ref(TASK) == current and ref(PLAN) == plan
    return {'status': 'both_exact_Consistency_mapped_reviews_reconciled', 'task': current,
            'plan': plan, 'actual_roster': roster, 'reviewers': reviewers}


if __name__ == '__main__':
    fixed = int(sys.argv[1])
    collect(scope=SID, inspection_name=f'consistency-mapped-review-stop-inspection-r{fixed}.json',
            inspect_reviews=partial(inspect, fixed=fixed))
