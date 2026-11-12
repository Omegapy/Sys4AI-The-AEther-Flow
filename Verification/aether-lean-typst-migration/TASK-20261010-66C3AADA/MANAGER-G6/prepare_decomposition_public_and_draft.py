"""Prepare the exact public proof and dependent Foundations draft under one owner."""

from copy import deepcopy
from datetime import datetime, timezone
import json
import sys

import formal_check as formal
import records_v2 as records
from prepare_model_identity_public import FOLDER, LIMITS, NATIVE, ORIGIN, REVIEWER, covered, exact, load
from source_records import reference
from task_operations import MANAGER, ROOT, TASK, artifact, encoded, keep, ref, state, task_state


def prepare(revision, review_stop):
    task, head = state(), ref(TASK)
    assert task['revision'] == revision and task['status'] == 'open'
    o = task['orchestration']
    origin, reviewer = (o['assignments'][name] for name in (ORIGIN, REVIEWER))
    assert origin['state'] == reviewer['state'] == 'completed' and origin['native_id'] == NATIVE
    assert origin['acceptance_id'] == 'G6-ACCEPTANCE-FOUNDATIONS-R6' and origin['round'] == reviewer['round'] == 6
    prior = load(origin['context'][-1])
    assert prior['work_phase'] == 'exact_originating_Decomposition_candidate'
    assert origin['fit'] == prior['fit'] and origin['role'] == prior['role']
    role = origin['role']
    task_state.orch.role(role, ROOT)
    observed = load(review_stop)
    assert observed['status'] == 'passed_exact_stopped_mapped_Decomposition_review'
    assert observed['all_owned_processes_stopped'] and not observed['material_threads']
    registered_review = artifact(task, 'G6-FOUNDATIONS-RB-R6-DECOMPOSITION-CURRENT-REVIEW')
    assert registered_review['sha256'] == observed['handoff']['sha256']
    candidate = artifact(task, 'G6-FOUNDATIONS-IMPL-R6-DECOMPOSITION-CANDIDATE')
    data = load(candidate)
    assert observed['current_candidate'] == candidate and observed['theorem_exports'] == data['theorem_exports']
    assert data['public_formal_calls'] == 0 and len(data['theorem_exports']) == 4
    review_refs = {}
    for key in ('scientific_review', 'nonvacuity_review'):
        leaf = formal._leaf(observed[key], key)
        assert leaf['decision'] == 'approved' and not leaf['recovery_claim']
        assert (leaf['target'], leaf['source_model'], leaf['exports']) == (data['target'], data['source_model'], data['theorem_exports'])
        assert leaf['owner']['binding']['assignment'] == REVIEWER
        for item in [observed[key], *records.refs(leaf)]:
            assert item['path'] not in review_refs or review_refs[item['path']] == item
            review_refs[item['path']] = item

    draft_ref = exact(MANAGER / FOLDER / 'foundations-final-draft-inputs-preflight-r1815.json',
                      '54b97ff1c963fa0403ac13bf4577292bfb5f7254496b6bdc128be47566b7c1a9')
    draft = load(draft_ref)
    assert draft['decomposition_typed_handoff'] == candidate
    entry = draft['entrypoint_preimage']
    assert entry['path'] in o['subtasks']['FOUNDATIONS']['baseline']['writes']
    reference(entry)
    prior_packet = load(prior['packet'])
    seeds = [data['target'], data['target_approval'], data['input_closure'], *data['theorem_exports'],
             *data['gate_leaves'].values()]
    operative = formal._trusted_references(seeds)
    fit = deepcopy(origin['fit'])
    fit.update(writes=[prior['work'], entry['path']], objective='Run the reviewed exact four-theorem public check and refresh the Foundations draft.',
               deliverable='Genuine public return or precise refusal, current scoped Typst correspondence, and qualified native draft.',
               stop='Hold after the public process terminates. Continue the draft only after a separate exact outcome-bound manager release.')
    protected = formal._trusted_references([data['target'], data['target_approval']])
    formal._exclude_trusted_writes({'fit': fit}, protected)

    directory = MANAGER / 'releases' / 'FOUNDATIONS' / ORIGIN
    live = revision + 2
    release_paths = [(directory / name).relative_to(ROOT).as_posix() for name in (
        f'decomposition-public-r{live}.json', f'decomposition-public-manager-admission-r{live}.json',
        f'foundations-final-draft-r{live}.json',
    )]
    now = datetime.now(timezone.utc).isoformat()
    packet_value = {
        'status': 'prepared_exact_originating_Decomposition_public_and_dependent_draft', 'at': now,
        'original_plan_unit': 'TASK-015', 'original_scope': prior['current_scope'], 'current_candidate': candidate,
        'current_mapped_review': registered_review, 'mapped_review_inspection': review_stop, 'manuscript_inputs': draft_ref,
        'scientific_review': observed['scientific_review'], 'nonvacuity_review': observed['nonvacuity_review'],
        'review_direct_refs': list(review_refs.values()),
        'target': data['target'], 'target_approval': data['target_approval'], 'environment': data['environment'],
        'source_model': data['source_model'], 'theorem_exports': data['theorem_exports'], 'ordered_theorem_names': data['ordered_theorem_names'],
        'input_closure': data['input_closure'], 'gate_leaves': data['gate_leaves'], 'source_preimages': data['source_preimages'],
        'candidate_imports': data['candidate_imports'], 'qualified_profile': data['profile'], 'native_limits': data['native_limits'],
        'python_limits': LIMITS, 'operative_seeds': seeds, 'known_operative_reference_count': len(operative),
        'owner_selected_retained_predecessor': prior_packet['owner_selected_retained_predecessor'],
        'public_operations': [{'entry_point': 'formal_check.publish_check', 'count': 1}],
        'dependent_draft_requires_separate_exact_release': True,
        'canonical_lean_writes': 0,
    }
    packet = keep(f'{FOLDER}/foundations-decomposition-public-and-draft-packet-r{revision}.json', encoded(packet_value))
    name = f'{ORIGIN}-Decomposition-public-and-draft-contract-r{revision}.json'
    contract_path = (MANAGER / FOLDER / name).relative_to(ROOT).as_posix()
    context = [prior['baseline'], prior['policy'], prior['synthesis'], candidate, registered_review, draft_ref, packet]
    reads = [head['path'], prior['work'], draft['typst_root'], *release_paths]
    direct = [*context, *prior['required_reads_in_order'], role['catalog'], review_stop,
              packet_value['owner_selected_retained_predecessor'], *data['source_preimages'], *review_refs.values(),
              *[item for item in records.refs(draft) if item != draft['observed_task']]]
    for item in [*operative, *direct]:
        if item['path'].startswith('/'):
            assert item['path'] == '/usr/bin/sandbox-exec'
        elif not covered(item['path'], reads):
            reads.append(item['path'])
    reads.append(contract_path)
    fit['reads'] = reads
    task_state.orch.fit(fit, ROOT)
    assert formal._trusted_references(seeds, reads) == operative
    for item in direct:
        reference(item, reads)
    contract = keep(f'{FOLDER}/{name}', encoded({
        **prior, 'role': role, 'packet': packet, 'fit': fit, 'reads': reads, 'writes': fit['writes'],
        'context_before_contract': context, 'release_paths': release_paths, 'previous_originating_stop': observed['originating_stopped_inspection'],
        'work_phase': 'exact_originating_Decomposition_public_then_dependent_draft',
    }))
    prepared = keep(f'{FOLDER}/foundations-decomposition-public-and-draft-prepared-r{revision}.json', encoded({
        'at': now, 'task': head, 'native': NATIVE, 'thread': prior['expected_thread_id'], 'role': role, 'fit': fit,
        'context': [*context, contract], 'packet': packet, 'contract': contract, 'previous_mapped_review_stop': review_stop,
    }))
    print(json.dumps({'prepared': prepared, 'packet': packet, 'contract': contract, 'read_count': len(reads)}), flush=True)


if __name__ == '__main__':
    prepare(int(sys.argv[1]), exact(*sys.argv[2:]))
