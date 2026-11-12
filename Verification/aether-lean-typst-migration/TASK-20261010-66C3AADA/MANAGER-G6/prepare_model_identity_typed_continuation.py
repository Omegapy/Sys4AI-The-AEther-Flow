from copy import deepcopy
from datetime import datetime,timezone
import json
import subprocess

import formal_check as formal
import records_v2 as records
from check_model_identity_carrier import raw_rows
from inspect_foundations_public_proof import log_rows
from reserve_foundations_implementer import references
from task_operations import MANAGER,ROOT,TASK,encoded,event,keep,read,ref,state,task_state

folder='native-proof-memory-r1697'
origin='G6-FOUNDATIONS-IMPL'
native='/root/migration_manager_g6/foundations_impl'
thread='01a1cced-3dd9-7420-b531-6648202a1f43'
def load(item):return json.loads(read(item))
def covered(path, reads):return any(path==r or path.startswith(r.rstrip('/')+'/') for r in reads)
work=MANAGER.parent/f'work/{origin}/model-identity-current-r1761'
handoff_ref=ref(work/'MODEL-IDENTITY-CANDIDATE-HANDOFF.json')
assert handoff_ref['sha256']=='bcb8fc41923cfc56ab274e831214095f1df3c7e9220927806df1b05de2e62e21'
handoff=load(handoff_ref)
assert handoff['status']=='stopped_after_first_exact_inductive_type_read_refusal'
task=state()
before=ref(TASK)
assert task['revision']==1761 and handoff['task']==before
assignment=task['orchestration']['assignments'][origin]
assert assignment['state']=='active' and assignment['native_id']==native
assert handoff['native_thread_id']==thread and handoff['native_turn_id']=='01a1cea0-0ba4-7093-bbee-a34e1ae3401e'
assert handoff['effective_settings']=={'model':'gpt-6.1-sol','effort':'max'}
assert handoff['canonical_source_edits']==handoff['public_formal_calls']==0 and not handoff['remaining_processes']
assert handoff['final_verification']['sha256']=='1a19570ba9328eb163377628fda4d5dc6a437e9bd781d64a683c4ca5b4023200'
assert handoff['final_writer_terminal']['sha256']=='454b4a7bd3c6224c32c04a0bb825e80ed01a7edcba068bb952c946b51220c52f'
assert handoff['typed_refusal']['sha256']=='2ea7692d280fc59ce9d82ad38bdb54b95df437eb75a306ae15f76618776a697b'
assert handoff['typed_writer_terminal']['sha256']=='e116cdc8fa522360e2b6893761e17b937828e831d268a85af16d2d44987f3b6d'
for name, expected_exit in (('final_writer_terminal',0),('native_writer_terminal',0),('typed_writer_terminal',1)):
 value=load(handoff[name])
 assert value['exit']==expected_exit and value['reaped'] and not value['remaining_group_members']
assert not load(handoff['final_verification'])['still_running']
pids=sorted(set(handoff['observed_pids']))
ps=subprocess.run(['/bin/ps','-p',','.join(map(str,pids)),'-o','pid=,ppid=,stat=,comm='],capture_output=True,text=True)
assert ps.returncode==1 and not ps.stdout and not ps.stderr
for item in [*handoff['source_preimages'],*handoff['partial_theorem_exports'],*handoff['partial_theorem_dependency_leaves']]:
 read(item)
assert len(handoff['partial_theorem_exports'])==len(handoff['partial_theorem_dependency_leaves'])==9
adoption=load(handoff['adoption'])
inductive=adoption['separate_inductive_statements']
missing=[row['elaborated_type'] for row in inductive]
assert missing==handoff['required_inductive_type_read_grants']
assert [r['sha256'] for r in missing]==['ead835ffd6afd53392f83d2016e339883b80acdadb74328a1b3a9842de9225b5','61ea6c9ef109cc3c0a1a9fb77b2e393951ed9d691d382aa056aad99f4fb3a7a7']
retained_refs=[*adoption['trusted_references'],*references(inductive),*handoff['source_preimages'],
               *handoff['partial_theorem_exports'],*handoff['partial_theorem_dependency_leaves']]
actual_missing={x['path'] for x in retained_refs if not x['path'].startswith('/') and not covered(x['path'],assignment['fit']['reads'])}
assert actual_missing=={r['path'] for r in missing},actual_missing
trusted_export=load(adoption['trusted_complete_export'])
native_export=load(load(handoff['native_operations']['export'])['execution'])
_, trusted_rows=raw_rows(trusted_export['output'])
_, actual_rows=raw_rows(native_export['output'])
assert native_export['output']['sha256']=='3797af2aae3207a2438fa6a345bb762331267e61bf0a4f2213ae778f8c5841b4'
for item in inductive:
 leaf=formal._leaf(item['elaborated_type'],'elaborated_type')
 name=item['declaration']
 assert trusted_rows[name]==actual_rows[name]
 row=actual_rows[name][0]
 assert row['kind']=='inductive' and row['type']==leaf['expression'] and row['universes']==leaf['universes']
 assert leaf['serializer']==item['serializer']

worker_actual={}
for row,digest in log_rows(thread):
 v=row.get('payload',{});i=v.get('item',{})
 if v.get('type')=='item_completed' and i.get('id') in {'exec-6129e693-3b1a-4479-b074-04030958df05','exec-9fb43106-76e4-4c6a-9a0f-d3b2b086cb2c'}:
  worker_actual[i['id']]={'exit':i['exit_code'],'sha256':digest,'session':i['process_id']}
 if v.get('type')=='task_complete' and v.get('turn_id')==handoff['native_turn_id']:
  worker_actual['turn_complete']={'sha256':digest,'at':row['timestamp']}
