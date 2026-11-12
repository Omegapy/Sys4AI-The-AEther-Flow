"""Verify and register the stopped, exact ModelIdentity public proof and statements."""

from concurrent.futures import ThreadPoolExecutor
from datetime import datetime,timezone
import argparse
import ast
import json
import subprocess

import records_v2 as records
from inspect_foundations_public_proof import log_rows
from prepare_model_identity_public import FOLDER,LIMITS,NATIVE,ORIGIN,THREAD,exact,load
from rebind_model_identity_public import actual_tool
from reconcile_model_identity_public_return import RELEASE,RESULT_SHA,REVISION,TASK_SHA
from task_operations import MANAGER,ROOT,TASK,artifact,encoded,event,keep,read,ref,state

ARTIFACT = 'G6-FOUNDATIONS-IMPL-R6-MODEL-IDENTITY-CURRENT-PUBLIC'
STOP_RECORD = f'{FOLDER}/foundations-originating-model-identity-public-stopped-inspection-r{REVISION}.json'
TURN = '01a1ceea-92f1-7623-81d1-3d384f682930'


def manager_board():
    previous = load(ref(MANAGER/FOLDER/'foundations-paired-manager-board-and-preimages-r1772.json'))
    initial = previous['actual_board']['reviewer']
    def check(view):
        argv = initial[view]['argv']
        call = subprocess.run(argv,cwd=ROOT,capture_output=True,text=True,timeout=25)
        assert call.returncode == 0 and not call.stderr
        data = json.loads(call.stdout)
        item, = data['items']
        assert data['remaining'] == 0 and data['total'] == 1
        assert item['source'] == previous['only_existing_nonmaterial_notice'] and not item['message']['material']
        return view,{'argv':argv,'actual_exit':call.returncode,'actual_output':data}
    with ThreadPoolExecutor(max_workers=2) as executor:
        return dict(executor.map(check,('eligible','unread')))


