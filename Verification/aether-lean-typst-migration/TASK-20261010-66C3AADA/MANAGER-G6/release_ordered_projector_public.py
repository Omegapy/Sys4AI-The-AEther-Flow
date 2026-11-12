"""Authenticate the originating public-only admission and release one two-theorem check."""

from datetime import datetime,timezone
import argparse
import json
import subprocess

from inspect_foundations_public_proof import log_rows
from prepare_model_identity_public import FOLDER,LIMITS,NATIVE,ORIGIN,THREAD,exact,load
from record_model_identity_public import manager_board
from source_records import admitted_scope,reference,retained_scope,task_record
from task_operations import MANAGER,ROOT,TASK,encoded,keep,read,ref,state


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('prepared_revision',type=int)
    parser.add_argument('admission_path')
    parser.add_argument('admission_sha256')
    parser.add_argument('terminal_path')
    parser.add_argument('terminal_sha256')
    parser.add_argument('session')
    parser.add_argument('--paired-import-renewal',action='store_true')
    args=parser.parse_args()
    r=args.prepared_revision
    live=r+(4 if args.paired_import_renewal else 2)
    prep=load(ref(MANAGER/FOLDER/f'foundations-originating-ordered-projector-public-prepared-r{r}.json'))
    contract,packet=map(load,(prep['contract'],prep['packet']))
    task,task_ref=state(),ref(TASK)
    assert task['revision']==live
    owner=task['orchestration']['assignments'][ORIGIN]
    assert owner['state']=='active' and owner['native_id']==NATIVE and owner['fit']==contract['fit']
    assert owner['context']==prep['context'] and owner['role_reads']
    work=ROOT/contract['work']
    admission=exact(args.admission_path,args.admission_sha256)
    terminal=exact(args.terminal_path,args.terminal_sha256)
    assert (ROOT/admission['path']).is_relative_to(work) and (ROOT/terminal['path']).is_relative_to(work)
    report,stop=map(load,(admission,terminal))
    assert report['task']==task_ref and report['revision']==live
    assert report['contract']==prep['contract'] and report['ordered_context']==prep['context']
    assert report['role_reads']==owner['role_reads'] and report['native_thread']==THREAD
    assert report['substantive_operations_started']==0
    binding=report['binding']
    assert binding=={'task_path':task_ref['path'],'assignment':ORIGIN,'actor':NATIVE,
                     'execution':task['orchestration']['execution_id'],'generation':6}
    retained=report['exact_retained_admission']
    assert read(retained)==read(task_ref)
    assert admitted_scope(binding)==retained_scope(binding,retained)==work
    assert task_record(binding,retained)==task
    for key in ('known_operative_reference_count','target','source_model','theorem_exports','python_limits','native_limits'):
        assert report[key]==packet[key],key
    assert report['python_limits']==LIMITS and len(packet['theorem_exports'])==2
    reviews={k:packet[k] for k in ('scientific_review','nonvacuity_review')}
    assert report['review_leaves']==reviews
    for item in [*reviews.values(),packet['owner_selected_retained_predecessor'],*packet['source_preimages']]:
        reference(item,contract['reads'])
    assert stop['exit']==0 and stop['reaped'] and not stop['process_group_remaining']
    assert stop['pid']==stop['pgid']==report['writer_pid']
    ps=subprocess.run(['/bin/ps','-p',str(stop['pid']),'-o','pid=,ppid=,stat=,comm='],
                      capture_output=True,text=True,timeout=10)
    assert ps.returncode==1 and not ps.stdout and not ps.stderr
    ready_name=(f'ordered-projector-public-and-decomposition-public-ready-r{r+2}.json' if args.paired_import_renewal
                else f'foundations-originating-ordered-projector-public-ready-r{r+1}.json')
    ready=load(ref(MANAGER/FOLDER/ready_name))
    actual=None
    for row,digest in log_rows(THREAD):
        p=row.get('payload',{})
        i=p.get('item',{})
        if p.get('type')=='item_completed' and i.get('process_id')==args.session:
            assert i['type']=='CommandExecution' and i['exit_code']==0
            assert p['turn_id']==ready['actual_native_ready']['turn_id']
            actual={'id':i['id'],'session':i['process_id'],'exit':0,'sha256':digest}
    assert actual
    for name in ('before_start','before_shared_interface'):
        assert set(report['collaboration'][name])=={'unread','eligible'}
        for item in report['collaboration'][name].values():
            observed=load(item)
            assert observed['exit']==0 and not observed['stderr']
            out=json.loads(observed['stdout'])
            assert out['total']==out['remaining']==0 and not out['items']
    health=load(report['collaboration_health'])
    assert health['exit']==0 and json.loads(health['stdout'])['enabled']
    directory=f'releases/FOUNDATIONS/{ORIGIN}'
    checked=keep(f'{directory}/ordered-projector-public-manager-admission-r{live}.json',encoded({
        'status':'passed_exact_originating_ordered_Projector_public_admission','at':datetime.now(timezone.utc).isoformat(),
        'task':task_ref,'actual_admission':admission,'admission_terminal':terminal,'actual_native_terminal':actual,
        'retained_current_admission':retained,'manager_collaboration':manager_board(),'material_threads':[],
        'native_or_public_operations_started':0,'bound_theorem_exports':packet['theorem_exports'],'bound_review_leaves':reviews,
    }))
    assert ref(TASK)==task_ref
    release=keep(f'{directory}/ordered-projector-public-r{live}.json',encoded({
        **packet,'status':'released_exact_originating_ordered_Projector_public_check','at':datetime.now(timezone.utc).isoformat(),
        'task':task_ref,'revision':live,'binding':binding,'contract':prep['contract'],'packet':prep['packet'],
        'baseline':contract['baseline'],'policy':contract['policy'],'acceptance':contract['acceptance'],
        'actual_admission':admission,'admission_terminal':terminal,'manager_admission':checked,'retained_admission':retained,
        'read_grants':contract['reads'],'writes':contract['writes'],'work_scope':contract['work'],
        'new_work_directory':f'{contract["work"]}/ordered-projector-public-r{live}',
        'theorem_public_tag':f'foundations-g6-r{live}-ordered-projector-public',
        'stopping_condition':'Run the one installed public theorem check. Persist the genuine returned proof immediately, then complete the current collaboration and process receipts.',
        'canonical_source_writes':0,
    }))
    print(json.dumps({'release':release,'manager_admission':checked}),flush=True)


if __name__=='__main__':
    main()
