"""Reconcile the Consistency senior's exact stopped source-fidelity finding."""

from datetime import datetime, timezone
import json
import sys

from collect_dynamics_candidates import process_identities
from collect_geometry_reviews import put, references
from consistency_mapped_corrections import bind
from dynamics_integration_admission import stage_senior
from dynamics_solver_admission import aid, contract
from geometry_admission import inspect_identity
from geometry_board import preserve
from geometry_initial_stop import latest_roster
from geometry_integration_release import last_stop
from prepare_consistency import SID
from prepare_geometry import PLAN, deduplicate, load, rel
from task_operations import ACTOR, MANAGER, ROOT, TASK, artifact, read, ref, state


SENIOR = aid('SEN', SID)
FINDING_ID = 'G6-CONSISTENCY-SEN-R1-SOURCE-FIDELITY-FINDING'
FIRST_HEAD = 2005
FINDING_NAME = 'CONSISTENCY-SEN-R1-MATERIAL-CONFLICT.json'


def inspect_finding(task, name):
    sys.path.insert(0, str(ROOT / 'tools/physics'))
    from run_confined import native_processes
    from source_records import retained_scope

    head, plan = ref(TASK), ref(PLAN)
    o = task['orchestration']
    assert task['revision'] == FIRST_HEAD and not o['subtasks'][SID]['active_conflicts']
    assignment = o['assignments'][SENIOR]
    details = load(contract('SEN', SID))
    scope = ROOT / details['work']
    finding = ref(scope / 'round1' / FINDING_NAME)
    observed = load(finding)
    assert observed['task'] == head and observed['plan'] == plan and observed['status'] == 'material_conflict_stopped'
    assert observed['selected_candidate'] is None and observed['public_formal_acceptance'] == 'unverified'
    assert observed['source_to_GR_recovery'] is False and len(observed['material_conflicts']) == 2
    assert observed['current_candidates'] == details['current_candidates'] and observed['passing_reviews'] == details['passing_reviews']
    release = load(observed['release'])
    assert release['task'] == head and release['plan'] == plan and observed['binding'] == release['binding']
    assert observed['retained_admission']['sha256'] == head['sha256']
    assert retained_scope(observed['binding'], observed['retained_admission']) == scope
    terminal = load(observed['terminal'])
    assert terminal['task'] == head and terminal['plan'] == plan and terminal['binding'] == release['binding']
    assert terminal['new_native_runs'] == 0 and not terminal['current_matching']
    for value in observed['board_checkpoints'].values():
        checkpoint = load(value) if set(value) == {'path', 'sha256'} else value
        assert checkpoint['version'] == 1 and not checkpoint['remaining']
    for item in references(observed):
        read(item)
    roster = latest_roster()
    statuses = {row['agent_name']: row['agent_status'] for row in roster['receipt']['result']['agents']}
    assert statuses['/root'] == statuses[ACTOR] == 'running'
    assert set(statuses[assignment['native_id']]) == {'completed'}
    native_identity = load(release['actual_verified_ready'])['observed']
    stopped = last_stop(assignment['native_id'], native_identity)
    native = native_processes()
    assert not [(pid, start) for pid, start in process_identities(terminal)
                if pid in native and tuple(native[pid]['start']) == start]
    assert ref(TASK) == head and ref(PLAN) == plan
    return preserve(name, {'task': head, 'plan': plan, 'finding': finding, 'terminal': observed['terminal'],
                    'actual_roster': roster, 'native_stop': stopped, 'native_identity': native_identity,
                    'disposition': ('Two mandatory source-fidelity corrections can coexist within the same scientific baseline. '
                                    'Preserve both prior passes for their exact versions and require current mapped rechecks before another senior turn.')})


def reconcile():
    task = state()
    assert task['revision'] in (FIRST_HEAD, FIRST_HEAD + 1, FIRST_HEAD + 2)
    o = task['orchestration']
    saved = MANAGER / f'consistency-senior-finding-stop-r{FIRST_HEAD}.json'
    receipt = ref(saved) if saved.exists() else inspect_finding(task, saved.name)
    observation = load(receipt)
    assert observation['plan'] == ref(PLAN)
    if o['assignments'][SENIOR]['state'] != 'completed':
        task = put(task, 'assignment.observe', {'assignment_id': SENIOR, 'receipt': observation['actual_roster']['receipt'],
                   'changes': [observation['finding'], observation['terminal'], receipt]},
                   'Reconciled the stopped Consistency senior source-fidelity finding.',
                   f'Exact inspected senior stop SHA-256 {receipt["sha256"]}.',
                   'Preserve the precise mandatory corrections and return them to their original solvers.')
    if FINDING_ID not in task['orchestration']['artifacts']:
        task = put(task, 'artifact.register', {'artifact_id': FINDING_ID, 'assignment_id': SENIOR,
                   'source_path': observation['finding']['path']}, 'Registered the senior’s exact Consistency source-fidelity finding.',
                   f'Exact finding SHA-256 {observation["finding"]["sha256"]}.', 'Prepare bounded same-round exact source corrections.')
    finding = artifact(task, FINDING_ID)
    assert finding['sha256'] == observation['finding']['sha256'] and task['revision'] == FIRST_HEAD + 2
    print(json.dumps({'task': ref(TASK), 'revision': task['revision'], 'senior_finding': finding, 'stop': receipt}), flush=True)


