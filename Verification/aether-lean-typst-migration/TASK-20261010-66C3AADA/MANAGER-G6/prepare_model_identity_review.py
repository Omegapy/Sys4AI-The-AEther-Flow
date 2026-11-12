"""Prepare the same mapped reviewer for the exact stopped ModelIdentity candidate."""

import argparse
from copy import deepcopy
from datetime import datetime, timezone
import json

import formal_check as formal
from reserve_foundations_implementer import native_reference_paths, references
from source_records import reference as reopen
from task_operations import MANAGER, ROOT, TASK, artifact, encoded, keep, read, ref, state, task_state

FOLDER = 'native-proof-memory-r1697'
REVIEWER = 'G6-FOUNDATIONS-RB'
ORIGIN = 'G6-FOUNDATIONS-IMPL'
CANDIDATE_ARTIFACT = f'{ORIGIN}-R6-MODEL-IDENTITY-CANDIDATE'
REVIEWER_THREAD = '01a1cc6d-bb97-7d12-9b67-a144342e499e'


def load(reference):
    return json.loads(read(reference))


def covered(path, grants):
    return any(path == prefix or path.startswith(prefix.rstrip('/') + '/') for prefix in grants)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('revision', type=int)
    parser.add_argument('inspection_path')
    parser.add_argument('inspection_sha256')
    args = parser.parse_args()
    inspection_ref = {'path': args.inspection_path, 'sha256': args.inspection_sha256}
    inspection = load(inspection_ref)
    assert inspection['status'] == 'passed_exact_stopped_originating_ModelIdentity_candidate'
    task = state()
    task_ref = ref(TASK)
    assert task['revision'] == args.revision
    o = task['orchestration']
    st = o['subtasks']['FOUNDATIONS']
    reviewer, origin = (o['assignments'][key] for key in (REVIEWER, ORIGIN))
    assert reviewer['state'] == origin['state'] == 'completed'
    assert reviewer['round'] == origin['round'] == st['round'] == 6
    assert reviewer['baseline'] == origin['baseline'] == st['digest']
    assert reviewer['native_id'] != origin['native_id']
    prior_ref = ref(MANAGER / f'{REVIEWER}-first-layer-contract.json')
    prior = load(prior_ref)
    assert prior['expected_native_id'] == reviewer['native_id'] and prior['writes'] == reviewer['fit']['writes']
    role = reviewer['role']
    task_state.orch.role(role, ROOT)
    mapped = o['reviews']['G6-REVIEW-FOUNDATIONS-B-R6-C1']
    assert mapped['outcome'] == 'passed' and mapped['assignment_id'] == REVIEWER
    assert artifact(task,mapped['findings']) == prior['original_mapped_review']
    assert artifact(task,o['candidates'][mapped['candidate_id']]['artifact_id']) == prior['original_candidate']
    old_assessment = prior['first_assessment']
    assert old_assessment['sha256'] == 'a3b7be2d77a2bcf5efa87a20e5cb410f9aa9a1c7338e9407cf031f246520a806'
    candidate = artifact(task,CANDIDATE_ARTIFACT)
    assert candidate['sha256'] == inspection['handoff']['sha256']
    typed = load(inspection['typed_result'])
    theorem_exports = inspection['theorem_exports']
    assert len(theorem_exports) == 9 and len(inspection['inductive_statement_locators']) == 2
    closure_ref = inspection['input_closure']
    closure = formal._leaf(closure_ref,'input_closure')
    adoption = load(inspection['adoption'])
    assert closure['environment'] == adoption['environment']
    assert closure['trusted_export'] == adoption['trusted_complete_export']
    assert inspection['witness_replay'] == load(adoption['admissibility'])['replay']
    target = load(adoption['target'])
    assert len(target['declarations']) == 9 and target['problem_id'] == 'D29'
    review_packet = {
        'status':'prepared_exact_stopped_ModelIdentity_for_assigned_independent_review',
        'at':datetime.now(timezone.utc).isoformat(),'task_at_preparation':task_ref,'plan_unit':'TASK-015','claim':'D29',
        'baseline':prior['baseline'],'policy':prior['policy'],'synthesis':prior['accepted_synthesis'],
        'original_mapped_candidate':prior['original_candidate'],'original_mapped_review':prior['original_mapped_review'],
        'preserved_original_first_assessment':old_assessment,'current_candidate':candidate,
        'manager_exact_stopped_inspection':inspection_ref,'typed_result':inspection['typed_result'],
        'target_adoption':inspection['adoption'],'target':adoption['target'],'target_approval':adoption['approval'],
        'source_model':adoption['source_model'],'question':adoption['question'],'admissibility':adoption['admissibility'],
        'environment':adoption['environment'],'exact_theorem_exports':theorem_exports,
        'separate_inductive_statement_locators':inspection['inductive_statement_locators'],
        'current_candidate_input_closure':closure_ref,'operative_Logic_compile':adoption['operative_logic'],
        'retained_finite_witness_replay':inspection['witness_replay'],'candidate_source':inspection['canonical_source'],
        'review_requirements':[
            'Preserve the original mapped first assessment. Record an attributable first current assessment of the exact stopped candidate and its witness before consuming any new peer verdict.',
            'Check the exact theorem hypotheses, definitions, instances, coercions, origin, scientific domain and noncircularity.',
            'Independently check the supplied state equivalence, unchanged parameters and probe, admissibility and observation in both directions, range equality and actual finite nonvacuity.',
            'Bind separate formal scientific and nonvacuity records to the exact nine current theorem exports and source model, with concrete evidence and limitations. Treat the two inductive declarations as statement evidence.',
            'Retain the specific physical duty to establish correspondence between actual models, matter, admissible state restrictions, data and probe meaning.',
        ],
    }
    packet = keep(f'{FOLDER}/foundations-model-identity-review-packet-r{args.revision}.json',encoded(review_packet))
    contract_name = f'{REVIEWER}-ModelIdentity-review-contract-r{args.revision}.json'
    contract_path = (MANAGER/FOLDER/contract_name).relative_to(ROOT).as_posix()
    current_runtime_roots = [root for root in reviewer['fit']['reads']
                             if root.startswith(('.agents/skills/', '.sys4ai/physics/runtime/', 'control_records/physics/'))
                             or root in {'project.json','control_records/collaboration-installation.json'}
                             or '/boards/FOUNDATIONS/collaboration' in root
                             or root.startswith('tools/physics/')]
    exact = [
        prior['baseline'], prior['policy'], prior['accepted_synthesis'], prior['common_packet'], prior['memory'],
        prior['original_candidate'], prior['original_mapped_review'], old_assessment, prior['owner_predecessor'],
        prior_ref, role['catalog'], candidate, inspection_ref, inspection['typed_result'], packet,
        inspection['adoption'], closure_ref, *adoption['trusted_references'], *theorem_exports,
        inspection['canonical_source'],
    ]
    extra_paths = set(native_reference_paths([closure[key] for key in ('candidate_compile','candidate_export','trusted_export','replay')]))
    for item in theorem_exports:
        exact.extend(references(load(item)))
    for locator in inspection['inductive_statement_locators']:
        exact.extend(references(locator))
        exported = load(locator['export'])
        exact.extend(references(exported))
    for item in [*theorem_exports, *(locator['export'] for locator in inspection['inductive_statement_locators'])]:
        exported = load(item)
        deps = load(exported['declaration_dependencies'])
        exact.extend(references(deps))
    for item in references(typed):
        if item['path'] != task_ref['path']:
            exact.append(item)
    required_reads = [ref(path) for path in prior['required_reads']]
    for item in [*exact,*required_reads]:
        if not item['path'].startswith('/'):
            reopen(item)
        else:
            assert item['path'] == '/usr/bin/sandbox-exec'
    roots = set(current_runtime_roots) | extra_paths | {item['path'] for item in [*exact,*required_reads]}
    roots |= {task_ref['path'],contract_path,prior['release_directory'],prior['work']}
    roots = {path for path in roots if not path.startswith('/')}
    reads = [path for path in sorted(roots) if not covered(path, roots-{path})]
    assert len(reads) <= 500 and all(covered(item['path'],reads) for item in [*exact,*required_reads] if not item['path'].startswith('/'))
    assert covered(role['catalog']['path'],reads) and covered(prior['owner_predecessor']['path'],reads)
    fit = deepcopy(reviewer['fit'])
    fit.update(
        objective='Independently review the exact current ModelIdentity candidate and finite nonvacuity within Foundations TASK-015.',
        reads=reads, deliverable='Attributable exact current first assessment, scientific and nonvacuity review leaves, and a stopped handoff.',
        stop='Return the exact scoped ModelIdentity judgments and actual stopped-process evidence.',
        risk='Overstating conditional transport as an independently verified physical equivalence or using candidate or witness versions from different environments.',
    )
    task_state.orch.fit(fit,ROOT)
    before = [prior['baseline'],prior['policy'],prior['original_candidate'],prior['original_mapped_review'],
              prior['accepted_synthesis'],candidate,inspection['adoption'],packet]
    contract = keep(f'{FOLDER}/{contract_name}',encoded({
        'task_id':task['task_id'],'task_path':task_ref['path'],'execution_id':o['execution_id'],'generation':6,'round':6,
        'subtask':'FOUNDATIONS','assignment_id':REVIEWER,'slot':'RB','function':'reviewer',
        'expected_native_id':reviewer['native_id'],'expected_thread_id':REVIEWER_THREAD,
        'expected_settings':{'model':'gpt-6.1-sol','effort':'max'},'role':role,'baseline':prior['baseline'],
        'policy':prior['policy'],'prior_contract':prior_ref,'packet':packet,'required_reads_in_order':required_reads,
        'context_before_contract':before,'read_grants':reads,'writes':fit['writes'],'fit':fit,'work':prior['work'],
        'release_directory':prior['release_directory'],'owner_predecessor':prior['owner_predecessor'],
        'bootstrap':'Read only until fresh current and retained admission is confirmed and a separate substantive review release is received.',
    }))
    context = [*before,contract]
    result = keep(f'{FOLDER}/foundations-model-identity-review-prepared-r{args.revision}.json',encoded({
        'status':'prepared_same_mapped_native_review_context','at':datetime.now(timezone.utc).isoformat(),
        'task':task_ref,'contract':contract,'packet':packet,'context':context,'fit':fit,'role':role,
        'native_id':reviewer['native_id'],'last_actual_native_observation':reviewer['observations'][-1],
        'candidate':candidate,'inspection':inspection_ref,
    }))
    print(json.dumps({'prepared':result,'contract':contract,'context':context,'read_paths':len(reads)}),flush=True)


if __name__ == '__main__':
    main()