def inspect(args):
    live = exact(TASK,TASK_SHA)
    task = state()
    assert task['revision'] == REVISION and task['orchestration']['assignments'][ORIGIN]['state'] == 'active'
    release_ref = exact(RELEASE,'3951f02249ee3c7fcefcdcac540c76edc5a458c29e22f21a746ad5b647d5422d')
    release = load(release_ref)
    successor = exact(MANAGER/f'releases/FOUNDATIONS/{ORIGIN}/model-identity-two-statements-r{REVISION}.json',
                      '9ae55170bdda3190ec6596f96e0e197b4d0fd4e5c021dccb833ff52b8ab2673a')
    correction = load(successor)
    assert release['task'] == correction['task'] == live
    proof = correction['theorem_public_return']
    assert proof['sha256'] == RESULT_SHA
    reopened = records.leaf(proof,'formal_check')
    assert reopened['target'] == release['target'] and len(reopened['exports']) == 9
    assert reopened['exports'] == release['theorem_exports']
    assert reopened['scientific_review'] == [release['scientific_review']]
    assert reopened['nonvacuity_review'] == [release['nonvacuity_review']]
    proof_inspection = correction['manager_verified_installed_theorem_return']
    observed = load(proof_inspection)
    assert observed['installed_proof_return'] == proof and observed['public_call_returned'] and observed['theorem_count'] == 9
    assert observed['task'] == live and observed['source_preimages'] == release['source_preimages']
    pids = set(observed['observed_pids_absent'])
    handoff_ref = exact(args.handoff_path,args.handoff_sha256)
    stop_ref = exact(args.stopped_path,args.stopped_sha256)
    handoff,stop = map(load,(handoff_ref,stop_ref))
    assert ROOT/handoff_ref['path'] == ROOT/correction['new_output_directory']/'MODEL-IDENTITY-PUBLIC-HANDOFF.json'
    direct = {(value['path'],value['sha256']) for value in records.refs(handoff)}
    final_ref = exact(ROOT/correction['new_output_directory']/'final-verification.json',
                      '45d4a9eabb98e03ac51cf5ec4dd6dfdfdb2ebdd2b92b1451548c39383c0404de')
    assert (final_ref['path'],final_ref['sha256']) in direct
    final = load(final_ref)
    assert final['status'] == 'all_three_original_public_operations_returned'
    assert final['current_conditional_theorems'] == 9 and final['current_inductive_statements_proof_unverified'] == 2
    assert final['new_theorem_public_calls_in_successor'] == final['new_native_calls'] == 0
    assert not final['remaining_processes'] and final['process_lookup_exit'] == 0
    for checkpoint in ('before_statement_candidate_revision','before_final_handoff'):
        views = final['collaboration'][checkpoint]
        assert set(views) == {'unread','eligible'}
        for result in views.values():
            terminal = load(result['terminal'])
            assert terminal['task'] == live and terminal['release'] == successor
            assert terminal['exit'] == 0 and not terminal['stderr']
            assert json.loads(terminal['stdout']) == result['actual']
            assert result['actual']['total'] == result['actual']['remaining'] == 0
    pids.update(final['observed_pids'])
    direct.update((value['path'],value['sha256']) for value in records.refs(final))
    contained = lambda item: (item['path'],item['sha256']) in direct
    for item in [live,proof,successor,release_ref,*release['source_preimages']]:
        assert contained(item),item
    assert handoff['terminal']['final_writer'] == stop_ref and handoff['terminal']['final_verification'] == final_ref
    assert stop['exit'] == 0 and stop['reaped'] and not stop['deadline_expired']
    assert not stop['remaining_process_group'] and not stop['stderr'] and json.loads(stop['stdout']) == final_ref
    pids.update(handoff['terminal']['observed_pids'])
    assert stop['pid'] == stop['pgid'] and stop['pid'] in pids
    assert handoff['public_call_count'] == {'publish_check':1,'validate_statement':2}
    assert handoff['new_native_compile_export_replay_calls'] == handoff['canonical_source_and_task_edits'] == 0
    assert handoff['new_theorem_calls_in_statement_successor'] == 0
    statement_root = ROOT/correction['new_output_directory']
    terminal_files = sorted(statement_root.glob('*/terminal.json'))
    assert len(terminal_files) == 2
    locators = {load(item)['declaration']:item for item in release['statement_locator_refs']}
    assert {name.rsplit('.',1)[-1] for name in locators} == {'Model','ParameterBundle'}
    expected_returns = {
        'Model':('64927342522a9d65e1758543207c4521a4141408aa6083d37873198d08b91dc6',
                 '717f3029e494cfca147a17f7aa6ac596be0077e4683fd3d6ec5829a9d40910da'),
        'ParameterBundle':('65186fc7467a84c8fa079ca2427227ddecadc76157ee159443bb20f0fbc5380f',
                           '5251170b51bb6ac87c324b4aa54be96c707040d0a5793193806fe12a9660362f'),
    }
    returned_statements = {}
    for location in terminal_files:
        terminal_ref = ref(location)
        terminal = load(terminal_ref)
        result = load(terminal['result'])
        launch = load(terminal['launch'])
        operation = load(result['packet'])
        assert contained(terminal_ref) and contained(terminal['result'])
        assert terminal['exit'] == 0 and terminal['reaped'] and not terminal['deadline_expired']
        assert terminal['failure'] is None and not terminal['remaining_process_group']
        assert terminal['diagnostics_within_bound'] and terminal['diagnostic_bytes'] <= LIMITS['diagnostic_bytes']
        assert terminal['diagnostic_bytes'] == len(read(terminal['stdout'])) + len(read(terminal['stderr']))
        assert terminal['pid'] == launch['pid'] == result['writer_pid'] == terminal['pgid'] == launch['pgid']
        assert terminal['supervisor_pid'] == launch['supervisor_pid']
        pids.update((terminal['pid'],terminal['supervisor_pid']))
        assert 0 < result['seconds'] <= terminal['elapsed_seconds'] < LIMITS['total_seconds']
        assert 0 < result['peak_rss_bytes'] <= LIMITS['memory_bytes']
        assert result['public_call_count'] == 1 and result['new_native_calls'] == result['new_theorem_calls'] == 0
        assert result['source_preimages'] == release['source_preimages'] and result['limits'] == LIMITS
        assert operation['entry_point'] == 'formal_check.validate_statement'
        assert operation['limits'] == launch['limits'] == LIMITS and operation['driver'] == launch['driver']
        driver = ast.parse(read(operation['driver']).decode())
        assert any(isinstance(node,ast.Call) and ast.unparse(node.func)=='formal_check.validate_statement'
                   for node in ast.walk(driver))
        assert not any(isinstance(node,ast.Call) and ast.unparse(node.func)=='formal_check.publish_check'
                       for node in ast.walk(driver))
        returned = result['actual_return']
        assert returned['status'] == 'current' and returned['proof'] == 'unverified'
        statement = returned['statement']
        name = statement['declaration']
        assert name not in returned_statements and statement['declaration_kind'] == 'inductive'
        assert expected_returns[name.rsplit('.',1)[-1]] == (terminal['result']['sha256'],terminal_ref['sha256'])
        assert statement['target'] == release['target'] and statement == load(locators[name])
        assert statement == load(operation['input'])
        returned_statements[name] = {'locator':locators[name],'actual_result':terminal['result'],'actual_terminal':terminal_ref,
                                     'status':'current','proof':'unverified','seconds':result['seconds'],
                                     'peak_rss_bytes':result['peak_rss_bytes']}
    assert set(returned_statements) == set(locators)
    assert not (ROOT/release['working_directory']/'model-statement').exists()
    assert not (ROOT/release['working_directory']/'parameter-bundle-statement').exists()
    pids.update(args.pid)
    rows = subprocess.run(['/bin/ps','-p',','.join(map(str,sorted(pids))),'-o','pid=,ppid=,stat=,comm='],
                          capture_output=True,text=True,timeout=10)
    assert rows.returncode == 1 and not rows.stdout and not rows.stderr
    actual = {}
    for row,digest in log_rows(THREAD):
        p = row.get('payload',{})
        i = p.get('item',{})
        if p.get('turn_id') != TURN:
            continue
        if p.get('type') == 'item_completed' and i.get('process_id') in args.session:
            assert i['type'] == 'CommandExecution' and i['exit_code'] == 0
            actual[i['process_id']] = {'id':i['id'],'exit':i['exit_code'],'sha256':digest}
        if p.get('type') == 'task_complete':
            actual['completion'] = {'at':row['timestamp'],'sha256':digest}
    assert set(actual) == {*args.session,'completion'},actual
    runtime = actual_tool(args.roster_call,'list_agents')
    roster = json.loads(runtime.pop('actual_result'))
    item, = [row for row in roster['agents'] if row['agent_name'] == NATIVE]
    assert set(item['agent_status']) == {'completed'}
    prior_context = release['binding']
    assert prior_context['assignment'] == ORIGIN and prior_context['actor'] == NATIVE
    inspection = keep(STOP_RECORD,encoded({
        'status':'verified_exact_stopped_ModelIdentity_public_theorems_and_inductive_statements','at':datetime.now(timezone.utc).isoformat(),
        'task':live,'handoff':handoff_ref,'worker_stopped_receipt':stop_ref,'release':release_ref,'two_statement_release':successor,
        'actual_worker_final_verification':final_ref,
        'theorem_count':9,'statement_count':2,'actual_theorem_public_return':proof,'actual_inductive_statement_returns':returned_statements,
        'theorem_wrapper_reconciliation':proof_inspection,'actual_native_completion_and_terminal_rows':actual,
        'actual_roster_receipt':{'tool':'collaboration.list_agents','result':roster},'actual_roster_log':runtime,
        'manager_final_collaboration':manager_board(),'material_threads':[],'source_preimages':release['source_preimages'],
        'physical_correspondence_open':release['physical_duty_open'],'observed_pids_absent':sorted(pids),'all_owned_processes_stopped':True,
    }))
    print(json.dumps({'stopped_inspection':inspection,'theorem_return':proof,'actual_inductives':returned_statements}),flush=True)
    return inspection


