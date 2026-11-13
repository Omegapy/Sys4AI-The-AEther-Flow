"""Approve the verified independent source-derived Geometry tensor target."""

import json
import sys
from datetime import datetime, timezone

from collect_geometry_initial_integration import AID, COMPLETE, IMPL, LEAVES
from compare_geometry_G05T_exports import TARGETS
from prepare_geometry import PLAN, load
from task_operations import ACTOR, MANAGER, ROOT, TASK, artifact, encoded, keep, read, ref, state

sys.path.insert(0, str(ROOT / 'tools/physics'))
import formal_check as formal
import records_v2 as records
from adopt_foundations_ordered_projector import write
from source_records import task_record


def approve():
    task = state()
    current, plan = ref(TASK), ref(PLAN)
    o = task['orchestration']
    assert task['revision'] == COMPLETE and task['status'] == 'open' and o['stage'] == 'active'
    intake = load(ref(MANAGER / f'geometry-integration-initial-registered-r{COMPLETE}.json'))
    assert intake['task'] == current and intake['plan'] == plan
    target_handoff = artifact(task, LEAVES[AID])
    assert target_handoff == intake['exact_registered'][AID]
    assert o['assignments'][AID]['state'] == o['assignments'][IMPL]['state'] == 'completed'
    h = load(target_handoff)
    typed = load(h['expected_types'])
    assert typed['trusted_export'] == h['trusted_export'] and typed['unchanged_expected_types']
    assert [row['declaration'] for row in typed['declarations']] == TARGETS
    stopped = load(intake['stopped_inspection'])
    comparison = load(stopped['independent_comparison'])
    assert comparison['status'] == 'structural_environment_matches_original_candidate'
    assert comparison['trusted_export'] == h['trusted_export']
    env, trusted, serializer = formal._environment(h['environment'])
    assert env['trusted_module'] == h['trusted_compile'] and env['additional_imports'] == h['required_candidate_import_order']
    assert trusted['sources'] == [h['trusted_source']] and env['serializer'] == h['serializer']
    for row in typed['declarations']:
        assert row['target_specification_source'] == h['trusted_source'] and row['serializer'] == h['serializer']
        formal._leaf(row['elaborated_type'], 'elaborated_type')
    manager = o['assignments'][o['manager_id']]
    binding = {'task_path': current['path'], 'assignment': o['manager_id'], 'actor': ACTOR,
               'execution': o['execution_id'], 'generation': o['generation']}
    assert manager['native_id'] == ACTOR and task_record(binding) == task
    admission_name = f'geometry-G05T-target-approval-manager-r{COMPLETE}-{current["sha256"]}.json'
    admission_path = MANAGER / admission_name
    admission = ref(admission_path) if admission_path.exists() else keep(admission_name, read(current))
    assert read(admission) == read(current)
    owner = {'binding': binding, 'admission': admission, 'baseline': manager['baseline']}
    records.manager_owner(owner)

    prior_directory = MANAGER / f'geometry-G05T-approved-target-r{COMPLETE}'
    prior_refusal = keep(f'geometry-G05T-target-adoption-closure-refusal-r{COMPLETE}.json', encoded({
        'status': 'target_adoption_preflight_refused', 'task': current, 'plan': plan,
        'error': 'changed_reference:' + current['path'],
        'exact_path': ['question.json', 'source_to_target.circularity_evidence', h['independent_specification']['path'], current['path']],
        'first_prepared_approval': ref(prior_directory / 'target-approval.json'),
        'first_prepared_target': ref(prior_directory / 'target.json'),
        'bound_to_candidate_or_dispatched': False,
    }))
    directory = MANAGER / f'geometry-G05T-approved-target-r{COMPLETE}-v2'
    directory.mkdir(exist_ok=True)
    model = formal._leaf(h['source_model'], 'source_model')
    witness = load(h['witness_and_ordered_basis_correspondence'])
    assert model['admissibility'] == [h['witness_and_ordered_basis_correspondence']]
    assert witness['status'] == 'qualified_compile_and_fresh_replay_passed' and witness['carrier_compile'] == h['trusted_compile']
    stable_witness = {k: v for k, v in witness.items() if k not in ('task', 'source_specification')}
    stable_witness['target_specification_source'] = h['trusted_source']
    for field in ('model', 'inverse_metric_components', 'inverse_metric_column'):
        records.locator(stable_witness[field])
    witness_ref = write(directory, 'qualified-lorentz-admissibility.json', stable_witness)
    source_model = write(directory, 'source-model.json', {**model, 'admissibility': [witness_ref]}, formal_kind='source_model')
    question = load(h['question'])
    assert question['admissible_models']['evidence'] == model['admissibility']
    question['admissible_models']['evidence'] = [witness_ref]
    assert question['source_to_target']['circularity_evidence'] == [h['independent_specification']]
    sealed = load(h['independent_specification'])
    stable_scope = {key: sealed[key] for key in ('kind', 'claim', 'scientific_domain', 'module', 'source_statement',
                    'definition_contract', 'clauses', 'finite_basis_correspondence', 'admissible_witness', 'model',
                    'independence', 'sealed_at_utc', 'physical_boundary')}
    stable_scope['sealed_specification_sha256'] = h['independent_specification']['sha256']
    circularity_evidence = write(directory, 'independent-source-specification.json', stable_scope)
    question['source_to_target']['circularity_evidence'] = [circularity_evidence]
    records.question(question)
    question_ref = write(directory, 'question.json', question, record_kind='question')

    prior = load(ref(MANAGER / 'foundations-ordered-projector-target-adoption-r1772/axiom-policy.json'))
    inventory = formal._leaf(prior['native_mechanism_inventory'], 'native_inventory')
    assert inventory['toolchain'] == typed['toolchain'] and prior['native_trust'] == 'forbidden'
    assert set(prior['permitted']) == formal.ALLOWED_AXIOMS and 'sorryAx' in prior['forbidden']
    formal._exact(inventory)
    inventory_ref = write(directory, 'native-mechanisms.json', inventory, formal_kind='native_inventory')
    limitations = [
        'Seven independently typed pointwise clauses for the adopted real Lorentzian metric and ordered rest projector.',
        'The independently compiled and freshly replayed four-dimensional witness supports normalization, metric-dual inversion and ordered finite-basis component correspondence.',
        'Candidate proof, current scientific and nonvacuity reviews, and the installed public acceptance operation remain separate.',
        'The seven targets leave rank, positive rest restriction, global slicing, curved-manifold construction, dynamics and source reconstruction outside their scope.',
    ]
    previous_review = formal._leaf(prior['review'], 'trust_review')
    reviewed = write(directory, 'trust-review.json', {**previous_review, 'owner': owner, 'environment': h['environment'],
                   'native_inventory': inventory_ref, 'decision': 'approved', 'limitations': limitations,
                   'toolchain': typed['toolchain'], 'exporter': typed['exporter'], 'rechecker': typed['rechecker']},
                   formal_kind='trust_review')
    records.manager_owner(owner, record=reviewed)
    policy = write(directory, 'axiom-policy.json', {**prior,
        'policy_id': 'observer-rest-projector-tensor-geometry-g6', 'trusted_execution_closure': h['environment'],
        'native_mechanism_inventory': inventory_ref, 'review': reviewed}, record_kind='axiom_policy')
    inputs = h['target_inputs']
    assert inputs['declarations'] == typed['declarations'] and inputs['question'] == h['question']
    assert inputs['source_model'] == h['source_model'] and inputs['assumptions'] == model['assumptions']
    target = write(directory, 'target.json', {**inputs, 'target_id': 'observer-rest-projector-tensor-geometry-g6',
        'problem_id': 'observer-rest-projector', 'problem_version': 'migration-geometry-g05t-g6',
        'question': question_ref, 'source_model': source_model, 'trust_policy': policy}, record_kind='frozen_target')
    records.target(target)
    evidence = [h['environment'], source_model, witness_ref, inventory_ref, h['trusted_export']]
    protected = formal._trusted_references([target, reviewed, inventory_ref, *evidence])
    assert all(item['path'] != current['path'] for item in protected)
    assert o['assignments']['G6-GEOMETRY-A']['state'] == 'completed'
    for candidate_owner in (IMPL, 'G6-GEOMETRY-B'):
        formal._exclude_trusted_writes(o['assignments'][candidate_owner], protected)
    approval = write(directory, 'target-approval.json', {
        'schema_version': 2, 'target': target, 'owner': owner, 'decision': 'approved',
        'evidence': evidence, 'limitations': limitations,
    }, record_kind='target_approval')
    records.manager_owner(owner, record=approval)
    protected = formal._trusted_references([target, approval, reviewed, inventory_ref])
    assert all(item['path'] != current['path'] for item in protected)
    assert o['assignments']['G6-GEOMETRY-A']['state'] == 'completed'
    for candidate_owner in (IMPL, 'G6-GEOMETRY-B'):
        formal._exclude_trusted_writes(o['assignments'][candidate_owner], protected)
    assert ref(TASK) == current and ref(PLAN) == plan
    outcome = write(directory, 'adoption.json', {'status': 'exact_independent_G05T_target_approved', 'task': current, 'plan': plan,
        'at': datetime.now(timezone.utc).isoformat(), 'owner': owner, 'registered_target_support': target_handoff,
        'independent_comparison': stopped['independent_comparison'], 'target': target, 'approval': approval,
        'environment': h['environment'], 'source_model': source_model, 'question': question_ref, 'admissibility': witness_ref,
        'policy': policy, 'trust_review': reviewed, 'trusted_export': h['trusted_export'], 'trusted_replay': h['trusted_replay'],
        'candidate_imports': h['required_candidate_import_order'], 'trusted_references': protected,
        'ordered_theorems': TARGETS, 'prior_preflight_refusal': prior_refusal, 'limitations': limitations})
    print(json.dumps({'adoption': outcome, 'target': target, 'approval': approval, 'trusted_reference_count': len(protected)}), flush=True)


if __name__ == '__main__':
    approve()
