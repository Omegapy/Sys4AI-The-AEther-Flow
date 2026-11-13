"""Carry only current mapped Consistency corrections back to their originators."""

from datetime import datetime, timezone
import json
import subprocess
import sys

from collect_geometry_reviews import put, references
from dynamics_solver_admission import aid, contract
from geometry_admission import inspect_identity
from geometry_assignment import TOOLS
from geometry_board import preserve
from geometry_initial_stop import latest_roster
from geometry_integration_release import last_stop
from geometry_manuscript_corrections import sent
from prepare_consistency import SID
from prepare_geometry import PLAN, load, rel
from task_operations import ACTOR, MANAGER, ROOT, TASK, artifact, keep, read, ref, state


def source_obligations(paper):
    source = paper['source']
    original = read(source).decode('utf-8').splitlines()
    entries = [
        ('matter_action_arguments', 32, 34, 'The effective action and the matter action both show [g, ψ] as arguments.'),
        ('minkowski_svt', 16, 16, 'The abstract names the scalar–vector–tensor decomposition on Minkowski spacetime.'),
        ('ai_assisted_reasoning', 16, 16, 'The manuscript preserves explicit assessment of AI-assisted reasoning, distinct from the physical outcome.'),
        ('tt_perturbative_order', 160, 169, 'The TT action and energy show literal superscript parentheses around perturbative order (2).'),
    ]
    return [{'id': name, 'original_source': source, 'original_lines': [start, end],
             'original_line_text': [original[start - 1], original[end - 1]] if start != end else [original[start - 1]],
             'check': check} for name, start, end, check in entries]


def prepare(fixed, *, previous_review_revision=None, senior_finding=None):
    task = state()
    head, plan = ref(TASK), ref(PLAN)
    o = task['orchestration']
    assert task['revision'] == fixed and task['status'] == 'open' and o['stage'] == 'active'
    version = 3 if senior_finding else 2
    reviews_ref = ref(MANAGER / f'consistency-mapped-reviews-r{previous_review_revision or fixed}.json')
    reviews = load(reviews_ref)
    assert reviews['plan'] == plan
    if senior_finding:
        read(senior_finding)
    else:
        assert reviews['task'] == head
    raw = subprocess.check_output([sys.executable, '-B', '.agents/skills/manage-subagent-roles/scripts/role_catalog.py',
                                   '--repo-root', str(ROOT), 'list', '--format', 'json'], cwd=ROOT)
    catalog = json.loads(raw)
    assert catalog['index_status'] == 'current' and not catalog['invalid_roles']
    path = MANAGER / f'consistency-correction-catalog-r{fixed}.json'
    roles = ref(path) if path.exists() else keep(path.name, raw)
    assert read(roles) == raw
    actions = {}
    for slot in ('A', 'B'):
        decision = reviews['reviews'][f'R{slot}']
        if decision['outcome'] == 'passed' and not senior_finding:
            continue
        assert decision['outcome'] == ('passed' if senior_finding else 'rejected')
        assignment = aid(slot, SID)
        origin = o['assignments'][assignment]
        details = load(contract(slot, SID))
        assert origin['state'] == 'completed' and origin['native_id'] == details['native_id']
        assert origin['fit']['writes'] == [details['work']]
        selected_ref = artifact(task, o['candidates'][decision['candidate_id']]['artifact_id'])
        selected = load(selected_ref)
        reviewed = load(decision['artifact'])
        first = load(reviewed['first_assessment'])
        assert first['mapped_candidate'] == reviewed['mapped_candidate'] == selected_ref
        assert first['outcome'] == reviewed['outcome'] == decision['outcome']
        paper = load(load(details['common_packet'])['paper_packet'])
        source = selected['selected_sources'][paper['native_entrypoint']]['source']
        draft = selected['current_draft']
        assert draft['source'] == source
        shared = source_obligations(paper)
        if senior_finding:
            correction = {'A': ('tt_perturbative_order', 'Print literal parentheses in the superscripts on the TT action and energy.'),
                          'B': ('ai_assisted_reasoning', 'Restore the explicit reference to AI-assisted reasoning in the existing abstract sentence.')}[slot]
            corrections = [{**next(row for row in shared if row['id'] == correction[0]), 'required_edit': correction[1],
                            'candidate_source': source, 'candidate_draft': draft['record']}]
        else:
            rejected = [row for row in first['criteria_findings'] if row['outcome'] == 'rejected']
            assert len(rejected) == 1 and rejected[0]['criterion'] == o['subtasks'][SID]['baseline']['criteria'][1]
            corrections = rejected[0].get('required_corrections') or rejected[0]['corrections']
        assert corrections
        operative = list(references([corrections, shared]))
        for item in (source, draft['record'], *operative):
            read(item)
        role = {**origin['role'], 'catalog': roles}
        matching = next(row for row in catalog['valid_roles'] if row['name'] == role['name'])
        assert (role['agents_sha256'], role['role_sha256']) == (matching['agents_sha256'], matching['role_sha256'])
        packet = preserve(f'releases/CONSISTENCY/{assignment}/consistency-mapped-correction-v{version}-r{fixed}.json', {
            'kind': 'exact_Consistency_mapped_correction', 'slot': slot, 'assignment': assignment,
            'native_id': origin['native_id'], 'task_before_binding': head, 'plan': plan, 'baseline': details['baseline'],
            'round': o['subtasks'][SID]['round'], 'supersedes': decision['candidate_id'], 'candidate': selected_ref,
            'mapped_review': decision['artifact'], 'review_id': decision['review_id'], 'first_assessment': reviewed['first_assessment'],
            'required_corrections': corrections, 'shared_source_obligations': shared, 'source_preimage': source, 'draft_preimage': draft['record'],
            'retained_formal_evidence': selected['formal_module_pairs'], 'source_scope': details['work'],
            'evidence_scope': details['work'] + f'/round1/mapped-correction-v{version}',
            'handoff': details['work'] + f'/round1/mapped-correction-v{version}/CONSISTENCY-{slot}-R1-V{version}-HANDOFF.json',
            'verification': ('Keep all exact Lean source/compile/replay pairs and other claim duties. Apply only the mapped native source '
                             'and corresponding locator corrections. Rebuild with the installed qualified Typst/PDF owner, inspect all revised pages '
                             'and preserve attributable exact terminal and prior evidence. Record each shared source obligation against your '
                             'own exact draft with its source location and rendered page. Keep already-satisfied text and layout.'),
        })
        context = [*origin['context'], selected_ref, decision['artifact'], reviewed['first_assessment'], packet]
        assert len({item['path'] for item in context}) == len(context)
        paths = list(dict.fromkeys([*origin['fit']['reads'], *[item['path'] for item in [*context, *operative, roles]]]))
        reads = [p for p in paths if not any(p != q and p.startswith(q.rstrip('/') + '/') for q in paths)]
        actions[slot] = {'assignment': assignment, 'native': origin['native_id'], 'packet': packet, 'context': context,
                         'role': role, 'fit': {**origin['fit'], 'reads': reads}}
        if senior_finding:
            actions[slot]['stop_identity'] = load(selected['release'])['native_identity']
    assert actions and ref(TASK) == head and ref(PLAN) == plan
    result = preserve(f'consistency-mapped-corrections-prepared-r{fixed}.json', {
        'task': head, 'plan': plan, 'reviews': reviews_ref, 'senior_finding': senior_finding,
        'at': datetime.now(timezone.utc).isoformat(), 'actions': actions})
    print(json.dumps({'prepared': result, 'actions': {slot: {'native': row['native'], 'packet': row['packet'],
                      'context': [item['sha256'] for item in row['context']]} for slot, row in actions.items()}}), flush=True)


