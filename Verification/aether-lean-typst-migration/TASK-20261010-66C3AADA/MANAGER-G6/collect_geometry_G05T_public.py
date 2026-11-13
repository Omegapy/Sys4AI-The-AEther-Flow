"""Verify the real stopped G05T public operation and close Geometry on verified evidence."""

import json
import sys

from collect_geometry_reviews import put
from geometry_G05T_public_release import BOUND, REVIEW
from geometry_board import preserve
from geometry_initial_stop import latest_roster
from geometry_integration_release import IMPL, last_stop
from inspect_geometry_delivery_closure import SOURCE, SYNTHESIS
from prepare_geometry import PLAN, SID, load
from task_operations import ACTOR, MANAGER, ROOT, TASK, artifact, read, ref, state, task_state


DIRECTORY = MANAGER / 'releases/GEOMETRY/G6-GEOMETRY-IMPL'
INSPECTION = f'geometry-G05T-originating-public-manager-inspection-r{BOUND}.json'
RESULT_ID = 'G6-RESULT-GEOMETRY-INTEGRATED-R1'
PROOF_DISPOSITION_REVISION = BOUND + 2


def inspect(task):
    sys.path.insert(0, str(ROOT / 'tools/physics'))
    import records_v2
    from run_confined import native_processes

    assert task['revision'] == BOUND
    head, plan = ref(TASK), ref(PLAN)
    release_ref = ref(DIRECTORY / f'geometry-G05T-originating-public-release-r{BOUND}.json')
    release = load(release_ref)
    admission = load(release['admission'])
    packet = load(release['packet'])
    handoff_ref = ref(release['handoff'])
    handoff = load(handoff_ref)
    assert handoff['task'] == release['task'] == admission['task'] == head
    assert handoff['plan'] == release['plan'] == admission['plan'] == plan
    assert handoff['release'] == release_ref and handoff['admission'] == release['admission']
    assert handoff['binding'] == release['binding'] == admission['binding']
    assert handoff['packet'] == release['packet'] == admission['packet']
    assert handoff['native_identity'] == admission['native_identity']
    assert (handoff['claim'], handoff['obligation'], handoff['acceptance']) == ('G05T', 'OB-G05T', packet['acceptance'])
    for key in ('target', 'candidate', 'review', 'scientific_review', 'nonvacuity_review', 'exports'):
        assert handoff[key] == packet[key]
    assert handoff['target_approval'] == packet['approval'] and handoff['prior_native_runs'] == packet['runs']
    assert handoff['ordered_declarations'] == packet['names'] and len(packet['names']) == 7
    assert handoff['proof_limits'] == packet['python_limits']
    assert (handoff['public_calls_started'], handoff['new_lean_calls'], handoff['canonical_writes'], handoff['external_deliveries']) == (1, 0, 0, 0)
    roster = latest_roster()
    statuses = {row['agent_name']: row['agent_status'] for row in roster['receipt']['result']['agents']}
    assert statuses['/root'] == statuses[ACTOR] == 'running'
    native = handoff['native_identity']['native_id']
    assert set(statuses[native]) == {'completed'}
    native_stop = last_stop(native, handoff['native_identity'])

    operation = load(handoff['operation'])
    terminal = load(handoff['terminal'])
    observation = terminal['observation']
    limits = packet['python_limits']
    assert operation['entry_point'] == 'formal_check.publish_check'
    assert operation['payload'] == handoff['payload'] and operation['release'] == release_ref
    assert terminal['operation'] == handoff['operation'] and terminal['release'] == release_ref
    assert terminal['limits'] == operation['limits'] == limits and limits['total_seconds'] == 300 and limits['memory_bytes'] == 8 << 30
    assert operation['task'] == terminal['task'] == head and operation['plan'] == terminal['plan'] == plan
    assert observation['terminal_reaped'] and observation['descendants_terminal'] and not observation['remaining_processes']
    assert not observation['descendant_inventory_unknown']
    assert handoff['terminal_status'] == observation['status']
    [child] = observation['observed_processes']
    assert all(operation['process'][k] == child[k] for k in ('pid', 'pgid', 'start'))
    supervisor = load(terminal['launch_intent'])['supervisor']
    processes = native_processes()
    for row in (child, supervisor):
        assert processes.get(row['pid'], {}).get('start') != row['start']
    assert handoff['actual_return_receipt'] == terminal['actual_return'] and handoff['exact_refusal'] == terminal['refusal']
    assert handoff['retained_attempt'] == terminal['retained_attempt']
    preparation = load(handoff['preparation'])
    assert preparation['owner'] == handoff['formal_owner'] and preparation['payload'] == handoff['payload']
    assert preparation['preserved'] == handoff['preserved']
    assert len(handoff['board_checkpoints']) == 4
    for phase, reference in handoff['board_checkpoints'].items():
        board = load(reference)
        assert board['checkpoint'] == phase and board['task'] == head and board['release'] == release_ref
        assert board['exit'] == 0 and not board['stderr'] and json.loads(board['stdout'])['total'] == 0

    public = handoff['actual_public_record']
    passed = handoff['status'] == 'installed_public_check_passed'
    if passed:
        assert observation['status'] == 'passed' and observation['exit_code'] == 0
        assert observation['peak_sampled_rss_bytes'] <= limits['memory_bytes']
        returned = load(handoff['actual_return_receipt'])
        assert returned['operation'] == handoff['operation'] and returned['actual_public_call_count'] == 1
        assert returned['actual_return'] == public == handoff['retained_attempt'] and not handoff['exact_refusal']
        assert returned['seconds_to_return'] <= limits['total_seconds']
        assert read(public) == read(handoff['payload'])
        value = records_v2.leaf(public, 'formal_check')
        a = records_v2.owner(value['admission'], writer_paths=[public['path']])
        assert a['assignment_id'] == IMPL and a['native_id'] == native and a['baseline'] == packet['baseline']['sha256']
        assert value['admission'] == handoff['formal_owner'] and value['admission']['admission']['sha256'] == head['sha256']
        assert (value['target'], value['target_approval'], value['exports'], value['input_closure'], value['runs']) == (
            packet['target'], packet['approval'], packet['exports'], packet['input_closure'], packet['runs'])
        assert [records_v2.leaf(item, 'declaration_export')['declaration'] for item in value['exports']] == packet['names']
        for kind in ('scientific_review', 'nonvacuity_review'):
            assert value[kind] == [packet[kind]]
        for gate, evidence in packet['gate_leaves'].items():
            assert value[gate]['state'] == 'passed' and value[gate]['applicability'] == 'current' and value[gate]['evidence'] == [evidence]
    else:
        assert handoff['status'] == 'installed_public_check_refused' and public is None
        if handoff['exact_refusal']:
            refusal = load(handoff['exact_refusal'])
            assert refusal['operation'] == handoff['operation'] and refusal['process'] == operation['process']
        if handoff['retained_attempt']:
            read(handoff['retained_attempt'])
    assert ref(TASK) == head and ref(PLAN) == plan
    return {'status': handoff['status'], 'task': head, 'plan': plan, 'actual_roster': roster, 'native_stop': native_stop,
            'handoff': handoff_ref, 'terminal': handoff['terminal'], 'public_record': public, 'exact_refusal': handoff['exact_refusal'],
            'operation': handoff['operation'], 'retained_attempt': handoff['retained_attempt'], 'names': packet['names'],
            'target': packet['target'], 'scientific_review': packet['scientific_review'], 'nonvacuity_review': packet['nonvacuity_review'],
            'actual_return': handoff['actual_return_receipt'], 'peak_rss': observation['peak_sampled_rss_bytes'],
            'seconds_from_launch_to_reap': terminal['seconds_from_launch_to_reap'], 'observed_terminal_status': observation['status']}


