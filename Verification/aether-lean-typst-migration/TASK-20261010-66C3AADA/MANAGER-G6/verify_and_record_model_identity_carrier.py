"""Reconcile the stopped independent owner and record current ModelIdentity results."""

from datetime import datetime, timezone
import json
import subprocess

from inspect_foundations_public_proof import log_rows
from task_operations import MANAGER, ROOT, TASK, artifact, encoded, event, keep, read, ref, state

FOLDER = 'native-proof-memory-r1697'
SUBTASK = 'FOUNDATIONS-INTEGRATION-TARGETS'
WORKER = 'G6-FOUNDATIONS-INTEGRATION-TARGETS'
ACTOR = '/root/migration_manager_g6/foundations_integration_targets'
WORKER_THREAD = '01a1cdd7-8c66-7c62-821a-bf259c2632dc'
WORKER_TURN = '01a1ce85-1792-73e1-9fbb-b27d7f419c5e'
MANAGER_THREAD = '01a1cbbd-d550-7bb3-ba1d-9a705137b449'
OLD_ARTIFACT = f'{WORKER}-R2-MODEL-IDENTITY-TYPES-WITNESS'
ARTIFACT = f'{WORKER}-R2-MODEL-IDENTITY-CARRIER'
RESULT = 'G6-RESULT-FOUNDATIONS-INDEPENDENT-MODEL-IDENTITY'


def load(reference):
    return json.loads(read(reference))


def exact(path, digest):
    item = ref(path)
    assert item['sha256'] == digest, item
    return item


def native_roster():
    actual_call = None
    for row, digest in log_rows(MANAGER_THREAD):
        value = row.get('payload', {})
        if value.get('call_id') != 'call_6bd0e68c3c5c462e8f58595da34a7dbd':
            continue
        if value['type'] == 'function_call':
            assert value['namespace'] == 'collaboration' and value['name'] == 'list_agents'
            assert json.loads(value['arguments']) == {}
            actual_call = digest
        if value['type'] == 'function_call_output':
            roster = json.loads(value['output'])
            actor = next(item for item in roster['agents'] if item['agent_name'] == ACTOR)
            assert set(actor['agent_status']) == {'completed'}
            assert actual_call == '5f05dc7d0415bfbeacec436af8de60d58519b8b4744b1e7bc02a56af667986e5'
            assert digest == '3f131bf7219d10408d1fe08064a408f27085ebc824cb3b48b9185d8637bd4212'
            return roster, {'call_sha256': actual_call, 'result_sha256': digest, 'at': row['timestamp']}
    raise AssertionError('The actual completed roster is missing.')


def observed_worker_terminal():
    required = {'58059': 'handoff_writer', '91582': 'stopped_handoff'}
    results = {}
    for row, digest in log_rows(WORKER_THREAD):
        value = row.get('payload', {})
        if value.get('type') == 'item_completed':
            item = value.get('item', {})
            if item.get('type') == 'CommandExecution' and item.get('process_id') in required:
                assert item['exit_code'] == 0
                results[required[item['process_id']]] = {'id': item['id'], 'sha256': digest, 'exit_code': 0}
        if value.get('type') == 'task_complete' and value.get('turn_id') == WORKER_TURN:
            results['actual_native_completion'] = {'turn_id': WORKER_TURN, 'sha256': digest, 'at': row['timestamp']}
    assert set(results) == {*required.values(), 'actual_native_completion'}
    return results


