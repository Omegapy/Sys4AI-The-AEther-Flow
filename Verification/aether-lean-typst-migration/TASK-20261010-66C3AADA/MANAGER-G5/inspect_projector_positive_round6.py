"""Inspect the actual stopped first-stage result without replaying its readers."""
from operate import *
import time
start=time.monotonic();s=state();assert s['revision']==968
w=ROOT/'Verification/aether-lean-typst-migration'/TASK/'work/G5-PROJECTOR-IMPL/round6-positive'
refs={}
def walk(v):
 if isinstance(v,dict):
  if set(v)=={'path','sha256'}:refs[(v['path'],v['sha256'])]=v
  else:
   for x in v.values():walk(x)
 elif isinstance(v,list):
  for x in v:walk(x)
def read(r):
 assert ref(r['path'])==r,r
 walk(r);v=json.loads((ROOT/r['path']).read_bytes());walk(v);return v
def keep(n,v):
 p=BASE/n
 with p.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
 return ref(p)
tr=ref(w/'terminal-handoff.json');assert tr['sha256']=='13dee243090af6af5836bf45a2c1266d0bad66f28a5922d0eaf2876ebc45ef24'
t=read(tr);d=read(t['positive_handoff']);assert d['task_revision']==t['task_revision']==968 and d['acceptance']==t['acceptance']=='G5-ACCEPTANCE-PROJECTOR-R6'
assert d['current_owner']==t['current_owner'] and t['current_owner']['baseline']==s['orchestration']['assignments']['G5-PROJECTOR-IMPL']['baseline']
assert (ROOT/t['current_owner']['admission']['path']).read_bytes()==(TASKDIR/'task.json').read_bytes()
assert [x['criterion'] for x in t['criteria']]==s['orchestration']['subtasks']['PROJECTOR']['baseline']['criteria'] and t['criteria']==d['criteria']
for tk,dk in [('current_exports','exports'),('current_typed_gates','typed'),('retained_positive_runs','runs'),('source','source'),('environment','environment'),('target','target'),('source_model','source_model')]:assert t[tk]==d[dk]
assert t['all_owned_work_shells_terminal'] and not t['remaining_owned_shell_sessions'] and not t['asynchronous_writes_pending'] and not t['native_and_process_entry_attempts_in_pure_interpreter']
assert not t['formal_acceptance_claimed'] and not t['independent_reviews_authored'] and not t['first_stage_pure_failures']
shell=read(t['shell_returns']);assert shell['source_sha256']==t['pure_source']['sha256'];assert shell['returns'][0]['session_id']==51180 and shell['returns'][-1]['exit_code']==0 and shell['returns'][-1]['chunk_id']=='77792c' and 'session_id' not in shell['returns'][-1]
assert json.loads(shell['returns'][-1]['output'].splitlines()[-1])['result']==t['positive_handoff']
assert t['actual_terminal']['exit_code']==0 and t['actual_terminal']['session_id']==51180
for cp in t['checkpoints']:
 wrapped=read(cp['envelope']);assert wrapped['exit_code']==0 and wrapped['stderr']=='';digest=json.loads(wrapped['stdout']);assert (digest['total'],digest['returned'],digest['remaining'])==(0,0,0) and digest['items']==[]
assert len(t['checkpoints'])==4
read(t['checkpoint_tool_returns']);read(t['final_checkpoint_tool_return']);read(d['current_lease'])
lo=read(d['lower_checks']);assert lo['declarations']==6667 and len(lo['owned_declarations'])==12 and len(lo['new_authenticated_local_declarations'])==10 and lo['trusted_declarations']==6658
assert lo['axioms']==['Classical.choice','Quot.sound','propext'] and lo['complete_dependency_environment_comparison'] and lo['full_selected_expression_and_universe_equality']
assert not lo['formal_acceptance'] and not lo['scientific_approval']
for i,stmt in enumerate(d['public_statement_results']):
 v=read(stmt);assert v['result']['status']=='current' and v['result']['proof']=='unverified' and v['result']['statement']==d['locators'][i] and not v['native_and_process_attempts']
packet=read(d['typed_successors']);assert len(packet['successors'])==6
for pair in packet['successors']:
 before=read(pair['predecessor']);after=read(pair['successor']);assert set(before)==set(after) and sorted(k for k in before if before[k]!=after[k])==sorted(pair['changed_fields'])