def collect():
    task = state()
    path = MANAGER / INSPECTION
    if not path.exists():
        preserve(INSPECTION, inspect(task))
    inspected = ref(path)
    checked = load(inspected)
    assert checked['plan'] == ref(PLAN)
    passed = checked['status'] == 'installed_public_check_passed'
    artifact_id = 'G6-GEOMETRY-IMPL-R1-G05T-' + ('PUBLIC-CHECK' if passed else 'PUBLIC-ATTEMPT')
    o = task['orchestration']
    if o['assignments'][IMPL]['state'] != 'completed':
        task = put(task, 'assignment.observe', {'assignment_id': IMPL, 'receipt': checked['actual_roster']['receipt'],
                    'changes': [checked['handoff'], checked['terminal'], inspected]},
                    'Reconciled the originating Geometry implementer after the exact installed public proof call.',
                    f'Actual same-native and Python process stops inspected at SHA-256 {inspected["sha256"]}.',
                    'Record the actual public operation and its exact outcome.')
    if artifact_id not in task['orchestration']['artifacts']:
        task = put(task, 'artifact.register', {'artifact_id': artifact_id, 'assignment_id': IMPL, 'source_path': checked['handoff']['path']},
                    'Registered the exact stopped originating G05T public handoff.',
                    f'Actual status {checked["status"]}. Evidence SHA-256 {checked["handoff"]["sha256"]}.',
                    'Verify the full current Geometry result through the installed owner.' if passed else 'Resolve the observed public proof refusal while preserving the exact attempt and source.')
    assert artifact(task, artifact_id)['sha256'] == checked['handoff']['sha256']
    print(json.dumps({'task': ref(TASK), 'inspection': inspected, 'artifact': artifact(task, artifact_id), 'status': checked['status']}), flush=True)
    return task, inspected, artifact_id


