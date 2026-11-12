"""Prepare the same originating owner for exact current ordered Projector evidence."""

from copy import deepcopy
from datetime import datetime,timezone
import argparse
import json

import formal_check as formal
import records_v2 as records
from prepare_model_identity_public import FOLDER, LIMITS, NATIVE, ORIGIN, THREAD, covered, exact, load
from source_records import reference
from task_operations import MANAGER,ROOT,TASK,artifact,encoded,keep,read,ref,state,task_state

PREFLIGHT_SHA = '7c29d3c841ba5ab7fbc87cf1fe3c0c815ce76065a2009820cdaf531aa16cdf39'
DECOMPOSITION_PREFLIGHT_SHA = '77f69e0496e54a4366c699b6e038d538da86e1334807889490f811dd125e27e4'
MODEL_PUBLIC_ARTIFACT = 'G6-FOUNDATIONS-IMPL-R6-MODEL-IDENTITY-CURRENT-PUBLIC'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('revision',type=int)
    parser.add_argument('model_stop_path')
    parser.add_argument('model_stop_sha256')
    args = parser.parse_args()
    r = args.revision
    task_ref,task = ref(TASK),state()
    assert task['revision'] == r and task['status'] == 'open'
    o = task['orchestration']
    actor = o['assignments'][ORIGIN]
    assert actor['state'] == 'completed' and actor['round'] == 6 and actor['native_id'] == NATIVE
    assert actor['acceptance_id'] == 'G6-ACCEPTANCE-FOUNDATIONS-R6'
    prior = load(actor['context'][-1])
    assert prior['expected_native_id'] == NATIVE and prior['expected_thread_id'] == THREAD
    assert prior['work_phase'] == 'exact_originating_ModelIdentity_public_operations'
    assert actor['fit'] == prior['fit'] and actor['role'] == prior['role']
    task_state.orch.role(actor['role'],ROOT)
    model_public = artifact(task,MODEL_PUBLIC_ARTIFACT)
    model_stop = exact(args.model_stop_path,args.model_stop_sha256)
    stop = load(model_stop)
    assert stop['handoff']['sha256'] == model_public['sha256'] and stop['all_owned_processes_stopped']
    assert stop['theorem_count'] == 9 and stop['statement_count'] == 2
    p = exact(MANAGER/FOLDER/'foundations-originating-ordered-projector-preflight-r1780.json',PREFLIGHT_SHA)
    data = load(p)
    adoption = load(data['adoption'])
    actual_target = artifact(task,'G6-FOUNDATIONS-INTEGRATION-TARGETS-R3-ORDERED-PROJECTOR')
    assert actual_target == data['registered_independent_target']
    assert data['current_shared_compilation'] == adoption['current_shared_compilation']
    assert data['originating_module'] == 'AEtherFlow.GRBenchmark.RestSpace'
    assert set(data['ordered_query']) == set(adoption['selected_theorem_names'])
    assert data['ordered_query'] == load(data['exact_original_originating_two_name_query'])
    target = records.target(data['current_target'])
    env = formal._leaf(data['current_environment'],'environment')
    approval = records.leaf(data['current_approval'],'target_approval')
    assert approval['target'] == data['current_target'] and approval['decision'] == 'approved'
    records.manager_owner(approval['owner'],record=data['current_approval'])
    assert env['additional_imports'] == [data['current_shared_compilation']]
    assert env['profile'] == data['native_profile'] and env['qualification'] == data['native_qualification']
    assert target['source_model'] == data['current_source_model'] and len(target['declarations']) == 2
    protected = formal._trusted_references([data['current_target'],data['current_approval'],data['trusted_complete_export']])
    assert len(protected) == data['current_protected_ref_count'] == 244
    decomp = exact(MANAGER/FOLDER/'foundations-current-decomposition-dependent-input-preflight-r1780.json',
                   DECOMPOSITION_PREFLIGHT_SHA)
    policy = exact('.agents/skills/agent-task/assets/task-capacity-TASK-20261010-66C3AADA.json',
                   '78360c9117deada7289ef3fe1c26f7477a591dd5eaae62d4491445ed22c94710')
    predecessor = load(policy)['exceptions'][0]['successor']['predecessor']
    assert load(load(prior['packet'])['typed_candidate'])['python_limits'] == LIMITS
    from run_confined import native_profile
    native_limits = native_profile(env['profile'])['limits']
    assert (native_limits['observed_rss_bytes'],native_limits['total_seconds']) == (8589934592,300)
    future = keep(f'{FOLDER}/foundations-originating-ordered-projector-packet-r{r}.json',encoded({
        'status':'prepared_same_originating_exact_ordered_Projector_candidate','at':datetime.now(timezone.utc).isoformat(),
        'original_plan_unit':'TASK-015','original_scope':prior['current_scope'],'acceptance':prior['acceptance'],
        'canonical_scope_preflight':p,'independent_adoption':data['adoption'],'independent_target_preparation':actual_target,
        'target':data['current_target'],'target_approval':data['current_approval'],'environment':data['current_environment'],
        'source_model':data['current_source_model'],'witness':data['finite_admissibility'],
        'source_preimages':data['originating_source_preimages'],'module':data['originating_module'],
        'source_root':data['canonical_source_root'],'ordered_query':data['ordered_query'],
        'exact_historical_origin_query':data['exact_original_originating_two_name_query'],
        'candidate_imports':[data['current_shared_compilation']],'trusted_complete_export':data['trusted_complete_export'],
        'native_profile':env['profile'],'native_boundary':env['qualification'],'native_import_qualification':env['import_qualification'],
        'adapter':env['adapter'],'native_limits':native_limits,'python_limits':LIMITS,
        'current_Logic_public':artifact(task,'G6-FOUNDATIONS-IMPL-R6-LOGIC-CURRENT-PUBLIC'),'current_ModelIdentity_public':model_public,
        'observed_ModelIdentity_stopped_public':model_stop,'owner_selected_retained_predecessor':predecessor,
        'historical_scoped_Projector_reviews':data['prior_scientific_review_evidence'],
        'preserved_exact_historical_originating_raw':data['historical_originating_raw'],
        'expected_originating_owned_count':data['expected_originating_owned_count'],
        'decomposition_exact_later_preflight':decomp,
        'next_review':'Current exact mapped RB science and nonvacuity for the two actual typed theorem export leaves.',
        'operations':['Compile the unchanged canonical RestSpace source using the exact shared compilation.',
                      'Export the complete RestSpace module with the two original ordered query names.',
                      'Freshly replay the exact compiled object against the same one imported module.',
                      'Under 300 seconds/8 GiB independently check exact types, allowed axioms, and the full installed environment comparison. Prepare two declaration exports and exact closure/gate evidence for mapped review.',
                      'Stop after the typed candidate and stopped process evidence, or at the first actual bounded refusal. Public acceptance is a later release.'],
    }))
    name = f'{ORIGIN}-ordered-Projector-current-contract-r{r}.json'
    relative = (MANAGER/FOLDER/name).relative_to(ROOT).as_posix()
    direct = [p,future,decomp,actual_target,model_public,model_stop,data['adoption'],data['adoption_terminal'],
              data['original_exact_chain'],data['exact_original_originating_two_name_query'],data['historical_originating_raw'],
              *data['originating_source_preimages'],*data['prior_scientific_review_evidence'],predecessor]
    fit = deepcopy(actor['fit'])
    reads = list(fit['reads'])
    old_count = len(reads)
    for item in [*protected,*direct,actor['role']['catalog']]:
        if item['path'].startswith('/'):
            assert item['path'] == '/usr/bin/sandbox-exec'
        else:
            reference(item)
            if not covered(item['path'],reads):
                reads.append(item['path'])
    reads.append(relative)
    assert len(reads) == len(set(reads))
    fit.update(reads=reads,
               objective='Produce the current originating ordered G06/G07 proof candidate from unchanged canonical RestSpace.',
               deliverable='Current qualified compile, complete export, fresh replay and two exact typed theorem exports and gates for the mapped independent review.',
               stop='Stop after the exact typed evidence and recorded process returns, or the first actual bounded refusal. Preserve every accepted source, prior proof and claim scope.')
    formal._exclude_trusted_writes({'fit':fit},protected)
    task_state.orch.fit(fit,ROOT)
    context_before = [prior['baseline'],prior['policy'],prior['synthesis'],model_public,actual_target,data['adoption'],future]
    contract = keep(f'{FOLDER}/{name}',encoded({
        **prior,'packet':future,'adoption':data['adoption'],'role':actor['role'],'context_before_contract':context_before,
        'reads':reads,'fit':fit,'prior_originating_stop':model_stop,'work_phase':'exact_originating_ordered_Projector_candidate',
        'native_owner_phase':'read_only_until_current_admission_and_separate_release',
    }))
    assert contract['path'] == relative
    context = [*context_before,contract]
    assert all(covered(item['path'],reads) for item in context)
    formal._trusted_references([data['current_target'],data['current_approval'],data['trusted_complete_export']],reads)
    for item in direct:
        reference(item,reads)
    prepared = keep(f'{FOLDER}/foundations-originating-ordered-projector-prepared-r{r}.json',encoded({
        'status':'prepared_exact_same_native_stopped_ordered_Projector_context','at':datetime.now(timezone.utc).isoformat(),
        'task':task_ref,'native':NATIVE,'thread':THREAD,'role':actor['role'],'fit':fit,'context':context,'packet':future,
        'contract':contract,'previous_completed_model_public_stop':model_stop,'exact_known_operative_count':len(protected),
        'new_read_grants':reads[old_count:],
    }))
    print(json.dumps({'prepared':prepared,'packet':future,'contract':contract,'read_count':len(reads)}),flush=True)


if __name__ == '__main__':
    main()
