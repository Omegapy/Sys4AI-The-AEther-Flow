from datetime import datetime,timezone
import json
import subprocess

from inspect_foundations_public_proof import log_rows
from source_records import admitted_scope,retained_scope,task_record,reference
from task_operations import MANAGER,ROOT,TASK,encoded,keep,read,ref,state

def load(item):return json.loads(read(item))
f='native-proof-memory-r1697'
task_ref=ref(TASK)
task=state()
assert task['revision']==1772 and task_ref['sha256']=='73d025b66a054ba184cfaf82d972e6d74b3cf9ab7db066ebd7f971bb76be0ddc'
prep=load(ref(MANAGER/f/'foundations-projector-current-prepared-r1768.json'))
contract=load(prep['contract'])
packet=load(prep['packet'])
assignment=task['orchestration']['assignments'][contract['assignment_id']]
assert assignment['state']=='active' and assignment['context']==prep['context'] and assignment['fit']==contract['fit']
work=ROOT/contract['work']
here=work/'ordered-projector-r1772/admission'
ready_ref=ref(here/'admission-ready.json')
stopped_ref=ref(here/'admission-stopped.json')
assert ready_ref['sha256']=='29646be4b2b7968becd40991db50b8b83b56b3f8f598b40c5d7c965496b05420'
assert stopped_ref['sha256']=='64d197ee5268e30cf9eb9a3cf1ca0f68ff9de9aa63675c8dfdbe285524787aad'
ready,stopped=map(load,(ready_ref,stopped_ref))
assert ready['task']==task_ref and ready['revision']==1772 and ready['contract']==prep['contract']
assert ready['context']==prep['context'] and ready['compiler_calls']==ready['proof_calls']==ready['candidate_body_reads']==0
assert ready['actual_native']['thread_id']==contract['expected_thread_id']
assert (ready['actual_native']['model'],ready['actual_native']['effort'])==('gpt-6.1-sol','max')
assert stopped['admission']==ready_ref and stopped['ps']=={'exit_code':1,'rows':[]}
assert stopped['native_compiler_jobs_started']==0
assert stopped['actual_admission_command']=={'session':79807,'terminal_chunk':'567b46','exit_code':0,'pid':1938}
assert ready['retained_task']['sha256']==task_ref['sha256'] and read(ready['retained_task'])==read(task_ref)
binding=ready['binding']
assert admitted_scope(binding)==retained_scope(binding,ready['retained_task'])==work
assert task_record(binding,ready['retained_task'])==task
assert len(ready['boundary_checks'])==8 and len(ready['import_runs'])==4 and ready['ordered_query_count']==6667
assert ready['prior_ModelIdentity_preserved']==contract['old_model_trusted_refs_to_preserve'] and len(ready['prior_ModelIdentity_preserved'])==56
for key,item in ready['frozen_Projector_inputs'].items():
 assert item==packet[key],key
 reference(item)
assert ready['native_profile']==packet['native_profile'] and ready['boundary']==packet['boundary']
assert ready['import_qualification']==packet['import_qualification']
assert (ready['numeric_native_limits']['observed_rss_bytes'],ready['numeric_native_limits']['total_seconds'])==(8589934592,300)
pids={ready['pid']}
for name,row in ready['collaboration'].items():
 command=load(row['terminal'])
 output=load(row['output'])
 assert command['exit_code']==0 and command['waited'] and command['output']==row['output']
 pids.add(command['pid'])
 if name=='health':assert output['enabled'] and output['owner_profile']=='current'
 else:assert output['remaining']==output['total']==row['total']==0
assert pids=={1938,*stopped['reaped_collaboration_pids']}
ps=subprocess.run(['/bin/ps','-p',','.join(map(str,sorted(pids))),'-o','pid=,ppid=,stat=,comm='],capture_output=True,text=True)
assert ps.returncode==1 and not ps.stdout and not ps.stderr
actual={}
for row,sha in log_rows(contract['expected_thread_id']):
 p=row.get('payload',{});item=p.get('item',{})
 if p.get('type')=='item_completed' and item.get('id') in {'exec-f19f6fd6-2fa0-4e49-bb3b-3936c367860a','exec-36f4888c-0060-485a-a75e-3c6980a9fc5a'}:
  assert item['exit_code']==0
  actual[item['id']]={'sha256':sha,'actual_session':item['process_id'],'actual_exit':item['exit_code']}
assert len(actual)==2 and actual['exec-f19f6fd6-2fa0-4e49-bb3b-3936c367860a']['actual_session']=='79807'
board=ref(MANAGER/f/'foundations-paired-manager-board-and-preimages-r1772.json')
assert board['sha256']=='5e3957f5d45283a4d7295328fa8df9392dd07902a2cff5f7f1e5b783222cd1b3'
assert load(board)['task']==task_ref
assert ref(TASK)==task_ref
out='releases/FOUNDATIONS-INTEGRATION-TARGETS/G6-FOUNDATIONS-INTEGRATION-TARGETS'
evidence=keep(f'{out}/ordered-projector-manager-admission-r1772.json',encoded({
 'status':'passed_exact_current_independent_ordered_Projector_admission','at':datetime.now(timezone.utc).isoformat(),
 'task':task_ref,'contract':prep['contract'],'actual_admission':ready_ref,'actual_stopped':stopped_ref,
 'actual_native_tools':actual,'retained_task':ready['retained_task'],'manager_board_and_preimages':board,
 'observed_pids_absent':sorted(pids),'native_limits':ready['numeric_native_limits'],
}))
print(json.dumps(evidence),flush=True)