def verify(task, inspected, public_artifact):
    checked = load(inspected)
    o = task['orchestration']
    s = o['subtasks'][SID]
    assert not task_state.orch.unresolved(o, manager=False)
    assignments = {aid: a for aid, a in o['assignments'].items() if a['subtask_id'] == SID}
    assert len(assignments) == 6 and all(a['state'] == 'completed' for a in assignments.values())
    assert len({a['native_id'] for a in assignments.values()}) == 6
    assert all(a['settings'] == o['settings'] for a in assignments.values())

    delivery_ref = ref(MANAGER / f'geometry-exact-delivery-closure-inspection-r{BOUND}.json')
    delivery = load(delivery_ref)
    assert delivery['plan'] == checked['plan'] == ref(PLAN) and delivery['task'] == checked['task']
    assert delivery['baseline'] == s['digest'] and delivery['criteria'] == s['baseline']['criteria']
    for path, reference in delivery['installed_sources'].items():
        assert ref(path) == reference
    draft = delivery['draft']
    for key in ('source', 'record', 'pdf', 'label_inventory', 'all_page_observation'):
        read(draft[key])
    read(delivery['claim_dispositions'])
    board_ref = ref(MANAGER / f'geometry-final-verification-r{PROOF_DISPOSITION_REVISION}-board.json')
    board = load(board_ref)
    assert board['plan'] == checked['plan'] and not board['material']
    assert not board['assessment']['pending'] and board['assessment']['eligible']

    assert len(checked['names']) == 7 and set(checked['names']) <= set(delivery['named_candidate_theorems'])
    checked_names = []
    unresolved_G05T = None
    if checked['status'] == 'installed_public_check_passed':
        read(checked['public_record'])
        checked_names = checked['names']
    else:
        sys.path.insert(0, str(ROOT / 'tools/physics'))
        from run_confined import native_processes

        assert checked['status'] == 'installed_public_check_refused' and checked['observed_terminal_status'] == 'timeout'
        assert checked['public_record'] is None and checked['actual_return'] is None
        diagnostic_ref = ref(MANAGER / f'geometry-G05T-comparison-reuse-diagnostic-r{BOUND}.json')
        diagnostic = load(diagnostic_ref)
        assert diagnostic['task'] == board['task'] and diagnostic['plan'] == board['plan']
        assert diagnostic['originating_timeout'] == checked['terminal']
        assert diagnostic['installed_writes'] == diagnostic['public_proof_credit'] == 0
        assert diagnostic['limits']['total_seconds'] == 300 and diagnostic['limits']['observed_rss_bytes'] == 8 << 30
        observation = diagnostic['observation']
        assert observation['status'] == 'timeout' and observation['exit_code'] == -9
        assert observation['terminal_reaped'] and observation['descendants_terminal'] and not observation['remaining_processes']
        processes = native_processes()
        assert all(processes.get(p['pid'], {}).get('start') != p['start'] for p in observation['observed_processes'])
        read(checked['retained_attempt'])
        frozen = load(ref(MANAGER / 'dynamics-frozen-input-inspection-r1896.json'))
        inventory = load(frozen['inventory'])
        corpus = {row['claim_id']: ({'leaf': leaf, 'json_pointer': f'/claims/{index}'}, row)
                  for leaf in inventory['claims'] for index, row in enumerate(load(leaf)['claims'])}
        assert len(corpus) == inventory['canonical_claim_count'] == 138
        direct = {claim for claim, (_, row) in corpus.items() if 'G05T' in row['dependencies']}
        assert direct == {'G04M'} and corpus['G04M'][1]['obligation']['id'] == 'OB-G04M'
        assert {'claim_id': 'G05T', 'kind': 'proof_support'} in corpus['G04M'][1]['dependency_edges']
        context = {claim for claim, (_, row) in corpus.items() if 'G04M' in row['dependencies']}
        assert context == {'G04'} and corpus['G04'][1]['disposition'] == 'interpretive_or_methodological'
        assert {'claim_id': 'G04M', 'kind': 'context'} in corpus['G04'][1]['dependency_edges']
        assert all(corpus[claim][1]['disposition'] == 'formalized_checked' for claim in ('G06', 'G07'))
        unresolved_G05T = {
            'claim': 'G05T', 'obligation': 'OB-G05T', 'disposition': 'qualified_native_candidate_with_individually_unresolved_public_proof_acceptance',
            'target': checked['target'], 'named_declarations': checked['names'], 'public_acceptance': 'unverified',
            'actual_public_timeout': checked['terminal'], 'retained_prevalidation_attempt': checked['retained_attempt'],
            'comparison_reuse_diagnostic_timeout': diagnostic_ref,
            'candidate': artifact(task, 'G6-GEOMETRY-IMPL-R1-G05T-NATIVE-CANDIDATE'),
            'scientific_review': checked['scientific_review'], 'nonvacuity_review': checked['nonvacuity_review'],
            'affected_claims': {
                'G04M': {'row': corpus['G04M'][0], 'dependency': 'proof_support', 'remaining': 'Actual overlap-chart naturality of the projected gradient and Levi-Civita connection plus each scalar contraction correspondence remain individual duties.'},
                'G04': {'row': corpus['G04'][0], 'dependency': 'context', 'disposition': 'Interpretive and methodological source-boundary scope stays exact.'},
                'existing_G06_G07': {'rows': [corpus[claim][0] for claim in ('G06', 'G07')], 'scope': 'Existing checked ordered-bilinear projector identities retain their exact current scopes.'},
            },
            'remaining_work': 'Complete the current exact public validation of the existing seven typed declarations and approved evidence within the retained whole-run bound. The originating call and the isolated pure comparison-reuse experiment both reached 300 seconds. Compilation, fresh Lean kernel replay, target comparison, axiom audit, finite-basis correspondence and admissible Lorentz witness remain scoped candidate support.',
        }
    retained = {name: row for name, row in delivery['named_candidate_theorems'].items() if name not in checked_names}
    assert len(checked_names) + len(retained) == 36
    duties = preserve(f'geometry-current-formal-dispositions-r{BOUND}.json', {
        'current_public_record': checked['public_record'], 'target': checked['target'],
        'exact_current_new_theorems': checked_names, 'scientific_review': checked['scientific_review'],
        'nonvacuity_review': checked['nonvacuity_review'], 'individually_unresolved_G05T': unresolved_G05T,
        'remaining_named_candidate_theorem_duties': retained,
        'definition_evidence': delivery['candidate_definition'], 'frozen_claim_dispositions': delivery['claim_dispositions'],
        'scope': 'The finite-basis inverse-component correspondence and normalized admissible Lorentz witness are recorded by independent review. Each pending named declaration retains its exact compiled statement and its individual correspondence or mathematical obligation. The claims remain within the adopted GR model and exact assumptions.'})
    details = preserve(f'geometry-final-manager-verification-r{BOUND}.json', {
        'status': 'verified_exact_current_Geometry_source_formal_correspondence_and_native_draft',
        'baseline': s['digest'], 'round': s['round'], 'task_before_result': checked['task'], 'plan_before_result': checked['plan'],
        'current_new_theorems': len(checked_names), 'named_candidate_theorem_duties': len(retained),
        'claim_counts': delivery['counts'], 'formal_dispositions': duties, 'public_inspection': inspected,
        'public_obligation': unresolved_G05T,
        'exact_delivery_inspection': delivery_ref, 'draft': draft, 'board': board_ref, 'material_threads': board['material'],
        'all_owned_processes_stopped': True, 'completed_owners': {aid: a['native_id'] for aid, a in assignments.items()},
        'current_synthesis': artifact(task, SYNTHESIS), 'current_implemented_source': artifact(task, SOURCE),
        'current_public_artifact': artifact(task, public_artifact), 'current_review_artifact': artifact(task, REVIEW),
        'family_review': 'TASK-030', 'canonical_cutover': 'TASK-031'})
    acceptance = assignments[IMPL]['acceptance_id']
    evidence = [details, delivery_ref, inspected, duties, board_ref]
    changes = [*delivery['installed_sources'].values(), draft['record'], draft['pdf']]
    limitations = ['The named individual proof and correspondence duties remain in the verified dispositions. Final all-page family review is TASK-030.']
    formal_summary = 'with seven current accepted G05T theorems'
    if unresolved_G05T:
        evidence.append(unresolved_G05T['comparison_reuse_diagnostic_timeout'])
        limitations.append('The G05T public acceptance operation timed out under the fixed bound. The seven exact declarations retain their current candidate support and individual unresolved acceptance obligation.')
        formal_summary = 'with the precise unresolved G05T public acceptance duty and its retained proof evidence'
    else:
        changes.append(checked['public_record'])
    if RESULT_ID not in o['results']:
        task = put(task, 'result.record', {'result_id': RESULT_ID, 'assignment_id': IMPL, 'baseline': s['digest'], 'round': s['round'],
                   'acceptance_id': acceptance, 'artifact_ids': [SOURCE, public_artifact],
                   'changes': changes, 'checks': evidence, 'limitations': limitations},
                   f'Recorded the originating integrated Geometry implementation {formal_summary}.',
                   f'Exact proof disposition, source and qualified draft verification SHA-256 {details["sha256"]}.',
                   'Verify every original TASK-016 criterion through the installed Task owner.')
    if not task['orchestration']['subtasks'][SID]['verified']:
        criteria = [
            f'The exact 70-claim packet, 43 distinct owner duties and 25 dependency-reuse records were reopened {formal_summary}. Existing scoped evidence and each named duty retain exact targets and arguments.',
            'Verified all 77 current labels, 36 original equation labels, four exact citations and 67 source occurrence claims across 34 source view groups. The eight current draft previews match the accepted scientific source and reviewed rendering.',
            'The shared homes and original dependencies remain exact. Both current independent solvers, both mapped reviewers, the senior and the separate implementer are distinct completed owners. The exact source boundary and adopted GR scopes were independently verified.',
        ]
        task = put(task, 'subtask.verify', {'subtask_id': SID, 'baseline': s['digest'], 'round': s['round'], 'result_id': RESULT_ID,
                   'acceptance_id': acceptance, 'artifacts': [SOURCE, public_artifact, SYNTHESIS, REVIEW],
                   'criteria': [{'criterion': criterion, 'evidence': observation} for criterion, observation in zip(delivery['criteria'], criteria, strict=True)],
                   'inspection': evidence}, 'Verified all original Geometry criteria and the exact current result.',
                   f'Exact current Geometry verification SHA-256 {details["sha256"]}.',
                   'Record the verified TASK-016 completion through the managed Plan owner.')
    v = task['orchestration']['subtasks'][SID]['verified'][-1]
    assert v['result_id'] == RESULT_ID and details in v['inspection']
    print(json.dumps({'task': ref(TASK), 'revision': task['revision'], 'verification': details}), flush=True)


if __name__ == '__main__':
    current, inspection, public = collect()
    if sys.argv[1:] == ['verify']:
        verify(current, inspection, public)
