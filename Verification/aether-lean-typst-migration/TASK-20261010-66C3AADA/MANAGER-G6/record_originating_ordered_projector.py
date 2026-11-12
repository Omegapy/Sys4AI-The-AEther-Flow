"""Reconcile the exact stopped originating RestSpace candidate and its typed evidence."""

from datetime import datetime,timezone
import argparse
import json
import subprocess

import formal_check as formal
import records_v2 as records
from adopt_foundations_ordered_projector import selected_rows
from inspect_foundations_public_proof import log_rows
from prepare_model_identity_public import FOLDER,NATIVE,ORIGIN,THREAD,exact,load
from rebind_model_identity_public import actual_tool
from record_model_identity_public import manager_board
from source_records import reference
from task_operations import MANAGER,ROOT,TASK,artifact,encoded,event,keep,read,ref,state

REVISION = 1784
TASK_SHA = '52723d37871b8fceb39708590f27cbc41db163995857f091035feba943d7c626'
TURN = '01a1cf00-7fb4-77e3-80a5-17176c2ec73b'
ARTIFACT = 'G6-FOUNDATIONS-IMPL-R6-ORDERED-PROJECTOR-CANDIDATE'
STOP_RECORD = f'{FOLDER}/foundations-originating-ordered-projector-stopped-inspection-r{REVISION}.json'


def current_rows(raw_ref,names):
    markers = {name:('"name":'+json.dumps(name)).encode() for name in names}
    found = {}
    count = 0
    with reference(raw_ref).open('rb') as stream:
        header = json.loads(stream.readline(formal.RAW_LINE_BYTES+1))
        while line := stream.readline(formal.RAW_LINE_BYTES+1):
            assert len(line) <= formal.RAW_LINE_BYTES
            count += 1
            if any(marker in line for marker in markers.values()):
                row = formal._declaration(json.loads(line))
                if row['name'] in names:
                    assert row['name'] not in found
                    found[row['name']] = row
    assert set(found) == set(names)
    return header,count,found


