from team import *
s=state();assert s['revision']==976
w=ROOT/'Verification/aether-lean-typst-migration'/TASK/'work/G5-PROJECTOR-IMPL/round6-final';tr=ref(w/'terminal-handoff.json');assert tr['sha256']=='51247b86e339649e754ca3d93a30ab9899a47571500eb114b9f3fa5cc0fd4eeb'
t=json.loads((ROOT/tr['path']).read_bytes());core_ref=ref(BASE/'projector-impl-final-core-inspection-round6.json');assert core_ref['sha256']=='52fe2ac1500514b6e130e60550127ce3dd75690c5bdd7b208eae4d459534d860';core=json.loads((ROOT/core_ref['path']).read_bytes());assert t['result']==core['result'];r=json.loads((ROOT/t['result']['path']).read_bytes());assert t['criteria']==r['criteria']==core['criteria']
assert t['all_validation_and_checkpoint_shells_observed_terminal'] and t['remaining_owned_validation_sessions']==t['asynchronous_writes_pending']==[] and t['writes_stop_when_this_synchronous_packet_write_returns'] and not t['whole_plan_completion_claimed']
seen={}
def walk(v):
 if isinstance(v,dict):
  if set(v)=={'path','sha256'}:
   key=(v['path'],v['sha256'])
   if key not in seen:assert ref(v['path'])==v,v;seen[key]=v
  else:
   for x in v.values():walk(x)
 elif isinstance(v,list):
  for x in v:walk(x)
walk(tr);walk(t);walk(core_ref);walk(core)
for c in t['checkpoints']:
 v=json.loads((ROOT/c['envelope']['path']).read_bytes());assert v['exit_code']==0 and not v['stderr'];d=json.loads(v['stdout']);assert d['total']==d['returned']==d['remaining']==0 and d['checkpoint']==c['checkpoint']
shell=json.loads((ROOT/t['shell_returns']['path']).read_bytes());assert shell['returns'][-1]['exit_code']==0 and shell['returns'][-1]['chunk_id']=='b6b3d2' and not shell['returns'][-1].get('session_id')
assert t['actual_validation_terminal']['session_id']==2733 and t['actual_validation_terminal']['exit_code']==0
for x in t['new_artifacts_before_this_handoff']:assert (ROOT/x['reference']['path']).stat().st_size==x['bytes']
assert t['positive_formal']==r['positive_formal'] and t['final_positive_current']==r['final_positive'] and t['negative_results']==r['negative_results']
assert t['preservation']==r['preservation'] and t['current_public_operations']=={'publish_check_calls':3,'internal_validate_record_calls':3,'required_final_explicit_validate_record_calls':1,'positive_acceptances':2,'intended_semantic_rejections':2,'unchanged_native_runs':0}
def keep(n,v):
 p=BASE/n
 with p.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
 return ref(p)
roster={'tool':'collaboration.list_agents','result':{'agents':[{'agent_name':'/root/migration_manager_g5','agent_status':'running'},{'agent_name':'/root/migration_manager_g5/projector_impl','agent_status':'completed'},{'agent_name':'/root/migration_manager_g5/projector_rb','agent_status':'completed'}]}}
terminal=keep('projector-implementer-final-round6-terminal-roster.json',{'actual_receipt':roster,'normalization':'Actual path-filtered native return after owner final. Earlier running observation before final is not misreported as completed.','handoff':tr,'owner_observed_final_writer_exit':{'exit_code':0,'chunk_id':'bc9a12'},'validation_and_checkpoint_returns':t['shell_returns'],'all_owned_handles_stopped':True})
digest=collab('G5-POLICY-PROJECTOR','digest',extra=('--items','20'));assert digest['remaining']==0;dr=keep('projector-final-manager-digest-round6.json',digest)
assert digest['total']==1 and len(digest['items'])==1
prior=json.loads((BASE/'projector-senior-manager-final-digest-round6.json').read_bytes());assert [(x['message']['message_id'],x['source'],x['message']['targets']) for x in digest['items']]==[(x['message']['message_id'],x['source'],x['message']['targets']) for x in prior['items']]
walk(dr);walk(terminal)
out={'status':'passed_current_original009_criteria_ready_for_canonical_verification','task_revision':976,'handoff':tr,'result':t['result'],'terminal':terminal,'core_inspection':core_ref,'final_RB_inspection':ref(BASE/'projector-final-rb-manager-inspection-round6.json'),'senior_inspection':ref(BASE/'projector-senior-manager-inspection-round6.json'),'senior_assessment':ref(BASE/'projector-senior-manager-assessment-round6.json'),'current_board_digest':dr,'criteria':t['criteria'],'semantic_scope':'Actual real current positive formal21dde93d and required finalcurrent1ac3f45f; genuine sameRB scientific/nonvacuity approvals, exact source/models. Both intended current causalerrors, authenticfailedgates, retained originalsamefile restoration and12measured operations reconcile. Originalscientific hypotheses/6roles/independence timing attribution preserved.','terminal_scope':'Full terminal packet and remaining separately printed fields read, complete actual shellreturns/finalcheckpoint read. Actual2733exit0/b6b3d2, finalwriterbc9a12exit0 reported by owner, direct nativecompleted observed. Fourempty participantcheckpoints; no liveownerprocess or pendingwrites.','discussion_disposition':'Same one historicaltiming message/two exacttargets as acceptedR6; currentSEN and finalRB preserve deviation and no newinitialindependence claim. No newmaterialthread or incompatible commitment; final canonical verification assessment follows its actual event.','reference_check':{'distinct_refs':len(seen),'bytes':sum((ROOT/v['path']).stat().st_size for v in seen.values()),'mismatches':[]},'checked_refs':list(seen.values()),'manager_native_or_semantic_reruns':0,'limitations':t['limitations'],'later_scope':t['remaining_scope'][1:],'memory_completion':'No new distinct durable lesson from this exact owner/review/current-causal-validation continuation. Preserve staged operational evidence and prior proposals; no shared knowledge mutation or frozen-input change. Full Task terminal completion checkpoint remains required.'}
ir=keep('projector-final-manager-inspection-round6.json',out)
print(json.dumps({'inspection':ir,'terminal':terminal,'digest':dr,'refs':len(seen)}),flush=True)
