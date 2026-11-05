from operate import *
import hashlib
PW=BASE.parent/'work/G5-PILOT-DELIVERY/round5'
def load(p):return json.loads(p.read_bytes())
def exact(r):
 p=ROOT/r['path'];raw=p.read_bytes();assert hashlib.sha256(raw).hexdigest()==r['sha256'],r;return len(raw)
s=state();assert s['revision']==1324 and s['status']=='open'
a=s['orchestration']['assignments']['G5-PILOT-DELIVERY']
ack=load(PW/'read-acknowledgement.json');ret=load(PW/'read-acknowledgement-writer-return.json');c=load(BASE/'contract-G5-PILOT-DELIVERY-round5.json');pending=load(BASE/'inputs-handoff-G5-PILOT-DELIVERY-round5-pending.json')
assert ack['task_revision']==1324 and ack['round']==5 and ack['baseline']==a['baseline'] and a['state']=='active'
assert ack['assignment_id']=='G5-PILOT-DELIVERY' and ack['native_id']==a['native_id']=='/root/migration_manager_g5/pilot_delivery'
assert ack['role']==a['role']==pending['role'] and ack['contexts_in_canonical_order']==a['context']==pending['context']
assert a['settings']['mode']=='verified_inheritance'
assert ack['settings']['model']=='gpt-6-astra' and ack['settings']['reasoning_effort']=='xhigh' and ack['settings']['overrides'] is False
settings=load(ROOT/ack['current_native_settings']['path'])
assert ack['settings']['current_native_rows']==settings['current_native_rows']
post=load(BASE/'pilot-delivery-round5-post-followup-settings.json')
assert post['same_native']==a['native_id'] and post['current_turn']['model']=='gpt-6-astra' and post['current_turn']['effort']=='xhigh'
assert ack['selected_source_count']==62 and ack['selected_source_mismatches']==[] and ack['live_shell_handles']==[]
assert [x['source_index'] for x in ack['source_reads']]==list(range(62))
assert [x['reference'] for x in ack['source_reads']]==c['sources']
assert ack['research_preimages']==load(BASE/'pilot-research-preimages-round5.json')['files'] and len(ack['research_preimages'])==10
assert [x['tool_chunk'] for x in ack['ordered_writing_reads']]==['4056ef','35b836','5959a9','fc141e']
assert [x['reference']['path'] for x in ack['ordered_writing_reads']]==['.agents/skills/communication/SKILL.md','.agents/skills/communication-physics-writing/SKILL.md','.agents/skills/communication-physics-writing/references/lean-typst-publication.md',str((BASE/'contract-G5-PILOT-DELIVERY-round5.json').relative_to(ROOT))]
assert set(c['required_reads']) <= {x['reference']['path'] for x in ack['required_guidance']}
disposition_ref=ref(str((BASE/'pilot-round5-required-read-exposure-disposition.json').relative_to(ROOT)))
disposition=load(ROOT/disposition_ref['path'])
assert disposition['status']=='bounded_continuation_supported_before_read_commit'
assert ack['concrete_read_issues']==[disposition['reported_incident']] and disposition['acknowledgement']==ref(str((PW/'read-acknowledgement.json').relative_to(ROOT)))
assert ack['ordered_writing_reads'][1]['reference']['sha256']=='867498867ad42e02ae520b18b49b58834ca4c301fdb35920347987d92e777c87'
assert ret['acknowledgement']==ref(str((PW/'read-acknowledgement.json').relative_to(ROOT)))
assert ret['actual_tool_return']['exit_code']==0 and 'session_id' not in ret['actual_tool_return'] and ret['actual_tool_return']['chunk_id']=='4d30d1'
assert json.loads(ret['actual_tool_return']['output'])['acknowledgement']==ret['acknowledgement']
assert json.loads(ret['actual_tool_return']['output'])['writer_pid']==ack['acknowledgement_writer']['pid']
assert (ROOT/ack['task']['path']).read_bytes()==(BASE/'pilot-delivery-round5-task-at-reads-r1324.json').read_bytes()
refs={}
def collect(v):
 if isinstance(v,dict):
  if isinstance(v.get('path'),str) and isinstance(v.get('sha256'),str):refs[(v['path'],v['sha256'])]={'path':v['path'],'sha256':v['sha256']}
  for x in v.values():collect(x)
 elif isinstance(v,list):
  for x in v:collect(x)
