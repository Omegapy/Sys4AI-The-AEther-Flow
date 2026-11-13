"""Reconcile both actual Geometry solver stops before candidate import."""

from datetime import datetime, timezone
import json
import sys

from inspect_foundations_public_proof import log_rows
from prepare_geometry import PLAN, load
from task_operations import ACTOR, ROOT, TASK, encoded, event, keep, read, ref, state, task_state


THREAD = '01a1cbbd-d550-7bb3-ba1d-9a705137b449'
ADMITTED_SHA = '2345510f41e5289b36dc03a9a74f3788f4cdcf5e66a809e8df6b1b2b307f416d'
HANDOFF = {
    'A': ('GEOMETRY-A-CANDIDATE-HANDOFF.json', '3d94a22317676d585fd0b5df86302e9c7fb63da326993c8da4c916881ca89b18', 'terminal_process_observation', 'checkpoint_receipts'),
    'B': ('GEOMETRY-B-R1-HANDOFF.json', '8f0dfd7779dd937d2e104d67c240ab852190f58aa8a71d8e03d06d24018b628e', 'terminal', 'collaboration_checkpoints'),
}


def latest_roster():
    calls, latest = {}, None
    for row, checksum in log_rows(THREAD):
        item = row.get('payload', {})
        key = item.get('call_id')
        if item.get('type') == 'function_call' and (item.get('namespace'), item.get('name')) == ('collaboration', 'list_agents'):
            calls[key] = checksum
        if item.get('type') == 'function_call_output' and key in calls:
            try:
                result = json.loads(item['output'])
            except (json.JSONDecodeError, TypeError):
                # A native call can be aborted before dispatch. Only an actual
                # roster result can support the stopped-state observation.
                continue
            if not isinstance(result, dict) or not isinstance(result.get('agents'), list):
                continue
            latest = {'observed_at': row['timestamp'], 'native_call_row_sha256': calls[key], 'native_output_row_sha256': checksum,
                      'receipt': {'tool': 'collaboration.list_agents', 'result': result}}
    assert latest is not None
    return latest


def observe():
    sys.path.insert(0, str(ROOT / 'tools/physics'))
    from run_confined import native_processes

    live, task_ref, plan_ref = state(), ref(TASK), ref(PLAN)
    assert live['revision'] == 1833 and task_ref['sha256'] == ADMITTED_SHA
    seen = latest_roster()
    roster = {row['agent_name']: row['agent_status'] for row in seen['receipt']['result']['agents']}
    assert roster['/root'] == roster[ACTOR] == 'running'
    assert all(isinstance(v, dict) and set(v) == {'completed'} for k, v in roster.items() if k not in {'/root', ACTOR})
    now = native_processes()
    observations = {}
    for slot, (name, checksum, terminal_key, board_key) in HANDOFF.items():
        aid = 'G6-GEOMETRY-' + slot
        a = live['orchestration']['assignments'][aid]
        assert a['state'] == 'active' and a['native_id'] in roster and set(roster[a['native_id']]) == {'completed'}
        assert len(a['fit']['writes']) == 1
        reference = ref(ROOT / a['fit']['writes'][0] / 'round1' / name)
        assert reference['sha256'] == checksum
        handoff = load(reference)
        assert handoff['task'] == task_ref and handoff['plan'] == plan_ref
        terminal_ref = handoff[terminal_key]
        terminal = load(terminal_ref)
        final_board = handoff[board_key]['before_final_handoff']
        assert load(final_board)['remaining'] == 0
        if slot == 'A':
            assert terminal['observed_run_count'] == len(terminal['runs']) == 49
            assert terminal['status'] == 'stopped' and not terminal['live_matching_native_identities']
            assert all(row['terminal_reaped'] and row['descendants_terminal'] for row in terminal['runs'])
            for row in terminal['runs']:
                read(row['receipt'])
            identities = {(pid, tuple(start)) for row in terminal['runs'] for pid, start in row['observed_pid_and_start']}
            verified = len(terminal['runs'])
        else:
            assert terminal['observed_pid_count'] == len(terminal['known']) == 46 and not terminal['current_matching']
            assert terminal['status'] == 'recorded_native_pid_start_identities_terminal'
            for row in terminal['actual_runs']:
                if row['run'] is not None:
                    read(row['run'])
                if 'execution' in row:
                    read(row['execution'])
            identities = {(row['pid'], tuple(row['start'])) for row in terminal['known']}
            verified = len(terminal['known'])
        surviving = [pid for pid, start in sorted(identities) if pid in now and tuple(now[pid]['start']) == start]
        assert not surviving, surviving
        observations[aid] = {'native': a['native_id'], 'sealed_handoff': reference, 'terminal': terminal_ref,
                             'before_final_board': final_board, 'reopened_run_or_pid_count': verified,
                             'fresh_native_pid_start_matches': surviving}
    assert ref(TASK) == task_ref
    stop_ref = keep('geometry-solver-stop-inspection-r1833.json', encoded({
        'status': 'both_exact_native_solvers_stopped', 'at': datetime.now(timezone.utc).isoformat(),
        'admitted_task': task_ref, 'plan': plan_ref, 'actual_roster': seen, 'solvers': observations,
    }))
    for aid, row in observations.items():
        live = event(live['revision'], 'assignment.observe', {'assignment_id': aid, 'receipt': seen['receipt'],
                     'changes': [row['sealed_handoff'], row['terminal'], stop_ref]},
                     f'Reconciled the exact completed Geometry solver {aid[-1]} turn and stopped native work.',
                     f'Actual native roster, current process identity check and exact handoff SHA-256 {stop_ref["sha256"]}.',
                     'Keep both candidate contents sealed until the complete current canonical set is recorded.')
        assert live['orchestration']['assignments'][aid]['state'] == 'completed'
    assert not task_state.orch.unresolved(live['orchestration'], manager=False)
    boundary = keep(f"task-capacity-geometry/adoption-stopped-boundary-r{live['revision']}.json", encoded({
        'compatible_stopped': True, 'task': ref(TASK), 'plan': ref(PLAN), 'revision': live['revision'],
        'completed': {aid: row['terminal'] for aid, row in observations.items()}, 'independent_stop_inspection': stop_ref,
    }))
    print(json.dumps({'stopped_boundary': boundary, 'stop_inspection': stop_ref}), flush=True)


if __name__ == '__main__':
    observe()
