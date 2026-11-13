"""Rebind exact mapped Dynamics corrections to the two stopped originators."""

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
from prepare_dynamics import SID
from prepare_geometry import PLAN, load, rel
from task_operations import ACTOR, MANAGER, ROOT, TASK, artifact, keep, read, ref, state


FIXED = 1927
BOUND = FIXED + 2
PREPARED = MANAGER / f'dynamics-mapped-corrections-r{FIXED}-prepared.json'
CONTINUED = BOUND + 2


def stage():
    task = state()
    o = task['orchestration']
    assert task['revision'] == FIXED and task['status'] == 'open' and o['stage'] == 'active'
    plan, head = ref(PLAN), ref(TASK)
    if PREPARED.exists():
        exact = ref(PREPARED)
        prepared = load(exact)
        assert prepared['task'] == head and prepared['plan'] == plan
    else:
        reviews = load(ref(MANAGER / f'dynamics-mapped-reviews-r{FIXED}.json'))
        assert reviews['task'] == head and reviews['plan'] == plan
        raw = subprocess.check_output([sys.executable, '-B', '.agents/skills/manage-subagent-roles/scripts/role_catalog.py',
                                      '--repo-root', str(ROOT), 'list', '--format', 'json'], cwd=ROOT)
        catalog = json.loads(raw)
        assert catalog['index_status'] == 'current' and not catalog['invalid_roles']
        path = MANAGER / f'dynamics-correction-catalog-r{FIXED}.json'
        cat = ref(path) if path.exists() else keep(path.name, raw)
        assert read(cat) == raw
        actions = {}
        for slot in ('A', 'B'):
            origin = o['assignments'][aid(slot)]
            review = reviews['reviews'][f'R{slot}']
            assert origin['state'] == 'completed' and origin['observations'] and review['outcome'] == 'rejected'
            candidate = artifact(task, o['candidates'][review['candidate_id']]['artifact_id'])
            mapped = load(review['artifact'])
            first_ref = mapped['first_assessment']
            first = load(first_ref)
            original = load(candidate)
            assert first['mapped_candidate'] == mapped['mapped_candidate'] == candidate
            assert first['outcome'] == mapped['outcome'] == 'rejected'
            role = {**origin['role'], 'catalog': cat}
            row = next(x for x in catalog['valid_roles'] if x['name'] == role['name'])
            assert (row['agents_sha256'], row['role_sha256']) == (role['agents_sha256'], role['role_sha256'])
            if slot == 'A':
                finding = first['material_finding']
                assert set(finding['affected_obligations']) == {'OB-D22', 'OB-D24', 'OB-D26'}
                assert set(finding['preserve_leading_scope']) == {'OB-D23', 'OB-D25'}
                corrections = [finding]
                source = finding['candidate_spans'][0]['source']
                assert all(span['source'] == source for span in finding['candidate_spans'])
                delivery = original['delivery_record']
                formal = original['formal_run_indexes']
            else:
                corrections = first['mandatory_findings']
                assert {row['id'] for row in corrections} == {'DYNAMICS-RB-VISUAL-02', 'DYNAMICS-RB-VISUAL-04'}
                source = corrections[0]['typst_source']
                assert all(fix['typst_source'] == source for fix in corrections)
                delivery = original['delivery']['record']
                formal = original['originating_Lean_operations']
            operative = list({r['path']: r for r in references(corrections)}.values())
            for reference in (source, delivery, *operative):
                read(reference)
            details = load(contract(slot))
            assert details['native_id'] == origin['native_id'] and origin['fit']['writes'] == [details['work']]
            directory = ROOT / details['release_directory']
            packet = preserve(rel(directory / f'dynamics-mapped-correction-v2-r{FIXED}.json').removeprefix(rel(MANAGER) + '/'), {
                'kind': 'exact_Dynamics_mapped_correction', 'slot': slot, 'assignment': aid(slot), 'native_id': origin['native_id'],
                'task_before_binding': head, 'plan': plan, 'baseline': details['baseline'], 'round': o['subtasks'][SID]['round'],
                'supersedes': review['candidate_id'], 'candidate': candidate, 'mapped_review': review['artifact'],
                'review_id': review['review_id'], 'first_assessment': first_ref, 'required_corrections': corrections,
                'source_preimage': source, 'draft_preimage': delivery, 'retained_formal_evidence': formal,
                'source_scope': details['work'], 'evidence_scope': details['work'] + '/round1/mapped-correction-v2',
                'handoff': details['work'] + f'/round1/mapped-correction-v2/DYNAMICS-{slot}-R1-V2-HANDOFF.json',
                'verification': 'Retain all earlier exact attempts, mathematical arguments, complete claim coverage, selected Lean files and actual run evidence. Correct only the mapped native source and affected correspondence, build through installed qualified delivery, inspect all actual revised pages and record exact bounded terminal evidence.'})
            context = [*origin['context'], candidate, review['artifact'], first_ref, packet]
            assert len({r['path'] for r in context}) == len(context)
            paths = list(dict.fromkeys([*origin['fit']['reads'], *[r['path'] for r in [*context, *operative, delivery, cat]]]))
            paths = [p for p in paths if not any(p != q and p.startswith(q.rstrip('/') + '/') for q in paths)]
            actions[slot] = {'assignment': aid(slot), 'native': origin['native_id'], 'packet': packet, 'context': context,
                             'role': role, 'fit': {**origin['fit'], 'reads': paths}}
        prepared = {'task': head, 'plan': plan, 'at': datetime.now(timezone.utc).isoformat(), 'actions': actions}
        exact = preserve(PREPARED.name, prepared)
    print(json.dumps({'prepared': exact, 'actions': {slot: {'packet': value['packet'], 'native': value['native'],
        'context': [r['sha256'] for r in value['context']]} for slot, value in prepared['actions'].items()}}), flush=True)