collect(ack);collect(ret);collect(disposition_ref);collect(disposition)
for name in ['agents','role']:collect({'path':a['role'][name+'_path'],'sha256':a['role'][name+'_sha256']})
total=sum(exact(r) for r in refs.values())
inspection={'schema_version':1,'status':'passed','scope':'Required-read provenance and exact current input integrity only; no scientific/native validation, public provider admission, checkpoint or substantive release.','task_revision':1324,'baseline':a['baseline'],'acknowledgement':ref(str((PW/'read-acknowledgement.json').relative_to(ROOT))),'writer_receipt':ref(str((PW/'read-acknowledgement-writer-return.json').relative_to(ROOT))),'contract':ref(str((BASE/'contract-G5-PILOT-DELIVERY-round5.json').relative_to(ROOT))),'task_at_reads':ref(str((BASE/'pilot-delivery-round5-task-at-reads-r1324.json').relative_to(ROOT))),'task_capture_limit':'Raw exact historical integrity copy, not a public provider snapshot or admission.','selected_sources':62,'ordered_contexts':6,'research_preimages':10,'direct_reference_count':len(refs),'bytes_rehashed':total,'mismatches':[],'read_provenance':'Complete metadata/current writer read a476ff; all62 source rows fully read f4aa9b and9806d5 without truncation. Exact supplied historical694-byte R7 completion summary and source-receipt metadata inspected10ff4f; bounded attributable disposition7c1403b9 retained. No recursively-read reference claim, public admission or substantive release.','scope_limits':ack['before_use_duties'],'preserved_display_limits':ack['read_display_limits'],'writer_terminal':ret['actual_tool_return'],'scope_exposure_disposition':disposition_ref,'next':'Commit exact current assignment.reads, obtain genuine public admission and start/shared-interface checkpoints, then NEW original012 release; original013 separately gated.','direct_references':list(refs.values())}
p=BASE/'pilot-delivery-read-inspection-round5.json'
with p.open('x') as f:json.dump(inspection,f,indent=2);f.write('\n')
ir=ref(str(p.relative_to(ROOT)))
request={'label':'pilot-delivery-round5-reads','kind':'assignment.reads','data':{'assignment_id':'G5-PILOT-DELIVERY','role_reads':{'agents_sha256':a['role']['agents_sha256'],'role_sha256':a['role']['role_sha256'],'evidence':f"Actual same-native round5 acknowledgement {inspection['acknowledgement']['path']} SHA256 {inspection['acknowledgement']['sha256']}; full bounded provenance inspection {ir['sha256']}. All 62 selected sources, six contexts, ten Research preimages exact; fresh ordered writing reads and current R8 semantic evidence, retained/bounded/before-use distinctions preserved. Actual writer4d30d1 exit0;604779 historical-summary exposure and bounded manager disposition7c1403b9 retained without pristine-context claim. Current admitted checkpoints and NEW012 release remain next."}},'summary':'Admit the same pilot round5 owner exact current reads; no substantive release yet.','evidence':[ir['path']+' SHA256 '+ir['sha256']],'current_summary':'Original012 source/correspondence/draft refresh follows current PROJECTOR R8 verification. Original013 and later corpus/Foundations remain separately gated; all33 requirements/34 units/nine papers retained.','next_step':'Collect genuine current start/shared-interface admission/checkpoints and release original012 only.'}
q=BASE/'pilot-delivery-round5-reads-request.json'
with q.open('x') as f:json.dump(request,f,indent=2);f.write('\n')
print(json.dumps({'inspection':ir,'request':ref(str(q.relative_to(ROOT))),'references':len(refs),'bytes':total,'mismatches':0}))
