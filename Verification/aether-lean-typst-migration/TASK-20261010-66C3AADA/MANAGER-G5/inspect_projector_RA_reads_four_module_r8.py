from team import *
s=state();assert s['revision']==1294;a=s['orchestration']['assignments']['G5-PROJECTOR-RA'];w=TASKDIR/'artifacts/orchestration/work/G5-PROJECTOR-RA/round8';ap=w/'read-acknowledgement.json';ar=ref(ap);assert ar['sha256']=='16f1210a3ff1b2c20904de1989df8eaf7bdce4385b0851f4a0241757e7fd5c96';ack=json.loads(ap.read_bytes())
assert ack['round']==8 and ack['native_identity']==a['native_id'] and ack['assignment_id']==a['assignment_id'] and ack['generation']==5
assert ack['current_own_assignment_projection']['fields']['context']==a['context']
assert ack['ordered_context_hashes']==[x['sha256'] for x in a['context']]
ctx=ack['fresh_complete_direct_context_reads']+ack['retained_complete_direct_context_reads'];assert {tuple(x.items()) for x in ctx}=={tuple(x.items()) for x in a['context']}
common=json.loads((BASE/'inputs-G5-PROJECTOR-round8.json').read_bytes());assert [x['reference'] for x in ack['selected_inputs_byte_hash_coverage']]==common['selected_inputs']
guidance=ack['fresh_complete_guidance_reads']+ack['retained_complete_guidance_reads'];assert len(guidance)==16
contract=json.loads((ROOT/ack['contract']['path']).read_bytes());assert set(contract['required_reads'])<={x['path'] for x in guidance}
assert ack['read_failure_or_mismatch']==[] and ack['stop_state']['active_handles']==[]
assert all(ack['actions'][k]==0 for k in ['board_posts','candidate_or_draft_writes','canonical_writes','collaboration_checkpoint_calls','native_calls','nested_agents','public_admission_calls','substantive_audit_calls'])
refs={}
def collect(v):
 if isinstance(v,dict):
  if isinstance(v.get('path'),str) and isinstance(v.get('sha256'),str):refs[(v['path'],v['sha256'])]={k:v[k] for k in ['path','sha256']}
  for x in v.values():collect(x)
 elif isinstance(v,list):
  for x in v:collect(x)
collect(ack);collect(ar)
for r in refs.values():assert ref(r['path'])==r
owned_prior=next(x for x in ack['prior_provenance'] if x['path'].endswith('/review-round7.json'));registered_prior=next(x for x in a['context'] if x['path'].endswith('G5-PROJECTOR-RA-R7-REVIEW.json'));assert owned_prior['sha256']==registered_prior['sha256'] and (ROOT/owned_prior['path']).read_bytes()==(ROOT/registered_prior['path']).read_bytes()
role=a['role'];guidemap={x['path']:x['sha256'] for x in guidance};assert guidemap[role['agents_path']]==role['agents_sha256'] and guidemap[role['role_path']]==role['role_sha256']
def keep(n,v):
 p=BASE/n
 with p.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
 return ref(p)
inspection=keep('projector-RA-four-module-round8-read-inspection.json',dict(status='passed_for_required_read_commit',task_revision=1294,assignment=a['assignment_id'],baseline=a['baseline'],acknowledgement=ar,actual_writer_terminal={'chunk_id':'347b9f','exit_code':0,'observation_source':'actual_originating_owner_message'},references=list(refs.values()),reference_count=len(refs),bytes=sum((ROOT/x['path']).stat().st_size for x in refs.values()),mismatches=[],coverage={'direct_contexts':11,'fresh_complete_contexts':6,'retained_complete_contexts':5,'selected_hash_coverage':52,'guidance':16},inspection='Complete current acknowledgement semantic/provenance fields and all array coverage inspected. Direct read contexts cover exact current assignment; selected52 references match exact common packet, all direct hashes pass. Own R7 canonical review bytes equal authored retained review. Current lower evidence, changed code, complete typed/raw/operative audit and pages remain explicitly before-use substantive duties, not credited by hashes. Current assigned proposal has been read by its mapped reviewer; no current first assessment or pass inferred.',deferred_before_use=ack['deferred_before_use'],disclosures=ack['scope_disclosures'],role_reads={k:role[k] for k in ['agents_sha256','role_sha256']}))
request=keep('projector-RA-four-module-round8-reads-request.json',dict(label='projector-RA-four-module-round8-reads',kind='assignment.reads',data={'assignment_id':a['assignment_id'],'role_reads':{'agents_sha256':role['agents_sha256'],'role_sha256':role['role_sha256'],'evidence':'Actual same-RA acknowledgement '+ar['sha256']+' and manager inspection '+inspection['sha256']+' support exact required role/contract/common/assigned-candidate/own-prior reading. All11contexts/52selected hashes/16guidance current; explicit lower evidence/code/page before-use duties remain, with honest retained/fresh limits. No current audit, native work, first assessment or pass.'}},summary='Record same mapped RA current required reading and explicit deferred-before-use limits.',evidence=[inspection['path']+' SHA256 '+inspection['sha256']],current_summary='Original009 current candidates registered; same RA/RB required-read phase, three criteria/six functions and all33/34/ninepaper scope preserved. No substantive reviewer release or first-assessment barrier yet.',next_step='Observe this actual read commit; complete RB reading commit, then stable current admission/checkpoints and NEW substantive review release.'))
print(json.dumps({'inspection':inspection,'request':request,'reference_count':len(refs)}))