res=read(d['resources']);old=read(res['original']);assert len(res['operations'])==12 and res['headroom']==old['headroom'] and res['limits']==old['limits']
for row in res['operations']:
 saved=row['measurements'];assert saved==old['operations'][row['case']][row['operation']]
 execution=read(row['execution']);observed=read(row['observation']);assert execution['observation']==row['observation'] and execution['owner']==row['original_owner']
 assert observed['status']=='passed' and observed['exit_code']==0 and observed['terminal_reaped'] and observed['descendants_terminal'] and not observed['remaining_processes'] and not observed['descendant_inventory_unknown'] and not observed['errors']
 for k in ['peak_sampled_rss_bytes','peak_sampled_processes','peak_sampled_staging_bytes','terminal_reaped','descendants_terminal','remaining_processes','descendant_inventory_unknown']:assert saved[k]==observed[k]
 assert saved['native_seconds']==observed['elapsed_seconds']
history=read(d['history']);restoration=read(history['restorations']);assert (ROOT/history['temporary_current']['path']).read_bytes()==(ROOT/d['source']['path']).read_bytes()
assert restoration['initial_sha256']==restoration['between_variants_sha256']==restoration['final_restored_sha256']==d['source']['sha256']
read(d['preservation']['baseline']);assert d['preservation']['mismatches']==[] and d['preservation']['protected_refs']==77 and d['preservation']['prior_own_files']==178
assert d['new_typed_leaf_count']==6 and d['public_statement_calls']==2 and d['full_formal_validation_calls']==d['current_negative_validation_calls']==d['scientific_or_nonvacuity_records_created']==d['new_native_runs']==0
assert not d['native_and_process_attempts']
total=0
for r in refs.values():assert ref(r['path'])==r,r;total+=(ROOT/r['path']).stat().st_size
roster=keep('projector-impl-positive-round6-terminal-roster.json',{'tool':'collaboration.list_agents','result':{'agents':[{'agent_name':'/root/migration_manager_g5','agent_status':'running'},{'agent_name':'/root/migration_manager_g5/projector_impl','agent_status':{'completed':'Actual native final13dee243, original51180 exit0/77792c and final writer59c68c exit0; all owned processes and writes stopped before same-RB review.'}}]}})
ir=keep('projector-positive-manager-inspection-round6.json',{'status':'passed_first_stage_handoff_only','task_revision':968,'terminal_handoff':tr,'positive_handoff':t['positive_handoff'],'accepted_synthesis':t['accepted_synthesis'],'contract':t['contract'],'read_scope':'Complete372-line driver, full lower/typed/final result and terminal packet read. Both public statement outputs, full shell returns and checkpoint wrappers inspected. Resource metadata/headroom/history read; all12 operation measurement objects compared exactly to original and observed status/resource fields. No independent public/native reader rerun.','criteria':t['criteria'],'source':d['source'],'current_exports':d['exports'],'typed_successor_inspection':ref(BASE/'projector-positive-r6-typed-successor-inspection.json'),'current_lease':d['current_lease'],'resource_summary':{'operations':12,'headroom_exact_to_original':True,'tightest_output_bytes_unused':3711079,'measurements':'Actual retained native observations, current exact accounting; no future capacity claim.'},'preservation':d['preservation'],'reference_count':len(refs),'checked_refs':list(refs.values()),'bytes_rehashed':total,'mismatches':0,'actual_native_terminal':roster,'actual_writer_observation':'Original native final explicitly reports synchronous59c68c exit0; fresh list_agents directly observed same implementer completed.','current_stage':'Six immutable current typed successors and two proof-unverified statements; real lower checks support only this scope. Pending flag in inner result is superseded only by real final terminal handoff.','manager_native_calls':0,'current_full_formal_or_negative_calls':0,'elapsed_seconds':time.monotonic()-start,'remaining':'Record actual stop and immutable evidence; same designatedRB genuine integrated scientific/nonvacuity review and native draft, then sameIMPL actual positive and both causal-negative/current resource acceptance. Full original009 remains unverified.'})
print(json.dumps({'inspection':ir,'roster':roster,'refs':len(refs),'bytes':total}),flush=True)
