"""Bind the existing generic target owner to current qualified Decomposition inputs."""

from copy import deepcopy
from datetime import datetime,timezone
import argparse
import json

import formal_check as formal
from prepare_model_identity_public import FOLDER,covered,exact,load
from source_records import reference
from task_operations import MANAGER,ROOT,TASK,artifact,encoded,event,keep,ref,state,task_state

OWNER = 'G6-FOUNDATIONS-INTEGRATION-TARGETS'
SUBTASK = 'FOUNDATIONS-INTEGRATION-TARGETS'
POLICY = 'G6-POLICY-FOUNDATIONS-INTEGRATION-TARGETS-R4'
PREPARATION = 'foundations-current-decomposition-dependent-input-preflight-r1780.json'
SHA256 = '77f69e0496e54a4366c699b6e038d538da86e1334807889490f811dd125e27e4'
THREAD = '01a1cdd7-8c66-7c62-821a-bf259c2632dc'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('revision',type=int)
    parser.add_argument('projector_inspection_path')
    parser.add_argument('projector_inspection_sha256')
    args = parser.parse_args()
    r = args.revision
    task_ref,task = ref(TASK),state()
    assert task['revision'] == r and task['status'] == 'open'
    o = task['orchestration']
    existing = o['subtasks'][SUBTASK]
    assert existing['round'] == 3 and existing['verified'][-1]['result_id'] == 'G6-RESULT-FOUNDATIONS-INDEPENDENT-ORDERED-PROJECTOR'
    previous = o['assignments'][OWNER]
    assert previous['state'] == o['assignments']['G6-FOUNDATIONS-IMPL']['state'] == 'completed'
    assert o['assignments']['G6-FOUNDATIONS-RB']['state'] == 'completed'
    assert previous['native_id'] == '/root/migration_manager_g6/foundations_integration_targets'
    task_state.orch.role(previous['role'],ROOT)
    old_contract = load(previous['context'][-1])
    assert old_contract['expected_thread_id'] == THREAD and old_contract['writes'] == previous['fit']['writes']
    work, = previous['fit']['writes']
    assert old_contract['work'] == work
    stopped = exact(args.projector_inspection_path,args.projector_inspection_sha256)
    inspected = load(stopped)
    assert inspected['status'] == 'passed_stopped_current_ordered_Projector_candidate'
    assert inspected['all_owned_processes_stopped'] and len(inspected['theorem_exports']) == 2
    candidate = artifact(task,'G6-FOUNDATIONS-IMPL-R6-ORDERED-PROJECTOR-CANDIDATE')
    assert candidate['sha256'] == inspected['handoff']['sha256']
    preflight = exact(MANAGER/FOLDER/PREPARATION,SHA256)
    exact_inputs = load(preflight)
    shared = exact_inputs['expected_exact_import_order'][1]
    current_imports = [inspected['candidate_compile'],shared]
    source_preimages = inspected['source_preimages']
    for run_ref,source,imports,module in zip(
        current_imports,source_preimages,([shared],[]),('AEtherFlow.GRBenchmark.RestSpace','AEtherFlow.GRBenchmark.RestProjectorModel')
    ):
        run = formal._leaf(run_ref,'execution')
        assert run['phase'] == 'compile' and run['request']['module'] == module
        assert run['sources'] == [source] and run['imports'] == imports
        assert run['profile'] == exact_inputs['profile'] and run['qualification'] == exact_inputs['boundary']
        native = load(run['observation'])
        assert native['exit_code'] == 0 and native['terminal_reaped'] and native['descendants_terminal']
        assert not native['remaining_processes'] and not native['errors']
    projector_adoption = load(inspected['adoption'])
    model_adoption = load(exact(MANAGER/'foundations-model-identity-target-adoption-r1755/adoption.json',
                               '9ced03fc2f137a2ee5f053611eba1d1efda958061a9f0e99f31e3f52776c8773'))
    logic_adoption_ref = artifact(task,'G6-FOUNDATIONS-LOGIC-TARGETS-8GIB')
    logic_adoption = load(logic_adoption_ref)
    logic_support = logic_adoption['independent_canonical_support']
    logic_trusted = [item for decision in logic_adoption['decisions'].values() for item in decision['trusted_references']]
    logic_trusted += formal._trusted_references([logic_support[key] for key in ('compile','export','replay')])
    previous_trusted = {}
    for item in [*projector_adoption['trusted_references'],*model_adoption['trusted_references'],
                 *formal._trusted_references([projector_adoption['trusted_complete_export']]),*logic_trusted]:
        if item['path'].startswith(work+'/'):
            assert item['path'] not in previous_trusted or previous_trusted[item['path']] == item
            reference(item)
            previous_trusted[item['path']] = item
    assert len(previous_trusted) > 82
    selected_profile = exact_inputs['profile']
    from run_confined import native_profile
    limits = native_profile(selected_profile)['limits']
    assert (limits['observed_rss_bytes'],limits['total_seconds']) == (8589934592,300)
    original_prerequisites = [
        preflight,stopped,candidate,inspected['adoption'],logic_adoption_ref,*current_imports,*source_preimages,
        exact_inputs['candidate_source'],exact_inputs['independent_template'],exact_inputs['candidate_query'],
        exact_inputs['trusted_query'],exact_inputs['witness_source'],exact_inputs['original_witness_complete_query'],
        exact_inputs['retained_projector_witness_compilation'],
        exact_inputs['retained_projector_witness_replay'],selected_profile,exact_inputs['boundary'],
    ]
    current_operational_closure = formal._trusted_references([
        *current_imports,exact_inputs['retained_projector_witness_compilation'],
        exact_inputs['retained_projector_witness_replay'],
    ])
    old_policy = artifact(task,'G6-POLICY-FOUNDATIONS-INTEGRATION-TARGETS-R3')
    policy = deepcopy(load(old_policy))
    stop = ('Stop after the exact current Decomposition trusted template and witness complete export, bounded current '
            'comparison and process observations. Preserve the earlier accepted Logic, ModelIdentity and Projector material.')
    policy['subtasks'][SUBTASK]['exchange_stop'] = stop
    policy_source = keep(f'{FOLDER}/foundations-independent-decomposition-policy-r4-proposed-r{r}.json',encoded(policy))
    prep = keep(f'{FOLDER}/foundations-independent-decomposition-input-preparation-r{r}.json',encoded({
        'status':'prepared_exact_current_independent_Decomposition_native_inputs','at':datetime.now(timezone.utc).isoformat(),
        'task_inspected':task_ref,'plan_unit':'TASK-015','canonical_originating_Projector_candidate':candidate,
        'current_originating_Projector_inspection':stopped,'independent_Projector_adoption':inspected['adoption'],
        'original_decomposition_preflight':preflight,'exact_current_ordered_imports':current_imports,
        'preserved_existing_trusted_inputs_in_same_native_workspace':list(previous_trusted.values()),
        'profile':selected_profile,'qualification':exact_inputs['boundary'],'native_limits':limits,
        'independent_template':exact_inputs['independent_template'],'trusted_query':exact_inputs['trusted_query'],
        'trusted_query_count':133,'selected_four_declarations':exact_inputs['four_selected_declarations'],
        'current_retained_witness_compile':exact_inputs['retained_projector_witness_compilation'],
        'current_retained_witness_replay':exact_inputs['retained_projector_witness_replay'],
        'original_three_name_witness_query':exact_inputs['original_witness_complete_query'],
        'witness_complete_export_imports':[shared],'witness_expected_raw_sha256':exact_inputs['expected_witness_raw_sha256'],
        'operative_ref_count':len(current_operational_closure),'scope':[
            'Compile and export the exact separately owned Decomposition template with current canonical RestSpace then shared RestProjectorModel.',
            'Use the original 133-name full query, current 8 GiB/300s constraints and only new assigned output names.',
            'Use the existing exact separately owned witness compilation and replay and freshly produce its exact three-name complete export with the existing shared import.',
            'Verify exact four theorem statement types and full current carrier comparison. Preserve earlier trusted bytes and stop. No originating candidate, public theorem check or scientific verdict is authorized here.',
        ],
        'stopping_condition':stop,
    }))
    registered = event(r,'artifact.register',{'artifact_id':POLICY,'assignment_id':o['manager_id'],'source_path':policy_source['path']},
        'Registered the exact successor independent Decomposition collaboration policy.',
        f'The existing role, namespaces and bounds are retained. Exact policy {policy_source["sha256"]}.',
        'Bind the existing independent target lane to the exact two current operative imports.')
    published_policy = artifact(registered,POLICY)
    assert published_policy['sha256'] == policy_source['sha256']
    prior_baseline = artifact(registered,'baseline_'+existing['digest'])
    verified_model = artifact(registered,'G6-FOUNDATIONS-IMPL-R6-MODEL-IDENTITY-CURRENT-PUBLIC')
    previous_projector = artifact(registered,'G6-FOUNDATIONS-INTEGRATION-TARGETS-R3-ORDERED-PROJECTOR')
    base = deepcopy(existing['baseline'])
    inputs = [published_policy,prep,prior_baseline,previous_projector,verified_model,
              artifact(registered,'G6-NATIVE-PROOF-MEMORY-QUALIFICATION')]
    base.update(
        objective='Prepare the exact independently authored Decomposition target and admissibility for the current Foundations proof.',
        inputs=inputs,
        reads=list(dict.fromkeys([*base['reads'],*(item['path'] for item in [*inputs,*original_prerequisites])])),
        criteria=[
            'The independently owned Decomposition template uses the exact current canonical RestSpace and shared RestProjectorModel, in that order.',
            'The full original 133-name trusted query and all four exact theorem types are authenticated under the current selected native profile.',
            'The existing independently compiled and replayed witness receives its complete exact three-name export against the same shared module and current selected profile.',
            'All earlier accepted Logic, ModelIdentity and Projector evidence and protected sources are preserved with exact independent stopped-process receipts.',
        ],
        deliverable='Current independently qualified Decomposition template, full carrier and witness export with exact stopped verification.',
        stop=stop,
    )
    after = event(r+1,'subtask.revise',{'subtask_id':SUBTASK,'baseline':base,
                 'reason':'The independent ordered Projector round is verified. Bind the same exact independent target slot to the newly inspected originating current canonical RestSpace and shared RestProjectorModel for Decomposition.'},
        'Bound the independent Decomposition preparation to the exact current dependency order.',
        f'The protected earlier evidence, current compilation inputs and selected resource profile are frozen in {prep["sha256"]}.',
        'Prepare the same stopped native owner and the mapped ordered Projector reviewer before a common current admission.')
    selected = after['orchestration']['subtasks'][SUBTASK]
    assert selected['round'] == 4 and selected['baseline'] == base
    baseline = artifact(after,'baseline_'+selected['digest'])
    name = f'{OWNER}-Decomposition-current-contract-r{after["revision"]}.json'
    path = (MANAGER/FOLDER/name).relative_to(ROOT).as_posix()
    fit = deepcopy(previous['fit'])
    reads = list(fit['reads'])
    context_before = [baseline,published_policy,prep,prior_baseline,previous_projector,verified_model]
    required = [ref(item['path']) for item in old_contract['required_reads_in_order']]
    for item in [*context_before,*required,*original_prerequisites,*current_operational_closure,
                 *previous_trusted.values(),previous['role']['catalog']]:
        if item['path'].startswith('/'):
            assert item['path']=='/usr/bin/sandbox-exec'
        else:
            reference(item)
            if not covered(item['path'],reads):
                reads.append(item['path'])
    assert not covered(path,reads)
    reads.append(path)
    fit.update(reads=reads,objective=base['objective'],deliverable=base['deliverable'],stop=stop,
               risk='Changing earlier trusted ModelIdentity or Projector bytes, changing import order or claiming originating proof.')
    task_state.orch.fit(fit,ROOT)
    contract = keep(f'{FOLDER}/{name}',encoded({
        'task_id':after['task_id'],'task_path':task_ref['path'],'execution_id':o['execution_id'],'generation':6,
        'assignment_id':OWNER,'subtask_id':SUBTASK,'slot':'WORKER','round':4,'expected_native_id':previous['native_id'],
        'expected_thread_id':THREAD,'expected_settings':{'model':'gpt-6.1-sol','effort':'max'},
        'role':previous['role'],'baseline':baseline,'policy':published_policy,'packet':prep,'context_before_contract':context_before,
        'required_reads_in_order':required,'read_grants':reads,'writes':fit['writes'],'fit':fit,'work':work,
        'release_directory':old_contract['release_directory'],'protected_prior_trusted_refs':list(previous_trusted.values()),
        'bootstrap':'Read only until actual current admission and a separate substantive release at the common frozen head.',
    }))
    assert contract['path'] == path
    context = [*context_before,contract]
    assert all(covered(item['path'],reads) for item in [*context,*required])
    prepared = keep(f'{FOLDER}/foundations-decomposition-current-prepared-r{after["revision"]}.json',encoded({
        'status':'prepared_exact_same_native_independent_Decomposition_context','at':datetime.now(timezone.utc).isoformat(),
        'task':ref(TASK),'contract':contract,'packet':prep,'context':context,'fit':fit,'role':previous['role'],
        'native_id':previous['native_id'],'previous_observed_stop':previous['observations'][-1],
    }))
    print(json.dumps({'prepared':prepared,'contract':contract,'packet':prep,'read_count':len(reads)}),flush=True)


if __name__ == '__main__':
    main()
