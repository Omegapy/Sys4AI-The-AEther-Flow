"""Record the exact stopped originating ModelIdentity typed candidate."""

from datetime import datetime, timezone
import json
import subprocess

import formal_check as formal
import records_v2 as records
from check_model_identity_carrier import raw_rows
from inspect_foundations_public_proof import log_rows
from task_operations import MANAGER, ROOT, TASK, artifact, encoded, event, keep, read, ref, state

FOLDER = 'native-proof-memory-r1697'
ORIGIN = 'G6-FOUNDATIONS-IMPL'
ACTOR = '/root/migration_manager_g6/foundations_impl'
THREAD = '01a1cced-3dd9-7420-b531-6648202a1f43'
TURN = '01a1ceb7-0ef6-7103-a06d-d40844b37d04'
ARTIFACT = f'{ORIGIN}-R6-MODEL-IDENTITY-CANDIDATE'


def load(reference):
    return json.loads(read(reference))


def exact(path, sha):
    selected = ref(path)
    assert selected['sha256'] == sha, selected
    return selected


def native_observations():
    actual = {}
    for row, digest in log_rows(THREAD):
        data = row.get('payload', {})
        item = data.get('item', {})
        if data.get('type') == 'item_completed' and item.get('id') in {
                'exec-fccfeb1e-3742-449c-bd68-ce8c3cf6f266', 'exec-b138c637-b187-4220-8c9c-c369ef141c2c'}:
            assert item['exit_code'] == 0
            actual[item['id']] = {'sha256':digest,'exit':item['exit_code'],'session':item['process_id']}
        if data.get('type') == 'task_complete' and data.get('turn_id') == TURN:
            actual['turn'] = {'sha256':digest,'turn_id':TURN,'at':row['timestamp']}
    assert len(actual) == 3 and actual['turn']['sha256'] == 'a658fd79a90e9a2b757fb482215e41e51e2351dfaad919b264414a08fe176882'
    return actual


def completed_roster():
    calls = {}
    latest = None
    for row,digest in log_rows('01a1cbbd-d550-7bb3-ba1d-9a705137b449'):
        data = row.get('payload',{})
        if (data.get('namespace') == 'collaboration' and data.get('name') == 'list_agents'
                and json.loads(data['arguments']) == {}):
            calls[data['call_id']] = digest
        if data.get('type') == 'function_call_output' and data.get('call_id') in calls:
            result = json.loads(data['output'])
            owner = next((item for item in result['agents'] if item['agent_name'] == ACTOR),None)
            if owner and isinstance(owner['agent_status'],dict) and 'ModelIdentity’s typed checks passed' in owner['agent_status'].get('completed',''):
                latest = {'tool':'collaboration.list_agents','result':result,
                          'actual_call_sha256':calls[data['call_id']],'actual_result_sha256':digest,'at':row['timestamp']}
    assert latest
    return latest


