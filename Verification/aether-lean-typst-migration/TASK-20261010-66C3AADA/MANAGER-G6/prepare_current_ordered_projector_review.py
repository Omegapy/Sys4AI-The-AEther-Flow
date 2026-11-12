"""Prepare the mapped independent reviewer for the exact originating ordered identities."""

from copy import deepcopy
from datetime import datetime,timezone
import argparse
import json

import formal_check as formal
import records_v2 as records
from prepare_model_identity_public import FOLDER,covered,exact,load
from source_records import reference
from task_operations import MANAGER,ROOT,TASK,artifact,encoded,keep,read,ref,state,task_state

REVIEWER = 'G6-FOUNDATIONS-RB'
ORIGIN = 'G6-FOUNDATIONS-IMPL'
CANDIDATE = 'G6-FOUNDATIONS-IMPL-R6-ORDERED-PROJECTOR-CANDIDATE'
THREAD = '01a1cc6d-bb97-7d12-9b67-a144342e499e'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('revision',type=int)
    parser.add_argument('origin_inspection_path')
    parser.add_argument('origin_inspection_sha256')
    args = parser.parse_args()
    r = args.revision
    task_ref,task = ref(TASK),state()
    assert task['revision'] == r and task['status'] == 'open'
    o = task['orchestration']
    reviewer,origin = (o['assignments'][key] for key in (REVIEWER,ORIGIN))
    assert reviewer['state'] == origin['state'] == 'completed'
    assert reviewer['round'] == origin['round'] == o['subtasks']['FOUNDATIONS']['round'] == 6
    assert reviewer['baseline'] == origin['baseline'] and reviewer['native_id'] != origin['native_id']
    original_role_contract = ref(MANAGER/f'{REVIEWER}-first-layer-contract.json')
    old = load(original_role_contract)
    role = reviewer['role']
    task_state.orch.role(role,ROOT)
    assert old['expected_native_id'] == reviewer['native_id'] and old['writes'] == reviewer['fit']['writes']
    assert old['first_assessment']['sha256'] == 'a3b7be2d77a2bcf5efa87a20e5cb410f9aa9a1c7338e9407cf031f246520a806'
    selected = o['reviews']['G6-REVIEW-FOUNDATIONS-B-R6-C1']
    assert selected['outcome'] == 'passed' and selected['assignment_id'] == REVIEWER
    assert artifact(task,selected['findings']) == old['original_mapped_review']
    assert artifact(task,o['candidates'][selected['candidate_id']]['artifact_id']) == old['original_candidate']
    stopped = exact(args.origin_inspection_path,args.origin_inspection_sha256)
    inspected = load(stopped)
    assert inspected['all_owned_processes_stopped'] and inspected['status'] == 'passed_stopped_current_ordered_Projector_candidate'
    candidate = artifact(task,CANDIDATE)
    assert candidate['sha256'] == inspected['handoff']['sha256']
    adoption = exact(MANAGER/'foundations-ordered-projector-target-adoption-r1772/adoption.json',
                     'ec4fc2d901da8aa8fdc2da5acdd313f5887d511120b73b40c75f5125ca4236f0')
    adopted = load(adoption)
    assert inspected['adoption'] == adoption and inspected['target'] == adopted['target']
    assert inspected['source_model'] == adopted['source_model']
    target = records.target(adopted['target'])
    witness = load(adopted['admissibility'])
    closure = formal._leaf(inspected['input_closure'],'input_closure')
    assert closure['environment'] == adopted['environment'] and closure['trusted_export'] == adopted['trusted_complete_export']
    assert closure['candidate_compile'] == inspected['candidate_compile']
    theorems = inspected['theorem_exports']
    names = [records.leaf(item,'declaration_export')['declaration'] for item in theorems]
    assert len(theorems) == 2 and names == [row['declaration'] for row in target['declarations']]
    assert set(names) == set(adopted['selected_theorem_names'])
    previous = exact(MANAGER/FOLDER/'foundations-projector-decomposition-exact-chain-r1737.json',
                     'f7d3b97896b34ad1af4fabc03161bf21b128367b28c374e77b78d2493f355809')
    retained = load(previous)['projector']
    assert inspected['source_preimages'] == retained['protected_canonical_sources']
    latest_model = artifact(task,'G6-FOUNDATIONS-IMPL-R6-MODEL-IDENTITY-CURRENT-PUBLIC')
    assert latest_model['sha256'] == '910016ca732a55975e0eb96cb8d2aece09f297e2981c0895ddf20fb6cf41d451'
    baseline = artifact(task,'baseline_'+reviewer['baseline'])
    seeds = [adopted['target'],adopted['approval'],inspected['input_closure'],*theorems,
             *inspected['gate_leaves'].values()]
    operative = formal._trusted_references(seeds)
    packet = keep(f'{FOLDER}/foundations-current-ordered-projector-RB-packet-r{r}.json',encoded({
        'status':'prepared_current_mapped_ordered_Projector_review','at':datetime.now(timezone.utc).isoformat(),
        'task_inspected':task_ref,'plan_unit':'TASK-015','claims':['G06','G07'],
        'baseline':baseline,'policy':old['policy'],'synthesis':old['accepted_synthesis'],
        'retained_original_candidate':old['original_candidate'],'retained_original_mapped_review':old['original_mapped_review'],
        'retained_original_first_assessment':old['first_assessment'],'retained_predecessor':old['owner_predecessor'],
        'current_candidate':candidate,'originating_stopped_inspection':stopped,'typed_result':inspected['typed_result'],
        'input_closure':inspected['input_closure'],'candidate_compile':inspected['candidate_compile'],
        'source_preimages':inspected['source_preimages'],'adoption':adoption,
        'target':adopted['target'],'target_approval':adopted['approval'],'environment':adopted['environment'],
        'source_model':adopted['source_model'],'question':adopted['question'],'witness':adopted['admissibility'],
        'witness_compile':witness['compilation'],'witness_replay':witness['replay'],
        'current_shared_compilation':adopted['current_shared_compilation'],
        'theorem_exports':theorems,'theorem_names':names,'gate_leaves':inspected['gate_leaves'],
        'exact_public_ModelIdentity_preserved':latest_model,'exact_previous_Projector_evidence':previous,
        'previous_scientific_review':retained['scientific_reviews'],'previous_nonvacuity_review':retained['nonvacuity_reviews'],
        'operative_seeds':seeds,'operative_reference_count':len(operative),
        'review_requirements':[
            'Preserve the original mapped seal and record an attributable first current assessment before consuming another current verdict.',
            'Check exact current targets, declared real vector space and ordered real bilinear form, positive c and timelike normalization, definitions, instances, coercions, origin, domain and noncircularity.',
            'Check orthogonality in the order g(u,P(v)) and idempotence for the same map and premises. Confirm the separate real product-space witness at c=1 with its actual qualified compile and replay and exact shared import.',
            'Use separate current scientific and nonvacuity leaves for the two exact theorem exports and source model. Preserve the existing source, G05T tensor correspondence, dimension, signature, global slicing and recovery distinctions.',
        ],
    }))
    name = f'{REVIEWER}-ordered-Projector-review-contract-r{r}.json'
    target_path = (MANAGER/FOLDER/name).relative_to(ROOT).as_posix()
    required = [ref(path) for path in old['required_reads']]
    direct = [packet,baseline,old['policy'],old['accepted_synthesis'],old['common_packet'],old['memory'],
              old['first_assessment'],old['original_candidate'],old['original_mapped_review'],old['owner_predecessor'],
              original_role_contract,role['catalog'],candidate,stopped,inspected['typed_result'],adoption,latest_model,
              adopted['admissibility'],*inspected['source_preimages'],*retained['scientific_reviews'],
              *retained['nonvacuity_reviews'],previous,*required]
    runtime = [path for path in reviewer['fit']['reads']
               if path.startswith(('.agents/skills/','.sys4ai/physics/runtime/','control_records/physics/','tools/physics/'))
               or path in {'project.json','control_records/collaboration-installation.json'}
               or '/boards/FOUNDATIONS/collaboration' in path]
    roots = set(runtime)|{task_ref['path'],target_path,old['release_directory'],old['work']}
    for item in [*operative,*direct]:
        if item['path'].startswith('/'):
            assert item['path']=='/usr/bin/sandbox-exec'
        else:
            reference(item)
            roots.add(item['path'])
    reads = [path for path in sorted(roots) if not covered(path,roots-{path})]
    assert len(reads) <= 500
    fit = deepcopy(reviewer['fit'])
    fit.update(reads=reads,
               objective='Independently review the exact current ordered Projector G06 and G07 candidate and its finite witness.',
               deliverable='Current first assessment, two exact scientific/nonvacuity leaves, and attributable stopped evidence.',
               risk='Extending pointwise ordered identities to signature, dimension, dynamics or physical recovery.',
               stop='Return the exact scoped judgments and stopped process evidence after all required collaboration checkpoints.')
    task_state.orch.fit(fit,ROOT)
    context_before = [baseline,old['policy'],old['accepted_synthesis'],old['original_candidate'],
                      old['original_mapped_review'],candidate,adoption,packet]
    contract = keep(f'{FOLDER}/{name}',encoded({
        'task_id':task['task_id'],'task_path':task_ref['path'],'execution_id':o['execution_id'],'generation':6,
        'assignment_id':REVIEWER,'subtask_id':'FOUNDATIONS','slot':'RB','round':6,
        'expected_native_id':reviewer['native_id'],'expected_thread_id':THREAD,'expected_settings':{'model':'gpt-6.1-sol','effort':'max'},
        'role':role,'baseline':baseline,'policy':old['policy'],'packet':packet,'context_before_contract':context_before,
        'required_reads_in_order':required,'read_grants':reads,'writes':fit['writes'],'work':old['work'],'fit':fit,
        'release_directory':old['release_directory'],'previous_mapped_seal':old['first_assessment'],
        'bootstrap':'Read only until canonical role reads, current admission and separate substantive release.',
    }))
    assert contract['path'] == target_path
    context = [*context_before,contract]
    assert all(covered(item['path'],reads) for item in [*direct,*context])
    formal._trusted_references(seeds,reads)
    prepared = keep(f'{FOLDER}/foundations-ordered-projector-review-prepared-r{r}.json',encoded({
        'status':'prepared_exact_same_native_mapped_Reviewer_ordered_Projector_context','at':datetime.now(timezone.utc).isoformat(),
        'task':task_ref,'native_id':reviewer['native_id'],'thread':THREAD,'previous_originating_stop':stopped,
        'role':role,'fit':fit,'context':context,'packet':packet,'contract':contract,
    }))
    print(json.dumps({'prepared':prepared,'packet':packet,'contract':contract,'read_count':len(reads)}),flush=True)


if __name__ == '__main__':
    main()
