"""Record actual Geometry role reads and release the exact independently admitted work."""

from datetime import datetime, timedelta, timezone
import json
from pathlib import Path
import subprocess
import sys

from inspect_foundations_public_proof import log_rows
from prepare_geometry import PLAN, SID, UNIT, load, rel
from task_operations import ACTOR, MANAGER, ROOT, TASK, artifact, encoded, event, keep, read, ref, state


def contract(slot):
    return ref(MANAGER / f'G6-GEOMETRY-{slot}-contract.json')


def record_spawn(slot):
    details = load(contract(slot))
    native = details['native_id']
    short_name = native.rsplit('/', 1)[-1]
    calls, selected = {}, None
    for row, checksum in log_rows('01a1cbbd-d550-7bb3-ba1d-9a705137b449'):
        item = row.get('payload', {})
        call_id = item.get('call_id')
        if item.get('type') == 'function_call' and (item.get('namespace'), item.get('name')) == ('collaboration', 'spawn_agent'):
            args = json.loads(item['arguments'])
            if args.get('task_name') == short_name:
                assert args.get('fork_turns', 'all') == 'all' and not {'model', 'reasoning_effort'} & set(args)
                calls[call_id] = checksum
        if item.get('type') == 'function_call_output' and call_id in calls:
            result = json.loads(item['output'])
            assert result == {'task_name': native} and selected is None
            selected = {'receipt': {'tool': 'collaboration.spawn_agent', 'result': result},
                        'native_call_row_sha256': calls[call_id], 'native_output_row_sha256': checksum}
    assert selected is not None
    task = state()
    aid = details['assignment_id']
    assert task['orchestration']['assignments'][aid]['state'] == 'reserved'
    observed = keep(f'{aid}-native-launch-r{task["revision"]}.json', encoded(selected))
    event(task['revision'], 'assignment.receipt', {'assignment_id': aid, 'receipt': selected['receipt']},
          f'Recorded the actual native Geometry {slot} launch.', f'Exact native spawn receipt SHA-256 {observed["sha256"]}.',
          'Record both exact paired role and input reads before release.')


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
    if details['function'] == 'reviewer':
        assert ack['mapped_candidate_sha256'] == details['mapped_candidate']['sha256']
    if details['function'] == 'senior':
        for field in ('current_candidates', 'passing_reviews', 'previous_candidates', 'previous_reviews',
                      'previous_first_assessments', 'correction_packets'):
            assert ack[field] == {key: value['sha256'] for key, value in details[field].items()}
        assert ack['board_snapshot_sha256'] == details['board_snapshot']['sha256']
    if details['function'] == 'implementer':
        assert ack['acceptance_id'] == a['acceptance_id'] == details['acceptance_id']
        assert ack['synthesis_sha256'] == details['synthesis']['sha256']
        assert ack['source_selection_sha256'] == details['source_selection']['sha256']
        assert ack['selected_source_digests'] == {path: row['source']['sha256'] for path, row in details['selected_sources'].items()}
        assert ack['preimages_absent'] == len(details['selected_sources']) == 15
    assert ack['read_only'] and not ack['failed_reads']
    evidence = keep(f"{details['assignment_id']}-verified-ready.json", encoded({'native_ready': ack, 'observed': inspect_identity(ack)}))
    data = {'assignment_id': details['assignment_id'], 'role_reads': {'agents_sha256': ack['agents_sha256'], 'role_sha256': ack['role_sha256'],
            'evidence': f"Actual paired role reads, identical Geometry packet and direct native gpt-6.1-sol/max receipt at {evidence['path']} SHA-256 {evidence['sha256']}."}}
    next_step = {
        'senior': 'Confirm the current senior lease and release only the exact passed pair.',
        'implementer': 'Confirm the current accepted source and native delivery lease for the distinct implementer.',
    }.get(details['function'], 'Complete both exact admissions and pre-work collaboration checkpoints on the shared fixed Task head.')
    event(task['revision'], 'assignment.reads', data, f'Recorded the exact current Geometry {slot} role and common-input reads.',
          f'Direct native settings and exact READY evidence SHA-256 {evidence["sha256"]}.',
          next_step)