def main():
    task = state()
    task_ref = exact(TASK,'0c766543d5a2c49621fdae2f8f054741724b22e2034394d1f2099d21ffec23e7')
    assert task['revision'] == 1764
    assignment = task['orchestration']['assignments'][ORIGIN]
    assert assignment['state'] == 'active' and assignment['native_id'] == ACTOR
    work = MANAGER.parent/f'work/{ORIGIN}/model-identity-typed-r1764'
    handoff_ref = exact(work/'MODEL-IDENTITY-TYPED-HANDOFF.json','86df8ac93729489099f992026460d185d08cf4a83221426320fb61654f992311')
    handoff = load(handoff_ref)
    assert handoff['status'] == 'exact_typed_candidate_ready_for_mapped_independent_review'
    assert handoff['task'] == task_ref and handoff['native_turn_id'] == TURN and handoff['native_thread_id'] == THREAD
    assert handoff['effective_settings'] == {'model':'gpt-6.1-sol','effort':'max'}
    assert handoff['canonical_source_edits'] == handoff['new_native_compile_export_replay_calls'] == handoff['public_formal_calls'] == 0
    typed_ref = handoff['typed_result']
    assert typed_ref['sha256'] == '6ee2db8d5b2e7cf522badaa88de33cc350092893006345cb9dadc5a3abcf70d0'
    typed = load(typed_ref)
    assert typed['status'] == 'positive_typed_candidate_pending_independent_reviews'
    assert typed['task'] == task_ref and typed['full_installed_environment_comparison'] == 'passed'
    assert typed['candidate_rows'] == 545 and typed['trusted_rows'] == 536 and typed['shared_rows'] == 535
    assert typed['native_launches_in_reader'] == typed['public_acceptance_calls'] == 0
    assert typed['axioms'] == ['Quot.sound','propext']
    assert handoff['inductive_statement_proof_status'] == typed['inductive_statement_proof_status'] == 'unverified'
    assert typed['preserved_theorem_exports'] == typed['theorem_exports'] == handoff['theorem_exports']
    assert typed['preserved_theorem_dependency_leaves'] == handoff['theorem_dependency_leaves']
    assert len(handoff['theorem_exports']) == len(handoff['theorem_dependency_leaves']) == 9
    assert len(handoff['inductive_statement_locators']) == len(handoff['inductive_statement_locator_refs']) == 2
    assert typed['inductive_statement_locators'] == handoff['inductive_statement_locators']
    assert [load(item) for item in handoff['inductive_statement_locator_refs']] == typed['inductive_statement_locators']
    for item in handoff['source_preimages']:
        read(item)

    adoption = load(handoff['target_adoption'])
    target = records.target(adoption['target'])
    theorem_names = {row['declaration'] for row in target['declarations']}
    assert len(theorem_names) == 9 and handoff['theorem_target'] == typed['target'] == adoption['target']
    assert handoff['target_approval'] == typed['target_approval'] == adoption['approval']
    assert handoff['input_closure'] == typed['input_closure']
    assert typed['input_closure']['sha256'] == '1885422d6465a6f22c42acb82837121e8fd3ffa130ddff7b937ba40c43834163'
    closure = formal._leaf(typed['input_closure'],'input_closure')
    assert closure['environment'] == adoption['environment'] and closure['trusted_export'] == adoption['trusted_complete_export']
    native = {key: load(handoff['original_native_operations'][key]) for key in ('compile','export','replay')}
    for phase, closure_key in (('compile','candidate_compile'),('export','candidate_export'),('replay','replay')):
        assert native[phase]['execution'] == closure[closure_key]
        leaf = formal._leaf(closure[closure_key],'execution')
        run = load(leaf['observation'])
        assert leaf['imports'] == [handoff['operative_logic_compile']]
        assert leaf['sources'] == [handoff['source']]
        assert run['exit_code'] == 0 and run['terminal_reaped'] and run['descendants_terminal'] and not run['remaining_processes']
    actual_header, actual = raw_rows(typed['candidate_raw_export'])
    frozen_header, frozen = raw_rows(typed['trusted_raw_export'])
    formal._compare_environment(actual_header,{name:row[0] for name,row in actual.items()},
                                frozen_header,{name:row[0] for name,row in frozen.items()},theorem_names)
    for locator in [*typed['theorem_locators'],*typed['inductive_statement_locators']]:
        records.locator(locator)
        entry = records.leaf(locator['export'],'declaration_export')
        dep = formal._leaf(entry['declaration_dependencies'],'dependencies')
        assert dep['trusted_export'] == closure['trusted_export'] and dep['export_run'] == closure['candidate_export']
        assert entry['declaration'] == locator['declaration'] == dep['declaration']
        row = actual[entry['declaration']][0]
        leaf = formal._leaf(entry['elaborated_type'],'elaborated_type')
        assert row['type'] == leaf['expression'] and row['universes'] == leaf['universes']
        if entry['declaration_kind'] == 'inductive':
            assert actual[entry['declaration']] == frozen[entry['declaration']]
    assert {row['declaration'] for row in typed['theorem_locators']} == theorem_names
    for name, item in typed['gate_leaves'].items():
        gate = formal._leaf(item,name)
        assert gate['target'] == adoption['target']
    review_ref = handoff['review_inputs']
    assert review_ref['sha256'] == 'efca5ba75478c58fa0551da1b8d054a26ddbd79f726c27427590991a229dc463'
    review = load(review_ref)
    assert review['theorem_exports'] == typed['theorem_exports'] and review['input_closure'] == typed['input_closure']
    assert review['inductive_statement_locators'] == typed['inductive_statement_locator_refs']
    assert len(typed['witness']['exact_shared_witness_dependency_rows']) == 8
    witness_replay = load(adoption['admissibility'])['replay']
    assert witness_replay == handoff['witness']['native_chain']['replay']['record']

    terminal = handoff['terminal']
    assert terminal['typed']['sha256'] == 'a5c66aecbff7ea1c589fc636397072b9c41dee04f40fa7de64d1cf24b88ba2fa'
    assert terminal['final_verification']['sha256'] == '3d670ccfbe8581fc7b61337eae77e78184401a83adf927d3973ea3b25991e1c8'
    assert terminal['final_writer']['sha256'] == '04c72c981576003cf43e147a5aee074c36e031a6df0c6a8f6c7e30e9883b5771'
    assert not terminal['remaining'] and terminal['actual_process_lookup_exit'] == 0
    pids = sorted(set(terminal['observed_pids']))
    ps = subprocess.run(['/bin/ps','-p',','.join(map(str,pids)),'-o','pid=,ppid=,stat=,comm='],
                        capture_output=True,text=True)
    assert ps.returncode == 1 and not ps.stdout and not ps.stderr
    for key in ('typed','final_writer'):
        stopped = load(terminal[key])
        assert stopped['exit'] == 0 and stopped['reaped'] and not stopped['remaining_group_members']
    board = exact(MANAGER/FOLDER/'foundations-originating-model-identity-typed-manager-final-board-r1764.json',
                  '3c2ec814427bdb0ebf06e529f0d3b1b2375ba90df0c54b7a7d623f8280137224')
    assert load(board)['task'] == task_ref and not load(board)['material_threads']
    for stage in handoff['collaboration'].values():
        for view in stage.values():
            assert load(view['terminal'])['exit'] == 0 and not view['actual']['items']
    roster = completed_roster()
    receipt = {key:roster[key] for key in ('tool','result')}
    check = keep(f'{FOLDER}/foundations-originating-model-identity-complete-typed-stopped-inspection-r1764.json',encoded({
        'status':'passed_exact_stopped_originating_ModelIdentity_candidate','at':datetime.now(timezone.utc).isoformat(),
        'task':task_ref,'handoff':handoff_ref,'typed_result':typed_ref,'input_closure':typed['input_closure'],
        'theorem_exports':typed['theorem_exports'],'inductive_statement_locators':typed['inductive_statement_locators'],
        'adoption':handoff['target_adoption'],'witness_replay':witness_replay,'canonical_source':handoff['source'],
        'review_inputs':review_ref,'actual_native':native_observations(),'actual_roster':roster,
        'observed_pids_absent':pids,'manager_board':board,'no_public_operation':True,
    }))
    print(json.dumps({'inspection':check}),flush=True)
    after = event(1764,'assignment.observe',{'assignment_id':ORIGIN,'receipt':receipt,
                  'changes':[handoff_ref,terminal['final_writer'],check]},
                  'Observed the complete typed ModelIdentity candidate and the originating owner’s stopped processes.',
                  'Nine retained theorem leaves and both separate inductive statements passed exact current typed inspection.',
                  'Register the exact stopped candidate before its mapped review.')
    after = event(after['revision'],'artifact.register',{'artifact_id':ARTIFACT,'assignment_id':ORIGIN,'source_path':handoff_ref['path']},
                  'Registered the complete originating typed ModelIdentity candidate for independent review.',
                  f'Exact typed, structural, witness and stopped evidence {check["sha256"]}.',
                  'Prepare mapped RB scientific/nonvacuity review and independent ordered Projector work on one held Task head.')
    assert artifact(after,ARTIFACT)['sha256'] == handoff_ref['sha256']


if __name__ == '__main__':
    main()
