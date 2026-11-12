"""Advance the existing independent target lane to its exact Projector round."""

import argparse
from copy import deepcopy
from datetime import datetime, timezone
import json

from source_records import reference as reopen
from task_operations import MANAGER, ROOT, TASK, artifact, encoded, event, keep, read, ref, state, task_state

FOLDER = 'native-proof-memory-r1697'
TARGET = 'G6-FOUNDATIONS-INTEGRATION-TARGETS'
SUBTASK = 'FOUNDATIONS-INTEGRATION-TARGETS'
POLICY = 'G6-POLICY-FOUNDATIONS-INTEGRATION-TARGETS-R3'


def load(reference):
    return json.loads(read(reference))


def covered(path, scopes):
    return any(path == prefix or path.startswith(prefix.rstrip('/') + '/') for prefix in scopes)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('revision', type=int)
    args = parser.parse_args()
    task = state()
    assert task['revision'] == args.revision
    o = task['orchestration']
    prior = o['subtasks'][SUBTASK]
    assert prior['round'] == 2 and prior['verified'][-1]['result_id'] == 'G6-RESULT-FOUNDATIONS-INDEPENDENT-MODEL-IDENTITY'
    assert o['assignments'][TARGET]['state'] == o['assignments']['G6-FOUNDATIONS-IMPL']['state'] == 'completed'
    assert o['assignments']['G6-FOUNDATIONS-RB']['state'] == 'completed'
    verified_model = artifact(task,'G6-FOUNDATIONS-IMPL-R6-MODEL-IDENTITY-CANDIDATE')
    prepared = ref(MANAGER/FOLDER/'foundations-independent-projector-input-preparation-r1762.json')
    policy_source = ref(MANAGER/FOLDER/'foundations-independent-projector-policy-r3-proposed.json')
    parallel_boundary = ref(MANAGER/FOLDER/'foundations-projector-and-model-review-parallel-boundary.json')
    assert prepared['sha256'] == 'bbe85cf7024bc147e612f3958416e7d970a938c5a132bd952548ace4780f7ec6'
    assert policy_source['sha256'] == 'f794c86788517c21cd8ad5b9d8cd48d89cb84232f90d0e3420c58f03a88755ed'
    assert parallel_boundary['sha256'] == '7528ebeaac655be84254fcb4599ea4741ed6f2a9ccf614f307611c9f57e49e8d'
    packet = load(prepared)
    exact_keys = ('native_profile','boundary','import_qualification','original_exact_shared_source',
                  'original_independent_ordered_template','historical_independent_complete_export',
                  'historical_independent_raw','historical_independent_full_query','independent_witness_source',
                  'historical_witness_admissibility','historical_witness_compile','historical_witness_replay',
                  'historical_shared_compile','historical_independent_template_compile',
                  'preserved_prior_independent_ModelIdentity_carrier','preserved_operative_Logic',
                  'protected_existing_ModelIdentity_approval')
    for key in exact_keys:
        reopen(packet[key])
    adopted = load(packet['protected_existing_ModelIdentity_approval'])
    work = packet['current_worker']['required_native_work_root']
    preserved = [item for item in adopted['trusted_references'] if item['path'].startswith(work+'/')]
    assert len(preserved) == packet['retained_ModelIdentity_trusted_paths_within_same_generic_root'] == 56
    for item in preserved:
        reopen(item)
    previous = o['assignments'][TARGET]
    task_state.orch.role(previous['role'], ROOT)
    assert previous['fit']['writes'] == [work] and previous['native_id'] == packet['current_worker']['native']
    policy = load(policy_source)
    assert policy['participants'][TARGET]['namespace'] == work + '/collaboration'
    after = event(args.revision,'artifact.register',{'artifact_id':POLICY,'assignment_id':o['manager_id'],
                 'source_path':policy_source['path']},
                 'Registered the exact successor collaboration policy for independent ordered Projector preparation.',
                 f'Existing participant namespaces, settings, and board limits match the prior policy. Exact successor {policy_source["sha256"]}.',
                 'Bind the existing independent target lane to its current Projector inputs.')
    current_policy = artifact(after,POLICY)
    assert current_policy['sha256'] == policy_source['sha256']
    baseline = deepcopy(prior['baseline'])
    old_baseline = artifact(after,'baseline_'+prior['digest'])
    exact = [current_policy, prepared, old_baseline, packet['preserved_prior_independent_ModelIdentity_carrier'],
             packet['preserved_operative_Logic'], artifact(after,'G6-NATIVE-PROOF-MEMORY-QUALIFICATION')]
    scopes = list(dict.fromkeys([*baseline['reads'], *(x['path'] for x in exact), *(packet[key]['path'] for key in exact_keys),
                                 parallel_boundary['path'],verified_model['path'],packet['plan']['path']]))
    baseline.update(
        objective='Prepare the exact independently authored ordered Projector support and admissibility for the original Foundations TASK-015.',
        inputs=exact, reads=scopes,
        criteria=[
            'The exact protected RestProjectorModel source compiles under the current selected profile and is the one shared import for the trusted template and witness.',
            'The independent ordered RestSpace template and full retained query are compiled and exported under the current selected profile. The exact G06 and G07 types and allowed scope are preserved.',
            'The existing independent admissibility witness is freshly compiled and replayed with the same shared import and exact stopping evidence.',
            'Original Logic and ModelIdentity verified records, all protected sources and the full original migration scope are preserved.',
        ],
        deliverable='Fresh exact qualified shared compilation, independent ordered template and complete export, independent witness replay and attributable stopped handoff.',
        stop=policy['subtasks'][SUBTASK]['exchange_stop'],
    )
    after = event(after['revision'],'subtask.revise',{'subtask_id':SUBTASK,'baseline':baseline,
                  'reason':'The exact ModelIdentity independent round is verified. Renew the existing ordered Projector trust inputs for the selected runtime under the original Foundations dependency while retaining earlier verified work.'},
                  'Bound the independent Projector preparation to the exact current shared, trusted and witness inputs.',
                  'The older independent ModelIdentity and Logic records were reopened and retained. Original Plan scope and exact native bounds are preserved.',
                  'Prepare both stopped existing owners’ exact packets before either read-only wake.')
    target = after['orchestration']['subtasks'][SUBTASK]
    assert target['round'] == 3 and target['baseline'] == baseline
    canonical_baseline = artifact(after,'baseline_'+target['digest'])
    required_reads = [ref(item['path']) for item in load(ref(MANAGER/FOLDER/
        'G6-FOUNDATIONS-INTEGRATION-TARGETS-ModelIdentity-carrier-contract-r1753.json'))['required_reads_in_order']]
    contract_name = f'{TARGET}-Projector-current-contract-r{after["revision"]}.json'
    contract_path = (MANAGER/FOLDER/contract_name).relative_to(ROOT).as_posix()
    next_context = [canonical_baseline,current_policy,prepared,packet['preserved_prior_independent_ModelIdentity_carrier'],
                    packet['preserved_operative_Logic']]
    reads = list(previous['fit']['reads'])
    for path in [*(item['path'] for item in next_context), *(packet[key]['path'] for key in exact_keys),
                 parallel_boundary['path'],packet['plan']['path'],previous['role']['catalog']['path'],contract_path]:
        if not covered(path,reads):
            reads.append(path)
    assert all(covered(item['path'],reads) for item in [*required_reads,*next_context])
    fit = deepcopy(previous['fit'])
    fit.update(reads=reads,objective=baseline['objective'],deliverable=baseline['deliverable'],stop=baseline['stop'],
               risk='Changing prior trusted bytes or drawing new signature, dimension or physical reconstruction claims.')
    task_state.orch.fit(fit,ROOT)
    contract = keep(f'{FOLDER}/{contract_name}',encoded({
        'task_id':after['task_id'],'task_path':ref(TASK)['path'],'execution_id':after['orchestration']['execution_id'],
        'generation':6,'assignment_id':TARGET,'subtask_id':SUBTASK,'slot':'WORKER','round':3,
        'expected_native_id':previous['native_id'],'expected_thread_id':'01a1cdd7-8c66-7c62-821a-bf259c2632dc',
        'expected_settings':{'model':'gpt-6.1-sol','effort':'max'},'role':previous['role'],'baseline':canonical_baseline,
        'policy':current_policy,'packet':prepared,'context_before_contract':next_context,'read_grants':reads,
        'required_reads_in_order':required_reads,'writes':fit['writes'],'work':work,'fit':fit,
        'release_directory':str((MANAGER/'releases'/SUBTASK/TARGET).relative_to(ROOT)),
        'old_model_trusted_refs_to_preserve':preserved,'parallel_boundary':parallel_boundary,
        'bootstrap':'Read only until both exact admissions are recorded and the separate substantive release is received.',
    }))
    context = [*next_context,contract]
    result = keep(f'{FOLDER}/foundations-projector-current-prepared-r{after["revision"]}.json',encoded({
        'status':'prepared_same_native_independent_Projector_current_context','at':datetime.now(timezone.utc).isoformat(),
        'task':ref(TASK),'contract':contract,'packet':prepared,'context':context,'fit':fit,'role':previous['role'],
        'native_id':previous['native_id'],'previous_observed_stop':previous['observations'][-1],
        'shared_head_plan':parallel_boundary,
    }))
    print(json.dumps({'prepared':result,'contract':contract,'context':context,'read_paths':len(reads)}),flush=True)


if __name__ == '__main__':
    main()
