"""Preserve the first reviewer stops and rebind unchanged solver evidence."""

from copy import deepcopy
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import sys

from collect_dynamics_candidates import process_identities
from collect_geometry_reviews import put
from dynamics_solver_admission import aid, contract
from geometry_admission import inspect_identity
from geometry_assignment import TOOLS
from geometry_board import preserve
from geometry_initial_stop import latest_roster
from geometry_integration_release import last_stop
from geometry_manuscript_corrections import sent
from inspect_foundations_public_proof import log_rows
from prepare_geometry import PLAN, deduplicate, load, rel
from prepare_relativistic import SID
from task_operations import ACTOR, ASSIGNMENT, MANAGER, ROOT, TASK, TASK_DIR, artifact, read, ref, state, task_state


EDITION = 'ISOLATED'
EXPOSURE = 'relativistic-review-inherited-context-stop-r2058.json'
PREPARED = 'relativistic-review-isolation-revalidation-prepared.json'
BOUND = 'relativistic-review-isolation-revalidation-bound.json'
POLICY_ID = 'G6-POLICY-RELATIVISTIC-ISOLATED'
EXPOSURES = {
    'RA': ('01a1d258-7287-7943-b2a1-a2f606c18f17', '01a1d258-72f6-78b2-b36e-005648d1be20',
           'f5a9ff766a75d7b90c88586ec78b3eaf011e246b11d5f695dd1178ed5decac78',
           'Inherited B draft and export evidence, including an oversized declaration diagnostic. No peer manuscript text or verdict observed.'),
    'RB': ('01a1d258-9fa6-7d33-ac2e-a252b73f749a', '01a1d258-a00d-7a41-a846-7a027455efc9',
           'ea68b05ba929761c800e407431fa5a4832ab5ee07f599c7d3689099dd85a1820',
           'Inherited exact A theorem and proof body and related source and draft metadata. No peer verdict observed.'),
}


def identity(native, thread, turn):
    return inspect_identity({'native_id': native, 'thread_id': thread, 'turn_id': turn,
                             'model': 'gpt-6.1-sol', 'effort': 'max'})


def verify_isolated_context(ack, native):
    attestation = ack['context_isolation']
    assert attestation == {'fork': 'none', 'inherited_parent_history': False,
                           'peer_candidate_or_verdict_seen': False, 'prior_project_conversation_visible': False}
    path, = Path('/Users/alex.omegapy/.codex/sessions').glob(f'????/??/??/{native["source"]}')
    first_rows, envelopes, turn, session = [], [], None, None
    with path.open('rb') as stream:
        for raw in stream:
            row = json.loads(raw)
            payload = row['payload']
            if row['type'] == 'session_meta' and payload['id'] == native['thread_id']:
                session = hashlib.sha256(raw).hexdigest()
            if row['type'] == 'turn_context' and payload['turn_id'] == native['turn_id']:
                turn = hashlib.sha256(raw).hexdigest()
            if row['type'] == 'response_item' and payload.get('type') in ('function_call', 'custom_tool_call'):
                assert session and turn
                break
            if row['type'] == 'response_item' and payload.get('type') == 'message' and payload.get('role') == 'user':
                text = ' '.join(item.get('text', '') for item in payload.get('content', []))
                first_rows.append((text, hashlib.sha256(raw).hexdigest()))
            if row['type'] == 'response_item' and payload.get('type') == 'agent_message':
                assert (payload['author'], payload['recipient']) == (ACTOR, native['native_id'])
                envelopes.append(hashlib.sha256(raw).hexdigest())
    assert session and turn and len(envelopes) == 1 and len(first_rows) == 1
    assert all(text.lstrip().startswith('# AGENTS.md instructions') for text, _ in first_rows)
    native_calls = []
    for row, checksum in log_rows(native['parent_thread_id']):
        payload = row['payload']
        if (payload.get('namespace'), payload.get('name')) == ('collaboration', 'spawn_agent'):
            args = json.loads(payload['arguments'])
            if args.get('task_name') == native['native_id'].rsplit('/', 1)[-1]:
                assert args['fork_turns'] == 'none' and not {'model', 'reasoning_effort'} & set(args)
                native_calls.append(checksum)
    spawn, = native_calls
    return {'spawn_call_sha256': spawn, 'session_meta_sha256': session, 'turn_context_sha256': turn,
            'pre_tool_user_context_row_sha256': [checksum for _, checksum in first_rows],
            'pre_tool_native_launch_envelope_sha256': envelopes[0], 'exact_contract_sha256': ack['contract_sha256'],
            'recipient_attestation': attestation}


