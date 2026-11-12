"""Verify both installed admissions before separate same-head substantive releases."""

from concurrent.futures import ThreadPoolExecutor
from datetime import datetime,timezone
import argparse
import json
import subprocess
import sys

from inspect_foundations_public_proof import log_rows
from prepare_model_identity_public import FOLDER,LIMITS,exact,load
from record_ordered_projector_review_and_decomposition_context import ACTORS
from source_records import admitted_scope,reference,retained_scope,task_record
from task_operations import MANAGER,ROOT,TASK,encoded,keep,read,ref,state


def manager_board(binding,policy,subtask,prior_notice):
    base = [str(ROOT/'.venv/bin/python'),'-B','.agents/skills/collaborate/scripts/collaborate.py','--project-root',str(ROOT),
            '--task-path',binding['task_path'],'--assignment','MANAGER-G6','--actor','/root/migration_manager_g6',
            '--execution',binding['execution'],'--generation',str(binding['generation']),
            '--policy-path',policy['path'],'--policy-sha256',policy['sha256'],
            'digest','--subtask',subtask,'--items','20','--offset','0']
    def call(view):
        argv = base+(['--unread'] if view=='unread' else [])
        result = subprocess.run(argv,cwd=ROOT,capture_output=True,text=True,timeout=25)
        assert result.returncode==0 and not result.stderr
        output = json.loads(result.stdout)
        assert output['remaining']==0
        if prior_notice:
            row, = output['items']
            assert row['source']==prior_notice and not row['message']['material']
        else:
            assert output['total']==0 and not output['items']
        return view,{'argv':argv,'actual_exit':result.returncode,'actual_output':output}
    with ThreadPoolExecutor(max_workers=2) as pool:
        return dict(pool.map(call,('unread','eligible')))


