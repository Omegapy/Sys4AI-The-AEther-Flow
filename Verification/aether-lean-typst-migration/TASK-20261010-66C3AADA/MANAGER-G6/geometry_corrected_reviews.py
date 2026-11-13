"""Route exact corrected candidates back to their existing mapped reviewers."""

from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import subprocess
import sys

from collect_geometry_corrections import CANDIDATE_SET, COMPLETE
from collect_geometry_reviews import put
from geometry_admission import inspect_identity
from geometry_assignment import TOOLS
from geometry_initial_stop import latest_roster
from geometry_manuscript_corrections import sent
from inspect_foundations_public_proof import log_rows
from prepare_geometry import PLAN, SID, load, rel
from task_operations import ACTOR, MANAGER, ROOT, TASK, artifact, encoded, keep, read, ref, state


BOUND = COMPLETE + 2
PREPARED = MANAGER / f'geometry-corrected-reviews-r{COMPLETE}-prepared.json'


def output(path, value):
    with path.open('xb') as handle:
        handle.write(encoded(value))
    return ref(path)


def stage():
    current = state()
    o = current['orchestration']
    assert (current['revision'], current['status'], o['stage']) == (COMPLETE, 'open', 'active')
    candidate_set = load(ref(MANAGER / CANDIDATE_SET))
    assert candidate_set['task'] == ref(TASK) and candidate_set['plan'] == ref(PLAN)
    old_reviews = load(ref(MANAGER / 'geometry-mapped-reviews-r1856.json'))
    baseline = o['subtasks'][SID]
    assert baseline['digest'] == candidate_set['baseline'] and baseline['round'] == candidate_set['round']
    catalog_bytes = subprocess.check_output([sys.executable, '-B', str(ROOT / '.agents/skills/manage-subagent-roles/scripts/role_catalog.py'),
                                            '--repo-root', str(ROOT), 'list', '--format', 'json'], cwd=ROOT)
    catalog = json.loads(catalog_bytes)
    assert catalog['index_status'] == 'current' and not catalog['invalid_roles']
    catalog_ref = keep(f'geometry-corrected-review-roles-r{COMPLETE}.json', catalog_bytes)
    actions = {}
    for slot in ('RA', 'RB'):
        aid = f'G6-GEOMETRY-{slot}'
        reviewer = o['assignments'][aid]
        assert reviewer['state'] == 'completed' and reviewer['observations']
        old = old_reviews['reviewers'][aid]
        assert old['outcome'] == 'rejected'
        cid = old['candidate_id'] + '-V2'
        registered = artifact(current, o['candidates'][cid]['artifact_id'])
        assert candidate_set['exact_candidates'][cid] == registered
        previous, first = old['registered_review'], old['first_assessment']
        contract_ref = ref(MANAGER / f'{aid}-contract.json')
        contract = load(contract_ref)
        assert contract['native_id'] == reviewer['native_id'] and contract['writes'] == reviewer['fit']['writes']
        assert contract['mapped_candidate_id'] == old['candidate_id']
        corrected = load(registered)
        evidence = candidate_set['solvers'][f'G6-GEOMETRY-{slot[-1]}']
        assert previous == corrected.get('mapped_review', corrected.get('previous_mapped_review'))
        assert evidence['retained_admission'] == corrected.get('retained_task', corrected.get('retained_current_admission'))
        reviewed = load(previous)
        assert reviewed['first_assessment'] == first and reviewed['mapped_candidate'] == contract['mapped_candidate']
        role = {**reviewer['role'], 'catalog': catalog_ref}
        entry = next(x for x in catalog['valid_roles'] if x['name'] == role['name'])
        assert (entry['agents_file'], entry['role_file'], entry['agents_sha256'], entry['role_sha256']) == (
            role['agents_path'], role['role_path'], role['agents_sha256'], role['role_sha256'])
        release_dir = ROOT / contract['release_directory']
        packet_path = release_dir / f'geometry-mapped-review-v2-input-r{COMPLETE}.json'
        work = f"{contract['work']}/round1/v2-review-r{BOUND}"
        handoff = f'{work}/GEOMETRY-{slot}-R1-V2-REVIEW-HANDOFF.json'
        data = {
            'kind': 'exact_mapped_geometry_successor_review', 'assignment': aid, 'native_id': reviewer['native_id'],
            'execution': o['execution_id'], 'generation': o['generation'], 'plan': candidate_set['plan'],
            'baseline': contract['baseline'], 'round': baseline['round'], 'common_packet': contract['common_packet'],
            'policy': contract['policy'], 'memory': contract['memory'], 'contract': contract_ref, 'settings': contract['settings'],
            'mapped_candidate_id': cid, 'mapped_candidate': registered,
            'previous_candidate': contract['mapped_candidate'], 'previous_review': previous, 'previous_review_id': old['review_id'],
            'previous_first_assessment': first, 'previous_reviewer_admission': old['retained_admission'],
            'previous_reviewer_terminal': old['terminal'], 'candidate_scope': contract['candidate_scope'],
            'producer_admission': evidence['retained_admission'], 'originating_admission': evidence['original_admission'],
            'producer_pdf': evidence['pdf'], 'producer_qualified_record': evidence['qualified_record'],
            'producer_correction_packet': corrected['correction_packet'], 'producer_source_delta': corrected['source_delta'],
            'producer_formal_preservation': evidence['preserved_formal_verification'],
            'expected_pages': evidence['pages'], 'expected_labels': evidence['labels'], 'criteria': baseline['baseline']['criteria'],
            'work': contract['work'], 'version_work': work, 'handoff': handoff,
            'review_scope': 'Independently check the exact corrected version against your original findings and all frozen criteria. Inspect every revised PDF page. Confirm all labels still resolve and verify the exact correction and genuinely unchanged formal inputs. Preserve independent first assessment for this version before other verdicts. Read only your mapped candidate and approved common and prior own materials.',
            'gates': 'Wait for the separate exact manager release before substantive review. Authenticate the current owner lease and retained r1866 admission. Use the installed scoped board before start, before shared use, before recording assessment and before final handoff. Reuse exact unchanged formal evidence and state its scope. Record actionable version-bound findings if any criterion fails.',
            'handoff_fields': ['task', 'plan', 'baseline', 'round', 'binding', 'retained_task', 'mapped_candidate_id', 'mapped_candidate',
                               'previous_review', 'first_assessment', 'criteria_findings', 'outcome', 'all_page_observation', 'board_checkpoints', 'terminal'],
            'terminal_fields': ['task', 'binding', 'status', 'native_runs', 'native_identities', 'current_matching'],
        }
        packet = output(packet_path, data)
        context = [*reviewer['context'], registered, previous, first, packet]
        assert len({r['path'] for r in context}) == len(context)
        extra_paths = [r['path'] for r in [registered, previous, data['producer_correction_packet']]]
        fit = {**reviewer['fit'], 'reads': list(dict.fromkeys([*reviewer['fit']['reads'], *extra_paths]))}
        for item in context:
            read(item)
        read(data['producer_correction_packet'])
        actions[slot] = {'assignment': aid, 'native': reviewer['native_id'], 'packet': packet, 'context': context, 'role': role, 'fit': fit}
    selected = keep(PREPARED.name, encoded({'status': 'prepared', 'at': datetime.now(timezone.utc).isoformat(),
                    'task': ref(TASK), 'plan': ref(PLAN), 'actions': actions}))
    print(json.dumps({'prepared': selected, 'packets': {k: {'native': v['native'], 'packet': v['packet'], 'context': v['context']} for k, v in actions.items()}}), flush=True)


