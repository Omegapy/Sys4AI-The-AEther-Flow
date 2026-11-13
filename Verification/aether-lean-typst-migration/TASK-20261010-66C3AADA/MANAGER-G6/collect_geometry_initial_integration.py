"""Reconcile the exact stopped integrated source and independent target lanes."""

import json
import sys

from collect_geometry_reviews import put
from geometry_integration_release import AID, IMPL, last_stop
from geometry_initial_stop import latest_roster
from prepare_geometry import PLAN, load
from task_operations import ACTOR, MANAGER, ROOT, TASK, artifact, encoded, keep, read, ref, state


FIXED = 1885
COMPLETE = 1889
STOP = 'geometry-integration-initial-stop-inspection-r1885.json'
LEAVES = {IMPL: 'G6-GEOMETRY-IMPL-R1-SOURCES', AID: 'G6-GEOMETRY-RA-R1-INDEPENDENT-G05T-TARGET'}
COMPARISON = 'geometry-G05T-original-versus-trusted-5b008fb72317d8d98c1d00b4c886ff6a07d56856b29ed4082d4e6a134211e75c.json'


def inspect(task):
    sys.path.insert(0, str(ROOT / 'tools/physics'))
    from run_confined import native_processes
    from source_records import retained_scope

    assert task['revision'] == FIXED
    current, plan = ref(TASK), ref(PLAN)
    both = load(ref(MANAGER / 'geometry-integration-current-admissions-r1885.json'))
    assert both['task'] == current and both['plan'] == plan
    o = task['orchestration']
    roster = latest_roster()
    assert roster['observed_at'] > both['actual_roster']['observed_at']
    states = {row['agent_name']: row['agent_status'] for row in roster['receipt']['result']['agents']}
    assert states['/root'] == states[ACTOR] == 'running'
    target_packet = load(both['slots'][AID]['packet'])
    target_ref = ref(target_packet['handoff'])
    assert target_ref['sha256'] == '4c94b51ba29fd1f9295eea8248b1b23b9d85f07c7e9fc01e529dcb6b71388805'
    target = load(target_ref)
    assert (target['claim'], target['obligation'], target['status']) == ('G05T', 'OB-G05T', 'prepared_for_manager_target_review')
    assert target['task'] == current and target['plan'] == plan
    assert target['binding'] == both['slots'][AID]['binding']
    assert target['retained_task']['sha256'] == current['sha256']
    assert retained_scope(target['binding'], target['retained_task']) == ROOT / both['slots'][AID]['work']
    assert target['candidate_source_digest'] == ref(target_packet['destination'])['sha256']
    comparison_ref = ref(MANAGER / COMPARISON)
    comparison = load(comparison_ref)
    assert comparison['status'] == 'structural_environment_matches_original_candidate'
    assert comparison['trusted_export'] == target['trusted_export'] and comparison['task'] == current
    assert not (comparison['candidate_imports_absent'] or comparison['changed_target_types'] or comparison['trusted_only_owned'])
    assert target['manager_observed_comparison']['receipt_sha256'] == comparison_ref['sha256']
    types = load(target['expected_types'])
    assert types['trusted_export'] == target['trusted_export'] and types['unchanged_expected_types']
    assert len(types['declarations']) == 7 and types['largest_raw_row_bytes'] == 8_019_901
    assert types['environment'] == target['environment'] and load(target['environment'])['additional_imports'] == target['required_candidate_import_order']
    witness = load(target['witness_and_ordered_basis_correspondence'])
    assert witness['status'] == 'qualified_compile_and_fresh_replay_passed' and witness['carrier_compile'] == target['trusted_compile']
    read(target['question'])
    read(target['source_model'])
    for phase in target['board_checkpoints'].values():
        assert load(phase)['remaining'] == 0
    terminal = load(target['terminal'])
    assert terminal['task'] == current and terminal['binding'] == target['binding']
    assert terminal['status'] == 'stopped' and not terminal['current_matching']
    assert len(terminal['native_runs']) == len(terminal['native_identities']) == 11
    now = native_processes()
    for row in terminal['native_runs']:
        run = load(row['run'])
        result = load(row['execution'])
        assert result['observation'] == row['run'] and result['owner']['binding'] == target['binding']
        assert run['status'] == 'passed' and run['exit_code'] == 0 and run['terminal_reaped'] and run['descendants_terminal']
        assert not run['remaining_processes'] and run['elapsed_seconds'] <= 300 and run['peak_sampled_rss_bytes'] <= 8 << 30
        assert not [p for p in run['observed_processes'] if p['pid'] in now and tuple(now[p['pid']]['start']) == tuple(p['start'])]
    source_check = ref(MANAGER / 'geometry-implementation-source-manager-inspection-r1885.json')
    source = load(source_check)
    assert source['task'] == current and source['plan'] == plan
    for destination, reference in source['installed_sources'].items():
        assert ref(destination) == reference
    stopped = {}
    for aid, row in both['slots'].items():
        observed = row['actual_native']
        native = observed['native_id']
        assert o['assignments'][aid]['state'] == 'active' and o['assignments'][aid]['native_id'] == native
        assert set(states[native]) == {'completed'}
        stopped[aid] = last_stop(native, observed)
    assert ref(TASK) == current and ref(PLAN) == plan
    return {'task': current, 'plan': plan, 'actual_roster': roster, 'same_native_stops': stopped,
            'source_inspection': source_check, 'independent_comparison': comparison_ref,
            'lanes': {IMPL: {'handoff': source['handoff'], 'terminal': source['terminal']},
                      AID: {'handoff': target_ref, 'terminal': target['terminal']}}}


def collect():
    task = state()
    assert FIXED <= task['revision'] <= COMPLETE
    path = MANAGER / STOP
    if not path.exists():
        keep(STOP, encoded(inspect(task)))
    stopped = ref(path)
    checked = load(stopped)
    assert checked['plan'] == ref(PLAN)
    print(json.dumps({'reconciled_both': stopped}), flush=True)
    for aid, row in checked['lanes'].items():
        if task['orchestration']['assignments'][aid]['state'] != 'completed':
            task = put(task, 'assignment.observe', {'assignment_id': aid, 'receipt': checked['actual_roster']['receipt'],
                       'changes': [row['handoff'], row['terminal'], stopped]}, f'Reconciled the exact stopped Geometry owner {aid}.',
                       f'Actual native stop and separate process inspection SHA-256 {stopped["sha256"]}.',
                       'Preserve the integrated source/draft and exact independent target support as separate evidence.')
    for aid, row in checked['lanes'].items():
        leaf = LEAVES[aid]
        if leaf not in task['orchestration']['artifacts']:
            task = put(task, 'artifact.register', {'artifact_id': leaf, 'assignment_id': aid, 'source_path': row['handoff']['path']},
                       f'Registered the exact stopped Geometry evidence from {aid}.', f'Handoff SHA-256 {row["handoff"]["sha256"]}.',
                       'Approve the exact independent target before the originating integrated proof stage.')
        assert artifact(task, leaf)['sha256'] == row['handoff']['sha256']
    assert task['revision'] == COMPLETE
    outcome = keep(f'geometry-integration-initial-registered-r{COMPLETE}.json', encoded({
        'task': ref(TASK), 'plan': ref(PLAN), 'stopped_inspection': stopped,
        'exact_registered': {aid: artifact(task, leaf) for aid, leaf in LEAVES.items()},
    }))
    print(json.dumps({'registered': outcome}), flush=True)


if __name__ == '__main__':
    collect()