def inspect(args):
    task_ref = exact(TASK,TASK_SHA)
    task = state()
    assert task['revision'] == REVISION and task['orchestration']['assignments'][ORIGIN]['state'] == 'active'
    release_ref = exact(MANAGER/f'releases/FOUNDATIONS/{ORIGIN}/ordered-projector-current-r{REVISION}.json',
                        '03b7136eb4bcb24826e1317dfa943d6052a5fda5acbdc74143ab739544897fff')
    release = load(release_ref)
    handoff_ref = exact(args.handoff_path,args.handoff_sha256)
    stop_ref = exact(args.stopped_path,args.stopped_sha256)
    handoff,stop = map(load,(handoff_ref,stop_ref))
    assert release['task'] == handoff['task'] == task_ref and handoff['release'] == release_ref
    assert handoff['target'] == release['target'] and handoff['source_model'] == release['source_model']
    assert handoff['adoption'] == release['independent_adoption']
    assert handoff['source_preimages'] == release['source_preimages']
    assert handoff['public_formal_calls'] == handoff['canonical_source_and_task_writes'] == 0
    for item in release['source_preimages']:
        reference(item,release['read_grants'])
    assert handoff['typed_result']['sha256'] == '9a8aac2452a3aa893980434d792667962e087b5f5b440beb9ba3ad42a8450235'
    typed = load(handoff['typed_result'])
    assert typed['full_installed_environment_comparison'] == 'passed'
    assert typed['status'] == 'positive_typed_candidate_pending_independent_reviews'
    assert (typed['candidate_rows'],typed['trusted_rows']) == (6667,6658)
    assert 0 < typed['elapsed_seconds'] < release['python_limits']['total_seconds']
    assert typed['peak_rss_bytes'] <= release['python_limits']['memory_bytes']
    assert typed['target'] == release['target'] and typed['input_closure'] == handoff['input_closure']
    assert typed['theorem_exports'] == handoff['theorem_exports'] and len(handoff['theorem_exports']) == 2
    assert typed['gate_leaves'] == handoff['gate_leaves']
    closure = formal._leaf(handoff['input_closure'],'input_closure')
    assert closure['environment'] == release['environment'] and closure['candidate_compile'] == handoff['candidate_compile']
    assert closure['trusted_export'] == release['trusted_complete_export']
    final_ref = exact(ROOT/release['new_work_directory']/'final-verification.json',
                      '581c078f26d71055f3bc1261de41e7cebaa3900c87f05ab0e943f0693d41c2f2')
    assert final_ref in list(records.refs(handoff))
    assert handoff['terminal']['final_writer'] == stop_ref
    final = load(final_ref)
    assert final['task'] == task_ref and final['release'] == release_ref
    assert final['typed_result'] == handoff['typed_result'] and not final['typed_refusal']
    assert final['status'] == 'verified_exact_stopped_typed_candidate'
    assert final['candidate_compile'] == handoff['candidate_compile']
    assert stop['exit'] == 0 and stop['reaped'] and not stop['remaining_group_members']
    assert final_ref in stop['results'] and stop['pid'] == stop['pgid'] == final['writer_pid']
    assert not final['remaining_processes'] and final['process_lookup_exit'] == 0
    for checkpoint in ('before_typed_retry','before_final_handoff'):
        views = final['collaboration'][checkpoint]
        assert set(views) == {'unread','eligible'}
        for result in views.values():
            terminal = load(result['terminal'])
            assert terminal['exit'] == 0 and not terminal['stderr']
            assert result['actual']['total'] == result['actual']['remaining'] == 0
    observations = {}
    pids = {*args.pid,*final['observed_pids'],final['writer_pid']}
    for phase,key in (('compile','candidate_compile'),('export','candidate_export'),('replay','replay')):
        leaf = closure[key]
        run,observed,owner = formal._execution(leaf)
        assert run['phase'] == phase and run['profile'] == release['native_profile']
        assert run['qualification'] == release['native_boundary']
        assert run['sources'] == [release['source_preimages'][0]] and run['imports'] == release['candidate_imports']
        assert owner['assignment_id'] == ORIGIN and owner['native_id'] == NATIVE
        assert run['owner']['binding'] == release['binding'] and run['owner']['admission']['sha256'] == TASK_SHA
        assert observed['status'] == 'passed' and observed['exit_code'] == 0
        assert observed['terminal_reaped'] and observed['descendants_terminal'] and not observed['remaining_processes']
        assert not observed['errors'] and observed['elapsed_seconds'] < release['native_limits']['total_seconds']
        assert observed['peak_sampled_rss_bytes'] <= release['native_limits']['observed_rss_bytes']
        pids.update(row['pid'] for row in observed['observed_processes'])
        observations[phase] = {'execution':leaf,'observed':run['observation'],'output':run['output'],
                               'seconds':observed['elapsed_seconds'],'peak_rss_bytes':observed['peak_sampled_rss_bytes']}
        if phase != 'compile':
            assert run['compile'] == handoff['candidate_compile']
    target = records.target(release['target'])
    names = release['ordered_query']
    assert names == [row['declaration'] for row in target['declarations']]
    raw = observations['export']['output']
    header,count,rows = current_rows(raw,names)
    assert header['module'] == release['module'] and header['scope'] == 'complete-module'
    assert header['selected'] == names and not header['missing']
    trusted_run = formal._leaf(closure['trusted_export'],'execution')
    old_rows = selected_rows(trusted_run['output'],set(names))
    for target_entry,exported_ref in zip(target['declarations'],handoff['theorem_exports']):
        exported = records.leaf(exported_ref,'declaration_export')
        name = exported['declaration']
        assert name == target_entry['declaration']
        assert exported['source'] == release['source_preimages'][0] and exported['module'] == release['module']
        assert exported['target'] == release['target'] and exported['run'] == closure['candidate_export']
        assert exported['elaborated_type'] == target_entry['elaborated_type']
        value = formal._leaf(exported['elaborated_type'],'elaborated_type')
        actual,prior = rows[name],old_rows[name]
        assert actual['kind'] == prior['kind'] == exported['declaration_kind'] == 'theorem'
        assert actual['type'] == prior['type'] == value['expression']
        assert actual['universes'] == prior['universes'] == value['universes']
        deps = formal._leaf(exported['declaration_dependencies'],'dependencies')
        assert deps['declaration'] == name and deps['export_run'] == closure['candidate_export']
        assert deps['trusted_export'] == closure['trusted_export']
    for gate,key in (('target_match','target_match'),('axiom_audit','axiom_audit'),('kernel_recheck','kernel_recheck')):
        value = formal._leaf(handoff['gate_leaves'][gate],key)
        assert value['target'] == release['target']
        if gate == 'kernel_recheck':
            assert value['run'] == closure['replay'] and value['modules'] == [release['module']]
        else:
            assert value['candidate_export'] == closure['candidate_export'] and value['trusted_export'] == closure['trusted_export']
        if gate == 'target_match':
            assert set(value['declarations']) == set(names)
        if gate == 'axiom_audit':
            assert set(value['axioms']) <= formal.ALLOWED_AXIOMS
    runtime = actual_tool(args.roster_call,'list_agents')
    roster = json.loads(runtime.pop('actual_result'))
    actual_actor, = [row for row in roster['agents'] if row['agent_name'] == NATIVE]
    assert set(actual_actor['agent_status']) == {'completed'}
    actual = {}
    for row,digest in log_rows(THREAD):
        payload = row.get('payload',{})
        item = payload.get('item',{})
        if payload.get('turn_id') != TURN:
            continue
        if payload.get('type') == 'item_completed' and item.get('process_id') in args.session:
            assert item['type'] == 'CommandExecution' and item['exit_code'] == 0
            actual[item['process_id']] = {'id':item['id'],'exit':0,'sha256':digest}
        if payload.get('type') == 'task_complete':
            actual['completed'] = {'at':row['timestamp'],'sha256':digest}
    assert set(actual) == {*args.session,'completed'}
    checked = subprocess.run(['/bin/ps','-p',','.join(map(str,sorted(pids))),'-o','pid=,ppid=,stat=,comm='],
                             capture_output=True,text=True,timeout=10)
    assert checked.returncode == 1 and not checked.stdout and not checked.stderr
    assert ref(TASK) == task_ref
    result = keep(STOP_RECORD,encoded({
        'status':'passed_stopped_current_ordered_Projector_candidate','at':datetime.now(timezone.utc).isoformat(),
        'task':task_ref,'handoff':handoff_ref,'worker_stopped_receipt':stop_ref,'release':release_ref,
        'actual_worker_final_verification':final_ref,
        'adoption':handoff['adoption'],'target':handoff['target'],'source_model':handoff['source_model'],
        'candidate_compile':handoff['candidate_compile'],'input_closure':handoff['input_closure'],
        'theorem_exports':handoff['theorem_exports'],'typed_result':handoff['typed_result'],'gate_leaves':handoff['gate_leaves'],
        'source_preimages':handoff['source_preimages'],'observed_native_chain':observations,'current_raw_row_count':count,
        'raw_byte_equal_to_original':raw['sha256']==release['preserved_exact_historical_originating_raw']['sha256'],
        'actual_manager_collaboration':manager_board(),'material_threads':[],
        'actual_native_completion_and_terminal_rows':actual,'actual_roster_log':runtime,
        'actual_roster_receipt':{'tool':'collaboration.list_agents','result':roster},
        'observed_pids_absent':sorted(pids),'all_owned_processes_stopped':True,
    }))
    print(json.dumps({'stopped_inspection':result,'operative_RestSpace':handoff['candidate_compile'],
                      'two_theorem_exports':handoff['theorem_exports']}),flush=True)
    return result


def record(inspection,attempt):
    evidence = load(inspection)
    task = state()
    if task['revision'] == REVISION:
        task = event(REVISION,'assignment.observe',{'assignment_id':ORIGIN,'receipt':evidence['actual_roster_receipt'],
            'changes':[evidence['handoff'],evidence['worker_stopped_receipt'],inspection]},
            'Observed the originating ordered Projector candidate and all scoped processes stop.',
            f'The three current qualified native phases and typed two-theorem evidence were independently reopened at {inspection["sha256"]}.',
            'Register the exact candidate for mapped independent scientific/nonvacuity review and dependent preparation.',attempt=attempt)
        attempt = 1
    assert task['revision'] == REVISION+1
    after = event(task['revision'],'artifact.register',{'artifact_id':ARTIFACT,'assignment_id':ORIGIN,
            'source_path':evidence['handoff']['path']},
        'Registered the exact originating ordered Projector candidate and current RestSpace compilation.',
        'Both selected theorem statement types, the complete environment comparison, allowed axioms and original native terminals are bound. Public proof acceptance stays a later operation.',
        'Prepare the mapped review and exact independent Decomposition inputs.',attempt=attempt)
    assert artifact(after,ARTIFACT)['sha256'] == evidence['handoff']['sha256']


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
