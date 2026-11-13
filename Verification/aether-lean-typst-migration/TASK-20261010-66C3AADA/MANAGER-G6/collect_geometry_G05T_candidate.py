"""Inspect and register the exact integrated candidate for independent G05T review."""

import json
import sys

from collect_geometry_reviews import put
from geometry_admission import inspect_identity
from geometry_G05T_candidate_release import BOUND, IMPL, PREPARED
from geometry_initial_stop import latest_roster
from geometry_integration_release import last_stop
from prepare_geometry import PLAN, load
from task_operations import ACTOR, MANAGER, ROOT, TASK, artifact, encoded, keep, read, ref, state


LEAF = 'G6-GEOMETRY-IMPL-R1-G05T-NATIVE-CANDIDATE'
COMPLETE = BOUND + 2
INSPECTION = f'geometry-G05T-integrated-candidate-manager-inspection-r{BOUND}.json'


def inspect(task):
    sys.path.insert(0, str(ROOT / 'tools/physics'))
    from run_confined import native_processes
    from source_records import retained_scope
    import records_v2 as records

    assert task['revision'] == BOUND
    current, plan = ref(TASK), ref(PLAN)
    prepared = load(ref(PREPARED))
    packet = load(prepared['packet'])
    handoff = ref(packet['handoff'])
    assert handoff['sha256'] == '8ed8849db414ce8516b43bb4dca821b482c0bbc13fedb45e0fd0fffbbfaad976'
    h = load(handoff)
    assert h['status'] == 'ready_for_independent_scientific_and_nonvacuity_review'
    assert h['task'] == current and h['plan'] == plan and h['packet'] == prepared['packet']
    admission = load(h['current_admission'])
    actual = inspect_identity(h['native_identity'])
    assert actual == admission['native_identity']
    roster = latest_roster()
    statuses = {r['agent_name']: r['agent_status'] for r in roster['receipt']['result']['agents']}
    assert statuses['/root'] == statuses[ACTOR] == 'running'
    assert set(statuses[actual['native_id']]) == {'completed'}
    stopped = last_stop(actual['native_id'], actual)
    assert h['binding'] == admission['binding'] and h['retained_task']['sha256'] == current['sha256']
    assert retained_scope(h['binding'], h['retained_task']) == ROOT / packet['work']
    for field in ('source', 'target', 'target_approval', 'trusted_export', 'environment', 'profile', 'qualification', 'imports'):
        assert h[field] == packet[field]
    assert h['ordered_declarations'] == packet['names']
    assert len(h['exports']) == len(h['ordered_declarations']) == 7
    for name, reference in zip(h['ordered_declarations'], h['exports']):
        entry = records.leaf(reference, 'declaration_export')
        assert entry['declaration'] == name and entry['declaration_kind'] == 'theorem'
        assert entry['run'] == h['candidate_export'] and entry['source'] == h['source'] and entry['target'] == h['target']
    for reference in (h['input_closure'], h['target_match'], h['axiom_audit'], h['kernel_recheck']):
        read(reference)
    counts = h['observed_counts']
    assert counts['candidate_rows'] == 7957 and counts['trusted_rows'] == 7965
    assert max(counts['candidate_max_row_bytes'], counts['trusted_max_row_bytes']) <= 8 << 20
    assert set(h['axioms']) == {'Classical.choice', 'Quot.sound', 'propext'}
    exported = load(h['candidate_export'])
    assert exported['output']['sha256'] == 'a59dd8037f1d0b107a9b53ee955b719553bc95e2457da5944fdd39f1eebd8a8a'
    terminal = load(h['terminal'])
    assert terminal['task'] == current and terminal['binding'] == h['binding'] and terminal['plan'] == plan
    assert terminal['all_native_runs_reaped'] and not terminal['current_matching']
    assert len(terminal['native_runs']) == terminal['new_lean_runs'] == 3
    assert terminal['bounded_python_checks'] == [h['bounded_python_comparison']]
    processes = native_processes()
    for reference in [*terminal['native_runs'], *terminal['bounded_python_checks']]:
        run = load(reference)
        assert run['status'] == 'passed' and run['exit_code'] == 0 and run['terminal_reaped'] and run['descendants_terminal']
        assert not run['remaining_processes'] and run['elapsed_seconds'] <= 300 and run['peak_sampled_rss_bytes'] <= 8 << 30
        assert not [p for p in run['observed_processes'] if p['pid'] in processes and tuple(processes[p['pid']]['start']) == tuple(p['start'])]
    assert len(terminal['native_identities']) == 4
    for phase in h['board_checkpoints'].values():
        assert load(phase)['remaining'] == 0
    source = load(h['source_handoff'])
    for p, reference in source['installed_sources'].items():
        assert ref(p) == reference
    assert h['current_draft'] == source['current_draft']['record'] and len(h['protected_files_reopened']) == 19
    for reference in h['protected_files_reopened']:
        read(reference)
    assert ref(TASK) == current and ref(PLAN) == plan
    return {'status': 'exact_stopped_integrated_G05T_candidate_verified', 'task': current, 'plan': plan,
            'handoff': handoff, 'terminal': h['terminal'], 'actual_roster': roster, 'last_native_stop': stopped,
            'exact_export': h['candidate_export'], 'approved_target': h['target'], 'seven_exports': h['exports'],
            'python_comparison': h['bounded_python_comparison']}


def collect():
    task = state()
    assert BOUND <= task['revision'] <= COMPLETE
    path = MANAGER / INSPECTION
    if not path.exists():
        keep(INSPECTION, encoded(inspect(task)))
    evidence = ref(path)
    verified = load(evidence)
    assert verified['plan'] == ref(PLAN)
    print(json.dumps({'inspection': evidence}), flush=True)
    if task['orchestration']['assignments'][IMPL]['state'] != 'completed':
        task = put(task, 'assignment.observe', {'assignment_id': IMPL, 'receipt': verified['actual_roster']['receipt'],
                    'changes': [verified['handoff'], verified['terminal'], evidence]},
                    'Reconciled the exact stopped integrated G05T candidate and four scoped native/Python process records.',
                    f'Actual current native roster and direct terminal inspection SHA-256 {evidence["sha256"]}.',
                    'Register the exact integrated candidate before separate independent proof review.')
    if LEAF not in task['orchestration']['artifacts']:
        task = put(task, 'artifact.register', {'artifact_id': LEAF, 'assignment_id': IMPL, 'source_path': verified['handoff']['path']},
                    'Registered the exact integrated G05T candidate evidence.', f'Handoff SHA-256 {verified["handoff"]["sha256"]}.',
                    'Rebind the existing independent Geometry B reviewer to the exact seven exports and approved source model.')
    assert task['revision'] == COMPLETE
    registered = artifact(task, LEAF)
    assert registered['sha256'] == verified['handoff']['sha256']
    report = keep(f'geometry-G05T-integrated-candidate-registered-r{COMPLETE}.json', encoded({
        'task': ref(TASK), 'plan': ref(PLAN), 'candidate': registered, 'inspection': evidence,
    }))
    print(json.dumps({'registered': report}), flush=True)


if __name__ == '__main__':
    collect()
