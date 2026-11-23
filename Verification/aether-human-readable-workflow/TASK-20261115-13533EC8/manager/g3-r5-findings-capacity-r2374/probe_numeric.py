"""Exercise selected Task bounds and the existing recovery route in a detached fixture."""

from copy import deepcopy
import json
import os
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import fixture_tools as ft


TASK_PROVIDER = '.agents/skills/agent-task/scripts/task_state.py'
ARTIFACT_CAP = 250_000
ORDINARY_CAP = 1_000_000


def control_limits(owner, root, folder, task, policy, candidate):
    state_max = candidate['state_bound_bytes']
    intent_max = candidate['intent_bound_bytes']
    assert owner.state_capacity(task, folder) == owner.orch._EDITION_TASK_BYTES == state_max
    assert owner.MAX_JSON_BYTES == owner.MAX_PAYLOAD_BYTES == ORDINARY_CAP
    assert policy['intent_max_bytes'] == intent_max
    anchor_path = candidate['exact_anchor']
    anchor, anchor_text = owner.decode_json_file((root/anchor_path).read_bytes(), root/anchor_path, 'fixture anchor')
    assert ft.digest(anchor_text.encode()) == policy['admitted_sha256']
    assert owner.state_capacity(anchor, folder) == state_max
    assert not owner.validate_state_shape(anchor, folder, anchor_text)
    selected = policy['successor']
    for name in ('predecessor', 'evidence_predecessor'):
        assert ft.ref(root, selected[name]['path']) == selected[name]
    refusals = {}
    for field, value in (('writer', '/fixture-other'), ('execution_id', 'OTHER-EXECUTION'),
                         ('generation', 2), ('manager_id', 'other-manager')):
        changed = deepcopy(task)
        changed['orchestration'][field] = value
        refusals['detached_'+field] = ft.refused(owner.state_capacity, 'TASK_CAPACITY_ANCESTRY', changed, folder)
    changed = deepcopy(task)
    changed['orchestration']['events'][0]['event_id'] = 'changed-fixture-prefix'
    refusals['protected_event_prefix'] = ft.refused(owner.state_capacity, 'TASK_CAPACITY_ANCESTRY', changed, folder)
    changed = deepcopy(anchor)
    changed['current_summary'] = 'Changed isolated anchor control.'
    refusals['changed_anchor'] = ft.refused(owner.state_capacity, 'TASK_CAPACITY_PREIMAGE', changed, folder)
    exact = b'{"x":"' + b'Q' * (ORDINARY_CAP - 8) + b'"}'
    ordinary = root/'ordinary.json'
    ordinary.write_bytes(exact)
    assert len(owner.read_json_file(ordinary, 'ordinary fixture')[1].encode()) == ORDINARY_CAP
    assert len(owner.parse_json_bytes(exact, 'ordinary request')['x']) == ORDINARY_CAP - 8
    with ft.swapped_file(ordinary, exact + b' '):
        refusals['ordinary_file_plus_one'] = ft.refused(owner.read_json_file, 'JSON_TOO_LARGE', ordinary, 'ordinary fixture')
    refusals['ordinary_request_plus_one'] = ft.refused(owner.parse_json_bytes, 'PAYLOAD_TOO_LARGE', exact+b' ', 'ordinary request')
    refusals['ordinary_state'] = ft.refused(owner.task_json_text, 'ORCH_STATE_LIMIT', task, root/'Tasks/Ordinary')
    ordinary_intent = {'x': 'Q' * (ORDINARY_CAP - 9)}
    assert len(owner.transaction_intent_text(ordinary_intent).encode()) == ORDINARY_CAP
    ordinary_intent['x'] += 'Q'
    refusals['ordinary_intent_plus_one'] = ft.refused(owner.transaction_intent_text, 'ORCH_INTENT_LIMIT', ordinary_intent)
    evidence = root/'direct-evidence.bin'
    evidence.write_bytes(b'X' * ARTIFACT_CAP)
    ref = ft.ref(root, evidence.name)
    assert owner.orch.evidence(ref, root) is None
    owner.orch.evidence_list([ref] * 200)
    refusals['evidence_count_plus_one'] = ft.refused(owner.orch.evidence_list, 'ORCH_EVIDENCE', [ref] * 201)
    with ft.swapped_file(evidence, b'X' * (ARTIFACT_CAP + 1)):
        refusals['evidence_plus_one'] = ft.refused(owner.orch.evidence, 'ORCH_FILE', ft.ref(root, evidence.name), root)
    path = root/candidate['new_policy']
    with ft.swapped_file(path, path.read_bytes()+b' '):
        refusals['policy_pin'] = ft.refused(owner.capacity_policy, 'TASK_CAPACITY_POLICY', folder)
    task_file = folder/'task.json'
    padded = ft.padded_state(owner, task, state_max)
    text = owner.task_json_text(padded, folder).encode()
    assert len(text) == state_max
    with ft.swapped_file(task_file, text):
        assert len(owner.read_task_json(folder)[1].encode()) == state_max
    padded['orchestration']['blockers'][-1] += 'Q'
    refusals['state_write_plus_one'] = ft.refused(owner.task_json_text, 'ORCH_STATE_LIMIT', padded, folder)
    with ft.swapped_file(task_file, owner.task_json_encoding(padded).encode()):
        refusals['state_read_plus_one'] = ft.refused(owner.read_task_json, 'JSON_TOO_LARGE', folder)
    return refusals


