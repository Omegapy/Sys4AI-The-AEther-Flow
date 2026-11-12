"""Prepare the exact originating ModelIdentity candidate continuation."""

from copy import deepcopy
from datetime import datetime, timezone
import json

import formal_check as formal
import records_v2 as records
from source_records import reference as reopen_reference
from task_operations import MANAGER, ROOT, TASK, artifact, encoded, keep, read, ref, state, task_state

FOLDER = 'native-proof-memory-r1697'
NAME = 'G6-FOUNDATIONS-IMPL'
ADOPTION = MANAGER / 'foundations-model-identity-target-adoption-r1755/adoption.json'
CARRIER = 'G6-FOUNDATIONS-INTEGRATION-TARGETS-R2-MODEL-IDENTITY-CARRIER'


def load(reference):
    return json.loads(read(reference))


def covered(path, grants):
    return any(path == prefix or path.startswith(prefix.rstrip('/') + '/') for prefix in grants)


def main():
    task_ref = ref(TASK)
    task = state()
    assert task['revision'] == 1759 and task_ref['sha256'] == '8a749d11cb2673e6762bc6e6583c87cf7de0f8362a3d1b5aaaf2406fa4a31aac'
    orchestration = task['orchestration']
    assignment = orchestration['assignments'][NAME]
    assert assignment['state'] == 'completed' and assignment['round'] == 6
    prior_contract_ref = ref(MANAGER / FOLDER / 'G6-FOUNDATIONS-IMPL-logic-current-contract-r1731.json')
    prior = load(prior_contract_ref)
    assert prior['role']['agents_sha256'] == assignment['role']['agents_sha256']
    assert prior['role']['role_sha256'] == assignment['role']['role_sha256']
    task_state.orch.role(prior['role'], ROOT)
    assert prior['expected_native_id'] == assignment['native_id'] and prior['expected_thread_id'] == '01a1cced-3dd9-7420-b531-6648202a1f43'
    assert prior['writes'] == assignment['fit']['writes'] == [prior['work']]
    last_stop = ref(MANAGER / FOLDER / 'foundations-originating-logic-public-stopped-inspection-r1744.json')
    assert last_stop['sha256'] == '5c5ce3892dfe11d6bc4fec58b3695c8efa6de51740d1ed0aa1f1269a55aaea24'
    load(last_stop)
    adoption = ref(ADOPTION)
    adopted = load(adoption)
    assert adopted['status'] == 'exact_independent_ModelIdentity_target_adopted'
    assert adopted['task_adoption_sha256'] == task_ref['sha256'] and adopted['revision'] == task['revision']
    target = records.target(adopted['target'])
    assert target['problem_id'] == 'D29' and len(target['declarations']) == 9
    assert {row['declaration_kind'] for row in target['declarations']} == {'theorem'}
    assert len(adopted['separate_inductive_statements']) == 2
    assert {row['declaration_kind'] for row in adopted['separate_inductive_statements']} == {'inductive'}
    assert target['environment_closure'] == adopted['environment']
    assert adopted['trust_policy'] == target['trust_policy']
    approvals = records.leaf(adopted['approval'],'target_approval')
    records.manager_owner(approvals['owner'],record=adopted['approval'])
    assert approvals['target'] == adopted['target'] and approvals['decision'] == 'approved'
    environment = formal._leaf(adopted['environment'],'environment')
    assert environment['additional_imports'] == [adopted['operative_logic']]
    logic = artifact(task, 'G6-FOUNDATIONS-MODEL-IDENTITY-LOGIC-IMPORT')
    assert adopted['operative_logic'] == load(logic)['operative_import_compilation']
    logic_public = artifact(task, 'G6-FOUNDATIONS-IMPL-R6-LOGIC-CURRENT-PUBLIC')
    assert logic_public['sha256'] == '89aaa35983d357b3d3884aed0e9a2f81b72602b06fd218e0130a0c6ed2ae0fdf'
    carrier = artifact(task,CARRIER)
    assert carrier['sha256'] == '6a52c7aeb88a08a9ff016e8e75b65be75cdfe0c7924018acf9940d4527465ca9'
    old_typed = artifact(task,'G6-FOUNDATIONS-INTEGRATION-TARGETS-R2-MODEL-IDENTITY-TYPES-WITNESS')
    canonical = ref('aether-flow-ontology/lean/AEtherFlow/Recovery/ModelIdentity.lean')
    assert canonical['sha256'] == '931c7a4857985b384a50d460c29fe83a8a6cd6a190d4889cd32f07044ff726bb'
    retained_candidate = ref(MANAGER / 'foundations-model-identity-native-preliminary-r1697.json')
    old = load(retained_candidate)
    assert old['canonical_model_identity_source'] == canonical
    original_packet = ref(MANAGER / FOLDER / 'foundations-model-identity-independent-target-packet-r1748.json')
    scope = load(original_packet)['selected_exact_declarations']
    scope_names = [row['declaration'] if isinstance(row,dict) else row for row in scope]
    assert set(scope_names) == {row['declaration'] for row in target['declarations']+adopted['separate_inductive_statements']}
    assert len(scope_names) == 11
    native_inspection = load(adopted['stopped_carrier_inspection'])
    assert native_inspection['typed']['theorem_count'] == 9
    assert native_inspection['all_owned_processes_stopped'] and native_inspection['witness_observation']
    operations = [
        'Compile the exact unchanged canonical ModelIdentity source with the exact independent LogicalScope import, the selected 8 GiB profile and fresh originating ownership.',
        'Export the complete exact module for all eleven selected names. Freshly replay the exact compiled object with the same import.',
        'Run the installed strict environment and declaration comparison under the current 8 GiB and 300-second Python bounds. Compare all expected shared rows, selected types and universes, allowed axioms, and independently trusted imports.',
        'Prepare nine theorem declaration exports and exact input-closure and audit leaves. Prepare two separate inductive statement locators against the same approved environment. Keep proof status unverified during this phase.',
        'Return the exact stopped typed candidate and current review inputs for the mapped independent reviewer. The actual public operations are a later separate originating release.',
    ]
    packet = {
        'status':'prepared_exact_originating_ModelIdentity_candidate_no_dispatch','at':datetime.now(timezone.utc).isoformat(),
        'original_plan_unit':'TASK-015','original_scope':prior['current_scope'],'accepted_synthesis':prior['synthesis'],
        'acceptance':prior['acceptance'],'canonical_source':canonical,'historical_originating_candidate':retained_candidate,
        'exact_independent_carrier':carrier,'registered_independent_types_and_witness':old_typed,
        'operative_Logic_selection':logic,'operative_Logic_compile':adopted['operative_logic'],'prior_public_Logic':logic_public,
        'adoption':adoption,'theorem_target':adopted['target'],'target_approval':adopted['approval'],'environment':adopted['environment'],
        'source_model':adopted['source_model'],'question':adopted['question'],'admissibility':adopted['admissibility'],
        'trusted_complete_export':adopted['trusted_complete_export'],'selected_query':scope_names,
        'theorem_count':9,'separate_structure_statements':adopted['separate_inductive_statements'],
        'native_profile':environment['profile'],'native_boundary':environment['qualification'],
        'native_import_qualification':environment['import_qualification'],'operations':operations,
        'stopped_previous_native_owner':last_stop,'required_review':'Mapped Foundations RB science and nonvacuity on exact current theorem export leaves.',
    }
    packet_name = f'{FOLDER}/foundations-originating-model-identity-candidate-packet-r1759.json'
    if (MANAGER / packet_name).exists():
        packet_ref = ref(MANAGER / packet_name)
        retained_packet = load(packet_ref)
        assert retained_packet == {**packet, 'at': retained_packet['at']}
    else:
        packet_ref = keep(packet_name,encoded(packet))
    name = f'{NAME}-ModelIdentity-current-contract-r1759.json'
    contract_path = (MANAGER/FOLDER/name).relative_to(ROOT).as_posix()
    special = [
        adoption, packet_ref, logic, logic_public, carrier, old_typed, canonical, retained_candidate,
        adopted['stopped_carrier_inspection'], last_stop, native_inspection['witness_observation'],
    ]
    reads = list(prior['reads'])
    for item in [*adopted['trusted_references'], *special]:
        if item['path'].startswith('/'):
            assert item['path'] == '/usr/bin/sandbox-exec'
            continue
        reopen_reference(item)
        if not covered(item['path'],reads):
            reads.append(item['path'])
    reads.append(contract_path)
    assert len(reads) == len(set(reads))
    policy_asset = ref('.agents/skills/agent-task/assets/task-capacity-TASK-20261010-66C3AADA.json')
    assert policy_asset['sha256'] == '78360c9117deada7289ef3fe1c26f7477a591dd5eaae62d4491445ed22c94710'
    predecessor = load(policy_asset)['exceptions'][0]['successor']['predecessor']
    reopen_reference(predecessor)
    assert covered(predecessor['path'],reads)
    fit = deepcopy(assignment['fit'])
    fit.update(
        objective='Produce the exact current originating ModelIdentity candidate for original Foundations TASK-015.',
        deliverable='Qualified compile, complete export, fresh replay, strict typed checks and stopped exact handoff for nine theorems and two statement-only inductive declarations.',
        risk='Changes to the independent carrier, canonical science, Logic import or conclusions about physical model identity.',
        stop='Stop after the exact typed candidate and its review inputs, or after the first exact bounded refusal.',
        reads=reads,
    )
    formal._exclude_trusted_writes({'fit':fit},adopted['trusted_references'])
    context_before_contract=[prior['baseline'],prior['policy'],prior['synthesis'],logic,adoption,packet_ref]
    contract = {
        **prior, 'packet':packet_ref,'adoption':adoption,'role':assignment['role'],'context_before_contract':context_before_contract,
        'reads':reads,'fit':fit,'current_scope':prior['current_scope'],'prior_originating_stop':last_stop,
        'work_phase':'native_current_model_identity_candidate','exact_independent_carrier':carrier,
        'canonical_source':canonical,'native_owner_phase':'read_only_until_current_admission_and_separate_release',
    }
    contract_ref = keep(f'{FOLDER}/{name}',encoded(contract))
    assert contract_ref['path'] == contract_path
    context=[*context_before_contract,contract_ref]
    for reference in [*context,*prior['required_reads_in_order']]:
        read(reference)
        assert covered(reference['path'],reads), reference
    task_state.orch.fit(fit,ROOT)
    result=keep(f'{FOLDER}/foundations-originating-model-identity-prepared-r1759.json',encoded({
        'status':'prepared_same_existing_originating_native_context','at':datetime.now(timezone.utc).isoformat(),
        'task':task_ref,'contract':contract_ref,'packet':packet_ref,'context':context,'fit':fit,
        'prior_observed_stop':last_stop,'prior_contract':prior_contract_ref,'native':prior['expected_native_id'],
        'thread':prior['expected_thread_id'],'exact_trusted_closure_count':len(adopted['trusted_references']),
        'owner_selected_retained_predecessor':predecessor,
    }))
    print(json.dumps({'prepared':result,'contract':contract_ref,'context':context,'read_grants':len(reads)}),flush=True)


if __name__ == '__main__':
    main()