def check(r,live,task,task_ref,lane,spec):
    _,prefix = ACTORS[lane]
    prep_ref = ref(MANAGER/FOLDER/f'{prefix}-r{r}.json')
    prep = load(prep_ref)
    contract,packet = map(load,(prep['contract'],prep['packet']))
    actor = task['orchestration']['assignments'][contract['assignment_id']]
    assert actor['state']=='active' and actor['role_reads'] and actor['context']==prep['context']
    assert actor['fit']==contract['fit'] and actor['native_id']==contract['expected_native_id']
    ready = load(ref(MANAGER/FOLDER/f'ordered-projector-review-and-decomposition-{lane}-ready-r{r+2}.json'))
    report_ref = exact(spec['admission_path'],spec['admission_sha256'])
    terminal_ref = exact(spec['terminal_path'],spec['terminal_sha256'])
    report,terminal = map(load,(report_ref,terminal_ref))
    work = ROOT/contract['work']
    assert (ROOT/report_ref['path']).is_relative_to(work) and (ROOT/terminal_ref['path']).is_relative_to(work)
    assert report['task']==task_ref and report['revision']==live and report['contract']==prep['contract']
    assert report['ordered_context']==prep['context'] and report['role_reads']==actor['role_reads']
    assert report['native_thread']==contract['expected_thread_id'] and report['substantive_operations_started']==0
    binding = report['binding']
    assert binding == {'task_path':task_ref['path'],'assignment':actor['assignment_id'],'actor':actor['native_id'],
                       'execution':task['orchestration']['execution_id'],'generation':6}
    retained = report['exact_retained_admission']
    assert read(retained)==read(task_ref)
    assert admitted_scope(binding)==retained_scope(binding,retained)==work and task_record(binding,retained)==task
    assert report['known_operative_reference_count']==packet['operative_reference_count' if lane=='reviewer' else 'operative_ref_count']
    if lane=='reviewer':
        for key in ('target','source_model','theorem_exports','witness_replay'):
            assert report[key]==packet[key],key
    else:
        for key in ('exact_current_ordered_imports','current_retained_witness_compile','current_retained_witness_replay'):
            assert report[key]==packet[key],key
        protected = contract['protected_prior_trusted_refs']
        assert report['protected_prior_ref_count']==len(protected)==118
        for item in protected:
            reference(item,contract['read_grants'])
        assert report['native_limits']==packet['native_limits']
        assert (packet['native_limits']['observed_rss_bytes'],packet['native_limits']['total_seconds'])==(8589934592,300)
    assert terminal['exit']==0 and terminal['reaped'] and not terminal['process_group_remaining']
    assert terminal['pid']==terminal['pgid']==report['writer_pid']
    stopped = subprocess.run(['/bin/ps','-p',str(terminal['pid']),'-o','pid=,ppid=,stat=,comm='],
                             capture_output=True,text=True,timeout=10)
    assert stopped.returncode==1 and not stopped.stdout and not stopped.stderr
    actual = None
    for row,digest in log_rows(contract['expected_thread_id']):
        p=row.get('payload',{})
        i=p.get('item',{})
        if p.get('type')=='item_completed' and i.get('process_id')==str(spec['session']):
            assert i['type']=='CommandExecution' and i['exit_code']==0
            assert p['turn_id']==ready['actual_native_ready']['turn_id']
            actual={'id':i['id'],'session':i['process_id'],'exit':0,'sha256':digest}
    assert actual
    for checkpoint in ('before_start','before_shared_interface'):
        views = report['collaboration'][checkpoint]
        assert set(views)=={'unread','eligible'}
        for item in views.values():
            observed = load(item)
            assert observed['exit']==0 and not observed['stderr']
            output = json.loads(observed['stdout'])
            assert output['total']==output['remaining']==0 and not output['items']
    health = load(report['collaboration_health'])
    assert health['exit']==0 and json.loads(health['stdout'])['enabled']
    prior_notice = None
    if lane=='reviewer':
        prior = load(ref(MANAGER/FOLDER/'foundations-paired-manager-board-and-preimages-r1772.json'))
        prior_notice=prior['only_existing_nonmaterial_notice']
    current_board=manager_board(binding,contract['policy'],contract['subtask_id'],prior_notice)
    return prep,contract,packet,report,report_ref,terminal_ref,actual,current_board


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('prepared_revision',type=int)
    args=parser.parse_args()
    r,live=args.prepared_revision,args.prepared_revision+4
    task_ref,task=ref(TASK),state()
    assert task['revision']==live and task['status']=='open'
    incoming=json.load(sys.stdin)
    assert set(incoming)==set(ACTORS)
    observations={}
    with ThreadPoolExecutor(max_workers=2) as pool:
        futures={lane:pool.submit(check,r,live,task,task_ref,lane,incoming[lane]) for lane in ACTORS}
        for lane,future in futures.items():
            observations[lane]=future.result()
    assert ref(TASK)==task_ref
    combined=keep(f'{FOLDER}/ordered-projector-review-and-decomposition-current-admission-r{live}.json',encoded({
        'status':'both_exact_current_and_retained_native_admissions_passed','at':datetime.now(timezone.utc).isoformat(),
        'task':task_ref,'revision':live,
        'actual':{lane:{'contract':prep['contract'],'worker_admission':admission,'terminal':terminal,'native_session':session,
                        'manager_collaboration':board,'retained_admission':report['exact_retained_admission']}
                  for lane,(prep,contract,packet,report,admission,terminal,session,board) in observations.items()},
        'substantive_operations_started':0,'protected_refs_within_decomposition_write_root_count':118,
        'material_threads':[],
    }))
    releases={}
    for lane,(prep,contract,packet,report,admission,terminal,session,board) in observations.items():
        root=ROOT/contract['release_directory']
        assert root.is_relative_to(MANAGER)
        directory=root.relative_to(MANAGER).as_posix()
        if lane=='reviewer':
            name=f'ordered-projector-review-r{live}'
            phase_path=f'{contract["work"]}/round6/{name}'
            fields={'target':packet['target'],'source_model':packet['source_model'],'theorem_exports':packet['theorem_exports'],
                    'witness_replay':packet['witness_replay'],'current_candidate':packet['current_candidate'],
                    'exact_operative_seeds':packet['operative_seeds'],'required_review':packet['review_requirements']}
        else:
            name=f'decomposition-target-r{live}'
            phase_path=f'{contract["work"]}/{name}'
            comparison=exact(root/f'decomposition-retained-comparison-r{live}.json',
                             '515ac9e80cefbf98fce14b3052d7bf49721b3fd6f64dfe66473ad0975b1d070a')
            compared=load(comparison)
            assert compared['task']==task_ref and compared['source_preflight']==packet['original_decomposition_preflight']
            assert compared['carrier']['query_count']==133 and compared['witness']['query_count']==3
            reference(comparison,contract['read_grants'])
            fields={'exact_current_ordered_imports':packet['exact_current_ordered_imports'],
                    'protected_prior_trusted_refs':contract['protected_prior_trusted_refs'],
                    'retained_comparison':comparison,
                    'native_limits':packet['native_limits'],'profile':packet['profile'],'qualification':packet['qualification'],
                    'native_tag_prefix':f'foundations-g6-r{live}-decomposition-target-',
                    'scope':packet['scope'],'stopping_condition':packet['stopping_condition']}
        releases[lane]=keep(f'{directory}/{name}.json',encoded({
            'status':f'released_exact_current_{lane}','at':datetime.now(timezone.utc).isoformat(),
            'task':task_ref,'revision':live,'binding':report['binding'],'contract':prep['contract'],'packet':prep['packet'],
            'baseline':contract['baseline'],'policy':contract['policy'],'actual_admission':admission,'actual_admission_terminal':terminal,
            'retained_admission':report['exact_retained_admission'],'manager_common_admission':combined,
            'read_grants':contract['read_grants'],'writes':contract['writes'],'work_scope':contract['work'],
            'new_work_directory':phase_path,'python_limits':LIMITS,**fields,
            'parallel_boundary':'Both releases depend on this exact Task head. Use new output names and preserve all selected earlier evidence. No Task, Plan or canonical science write.',
        }))
    print(json.dumps({'common_admission':combined,'releases':releases}),flush=True)


if __name__=='__main__':
    main()