def recover(owner, root, folder, state, candidate):
    state_max = candidate['state_bound_bytes']
    intent_max = candidate['intent_bound_bytes']
    manager = candidate['manager_assignment']
    auth = {'actor': candidate['manager'], 'execution_id': candidate['execution'], 'generation': candidate['generation']}
    task_path = folder/'task.json'
    padded = ft.padded_state(owner, state, state_max-4000)
    preimage = owner.task_json_text(padded, folder).encode()
    owner.atomic_write_text(task_path, preimage.decode())
    path = Path(candidate['manager_work'])/'fixture-g3-capacity-artifact.bin'
    artifact = ft.save(root, str(path), b'A' * 249_000)
    body = {
        'event': {'event_id': 'fixture-g3-correction-capacity-recovery', 'kind': 'artifact.register',
                  'data': {'artifact_id': 'fixture-g3-capacity-asset', 'assignment_id': manager,
                           'source_path': str(path)}, **auth},
        'response': ft.response('Combined interruption fixture. ' + 'Q' * 7032),
    }
    tasks = root/'Tasks'
    revision = state['revision']
    os.environ['TASK_STATE_FAULT'] = 'after_response_publish'
    try:
        owner.response_transaction('orchestrate', root, tasks, candidate['task'], revision, body)
    except owner.TaskError as error:
        assert error.code == 'TRANSACTION_INCOMPLETE' and error.recovery_required, error.finding()
        assert error.details['canonical_core_committed'] is False
        assert 'after_response_publish' in error.details['diagnostic']
        interrupted = error.details
    else:
        raise AssertionError('The actual owner never reached the isolated interruption boundary.')
    finally:
        del os.environ['TASK_STATE_FAULT']
    operation = interrupted['operation_id']
    intent_path = tasks/'.tmp'/(operation+'.json')
    intent, raw = owner.read_transaction_intent(intent_path, tasks)
    intent_size = len(raw.encode())
    postimage = owner.task_json_text(intent['planned_state'], folder).encode()
    assert state_max-10_000 <= len(postimage) <= state_max
    assert intent_max-20_000 <= intent_size <= intent_max
    assert intent_size - len(postimage) > 341_654
    assert task_path.read_bytes() == preimage and ft.digest(preimage) == intent['pre_state_sha256']
    assert ft.digest(Path(interrupted['response_path']).read_bytes()) == intent['response_sha256']
    assert ft.digest((folder/intent['artifacts'][0]['path']).read_bytes()) == artifact['sha256']
    frozen = ft.save(root, 'interrupted-intent.json', raw.encode())
    boundary = deepcopy(intent)
    boundary['response_content'] += 'Q' * (intent_max - intent_size)
    boundary['response_sha256'] = ft.digest(boundary['response_content'].encode())
    exact = owner.transaction_intent_text(boundary, folder)
    control = intent_path.with_name('TXN-'+'e'*32+'.json')
    try:
        control.write_text(exact)
        parsed, body = owner.read_transaction_intent(control, tasks)
        assert parsed == boundary and len(body.encode()) == intent_max
        boundary['response_content'] += 'Q'
        boundary['response_sha256'] = ft.digest(boundary['response_content'].encode())
        plus_write = ft.refused(owner.transaction_intent_text, 'ORCH_INTENT_LIMIT', boundary, folder)
        control.write_text(json.dumps(boundary, ensure_ascii=False, separators=(',', ':'))+'\n')
        plus_read = ft.refused(owner.read_transaction_intent, 'JSON_TOO_LARGE', control, tasks)
    finally:
        control.unlink()
    refuses = {'write_plus_one': plus_write, 'read_plus_one': plus_read}
    for field, value in (('actor', '/fixture-other'), ('execution_id', 'OTHER-EXECUTION'),
                         ('generation', 2), ('post_state_sha256', '0'*64)):
        refuses[field] = ft.refused(owner.transaction_intent_text, 'TASK_CAPACITY_INTENT', {**intent, field: value}, folder)
    receipt = owner.reconcile_transaction(root, tasks, candidate['task'], revision, operation, actor_payload=auth)
    retry = owner.reconcile_transaction(root, tasks, candidate['task'], revision, operation, actor_payload=auth)
    assert receipt['status'] == 'transaction_reconciled' and receipt['revision_after'] == revision+1
    assert retry['status'] == 'already_reconciled' and not intent_path.exists()
    new_state, new_text = ft.state_here(owner, folder)
    assert new_text.encode() == postimage and ft.digest(postimage) == intent['post_state_sha256']
    old = state['orchestration']
    new = new_state['orchestration']
    assert new['events'][:-1] == old['events'] and new['history'] == old['history']
    for field in ('assignments', 'subtasks', 'results', 'candidates', 'reviews', 'syntheses', 'acceptances'):
        assert new[field] == old[field], field
    assert all(new['artifacts'][key] == item for key, item in old['artifacts'].items())
    return {'state_bytes': len(postimage), 'intent_bytes': intent_size, 'artifact_bytes': 249_000,
            'fault': 'after_response_publish', 'intent': frozen, 'intent_refusals': refuses,
            'recovery': receipt['status'], 'retry': retry['status'], 'revision_before': revision,
            'revision_after': receipt['revision_after'], 'reopened_state_sha256': ft.digest(postimage),
            'original_event_count': len(old['events']), 'unchanged_result_count': len(old['results']),
            'receipt_sha256': ft.digest(Path(receipt['reconciliation_receipt']).read_bytes())}