def bind(fixed, *, phase='corrections', version=2, scope=SID, prepared_name=None):
    label = scope.lower()
    prepared_ref = ref(MANAGER / (prepared_name or f'{label}-mapped-{phase}-prepared-r{fixed}.json'))
    prepared = load(prepared_ref)
    task = state()
    actions = prepared['actions']
    assert fixed <= task['revision'] <= fixed + len(actions) and prepared['plan'] == ref(PLAN)
    roster = latest_roster()
    assert {row['agent_name'] for row in roster['receipt']['result']['agents'] if row['agent_status'] == 'running'} == {'/root', ACTOR}
    stops = {}
    for slot, action in actions.items():
        a = task['orchestration']['assignments'][action['assignment']]
        ready = action.get('stop_identity') or load(ref(MANAGER / f'{action["assignment"]}-verified-ready.json'))['observed']
        stop = last_stop(action['native'], ready)
        stops[slot] = stop
        if a['context'] == action['context']:
            continue
        assert a['state'] == 'completed' and a['native_id'] == action['native']
        edition = f'v{version}' if phase in ('corrections', 'rechecks', 'senior-return') else f'{phase}-r{fixed}'
        receipt = preserve(f'{action["assignment"]}-{edition}-actual-nonwaking-queue.json', {
            'actual_send': sent(action['native'], prepared['at']), 'same_native_stop': stop,
            'packet': action['packet'], 'context': action['context'], 'actual_roster': roster})
        purposes = {
            'corrections': f'Bind the exact {scope.title()} corrections to their stopped originator.',
            'rechecks': f'Bind the exact corrected {scope.title()} version to its stopped original mapped reviewer.',
            'senior-return': f'Bind the complete current passing {scope.title()} set to its stopped senior.',
            'delivery-read': 'Bind the missing exact qualified Typst font inventory to both stopped original solvers.',
        }
        data = {'assignment_id': action['assignment'], 'role': action['role'], 'fit': action['fit'], 'context': action['context'],
                'receipt': {'tool': 'collaboration.send_message', 'native_id': action['native'],
                            'artifact_sha256s': [item['sha256'] for item in action['context']],
                            'evidence': f'Actual non-waking correction input SHA-256 {receipt["sha256"]}.'},
                'runtime': {'tools': TOOLS, 'depth': 2, 'available_slots': 2, 'evidence': [receipt]},
                'reason': purposes[phase]}
        task = put(task, 'assignment.inputs', data, f'Bound the same-native {scope.title()} {slot} input.',
                   f'Actual non-waking input and terminal provenance SHA-256 {receipt["sha256"]}.',
                   'Wake only the exact bound originating native after the committed material input.')
    assert task['revision'] == fixed + len(actions)
    result = preserve(f'{label}-mapped-{phase}-bound-r{task["revision"]}.json', {
        'task': ref(TASK), 'plan': ref(PLAN), 'prepared': prepared_ref, 'stops': stops})
    print(json.dumps({'bound': result, 'task': ref(TASK), 'revision': task['revision']}), flush=True)


