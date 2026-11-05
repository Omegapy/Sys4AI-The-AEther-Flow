"""Required-read scope inspection only; current candidate bodies stay sealed."""
from operate import *
from collections import Counter

def two(row):return {k:row[k] for k in ('path','sha256')}
def collect(value,rows):
 if isinstance(value,dict):
  if isinstance(value.get('path'),str) and isinstance(value.get('sha256'),str):rows[(value['path'],value['sha256'])]=two(value)
  for item in value.values():collect(item,rows)
 elif isinstance(value,list):
  for item in value:collect(item,rows)
def keep(name,value):
 path=BASE/name
 with path.open('x') as f:json.dump(value,f,indent=2);f.write('\n')
 return ref(path)
def check(binding):
 assert ref(binding['path'])==two(binding),binding['path']
 return (ROOT/binding['path']).stat().st_size

s=state();assert s['revision']==1498
task_sha=ref(TASKDIR/'task.json')['sha256']
common_ref=ref(BASE/'inputs-G5-PROJECTOR-round9.json');common=json.loads((ROOT/common_ref['path']).read_bytes())
prior_common_ref=two(common['prior_packet']);check(prior_common_ref)
prior_common=json.loads((ROOT/prior_common_ref['path']).read_bytes())
for letter,expected,writer in [('A','c30d6a4edf88d056bc7bacb707b41699bf6f35e6cefaaeff87f611c3ebed9c77','cee07b'),('B','6938f53a23c0839b61d665aa8ebb0a61a2006d8561e30627412890271b9eaaab','377fe1')]:
 aid='G5-PROJECTOR-R'+letter;a=s['orchestration']['assignments'][aid]
 assert a['state']=='active' and a['round']==9
 path=TASKDIR/'artifacts/orchestration/work'/aid/'round9/read-acknowledgement.json';ack_ref=ref(path)
 assert ack_ref['sha256']==expected;ack=json.loads(path.read_bytes())
 assert ack['assignment_id']==aid and ack['round']==9 and ack['generation']==5
 assert ack.get('native_identity',ack.get('native_id'))==a['native_id']
 current=[];deferred=[]
 if letter=='A':
  assert ack['current_own_assignment_projection']['task_revision']==1498
  assert ack['current_own_assignment_projection']['task_sha256']==task_sha
  assert ack['ordered_context_hashes']==[r['sha256'] for r in a['context']]
  direct=ack['fresh_complete_direct_context_reads']+ack['retained_complete_direct_context_reads']
  assert {tuple(two(r).items()) for r in direct}=={tuple(two(r).items()) for r in a['context']}
  selected=ack['selected_inputs_byte_hash_coverage'];guidance=ack['fresh_complete_guidance_reads']+ack['retained_complete_guidance_reads']
  assert [two(r['reference']) for r in selected]==common['selected_inputs']
  assert len(selected)==52 and len(guidance)==16
  for row in selected:assert row['actual_sha256']==row['reference']['sha256']
  assert all(ack['actions'][k]==0 for k in ('public_admission_calls','collaboration_checkpoint_calls','native_calls','substantive_audit_calls','candidate_or_draft_writes','canonical_writes','nested_agents'))
  prior_refs={}
  for row in ack['prior_provenance']:
   check(row);collect(json.loads((ROOT/row['path']).read_bytes()),prior_refs)
  for row in selected:
   if row['read_kind'].startswith('retained_'):assert (row['reference']['path'],row['reference']['sha256']) in prior_refs
   elif row['read_kind'].startswith('hash_only_'):deferred.append(row['index'])
  assert deferred==[0,5,7,8,9,10,11,12,50]
  for key in ack['common_packet_coverage']['original_unit_retained_exact_fields']:
   assert common['original_unit'][key]==prior_common['original_unit'][key]
  current=direct+guidance+[r['reference'] for r in selected]+ack['prior_provenance']+ack['fresh_complete_additional_content_reads']+[ack['retained_complete_assigned_source_read']]
  exposure={'actual_disclosure':ack['incidental_platform_memory_disclosure'],'retained_scope_disclosures':ack['scope_disclosures'],
   'manager_disposition':'Exact complete126-token registry line bfbe0d contains historical reader/Decomposition engineering identity and metrics. It is not a current Foundations mathematical argument, sibling candidate or verdict. Exclude it from operative performance/science authority; selected current inputs govern. No pristine-context claim or inference about unviewed surrounding data. Separate prior-ACK display truncation remains accurately attributed. No replacement, shared scientific rebind or automatic replay is warranted by this observed scope.',
   'wording_clarification':'scope_disclosures[0:2] are verbatim historical R8 disclosure text; their R7 wording is historical. Current own prior mapped review is exact R8 a90ff244…, separately bound.'}
  coverage={'direct_context':11,'guidance':16,'selected':52,'selected_modes':dict(Counter(r['read_kind'] for r in selected)),
   'before_use':ack['deferred_before_use'],'bounded_source_reads':ack['bounded_source_reads']}
 else:
  assert ack['task_revision_observed']==1498 and ack['task_hash_at_read']==task_sha
  direct=ack['direct_context'];selected=ack['common_selected_inputs'];guidance=ack['guidance']
  assert [two(r['reference']) for r in direct]==a['context']
  assert [two(r['reference']) for r in selected]==common['selected_inputs']
  assert (len(direct),len(selected),len(guidance))==(11,52,12)
  assert not ack['substantive_audit_started'] and not ack['first_assessment_written']
  assert ack['public_admission_or_checkpoint_calls']==ack['native_calls']==ack['draft_builds']==0
  prior_ref=ack['prior_read_provenance'];check(prior_ref);prior=json.loads((ROOT/prior_ref['path']).read_bytes())
  prior_selected={r['index']:r for r in prior['common_selected_inputs']}
  for row in selected:
   if row['read_scope'].startswith('retained_'):
    assert row['retained_read_provenance']==prior_selected[row['index']]
    assert row['reference']==prior_selected[row['index']]['reference']
  current=[r['reference'] for r in direct+selected+guidance+ack['fresh_nested_evidence']]+[prior_ref]
  exposure={'actual_disclosure':ack['exposure_disclosure'],
   'manager_disposition':'Retained own mapped/integrated history, assigned-originator disclosures and exact supplied closed common summaries remain attributed. No new registry/current peer-body/verdict exposure is reported. No pristine independent initial-pass claim; no new current scientific input is inferred from old status summaries.'}
  coverage={'direct_context':11,'guidance':12,'selected':52,'fresh_nested':12,
   'direct_modes':dict(Counter(r['read_scope'] for r in direct)),
   'selected_modes':dict(Counter(r['read_scope'] for r in selected)),
   'before_use':ack['before_use_limits'],'truncation_history':ack['truncation_history']}
 current.extend([ack_ref,common_ref,prior_common_ref,ack['contract']])
 unique={(r['path'],r['sha256']):two(r) for r in current}
 total=sum(check(r) for r in unique.values())
 role=a['role'];gm={r['path']:r['sha256'] for r in unique.values()}
 assert gm[role['agents_path']]==role['agents_sha256'] and gm[role['role_path']]==role['role_sha256']
 inspection=keep(f'projector-R{letter}-reader-round9-read-inspection.json',{'status':'passed_required_direct_read_acknowledgement_scope',
  'acknowledgement':ack_ref,'actual_writer_terminal':{'chunk':writer,'exit_code':0,'source':'Actual originating-owner tool return reported to manager; no live writer handle.'},
  'observed_task_revision':1498,'observed_task_sha256':task_sha,'baseline':a['baseline'],'round':9,
  'references':list(unique.values()),'reference_count':len(unique),'bytes':total,'mismatches':[],
  'coverage':coverage,'exposure_disposition':exposure,'deferred_selected_indices':deferred,
  'scope':'Required direct context/provenance inspection and exact named-reference integrity only. Candidate, argument, typed audit and page bodies are not deserialized/viewed by manager; no mathematical or operational verdict. Retained and bounded reads are not upgraded to fresh complete coverage.',
  'manager_display_limit':'Initial RB administrative ACK projection ce112f exceeded display budget. Needed administrative/provenance fields and structure recovered in bounded6b5d7d/6874fe/9b1b3c; no claim that omitted text was viewed. The selected-row retained provenance is checked by exact object equality.',
  'remaining':'Commit both role reads, then genuine current public admission/checkpoints and NEW release. Deferred bodies must be read before dependent assessment; immutable first assessments precede other current verdicts/comparative feedback.'})
 request=keep(f'projector-R{letter}-reader-round9-reads-request.json',{'label':f'projector-R{letter}-reader-round9-reads','kind':'assignment.reads',
  'data':{'assignment_id':aid,'role_reads':{k:role[k] for k in ('agents_sha256','role_sha256')}},
  'summary':f'Record original mapped reviewer {letter} exact required direct reading and bounded before-use/disclosure disposition.',
  'evidence':[inspection['path']+' SHA256 '+inspection['sha256']],
  'current_summary':'Original015 active; current complete R9 candidates and mapped first-assessment isolation retained across the full33requirements/34units/ninepapers.',
  'next_step':'Finish both current read commits, then current admitted checkpoints and NEW substantive review releases with explicit deferred-before-use reading duties.'})
 # role_reads evidence is part of the normal existing schema, not an extra field.
 q=ROOT/request['path'];value=json.loads(q.read_bytes())
 value['data']['role_reads']['evidence']=f'Actual R9 ACK {expected}; current manager inspection {inspection["sha256"]} validates complete direct context and honest retained/bounded/hash-only provenance. Deferred lower bodies remain due before dependent review. Exact historical exposure disposition preserved; no first assessment or validation yet.'
 q.write_text(json.dumps(value,indent=2)+'\n');request=ref(q)
 print(json.dumps({'owner':letter,'inspection':inspection,'request':request,'references':len(unique),'bytes':total,'deferred_selected':deferred}),flush=True)
assert ref(TASKDIR/'task.json')['sha256']==task_sha and state()==s