def reconcile():
    task = state()
    path = MANAGER / EXPOSURE
    if path.exists():
        exposure = ref(path)
        checked = load(exposure)
    else:
        assert task['revision'] == 2058
        roster = latest_roster()
        status = {row['agent_name']: row['agent_status'] for row in roster['receipt']['result']['agents']}
        assert status['/root'] == status[ACTOR] == 'running'
        reviewers = {}
        for slot, (thread, turn, final_row, description) in EXPOSURES.items():
            old = task['orchestration']['assignments'][aid(slot, SID)]
            assert old['state'] == 'active' and old['native_receipt'] and old['role_reads'] is None
            native = identity(old['native_id'], thread, turn)
            stop = last_stop(old['native_id'], native)
            assert set(status[old['native_id']]) == {'completed'}
            work = ROOT / old['fit']['writes'][0]
            assert not work.exists() or not any(item.is_file() for item in work.rglob('*'))
            reviewers[slot] = {'assignment': old['assignment_id'], 'contract': contract(slot, SID), 'native': native,
                               'stop': stop, 'final_scope_report_row_sha256': final_row, 'inherited_exposure': description,
                               'initiated_peer_reads': 0, 'review_verdicts': 0, 'work_files': 0, 'native_work': 0}
        assert not [row for row in task['orchestration']['reviews'].values() if row['assignment_id'] in {
            old['assignment'] for old in reviewers.values()}]
        checked = {'task': ref(TASK), 'plan': ref(PLAN), 'actual_roster': roster, 'reviewers': reviewers,
                   'parent_scope_rows': {
                       'combined_evidence_output': 'e642f6c2a9c1fe339032de73ebf92b25067608e9acf1ff86f099527570184ea9',
                       'A_Lean_source_output': '79a1b3d71f9b92db57568119f23fc048f3b5ee4c40e22d0b20695e6003500b53'},
                   'decision': 'Replace both instances before substantive review. Retain exact original candidate evidence and logical mappings.'}
        exposure = preserve(EXPOSURE, checked)
    assert checked['plan'] == ref(PLAN)
    for slot, observed in checked['reviewers'].items():
        assignment = observed['assignment']
        if task['orchestration']['assignments'][assignment]['state'] == 'active':
            task = put(task, 'assignment.observe', {'assignment_id': assignment,
                'receipt': checked['actual_roster']['receipt'], 'changes': [exposure]},
                f'Reconciled the actual stopped Relativistic reviewer {slot} bootstrap.',
                f'Exact native stop and inherited-context exposure record SHA-256 {exposure["sha256"]}.',
                'Preserve the sealed candidate and replace the affected reviewer instance.')
        if task['orchestration']['assignments'][assignment]['state'] == 'completed':
            task = put(task, 'assignment.revoke', {'assignment_id': assignment,
                'reason': f'The stopped reviewer inherited peer candidate evidence before its first review. Exact stop and exposure SHA-256 {exposure["sha256"]}.'},
                f'Revoked Relativistic reviewer {slot} after the actual native stop.',
                'No assessment, substantive release or native work exists for this instance.',
                'Retain the logical slot and assign an isolated replacement under the exact selected settings.')
        assert task['orchestration']['assignments'][assignment]['state'] == 'revoked'
    print(json.dumps({'task': ref(TASK), 'revision': task['revision'], 'exposure': exposure}), flush=True)


