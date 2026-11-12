"""Prepare the existing originating implementer for the four current Decomposition proofs."""

from copy import deepcopy
from datetime import datetime, timezone
import argparse
import json

import formal_check as formal
import records_v2 as records
from prepare_model_identity_public import FOLDER, LIMITS, NATIVE, ORIGIN, THREAD, covered, exact, load
from run_confined import native_profile
from source_records import reference
from task_operations import MANAGER, ROOT, TASK, artifact, encoded, keep, ref, state, task_state


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('revision', type=int)
    parser.add_argument('adoption_path')
    parser.add_argument('adoption_sha256')
    parser.add_argument('projector_stop_path')
    parser.add_argument('projector_stop_sha256')
    args = parser.parse_args()
    revision = args.revision
    task, task_ref = state(), ref(TASK)
    assert task['revision'] == revision and task['status'] == 'open'
    orch = task['orchestration']
    actor = orch['assignments'][ORIGIN]
    assert (actor['state'], actor['native_id'], actor['round']) == ('completed', NATIVE, 6)
    assert actor['acceptance_id'] == 'G6-ACCEPTANCE-FOUNDATIONS-R6'
    prior = load(actor['context'][-1])
    assert prior['work_phase'] == 'exact_originating_ordered_Projector_public_check'
    assert actor['fit'] == prior['fit'] and actor['role'] == prior['role']
    assert prior['expected_thread_id'] == THREAD
    task_state.orch.role(actor['role'], ROOT)

    public = artifact(task, 'G6-FOUNDATIONS-IMPL-R6-ORDERED-PROJECTOR-CURRENT-PUBLIC')
    stop = exact(args.projector_stop_path, args.projector_stop_sha256)
    previous = load(stop)
    assert previous['handoff']['sha256'] == public['sha256'] and previous['all_owned_processes_stopped']
    adopted = exact(args.adoption_path, args.adoption_sha256)
    data = load(adopted)
    assert data['status'] == 'exact_current_independent_Decomposition_target_adopted'
    target = records.target(data['target'])
    environment = formal._leaf(data['environment'], 'environment')
    approval = records.leaf(data['approval'], 'target_approval')
    records.manager_owner(approval['owner'], record=data['approval'])
    assert approval['target'] == data['target'] and approval['decision'] == 'approved'
    assert target['source_model'] == data['source_model'] and target['environment_closure'] == data['environment']
    imports = data['ordered_current_imports']
    assert len(imports) == 2 and imports == environment['additional_imports']
    independent = artifact(task, 'G6-FOUNDATIONS-INTEGRATION-TARGETS-R5-DECOMPOSITION')
    inspected = load(data['inspection'])
    assert inspected['handoff']['sha256'] == independent['sha256'] and inspected['all_owned_processes_stopped']
    assert imports == inspected['exact_current_ordered_imports']
    prior_scope = exact(MANAGER / FOLDER / 'foundations-current-decomposition-dependent-input-preflight-r1780.json',
                        '77f69e0496e54a4366c699b6e038d538da86e1334807889490f811dd125e27e4')
    scope = load(prior_scope)
    names = scope['candidate_query_names']
    assert names == load(scope['candidate_query']) == [row['declaration'] for row in target['declarations']]
    assert names == data['selected_theorem_names'] and len(set(names)) == 4
    sources = [scope['candidate_source']]
    for item in imports:
        compiled = formal._leaf(item, 'execution')
        assert compiled['phase'] == 'compile' and compiled['profile'] == environment['profile']
        sources.extend(compiled['sources'])
    assert len(sources) == 3
    native_limits = native_profile(environment['profile'])['limits']
    assert (native_limits['observed_rss_bytes'], native_limits['total_seconds']) == (8589934592, 300)
    operative_seeds = [data['target'], data['approval'], data['trusted_complete_export']]
    protected = formal._trusted_references(operative_seeds)
    formal._exclude_trusted_writes(actor, protected)
    policy = exact('.agents/skills/agent-task/assets/task-capacity-TASK-20261010-66C3AADA.json',
                   '78360c9117deada7289ef3fe1c26f7477a591dd5eaae62d4491445ed22c94710')
    predecessor = load(policy)['exceptions'][0]['successor']['predecessor']
    native_result = data['trusted_complete_export']
    assert native_result == inspected['trusted_template_export']
    logic_public = artifact(task, 'G6-FOUNDATIONS-IMPL-R6-LOGIC-CURRENT-PUBLIC')
    model_public = artifact(task, 'G6-FOUNDATIONS-IMPL-R6-MODEL-IDENTITY-CURRENT-PUBLIC')
    historical = load(scope['historical_input_closure'])
    benchmark = load(scope['previous_R13_benchmark'])
    assert benchmark['status'] == 'passed' and benchmark['actual_validation_return']['status'] == 'current'
    assert benchmark['installed_exact_formal_adapter'] == environment['adapter']
    old_exports = [historical[key] for key in ('candidate_export', 'trusted_export')]
    assert [row['reference'] for row in benchmark['authenticated_raw_export_calls'][:2]] == old_exports
    old_raw = [formal._leaf(item, 'execution')['output'] for item in old_exports]
    assert old_raw[1]['sha256'] == inspected['full_carrier_raw_sha256']

    packet_name = f'{FOLDER}/foundations-originating-decomposition-packet-r{revision}.json'
    packet_value = {
        'status': 'prepared_exact_originating_Decomposition_candidate',
        'original_plan_unit': 'TASK-015', 'original_scope': prior['current_scope'], 'acceptance': prior['acceptance'],
        'current_Logic_public': logic_public, 'current_ModelIdentity_public': model_public,
        'current_ordered_Projector_public': public, 'independent_target_preparation': independent,
        'independent_adoption': adopted, 'target': data['target'], 'target_approval': data['approval'],
        'environment': data['environment'], 'source_model': data['source_model'], 'witness': data['admissibility'],
        'witness_replay': inspected['witness_replay'], 'source_preimages': sources,
        'module': 'AEtherFlow.GRBenchmark.RestSpaceDecomposition', 'source_root': 'aether-flow-ontology/lean',
        'ordered_query': names, 'exact_historical_origin_query': scope['candidate_query'],
        'candidate_imports': imports, 'trusted_complete_export': native_result,
        'native_profile': environment['profile'], 'native_boundary': environment['qualification'],
        'native_import_qualification': environment['import_qualification'], 'adapter': environment['adapter'],
        'native_limits': native_limits, 'python_limits': LIMITS, 'operative_seeds': operative_seeds,
        'known_operative_reference_count': len(protected), 'owner_selected_retained_predecessor': predecessor,
        'historical_bounded_result': scope['previous_R13_benchmark'], 'historical_current_scope_reviews': scope['prior_exact_review_judgments'],
        'previous_full_installed_comparison': {'input_closure': scope['historical_input_closure'],
                                               'raw_pair_in_order': old_raw, 'axioms': benchmark['actual_validation_return']['axioms']},
        'operations': ['Compile unchanged canonical Decomposition with the two exact approved imports in order.',
                       'Complete-export the exact four ordered names and freshly replay the compiled module with the same imports.',
                       'Authenticate the current native exports and all four exact types. Reuse the earlier complete installed comparison only for the exact byte-identical raw pair. Otherwise run the current installed typed comparison once. Retain the four current declaration and gate leaves for independent mapped review.'],
        'canonical_source_edits': 0, 'public_formal_calls': 0,
    }
    if (MANAGER / packet_name).is_file():
        packet = ref(MANAGER / packet_name)
        saved = load(packet)
        assert saved.pop('at') and saved == packet_value
    else:
        packet = keep(packet_name, encoded({**packet_value, 'at': datetime.now(timezone.utc).isoformat()}))
    fit = deepcopy(actor['fit'])
    fit.update(objective='Produce the current originating four G11 theorem candidates with the exact independently owned imports.',
               deliverable='Qualified compile, complete export, fresh replay, and the four typed declarations and gate leaves.',
               stop='Stop for the current mapped review, or at a genuine bounded refusal with exact retained arguments and receipts.')
    name = f'{ORIGIN}-Decomposition-current-contract-r{revision}.json'
    relative = (MANAGER / FOLDER / name).relative_to(ROOT).as_posix()
    context = [prior['baseline'], prior['policy'], prior['synthesis'], public, independent, adopted, packet]
    reads = [actor['fit']['writes'][0], task_ref['path']]
    direct = [*context, *prior['required_reads_in_order'], actor['role']['catalog'], stop, data['inspection'],
              logic_public, model_public, prior_scope, predecessor, scope['candidate_query'], scope['previous_R13_benchmark'],
              scope['historical_input_closure'], *old_exports, *old_raw,
              *scope['prior_exact_review_judgments'].values(), *sources]
    for item in [*protected, *direct]:
        if item['path'].startswith('/'):
            assert item['path'] == '/usr/bin/sandbox-exec'
        elif not covered(item['path'], reads):
            reads.append(item['path'])
    release_directory = MANAGER / 'releases' / 'FOUNDATIONS' / ORIGIN
    lease_revision = revision + 2
    release_paths = [(release_directory / name).relative_to(ROOT).as_posix() for name in (
        f'decomposition-current-r{lease_revision}.json',
        f'decomposition-current-manager-admission-r{lease_revision}.json',
    )]
    reads.extend(release_paths)
    reads.append(relative)
    fit['reads'] = reads
    task_state.orch.fit(fit, ROOT)
    assert formal._trusted_references(operative_seeds, reads) == protected
    for item in direct:
        reference(item, reads)
    contract = keep(f'{FOLDER}/{name}', encoded({
        **{key: prior[key] for key in ('task_id', 'task_path', 'execution_id', 'generation', 'assignment_id',
                                      'subtask_id', 'slot', 'function', 'round', 'expected_native_id',
                                      'expected_thread_id', 'expected_settings', 'baseline', 'policy', 'synthesis',
                                      'acceptance', 'required_reads_in_order', 'writes', 'work',
                                      'python_limits', 'native_selection', 'current_scope')},
        'role': actor['role'], 'fit': fit, 'reads': reads, 'packet': packet, 'adoption': adopted,
        'release_paths': release_paths,
        'context_before_contract': context, 'prior_originating_stop': stop,
        'work_phase': 'exact_originating_Decomposition_candidate',
        'native_owner_phase': 'read_only_until_current_admission_and_separate_release',
    }))
    prepared = keep(f'{FOLDER}/foundations-originating-decomposition-prepared-r{revision}.json', encoded({
        'status': 'prepared_exact_same_native_stopped_Decomposition_context', 'task': task_ref,
        'at': datetime.now(timezone.utc).isoformat(), 'native': NATIVE, 'thread': THREAD, 'role': actor['role'],
        'fit': fit, 'context': [*context, contract], 'packet': packet, 'contract': contract,
        'previous_completed_Projector_public_stop': stop, 'exact_known_operative_count': len(protected),
    }))
    print(json.dumps({'prepared': prepared, 'packet': packet, 'contract': contract, 'read_count': len(reads)}), flush=True)


if __name__ == '__main__':
    main()