def release(bound_ref, acknowledgements, *, phase='corrections', scope_id=SID):
    sys.path.insert(0, str(ROOT / 'tools/physics'))
    from source_records import admitted_scope

    task = state()
    o = task['orchestration']
    bound = load(bound_ref)
    assert bound['task'] == ref(TASK) and bound['plan'] == ref(PLAN)
    actions = load(bound['prepared'])['actions']
    roster = latest_roster()
    running = {row['agent_name'] for row in roster['receipt']['result']['agents'] if row['agent_status'] == 'running'}
    assert running == {'/root', ACTOR, *[row['native'] for row in actions.values()]}
    releases = {}
    for slot, action in actions.items():
        ack = acknowledgements[slot]
        assert ack['native_id'] == action['native'] and ack['thread_id'] == bound['stops'][slot]['thread']
        assert ack['turn_id'] != bound['stops'][slot]['turn'] and ack['non_waking_handoff_visible']
        assert ack['packet_sha256'] == action['packet']['sha256'] and ack['context_sha256s'] == [item['sha256'] for item in action['context']]
        assert (ack['agents_sha256'], ack['role_sha256']) == (action['role']['agents_sha256'], action['role']['role_sha256'])
        identity = inspect_identity(ack)
        owner = o['assignments'][action['assignment']]
        assert owner['context'] == action['context'] and owner['fit'] == action['fit']
        binding = {'task_path': bound['task']['path'], 'assignment': action['assignment'], 'actor': action['native'],
                   'execution': o['execution_id'], 'generation': o['generation']}
        packet = load(action['packet'])
        if phase == 'corrections':
            operation, scope = 'correction', packet['source_scope']
        elif phase == 'delivery-read':
            operation, scope = phase, packet['scope']
        else:
            assert phase == 'rechecks'
            operation, scope = 'recheck', packet['scope']
        assert rel(admitted_scope(binding)) == scope
        name = f'releases/{scope_id}/{action["assignment"]}/{scope_id.lower()}-mapped-{operation}-release-r{task["revision"]}.json'
        value = {'status': f'exact_originating_{scope_id.title()}_mapped_{operation}_release', 'task': bound['task'],
                 'plan': bound['plan'], 'binding': binding, 'packet': action['packet'], 'scope': scope,
                 'handoff': packet['handoff'], 'native_identity': identity, 'actual_roster': roster, 'ready': ack, 'bound': bound_ref,
                 **({'revision': task['revision']} if scope_id == 'RELATIVISTIC' else {})}
        if scope_id == 'RELATIVISTIC' and phase == 'corrections':
            value['evidence_shape'] = {
                'local_proof_attempt': ['task', 'plan', 'previous_candidate', 'module', 'public_acceptance', 'runs',
                                        'selected', 'same_statement_types', 'structural_result', 'remaining'],
                'runs': 'Object keyed by compile, replay or export when actually attempted; values are exact execution record references.',
                'shared_source_checks': ['source', 'draft', 'checks'],
                'source_check_row': ['id', 'outcome', 'evidence', 'native_source_spans'],
                'structural_result_if_selected': 'complete_bounded_structural_read',
            }
        if phase == 'delivery-read':
            prior = load(packet['prior_release'])
            value.update({k: prior[k] for k in ('contract', 'solver_checkpoint', 'owner_admission', 'actual_verified_ready')})
            value['prior_release'] = packet['prior_release']
        releases[slot] = preserve(name, value)
    print(json.dumps({'task': ref(TASK), 'revision': task['revision'], 'releases': releases}), flush=True)


if __name__ == '__main__':
    mode, value, *edition = sys.argv[1:]
    if mode == 'release':
        release(ref(value), json.load(sys.stdin))
    elif mode == 'prepare':
        options = ({'previous_review_revision': int(edition[0]), 'senior_finding': ref(edition[1])} if edition else {})
        prepare(int(value), **options)
    else:
        assert mode == 'bind'
        bind(int(value), version=int(edition[0]) if edition else 2)
