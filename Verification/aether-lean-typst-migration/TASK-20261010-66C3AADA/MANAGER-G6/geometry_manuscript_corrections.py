"""Bind the exact mapped manuscript corrections to their stopped originators."""

from datetime import datetime, timezone
import json
from pathlib import Path
import subprocess
import sys

from collect_geometry_reviews import put
from geometry_assignment import TOOLS
from geometry_initial_stop import latest_roster
from inspect_foundations_public_proof import log_rows
from prepare_geometry import PLAN, SID, load, rel
from task_operations import ACTOR, MANAGER, ROOT, TASK, artifact, encoded, keep, read, ref, state


PREPARED = MANAGER / 'geometry-manuscript-corrections-r1856-prepared.json'


def stage():
    t = state()
    o = t['orchestration']
    assert (t['revision'], t['status'], o['stage']) == (1856, 'open', 'active')
    review_record = load(ref(MANAGER / 'geometry-mapped-reviews-r1856.json'))
    assert review_record['task'] == ref(TASK) and review_record['plan'] == ref(PLAN)
    baseline = o['subtasks'][SID]
    assert baseline['round'] == 1 and not baseline['active_conflicts']
    catalog_bytes = subprocess.check_output([sys.executable, '-B', str(ROOT / '.agents/skills/manage-subagent-roles/scripts/role_catalog.py'),
                                            '--repo-root', str(ROOT), 'list', '--format', 'json'], cwd=ROOT)
    catalog = json.loads(catalog_bytes)
    assert catalog['index_status'] == 'current' and not catalog['invalid_roles']
    cat = keep('geometry-manuscript-correction-roles-r1856.json', catalog_bytes)
    actions = {}
    for slot in ('A', 'B'):
        aid = f'G6-GEOMETRY-{slot}'
        origin = o['assignments'][aid]
        review = review_record['reviewers'][f'G6-GEOMETRY-R{slot}']
        assert origin['state'] == 'completed' and origin['observations'] and review['outcome'] == 'rejected'
        original = o['candidates'][review['candidate_id']]
        current_candidate = artifact(t, original['artifact_id'])
        review_ref, first = review['registered_review'], review['first_assessment']
        mapped = load(review_ref)
        assert mapped['mapped_candidate'] == current_candidate and mapped['first_assessment'] == first
        role = {**origin['role'], 'catalog': cat}
        selected_role = next(x for x in catalog['valid_roles'] if x['name'] == role['name'])
        assert (selected_role['agents_file'], selected_role['role_file'], selected_role['agents_sha256'], selected_role['role_sha256']) == (
            role['agents_path'], role['role_path'], role['agents_sha256'], role['role_sha256'])
        candidate = load(current_candidate)
        if slot == 'A':
            exact = load(first)
            fixes = exact['actionable_corrections']
            source = candidate['native_draft']['source']
            draft = candidate['native_draft']['qualified_candidate_record']
            evidence = [r for r in exact['criteria_findings'][1]['evidence'] if r['path'].endswith('/independent-layout-observation-r1850.json')]
            assert len(fixes) == 3 and len(evidence) == 1
        else:
            fixes = mapped['scientific_correspondence']['required_corrections']
            source = fixes[0]['candidate_typst']['source']
            draft = candidate['pdf_candidate_record']
            evidence = []
            assert len(fixes) == 1 and fixes[0]['claim_id'] == 'G43'
        for item in [current_candidate, review_ref, first, source, draft, *evidence]:
            read(item)
        contract = load(ref(MANAGER / f'{aid}-contract.json'))
        assert contract['work'] == origin['fit']['writes'][0] and contract['native_id'] == origin['native_id']
        release = ROOT / contract['release_directory']
        action_path = release / 'geometry-manuscript-correction-v2-r1856.json'
        packet = {
            'kind': 'exact_geometry_mapped_manuscript_correction', 'assignment': aid, 'native_id': origin['native_id'],
            'execution': o['execution_id'], 'generation': 6, 'baseline': contract['baseline'], 'round': baseline['round'],
            'retained_candidate_id': original['candidate_id'], 'candidate': current_candidate, 'review_id': review['review_id'],
            'mapped_review': review_ref, 'first_assessment': first, 'supplementary_evidence': evidence,
            'preimage_source': source, 'preimage_delivery': draft, 'required_corrections': fixes,
            'work': contract['work'], 'allowed_output': 'A new immutable correction subtree under the existing producer-owned work root.',
            'scope': 'Correct only the mapped layout and source-correspondence defects, refresh affected correspondence and label locations, and produce a new qualified draft. Preserve original evidence, exact Lean source and proofs, all claim dispositions and publication boundaries.',
            'verification': 'Record exact source delta and unchanged dependencies. Reopen current admitted scope and the registered board, rebuild through existing native delivery, inspect every actual revised page, then preserve final checkpoints and all process terminal evidence. Retain all prior attempts.',
        }
        with action_path.open('xb') as output:
            output.write(encoded(packet))
        action = ref(action_path)
        context = [*origin['context'], current_candidate, review_ref, first, *evidence, action]
        assert len({r['path'] for r in context}) == len(context)
        fit = {**origin['fit'], 'reads': list(dict.fromkeys([*origin['fit']['reads'], *[r['path'] for r in context]]))}
        actions[slot] = {'native': origin['native_id'], 'assignment': aid, 'packet': action, 'context': context, 'role': role, 'fit': fit}
    selected = keep(PREPARED.name, encoded({'status': 'prepared', 'at': datetime.now(timezone.utc).isoformat(),
                    'task': ref(TASK), 'plan': ref(PLAN), 'actions': actions}))
    print(json.dumps({'prepared': selected, 'queued_packets': {k: {'packet': v['packet'], 'context': v['context']} for k, v in actions.items()}}), flush=True)


