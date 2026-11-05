from team import *
raw=(TASKDIR/'task.json').read_bytes();s=json.loads(raw);assert s['revision']==1309
sha=hashlib.sha256(raw).hexdigest();assert sha=='1b1ab09c9a8d25664fab2cb6ae757847558d44a4cc26ffa97c25b3210d182d00'
a=s['orchestration']['assignments']['G5-PROJECTOR-IMPL'];w=BASE.parent/'work/G5-PROJECTOR-IMPL/round8-positive';ap=w/'read-acknowledgement.json';ar=ref(ap);assert ar['sha256']=='c2c7b3215136d7f15d62a86ca108d027eab4e312d1cce20925b3b2b95bb01ef7';ack=json.loads(ap.read_bytes())
assert ack['round']==8 and ack['native_id']==a['native_id'] and ack['assignment_id']==a['assignment_id'] and ack['generation']==5 and ack['task_revision']==1309
assert ack['ordered_context']==a['context'] and ack['baseline']['sha256']==a['baseline'] and ack['role']==a['role'] and ack['acceptance_id']==a['acceptance_id']=='G5-ACCEPTANCE-PROJECTOR-R8'
assert ack['task_at_read']==ref(TASKDIR/'task.json') and 'not a public admission' in ack['task_at_read_limit']
assert not ack['actual_input_issues'] and not ack['context_hash_mismatches'] and not ack['selected_hash_mismatches']
assert all(v==0 for v in ack['operations_before_ack'].values())
common=json.loads((BASE/'inputs-G5-PROJECTOR-round8.json').read_bytes());assert [x['reference'] for x in ack['selected_inputs']]==common['selected_inputs']
contract=json.loads((ROOT/ack['contract']['path']).read_bytes());assert [r['path'] for r in ack['required_reads']]==contract['required_reads']
assert ack['scope_acknowledgement']['write_roots']==a['fit']['writes'] and ack['scope_acknowledgement']['three_original_criteria']==contract['criteria'] and not ack['scope_acknowledgement']['source_change_authorized']
refs={}
def collect(v,into=refs):
 if isinstance(v,dict):
  if isinstance(v.get('path'),str) and isinstance(v.get('sha256'),str):into[(v['path'],v['sha256'])]={k:v[k] for k in ['path','sha256']}
  for x in v.values():collect(x,into)
 elif isinstance(v,list):
  for x in v:collect(x,into)
covered={}
for x in [ack['fresh_complete_reads'],ack['complete_semantic_coverage_with_exact_reuse'],ack['retained_exact_prior_complete_reads'],ack['bounded_or_integrity_only']]:collect(x,covered)
assert all((r['path'],r['sha256']) in covered for r in a['context'])
retained={x['path']:x['sha256'] for x in ack['retained_exact_prior_complete_reads']['guidance']};assert all(retained.get(x['path'])==x['sha256'] for x in ack['required_reads'])
field_coverage=[]
for row in ack['complete_semantic_coverage_with_exact_reuse']['candidate_reviews']:
 current=json.loads((ROOT/row['reference']['path']).read_bytes());old=json.loads((ROOT/row['retained_prior']['path']).read_bytes());same=row['unchanged_fields_retained'];changed=row['changed_fields_read_fresh']
 assert not set(same)&set(changed) and set(same)|set(changed)==set(current)
 assert all(current[k]==old[k] for k in same)
 field_coverage.append(dict(reference=row['reference'],retained_prior=row['retained_prior'],unchanged_fields=len(same),changed_fields=len(changed),complete_current_field_partition=True))
