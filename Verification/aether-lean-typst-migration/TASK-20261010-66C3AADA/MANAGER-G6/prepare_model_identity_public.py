"""Bind the exact reviewed ModelIdentity proof and two separate public statements."""

from copy import deepcopy
from datetime import datetime, timezone
import argparse
import json

import formal_check as formal
import records_v2 as records
from source_records import reference
from task_operations import MANAGER, ROOT, TASK, TASK_DIR, artifact, encoded, keep, read, ref, state, task_state

FOLDER = 'native-proof-memory-r1697'
ORIGIN = 'G6-FOUNDATIONS-IMPL'
REVIEWER = 'G6-FOUNDATIONS-RB'
REVIEW_ARTIFACT = 'G6-FOUNDATIONS-RB-R6-MODEL-IDENTITY-REVIEW'
NATIVE = '/root/migration_manager_g6/foundations_impl'
THREAD = '01a1cced-3dd9-7420-b531-6648202a1f43'
LIMITS = {'total_seconds':300,'memory_bytes':8589934592,'diagnostic_bytes':65536,'raw_line_bytes':8388608}
OPERATIONS = [
    {'public_entry':'formal_check.publish_check','count':1},
    {'public_entry':'formal_check.validate_statement','count':2},
]


def load(ref_value):
    return json.loads(read(ref_value))


def exact(path,digest):
    item = ref(path)
    assert item['sha256'] == digest, item
    return item


def covered(path,grants):
    return any(path == grant or path.startswith(grant.rstrip('/')+'/') for grant in grants)


