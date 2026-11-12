"""Bind the existing mapped reviewer to the four exact current G11 declarations."""

from copy import deepcopy
from datetime import datetime, timezone
import json
import sys

import formal_check as formal
import records_v2 as records
from prepare_model_identity_public import FOLDER, LIMITS, ORIGIN, REVIEWER, covered, exact, load
from source_records import reference
from task_operations import MANAGER, ROOT, TASK, artifact, encoded, keep, ref, state, task_state


def prepare(revision, inspection):
    task, head = state(), ref(TASK)
    assert task['revision'] == revision and task['status'] == 'open'
    orch = task['orchestration']
    reviewer, origin = (orch['assignments'][key] for key in (REVIEWER, ORIGIN))
    assert reviewer['state'] == origin['state'] == 'completed' and reviewer['native_id'] != origin['native_id']
    assert reviewer['round'] == origin['round'] == 6 and reviewer['baseline'] == origin['baseline']
    role = reviewer['role']
    task_state.orch.role(role, ROOT)
    prior = load(reviewer['context'][-1])
    assert prior['fit'] == reviewer['fit'] and prior['role'] == role
    first_ref = ref(MANAGER / f'{REVIEWER}-first-layer-contract.json')
    first = load(first_ref)
    original = orch['reviews']['G6-REVIEW-FOUNDATIONS-B-R6-C1']
    assert original['outcome'] == 'passed' and original['assignment_id'] == REVIEWER
    assert artifact(task, original['findings']) == first['original_mapped_review']
    inspected = load(inspection)
    assert inspected['status'] == 'passed_exact_stopped_originating_Decomposition_candidate'
    assert inspected['all_owned_processes_stopped'] and not inspected['material_threads']
    candidate = artifact(task, 'G6-FOUNDATIONS-IMPL-R6-DECOMPOSITION-CANDIDATE')
    assert candidate['sha256'] == inspected['handoff']['sha256']
    release = load(inspected['release'])
    adoption = release['independent_adoption']
    adopted = load(adoption)
    witness = load(adopted['admissibility'])
    closure = formal._leaf(inspected['input_closure'], 'input_closure')
    assert closure['environment'] == adopted['environment'] and closure['trusted_export'] == adopted['trusted_complete_export']
    exports = inspected['theorem_exports']
    names = [records.leaf(item, 'declaration_export')['declaration'] for item in exports]
    assert len(set(names)) == 4 and names == release['ordered_query'] == adopted['selected_theorem_names']
    reviews = release['historical_current_scope_reviews']
    assert artifact(task, 'G6-FOUNDATIONS-RB-R6-DECOMPOSITION-INTEGRATED-REVIEW') == reviews['registered_review']
    baseline = artifact(task, 'baseline_' + reviewer['baseline'])
    seeds = [adopted['target'], adopted['approval'], inspected['input_closure'], *exports, *inspected['gate_leaves'].values()]
    operative = formal._trusted_references(seeds)
    now = datetime.now(timezone.utc).isoformat()
    packet_data = {
        'status': 'prepared_current_mapped_Decomposition_review', 'at': now, 'task_inspected': head, 'plan_unit': 'TASK-015',
        'claim': 'G11', 'current_candidate': candidate, 'originating_stopped_inspection': inspection,
        'originating_release': inspected['release'], 'typed_result': inspected['typed_result'], 'input_closure': inspected['input_closure'],
        'candidate_compile': inspected['candidate_compile'], 'source_preimages': release['source_preimages'], 'adoption': adoption,
        'target': adopted['target'], 'target_approval': adopted['approval'], 'environment': adopted['environment'],
        'source_model': adopted['source_model'], 'witness': adopted['admissibility'], 'witness_compile': witness['compilation'],
        'witness_export': witness['complete_export'], 'witness_replay': witness['replay'], 'theorem_exports': exports,
        'theorem_names': names, 'gate_leaves': inspected['gate_leaves'], 'ordered_current_imports': adopted['ordered_current_imports'],
        'previous_exact_reviews': reviews, 'previous_full_comparison': release['previous_full_installed_comparison'],
        'historical_bounded_result': release['historical_bounded_result'], 'current_ordered_Projector_public': release['current_ordered_Projector_public'],
        'operative_seeds': seeds, 'operative_reference_count': len(operative), 'python_limits': LIMITS,
        'retained_predecessor': first['owner_predecessor'], 'retained_original_first_assessment': first['first_assessment'],
        'review_requirements': 'Preserve the original mapped seal and your first current assessment. Review exact ordered pointwise types, assumptions, definitions, instances, coercions, origin, domain, noncircularity and the finite witness. Return separate current scientific and nonvacuity leaves for the four exact exports. Preserve separate tensor, metric, dimension, dynamics, slicing and physical source duties.',
    }
    packet = keep(f'{FOLDER}/foundations-current-decomposition-RB-packet-r{revision}.json', encoded(packet_data))
    name = f'{REVIEWER}-Decomposition-review-contract-r{revision}.json'
    contract_path = (MANAGER / FOLDER / name).relative_to(ROOT).as_posix()
    release_dir = ROOT / first['release_directory']
    future = [(release_dir / f'decomposition-review{suffix}-r{revision + 2}.json').relative_to(ROOT).as_posix()
              for suffix in ('', '-manager-admission')]
    context = [baseline, first['policy'], first['accepted_synthesis'], first['original_candidate'],
               first['original_mapped_review'], candidate, adoption, packet]
    comparison = packet_data['previous_full_comparison']
    direct = [*context, *prior['required_reads_in_order'], first_ref, first['common_packet'], first['memory'], role['catalog'],
              inspection, inspected['release'], inspected['typed_result'], release['historical_bounded_result'],
              release['current_ordered_Projector_public'], first['owner_predecessor'], first['first_assessment'],
              *reviews.values(), comparison['input_closure'], *comparison['raw_pair_in_order'], *release['source_preimages']]
    runtime = [p for p in prior['read_grants'] if p.startswith(('.agents/skills/collaborate/', 'tools/physics/'))
               or p in {'project.json', 'control_records/collaboration-installation.json'}]
    reads = [head['path'], first['work'], *future, *runtime]
    for item in [*operative, *direct]:
        if item['path'].startswith('/'):
            assert item['path'] == '/usr/bin/sandbox-exec'
        elif not covered(item['path'], reads):
            reads.append(item['path'])
    reads.append(contract_path)
    fit = deepcopy(reviewer['fit'])
    fit.update(reads=reads, objective='Independently review the four exact current Decomposition statements and witness.',
               deliverable='First assessment, exact current science and nonvacuity leaves, and stopped native evidence.')
    task_state.orch.fit(fit, ROOT)
    assert formal._trusted_references(seeds, reads) == operative
    for item in direct:
        reference(item, reads)
    contract = keep(f'{FOLDER}/{name}', encoded({
        **prior, 'baseline': baseline, 'policy': first['policy'], 'packet': packet, 'context_before_contract': context,
        'read_grants': reads, 'fit': fit, 'release_paths': future, 'previous_mapped_seal': first['first_assessment'],
    }))
    prepared = keep(f'{FOLDER}/foundations-decomposition-review-prepared-r{revision}.json', encoded({
        'at': now, 'task': head, 'native_id': reviewer['native_id'], 'thread': prior['expected_thread_id'],
        'role': role, 'fit': fit, 'context': [*context, contract], 'packet': packet, 'contract': contract,
        'previous_originating_stop': inspection,
    }))
    print(json.dumps({'prepared': prepared, 'packet': packet, 'contract': contract, 'read_count': len(reads)}), flush=True)


if __name__ == '__main__':
    prepare(int(sys.argv[1]), exact(*sys.argv[2:]))
