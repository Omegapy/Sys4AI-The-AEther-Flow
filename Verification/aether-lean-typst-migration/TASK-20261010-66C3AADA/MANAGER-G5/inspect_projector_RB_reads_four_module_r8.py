from team import *
s=state();assert s['revision']==1295;a=s['orchestration']['assignments']['G5-PROJECTOR-RB'];w=TASKDIR/'artifacts/orchestration/work/G5-PROJECTOR-RB/round8';ap=w/'read-acknowledgement.json';ar=ref(ap);assert ar['sha256']=='800ea996949c07c893a0d70366376d84d2cb490a726e12270dbef8d964f65a8a';ack=json.loads(ap.read_bytes())
assert ack['round']==8 and ack['native_id']==a['native_id'] and ack['assignment_id']==a['assignment_id'] and ack['generation']==5
assert [x['reference'] for x in ack['direct_context']]==a['context']
common=json.loads((BASE/'inputs-G5-PROJECTOR-round8.json').read_bytes());assert [x['reference'] for x in ack['common_selected_inputs']]==common['selected_inputs']
guidance=[x['reference'] for x in ack['guidance']];assert len(guidance)==12
contract=json.loads((ROOT/ack['contract']['path']).read_bytes());assert set(contract['required_reads'])<={x['path'] for x in guidance}
assert ack['hash_counts']['mismatches']==0 and ack['task_revision_observed']==1295 and ack['task_hash_at_read']==hashlib.sha256((TASKDIR/'task.json').read_bytes()).hexdigest()
for k in ['first_assessment_preserved_this_round','substantive_audit_started','public_admission_or_checkpoint_calls','native_calls','draft_builds','canonical_writes','nested_agents']:assert not ack[k]
refs={}
def collect(v):
 if isinstance(v,dict):
  if isinstance(v.get('path'),str) and isinstance(v.get('sha256'),str):refs[(v['path'],v['sha256'])]={k:v[k] for k in ['path','sha256']}
  for x in v.values():collect(x)
 elif isinstance(v,list):
  for x in v:collect(x)
collect(ack);collect(ar)
for r in refs.values():assert ref(r['path'])==r
role=a['role'];guidemap={x['path']:x['sha256'] for x in guidance};assert guidemap[role['agents_path']]==role['agents_sha256'] and guidemap[role['role_path']]==role['role_sha256']
assert ack['model_effort']['effective_model']=='gpt-6-astra' and ack['model_effort']['effective_effort']=='xhigh' and not ack['model_effort']['override']
def keep(n,v):
 p=BASE/n
 with p.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
 return ref(p)
inspection=keep('projector-RB-four-module-round8-read-inspection.json',dict(status='passed_for_required_read_commit',task_revision=1295,assignment=a['assignment_id'],baseline=a['baseline'],acknowledgement=ar,actual_writer_terminal={'chunk_id':'e50281','exit_code':0,'observation_source':'actual_originating_owner_message'},references=list(refs.values()),reference_count=len(refs),bytes=sum((ROOT/x['path']).stat().st_size for x in refs.values()),mismatches=[],coverage={'direct_contexts':11,'selected_hash_coverage':52,'guidance':12,'fresh_nested_evidence':15,'additional_affected_context':3},inspection='All current acknowledgement metadata/provenance and reading-coverage fields inspected; selected middle28-39 recovered after an oversized display. Exact ordered11 contexts/52 selected inputs match canonical current bindings; all immediate refs rehashed. Retained read scope is not promoted to complete semantic coverage. Fresh code is explicitly bounded; the6667-name array and raw/typed/native-policy/PDF checks remain actual before-use audit duties. No first assessment, current audit pass or native qualification inferred.',before_use_limits=ack['before_use_limits'],exposure_disclosure=ack['exposure_disclosure'],role_reads={k:role[k] for k in ['agents_sha256','role_sha256']}))
request=keep('projector-RB-four-module-round8-reads-request.json',dict(label='projector-RB-four-module-round8-reads',kind='assignment.reads',data={'assignment_id':a['assignment_id'],'role_reads':{'agents_sha256':role['agents_sha256'],'role_sha256':role['role_sha256'],'evidence':'Actual same-RB acknowledgement '+ar['sha256']+' and manager inspection '+inspection['sha256']+' bind required current role/contract/common/assigned-candidate/own-prior reading;11contexts/52selected hashes/12guidance and affected nested content inspected, code/large selected array/raw semantic/page before-use limits preserved. No current audit, native work, first assessment or pass.'}},summary='Record same mapped RB exact current required reading and honest bounded-before-use limits.',evidence=[inspection['path']+' SHA256 '+inspection['sha256']],current_summary='Original009 current candidate set and both original solver stops are canonical. Same mapped RA/RB reading commits precede stable admitted checkpoints and NEW substantive reviews; full3criteria/sixfunctions/33requirements/34units/ninepapers retained.',next_step='Observe this actual read-commit terminal, then hold stable1296 for current reviewer public admission/checkpoints and new releases.'))
print(json.dumps({'inspection':inspection,'request':request,'reference_count':len(refs)}))
