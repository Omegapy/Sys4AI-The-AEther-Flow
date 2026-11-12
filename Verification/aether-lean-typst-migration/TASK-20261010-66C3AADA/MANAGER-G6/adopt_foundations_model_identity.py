"""Adopt a verified independent ModelIdentity carrier and finite witness."""

import argparse
from datetime import datetime, timezone
import json

import formal_check as formal
import records_v2 as records
from source_records import task_record
from task_operations import MANAGER, TASK, artifact, encoded, keep, read, ref, state

WORKER = 'G6-FOUNDATIONS-INTEGRATION-TARGETS'
SUBTASK = 'FOUNDATIONS-INTEGRATION-TARGETS'
OUTPUT = 'foundations-model-identity-target-adoption-r1755'
PRIOR_LOGIC = 'foundations-logic-target-adoption-r1726-v2'
PROFILE_SHA = '2ebfeda886e1d2125753601d709de64875e09f0515a9fed541712e04e55c879d'
NATIVE_FORMAL_SHA = 'ce97f4c83ede6f427bb01f13e1c94817ef74efa27fc796787bef1fbde440ac17'


def load(reference):
    return json.loads(read(reference))


def write(folder, name, value, *, formal_kind=None, record_kind=None):
    if formal_kind is not None:
        formal._shape(value, formal_kind)
    if record_kind is not None:
        records.shape(value, record_kind)
    return formal._write_once(folder / name, value)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('revision', type=int)
    parser.add_argument('inspection_path')
    parser.add_argument('inspection_sha256')
    arguments = parser.parse_args()
    inspection_ref = {'path': arguments.inspection_path, 'sha256': arguments.inspection_sha256}
    inspection = load(inspection_ref)
    assert inspection['status'] == 'passed_exact_stopped_independent_ModelIdentity_carrier_inspection'
    assert inspection['all_owned_processes_stopped'] and inspection['assignment'] == WORKER
    template, witness, operative_logic = (inspection[key] for key in ('template', 'witness', 'operative_logic_compile'))
    typed = inspection['typed']
    task_ref = ref(TASK)
    task = state()
    orchestration = task['orchestration']
    target_work = orchestration['subtasks'][SUBTASK]
    assert task['revision'] == arguments.revision and orchestration['assignments'][WORKER]['state'] == 'completed'
    assert target_work['round'] == 2 and target_work['verified'][-1]['round'] == 2
    assert inspection_ref in target_work['verified'][-1]['inspection']
    logic_selection_ref = artifact(task, 'G6-FOUNDATIONS-MODEL-IDENTITY-LOGIC-IMPORT')
    logic_selection = load(logic_selection_ref)
    assert operative_logic == logic_selection['operative_import_compilation']
    scope_ref = ref(MANAGER / 'native-proof-memory-r1697/foundations-model-identity-D29-target-scope.json')
    assert scope_ref['sha256'] == '0964f505c3a9987f4c0033af6fd87ebf8560d1b92043c88d6f03287a4c97f0d3'
    scope = load(scope_ref)

    export, header, rows = formal._raw_export(template['export'])
    module = 'AEtherFlow.Recovery.ModelIdentity'
    assert header['module'] == module and export['compile'] == template['compile']
    assert export['sources'] == [template['source']] and export['imports'] == [operative_logic]
    assert export['owner']['binding']['assignment'] == WORKER and export['profile']['sha256'] == PROFILE_SHA
    serializer = typed['serializer']
    statements = []
    theorems = []
    for name, leaf_ref in typed['selected'].items():
        actual = rows[name]
        leaf = formal._leaf(leaf_ref, 'elaborated_type')
        assert actual['origin'] == module and actual['kind'] in {'theorem', 'inductive'}
        assert leaf['serializer'] == serializer and leaf['expression'] == actual['type'] and leaf['universes'] == actual['universes']
        declaration = {'module': module, 'declaration': name, 'declaration_kind': actual['kind'],
                       'target_specification_source': template['source'], 'elaborated_type': leaf_ref, 'serializer': serializer}
        if actual['kind'] == 'theorem':
            theorems.append(declaration)
        else:
            statements.append(declaration)
    assert len(theorems) == 9 and {d['declaration'] for d in statements} == {f'{module}.Model', f'{module}.ParameterBundle'}

    witness_export, _, witness_rows = formal._raw_export(witness['export'])
    witness_replay, _, _ = formal._execution(witness['replay'])
    assert witness_export['compile'] == witness_replay['compile'] == witness['compile']
    assert witness_export['sources'] == witness_replay['sources'] == [witness['source']]
    assert witness_export['objects'] == witness_replay['objects']
    assert witness_export['profile'] == witness_replay['profile'] == export['profile']
    assert operative_logic in witness_export['imports']
    dependencies = inspection['witness_import_row_sha256s']
    assert len(dependencies) == 8 and not any(name not in rows or rows[name] != witness_rows[name] for name in dependencies)
    assert {name for name, row in witness_rows.items() if row['kind'] == 'axiom'} <= formal.ALLOWED_AXIOMS

    manager = orchestration['assignments'][orchestration['manager_id']]
    binding = {'task_path': task_ref['path'], 'assignment': orchestration['manager_id'],
               'actor': orchestration['writer'], 'execution': orchestration['execution_id'], 'generation': orchestration['generation']}
    assert manager['native_id'] == binding['actor'] and task_record(binding) == task
    admission_name = f'{OUTPUT}-manager-admission-{task_ref["sha256"]}.json'
    snapshot = MANAGER / admission_name
    if snapshot.exists():
        admission = ref(snapshot)
        assert read(admission) == read(task_ref)
    else:
        admission = keep(admission_name, read(task_ref))
    owner = {'binding': binding, 'admission': admission, 'baseline': manager['baseline']}
    records.manager_owner(owner)
    folder = MANAGER / OUTPUT
    folder.mkdir(exist_ok=True)

    old_environment = load(ref(MANAGER / PRIOR_LOGIC / 'environment.json'))
    assert old_environment['profile'] == export['profile'] and old_environment['qualification'] == export['qualification']
    assert old_environment['adapter']['sha256'] == NATIVE_FORMAL_SHA
    assert read(old_environment['serializer']) == read(serializer)
    environment = {**old_environment, 'serializer': serializer, 'trusted_module': template['compile'],
                   'additional_imports': [operative_logic]}
    environment_ref = write(folder, 'environment.json', environment, formal_kind='environment')
    formal._environment(environment_ref)

    limitations = [
        'The exact target has nine conditional transport and observation theorems. The two structural declarations have a separate statement-only check.',
        'The trusted carrier fixes expressions, universes, shared support and imports. Its theorem placeholders contribute no proof.',
        'The independent finite witness verifies matched observations 5 and 13 at one fixed probe in two Boolean matter settings.',
        'Physical equivalence still requires a correspondence of the actual models, admissible states, data, matter and probe meaning.',
    ]
    admissibility = write(folder, 'admissibility.json', {
        'schema_version': 1, 'kind': 'independent_witness_admissibility_material',
        'witness_source': witness['source'], 'compilation': witness['compile'], 'complete_export': witness['export'],
        'replay': witness['replay'], 'witness_statement': scope['finite_witness_statement'],
        'operative_logic': operative_logic, 'scope': 'Finite parameter-dependent model transport',
        'exact_imported_rows': dependencies, 'no_placeholder_dependency_observed': True,
    })
    model = write(folder, 'source-model.json', {
        'schema_version': 1, 'kind': 'formal_source_model', 'scientific_domain': scope['scientific_domain'],
        'assumptions': [scope['assumption']], 'admissibility': [admissibility],
        'conventions': limitations[:3], 'target_in_premises': False, 'unresolved': limitations[3:],
    }, formal_kind='source_model')
    question = {
        'original': scope['original'], 'interpreted': scope['interpreted'], 'mode': 'fixed_assumption_audit',
        'source_assumptions': [load(scope['assumption'])],
        'admissible_models': {'statement': scope['finite_witness_statement'], 'state': 'supported', 'evidence': [admissibility]},
        'permitted_reconstructions': [],
        'target': {'reference_model': 'general_relativity', 'subtarget': scope['regime'],
                   'recovery_extent': 'other_declared_subtarget', 'regime': scope['regime'],
                   'precision': 'exact', 'approximation': None},
        'additions': [],
        'source_to_target': {'structural_premises': [], 'imports_target_as_premise': False, 'circularity_evidence': []},
    }
    records.question(question)
    question_ref = write(folder, 'question.json', question, record_kind='question')

    old_policy = load(ref(MANAGER / PRIOR_LOGIC / 'axiom-policy.json'))
    inventory = old_policy['native_mechanism_inventory']
    formal._exact(formal._leaf(inventory, 'native_inventory'))
    trust_review = load(old_policy['review'])
    trust_review.update(owner=owner, decision='approved', environment=environment_ref,
                        native_inventory=inventory, limitations=limitations)
    review = write(folder, 'trust-review.json', trust_review, formal_kind='trust_review')
    records.manager_owner(owner, record=review)
    assert set(old_policy['permitted']) == formal.ALLOWED_AXIOMS and old_policy['forbidden'] == ['sorryAx']
    policy = write(folder, 'axiom-policy.json', {
        **old_policy, 'policy_id': 'foundations-model-identity-axioms-g6',
        'trusted_execution_closure': environment_ref, 'review': review,
    }, record_kind='axiom_policy')
    old_target = load(ref(MANAGER / PRIOR_LOGIC / 'theorems-target.json'))
    target = write(folder, 'target.json', {
        **old_target, 'target_id': 'foundations-model-identity-theorems-g6', 'problem_id': 'D29',
        'problem_version': 'Foundations round 6', 'source_model': model, 'question': question_ref,
        'declarations': theorems, 'environment_closure': environment_ref, 'assumptions': [scope['assumption']],
        'trust_policy': policy, 'scientific_domain': scope['scientific_domain'],
    }, record_kind='frozen_target')
    records.target(target)
    seeds = [environment_ref, model, admissibility, inventory, template['export']]
    approval = write(folder, 'target-approval.json', {
        'schema_version': 2, 'target': target, 'owner': owner, 'decision': 'approved',
        'evidence': seeds, 'limitations': limitations,
    }, record_kind='target_approval')
    records.manager_owner(owner, record=approval)
    trusted = formal._trusted_references([target, approval, review, inventory])
    candidate_scopes = [a for a in orchestration['assignments'].values()
                        if a['subtask_id'] == 'FOUNDATIONS' and a['function'] in {'implementer', 'solver'} and a['generation'] == 6]
    for assignment in candidate_scopes:
        formal._exclude_trusted_writes(assignment, trusted)
    assert ref(TASK) == task_ref
    result = write(folder, 'adoption.json', {
        'status': 'exact_independent_ModelIdentity_target_adopted', 'at': datetime.now(timezone.utc).isoformat(),
        'task_adoption_sha256': task_ref['sha256'], 'revision': arguments.revision, 'manager_owner': owner,
        'stopped_carrier_inspection': inspection_ref, 'target': target, 'approval': approval,
        'source_model': model, 'question': question_ref, 'admissibility': admissibility,
        'environment': environment_ref, 'trust_policy': policy, 'trust_review': review,
        'trusted_complete_export': template['export'], 'separate_inductive_statements': statements,
        'trusted_references': trusted, 'operative_logic': operative_logic, 'limitations': limitations,
    })
    print(json.dumps(result), flush=True)


if __name__ == '__main__':
    main()