def main():
    root = Path.cwd()
    run = json.loads((root/'fixture-config.json').read_bytes())
    candidate = run['candidate']
    live = Path(run['known_live_task'])
    try:
        live.read_bytes()
    except PermissionError:
        pass
    else:
        raise AssertionError('The detached process could read the exact live Task.')
    owner = ft.load_provider(root/TASK_PROVIDER, 'numeric_candidate_task_provider')
    folder = (root/run['task_path']).parent
    state, raw = ft.state_here(owner, folder)
    assert state['revision'] == candidate['frozen_revision'] and ft.digest(raw.encode()) == candidate['frozen_snapshot']['sha256']
    policy = owner.capacity_policy(folder)
    refusals = control_limits(owner, root, folder, state, policy, candidate)
    print(json.dumps({'phase': 'exact_boundary_readbacks', 'refusals': refusals}), flush=True)
    archived = owner.retained_task_verifications(state, folder)
    assert archived[0]['revision'] == 1386 and len(archived[1]) == 88
    response_count = len(list((folder/'responses').iterdir()))
    assert response_count == state['response_count']
    recovery = recover(owner, root, folder, state, candidate)
    print(json.dumps({'result': 'passed', 'candidate': run['candidate_sha256'],
                      'state_max': policy['state_max_bytes'], 'intent_max': policy['intent_max_bytes'],
                      'archived_revision': archived[0]['revision'], 'archived_selected': len(archived[1]),
                      'exact_response_count': response_count, 'recovery': recovery}, sort_keys=True), flush=True)


if __name__ == '__main__':
    main()
