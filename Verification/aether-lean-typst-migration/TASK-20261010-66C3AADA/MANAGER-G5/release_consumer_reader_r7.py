from team import *
W=BASE.parent/'work/G5-DELIVERY-CHECK/reader-r7';seen={}
def check(r):
 b=(ROOT/r['path']).read_bytes();assert hashlib.sha256(b).hexdigest()==r['sha256'],r['path'];seen[r['path']]={'path':r['path'],'sha256':r['sha256'],'bytes':len(b)};return b
def read(r):return json.loads(check(r))
def walk(v):
 if isinstance(v,dict):
  if isinstance(v.get('path'),str) and isinstance(v.get('sha256'),str):check(v)
  else:
   for x in v.values():walk(x)
 elif isinstance(v,list):
  for x in v:walk(x)
s=state();assert s['revision']==1462 and s['status']=='open';tr=ref(TASKDIR/'task.json');a=s['orchestration']['assignments']['G5-DELIVERY-CHECK'];assert a['round']==7 and a['state']=='active'
packet=read(ref(BASE/'consumer-reader-r7-input-packet.json'));assert a['context']==packet['context'];walk(packet['context'])
stager=ref(W/'admission-stage-result.json');assert stager['sha256']=='028eb70c4c40f34574dd2a2b4d6870c601823080f6ef44f82f3cd34b39c83a23';stage=read(stager);walk(stage)
assert stage['status']=='current_admission_and_checkpoints_passed' and stage['native_attempts']==[] and stage['no_manifest_or_native_preparation'] and stage['awaiting_NEW_release']
ad=read(stage['admission']);walk(ad);assert ad['status']=='admitted' and ad['task_revision']==1462 and ad['helper_profile']=='current' and check(ad['snapshot'])==check(tr)
assert ad['actual_write_grants']==a['fit']['writes']==[str(W.parent.relative_to(ROOT))]
rt=read(stage['runtime_consumption']);walk(rt);assert rt['status']=='qualified_current_consumer' and rt['native_attempts']==[] and rt['binding']==ad['binding']
sep=read(stage['qualification_separation']);assert sep['actual_grants']==ad['actual_write_grants'] and sep['overlap']==[] and sep['checked_paths']==60
metadata={rt['runtime']['path']:rt['runtime']}
def collect(v):
 if isinstance(v,dict):
  if isinstance(v.get('path'),str) and isinstance(v.get('sha256'),str):
   rr={k:v[k] for k in ['path','sha256']};assert metadata.get(rr['path'],rr)==rr;metadata[rr['path']]=rr
  for x in v.values():collect(x)
 elif isinstance(v,list):
  for x in v:collect(x)
collect(rt['selected'])
for rr in sep['loaded_records']:collect(read(rr))
assert list(metadata.values())==sep['all_contained_reference_paths'] and len(metadata)==60
for rr in metadata.values():
 p=ROOT/rr['path'];assert all(p!=ROOT/g and not p.is_relative_to(ROOT/g) for g in ad['actual_write_grants'])
# The real runtime(binding) reader supplies linked semantics; no repeated inventory traversal or native operation here.
items=None
for cr in stage['checkpoints']:
 cp=read(cr);assert cp['remaining']==0 and cp['total']==cp['returned_total']==5
 current=[];offset=0
 for pgref in cp['pages']:
  pg=read(pgref);assert pg['exit_code']==0 and pg['stderr']=='';d=pg['result'];assert d['offset']==offset and d['checkpoint']=='609fe66ea361ab3fc0d5bc4231e82de919dc19dc9c8e8b0a57cc3ffd836c5d6b';offset+=d['returned'];current+=d['items']
 assert offset==len(current)==5 and d['remaining']==0
 for item in current:assert read(item['source'])['payload']==item['message']
 if items is not None:assert items==current
 items=current