ra=json.loads((ROOT/ack['complete_semantic_coverage_with_exact_reuse']['candidate_reviews'][2]['reference']['path']).read_bytes());ca=json.loads((ROOT/ack['complete_semantic_coverage_with_exact_reuse']['candidate_reviews'][0]['reference']['path']).read_bytes());assert ra['formal_evidence']==ca['formal']
terminalref=ref(w/'read-acknowledgement-writer-terminal.json');terminal=json.loads((ROOT/terminalref['path']).read_bytes());assert terminal['result']['chunk_id']=='42b4a0' and terminal['result']['exit_code']==0 and 'session_id' not in terminal['result'];assert json.loads(terminal['result']['output'])['reference']==ar
collect(ack);collect(ar);collect(terminalref)
for r in refs.values():assert ref(r['path'])==r
assert (TASKDIR/'task.json').read_bytes()==raw
preimage=BASE/'projector-IMPL-positive-round8-read-task1309-preimage.json'
with preimage.open('xb') as f:f.write(raw)
pr=ref(preimage);assert pr['sha256']==sha
def keep(n,o):
 p=BASE/n
 with p.open('x') as f:json.dump(o,f,indent=2);f.write('\n')
 return ref(p)
inspection=keep('projector-IMPL-positive-four-module-round8-read-inspection.json',dict(status='passed_for_required_read_commit',task_revision=1309,assignment=a['assignment_id'],baseline=a['baseline'],acknowledgement=ar,actual_writer_terminal={'chunk_id':'42b4a0','exit_code':0,'record':terminalref,'receipt_check_chunk':'801bb6','receipt_check_exit_code':0},references=list(refs.values()),reference_count=len(refs),bytes=sum((ROOT/x['path']).stat().st_size for x in refs.values()),mismatches=[],coverage={'contexts':22,'selected_direct':52,'required_guidance':9,'current_candidate_review_field_coverage':field_coverage},historical_raw_task={'original_read_reference':ack['task_at_read'],'preserved_preimage':pr,'scope':'Exact administrative current-read preimage captured before assignment.reads changes live Task. Not a public producer snapshot, admission or lease. The ack remains immutable with its historical live-path identity; later inspections resolve that historical observation to this exact preserved preimage, never claim its old hash is current.'},reading='All ack metadata/fresh/read issues/bounded/before-use fields readf7a485; complete retained/semantic coverage399ac5 and all52 modes6c588e; actual writer6abd61. Retained candidate/review field partitions independently equal current/old objects, and RA formal object equals freshly read A formal. Whole-file hashes remain separate from declared human/bounded reading. No current proof/native/full validator or admission credit.',before_use_duties=ack['before_use_duties'],disclosures=ack['history_disclosures'],required_read_issues=ack['reading_issues']))
request=keep('projector-IMPL-positive-four-module-round8-reads-request.json',dict(label='projector-IMPL-positive-four-module-round8-reads',kind='assignment.reads',data={'assignment_id':a['assignment_id'],'role_reads':{'agents_sha256':a['role']['agents_sha256'],'role_sha256':a['role']['role_sha256'],'evidence':'Actual same-IMPL acknowledgement '+ar['sha256']+'; writer42b4a0 exit0 and actual terminal '+terminalref['sha256']+'. Manager inspection '+inspection['sha256']+' verifies all22contexts/52selected/9required reads with truthful fresh/retained/semantic-object reuse and explicit before-use duties. Exact raw1309 reading preimage '+pr['sha256']+' is preserved as history, not public admission. No input defect or substantive release.'}},summary='Commit same separate implementer exact current required reading and explicitly bounded historical/read provenance.',evidence=[inspection['path']+' SHA256 '+inspection['sha256']],current_summary='Accepted currentR8 synthesis; sameIMPL positive-stage required reading complete. Genuine current admission/checkpoints/NEW release still required before4affected native/fulltyped operations and actualstop. SameRB/finalnegative/restoration/resource gates and all33/34/9 remain.',next_step='Observe actual read commit; hold stable revision for genuine current public owner admission/snapshot/checkpoints and NEW positive-only release. Preserve raw prior read preimage separately.'))
print(json.dumps({'inspection':inspection,'request':request,'references':len(refs),'raw_read_preimage':pr}),flush=True)
