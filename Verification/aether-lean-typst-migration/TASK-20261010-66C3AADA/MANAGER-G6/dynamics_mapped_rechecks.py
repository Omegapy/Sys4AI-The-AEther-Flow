"""Bind corrected Dynamics proposals to their original independent mapped reviewers."""

from datetime import datetime, timezone
import json
import subprocess
import sys

from collect_geometry_reviews import put
from dynamics_solver_admission import aid, contract
from geometry_admission import inspect_identity
from geometry_assignment import TOOLS
from geometry_board import preserve
from geometry_initial_stop import latest_roster
from geometry_integration_release import last_stop
from geometry_manuscript_corrections import sent
from prepare_geometry import PLAN, load, rel
from task_operations import ACTOR, MANAGER, ROOT, TASK, artifact, keep, read, ref, state


FIXED = 1937
BOUND = FIXED + 2
PREPARED = MANAGER / f'dynamics-mapped-rechecks-prepared-r{FIXED}.json'


def stage():
    task = state()
    o = task['orchestration']
    head, plan = ref(TASK), ref(PLAN)
    assert task['revision'] == FIXED and task['status'] == 'open' and o['stage'] == 'active'
    if PREPARED.exists():
        exact = ref(PREPARED)
        prepared = load(exact)
        assert prepared['task'] == head and prepared['plan'] == plan
    else:
        current = load(ref(MANAGER / f'dynamics-current-corrected-candidate-set-r{FIXED}.json'))
        earlier = load(ref(MANAGER / 'dynamics-mapped-reviews-r1927.json'))
        assert current['task'] == head and current['plan'] == earlier['plan'] == plan
        raw = subprocess.check_output([sys.executable, '-B', '.agents/skills/manage-subagent-roles/scripts/role_catalog.py',
                                      '--repo-root', str(ROOT), 'list', '--format', 'json'], cwd=ROOT)
        catalog = json.loads(raw)
        assert catalog['index_status'] == 'current' and not catalog['invalid_roles']
        cat_path = MANAGER / f'dynamics-recheck-catalog-r{FIXED}.json'
        cat = ref(cat_path) if cat_path.exists() else keep(cat_path.name, raw)
        assert read(cat) == raw
        actions = {}
        for slot in ('RA', 'RB'):
            actor = o['assignments'][aid(slot)]
            original = earlier['reviews'][slot]
            proposal = current['candidates'][slot[-1]]
            handoff = load(proposal['artifact'])
            assert actor['state'] == 'completed' and actor['observations'] and original['outcome'] == 'rejected'
            assert handoff['originating_candidate'] == proposal['previous_candidate'] and handoff['supersedes'] == original['candidate_id']
            assert artifact(task, o['candidates'][proposal['candidate_id']]['artifact_id']) == proposal['artifact']
            first = load(original['artifact'])['first_assessment']
            details = load(contract(slot))
            assert actor['native_id'] == details['native_id'] and details['mapped_candidate'] == proposal['previous_candidate']
            lineage = [handoff['release'], handoff['packet'], handoff['retained_admission'], first]
            for reference in lineage:
                read(reference)
            role = {**actor['role'], 'catalog': cat}
            row = next(x for x in catalog['valid_roles'] if x['name'] == role['name'])
            assert (row['agents_sha256'], row['role_sha256']) == (role['agents_sha256'], role['role_sha256'])
            directory = ROOT / details['release_directory']
            packet = preserve(rel(directory / f'dynamics-mapped-recheck-v2-r{FIXED}.json').removeprefix(rel(MANAGER) + '/'), {
                'kind': 'exact_Dynamics_mapped_affected_recheck', 'slot': slot, 'assignment': aid(slot), 'native_id': actor['native_id'],
                'task_before_binding': head, 'plan': plan, 'baseline': details['baseline'], 'round': 1,
                'mapped_candidate_id': proposal['candidate_id'], 'mapped_candidate': proposal['artifact'],
                'previous_candidate': proposal['previous_candidate'], 'previous_review_id': original['review_id'],
                'previous_review': original['artifact'], 'first_assessment': first, 'exact_operational_lineage': lineage,
                'scope': details['work'], 'handoff': details['work'] + f'/round1/mapped-recheck-v2/DYNAMICS-{slot}-R1-V2-REVIEW-HANDOFF.json',
                'verification': 'Independently recheck only the affected exact v2 native manuscript and correspondence changes. Preserve your first assessment and exact unchanged Lean evidence. Compare revised qualified output page evidence against the original mapped findings and verify all exact pages of the changed draft.'})
            context = [*actor['context'], original['artifact'], proposal['artifact'], packet]
            assert len(context) == len({r['path'] for r in context})
            paths = list(dict.fromkeys([*actor['fit']['reads'], *[r['path'] for r in [*context, *lineage, cat]]]))
            paths = [p for p in paths if not any(p != q and p.startswith(q.rstrip('/') + '/') for q in paths)]
            actions[slot] = {'assignment': aid(slot), 'native': actor['native_id'], 'role': role, 'context': context,
                             'packet': packet, 'fit': {**actor['fit'], 'reads': paths}}
        prepared = {'task': head, 'plan': plan, 'at': datetime.now(timezone.utc).isoformat(), 'actions': actions}
        exact = preserve(PREPARED.name, prepared)
    print(json.dumps({'prepared': exact, 'actions': {slot: {'packet': value['packet'], 'native': value['native'],
        'context': [r['sha256'] for r in value['context']]} for slot, value in prepared['actions'].items()}}), flush=True)


