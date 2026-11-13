"""Reconcile and register both current Consistency mapped review results."""

from functools import partial
import json
from pathlib import Path
import sys

from collect_dynamics_candidates import process_identities
from collect_dynamics_reviews import collect
from collect_geometry_reviews import references
from dynamics_solver_admission import aid, contract
from geometry_board import preserve
from geometry_initial_stop import latest_roster
from geometry_integration_release import last_stop
from prepare_consistency import SID
from prepare_geometry import PLAN, load
from task_operations import ACTOR, MANAGER, ROOT, TASK, artifact, read, ref


def verify_rb_recheck_scope(fixed, current, plan, assignment, release_ref, release, mapped, handoff_ref, handoff, stopped):
    identity = release['native_identity']
    assert stopped['thread'] == identity['thread_id'] and stopped['turn'] == identity['turn_id']
    path = Path('/Users/alex.omegapy/.codex/sessions/2026/11/12') / identity['source']
    prohibited = ('collect_dynamics_reviews.py', 'consistency-RB-r1980-observed-collector.py',
                  '/work/G6-CONSISTENCY-A/round1/', '/work/G6-CONSISTENCY-RA/round1/',
                  '/G6-CONSISTENCY-A-R1-', '/G6-CONSISTENCY-RA-R1-')
    fitted = assignment['fit']['reads']
    assert not [value for value in fitted if any(fragment in value for fragment in prohibited)]
    assert all(any(path == allowed or path.startswith(allowed + '/') for allowed in fitted)
               for path in (release['packet']['path'], mapped['prior_scope_disposition']['path']))
    turn, calls, matches = None, 0, []
    with path.open('rb') as stream:
        for line in stream:
            row = json.loads(line)
            payload = row['payload']
            if row['type'] == 'turn_context':
                turn = payload['turn_id']
            if turn != identity['turn_id'] or payload.get('type') != 'custom_tool_call' or payload.get('name') != 'exec':
                continue
            arguments = payload.get('input', '')
            if 'tools.exec_command' not in arguments:
                continue
            calls += 1
            matches.extend(fragment for fragment in prohibited if fragment in arguments)
    assert calls > 0 and not matches, matches
    return preserve(f'consistency-RB-r{fixed}-recheck-scope-verification.json', {
        'status': 'current_affected_recheck_scope_verified', 'task': current, 'plan': plan, 'same_native': stopped,
        'release': release_ref, 'prior_scope_disposition': mapped['prior_scope_disposition'],
        'previous_scope_verification': mapped['previous_scope_verification'],
        'first_assessment': handoff['first_assessment'], 'review': handoff_ref, 'terminal': handoff['terminal'],
        'actual_exact_turn_exec_command_count': calls, 'ungranted_collector_or_peer_path_argument_matches': matches,
        'current_grant_includes_exact_packet_and_scope_disposition': True,
        'collector_and_archived_source_excluded_from_current_grant': True, 'current_pass': handoff['outcome'] == 'passed',
        'new_native_runs': 0,
    })


def inspect(task, fixed, recheck=False, version=2):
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
        phase = 'mapped-recheck' if recheck else 'review-scientific'
        release_ref = ref(ROOT / details['release_directory'] / f'consistency-{phase}-release-r{fixed}.json')
        release = load(release_ref)
        handoff_ref = ref(release['handoff'])
        handoff = load(handoff_ref)
        assert release['task'] == handoff['task'] == current and release['plan'] == handoff['plan'] == plan
        assert handoff['release'] == release_ref and handoff['binding'] == release['binding']
        if recheck:
            mapped = load(release['packet'])
            assert handoff['packet'] == release['packet'] and handoff['previous_first_assessment'] == mapped['first_assessment']
            read(mapped['first_assessment'])
            admitted = handoff['retained_admission']
            identity = release['native_identity']
        else:
            mapped = release
            admitted = load(release['reviewer_checkpoint'])['retained_admission']
            identity = load(release['actual_verified_ready'])['observed']
        assert handoff['retained_admission'] == admitted and admitted['sha256'] == current['sha256']
        assert retained_scope(release['binding'], admitted) == scope
        candidate_id = mapped['mapped_candidate_id']
        selected = artifact(task, o['candidates'][candidate_id]['artifact_id'])
        assert handoff['mapped_candidate_id'] == candidate_id and handoff['mapped_candidate'] == mapped['mapped_candidate'] == selected
        assert handoff['outcome'] in ('passed', 'rejected')
        findings = handoff['criteria_findings']
        assert len(findings) == len(criteria) and {row['criterion'] for row in findings} == set(criteria)
        first_ref = handoff['first_assessment']
        assert (ROOT / first_ref['path']).is_relative_to(scope)
        first = load(first_ref)
        assert first['mapped_candidate'] == selected and first['task'] == current
        assert first['outcome'] == handoff['outcome'] and first['criteria_findings'] == findings
        if recheck and version > 2:
            exact_checks = load(handoff['shared_source_checks'])
            assert exact_checks['mapped_candidate'] == selected
            checks = exact_checks['checks']
            assert {row['id'] for row in checks} == {row['id'] for row in mapped['shared_source_obligations']}
            if handoff['outcome'] == 'passed':
                assert all(row['outcome'] == 'passed' for row in checks)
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
        stopped = last_stop(details['native_id'], identity)
        reviewers[slot] = {'handoff': handoff_ref, 'terminal': terminal_ref, 'first_assessment': first_ref,
                           'candidate_id': candidate_id, 'outcome': handoff['outcome'], 'native_stop': stopped,
                           'retained_admission': admitted}
        if slot == 'RB':
            deviation = ref(MANAGER / 'consistency-RB-r1980-scope-disposition.json')
            disposition = load(deviation)
            if recheck:
                assert deviation == mapped['prior_scope_disposition']
                previous = disposition if version == 2 else load(mapped['previous_scope_verification'])
                review_key = 'handoff' if version == 2 else 'review'
                assert previous[review_key]['sha256'] == mapped['previous_review']['sha256']
                assert previous['first_assessment'] == handoff['previous_first_assessment']
                scope_path = MANAGER / f'consistency-RB-r{fixed}-recheck-scope-verification.json'
                scope_check = (ref(scope_path) if version == 2 else verify_rb_recheck_scope(
                    fixed, current, plan, a, release_ref, release, mapped, handoff_ref, handoff, stopped))
                verified = load(scope_check)
                assert verified['task'] == current and verified['review'] == handoff_ref
                assert verified['current_pass'] == (handoff['outcome'] == 'passed')
                assert not verified['ungranted_collector_or_peer_path_argument_matches']
                reviewers[slot]['current_scope_recheck'] = scope_check
            else:
                assert disposition['task'] == current and disposition['handoff'] == handoff_ref
            assert disposition['peer_candidate_or_assessment_content_in_observed_read'] is False
            reviewers[slot]['scope_disposition'] = deviation
    assert ref(TASK) == current and ref(PLAN) == plan
    return {'status': 'both_exact_Consistency_mapped_reviews_reconciled', 'task': current,
            'plan': plan, 'actual_roster': roster, 'reviewers': reviewers}


if __name__ == '__main__':
    fixed = int(sys.argv[1])
    recheck = sys.argv[2:3] == ['recheck']
    version = int(sys.argv[3]) if len(sys.argv) > 3 else 2
    phase = 'recheck' if recheck else 'review'
    collect(recheck=recheck, scope=SID, inspection_name=f'consistency-mapped-{phase}-stop-inspection-r{fixed}.json',
            inspect_reviews=partial(inspect, fixed=fixed, recheck=recheck, version=version), version=version)