def preparation(revision, preview):
    task = state()
    task_ref = ref(TASK)
    orch = task['orchestration']
    assert task['revision'] == revision and task['status'] == 'open' and orch['stage'] == 'active'
    owner = orch['assignments'][ORIGIN]
    assert owner['state'] == 'completed' and owner['native_id'] == NATIVE and owner['round'] == 6
    assert owner['acceptance_id'] == 'G6-ACCEPTANCE-FOUNDATIONS-R6'
    task_state.orch.role(owner['role'],ROOT)
    prior_ref = exact(MANAGER/FOLDER/'G6-FOUNDATIONS-IMPL-ModelIdentity-typed-continuation-contract-r1762.json',
                      owner['context'][-1]['sha256'])
    prior = load(prior_ref)
    assert prior['expected_native_id'] == NATIVE and prior['expected_thread_id'] == THREAD
    assert prior['fit'] == owner['fit'] and owner['role'] == prior['role']
    typed_stop = exact(MANAGER/FOLDER/'foundations-originating-model-identity-complete-typed-stopped-inspection-r1764.json',
                       'a13357a32089801b765ddf99493574037123763880791cae5349ff2d7e6da343')
    typed = exact(MANAGER.parent/f'work/{ORIGIN}/model-identity-typed-r1764/typed-attempt1/result.json',
                  '6ee2db8d5b2e7cf522badaa88de33cc350092893006345cb9dadc5a3abcf70d0')
    typed_value = load(typed)
    adopted = exact(MANAGER/'foundations-model-identity-target-adoption-r1755/adoption.json',
                    '9ced03fc2f137a2ee5f053611eba1d1efda958061a9f0e99f31e3f52776c8773')
    adoption = load(adopted)
    candidate = artifact(task,'G6-FOUNDATIONS-IMPL-R6-MODEL-IDENTITY-CANDIDATE')
    assert candidate['sha256'] == '86df8ac93729489099f992026460d185d08cf4a83221426320fb61654f992311'
    reviewer_source = TASK_DIR/f'artifacts/orchestration/work/{REVIEWER}/round6/model-identity-review-r1772/model-identity-review-handoff.json'
    independent = (exact(reviewer_source,'6c140cf63912735aaa1bfbed5964868e0e4929956342200f870125d4414bdeba')
                   if preview else artifact(task,REVIEW_ARTIFACT))
    assert independent['sha256'] == '6c140cf63912735aaa1bfbed5964868e0e4929956342200f870125d4414bdeba'
    review = load(independent)
    inspection = None
    if not preview:
        assert orch['assignments'][REVIEWER]['state'] == 'completed'
        inspection = ref(MANAGER/FOLDER/'foundations-model-identity-review-stopped-inspection-r1772.json')
        inspected = load(inspection)
        assert inspected['status'] == 'passed_exact_stopped_independent_ModelIdentity_review_inspection'
        assert inspected['handoff']['sha256'] == independent['sha256'] and inspected['all_owned_processes_stopped']
    assert review['candidate'] == candidate and review['typed_result'] == typed
    assert adoption['target'] == typed_value['target'] == review['target']
    assert adoption['approval'] == typed_value['target_approval']
    assert adoption['source_model'] == typed_value['source_model'] == review['source_model']
    target = records.target(adoption['target'])
    assert target['problem_id'] == 'D29'
    assert [row['declaration'] for row in target['declarations']] == [row['declaration'] for row in typed_value['theorem_locators']]
    theorems = typed_value['theorem_exports']
    locators = typed_value['inductive_statement_locator_refs']
    assert len(theorems) == 9 and len(locators) == 2
    assert theorems == review['theorem_exports']
    assert typed_value['inductive_statement_proof_status'] == 'unverified'
    approved_types = [row['elaborated_type'] for row in adoption['separate_inductive_statements']]
    assert [r['sha256'] for r in approved_types] == [
        'ead835ffd6afd53392f83d2016e339883b80acdadb74328a1b3a9842de9225b5',
        '61ea6c9ef109cc3c0a1a9fb77b2e393951ed9d691d382aa056aad99f4fb3a7a7',
    ]
    for locate, expected in zip(locators,approved_types):
        value = load(locate)
        records.shape(value,'locator')
        assert value['declaration_kind'] == 'inductive' and value['target'] == adoption['target']
        leaf = records.leaf(value['export'],'declaration_export')
        assert leaf['elaborated_type'] == expected
    assert {load(row)['declaration'].rsplit('.',1)[-1] for row in locators} == {'Model','ParameterBundle'}
    selected_review = {kind:review[kind] for kind in ('scientific_review','nonvacuity_review')}
    exact_reviews = []
    protected_review_evidence = []
    for key,leaf in selected_review.items():
        value = formal._leaf(leaf,key)
        formal._exact(value)
        assert value['owner']['binding'] == review['binding'] and value['owner']['admission'] == review['retained_admission']
        assert value['target'] == adoption['target'] and value['source_model'] == adoption['source_model']
        assert value['exports'] == theorems and value['decision'] == 'approved' and not value['recovery_claim']
        exact_reviews.extend([leaf,*records.refs(value)])
        protected_review_evidence.extend([leaf,value['owner']['admission'],*value['evidence']])
    closure = formal._leaf(typed_value['input_closure'],'input_closure')
    assert closure['environment'] == adoption['environment']
    run_names = ('candidate_compile','candidate_export','trusted_export','replay')
    run_refs = [closure[name] for name in run_names]
    candidate_runs = [formal._leaf(closure[name],'execution') for name in run_names]
    for name,run in zip(run_names,candidate_runs):
        if name == 'trusted_export':
            assert run['owner']['binding']['assignment'] == 'G6-FOUNDATIONS-INTEGRATION-TARGETS'
            assert run['output'] == typed_value['trusted_raw_export']
        else:
            assert run['owner']['binding'] == typed_value['binding']
            assert run['owner']['admission']['sha256'] == typed_value['original_native_task']['sha256']
            assert run['sources'] == [typed_value['source']]
    assert typed_value['python_limits'] == LIMITS
    prior_release = load(typed_value['release'])
    native_limits = prior_release['native_limits']
    assert (native_limits['observed_rss_bytes'],native_limits['total_seconds']) == (8589934592,300)
    assert typed_value['adapter']['sha256'] == 'ce97f4c83ede6f427bb01f13e1c94817ef74efa27fc796787bef1fbde440ac17'
    capacity = exact('.agents/skills/agent-task/assets/task-capacity-TASK-20261010-66C3AADA.json',
                     '78360c9117deada7289ef3fe1c26f7477a591dd5eaae62d4491445ed22c94710')
    predecessor = load(capacity)['exceptions'][0]['successor']['predecessor']
    seeds = [adoption['target'],adoption['approval'],typed_value['input_closure'],*theorems,*locators,
             *typed_value['gate_leaves'].values()]
    operative = formal._trusted_references(seeds)
    direct = [adopted,typed,typed_stop,candidate,independent,*exact_reviews,*approved_types,*typed_value['source_preimages'],
              typed_value['review_inputs'],typed_value['adapter'],review['first_current_assessment'],
              review['first_original_mapped_assessment'],review['independent_typed_and_finite_inspection'],predecessor,
              prior_ref,*prior['required_reads_in_order']]
    if inspection:
        direct.append(inspection)
    fit = deepcopy(owner['fit'])
    reads = list(fit['reads'])
    initial_count = len(reads)
    for item in [*operative,*direct]:
        if item['path'].startswith('/'):
            assert item['path'] == '/usr/bin/sandbox-exec'
        else:
            reference(item)
            if not covered(item['path'],reads):
                reads.append(item['path'])
    formal._exclude_trusted_writes(owner,adoption['trusted_references'])
    formal._exclude_trusted_writes(owner,protected_review_evidence)
    assert all(covered(item['path'],reads) for item in approved_types)
    if preview:
        print(json.dumps({'known_operative_references':len(operative),'added_read_count':len(reads)-initial_count,
                          'added_reads':reads[initial_count:],'pure_only':True}),flush=True)
        return
    packet = keep(f'{FOLDER}/foundations-originating-model-identity-public-packet-r{revision}.json',encoded({
        'status':'prepared_exact_ModelIdentity_public_operations_no_dispatch','at':datetime.now(timezone.utc).isoformat(),
        'original_plan_unit':'TASK-015','original_scope':prior['current_scope'],'acceptance':prior['acceptance'],
        'source_preimages':typed_value['source_preimages'],'adapter':typed_value['adapter'],
        'candidate':candidate,'typed_candidate':typed,'typed_stopped_inspection':typed_stop,'adoption':adopted,
        'target':adoption['target'],'target_approval':adoption['approval'],'environment':adoption['environment'],
        'source_model':adoption['source_model'],'theorem_exports':theorems,'statement_locator_refs':locators,
        'two_exact_inductive_type_leaves':approved_types,'input_closure':typed_value['input_closure'],'runs':run_refs,
        'gate_leaves':typed_value['gate_leaves'],'independent_review':independent,'manager_review_inspection':inspection,
        'reviewer_retained_admission':review['retained_admission'],'first_current_assessment':review['first_current_assessment'],
        'physical_duty_open':review['physical_duty_open'],'finite_witness':review['finite_witness_at_one_unit_probe'],
        **selected_review,'candidate_run_owners':[run['owner'] for run in candidate_runs],
        'python_limits':LIMITS,'native_limits':native_limits,'native_profile':prior_release['profile'],
        'owner_selected_retained_predecessor':predecessor,'known_operative_seeds':seeds,
        'known_operative_reference_count':len(operative),'exact_direct_review_refs':list({r['path']:r for r in exact_reviews}.values()),
        'operations':OPERATIONS,'new_native_calls':0,
    }))
    name = f'{ORIGIN}-ModelIdentity-public-contract-r{revision}.json'
    contract_path = (MANAGER/FOLDER/name).relative_to(ROOT).as_posix()
    reads += [packet['path'],contract_path]
    assert len(reads) == len(set(reads))
    fit.update(
        objective='Run the exact originating public proof and separate statements for the reviewed Foundations ModelIdentity D29 scope.',
        deliverable='One genuine nine-theorem public proof check and two genuine separate inductive statement checks, with exact stopped evidence.',
        stop='Stop after the three exact bounded public operations and final board check, or at the first bounded refusal. Keep the original Lean evidence.',
        reads=reads,
    )
    task_state.orch.fit(fit,ROOT)
    before = [prior['baseline'],prior['policy'],prior['synthesis'],candidate,independent,adopted,packet]
    contract = keep(f'{FOLDER}/{name}',encoded({
        **prior,'packet':packet,'adoption':adopted,'role':owner['role'],'context_before_contract':before,
        'reads':reads,'fit':fit,'prior_originating_stop':typed_stop,'review_inspection':inspection,
        'independent_review':independent,'work_phase':'exact_originating_ModelIdentity_public_operations',
        'native_owner_phase':'read_only_until_current_admission_and_separate_release',
    }))
    assert contract['path'] == contract_path
    context = [*before,contract]
    assert all(covered(r['path'],reads) for r in context)
    formal._trusted_references(seeds,reads)
    for item in [*exact_reviews,*approved_types,predecessor]:
        reference(item,reads)
    prepared = keep(f'{FOLDER}/foundations-originating-model-identity-public-prepared-r{revision}.json',encoded({
        'status':'prepared_same_stopped_originating_ModelIdentity_public_context','at':datetime.now(timezone.utc).isoformat(),
        'task':task_ref,'native':NATIVE,'thread':THREAD,'previous_completed_typed_return':typed_stop,
        'role':owner['role'],'fit':fit,'context':context,'packet':packet,'contract':contract,
        'known_operative_count':len(operative),'new_read_grants':reads[initial_count:],
    }))
    print(json.dumps({'prepared':prepared,'packet':packet,'contract':contract,'read_count':len(reads),
                      'known_operative_reference_count':len(operative)}),flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('revision',type=int)
    parser.add_argument('--preview',action='store_true')
    args = parser.parse_args()
    preparation(args.revision,args.preview)