def stage():
    task = state()
    o = task['orchestration']
    old = o['subtasks'][SID]
    baseline = deepcopy(old['baseline'] if old['round'] == 1 else old['versions'][-1]['baseline'])
    assert not task_state.orch.unresolved(o, manager=False) and not old['active_conflicts']
    assert all(o['assignments'][aid(slot, SID)]['state'] == 'revoked' for slot in ('RA', 'RB'))
    predecessor, common, memory = baseline['inputs']
    previous = load(predecessor)
    policy = deepcopy(previous)
    for slot in ('RA', 'RB'):
        original = aid(slot, SID)
        replacement = original + '-' + EDITION
        entry = policy['participants'].pop(original)
        entry['namespace'] = rel(TASK_DIR / 'artifacts/orchestration/work' / replacement / 'collaboration')
        policy['participants'][replacement] = entry
        audience = policy['subtasks'][SID]['audience']
        audience[audience.index(original)] = replacement
    for entry in previous['participants'].values():
        namespace = ROOT / entry['namespace']
        assert not any(item.is_file() for group in ('messages', 'receipts') for item in (namespace / group).glob('*.json'))
    staged = preserve('relativistic-isolated-review-policy.json', policy)
    if POLICY_ID not in o['artifacts']:
        task = put(task, 'artifact.register', {'artifact_id': POLICY_ID, 'assignment_id': ASSIGNMENT, 'source_path': staged['path']},
            'Registered the exact collaboration policy for the isolated replacement reviewers.',
            f'Only the two replacement participant IDs and their fixed namespaces change. SHA-256 {staged["sha256"]}.',
            'Rebind the same scientific inputs and two original solver artifacts to the revised collaboration baseline.')
    selected_policy = artifact(task, POLICY_ID)
    if old['round'] == 1:
        baseline['inputs'] = [selected_policy, common, memory]
        task = put(task, 'subtask.revise', {'subtask_id': SID, 'baseline': baseline,
            'reason': 'Replace both stopped reviewer instances exposed to peer evidence in inherited context. Keep science, criteria, team slots and scopes exact.'},
            'Bound the unchanged Relativistic Recovery scientific packet to the isolated reviewer policy.',
            f'Existing policy and exact exposure are retained. Current policy SHA-256 {selected_policy["sha256"]}.',
            'Obtain each original solver’s same-native evidence-backed revalidation without redoing scientific work.')
    o = task['orchestration']
    current = o['subtasks'][SID]
    assert current['round'] == 2 and current['baseline']['inputs'] == [selected_policy, common, memory]
    assert {k: v for k, v in current['baseline'].items() if k != 'inputs'} == {
        k: v for k, v in current['versions'][-1]['baseline'].items() if k != 'inputs'}
    exact_baseline = artifact(task, 'baseline_' + current['digest'])
    original_set = ref(MANAGER / 'relativistic-current-candidate-set-r2054.json')
    tasks = {}
    head, plan = ref(TASK), ref(PLAN)
    for slot in ('A', 'B'):
        assignment = aid(slot, SID)
        solver = o['assignments'][assignment]
        assert solver['state'] == 'completed' and solver['observations']
        cid = f'G6-CANDIDATE-{SID}-{slot}-R1'
        prior_candidate = load(original_set)['candidates'][cid]
        assert artifact(task, o['candidates'][cid]['artifact_id']) == prior_candidate
        previous_release = load(prior_candidate)['release']
        original = load(contract(slot, SID))
        scope, directory = original['work'], original['release_directory']
        packet = preserve(directory.removeprefix(rel(MANAGER) + '/') + '/relativistic-policy-revalidation-input.json', {
            'kind': 'unchanged_Relativistic_Recovery_candidate_revalidation', 'task_before_binding': head, 'plan': plan,
            'assignment': assignment, 'native': solver['native_id'], 'scope': scope, 'baseline': exact_baseline,
            'inputs': current['baseline']['inputs'], 'previous_release': previous_release,
            'candidate_id': cid, 'candidate': prior_candidate,
            'handoff': scope + '/round1/relativistic-policy-revalidation-handoff.json',
            'handoff_fields': ['task', 'plan', 'binding', 'packet', 'candidate', 'retained_admission',
                               'unchanged_selected_sources', 'unchanged_claim_dispositions', 'unchanged_formal_module_pairs',
                               'board_checkpoints', 'terminal'],
            'terminal_fields': ['task', 'plan', 'binding', 'new_native_runs', 'current_matching'],
            'operation': 'Reopen the exact own unchanged candidate and its source, formal, claim and draft records. Retain previous native runs. Do not modify or rebuild any candidate, source or proof. Perform the four new current board checkpoints and return exact revalidation and stopped-process evidence.',
        })
        context = deduplicate([exact_baseline, *current['baseline']['inputs'], contract(slot, SID), prior_candidate, previous_release, packet])
        old_participants = load(original['policy'])['participants']
        old_review_boards = {old_participants[aid(r, SID)]['namespace'] for r in ('RA', 'RB')}
        reads = list(dict.fromkeys([*[path for path in solver['fit']['reads'] if path not in old_review_boards],
                                    *[row['path'] for row in context], *[row['namespace'] for row in policy['participants'].values()]]))
        reads = [p for p in reads if not any(p != q and p.startswith(q.rstrip('/') + '/') for q in reads)]
        tasks[slot] = {'assignment': assignment, 'native': solver['native_id'], 'packet': packet, 'context': context,
                       'fit': {**solver['fit'], 'reads': reads}, 'previous_release': previous_release,
                       'candidate': prior_candidate, 'candidate_id': cid}
    prepared = preserve(PREPARED, {'task': head, 'plan': plan, 'prior_candidates': original_set, 'baseline': exact_baseline,
                                    'at': datetime.now(timezone.utc).isoformat(), 'actions': tasks})
    print(json.dumps({'prepared': prepared, 'actions': {slot: {key: value for key, value in action.items()
        if key in ('native', 'packet', 'context')} for slot, action in tasks.items()}}), flush=True)