assert len(worker_actual)==3 and worker_actual['turn_complete']['sha256']=='5071c08b255200f94079d1e157e5815f810f420b2a658478fb6a31fe69567925'
roster=None
for row,digest in log_rows('01a1cbbd-d550-7bb3-ba1d-9a705137b449'):
 v=row.get('payload',{})
 if v.get('call_id')=='call_c61f17ed40d44e0e8bd687e56ca0f3a6' and v.get('type')=='function_call_output':
  assert digest=='aad3c7947001171a4c5a799da81d78a49b8cd9166e18a17bc7bbe18139814096'
  roster=json.loads(v['output'])
assert roster
assert set(next(a for a in roster['agents'] if a['agent_name']==native)['agent_status'])=={'completed'}
assert sum(a['agent_status'] in ('running','pending_init') for a in roster['agents'])==2
for views in handoff['collaboration'].values():
 for row in views.values():
  terminal=load(row['terminal'])
  assert terminal['exit']==0 and not terminal['stderr']
  assert json.loads(terminal['stdout'])==row['actual'] and row['actual']['remaining']==0 and not row['actual']['items']
stop=keep(f'{folder}/foundations-originating-model-identity-typed-refusal-inspection-r1761.json',encoded({
 'status':'passed_exact_stopped_partial_ModelIdentity_candidate_inspection','at':datetime.now(timezone.utc).isoformat(),
 'task':before,'handoff':handoff_ref,'stopped_receipt':handoff['final_writer_terminal'],'typed_refusal':handoff['typed_refusal'],
 'typed_terminal':handoff['typed_writer_terminal'],'actual_native_tool_rows':worker_actual,
 'actual_roster_receipt':{'tool':'collaboration.list_agents','result':roster},'observed_pids_absent':pids,
 'exact_grant_audit':{'checked_reference_count':len({item['path'] for item in retained_refs}),
                      'missing_external_scientific_literals':missing,'all_other_retained_scientific_inputs_covered':True},
 'exact_structure_types_match_native_rows':True,'current_native_candidate_raw':native_export['output'],
 'source_and_candidate_operations_preserved':True,'current_free_native_slots':2,
}))
print(json.dumps({'stop_inspection':stop,'missing_exact_scientific_refs':missing}),flush=True)
after=event(1761,'assignment.observe',{'assignment_id':origin,'receipt':{'tool':'collaboration.list_agents','result':roster},
                                     'changes':[handoff_ref,handoff['final_writer_terminal'],stop]},
            'Observed the originating ModelIdentity implementer stop after the exact confined structure read refusal.',
            'The exact native candidate compile, export and replay passed. Nine typed theorem leaves and both omitted read paths are retained.',
            'Rebind the same implementer with only the two exact additional structural scientific reads before completing typed evidence.')
assert after['revision']==1762
old_contract=load(handoff['contract'])
packet=keep(f'{folder}/foundations-originating-model-identity-typed-continuation-packet-r1762.json',encoded({
 'status':'prepared_same_originating_ModelIdentity_typed_completion','at':datetime.now(timezone.utc).isoformat(),
 'task_pre_rebind':ref(TASK),'retained_candidate_handoff':handoff_ref,'manager_stopped_inspection':stop,
 'original_candidate_release':handoff['release'],'original_candidate_packet':old_contract['packet'],
 'target_adoption':handoff['adoption'],'retained_native_candidate':handoff['native_candidate'],
 'original_native_compile_export_replay':handoff['native_operations'],'existing_nine_theorem_exports':handoff['partial_theorem_exports'],
 'existing_nine_dependency_leaves':handoff['partial_theorem_dependency_leaves'],
 'approved_inductive_statements':inductive,'new_exact_scientific_reads':missing,
 'proof_environment':handoff['environment'],'source_preimages':handoff['source_preimages'],
 'scope':'Only bounded typed completion for the exact retained native candidate, including the two separate inductive checks, input closure and review inputs. No native repeat, public check or source edit.',
}))
contract_name=f'{origin}-ModelIdentity-typed-continuation-contract-r1762.json'
contract_path=(MANAGER/folder/contract_name).relative_to(ROOT).as_posix()
fit=deepcopy(assignment['fit'])
fit.update(reads=[*fit['reads'],*(x['path'] for x in missing),packet['path'],stop['path'],contract_path],
           objective='Complete the exact retained originating ModelIdentity typed candidate after the two confined structure read grants.',
           stop='Stop after bounded typed completion and stopped handoff. Preserve the prior native and theorem evidence.')
assert len(fit['reads'])==len(set(fit['reads']))
task_state.orch.fit(fit,ROOT)
context_before=[*old_contract['context_before_contract'][:-1],packet]
contract=keep(f'{folder}/{contract_name}',encoded({
 **old_contract,'packet':packet,'prior_candidate_packet':old_contract['packet'],'context_before_contract':context_before,
 'reads':fit['reads'],'fit':fit,'prior_originating_stop':stop,'work_phase':'retained_native_ModelIdentity_typed_completion',
 'original_candidate_release':handoff['release'],'new_exact_scientific_reads':missing,
}))
context=[*context_before,contract]
assert contract['path']==contract_path and all(covered(item['path'],fit['reads']) for item in context)
prepared=keep(f'{folder}/foundations-originating-model-identity-typed-continuation-prepared-r1762.json',encoded({
 'status':'prepared_same_stopped_originating_typed_completion','at':datetime.now(timezone.utc).isoformat(),
 'task':ref(TASK),'contract':contract,'packet':packet,'context':context,'fit':fit,'role':old_contract['role'],
 'native':native,'thread':thread,'actual_stop':stop,'read_grant_additions':missing,
}))
print(json.dumps({'prepared':prepared,'contract':contract,'context':context}),flush=True)