def bind():
    prepared = load(ref(PREPARED))
    task = state()
    assert FIXED <= task['revision'] <= BOUND and prepared['plan'] == ref(PLAN)
    roster = latest_roster()
    active = {r['agent_name'] for r in roster['receipt']['result']['agents'] if r['agent_status'] == 'running'}
    pending = {r['agent_name'] for r in roster['receipt']['result']['agents'] if r['agent_status'] == 'pending_init'}
    assert active == {'/root', ACTOR} and pending <= {v['native'] for v in prepared['actions'].values()}
    stops = {}
    for slot, value in prepared['actions'].items():
        old = task['orchestration']['assignments'][value['assignment']]
        ready = load(ref(MANAGER / f'{value["assignment"]}-verified-ready.json'))['observed']
        stop = last_stop(value['native'], ready)
        stops[slot] = stop
        if old['context'] == value['context']:
            continue
        assert old['state'] == 'completed' and old['native_id'] == value['native']
        queued = sent(value['native'], prepared['at'])
        evidence = preserve(f'{value["assignment"]}-v2-actual-nonwaking-queue.json', {
            'actual_send': queued, 'same_native_stop': stop, 'packet': value['packet'], 'context': value['context']})
        fingerprint = roster['native_output_row_sha256'][:12]
        runtime = preserve(f'{value["assignment"]}-v2-runtime-r{task["revision"]}-{fingerprint}.json', {
            'actual_roster': roster, 'selected_settings': ['gpt-6.1-sol', 'max'], 'available_slots': 2, 'actual_non_waking_receipt': evidence})
        data = {'assignment_id': value['assignment'], 'role': value['role'], 'fit': value['fit'], 'context': value['context'],
                'receipt': {'tool': 'collaboration.send_message', 'native_id': value['native'],
                            'artifact_sha256s': [r['sha256'] for r in value['context']],
                            'evidence': f'Exact non-waking same-native handoff SHA-256 {evidence["sha256"]}.'},
                'runtime': {'tools': TOOLS, 'depth': 2, 'available_slots': 2, 'evidence': [runtime]},
                'reason': 'Bind only the mapped candidate-specific Dynamics native source and correspondence correction to its stopped originator.'}
        task = put(task, 'assignment.inputs', data, f'Bound exact mapped Dynamics {slot} correction to the same originating native assignment.',
                   f'Exact stopped observation and non-waking receipt SHA-256 {evidence["sha256"]}.',
                   'Wake the exact originating native solver after the committed material bindings.')
    assert task['revision'] == BOUND
    record = preserve(f'dynamics-mapped-corrections-bound-r{BOUND}.json', {
        'task': ref(TASK), 'plan': prepared['plan'], 'prepared': ref(PREPARED), 'stops': stops})
    print(json.dumps({'bound': record, 'task': ref(TASK), 'revision': task['revision']}), flush=True)


