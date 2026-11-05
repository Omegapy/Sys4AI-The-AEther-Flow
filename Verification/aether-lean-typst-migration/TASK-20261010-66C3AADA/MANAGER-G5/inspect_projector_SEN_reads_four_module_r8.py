from team import *
raw=(TASKDIR/'task.json').read_bytes();s=json.loads(raw);assert s['revision']==1303;a=s['orchestration']['assignments']['G5-PROJECTOR-SEN'];ap=TASKDIR/'artifacts/orchestration/work/G5-PROJECTOR-SEN/round8/read-acknowledgement.json';ar=ref(ap);assert ar['sha256']=='852a55054340c00b656296d48d15efb7f2168375c0e04465e90e39de935e2fd1';ack=json.loads(ap.read_bytes())
assert ack['round']==8 and ack['native_id']==a['native_id'] and ack['assignment_id']==a['assignment_id'] and ack['generation']==5 and ack['task_revision_observed']==1303
assert ack['context']==a['context'] and ack['baseline']['sha256']==a['baseline'] and ack['role']==a['role']
complete=ack['fresh_complete']+ack['retained_exact_complete'];full={x['path']:x['sha256'] for x in complete}
assert all(full.get(x['path'])==x['sha256'] for x in a['context'])
contract=json.loads((ROOT/ack['contract']['path']).read_bytes());assert set(contract['required_reads'])<=set(full)
assert not ack['required_read_gaps'] and not ack['integrity_checks']['mismatches']
assert all(ack['before_release_operations'][k]==0 for k in ['canonical_mutations','scientific_validators','native_operations','board_calls','substantive_synthesis_writes','nested_agents'])
assert ack['before_release_operations']['current_Foundations_bodies_read'] is False
refs={}
def collect(v):
 if isinstance(v,dict):
  if isinstance(v.get('path'),str) and isinstance(v.get('sha256'),str):refs[(v['path'],v['sha256'])]={k:v[k] for k in ['path','sha256']}
  for x in v.values():collect(x)
 elif isinstance(v,list):
  for x in v:collect(x)
collect(ack);collect(ar)
common=json.loads((BASE/'inputs-G5-PROJECTOR-round8.json').read_bytes());material=json.loads((BASE/'projector-four-module-r8-senior-material-context.json').read_bytes())
assert all((x['path'],x['sha256']) in refs for x in common['selected_inputs']+material['material_refs'])
for r in refs.values():assert ref(r['path'])==r
role=a['role'];assert full[role['agents_path']]==role['agents_sha256'] and full[role['role_path']]==role['role_sha256']
assert (TASKDIR/'task.json').read_bytes()==raw
# Actual Task bytes remain unchanged during the finite exact-input read inspection.
def keep(n,v):
 p=BASE/n
 with p.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
 return ref(p)
inspection=keep('projector-SEN-four-module-round8-read-inspection.json',dict(status='passed_for_required_read_commit',task_revision=1303,assignment=a['assignment_id'],baseline=a['baseline'],acknowledgement=ar,actual_writer_terminal={'chunk_id':'ff86aa','exit_code':0,'observation_source':'actual_originating_owner_message'},references=list(refs.values()),reference_count=len(refs),bytes=sum((ROOT/x['path']).stat().st_size for x in refs.values()),mismatches=[],coverage={'direct_contexts':len(a['context']),'fresh_complete':len(ack['fresh_complete']),'retained_complete':len(ack['retained_exact_complete']),'selected_hash_coverage':len(common['selected_inputs']),'material_hash_coverage':len(material['material_refs'])},inspection='Complete current acknowledgement semantic/provenance fields and fresh/retained/bounded/deferred lists inspected eaaee7/0a024a; exact context and hash-only reference arrays programmatically covered and rehashed. All required role/guidance and direct17 contexts have actual reported full/fresh-or-retained reading. Detailed raw exports/native/runtime/current page reading stays explicit before-use, not credited by hash. No scientific acceptance/native work inferred.',deferred_before_use=ack['deferred_before_use'],disclosures=ack['source_exposure'],role_reads={k:role[k] for k in ['agents_sha256','role_sha256']}))
request=keep('projector-SEN-four-module-round8-reads-request.json',dict(label='projector-SEN-four-module-round8-reads',kind='assignment.reads',data={'assignment_id':a['assignment_id'],'role_reads':{'agents_sha256':role['agents_sha256'],'role_sha256':role['role_sha256'],'evidence':'Actual same-SEN acknowledgement '+ar['sha256']+' and manager inspection '+inspection['sha256']+' support complete required role/contract/common/current candidates/reviews/material reading, with17contexts/52selected/23material hashes exact and truthful45fresh/14retained full reads. Lower evidence/code/page before-use duties remain; no scientific/native work or substantive release yet.'}},summary='Record same senior exact current required reading with retained provenance and bounded before-use limits.',evidence=[inspection['path']+' SHA256 '+inspection['sha256']],current_summary='Original009 current complete candidates and mapped passes registered. Same senior required reads complete; current public admission/checkpoints/NEW release remain. All3criteria/sixfunctions/33requirements/34units/ninepapers retained.',next_step='Observe actual reads terminal, hold current Task stable for same SEN genuine current public scope/snapshot/owner and collaboration checkpoints, then NEW substantive release.'))
print(json.dumps({'inspection':inspection,'request':request,'reference_count':len(refs)}))
