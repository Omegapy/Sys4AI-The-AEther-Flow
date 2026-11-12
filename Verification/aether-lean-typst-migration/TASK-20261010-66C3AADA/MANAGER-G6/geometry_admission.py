"""Record actual Geometry role reads and release the exact independently admitted work."""

from datetime import datetime, timedelta, timezone
import json
from pathlib import Path
import subprocess
import sys

from prepare_geometry import PLAN, SID, load, rel
from task_operations import ACTOR, MANAGER, ROOT, TASK, artifact, encoded, event, keep, read, ref, state


def contract(slot):
    return ref(MANAGER / f'G6-GEOMETRY-{slot}-contract.json')


def inspect_identity(ack):
    now = datetime.now().astimezone()
    directory = Path('/Users/alex.omegapy/.codex/sessions')
    paths = []
    for day in (now, now - timedelta(days=1), now + timedelta(days=1)):
        paths.extend((directory / day.strftime('%Y/%m/%d')).glob(f"*-{ack['thread_id']}.jsonl"))
    source, = paths
    identity, turn = None, None
    with source.open() as stream:
        for line in stream:
            row = json.loads(line)
            payload = row['payload']
            if row['type'] == 'session_meta' and payload['id'] == ack['thread_id']:
                identity = payload['source']['subagent']['thread_spawn']
            if row['type'] == 'turn_context' and payload['turn_id'] == ack['turn_id']:
                turn = payload
                break
    assert identity and turn
    assert (identity['agent_path'], identity['parent_thread_id'], identity['depth']) == (ack['native_id'], '01a1cbbd-d550-7bb3-ba1d-9a705137b449', 2)
    assert (turn['model'], turn['effort']) == (ack['model'], ack['effort']) == ('gpt-6.1-sol', 'max')
    return {'thread_id': ack['thread_id'], 'turn_id': turn['turn_id'], 'source': source.name,
            'native_id': identity['agent_path'], 'depth': identity['depth'], 'parent_thread_id': identity['parent_thread_id'],
            'model': turn['model'], 'effort': turn['effort']}


def record_reads(slot, ack):
    task = state()
    binding = contract(slot)
    details = load(binding)
    a = task['orchestration']['assignments'][details['assignment_id']]
    assert a['state'] == 'active' and a['native_receipt'] and a['role_reads'] is None
    assert ack['native_id'] == a['native_id'] == details['native_id']
    assert ack['contract_sha256'] == binding['sha256'] and ack['common_sha256'] == details['common_packet']['sha256']
    for key in ('baseline', 'policy', 'memory'):
        assert ack[key + '_sha256'] == details[key]['sha256']
    assert all(ack[key] == a['role'][key] == details['role'][key] for key in ('agents_sha256', 'role_sha256'))
    common = load(details['common_packet'])
    assert ack['selected_input_count'] == len(common['source_and_formal_evidence']) == 96
    assert ack['workload_counts'] == list(common['counts'].values()) == [70, 43, 43, 25, 67, 34]
    assert ack['read_only'] and not ack['failed_reads']
    evidence = keep(f"{details['assignment_id']}-verified-ready.json", encoded({'native_ready': ack, 'observed': inspect_identity(ack)}))
    data = {'assignment_id': details['assignment_id'], 'role_reads': {'agents_sha256': ack['agents_sha256'], 'role_sha256': ack['role_sha256'],
            'evidence': f"Actual paired role reads, identical Geometry packet and direct native gpt-6.1-sol/max receipt at {evidence['path']} SHA-256 {evidence['sha256']}."}}
    event(task['revision'], 'assignment.reads', data, f'Recorded the exact current Geometry {slot} role and common-input reads.',
          f'Direct native settings and exact READY evidence SHA-256 {evidence["sha256"]}.',
          'Complete both exact admissions and pre-work collaboration checkpoints on the shared fixed Task head.')