def settle_completed_readiness():
    task = state()
    assert BOUND <= task['revision'] <= CONTINUED
    prepared = load(ref(PREPARED))
    action = prepared['actions']['B']
    roster = latest_roster()
    statuses = {r['agent_name']: r['agent_status'] for r in roster['receipt']['result']['agents']}
    assert {name for name, status in statuses.items() if status == 'running'} == {'/root', ACTOR, prepared['actions']['A']['native']}
    assert set(statuses[action['native']]) == {'completed'}
    ack = json.loads(statuses[action['native']]['completed'])
    assert ack['native_id'] == action['native'] and ack['packet_sha256'] == action['packet']['sha256']
    assert ack['context_sha256s'] == [r['sha256'] for r in action['context']] and ack['non_waking_handoff_visible']
    identity = inspect_identity(ack)
    prior = load(ref(MANAGER / f'dynamics-mapped-corrections-bound-r{BOUND}.json'))
    stop = last_stop(action['native'], identity)
    assert stop['thread'] == prior['stops']['B']['thread'] and stop['turn'] != prior['stops']['B']['turn']
    assert ref(PLAN) == prior['plan']
    evidence = preserve(f'dynamics-B-completed-readiness-r{BOUND}.json', {
        'prior_binding': ref(MANAGER / f'dynamics-mapped-corrections-bound-r{BOUND}.json'), 'actual_roster': roster,
        'exact_read_only_ready': ack, 'same_native_stop': stop, 'new_write_or_process_release': False, 'available_slots': 1})
    if task['revision'] == BOUND:
        task = put(task, 'assignment.observe', {'assignment_id': action['assignment'], 'receipt': roster['receipt'], 'changes': [evidence]},
                   'Reconciled the completed read-only Dynamics B readiness turn.', f'Exact same-native terminal evidence SHA-256 {evidence["sha256"]}.',
                   'Use unchanged continuation on the same already-bound manuscript correction.')
    if task['revision'] == BOUND + 1:
        current = task['orchestration']['assignments'][action['assignment']]
        assert current['state'] == 'completed' and current['fit'] == action['fit'] and current['context'] == action['context']
        task = put(task, 'assignment.resume', {'assignment_id': action['assignment'],
                   'runtime': {'tools': TOOLS, 'depth': 2, 'available_slots': 1, 'evidence': [evidence]},
                   'reason': 'Resume the unchanged exact mapped Dynamics B correction after observing its read-only readiness turn end before substantive release.'},
                   'Resumed the same Dynamics B native assignment on the unchanged exact correction packet.',
                   f'Original role, input digests, read/write grant and exact stopped readiness SHA-256 {evidence["sha256"]}.',
                   'Wake only the same originating Dynamics B native thread, then verify both actual current leases.')
    assert task['revision'] == CONTINUED and task['orchestration']['assignments'][action['assignment']]['state'] == 'active'
    record = preserve(f'dynamics-mapped-corrections-unchanged-continuation-r{CONTINUED}.json', {
        **prior, 'task': ref(TASK), 'stops': {**prior['stops'], 'B': stop}, 'readiness_stop': evidence})
    print(json.dumps({'continued': record, 'task': ref(TASK), 'revision': task['revision']}), flush=True)


def release(acks):
    sys.path.insert(0, str(ROOT / 'tools/physics'))
    from source_records import admitted_scope

    task = state()
    revision = task['revision']
    assert revision in (BOUND, CONTINUED)
    o = task['orchestration']
    name = f'dynamics-mapped-corrections-bound-r{BOUND}.json' if revision == BOUND else f'dynamics-mapped-corrections-unchanged-continuation-r{CONTINUED}.json'
    binding_ref = ref(MANAGER / name)
    bound = load(binding_ref)
    assert bound['task'] == ref(TASK) and bound['plan'] == ref(PLAN)
    prepared = load(ref(PREPARED))
    roster = latest_roster()
    running = {r['agent_name'] for r in roster['receipt']['result']['agents'] if r['agent_status'] == 'running'}
    assert running == {'/root', ACTOR, *[v['native'] for v in prepared['actions'].values()]}
    result = {}
    for slot, value in prepared['actions'].items():
        ack = acks[slot]
        assert ack['native_id'] == value['native'] and ack['thread_id'] == bound['stops'][slot]['thread']
        assert ack['turn_id'] != bound['stops'][slot]['turn'] and ack['non_waking_handoff_visible']
        assert ack['packet_sha256'] == value['packet']['sha256'] and ack['context_sha256s'] == [r['sha256'] for r in value['context']]
        assert (ack['agents_sha256'], ack['role_sha256']) == (value['role']['agents_sha256'], value['role']['role_sha256'])
        observed = inspect_identity(ack)
        owner = o['assignments'][value['assignment']]
        assert owner['context'] == value['context'] and owner['fit'] == value['fit']
        binding = {'task_path': bound['task']['path'], 'assignment': value['assignment'], 'actor': value['native'],
                   'execution': o['execution_id'], 'generation': o['generation']}
        scope = admitted_scope(binding)
        packet = load(value['packet'])
        assert rel(scope) == packet['source_scope']
        directory = (ROOT / value['packet']['path']).parent
        name = rel(directory / f'dynamics-mapped-correction-release-r{revision}.json').removeprefix(rel(MANAGER) + '/')
        result[slot] = preserve(name, {'status': 'exact_originating_Dynamics_mapped_correction_release', 'task': bound['task'],
            'plan': bound['plan'], 'binding': binding, 'packet': value['packet'], 'scope': rel(scope), 'handoff': packet['handoff'],
            'native_identity': observed, 'actual_roster': roster, 'ready': ack, 'bound': binding_ref})
    print(json.dumps({'task': ref(TASK), 'revision': task['revision'], 'releases': result}), flush=True)


if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'release':
        release(json.load(sys.stdin))
    else:
        {'stage': stage, 'bind': bind, 'settle-readiness': settle_completed_readiness}[mode]()
