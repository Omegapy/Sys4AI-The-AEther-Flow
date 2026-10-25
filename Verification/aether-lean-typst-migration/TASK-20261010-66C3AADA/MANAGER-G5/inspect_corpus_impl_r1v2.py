from operate import *
import copy, datetime
W=ROOT/'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/work/G5-CORPUS-IMPL/r1v2'
def keep(name,data):
 p=BASE/name
 with p.open('x') as f:json.dump(data,f,indent=2);f.write('\n')
 return ref(str(p.relative_to(ROOT)))
def rr(p):return ref(str(p.relative_to(ROOT)))
s=state();assert s['revision']==880 and s['orchestration']['writer']=='/root/migration_manager_g5'
h=json.loads((W/'implementation-handoff.json').read_text());assert rr(W/'implementation-handoff.json')['sha256']=='9b487f722918cf55b39a7459591d2802d87fbc47ee0fad6cab836d46b9a625e8'
a=s['orchestration']['assignments']['G5-CORPUS-IMPL'];assert a['acceptance_id']==h['acceptance_id']=='G5-ACCEPTANCE-CORPUS-R1-V2'
base=s['orchestration']['subtasks']['CORPUS-INVENTORY']['baseline'];assert [x['criterion'] for x in h['criteria']]==base['criteria']
old=json.loads((W/'migration-map-preimage-exact.json').read_text());new=json.loads((ROOT/'Research/lean-migration-map.json').read_text());assert rr(ROOT/'Research/lean-migration-map.json')=={k:v for k,v in h['map'].items() if k!='bytes'}
assert (ROOT/'Research/lean-migration-map.json').read_bytes()==(W/'migration-map-successor.json').read_bytes()
changed={k for k in old if old[k]!=new[k]};assert changed=={'inventory_format','status','owner','formalization_status','claim_inventory_status','documents'}
for x,y in zip(old['documents'],new['documents']):
 assert all(y[k]==v for k,v in x.items()) and set(y)-set(x)=={'corpus_inventory_proposal'}
assert len(new['documents'])==9 and new['corpus_inventory']['parallel_execution_authorized'] is False
post=json.loads((W/'post-publication-validation.json').read_text());assert post['status']=='passed';refs={}
def walk(v):
 if isinstance(v,dict):
  if isinstance(v.get('path'),str) and isinstance(v.get('sha256'),str):refs[(v['path'],v['sha256'])]={'path':v['path'],'sha256':v['sha256']}
  for x in v.values():walk(x)
 elif isinstance(v,list):
  for x in v:walk(x)
walk(h);walk(post['reference_manifest']);walk(json.loads((W/'final-preservation-observation.json').read_text()))
size=0
for r in refs.values():
 p=ROOT/r['path'];b=p.read_bytes();assert hashlib.sha256(b).hexdigest()==r['sha256'],r;size+=len(b)
checkpoints=[]
for r in h['collaboration_checkpoints']:
 q=json.loads((ROOT/r['path']).read_text());v=json.loads(q['stdout']);assert q['exit_code']==0 and not q['stderr'] and v['remaining']==0
 checkpoints.append({'reference':r,'exit_code':q['exit_code'],'returned':v['returned'],'remaining':v['remaining'],'message_ids':[i['message']['message_id'] for i in v['items']],'reported_reading':[i['reported_reading'] for i in v['items']]})
ps=subprocess.run(['ps','-p','97783','-o','pid=,ppid=,stat=,command='],capture_output=True,text=True);assert ps.returncode==1 and not ps.stdout.strip()
completed='7of9 completed the accepted inventory integration.\n\n- [Live map](/Volumes/P-SSD/AngryOwl/Sys4AI/Projects/Sys4AI-The-AEther-Flow/Research/lean-migration-map.json): `a1a65a952063f63aeb4b54cca69ab4c78a544d0846b04e64cf790ca46a05dd5a`\n- [Implementation handoff](/Volumes/P-SSD/AngryOwl/Sys4AI/Projects/Sys4AI-The-AEther-Flow/Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/work/G5-CORPUS-IMPL/r1v2/implementation-handoff.json): `9b487f722918cf55b39a7459591d2802d87fbc47ee0fad6cab836d46b9a625e8`\n\nAll three criteria are evidenced for this finite installation. Post-write checks passed for 138 claims, 220 source requirements, 452 dependency summaries, 2,327 pointers, 64 homes, and ten packets. All nine original document records and the exact map preimage are preserved.\n\nTwo checker-assumption failures and their corrections remain recorded. No scientific source, proof, PDF, Task, or Git changes occurred.\n\nAll owned processes and writes stopped. Finalization exited 0; PID 97783 was observed absent. Manager verification of original014 remains pending.'
terminal=keep('corpus-IMPL-r1v2-terminal-observation.json',{'at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'receipt':{'tool':'collaboration.list_agents','result':{'agents':[{'agent_name':'/root/migration_manager_g5/corpus_impl','agent_status':{'completed':completed}}]}},'handoff':rr(W/'implementation-handoff.json'),'final_writer':{'pid':97783,'manager_observed_ps_returncode':ps.returncode,'stdout':ps.stdout,'stderr':ps.stderr,'owner_reported_exit_code':0,'attribution':'Actual native final reported successful finalization; manager independently observed PID absent. Absence alone does not infer exit code.'},'writes_stopped':True})
ir=keep('corpus-manager-IMPL-r1v2-inspection.json',{'kind':'current_exact_inventory_implementation_inspection','status':'passed','at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'task_revision':880,'handoff':rr(W/'implementation-handoff.json'),'terminal_observation':terminal,'map':rr(ROOT/'Research/lean-migration-map.json'),'preimage':rr(W/'migration-map-preimage-exact.json'),'diff':rr(W/'migration-map.diff'),'publication':h['publication'],'criteria':[{'criterion':x['criterion'],'disposition':'passed','evidence':x['evidence']} for x in h['criteria']],'manager_observations':['Read complete final handoff, implementation v4 source including publication sequence and exact semantic map delta.','Every old field in all nine document rows and order preserved; only one proposed inventory packet field added per document.','All other original operational/family/source-boundary values remain exact except explicit current format/status/owner/inventory status fields; original G2 owner remains in exact preimage.','Independent exact reference reopening covers final direct refs, full actual postpublication reference manifest and prior own preservation; no arbitrary historical Task JSON recursion.','The checker corrections preserve accepted source/data bytes: optional dependency_edges omission limited to M01/M02/M03 provenance rows; two group/refinement sets retain distinct meaning and equal prerequisite closure. No scientific equivalence certificate is inferred.','Earlier manager whole-data and original senior/reviewer semantic/all-page observations remain attributed; this installation adds no new proof or PDF run.'],'reference_check':{'distinct_references':len(refs),'bytes':size,'mismatches':[],'refs':list(refs.values())},'postpublication_checks':post['checks'],'four_checkpoints':checkpoints,'notice_disposition':'The preserved D02 finding remains visible with reported_reading false. Existing actual seven-target manager assessment is separate; obtain fresh manager checkpoint and current result disposition before verification.','failures_preserved':h['actual_failures_preserved'],'limits':h['read_limits'],'full_scope':h['retained_scope']})
print(json.dumps({'inspection':ir,'terminal':terminal,'refs':len(refs),'bytes':size,'criteria':3}),flush=True)