def owner_admission():
    sys.path.insert(0, str(ROOT / 'tools/physics'))
    import source_records

    task, task_ref, plan_ref = state(), ref(TASK), ref(PLAN)
    o = task['orchestration']
    baseline = artifact(task, 'baseline_' + o['subtasks'][SID]['digest'])
    policy, common, memory = load(baseline)['inputs']
    current = load(common)
    assert current['plan_boundary'] == plan_ref
    slots = {}
    for slot in ('A', 'B'):
        own_contract = contract(slot)
        details = load(own_contract)
        a = o['assignments'][details['assignment_id']]
        assert a['state'] == 'active' and a['native_receipt'] and a['role_reads']
        assert (details['baseline'], details['policy'], details['common_packet'], details['memory']) == (baseline, policy, common, memory)
        binding = {'task_path': task_ref['path'], 'assignment': details['assignment_id'], 'actor': details['native_id'],
                   'execution': o['execution_id'], 'generation': o['generation']}
        actual = source_records.admitted_scope(binding)
        assert actual == ROOT / details['work']
        slots[slot] = {'binding': binding, 'contract': own_contract, 'admitted_work': rel(actual),
                       'role_reads': ref(MANAGER / f"{details['assignment_id']}-verified-ready.json")}
    command = [sys.executable, '-B', str(ROOT / '.agents/skills/collaborate/scripts/collaborate.py'), '--project-root', str(ROOT),
               '--task-path', task_ref['path'], '--assignment', o['manager_id'], '--actor', ACTOR, '--execution', o['execution_id'],
               '--generation', str(o['generation']), '--policy-path', policy['path'], '--policy-sha256', policy['sha256'],
               'digest', '--subtask', SID, '--items', '20']
    result = subprocess.run(command, cwd=ROOT, capture_output=True, check=False)
    board = json.loads(result.stdout)
    board_ref = keep(f"geometry-manager-board-r{task['revision']}.json", result.stdout)
    assert result.returncode == 0 and board['version'] == 1 and board['remaining'] == 0 and board['checkpoint'], (board, result.stderr)
    assert ref(TASK) == task_ref and ref(PLAN) == plan_ref
    evidence = keep(f"geometry-manager-admission-r{task['revision']}.json", encoded({
        'status': 'current_exact_both_solver_leases', 'at': datetime.now(timezone.utc).isoformat(),
        'task': task_ref, 'revision': task['revision'], 'plan': plan_ref, 'baseline': baseline, 'policy': policy,
        'common': common, 'slots': slots, 'manager_board': board_ref,
    }))
    print(json.dumps(evidence), flush=True)


def release(admission_path):
    admitted_ref = ref(admission_path)
    admitted = load(admitted_ref)
    task_ref = ref(TASK)
    assert task_ref == admitted['task'] and ref(PLAN) == admitted['plan']
    results = {}
    for slot, row in admitted['slots'].items():
        own_contract = load(row['contract'])
        work = ROOT / row['admitted_work']
        checkpoint_ref = ref(work / f"round1/checkpoints/geometry-admission-r{admitted['revision']}.json")
        checkpoint = load(checkpoint_ref)
        assert checkpoint['binding'] == row['binding'] and checkpoint['task'] == task_ref
        assert checkpoint['status'] == 'admitted_before_scientific_work'
        assert checkpoint['scope'] == row['admitted_work']
        read(checkpoint['retained_admission'])
        assert checkpoint['retained_admission']['sha256'] == task_ref['sha256']
        for label in ('before_start', 'before_shared_interface'):
            board = load(checkpoint[label])
            assert board['version'] == 1 and board['remaining'] == 0 and board['checkpoint']
        release_dir = ROOT / own_contract['release_directory']
        release_dir.mkdir(parents=True, exist_ok=True)
        file = release_dir / f"geometry-scientific-release-r{admitted['revision']}.json"
        release = {
            'kind': 'substantive_geometry_release', 'task': task_ref, 'revision': admitted['revision'], 'plan': admitted['plan'],
            'binding': row['binding'], 'baseline': admitted['baseline'], 'common_packet': admitted['common'],
            'policy': admitted['policy'], 'contract': row['contract'], 'manager_admission': admitted_ref,
            'retained_admission': checkpoint['retained_admission'], 'participant_checkpoint': checkpoint_ref,
            'objective': own_contract['objective'], 'criteria': own_contract['criteria'], 'writes': own_contract['writes'],
            'release': 'Proceed with the full independent exact Geometry solution, actual scoped Lean proof attempts, source-faithful Typst and candidate draft. Preserve scientific, review and formal-status distinctions and all current bounds. Use only the fixed granted work root, the existing owners, and the four board checkpoints. Return only operational status and the exact handoff path and hash while first-pass materials remain sealed.',
        }
        with file.open('xb') as stream:
            stream.write(encoded(release))
        results[slot] = ref(file)
    assert ref(TASK) == task_ref
    print(json.dumps(results), flush=True)


if __name__ == '__main__':
    if sys.argv[1] == 'reads':
        record_reads(sys.argv[2], json.load(sys.stdin))
    elif sys.argv[1] == 'admit':
        owner_admission()
    elif sys.argv[1] == 'release':
        release(sys.argv[2])
    else:
        raise ValueError(sys.argv[1])