pending=read(stage['pending']);assert pending['exit_code']==0 and pending['stderr']=='' and pending['result']=={'persistence_is_delivery':False,'remaining':0,'requests':[],'wake':False}
termref=ref(W/'admission-stage-terminal.json');term=read(termref);assert term['stage']==stager and term['exec_session_id']==16984 and term['exit_code']==0 and term['terminal_chunk_id']=='af8745' and term['observed_terminal'] and term['pending_handles']==[]
add=read(term['reading_addendum']);walk(add);assert add['actual_linked_semantic_validation']==stage['runtime_consumption'] and [x['source'] for x in add['collaboration']['visible']]==[x['source'] for x in items]
assert sum(not x['retained_round6_source'] for x in add['collaboration']['visible'])==1 and not any(x['response_required'] for x in add['collaboration']['visible'])
prior=read(stage['prior_own_files']);assert prior['count']==len(prior['files'])==251
inspection={'status':'passed','task_revision':1462,'task_snapshot':ad['snapshot'],'stage':stager,'terminal':termref,'reading_addendum':term['reading_addendum'],'required_read_inspection':ref(BASE/'consumer-reader-r7-read-inspection.json'),'context_count':79,'qualification_paths':60,'qualification_nonoverlap_reconstructed':True,'current_public_runtime_seconds':rt['seconds'],'current_admission_seconds':ad['seconds'],'actual_outer_terminal':{'session_id':16984,'initial_chunk':'01794c','terminal_chunk':'af8745','exit_code':0,'pid':6840},'receipt_writer':{'pid':6915,'terminal_chunk':'7b11dc','exit_code':0,'attribution':'Actual same-owner tool return reported separately.'},'checkpoint_messages':5,'checkpoint_reading':'Five exact bodies/requests/limitations read e23583 after overlong6e0b59; four unchanged historical versions plus new manager R6 handoff. Full addendum/terminal/admission6a3b1e and complete stage source0eb0cd. Historical sender uncertainty remains, no new request inferred.','reference_count':len(seen),'reference_bytes':sum(x['bytes'] for x in seen.values()),'references':list(seen.values()),'prior_own_inventory':stage['prior_own_files'],'prior_preservation_scope':'Actual stage verified all251 prior files before return; manager binds that exact inventory here without a duplicate whole prior-file traversal. Current final preservation remains required.','native_calls':0,'full_delivery_freshness_run':False,'release_eligible':True}
ip=save('consumer-reader-r7-admission-inspection.json',inspection)
release={'kind':'new_substantive_release','status':'released','assignment':'G5-DELIVERY-CHECK','native_id':a['native_id'],'generation':5,'execution':'EXEC-LEAN-TYPST-20261010','round':7,'task_revision':1462,'task_snapshot':ad['snapshot'],'contract':packet['contract'],'baseline':packet['baseline'],'input_packet':ref(BASE/'consumer-reader-r7-input-packet.json'),'inspection':ref(ip),'instructions':ref(BASE/'consumer-reader-r7-conditional-instructions.md'),'writes':a['fit']['writes'],'authorized_work':'Perform the contracted own R6 exact source/manifest/process/page/accepted-record applicability checks and genuine current public delivery freshness. Use the original retained producer binding where the API requires it and own current admission/qualification separation where required. Retain unchanged real R6 native and page observations honestly; no new execution attribution. Return original three criteria, complete current record and preservation, final checkpoints, actual writer/terminal evidence, then stop.','limits':'All original limits and scientific duties unchanged. No installed/profile/source/Research/Task/Plan/Git write, new native/render/qualification/promotion merely for round bookkeeping, private science-disabled path, stale-reference waiver or broader scientific validation. An actual affected API refusal is preserved and routed before unsupported correction.','stopping_condition':'Compact exact current three-criterion engineering handoff and actual stopped helpers/writers, or first concrete unsupported owner boundary.'}
rp=save('consumer-reader-r7-substantive-release.json',release);assert ref(TASKDIR/'task.json')==tr
print(json.dumps({'inspection':ref(ip),'release':ref(rp),'refs':len(seen),'bytes':inspection['reference_bytes'],'task_revision':1462}),flush=True)