def bind():
    task = state()
    prepared_ref = ref(MANAGER / PREPARED)
    prepared = load(prepared_ref)
    assert prepared['plan'] == ref(PLAN)
    assert task['orchestration']['subtasks'][SID]['digest'] == prepared['baseline']['sha256']
    roster = latest_roster()
    active = {row['agent_name'] for row in roster['receipt']['result']['agents'] if row['agent_status'] == 'running'}
    assert active == {'/root', ACTOR}
    for slot, action in prepared['actions'].items():
        origin = task['orchestration']['assignments'][action['assignment']]
        if origin['state'] == 'active':
            assert origin['context'] == action['context'] and origin['input_receipt']
            continue
        assert origin['state'] == 'completed' and origin['native_id'] == action['native']
        actual = sent(action['native'], prepared['at'])
        notice = preserve(f'relativistic-revalidation-{slot}-native-send.json', actual)
        runtime = preserve(f'relativistic-revalidation-{slot}-runtime.json', {'actual_roster': roster, 'sent': notice})
        inputs = {'tool': 'collaboration.send_message', 'native_id': action['native'],
                  'artifact_sha256s': [row['sha256'] for row in action['context']],
                  'evidence': f'Exact native send evidence SHA-256 {notice["sha256"]}; recipient verifies on wake.'}
        task = put(task, 'assignment.inputs', {'assignment_id': action['assignment'], 'role': origin['role'],
            'fit': action['fit'], 'runtime': {'tools': TOOLS, 'depth': 2, 'available_slots': 2, 'evidence': [runtime]},
            'context': action['context'], 'receipt': inputs, 'reason': 'Revalidate unchanged scientific candidate under the replacement reviewer policy.'},
            f'Bound original Relativistic solver {slot} to the exact unchanged-candidate revalidation.',
            f'Exact revalidation input SHA-256 {action["packet"]["sha256"]} and same native identity.',
            'Wake only the exact original solver to reopen its own retained evidence without any new proof or delivery work.')
    bound = preserve(BOUND, {'task': ref(TASK), 'revision': task['revision'], 'plan': ref(PLAN), 'prepared': prepared_ref})
    print(json.dumps({'bound': bound, 'task': ref(TASK), 'revision': task['revision']}), flush=True)


