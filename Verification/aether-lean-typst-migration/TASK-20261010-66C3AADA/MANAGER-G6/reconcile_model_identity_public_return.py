"""Authenticate a genuine public theorem return after the local result writer failed."""

from datetime import datetime, timezone
import argparse
import ast
import json
import subprocess

import records_v2 as records
from inspect_foundations_public_proof import log_rows
from prepare_model_identity_public import FOLDER, LIMITS, NATIVE, ORIGIN, THREAD, exact, load
from source_records import admitted_scope, reference, retained_scope, task_record
from task_operations import MANAGER, ROOT, TASK, encoded, keep, read, ref, state

REVISION = 1780
RELEASE = MANAGER / f'releases/FOUNDATIONS/{ORIGIN}/model-identity-public-r{REVISION}.json'
RESULT_SHA = 'ad88ba4810d834dcbfef5932202dd6d988f74ddca443d50a9d0eb762255c190e'
TASK_SHA = 'c85d43fe79425c4bd6a0239f2092ef5e28ce4b44bc9a88a98b5123e11383caa5'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('failure_sha256')
    parser.add_argument('terminal_sha256')
    parser.add_argument('native_session')
    args = parser.parse_args()
    live = exact(TASK,TASK_SHA)
    task = state()
    assert task['revision'] == REVISION and task['orchestration']['assignments'][ORIGIN]['state'] == 'active'
    release_ref = exact(RELEASE,'3951f02249ee3c7fcefcdcac540c76edc5a458c29e22f21a746ad5b647d5422d')
    release = load(release_ref)
    assert release['task'] == live
    binding = release['binding']
    work = ROOT/release['work_scope']
    assert binding['actor'] == NATIVE and admitted_scope(binding) == work
    assert task_record(binding,release['retained_admission_snapshot']) == task
    assert retained_scope(binding,release['retained_admission_snapshot']) == work
    here = ROOT/release['working_directory']
    origin = here/'model-identity-theorems'
    failure_ref = exact(origin/'failure.json',args.failure_sha256)
    terminal_ref = exact(origin/'terminal.json',args.terminal_sha256)
    failure,terminal = map(load,(failure_ref,terminal_ref))
    assert failure['phase'] == 'preservation_after_call' and failure['public_call_started']
    assert failure['error'] == 'KeyError' and failure['detail'] == "'current_source_preimages'"
    assert "KeyError: 'current_source_preimages'" in failure['traceback']
    assert "'source_preimages': release['current_source_preimages']" in failure['traceback']
    assert failure['preservation_error'] is None and failure['new_native_calls'] == 0
    assert 'current_source_preimages' not in release and release['source_preimages']
    assert 0 < failure['seconds'] <= terminal['elapsed_seconds'] < LIMITS['total_seconds']
    assert 0 < failure['peak_rss_bytes'] <= LIMITS['memory_bytes']
    returned = exact(work/('native-'+release['theorem_public_tag'])/'formal-check.json',RESULT_SHA)
    assert failure['actual_public_return_before_failure'] == failure['retained_unaccepted_attempt'] == returned
    assert terminal['observed_exit_code'] == 1 and terminal['child_joined'] and not terminal['deadline_expired']
    assert terminal['failure'] == failure_ref and terminal['result'] is None
    assert terminal['subsequent_process_group_lookup'] == {'exit':0,'members':[],'stderr':''}
    assert terminal['total_bound_seconds'] == LIMITS['total_seconds'] and terminal['diagnostics_within_bound']
    assert terminal['diagnostic_bytes'] == len(read(terminal['stdout'])) + len(read(terminal['stderr']))
    assert terminal['diagnostic_bytes'] <= LIMITS['diagnostic_bytes'] and not read(terminal['stderr'])
    launch,operation = load(terminal['launch']),load(failure['packet'])
    assert operation['entry_point'] == 'formal_check.publish_check' and operation['release'] == release_ref
    assert operation['preimages'] == release['source_preimages'] and operation['limits'] == launch['limits'] == LIMITS
    assert launch['driver'] == operation['driver'] and launch['child_pid'] == launch['process_group']
    assert launch['child_pid'] == terminal['child_pid'] == failure['writer_pid']
    assert launch['supervisor_pid'] == terminal['supervisor_pid']
    driver = ast.parse(read(operation['driver']).decode())
    worker, = [n for n in driver.body if isinstance(n,ast.FunctionDef) and n.name == 'worker']
    producer, = [n for n in ast.walk(worker) if isinstance(n,ast.Call)
                 and ast.unparse(n.func)=='formal_check.publish_check']
    assert {'binding','payload','tag'} == {keyword.arg for keyword in producer.keywords}
    assert 'returned = formal_check.publish_check(binding=binding, payload=data, tag=tag)' in read(operation['driver']).decode()
    assert all(reference(item,release['read_grants']).is_file() for item in release['source_preimages'])
    assert not (here/'model-inductive-statement').exists() and not (here/'parameter-bundle-inductive-statement').exists()
    created = records.leaf(returned,'formal_check')
    assert created == load(operation['input'])
    for key in ('target','target_approval','input_closure'):
        assert created[key] == release[key]
    assert created['exports'] == release['theorem_exports'] and len(created['exports']) == 9
    assert created['scientific_review'] == [release['scientific_review']]
    assert created['nonvacuity_review'] == [release['nonvacuity_review']]
    assert created['admission'] == operation['current_owner']
    assert created['admission']['binding'] == binding and created['admission']['admission']['sha256'] == TASK_SHA
    owner = records.owner(created['admission'],writer_paths=[returned['path']])
    assert owner['function'] == 'implementer' and owner['native_id'] == NATIVE
    target = records.target(release['target'])
    names = [records.leaf(leaf,'declaration_export')['declaration'] for leaf in created['exports']]
    assert names == [row['declaration'] for row in target['declarations']]
    assert len(names) == len(set(names)) == 9
    for key in ('target_match','axiom_audit','kernel_recheck'):
        assert created[key]['state'] == 'passed' and created[key]['applicability'] == 'current'
        assert created[key]['evidence'] == [release['gate_leaves'][key]]
    ps = subprocess.run(['/bin/ps','-p',f'{launch["child_pid"]},{launch["supervisor_pid"]}','-o','pid=,ppid=,stat=,comm='],
                        capture_output=True,text=True,timeout=10)
    assert ps.returncode == 1 and not ps.stdout and not ps.stderr
    actual = None
    for row,digest in log_rows(THREAD):
        p = row.get('payload',{})
        i = p.get('item',{})
        if p.get('type') == 'item_completed' and i.get('process_id') == args.native_session:
            assert i['type'] == 'CommandExecution' and i['exit_code'] == 1
            assert p['turn_id'] == '01a1ceea-92f1-7623-81d1-3d384f682930'
            actual = {'id':i['id'],'session':i['process_id'],'exit':i['exit_code'],'sha256':digest,'at':row['timestamp']}
    assert actual
    assert ref(TASK) == live
    inspection = keep(f'{FOLDER}/foundations-originating-model-identity-public-return-reconciled-r{REVISION}.json',encoded({
        'status':'installed_nine_theorem_public_call_returned_local_result_writer_failed','at':datetime.now(timezone.utc).isoformat(),
        'task':live,'binding':binding,'release':release_ref,'installed_proof_return':returned,'original_payload':operation['input'],
        'original_launch':terminal['launch'],'original_worker_driver':operation['driver'],'local_writer_failure':failure_ref,
        'actual_process_terminal':terminal_ref,'actual_native_terminal':actual,
        'observed_pids_absent':[launch['child_pid'],launch['supervisor_pid']],
        'theorem_count':len(names),'theorem_names':names,'source_preimages':release['source_preimages'],
        'public_call_returned':True,'new_Lean_operations':0,'physical_correspondence_open':release['physical_duty_open'],
        'seconds':failure['seconds'],'peak_rss_bytes':failure['peak_rss_bytes'],'limits':LIMITS,
    }))
    correction = keep(f'releases/FOUNDATIONS/{ORIGIN}/model-identity-two-statements-r{REVISION}.json',encoded({
        'status':'released_only_remaining_two_original_ModelIdentity_statement_calls','at':datetime.now(timezone.utc).isoformat(),
        'task':live,'revision':REVISION,'binding':binding,'original_release':release_ref,
        'manager_verified_installed_theorem_return':inspection,'theorem_public_return':returned,
        'prior_actual_stopped_writer_failure':failure_ref,'prior_actual_stopped_process_terminal':terminal_ref,
        'statement_locator_refs':release['statement_locator_refs'],'source_preimages':release['source_preimages'],
        'python_limits':LIMITS,'native_limits':release['native_limits'],'adapter':release['adapter'],
        'new_output_directory':str((work/f'model-identity-public-r{REVISION}-statements').relative_to(ROOT)),
        'retained_existing_assignment_context':True,
        'operations':[{'public_entry':'formal_check.validate_statement','count':2}],
        'work_scope':release['work_scope'],'writes':release['writes'],'read_grants':release['read_grants'],
        'new_theorem_public_calls':0,'new_native_calls':0,'physical_correspondence_open':release['physical_duty_open'],
        'stop':'Use the exact approved independent types and proof environment. Store each actual returned statement as proof unverified, preserve the original genuine nine-theorem result and writer failure, finish final collaboration, and stop.',
    }))
    print(json.dumps({'theorem_return':returned,'inspection':inspection,'two_statement_release':correction}),flush=True)


if __name__ == '__main__':
    main()