def stopped_reviewer(action):
    old = load(ref(MANAGER / f"{action['assignment']}-verified-ready.json"))['observed']
    source = Path('/Users/alex.omegapy/.codex/sessions/2026/11/12') / old['source']
    current_turn, terminal, session = None, None, None
    with source.open('rb') as stream:
        for raw in stream:
            row = json.loads(raw)
            payload = row['payload']
            if row['type'] == 'session_meta' and payload['id'] == old['thread_id']:
                session = payload['source']['subagent']['thread_spawn']
            if row['type'] == 'turn_context':
                current_turn = payload['turn_id']
            if row['type'] == 'event_msg' and payload.get('type') == 'task_complete' and payload['turn_id'] == old['turn_id']:
                terminal = {'at': row['timestamp'], 'row_sha256': hashlib.sha256(raw).hexdigest()}
    assert session['agent_path'] == action['native'] and current_turn == old['turn_id'] and terminal
    return {'thread': old['thread_id'], 'last_stopped_turn': current_turn, 'completed': terminal}


def bind():
    pre = load(ref(PREPARED))
    current = state()
    assert COMPLETE <= current['revision'] <= BOUND and ref(PLAN) == pre['plan']
    roster = latest_roster()
    status = {row['agent_name']: row['agent_status'] for row in roster['receipt']['result']['agents']}
    running = {name for name, value in status.items() if value == 'running'}
    pending = {name for name, value in status.items() if value == 'pending_init'}
    assert running == {'/root', ACTOR} and pending <= {row['native'] for row in pre['actions'].values()}
    call_arguments = {}
    for row, checksum in log_rows('01a1cbbd-d550-7bb3-ba1d-9a705137b449'):
        item = row.get('payload', {})
        if item.get('type') == 'function_call' and (item.get('namespace'), item.get('name')) == ('collaboration', 'send_message'):
            call_arguments[checksum] = json.loads(item['arguments'])
    for slot, action in pre['actions'].items():
        aid, native = action['assignment'], action['native']
        old = current['orchestration']['assignments'][aid]
        if old['context'] == action['context']:
            assert old['state'] == 'active'
            continue
        assert old['state'] == 'completed' and old['native_id'] == native
        observed = sent(native, pre['at'])
        exact_send = call_arguments[observed['call_row_sha256']]
        assert exact_send['target'] == native and exact_send['message']
        stopped = stopped_reviewer(action)
        for item in action['context']:
            read(item)
        queue = keep(f'{aid}-mapped-v2-actual-queue.json', encoded({'native': native, 'actual_send': observed,
                     'exact_prepared_context': action['context'], 'queued_packet': action['packet'], 'recipient_read_pending': True,
                     'native_log_message': 'Opaque tool payload. Exact receipt and recipient-read digest checks are distinct.'}))
        runtime = keep(f'{aid}-mapped-v2-runtime.json', encoded({'actual_roster': roster, 'available_slots': 4-len(running),
                       'current_selected_settings': ['gpt-6.1-sol', 'max'], 'same_native_reviewer': native,
                       'native_queue_retains_stopped_turn': stopped, 'present_native_status': status.get(native)}))
        receipt = {'tool': 'collaboration.send_message', 'native_id': native, 'artifact_sha256s': [x['sha256'] for x in action['context']],
                   'evidence': f'Actual non-waking exact reviewer send receipt {queue["path"]} SHA-256 {queue["sha256"]}.'}
        data = {'assignment_id': aid, 'role': action['role'], 'fit': action['fit'],
                'runtime': {'tools': TOOLS, 'depth': 2, 'available_slots': 4-len(running), 'evidence': [runtime]},
                'context': action['context'], 'receipt': receipt,
                'reason': 'Bind the exact corrected mapped candidate to the existing independently assigned reviewer with the same baseline and write grant.'}
        current = put(current, 'assignment.inputs', data, f'Bound exact Geometry {slot[-1]} version 2 to its original mapped reviewer.',
                      f'Actual non-waking queue and exact current context receipt SHA-256 {queue["sha256"]}.',
                      'Wake only these exact reviewers after both material handoffs commit.')
    assert current['revision'] == BOUND
    result = keep(f'geometry-corrected-reviews-bound-r{BOUND}.json', encoded({'prepared': ref(PREPARED), 'task': ref(TASK), 'plan': pre['plan'],
                  'reviewers': {slot: action['native'] for slot, action in pre['actions'].items()}}))
    print(json.dumps({'bound': result}), flush=True)


