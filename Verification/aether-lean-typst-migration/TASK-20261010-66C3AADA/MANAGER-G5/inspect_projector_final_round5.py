from team import *
import time
started=time.monotonic();s=state();assert s['revision']==802
w=ROOT/('Verification/aether-lean-typst-migration/'+TASK+'/work/G5-PROJECTOR-IMPL/round5')
refs={}
def walk(x):
 if isinstance(x,dict):
  if isinstance(x.get('path'),str) and isinstance(x.get('sha256'),str):refs[(x['path'],x['sha256'])]={'path':x['path'],'sha256':x['sha256']}
  for v in x.values():walk(v)
 elif isinstance(x,list):
  for v in x:walk(v)
def read(r):
 assert ref(r['path'])==r,r
 walk(r);d=json.loads((ROOT/r['path']).read_bytes());walk(d);return d
terminal_ref=ref(str((w/'terminal-handoff.json').relative_to(ROOT)));assert terminal_ref['sha256']=='f0cf0aef0c6c3f14293a3c2053f53e525f1cecbf239685271b8015a2a3a83335'
t=read(terminal_ref);r=read(t['pure_result']);assert r['status']=='passed_current_original009_applicability' and r['actual_current_validator_calls']==3
assert r['acceptance']=='G5-ACCEPTANCE-PROJECTOR-R5' and r['baseline']==baseline_ref('PROJECTOR')
assert [x['criterion'] for x in r['criteria']]==s['orchestration']['subtasks']['PROJECTOR']['baseline']['criteria']
assert t['criteria']==r['criteria'] and r['native_and_process_attempts']==[]
assert r['native_runs']==r['new_source_writes']==r['new_formal_or_reviewer_records']==0
lease=read(r['current_lease']);capture=(ROOT/lease['current_capture']['path']).read_bytes();assert capture==(TASKDIR/'task.json').read_bytes()
assert lease['task_revision']==802 and lease['capture_bytes']==2545528
assert lease['writes']==s['orchestration']['assignments']['G5-PROJECTOR-IMPL']['fit']['writes']
positive=read(r['positive_check']);assert positive['status']=='passed' and positive['result']['status']=='current' and positive['attempts']==[]
assert positive['result']['record']==r['retained_positive'] and positive['result']['axioms']==['Classical.choice','Quot.sound','propext']
for ref_value,expected in zip(r['negative_checks'],['formal_unapproved_axiom','formal_dependency_semantics_changed']):
 n=read(ref_value);assert n['status']=='expected_rejection' and n['actual_error']==n['expected_error']==expected and not n['attempts'] and n['native_executions_repeated']==0
rest=read(r['restorations']);assert rest['status']=='passed' and rest['exact_minimal_variants'] and rest['original_same_path_restorations_reconciled'] and rest['new_source_writes']==0
assert (ROOT/rest['canonical_source']['path']).read_bytes()==(ROOT/rest['current_temporary']['path']).read_bytes()
resources=read(r['resources']);old=read(resources['original']);assert resources['status']=='passed' and resources['headroom']==old['headroom'] and len(resources['operations'])==12 and resources['new_native_runs']==0
for row in resources['operations']:
 oldrow=old['operations'][row['case']][row['operation']]
 assert row['execution']==oldrow['execution'] and row['observation']==oldrow['observation']
 execution=read(row['execution']);run=read(row['observation'])
 assert row['original_producer']==execution['owner']['binding'] and row['original_admission']==execution['owner']['admission']
 assert run['status']=='passed' and run['exit_code']==0 and run['terminal_reaped'] and run['descendants_terminal'] and not run['descendant_inventory_unknown'] and not run['remaining_processes'] and not run['errors']
 assert row['native_seconds']==oldrow['native_seconds']==run['elapsed_seconds'] and row['producer_operation_seconds']==oldrow['producer_operation_seconds']
pres=read(r['preservation']['baseline']);assert len(pres['current_references'])==76 and len(pres['prior_own_files'])==161
shell=read(t['pure_shell_returns']);assert shell['script_sha256']==t['pure_checker']['sha256']=='362ec82925adfc07987596d0d098989dad61e22908bfcee66c390c4e6ec4e044'
assert shell['returns'][-1]['exit_code']==0 and shell['returns'][-1]['chunk_id']=='25e2df'
for cp in t['checkpoints'].values():
 envelope=read(cp['envelope']);assert envelope['exit_code']==0 and envelope['stderr']==''
 digest=json.loads(envelope['stdout']);assert digest['items']==[] and (digest['total'],digest['returned'],digest['remaining'])==(0,0,0)
assert len(t['checkpoints'])==4 and t['owned_work_shells_terminal'] and not t['remaining_owned_shell_sessions'] and t['writes_stop_after_this_handoff']
total=0
for ref_value in refs.values():
 assert ref(ref_value['path'])==ref_value,ref_value
 total+=(ROOT/ref_value['path']).stat().st_size
roster=ref(save('projector-implementer-round5-terminal-roster.json',{'receipt':{'tool':'collaboration.list_agents','result':{'agents':[{'agent_name':'/root/migration_manager_g5/projector_impl','agent_status':'completed'}]}},'provenance':'Actual direct filtered roster returned exact original IMPL completed after its FINAL_ANSWER/f0cf0aef handoff. Native73110 and final checkpoint/writer exits0 reported, no remaining handles, writes stopped. No omitted-entry inference.'}))
ir=ref(save('projector-final-manager-inspection-round5.json',{'status':'passed_current_original009_evidence','task_revision':802,'terminal':terminal_ref,'pure_result':t['pure_result'],'pure_checker':t['pure_checker'],'read_scope':'Complete driver source, full terminal and pure/current lease/positive/negative/restoration/resource metadata plus all12operationentries and exact original headroom equality read. Exact shell returns and four command-envelope digests inspected. Current source/math and original independent review scope retained from current mapped/senior inspections; no duplicate formal validator or native campaign by manager.','criteria':r['criteria'],'actual_current_outcomes':t['actual_current_outcomes'],'native_calls':0,'preservation':r['preservation'],'checked_references':list(refs.values()),'reference_count':len(refs),'bytes_rehashed':total,'mismatches':0,'current_lease_distinction':'Exact802capturedbytes equal live Task at inspection. Original native/reviewer/checker admissions remain retained provenance, not replaced with new lease; capture not inserted in operative trusted graph.','resource_scope':'All12actual observations compared to saved execution/source ownership and current reconciliation. Exact original finite headroom retained, native/producer/purewalltimes distinct; no future growth or kernel aggregate quota claim.','scientific_scope':'Both exact ordered real-bilinear projector identities and admissible product model supported; genuine distinct integrated RB leaves authenticated by real positive validator. No source-recovery/global-foliation/unproved universal dimension claim. Current original6roleteam and timing/receipt dispositions preserved.','remaining':'Actual native stop/result registration/current material assessment and original009verification, then original012/013/allninecorpus. No new source/native/profile/reviewer operation needed.','actual_terminal':roster,'elapsed_seconds':time.monotonic()-started}))
print(json.dumps({'inspection':ir,'roster':roster,'refs':len(refs),'bytes':total}),flush=True)