def record(inspection, attempt):
    evidence = load(inspection)
    current = state()
    assert evidence['all_owned_processes_stopped'] and not evidence['material_threads']
    if current['revision'] == REVISION:
        current = event(REVISION,'assignment.observe',{'assignment_id':ORIGIN,'receipt':evidence['actual_roster_receipt'],
            'changes':[evidence['handoff'],evidence['worker_stopped_receipt'],inspection]},
            'Observed the exact originating ModelIdentity public work complete and all processes stopped.',
            f'The genuine nine-theorem return, two separate statement results, and actual stopped inspection are {inspection["sha256"]}.',
            'Register the exact current public result without changing the open physical correspondence duty.',attempt=attempt)
        attempt = 1
    assert current['revision'] == REVISION+1
    current = event(REVISION+1,'artifact.register',{'artifact_id':ARTIFACT,'assignment_id':ORIGIN,
                'source_path':evidence['handoff']['path']},
        'Registered the nine current conditional ModelIdentity theorems and two current inductive statement checks.',
        'The genuine theorem result returned once. Both standalone inductive statements have proof unverified. The original post-return wrapper failure and exact correction are preserved.',
        'Continue the exact current originating ordered Projector proof candidate.',attempt=attempt)
    assert artifact(current,ARTIFACT)['sha256'] == evidence['handoff']['sha256']


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--handoff-path')
    parser.add_argument('--handoff-sha256')
    parser.add_argument('--stopped-path')
    parser.add_argument('--stopped-sha256')
    parser.add_argument('--roster-call')
    parser.add_argument('--session',action='append',default=[])
    parser.add_argument('--pid',type=int,action='append',default=[])
    parser.add_argument('--attempt',type=int,default=1)
    parser.add_argument('--resume-record',action='store_true')
    args = parser.parse_args()
    inspection = ref(MANAGER/STOP_RECORD) if args.resume_record else inspect(args)
    record(inspection,args.attempt)


if __name__ == '__main__':
    main()
