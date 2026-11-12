from datetime import datetime,timezone
import json
import subprocess

from inspect_foundations_public_proof import log_rows
from source_records import admitted_scope,retained_scope,task_record
from task_operations import MANAGER,ROOT,TASK,encoded,keep,read,ref,state

def load(r):return json.loads(read(r))
f='native-proof-memory-r1697'
prep=load(ref(MANAGER/f/'foundations-originating-model-identity-typed-continuation-prepared-r1762.json'))
contract=load(prep['contract'])
packet=load(prep['packet'])
task_ref=ref(TASK)
task=state()
assert task['revision']==1764 and task_ref['sha256']=='0c766543d5a2c49621fdae2f8f054741724b22e2034394d1f2099d21ffec23e7'
a=task['orchestration']['assignments'][contract['assignment_id']]
assert a['state']=='active' and a['fit']==contract['fit'] and a['context']==prep['context']
work=ROOT/contract['work']
here=work/'admission-r1764-model-identity-typed'
report_ref=ref(here/'admission-ready.json')
terminal_ref=ref(here/'admission-writer-terminal.json')
assert report_ref['sha256']=='7d9881999e70dab7945425aa056563cbccb762d553604b413517ecd2d64313af'
assert terminal_ref['sha256']=='ce47976b667251efb3ecfddf51b86073af320ad038c3c61d4cd8ccfbae6ae88f'
report,terminal=map(load,(report_ref,terminal_ref))
assert report['task']==task_ref and report['revision']==1764 and report['role_reads']==a['role_reads']
assert report['exact_ordered_context']==prep['context'] and report['contract']==prep['contract']
assert report['live_and_retained_equal'] and read(report['exact_retained_admission'])==read(task_ref)
assert report['substantive_operations_started']==0 and report['verified_native_thread']==prep['thread']
assert report['writer_pid']==terminal['pid']==terminal['pgid']==947
assert terminal['exit']==0 and terminal['reaped'] and not terminal['process_group_remaining']
binding=report['binding']
assert admitted_scope(binding)==retained_scope(binding,report['exact_retained_admission'])==work
assert task_record(binding,report['exact_retained_admission'])==task
actual=None
for row,sha in log_rows(prep['thread']):
 p=row.get('payload',{});item=p.get('item',{})
 if p.get('type')=='item_completed' and item.get('id')=='exec-c62962c8-f3a4-4724-a6bf-ff32c9326fa8':
  assert item['exit_code']==0 and item['process_id']=='42945'
  actual={'id':item['id'],'actual_exit':item['exit_code'],'sha256':sha,'actual_session':item['process_id']}
assert actual and actual['sha256']=='1588e92b2fd46746a27c3c832e27d02d83280a9cbadc3547c8cd443463d9c6d2'
ps=subprocess.run(['/bin/ps','-p','947','-o','pid=,ppid=,stat=,comm='],capture_output=True,text=True)
assert ps.returncode==1 and not ps.stdout and not ps.stderr
exact_ref=report['exact_types_and_retained_native'];q_ref=report['qualification']
assert exact_ref['sha256']=='1e1770125367e4740753757ddefa5a909ac1e35a477a781f7139bd846d7c534c'
assert q_ref['sha256']=='8b41017feb658db167a0b9ddcad87ea2808521fd492fdafb2bcbcf49410fc9e4'
details,qualification=map(load,(exact_ref,q_ref))
assert details['environment']==packet['proof_environment'] and details['native_and_public_operations_started']==0
assert details['retained_nine_theorem_exports']==packet['existing_nine_theorem_exports']
assert details['retained_nine_dependency_leaves']==packet['existing_nine_dependency_leaves']
assert {v['reference']['sha256'] for v in details['exact_new_types'].values()}=={v['sha256'] for v in prep['read_grant_additions']}
for item in [*prep['read_grant_additions'],*packet['source_preimages'],*packet['existing_nine_theorem_exports'],*packet['existing_nine_dependency_leaves']]:
 read(item)
old_release=load(packet['original_candidate_release'])
assert old_release['revision']==1761 and old_release['environment']==packet['proof_environment']
assert old_release['native_limits']['observed_rss_bytes']==8589934592 and old_release['native_limits']['total_seconds']==300
health=load(report['collaboration_health'])
assert health['exit']==0 and json.loads(health['stdout'])['enabled'] is True
for views in report['collaboration'].values():
 for row in views.values():
  command=load(row['terminal'])
  assert command['exit']==0 and not command['stderr'] and json.loads(command['stdout'])==row['actual']
  assert row['actual']['total']==row['actual']['remaining']==0
out='releases/FOUNDATIONS/G6-FOUNDATIONS-IMPL'
manager=keep(f'{out}/model-identity-typed-manager-admission-r1764.json',encoded({
 'status':'passed_exact_same_native_typed_continuation_admission','at':datetime.now(timezone.utc).isoformat(),
 'task':task_ref,'contract':prep['contract'],'actual_admission':report_ref,'actual_terminal':terminal_ref,
 'retained_r1764_admission':report['exact_retained_admission'],'actual_native_tool':actual,'observed_writer_pid_absent':947,
 'exact_retained_r1761_and_types':exact_ref,'unchanged_qualification':q_ref,'prior_stopped_gate':prep['actual_stop'],
}))
assert ref(TASK)==task_ref
release=keep(f'{out}/model-identity-typed-continuation-r1764.json',encoded({
 'status':'released_exact_same_native_ModelIdentity_typed_completion','at':datetime.now(timezone.utc).isoformat(),
 'task':task_ref,'revision':1764,'binding':binding,'contract':prep['contract'],'packet':prep['packet'],
 'manager_admission':manager,'actual_admission':report_ref,'retained_current_admission':report['exact_retained_admission'],
 'original_candidate_release':packet['original_candidate_release'],'original_candidate_packet':packet['original_candidate_packet'],
 'prior_native_candidate':packet['retained_native_candidate'],'prior_stopped_handoff':packet['retained_candidate_handoff'],
 'original_native_operations':packet['original_native_compile_export_replay'],'preserved_nine_theorem_exports':packet['existing_nine_theorem_exports'],
 'preserved_nine_dependency_leaves':packet['existing_nine_dependency_leaves'],'approved_inductive_statements':packet['approved_inductive_statements'],
 'new_literal_reads':prep['read_grant_additions'],'read_grants':contract['reads'],'writes':contract['writes'],
 'target_adoption':packet['target_adoption'],'proof_environment':packet['proof_environment'],
 'source_preimages':packet['source_preimages'],'profile':old_release['native_profile'],
 'native_limits':old_release['native_limits'],'python_limits':old_release['python_limits'],'work_scope':contract['work'],
 'scope':'Use the exact retained r1761 native candidate and nine theorem leaves. Complete both separate inductive statements, strict typed comparison and exact closure, audit and mapped review inputs under r1764 admission. Native and public operations remain separate.',
}))
print(json.dumps({'release':release,'admission':manager}),flush=True)