def prepare(fixed):
    task = state()
    assert task['revision'] == fixed
    head, plan = ref(TASK), ref(PLAN)
    o = task['orchestration']
    assignment = o['assignments'][SENIOR]
    details = load(contract('SEN', SID))
    assert assignment['state'] == 'completed' and assignment['native_id'] == details['native_id']
    assert not o['subtasks'][SID]['active_conflicts']
    mapped, extra_reads, refs, context, _ = stage_senior(task, SID)
    previous = ref(MANAGER / f'consistency-senior-finding-stop-r{FIRST_HEAD}.json')
    finding = artifact(task, FINDING_ID)
    assert load(previous)['finding']['sha256'] == finding['sha256']
    read(finding)
    packet = preserve(f'releases/{SID}/{SENIOR}/consistency-senior-current-set-r{fixed}.json', {
        'kind': 'exact_Consistency_senior_current_return', 'task_before_binding': head, 'plan': plan, 'baseline': details['baseline'],
        'assignment': SENIOR, 'native_id': assignment['native_id'], 'round': o['subtasks'][SID]['round'],
        'original_contract': contract('SEN', SID), 'senior_finding': finding, 'previous_native_stop': previous,
        **mapped, 'scope': details['work'], 'handoff': details['work'] + '/round1/CONSISTENCY-SEN-R1-SYNTHESIS-HANDOFF.json',
    })
    context = deduplicate([*assignment['context'], *context, finding, packet])
    paths = list(dict.fromkeys([*assignment['fit']['reads'], *extra_reads, *[item['path'] for item in [*refs, *context, previous]]]))
    reads = [p for p in paths if not any(p != q and p.startswith(q.rstrip('/') + '/') for q in paths)]
    action = {'assignment': SENIOR, 'native': assignment['native_id'], 'packet': packet, 'context': context,
              'role': assignment['role'], 'fit': {**assignment['fit'], 'reads': reads},
              'stop_identity': load(previous)['native_identity']}
    assert ref(TASK) == head and ref(PLAN) == plan
    prepared = preserve(f'consistency-mapped-senior-return-prepared-r{fixed}.json', {
        'task': head, 'plan': plan, 'at': datetime.now(timezone.utc).isoformat(), 'actions': {'SEN': action}})
    print(json.dumps({'prepared': prepared, 'native': action['native'], 'packet': packet,
                      'context': [item['sha256'] for item in context]}), flush=True)


def release(bound_ref, ack):
    sys.path.insert(0, str(ROOT / 'tools/physics'))
    from source_records import admitted_scope, retained_scope

    task = state()
    revision, head, plan = task['revision'], ref(TASK), ref(PLAN)
    bound = load(bound_ref)
    assert bound['task'] == head and bound['plan'] == plan
    action = load(bound['prepared'])['actions']['SEN']
    details = load(contract('SEN', SID))
    o = task['orchestration']
    current = o['assignments'][SENIOR]
    assert current['context'] == action['context'] and current['fit'] == action['fit'] and current['state'] == 'active'
    assert ack['native_id'] == action['native'] and ack['thread_id'] == bound['stops']['SEN']['thread']
    assert ack['turn_id'] != bound['stops']['SEN']['turn'] and ack['non_waking_handoff_visible']
    assert ack['packet_sha256'] == action['packet']['sha256'] and ack['context_sha256s'] == [r['sha256'] for r in action['context']]
    assert (ack['agents_sha256'], ack['role_sha256']) == (action['role']['agents_sha256'], action['role']['role_sha256'])
    identity = inspect_identity(ack)
    roster = latest_roster()
    running = {row['agent_name'] for row in roster['receipt']['result']['agents'] if row['agent_status'] == 'running'}
    assert running == {'/root', ACTOR, action['native']}
    binding = {'task_path': head['path'], 'assignment': SENIOR, 'actor': action['native'],
               'execution': o['execution_id'], 'generation': o['generation']}
    scope = admitted_scope(binding)
    assert rel(scope) == details['work']
    checkpoint = ref(scope / f'round1/checkpoints/consistency-senior-admission-r{revision}.json')
    checked = load(checkpoint)
    assert checked['task'] == head and checked['plan'] == plan and checked['binding'] == binding and checked['scope'] == rel(scope)
    assert checked['retained_admission']['sha256'] == head['sha256'] and retained_scope(binding, checked['retained_admission']) == scope
    for phase in ('before_start', 'before_shared_interface'):
        value = checked[phase]
        board = load(value) if set(value) == {'path', 'sha256'} else value
        assert board['version'] == 1 and not board['remaining']
    packet = load(action['packet'])
    name = f'releases/{SID}/{SENIOR}/consistency-senior-scientific-release-r{revision}.json'
    result = preserve(name, {'status': 'exact_current_substantive_Consistency_senior_release', 'task': head, 'plan': plan,
                 'revision': revision, 'binding': binding, 'scope': rel(scope), 'baseline': details['baseline'], 'policy': details['policy'],
                 'common_packet': details['common_packet'], 'contract': contract('SEN', SID), 'packet': action['packet'],
                 'actual_verified_ready': ref(MANAGER / f'{SENIOR}-verified-ready.json'), 'native_identity': identity, 'actual_roster': roster,
                 'checkpoint': checkpoint, 'handoff': packet['handoff'], 'current_candidates': packet['current_candidates'],
                 'passing_reviews': packet['passing_reviews'], 'senior_finding': packet['senior_finding']})
    assert ref(TASK) == head and ref(PLAN) == plan
    print(json.dumps({'task': head, 'revision': revision, 'release': result}), flush=True)


if __name__ == '__main__':
    operation, *arg = sys.argv[1:]
    if operation == 'reconcile':
        reconcile()
    elif operation == 'prepare':
        prepare(int(arg[0]))
    elif operation == 'bind':
        bind(int(arg[0]), phase='senior-return', version=3)
    else:
        assert operation == 'release'
        release(ref(arg[0]), json.load(sys.stdin))