def main():
    task = state()
    task_ref = exact(TASK, '5de9c8cd2a75fd4608e242e4a7dd09ae9c213a5bf9b3d390f830b04e33c65b9d')
    assert task['revision'] == 1755 and task['orchestration']['assignments'][WORKER]['state'] == 'active'
    work = MANAGER.parent / f'work/{WORKER}/model-identity-carrier-r1755'
    handoff_ref = exact(work / 'handoff.json', '6a52c7aeb88a08a9ff016e8e75b65be75cdfe0c7924018acf9940d4527465ca9')
    stopped_ref = exact(work / 'stopped-handoff-terminal.json', '2fbc39ed4ade76b758c79733ad01ab71c0226190a7698fee7f306128008e9a67')
    strict_ref = exact(MANAGER / FOLDER / 'manager-model-identity-carrier-r1755-strict-comparison.json',
                       'e32dec46b5a69586ae25c76d04b56add223674e220c3572ce1ca4ae8b778661c')
    manager_terminal = exact(MANAGER / FOLDER / 'manager-model-identity-carrier-r1755-strict-terminal-v2.json',
                             '2ffe395aff9c1ed9653cd1175cdf0c151fa301e2b17c90ffc19e2b831a5714eb')
    handoff, stopped, strict, terminal = map(load, (handoff_ref, stopped_ref, strict_ref, manager_terminal))
    assert handoff['status'] == 'current_independent_ModelIdentity_dependent_carrier_verified_and_stopped'
    assert handoff['task'] == task_ref == terminal['task'] and stopped['handoff'] == handoff_ref
    assert handoff['strict_result']['sha256'] == '42350c56333de9e39dd783b513cef7c79677ee567c1e11e911abc6fdbb4e912d'
    assert handoff['strict_terminal']['sha256'] == 'a9ed7e376a06fb83a4cd742d1ed5dd0b1a2b0f5a5a61941f8c173ebb2ee4cc40'
    assert handoff['exact_eight_witness_dependency_rows']['sha256'] == 'a16c5d2ea4e18b0da1fdc7ae265423e69d8efb48ebe1c7bbce3c5615bc1a3fbc'
    assert handoff['native_result'] == strict['native']
    assert handoff['complete_raw'] == strict['current_raw']
    assert all(handoff[key] == strict['template'][key] for key in ('source','compile','export'))
    assert handoff['preserved_exact_typed_statements'] == strict['typed']
    assert handoff['current_operative_Logic'] == strict['operative_logic_compile']
    assert handoff['retained_witness_replay'] == strict['witness']['replay']
    assert handoff['comparison']['allowed_local_absences'] == strict['supported_optional_missing']
    assert handoff['comparison']['exact_matches'] == 535 and strict['historical_row_count'] == 545
    assert strict['current_owned'] == 74 and strict['current_rows'] == 536
    assert strict['additional_carrier_placeholders'] == ['sorryAx'] and len(strict['witness_import_row_sha256s']) == 8
    for key in ('strict_result','exact_eight_witness_dependency_rows','carrier_source_freeze'):
        read(handoff[key])
    worker_run = load(handoff['strict_terminal'])
    for run in (worker_run['observation'], terminal['observations']):
        assert run['status'] == 'passed' and run['exit_code'] == 0 and run['terminal_reaped']
        assert run['descendants_terminal'] and not run['remaining_processes'] and not run['errors']
    assert stopped['ps'] == {'exit_code': 1, 'rows': []} and stopped['actual_final_command']['session'] == 58059
    pids = set(handoff['process_terminal']['known_pids']) | {handoff['handoff_writer_pid'], terminal['supervisor_pid']}
    pids.update(row['pid'] for row in terminal['observations']['observed_processes'])
    assert len(pids) == 23
    rows = subprocess.run(['/bin/ps','-p',','.join(map(str,sorted(pids))),'-o','pid=,ppid=,stat=,comm='],
                          capture_output=True,text=True)
    assert rows.returncode == 1 and not rows.stdout.strip() and not rows.stderr
    for row in handoff['before_final_handoff_board'].values():
        assert load(row['output'])['remaining'] == load(row['output'])['total'] == row['total'] == 0
        command = load(row['terminal'])
        assert command['exit_code'] == 0 and command['waited']
    earlier_board = load(ref(MANAGER/FOLDER/'foundations-model-identity-carrier-manager-board-r1755.json'))
    checks = {}
    for key in ('unread','eligible'):
        argv = earlier_board['checks'][key]['argv']
        run = subprocess.run(argv, cwd=ROOT, capture_output=True, text=True, timeout=25)
        assert run.returncode == 0 and not run.stderr
        output = json.loads(run.stdout)
        assert output['remaining'] == output['total'] == 0
        checks[key] = {'argv':argv,'actual_exit':run.returncode,'actual_output':output}
    roster, native_evidence = native_roster()
    exact_terminal = observed_worker_terminal()
    old_typed = artifact(task, OLD_ARTIFACT)
    assert old_typed == handoff['previous_Logic_and_ModelIdentity_handoff'] or old_typed['sha256'] == handoff['previous_Logic_and_ModelIdentity_handoff']['sha256']
    inspection = keep(f'{FOLDER}/foundations-model-identity-carrier-stopped-inspection-r1755.json',encoded({
        **strict,'status':'passed_exact_stopped_independent_ModelIdentity_carrier_inspection',
        'at':datetime.now(timezone.utc).isoformat(),'assignment':WORKER,'task':task_ref,
        'handoff':handoff_ref,'worker_stop':stopped_ref,'manager_strict':strict_ref,'manager_strict_terminal':manager_terminal,
        'previous_typed_witness':old_typed,'actual_completed_roster':native_evidence,'actual_worker_terminal_rows':exact_terminal,
        'all_owned_processes_stopped':True,'observed_pids_absent':sorted(pids),'manager_final_collaboration':checks,
        'material_threads':[],
    }))
    print(json.dumps({'inspection': inspection}), flush=True)
    after = event(1755,'assignment.observe',{'assignment_id':WORKER,
                  'receipt':{'tool':'collaboration.list_agents','result':roster},'changes':[handoff_ref,stopped_ref,inspection]},
                  'Observed the independent ModelIdentity carrier owner complete and all recorded processes stopped.',
                  f'Exact current and retained evidence, final collaboration and stopped inspection {inspection["sha256"]}.',
                  'Register the exact independent carrier and verify the current target work.')
    after = event(after['revision'],'artifact.register',{'artifact_id':ARTIFACT,'assignment_id':WORKER,'source_path':handoff_ref['path']},
                  'Registered the independent ModelIdentity carrier and the preserved two-parameter witness link.',
                  f'The exact carrier handoff is {handoff_ref["sha256"]} and directly inspected under the current selected profile.',
                  'Record the independent exact carrier result.')
    assert artifact(after,ARTIFACT)['sha256'] == handoff_ref['sha256']
    selected = after['orchestration']['subtasks'][SUBTASK]
    assert selected['round'] == 2
    artifacts = [OLD_ARTIFACT, ARTIFACT]
    after = event(after['revision'],'result.record',{'result_id':RESULT,'assignment_id':WORKER,'acceptance_id':None,
                  'baseline':selected['digest'],'round':2,'artifact_ids':artifacts,'changes':[strict['template']['source']],
                  'checks':[inspection,manager_terminal,handoff['strict_result']],
                  'limitations':['Carrier theorem placeholders provide no proof. The finite witness is scoped to Boolean matter settings and a fixed probe.']},
                  'Recorded the complete independent ModelIdentity target preparation.',
                  'All 545 expected rows were accounted for, with 535 exact matches, ten supported local omissions and eight witness import rows equal.',
                  'Verify the original independent target criteria and adopt the exact formal target.')
    evidence = [
        'All twelve exact earlier Logic declarations, independent finite witness and separate public Logic scope remain preserved.',
        'The independently compiled qualified operative Logic object and exact compile/export/replay references were reopened.',
        'The exact original Plan, Foundations R6 scope, historical results and independent roles remain.',
        'The current carrier matches nine theorem types, two structure statements and the complete Correspondence structure family.',
        'All eight imported witness rows match byte for byte. The existing independent kernel replay and exact observations 5 and 13 remain applicable.',
        'Fresh native compile/export, two bounded strict comparisons and exact stopped receipts passed. Both initial local harness refusals are retained.',
    ]
    assert len(selected['baseline']['criteria']) == len(evidence)
    event(after['revision'],'subtask.verify',{'subtask_id':SUBTASK,'baseline':selected['digest'],'round':2,'result_id':RESULT,
          'acceptance_id':None,'artifacts':artifacts,
          'criteria':[{'criterion':criterion,'evidence':result} for criterion,result in zip(selected['baseline']['criteria'],evidence)],
          'inspection':[inspection,manager_terminal]},
          'Verified current independent ModelIdentity carrier preparation and the finite witness.',
          f'Direct exact typed, environment, witness and stopped inspection {inspection["sha256"]}.',
          'Approve the nine exact theorem targets and separately check the two inductive statements through the originating owner.')
    

if __name__ == '__main__':
    main()