def owner_admission(review=False):
    sys.path.insert(0, str(ROOT / 'tools/physics'))
    import source_records

    task, task_ref, plan_ref = state(), ref(TASK), ref(PLAN)
    o = task['orchestration']
    baseline = artifact(task, 'baseline_' + o['subtasks'][SID]['digest'])
    policy, common, memory = load(baseline)['inputs']
    current = load(common)
    plan = load(plan_ref)
    unit = next(row for row in plan['tasks'] if row['task_id'] == UNIT)
    assert plan['status'] == unit['status'] == 'in_progress'
    assert {k: unit[k] for k in current['original_unit']} == current['original_unit']
    assert [row for row in plan['requirements'] if row['requirement_id'] in unit['requirement_ids']] == current['requirements']
    slots = {}
    for slot in (('RA', 'RB') if review else ('A', 'B')):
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
        if review:
            candidate = details['mapped_candidate']
            read(candidate)
            slots[slot]['mapped_candidate'] = candidate
    command = [sys.executable, '-B', str(ROOT / '.agents/skills/collaborate/scripts/collaborate.py'), '--project-root', str(ROOT),
               '--task-path', task_ref['path'], '--assignment', o['manager_id'], '--actor', ACTOR, '--execution', o['execution_id'],
               '--generation', str(o['generation']), '--policy-path', policy['path'], '--policy-sha256', policy['sha256'],
               'digest', '--subtask', SID, '--items', '20']
    result = subprocess.run(command, cwd=ROOT, capture_output=True, check=False)
    board = json.loads(result.stdout)
    prefix = 'geometry-review' if review else 'geometry'
    board_ref = keep(f"{prefix}-manager-board-r{task['revision']}.json", result.stdout)
    assert result.returncode == 0 and board['version'] == 1 and board['remaining'] == 0 and board['checkpoint'], (board, result.stderr)
    assert ref(TASK) == task_ref and ref(PLAN) == plan_ref
    evidence = keep(f"{prefix}-manager-admission-r{task['revision']}.json", encoded({
        'status': 'current_exact_both_mapped_reviewer_leases' if review else 'current_exact_both_solver_leases', 'at': datetime.now(timezone.utc).isoformat(),
        'task': task_ref, 'revision': task['revision'], 'plan': plan_ref, 'baseline': baseline, 'policy': policy,
        'common': common, 'historical_frozen_plan': current['plan_boundary'], 'slots': slots, 'manager_board': board_ref,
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


def review_release(admission_path):
    admitted_ref = ref(admission_path)
    admitted = load(admitted_ref)
    assert admitted['status'] == 'current_exact_both_mapped_reviewer_leases'
    assert ref(TASK) == admitted['task'] and ref(PLAN) == admitted['plan']
    results = {}
    for slot, row in admitted['slots'].items():
        details = load(row['contract'])
        target = row['mapped_candidate']
        assert target == details['mapped_candidate']
        release_dir = ROOT / details['release_directory']
        release_dir.mkdir(parents=True, exist_ok=True)
        file = release_dir / f"geometry-mapped-review-release-r{admitted['revision']}.json"
        release = {
            'kind': 'substantive_geometry_mapped_review_release', 'task': admitted['task'], 'revision': admitted['revision'],
            'plan': admitted['plan'], 'binding': row['binding'], 'baseline': admitted['baseline'], 'common_packet': admitted['common'],
            'policy': admitted['policy'], 'contract': row['contract'], 'manager_admission': admitted_ref,
            'mapped_candidate': target, 'mapped_candidate_id': details['mapped_candidate_id'],
            'criteria': details['criteria'], 'writes': details['writes'],
            'release': 'Verify your current admitted scope and retain a current Task admission. Run your before-start and before-shared-interface board checkpoints before substantive review. Review only the exact mapped candidate and its referenced evidence. Retain your independent first assessment before other verdicts. Return exact criterion findings and observed native, visual and process evidence. Use the existing four participant checkpoints and stop at the mapped handoff.',
        }
        with file.open('xb') as stream:
            stream.write(encoded(release))
        results[slot] = ref(file)
    print(json.dumps(results), flush=True)


def senior_release():
    sys.path.insert(0, str(ROOT / 'tools/physics'))
    from source_records import admitted_scope
    from geometry_initial_stop import latest_roster

    task, task_ref, plan_ref = state(), ref(TASK), ref(PLAN)
    o = task['orchestration']
    contract_ref = contract('SEN')
    details = load(contract_ref)
    aid = details['assignment_id']
    assignment = o['assignments'][aid]
    assert assignment['state'] == 'active' and assignment['native_receipt'] and assignment['role_reads']
    observed = latest_roster()
    assert any(row['agent_name'] == details['native_id'] and row['agent_status'] == 'running'
               for row in observed['receipt']['result']['agents'])
    binding = {'task_path': task_ref['path'], 'assignment': aid, 'actor': details['native_id'],
               'execution': o['execution_id'], 'generation': o['generation']}
    scope = admitted_scope(binding)
    assert scope == ROOT / details['work']
    for value in [*details['current_candidates'].values(), *details['passing_reviews'].values(),
                  *details['previous_reviews'].values(), details['board_snapshot'], *details['material_messages']]:
        read(value)
    ready = ref(MANAGER / f'{aid}-verified-ready.json')
    release_dir = ROOT / details['release_directory']
    release_dir.mkdir(parents=True, exist_ok=True)
    name = release_dir / f'geometry-senior-admission-r{task["revision"]}.json'
    admitted = keep(name.relative_to(MANAGER), encoded({
        'status': 'current_exact_geometry_senior', 'task': task_ref, 'plan': plan_ref, 'binding': binding,
        'scope': rel(scope), 'contract': contract_ref, 'actual_roster': observed, 'ready': ready,
        'current_candidates': details['current_candidates'], 'passing_reviews': details['passing_reviews'],
        'current_board': details['current_board'], 'board_snapshot': details['board_snapshot'],
    }))
    path = release_dir / f'geometry-senior-release-r{task["revision"]}.json'
    handoff = f"{details['work']}/round1/GEOMETRY-SEN-R1-SYNTHESIS-HANDOFF.json"
    with path.open('xb') as stream:
        stream.write(encoded({'kind': 'current_exact_geometry_senior_release', 'task': task_ref, 'plan': plan_ref,
          'binding': binding, 'baseline': details['baseline'], 'policy': details['policy'], 'contract': contract_ref,
          'current_admission': admitted, 'current_candidates': details['current_candidates'],
          'passing_reviews': details['passing_reviews'], 'work': details['work'], 'handoff': handoff,
          'release': 'Verify your current scope, immutable retained Task and scoped board checkpoints. Synthesize the exact passed pair and all prior findings, using only the assigned work root and the existing current owners. Return the exact stopped proposal with all material and claim dispositions.'}))
    assert ref(TASK) == task_ref and ref(PLAN) == plan_ref
    print(json.dumps({'admission': admitted, 'release': ref(path), 'handoff': handoff}), flush=True)


def implementation_release(current_ready=None):
    sys.path.insert(0, str(ROOT / 'tools/physics'))
    from source_records import admitted_scope
    from geometry_initial_stop import latest_roster

    task, task_ref, plan = state(), ref(TASK), ref(PLAN)
    o = task['orchestration']
    contract_ref = contract('IMPL')
    details = load(contract_ref)
    aid = details['assignment_id']
    assignment = o['assignments'][aid]
    assert assignment['state'] == 'active' and assignment['native_receipt'] and assignment['role_reads']
    assert assignment['acceptance_id'] == details['acceptance_id'] and assignment['fit']['writes'] == details['writes']
    assert all(path in assignment['fit']['reads'] for path in details['selected_sources'] if path.endswith('.typ'))
    observed = latest_roster()
    assert any(row['agent_name'] == details['native_id'] and row['agent_status'] == 'running'
               for row in observed['receipt']['result']['agents'])
    binding = {'task_path': task_ref['path'], 'assignment': aid, 'actor': details['native_id'],
               'execution': o['execution_id'], 'generation': o['generation']}
    scope = admitted_scope(binding)
    assert scope == ROOT / details['work']
    for destination, row in details['selected_sources'].items():
        assert row['preimage'] == {'state': 'absent'}
        assert not (ROOT / destination).exists() and not (ROOT / destination).is_symlink()
        read(row['source'])
    release_dir = ROOT / details['release_directory']
    release_dir.mkdir(parents=True, exist_ok=True)
    name = release_dir / f'geometry-implementation-admission-r{task["revision"]}.json'
    admitted = keep(name.relative_to(MANAGER), encoded({
        'status': 'exact_current_accepted_geometry_source_lease', 'task': task_ref, 'plan': plan, 'binding': binding,
        'scope': rel(scope), 'contract': contract_ref, 'actual_roster': observed,
        'ready': current_ready or ref(MANAGER / f'{aid}-verified-ready.json'), 'acceptance': details['acceptance_id'],
        'synthesis': details['synthesis'], 'sources': details['selected_sources'],
    }))
    path = release_dir / f'geometry-implementation-source-release-r{task["revision"]}.json'
    handoff = f"{details['work']}/round1/GEOMETRY-IMPL-R1-SOURCE-HANDOFF.json"
    with path.open('xb') as stream:
        stream.write(encoded({'kind': 'exact_current_geometry_source_implementation_release', 'task': task_ref, 'plan': plan,
          'binding': binding, 'baseline': details['baseline'], 'policy': details['policy'], 'contract': contract_ref,
          'current_admission': admitted, 'acceptance': details['acceptance_id'], 'synthesis': details['synthesis'],
          'selected_sources': details['selected_sources'], 'work': details['work'], 'handoff': handoff,
          'release': 'Install the exact selected source bytes with absent preimages. Use the qualified native delivery owner to build the integrated Typst draft from the canonical source. Inspect all actual pages, verify labels and current correspondence, and preserve the explicit draft and proof statuses. Return an exact stopped source-and-delivery handoff. The independent target remains a separate input for public proof.'}))
    assert ref(TASK) == task_ref and ref(PLAN) == plan
    print(json.dumps({'admission': admitted, 'release': ref(path), 'handoff': handoff}), flush=True)


if __name__ == '__main__':
    if sys.argv[1] == 'reads':
        record_reads(sys.argv[2], json.load(sys.stdin))
    elif sys.argv[1] == 'spawn-receipt':
        record_spawn(sys.argv[2])
    elif sys.argv[1] == 'admit':
        owner_admission()
    elif sys.argv[1] == 'admit-review':
        owner_admission(review=True)
    elif sys.argv[1] == 'release':
        release(sys.argv[2])
    elif sys.argv[1] == 'release-review':
        review_release(sys.argv[2])
    elif sys.argv[1] == 'release-senior':
        senior_release()
    elif sys.argv[1] == 'release-implementation':
        implementation_release()
    else:
        raise ValueError(sys.argv[1])
