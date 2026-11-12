"""Validate the exact originating ordered Projector admission before releasing native work."""

from datetime import datetime,timezone
import argparse
import json
import subprocess

import formal_check as formal
from inspect_foundations_public_proof import log_rows
from prepare_model_identity_public import FOLDER,LIMITS,NATIVE,ORIGIN,THREAD,exact,load
from source_records import admitted_scope,reference,retained_scope,task_record
from task_operations import MANAGER,ROOT,TASK,encoded,keep,read,ref,state


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('prepared_revision',type=int)
    parser.add_argument('admission_sha256')
    parser.add_argument('terminal_sha256')
    parser.add_argument('native_session')
    parser.add_argument('--admission-directory')
    args = parser.parse_args()
    r,live = args.prepared_revision,args.prepared_revision+2
    prep = load(ref(MANAGER/FOLDER/f'foundations-originating-ordered-projector-prepared-r{r}.json'))
    contract,packet = map(load,(prep['contract'],prep['packet']))
    ready = load(ref(MANAGER/FOLDER/f'foundations-originating-ordered-projector-ready-r{r+1}.json'))
    task_ref,task = ref(TASK),state()
    assert task['revision'] == live and task['status'] == 'open'
    actor = task['orchestration']['assignments'][ORIGIN]
    assert actor['state'] == 'active' and actor['native_id'] == NATIVE and actor['fit'] == contract['fit']
    assert actor['context'] == prep['context'] and actor['role_reads']
    work = ROOT/contract['work']
    original_directory = f'admission-r{live}-ordered-projector'
    name = args.admission_directory or original_directory
    assert name in {original_directory,f'{original_directory}/attempt2'}
    directory = work/name
    admission = exact(directory/'admission-ready.json',args.admission_sha256)
    terminal_ref = exact(directory/'admission-writer-terminal.json',args.terminal_sha256)
    report,terminal = map(load,(admission,terminal_ref))
    assert report['task'] == task_ref and report['revision'] == live
    assert report['contract'] == prep['contract'] and report['ordered_context'] == prep['context']
    assert report['role_reads'] == actor['role_reads'] and report['substantive_operations_started'] == 0
    assert report['native_thread'] == THREAD
    binding = report['binding']
    assert binding == {'task_path':task_ref['path'],'assignment':ORIGIN,'actor':NATIVE,
                       'execution':task['orchestration']['execution_id'],'generation':6}
    retained = report['exact_retained_admission']
    assert read(retained) == read(task_ref)
    assert admitted_scope(binding) == retained_scope(binding,retained) == work
    assert task_record(binding,retained) == task
    assert report['known_operative_reference_count'] == prep['exact_known_operative_count'] == 244
    for key in ('target','target_approval','environment','candidate_imports','ordered_query','source_preimages',
                'native_profile','native_boundary','native_import_qualification','native_limits','python_limits'):
        assert report[key] == packet[key],key
    assert report['python_limits'] == LIMITS and report['native_limits']['observed_rss_bytes'] == LIMITS['memory_bytes']
    assert report['native_limits']['total_seconds'] == LIMITS['total_seconds']
    env = formal._leaf(packet['environment'],'environment')
    assert env['additional_imports'] == packet['candidate_imports'] and len(packet['candidate_imports']) == 1
    assert env['profile'] == packet['native_profile'] and env['qualification'] == packet['native_boundary']
    assert env['import_qualification'] == packet['native_import_qualification']
    for item in [packet['target'],packet['target_approval'],packet['exact_historical_origin_query'],
                 packet['owner_selected_retained_predecessor'],*packet['source_preimages'],*packet['candidate_imports']]:
        reference(item,contract['reads'])
    assert terminal['exit'] == 0 and terminal['reaped'] and not terminal['process_group_remaining']
    assert terminal['pid'] == terminal['pgid'] == report['writer_pid']
    actual = None
    for row,digest in log_rows(THREAD):
        p = row.get('payload',{})
        i = p.get('item',{})
        if p.get('type') == 'item_completed' and i.get('process_id') == args.native_session:
            assert p['turn_id'] == ready['actual_native_ready']['turn_id']
            assert i['type'] == 'CommandExecution' and i['exit_code'] == 0
            actual = {'id':i['id'],'exit':i['exit_code'],'session':i['process_id'],'sha256':digest}
    assert actual
    ps = subprocess.run(['/bin/ps','-p',str(terminal['pid']),'-o','pid=,ppid=,stat=,comm='],
                        capture_output=True,text=True,timeout=10)
    assert ps.returncode == 1 and not ps.stdout and not ps.stderr
    for label in ('before_start','before_shared_interface'):
        assert set(report['collaboration'][label]) == {'unread','eligible'}
        for row in report['collaboration'][label].values():
            checkpoint = load(row)
            assert checkpoint['exit'] == 0 and not checkpoint['stderr']
            observed = json.loads(checkpoint['stdout'])
            assert observed['total'] == observed['remaining'] == 0 and not observed['items']
    health = load(report['collaboration_health'])
    assert health['exit'] == 0 and json.loads(health['stdout'])['enabled']
    previous = load(ref(MANAGER/FOLDER/'foundations-paired-manager-board-and-preimages-r1772.json'))
    board = {}
    for name,value in previous['actual_board']['reviewer'].items():
        argv = value['argv']
        check = subprocess.run(argv,cwd=ROOT,capture_output=True,text=True,timeout=25)
        assert check.returncode == 0 and not check.stderr
        out = json.loads(check.stdout)
        item, = out['items']
        assert out['total'] == 1 and out['remaining'] == 0
        assert item['source'] == previous['only_existing_nonmaterial_notice'] and not item['message']['material']
        board[name] = {'argv':argv,'actual_exit':check.returncode,'actual_output':out}
    assert ref(TASK) == task_ref
    folder = f'releases/FOUNDATIONS/{ORIGIN}'
    local_refusal = None
    if name != original_directory:
        local_refusal = exact(work/original_directory/'admission-writer-terminal.json',
                              '780f07fde68f9148fea3666e76c324e40e4330e9ab75bc50b90e7ed29bf70bb3')
        refused = load(local_refusal)
        assert refused['exit'] == 1 and refused['reaped'] and not refused['process_group_remaining']
        assert "adoption['selected_theorem_names'] == packet['ordered_query']" in refused['stderr']
    checked = keep(f'{folder}/ordered-projector-manager-admission-r{live}.json',encoded({
        'status':'passed_exact_originating_ordered_Projector_admission','at':datetime.now(timezone.utc).isoformat(),
        'task':task_ref,'contract':prep['contract'],'actual_admission':admission,'actual_admission_terminal':terminal_ref,
        'retained_admission':retained,'actual_native_admission_session':actual,'admission_writer_pid_absent':terminal['pid'],
        'collaboration':board,'known_operative_reference_count':report['known_operative_reference_count'],
        'installed_current_and_retained_equal':True,'native_or_public_operations_started':0,
        'prior_local_admission_driver_refusal':local_refusal,
    }))
    release = keep(f'{folder}/ordered-projector-current-r{live}.json',encoded({
        **packet,'status':'released_exact_originating_ordered_Projector_candidate','at':datetime.now(timezone.utc).isoformat(),
        'task':task_ref,'revision':live,'binding':binding,'contract':prep['contract'],'packet':prep['packet'],
        'baseline':contract['baseline'],'policy':contract['policy'],'acceptance':contract['acceptance'],
        'actual_admission':admission,'manager_admission':checked,'retained_admission':retained,
        'read_grants':contract['reads'],'writes':contract['writes'],'work_scope':contract['work'],
        'new_work_directory':f'{contract["work"]}/ordered-projector-current-r{live}',
        'native_output_tag_prefix':f'foundations-g6-r{live}-ordered-projector-origin-',
        'stopping_condition':'Stop after the exact two typed theorem leaves and final collaboration/process verification, or the first actual bounded refusal.',
        'public_proof_calls':0,'canonical_source_edits':0,
    }))
    print(json.dumps({'release':release,'manager_admission':checked}),flush=True)


if __name__ == '__main__':
    main()