def collect_revalidation():
    sys.path.insert(0, str(ROOT / 'tools/physics'))
    from run_confined import native_processes
    from source_records import retained_scope

    task = state()
    bound_ref = ref(MANAGER / BOUND)
    bound = load(bound_ref)
    prepared = load(bound['prepared'])
    plan, fixed = bound['plan'], bound['revision']
    assert ref(PLAN) == plan
    o = task['orchestration']
    name = f'relativistic-isolated-revalidation-stop-r{fixed}.json'
    path = MANAGER / name
    if not path.exists():
        assert ref(TASK) == bound['task']
        roster = latest_roster()
        statuses = {row['agent_name']: row['agent_status'] for row in roster['receipt']['result']['agents']}
        now = native_processes()
        solvers = {}
        for slot, action in prepared['actions'].items():
            packet = load(action['packet'])
            path_ref = ref(packet['handoff'])
            receipt = load(path_ref)
            origin = o['assignments'][action['assignment']]
            assert receipt['task'] == bound['task'] and receipt['plan'] == plan
            assert receipt['packet'] == action['packet'] and receipt['candidate'] == action['candidate']
            assert receipt['binding'] == load(action['candidate'])['binding']
            retained = receipt['retained_admission']
            assert retained['sha256'] == bound['task']['sha256']
            assert retained_scope(receipt['binding'], retained) == ROOT / packet['scope']
            original = load(action['candidate'])
            for field in ('selected_sources', 'claim_dispositions', 'formal_module_pairs'):
                assert receipt['unchanged_' + field] == original[field]
            assert set(receipt['board_checkpoints']) == {
                'before_start', 'before_shared_interface', 'before_candidate_revision', 'before_final_handoff'}
            for item in receipt['board_checkpoints'].values():
                assert load(item)['remaining'] == 0
            terminal_entry = receipt['terminal']
            terminal = load(terminal_entry) if set(terminal_entry) == {'path', 'sha256'} else terminal_entry
            assert terminal['task'] == bound['task'] and terminal['plan'] == plan and terminal['binding'] == receipt['binding']
            assert terminal['new_native_runs'] == 0 and not terminal['current_matching']
            known = {*process_identities(terminal), *process_identities(load(original['terminal']))}
            assert not [(pid, start) for pid, start in known if pid in now and tuple(now[pid]['start']) == start]
            assert set(statuses[origin['native_id']]) == {'completed'}
            original_native = load(action['previous_release'])['native_identity']
            native = identity(origin['native_id'], original_native['thread_id'], terminal['native_turn_id'])
            stopped = last_stop(origin['native_id'], native)
            process_path = ROOT / packet['scope'] / f'round1/checkpoints/relativistic-policy-revalidation-process-check-r{fixed}.json'
            process_check = ref(process_path) if process_path.exists() else None
            if process_check is not None:
                prior_check = load(process_check)
                assert prior_check['task'] == bound['task'] and prior_check['packet'] == action['packet']
                assert not prior_check['current_matching']
            terminal_ref = terminal_entry if set(terminal_entry) == {'path', 'sha256'} else path_ref
            solvers[slot] = {'revalidation': path_ref, 'terminal': terminal_ref, 'process_check': process_check, 'native_stop': stopped,
                             'unchanged_candidate': action['candidate'], 'current_admission': retained}
        preserve(name, {'task': bound['task'], 'plan': plan, 'bound': bound_ref,
                        'actual_roster': roster, 'solvers': solvers})
    exact = ref(path)
    observed = load(exact)
    for slot, item in observed['solvers'].items():
        action = prepared['actions'][slot]
        assignment = action['assignment']
        if task['orchestration']['assignments'][assignment]['state'] != 'completed':
            changes = deduplicate([item['revalidation'], item['terminal'], exact, *([item['process_check']] if item['process_check'] else [])])
            task = put(task, 'assignment.observe', {'assignment_id': assignment,
                'receipt': observed['actual_roster']['receipt'], 'changes': changes},
                f'Reconciled the stopped originating Relativistic solver {slot} revalidation.',
                f'Exact unchanged science, current board and native terminal SHA-256 {item["revalidation"]["sha256"]}.',
                'Record the exact same candidate bytes in the new collaboration round.')
    current = task['orchestration']['subtasks'][SID]
    candidates = {}
    for slot, item in observed['solvers'].items():
        action = prepared['actions'][slot]
        previous_id = action['candidate_id']
        cid = f'G6-CANDIDATE-{SID}-{slot}-R2'
        if cid not in task['orchestration']['candidates']:
            prior = task['orchestration']['candidates'][previous_id]
            assert artifact(task, prior['artifact_id']) == item['unchanged_candidate']
            task = put(task, 'candidate.record', {'candidate_id': cid, 'assignment_id': action['assignment'],
                'artifact_id': prior['artifact_id'], 'baseline': current['digest'], 'round': current['round'],
                'supersedes': previous_id, 'findings': None,
                'revalidation': f'Originating same-native solver reopened unchanged scientific evidence under current policy; SHA-256 {item["revalidation"]["sha256"]}.'},
                f'Record the exact unchanged Relativistic candidate {slot} in the isolated-review round.',
                f'Original candidate SHA-256 {item["unchanged_candidate"]["sha256"]}; current revalidation SHA-256 {item["revalidation"]["sha256"]}.',
                'Release only the complete exact candidate set to its separately reserved isolated mapped reviewers.')
        candidates[cid] = item['unchanged_candidate']

    @task_state.orch.versioned
    def current_candidates(value):
        with task_state.orch.using_retained_verifications(task_state.retained_task_verifications(value, TASK_DIR)):
            return task_state.orch.candidate_set(value['orchestration'], SID, value, ROOT, TASK_DIR)

    assert set(current_candidates(task)) == set(candidates)
    result = preserve(f'relativistic-isolated-candidate-set-r{task["revision"]}.json', {
        'task': ref(TASK), 'plan': plan, 'round': current['round'], 'baseline': current['digest'],
        'candidates': candidates, 'revalidation': exact, 'prior_candidates': prepared['prior_candidates']})
    print(json.dumps({'task': ref(TASK), 'revision': task['revision'], 'candidate_set': result}), flush=True)


if __name__ == '__main__':
    {'reconcile': reconcile, 'stage': stage, 'bind': bind, 'collect': collect_revalidation}[sys.argv[1]]()
