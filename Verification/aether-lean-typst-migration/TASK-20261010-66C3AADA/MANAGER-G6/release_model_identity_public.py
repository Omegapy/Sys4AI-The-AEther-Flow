"""Check stopped current admission and release the three exact ModelIdentity public calls."""

from datetime import datetime,timezone
import argparse
import json
import subprocess

import formal_check as formal
from inspect_foundations_public_proof import log_rows
from prepare_model_identity_public import FOLDER, LIMITS, NATIVE, OPERATIONS, ORIGIN, THREAD, load
from source_records import admitted_scope,reference,retained_scope,task_record
from task_operations import MANAGER,ROOT,TASK,encoded,keep,read,ref,state


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('preparation_revision',type=int)
    parser.add_argument('admission_sha256')
    parser.add_argument('terminal_sha256')
    parser.add_argument('terminal_session')
    args = parser.parse_args()
    r = args.preparation_revision
    prep = load(ref(MANAGER/FOLDER/f'foundations-originating-model-identity-public-prepared-r{r}.json'))
    contract, packet = map(load,(prep['contract'],prep['packet']))
    task_ref, task = ref(TASK), state()
    assert task['revision'] == r+2
    a = task['orchestration']['assignments'][ORIGIN]
    assert a['state'] == 'active' and a['native_id'] == NATIVE and a['fit'] == prep['fit']
    assert a['context'] == prep['context'] and a['role_reads']
    work = ROOT/contract['work']
    base = work/f'admission-r{r+2}-model-identity-public'
    admission = ref(base/'admission-ready.json')
    terminal_ref = ref(base/'admission-writer-terminal.json')
    assert admission['sha256'] == args.admission_sha256 and terminal_ref['sha256'] == args.terminal_sha256
    report, terminal = map(load,(admission,terminal_ref))
    assert report['task'] == task_ref and report['revision'] == r+2
    assert report['binding'] == {'task_path':task_ref['path'],'assignment':ORIGIN,'actor':NATIVE,
                                 'execution':task['orchestration']['execution_id'],'generation':6}
    assert report['contract'] == prep['contract'] and report['ordered_context'] == prep['context']
    assert report['role_reads'] == a['role_reads'] and report['substantive_operations_started'] == 0
    assert report['native_thread'] == THREAD
    retained = report['exact_retained_admission']
    assert read(retained) == read(task_ref)
    binding = report['binding']
    assert admitted_scope(binding) == retained_scope(binding,retained) == work
    assert task_record(binding,retained) == task
    assert report['known_operative_reference_count'] == packet['known_operative_reference_count'] == 311
    assert report['inductive_type_leaves'] == packet['two_exact_inductive_type_leaves']
    assert report['review_leaves'] == {k:packet[k] for k in ('scientific_review','nonvacuity_review')}
    assert report['python_limits'] == packet['python_limits'] == LIMITS
    assert report['native_limits'] == packet['native_limits']
    assert report['python_limits']['raw_line_bytes'] == formal.RAW_LINE_BYTES
    assert (report['native_limits']['observed_rss_bytes'],report['native_limits']['total_seconds']) == (8589934592,300)
    environment = formal._leaf(packet['environment'],'environment')
    assert report['native_profile'] == packet['native_profile'] == environment['profile']
    assert report['native_boundary'] == environment['qualification']
    assert report['native_import_qualification'] == environment['import_qualification']
    reads = contract['reads']
    for item in [*report['inductive_type_leaves'],*report['review_leaves'].values(),
                 packet['owner_selected_retained_predecessor'],*packet['source_preimages']]:
        reference(item,reads)
    assert terminal['exit'] == 0 and terminal['reaped'] and not terminal['process_group_remaining']
    assert terminal['pid'] == terminal['pgid'] == report['writer_pid']
    actual = None
    ready = load(ref(MANAGER/FOLDER/f'foundations-originating-model-identity-public-ready-r{r+1}.json'))
    for row,digest in log_rows(THREAD):
        p = row.get('payload',{})
        i = p.get('item',{})
        if p.get('type') == 'item_completed' and i.get('process_id') == args.terminal_session:
            assert i['exit_code'] == 0 and i['type'] == 'CommandExecution'
            assert p['turn_id'] == ready['actual_native_ready']['turn_id']
            actual = {'id':i['id'],'exit_code':0,'session':i['process_id'],'sha256':digest}
    assert actual
    ps = subprocess.run(['/bin/ps','-p',str(terminal['pid']),'-o','pid=,ppid=,stat=,comm='],
                        capture_output=True,text=True,timeout=10)
    assert ps.returncode == 1 and not ps.stdout and not ps.stderr
    for checkpoint in ('before_start','before_shared_interface'):
        assert set(report['collaboration'][checkpoint]) == {'unread','eligible'}
        for row in report['collaboration'][checkpoint].values():
            receipt = load(row)
            assert receipt['exit'] == 0 and not receipt['stderr']
            out = json.loads(receipt['stdout'])
            assert out['total'] == out['remaining'] == 0 and not out['items']
    health = load(report['collaboration_health'])
    assert health['exit'] == 0 and json.loads(health['stdout'])['enabled']
    board_basis = load(ref(MANAGER/FOLDER/'foundations-paired-manager-board-and-preimages-r1772.json'))
    history = board_basis['only_existing_nonmaterial_notice']
    manager_board = {}
    for view,row in board_basis['actual_board']['reviewer'].items():
        argv = row['argv']
        run = subprocess.run(argv,cwd=ROOT,capture_output=True,text=True,timeout=25)
        assert run.returncode == 0 and not run.stderr
        out = json.loads(run.stdout)
        assert out['remaining'] == 0 and out['total'] == 1
        item, = out['items']
        assert item['source'] == history and not item['message']['material']
        manager_board[view] = {'argv':argv,'actual_exit':run.returncode,'actual_output':out}
    assert ref(TASK) == task_ref
    folder = f'releases/FOUNDATIONS/{ORIGIN}'
    manager = keep(f'{folder}/model-identity-public-manager-admission-r{r+2}.json',encoded({
        'status':'passed_exact_same_native_ModelIdentity_public_admission','at':datetime.now(timezone.utc).isoformat(),
        'task':task_ref,'contract':prep['contract'],'worker_admission':admission,'worker_admission_terminal':terminal_ref,
        'retained_current_admission':retained,'actual_native_terminal':actual,'observed_admission_writer_absent':terminal['pid'],
        'installed_provider_current_and_retained_equal':True,'collaboration':manager_board,'material_threads':[],
        'current_native_profile':environment['profile'],'python_limits':LIMITS,
        'operative_reference_count':packet['known_operative_reference_count'],'native_or_public_operations_started':0,
    }))
    release = keep(f'{folder}/model-identity-public-r{r+2}.json',encoded({
        'status':'released_exact_originating_ModelIdentity_public_operations','at':datetime.now(timezone.utc).isoformat(),
        'task':task_ref,'revision':r+2,'binding':binding,'contract':prep['contract'],'packet':prep['packet'],
        'baseline':contract['baseline'],'policy':contract['policy'],'acceptance':contract['acceptance'],
        'actual_admission':admission,'manager_admission':manager,'retained_admission_snapshot':retained,
        'admission_terminal':terminal_ref,'read_grants':reads,'writes':contract['writes'],'work_scope':contract['work'],
        'working_directory':f'{contract["work"]}/model-identity-public-r{r+2}',
        'theorem_public_tag':f'foundations-g6-r{r+2}-model-identity-public',
        'target_adoption':packet['adoption'],'typed_candidate':packet['typed_candidate'],
        'input_closure':packet['input_closure'],'target':packet['target'],'target_approval':packet['target_approval'],
        'source_model':packet['source_model'],'environment':packet['environment'],'gate_leaves':packet['gate_leaves'],
        'theorem_exports':packet['theorem_exports'],'statement_locator_refs':packet['statement_locator_refs'],
        'scientific_review':packet['scientific_review'],'nonvacuity_review':packet['nonvacuity_review'],
        'independent_review':packet['independent_review'],'source_preimages':packet['source_preimages'],'adapter':packet['adapter'],
        'native_profile':packet['native_profile'],'native_limits':packet['native_limits'],'python_limits':LIMITS,
        'operations':OPERATIONS,'new_native_calls':0,'physical_duty_open':packet['physical_duty_open'],
        'stopping_condition':'Stop after the three exact public operations and final collaboration checkpoints, or at the first actual bounded refusal. Preserve all actual receipts and prior bytes.',
    }))
    print(json.dumps({'release':release,'manager_admission':manager}),flush=True)


if __name__ == '__main__':
    main()