def release(acknowledgements):
    sys.path.insert(0, str(ROOT / 'tools/physics'))
    from source_records import admitted_scope

    pre = load(ref(PREPARED))
    bound_ref = ref(MANAGER / f'geometry-corrected-reviews-bound-r{BOUND}.json')
    bound = load(bound_ref)
    current, task_ref, plan = state(), ref(TASK), ref(PLAN)
    assert current['revision'] == BOUND and bound['task'] == task_ref and bound['plan'] == plan
    o = current['orchestration']
    roster = latest_roster()
    status = {row['agent_name']: row['agent_status'] for row in roster['receipt']['result']['agents']}
    slots = {}
    for slot, action in pre['actions'].items():
        ack = acknowledgements[slot]
        packet = load(action['packet'])
        aid = action['assignment']
        old = load(ref(MANAGER / f'{aid}-verified-ready.json'))['observed']
        assert ack['thread_id'] == old['thread_id'] and ack['turn_id'] != old['turn_id']
        assert ack['native_id'] == action['native'] and status[action['native']] == 'running'
        assert ack['packet'] == action['packet']['sha256'] and ack['context'] == [x['sha256'] for x in action['context']]
        assert (ack['agents'], ack['role']) == (action['role']['agents_sha256'], action['role']['role_sha256'])
        observed = inspect_identity(ack)
        assert o['assignments'][aid]['context'] == action['context']
        binding = {'task_path': task_ref['path'], 'assignment': aid, 'actor': action['native'],
                   'execution': o['execution_id'], 'generation': o['generation']}
        scope = admitted_scope(binding)
        assert scope == ROOT / packet['work']
        slots[slot] = {'binding': binding, 'packet': action['packet'], 'acknowledgement': ack, 'actual_identity': observed,
                       'admitted_work': rel(scope)}
    policy = load(pre['actions']['RA']['packet'])['policy']
    command = [sys.executable, '-B', str(ROOT / '.agents/skills/collaborate/scripts/collaborate.py'), '--project-root', str(ROOT),
               '--task-path', task_ref['path'], '--assignment', o['manager_id'], '--actor', ACTOR, '--execution', o['execution_id'],
               '--generation', str(o['generation']), '--policy-path', policy['path'], '--policy-sha256', policy['sha256'],
               'digest', '--subtask', SID, '--items', '20']
    result = subprocess.run(command, cwd=ROOT, capture_output=True, check=False)
    board = json.loads(result.stdout)
    assert result.returncode == 0 and board['version'] == 1 and board['remaining'] == 0 and board['checkpoint'], (board, result.stderr)
    board_ref = keep(f'geometry-corrected-review-manager-board-r{BOUND}.json', result.stdout)
    assert ref(TASK) == task_ref and ref(PLAN) == plan
    admitted = keep(f'geometry-corrected-review-manager-admission-r{BOUND}.json', encoded({'status': 'exact_current_same_mapped_reviewers',
                    'task': task_ref, 'plan': plan, 'bound': bound_ref, 'manager_board': board_ref, 'actual_roster': roster, 'slots': slots}))
    release_refs = {}
    for slot, row in slots.items():
        packet = load(row['packet'])
        release_path = (ROOT / row['packet']['path']).parent / f'geometry-mapped-review-v2-release-r{BOUND}.json'
        release_refs[slot] = output(release_path, {'kind': 'exact_current_mapped_geometry_successor_release',
            'task': task_ref, 'revision': BOUND, 'plan': plan, 'binding': row['binding'], 'baseline': packet['baseline'],
            'round': packet['round'], 'policy': packet['policy'], 'packet': row['packet'], 'mapped_candidate_id': packet['mapped_candidate_id'],
            'mapped_candidate': packet['mapped_candidate'], 'work': row['admitted_work'], 'version_work': packet['version_work'],
            'handoff': packet['handoff'], 'release': 'Complete the exact independent mapped review in the packet and return a verified stopped handoff.'})
    print(json.dumps({'admission': admitted, 'releases': release_refs}), flush=True)


if __name__ == '__main__':
    if sys.argv[1] == 'release':
        release(json.load(sys.stdin))
    else:
        {'stage': stage, 'bind': bind}[sys.argv[1]]()
