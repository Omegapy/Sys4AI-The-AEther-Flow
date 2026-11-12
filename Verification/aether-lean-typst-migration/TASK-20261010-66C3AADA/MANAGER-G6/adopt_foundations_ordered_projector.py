"""Adopt the renewed exact independent ordered Projector environment."""

import argparse
from datetime import datetime, timezone
import json

import formal_check as formal
import records_v2 as records
from source_records import reference, task_record
from task_operations import MANAGER, ROOT, TASK, encoded, keep, read, ref, state

FOLDER = 'native-proof-memory-r1697'
WORKER = 'G6-FOUNDATIONS-INTEGRATION-TARGETS'
SUBTASK = 'FOUNDATIONS-INTEGRATION-TARGETS'
OUTPUT = 'foundations-ordered-projector-target-adoption-r1772'


def load(reference_value):
    return json.loads(read(reference_value))


def write(folder, name, value, *, formal_kind=None, record_kind=None):
    if formal_kind:
        formal._shape(value, formal_kind)
    if record_kind:
        records.shape(value, record_kind)
    return formal._write_once(folder / name, value)


def selected_rows(export_output, names):
    markers = {name: ('"name":' + json.dumps(name, ensure_ascii=False)).encode() for name in names}
    found = {}
    with reference(export_output).open('rb') as stream:
        header = json.loads(stream.readline(formal.RAW_LINE_BYTES + 1))
        assert header['scope'] == 'complete-module' and len(header['selected']) == 6667
        while line := stream.readline(formal.RAW_LINE_BYTES + 1):
            assert len(line) <= formal.RAW_LINE_BYTES
            if any(marker in line for marker in markers.values()):
                row = formal._declaration(json.loads(line))
                if row['name'] in names:
                    assert row['name'] not in found
                    found[row['name']] = row
    assert set(found) == set(names)
    return found


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('revision',type=int)
    parser.add_argument('inspection_path')
    parser.add_argument('inspection_sha256')
    args = parser.parse_args()
    inspection_ref = {'path':args.inspection_path,'sha256':args.inspection_sha256}
    i = load(inspection_ref)
    assert i['status'] == 'passed_exact_stopped_independent_ordered_Projector_inspection'
    assert i['all_owned_processes_stopped'] and i['assignment'] == WORKER
    task = state()
    task_ref = ref(TASK)
    o = task['orchestration']
    assert task['revision'] == args.revision and o['assignments'][WORKER]['state'] == 'completed'
    st = o['subtasks'][SUBTASK]
    assert st['round'] == 3 and i['baseline'] == st['digest']
    assert inspection_ref in st['verified'][-1]['inspection']
    chain_ref = ref(MANAGER / FOLDER / 'foundations-projector-decomposition-exact-chain-r1737.json')
    assert chain_ref['sha256'] == 'f7d3b97896b34ad1af4fabc03161bf21b128367b28c374e77b78d2493f355809'
    chain = load(chain_ref)
    original = chain['projector']
    current_release = load(i['release'])
    expected_profile = chain['selected_new_profile']
    expected_boundary = chain['selected_new_boundary']
    imports = [i['shared_compilation']]
    exact_runs = {
        'shared_compilation':'compile','trusted_template_compile':'compile','trusted_template_export':'export',
        'witness_compilation':'compile','witness_replay':'replay',
    }
    runs = {}
    for key, phase in exact_runs.items():
        run, obs, owner = formal._execution(i[key])
        assert run['phase'] == phase and run['profile'] == expected_profile and run['qualification'] == expected_boundary
        assert owner['assignment_id'] == WORKER and not obs['remaining_processes'] and obs['exit_code'] == 0
        assert run['imports'] == ([] if key == 'shared_compilation' else imports)
        runs[key] = run
    assert runs['shared_compilation']['sources'] == [current_release['shared_source']]
    trusted, exported = runs['trusted_template_compile'], runs['trusted_template_export']
    witness, replay = runs['witness_compilation'], runs['witness_replay']
    assert trusted['sources'] == exported['sources'] == [current_release['independent_template']]
    assert exported['compile'] == i['trusted_template_compile'] and exported['objects'] == trusted['objects']
    assert witness['sources'] == replay['sources'] == [current_release['independent_witness']]
    assert replay['compile'] == i['witness_compilation'] and replay['objects'] == witness['objects']
    assert exported['output']['sha256'] == current_release['historical_independent_raw']['sha256']
    old_target = records.target(original['target'])
    names = {entry['declaration'] for entry in old_target['declarations']}
    assert names == set(original['selected_declarations']) and len(names) == 2
    rows = selected_rows(exported['output'], names)
    for entry in old_target['declarations']:
        row = rows[entry['declaration']]
        leaf = formal._leaf(entry['elaborated_type'],'elaborated_type')
        assert row['origin'] == entry['module'] and row['kind'] == entry['declaration_kind'] == 'theorem'
        assert row['type'] == leaf['expression'] and row['universes'] == leaf['universes']
        assert entry['target_specification_source'] == current_release['independent_template']

    manager = o['assignments'][o['manager_id']]
    binding = {'task_path':task_ref['path'],'assignment':o['manager_id'],'actor':o['writer'],
               'execution':o['execution_id'],'generation':o['generation']}
    assert task_record(binding) == task and manager['native_id'] == binding['actor']
    snapshot_name = f'{OUTPUT}-manager-admission-{task_ref["sha256"]}.json'
    if (MANAGER / snapshot_name).exists():
        snapshot = ref(MANAGER/snapshot_name)
        assert read(snapshot) == read(task_ref)
    else:
        snapshot = keep(snapshot_name, read(task_ref))
    owner = {'binding':binding,'admission':snapshot,'baseline':manager['baseline']}
    records.manager_owner(owner)
    output = MANAGER / OUTPUT
    output.mkdir(exist_ok=True)
    old_env = load(original['historical_environment'])
    assert old_env['adapter'] == ref('tools/physics/formal_check.py')
    assert old_env['serializer'] == old_target['declarations'][0]['serializer']
    env = {**old_env,'profile':expected_profile,'qualification':expected_boundary,
           'import_qualification':chain['selected_new_import_qualification'],'trusted_module':i['trusted_template_compile'],
           'additional_imports':imports}
    environment = write(output,'environment.json',env,formal_kind='environment')
    formal._environment(environment)

    old_witness = load(original['historical_witness'])
    admissibility = write(output,'admissibility.json',{
        **old_witness,'compilation':i['witness_compilation'],'replay':i['witness_replay'],
        'scientific_acceptance':'pending_current_exact_independent_review',
    })
    old_model = formal._leaf(original['source_model'],'source_model')
    assert old_model['admissibility'] == [original['historical_witness']]
    source_model = write(output,'source-model.json',{**old_model,'admissibility':[admissibility]},formal_kind='source_model')
    question_value = load(old_target['question'])
    assert question_value['admissible_models']['evidence'] == [original['historical_witness']]
    question_value['admissible_models']['evidence'] = [admissibility]
    records.question(question_value)
    question = write(output,'question.json',question_value,record_kind='question')

    old_policy = load(old_target['trust_policy'])
    inventory = formal._leaf(old_policy['native_mechanism_inventory'],'native_inventory')
    runner_path = 'tools/physics/run_confined.py'
    assert sum(row['path'] == runner_path for row in inventory['sources']) == 1
    inventory['sources'] = [ref(runner_path) if row['path'] == runner_path else row for row in inventory['sources']]
    formal._exact(inventory)
    inventory_ref = write(output,'native-mechanisms.json',inventory,formal_kind='native_inventory')
    limitations = [
        'The exact selected proof scope consists of ordered orthogonality and idempotence, with the same real bilinear form, positive c and timelike normalization.',
        'The current independently compiled witness uses the same qualified shared RestProjectorModel object.',
        'The approved scope leaves symmetry, nondegeneracy, dimension, connection, dynamics and physical recovery outside the two target claims.',
        'The current target establishes an exact statement/environment binding. Originating proof and independent scientific/nonvacuity review remain separate.',
    ]
    trust = load(old_policy['review'])
    trust.update(owner=owner,environment=environment,native_inventory=inventory_ref,decision='approved',limitations=limitations)
    review = write(output,'trust-review.json',trust,formal_kind='trust_review')
    records.manager_owner(owner,record=review)
    assert set(old_policy['permitted']) == formal.ALLOWED_AXIOMS and 'sorryAx' in old_policy['forbidden']
    assert old_policy['native_trust'] == 'forbidden'
    policy = write(output,'axiom-policy.json',{
        **old_policy,'policy_id':'observer-rest-projector-ordered-trust-policy-g6',
        'trusted_execution_closure':environment,'native_mechanism_inventory':inventory_ref,'review':review,
    },record_kind='axiom_policy')
    target = write(output,'target.json',{
        **old_target,'target_id':'observer-rest-projector-ordered-target-g6',
        'environment_closure':environment,'question':question,'source_model':source_model,'trust_policy':policy,
    },record_kind='frozen_target')
    records.target(target)
    approval = write(output,'target-approval.json',{
        'schema_version':2,'target':target,'owner':owner,'decision':'approved',
        'evidence':[environment,source_model,admissibility,inventory_ref,i['trusted_template_export']],
        'limitations':limitations,
    },record_kind='target_approval')
    records.manager_owner(owner,record=approval)
    protected = formal._trusted_references([target,approval,review,inventory_ref])
    for worker in o['assignments'].values():
        if worker['subtask_id'] == 'FOUNDATIONS' and worker['generation'] == 6 and worker['function'] in {'solver','implementer'}:
            formal._exclude_trusted_writes(worker,protected)
    assert ref(TASK) == task_ref
    result = write(output,'adoption.json',{
        'status':'exact_current_independent_ordered_Projector_target_adopted','at':datetime.now(timezone.utc).isoformat(),
        'task_adoption_sha256':task_ref['sha256'],'revision':task['revision'],'owner':owner,'inspection':inspection_ref,
        'target':target,'approval':approval,'environment':environment,'question':question,'source_model':source_model,
        'admissibility':admissibility,'trust_policy':policy,'trust_review':review,
        'trusted_complete_export':i['trusted_template_export'],'current_shared_compilation':i['shared_compilation'],
        'trusted_references':protected,'selected_theorem_names':sorted(names),'preserved_original_target':original['target'],
        'limitations':limitations,
    })
    print(json.dumps(result),flush=True)


if __name__ == '__main__':
    main()