def bind():
    prepared = load(ref(PREPARED))
    task = state()
    assert FIXED <= task['revision'] <= BOUND and prepared['plan'] == ref(PLAN)
    roster = latest_roster()
    running = {r['agent_name'] for r in roster['receipt']['result']['agents'] if r['agent_status'] == 'running'}
    pending = {r['agent_name'] for r in roster['receipt']['result']['agents'] if r['agent_status'] == 'pending_init'}
    assert running == {'/root', ACTOR} and pending <= {v['native'] for v in prepared['actions'].values()}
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
                'reason': 'Bind the exact corrected mapped Dynamics manuscript for a bounded recheck by the stopped original independent reviewer.'}
        task = put(task, 'assignment.inputs', data, f'Bound exact Dynamics {slot} affected recheck.',
                   f'Exact stopped observation and non-waking receipt SHA-256 {evidence["sha256"]}.',
                   'Wake the same exact original mapped reviewers after the committed material bindings.')
    assert task['revision'] == BOUND
    result = preserve(f'dynamics-mapped-rechecks-bound-r{BOUND}.json', {
        'task': ref(TASK), 'plan': prepared['plan'], 'prepared': ref(PREPARED), 'stops': stops})
    print(json.dumps({'bound': result, 'task': ref(TASK), 'revision': task['revision']}), flush=True)


def release(acks):
    sys.path.insert(0, str(ROOT / 'tools/physics'))
    from source_records import admitted_scope

    task = state()
    assert task['revision'] == BOUND
    o = task['orchestration']
    binding_ref = ref(MANAGER / f'dynamics-mapped-rechecks-bound-r{BOUND}.json')
    bound = load(binding_ref)
    assert bound['task'] == ref(TASK) and bound['plan'] == ref(PLAN)
    prepared = load(ref(PREPARED))
    roster = latest_roster()
    running = {r['agent_name'] for r in roster['receipt']['result']['agents'] if r['agent_status'] == 'running'}
    assert running == {'/root', ACTOR, *[v['native'] for v in prepared['actions'].values()]}
    output = {}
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
        assert rel(scope) == packet['scope']
        directory = (ROOT / value['packet']['path']).parent
        name = rel(directory / f'dynamics-mapped-recheck-release-r{BOUND}.json').removeprefix(rel(MANAGER) + '/')
        output[slot] = preserve(name, {'status': 'exact_Dynamics_mapped_affected_recheck_release', 'task': bound['task'],
            'plan': bound['plan'], 'binding': binding, 'packet': value['packet'], 'scope': rel(scope), 'handoff': packet['handoff'],
            'native_identity': observed, 'actual_roster': roster, 'ready': ack, 'bound': binding_ref})
    print(json.dumps({'task': ref(TASK), 'revision': task['revision'], 'releases': output}), flush=True)


if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'release':
        release(json.load(sys.stdin))
    else:
        {'stage': stage, 'bind': bind}[mode]()