def sent(native, after):
    calls, observed = {}, None
    for row, checksum in log_rows('01a1cbbd-d550-7bb3-ba1d-9a705137b449'):
        if row['timestamp'] < after[:19]:
            continue
        item = row.get('payload', {})
        call_id = item.get('call_id')
        if item.get('type') == 'function_call' and (item.get('namespace'), item.get('name')) == ('collaboration', 'send_message'):
            args = json.loads(item['arguments'])
            if args.get('target') in (native, native.removeprefix(ACTOR + '/')):
                calls[call_id] = checksum
        if item.get('type') == 'function_call_output' and call_id in calls:
            observed = {'call_id': call_id, 'call_row_sha256': calls[call_id], 'result_row_sha256': checksum, 'result': item['output']}
    assert observed is not None, native
    assert observed['result'] in ('', '{}'), observed
    return observed


def stopped_turn(action):
    origin = load(ref(MANAGER / f"{action['assignment']}-verified-ready.json"))['observed']
    sessions = Path('/Users/alex.omegapy/.codex/sessions/2026/11/12')
    with (sessions / origin['source']).open('rb') as stream:
        session = json.loads(stream.readline())['payload']
        offset = max(0, (sessions / origin['source']).stat().st_size - (3 << 20))
        stream.seek(offset)
        if offset:
            stream.readline()
        turns = [row['payload']['turn_id'] for line in stream if (row := json.loads(line))['type'] == 'turn_context']
    assert session['id'] == origin['thread_id']
    assert session['source']['subagent']['thread_spawn']['agent_path'] == action['native']
    assert turns and turns[-1] == origin['turn_id']
    return {'thread': session['id'], 'last_stopped_turn': turns[-1]}


def bind():
    pre = load(ref(PREPARED))
    current = state()
    assert 1856 <= current['revision'] <= 1858 and ref(PLAN) == pre['plan']
    roster = latest_roster()
    active = [r['agent_name'] for r in roster['receipt']['result']['agents'] if r['agent_status'] == 'running']
    assert set(active) == {'/root', ACTOR}
    pending = {r['agent_name'] for r in roster['receipt']['result']['agents'] if r['agent_status'] == 'pending_init'}
    assert pending == {v['native'] for v in pre['actions'].values()}
    for action in pre['actions'].values():
        aid, native = action['assignment'], action['native']
        old = current['orchestration']['assignments'][aid]
        if old['context'] == action['context']:
            continue
        assert old['state'] == 'completed' and old['native_id'] == native
        sent_result = sent(native, pre['at'])
        stopped = stopped_turn(action)
        for item in action['context']:
            read(item)
        exact = keep(f'{aid}-correction-v2-actual-queue.json', encoded({'native': native, 'actual_send': sent_result,
                     'exact_prepared_context': action['context'], 'queued_packet': action['packet'], 'recipient_read_pending': True}))
        runtime = keep(f'{aid}-correction-v2-runtime.json', encoded({'actual_roster': roster, 'available_slots': 4-len(active),
                       'current_selected_settings': ['gpt-6.1-sol', 'max'], 'originating_same_native': native,
                       'native_queue_retains_stopped_turn': stopped, 'pending_init_is_exact_originator': True}))
        receipt = {'tool': 'collaboration.send_message', 'native_id': native, 'artifact_sha256s': [x['sha256'] for x in action['context']],
                   'evidence': f'Actual non-waking send for exact current context. Receipt {exact["path"]} SHA-256 {exact["sha256"]}.'}
        data = {'assignment_id': aid, 'role': action['role'], 'fit': action['fit'],
                'runtime': {'tools': TOOLS, 'depth': 2, 'available_slots': 4-len(active), 'evidence': [runtime]},
                'context': action['context'], 'receipt': receipt,
                'reason': 'Bind the exact mapped manuscript-only correction and retain the same stopped originator, baseline, proof and write grant.'}
        current = put(current, 'assignment.inputs', data, f'Bound exact Geometry {aid[-1]} manuscript corrections to the same native originator.',
                      f'Actual queue and exact digest-set receipt SHA-256 {exact["sha256"]}.', 'Wake the exact originating native agents only after both material handoffs commit.')
    assert current['revision'] == 1858
    result = keep('geometry-manuscript-corrections-bound-r1858.json', encoded({'prepared': ref(PREPARED), 'task': ref(TASK), 'plan': pre['plan'],
                  'origins': {k: v['native'] for k, v in pre['actions'].items()}}))
    print(json.dumps(result), flush=True)


if __name__ == '__main__':
    {'stage': stage, 'bind': bind}[sys.argv[1]]()
