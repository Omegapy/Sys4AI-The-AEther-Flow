from operate import *
import copy,datetime
W=ROOT/'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/work/G5-CORPUS-IMPL/round2'
def rr(p):return ref(str(p.relative_to(ROOT)))
def load(p):return json.loads(p.read_bytes())
def keep(name,v):
 p=BASE/name
 with p.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
 return rr(p)
s=state();assert s['revision']==1019 and s['orchestration']['writer']=='/root/migration_manager_g5'
h=load(W/'implementation-handoff.json');assert rr(W/'implementation-handoff.json')['sha256']=='fa681b1df8f3e2e7ed365630e757bf8147552cc28e8b67579406d84cad27d421'
a=s['orchestration']['assignments']['G5-CORPUS-IMPL'];assert a['state']=='active' and a['acceptance_id']==h['acceptance_id']=='G5-ACCEPTANCE-CORPUS-R2'
assert [x['criterion'] for x in h['criteria']]==s['orchestration']['subtasks']['CORPUS-INVENTORY']['baseline']['criteria']
old=load(W/'migration-map-preimage-exact.json');new=load(ROOT/'Research/lean-migration-map.json');syn=load(ROOT/h['accepted_synthesis']['path']);ic=load(ROOT/syn['implementation_contract']['path'])
assert (ROOT/'Research/lean-migration-map.json').read_bytes()==(W/'migration-map-successor.json').read_bytes()
assert rr(ROOT/'Research/lean-migration-map.json')['sha256']==h['map']['sha256']
expected=copy.deepcopy(old)
def at(v,p):
 for x in p.lstrip('/').split('/'):
  x=x.replace('~1','/').replace('~0','~');v=v[int(x)] if isinstance(v,list) else v[x]
 return v
for row in ic['reference_substitutions']:
 assert at(expected,row['pointer'])==row['expected'] and at(new,row['pointer'])==row['proposed']
 pre,key=row['pointer'].rsplit('/',1);parent=at(expected,pre);parent[int(key) if isinstance(parent,list) else key]=row['proposed']
assert len(ic['reference_substitutions'])==22 and new['documents']==expected['documents'] and len(new['documents'])==9
assert {k:v for k,v in old['owner'].items() if k!='baseline'}=={k:v for k,v in new['owner'].items() if k!='baseline'}
assert new['owner']['baseline']==a['baseline']
ci=expected['corpus_inventory'];ci['version']=load(ROOT/syn['selected_inventory']['path'])['version']
for k in ['material_dispositions','implementation_contract']:ci[k]=syn[k]
for k,v in [('current_evidence_lineage','evidence_lineage'),('current_candidate_crosswalk','both_candidate_claim_crosswalk'),('current_consumer_routes','consumer_routes'),('current_plan_context','current_plan_context'),('current_reader_applicability','reader_applicability'),('current_semantic_assessment','semantic_assessment')]:ci[k]=syn[v]
ci['current_synthesis']=h['accepted_synthesis'];assert ci==new['corpus_inventory']
assert new['provenance']['acceptance_id']==h['acceptance_id'] and new['provenance']['accepted_synthesis']==h['accepted_synthesis']
assert new['provenance']['contract']==h['contract'] and new['provenance']['release']==h['release']
assert new['round2_predecessor']['exact_copy']==h['immediate_predecessor']
assert {k:v for k,v in expected.items() if k not in {'owner','provenance','corpus_inventory'}}=={k:v for k,v in new.items() if k not in {'owner','provenance','corpus_inventory','round2_predecessor'}}
post=load(W/'post-publication-validation.json');assert post['status']=='passed' and post['phase']=='post_publication'
refs={}
def walk(v):
 if isinstance(v,dict):
  if isinstance(v.get('path'),str) and isinstance(v.get('sha256'),str):refs[(v['path'],v['sha256'])]={'path':v['path'],'sha256':v['sha256']}
  for x in v.values():walk(x)
 elif isinstance(v,list):
  for x in v:walk(x)
for v in [h,post['reference_manifest'],load(W/'final-preservation.json'),load(W/'prior-files.json')]:walk(v)
size=0
for r in refs.values():
 p=ROOT/r['path'];b=p.read_bytes();assert hashlib.sha256(b).hexdigest()==r['sha256'],r;size+=len(b)
checks=[]
for r in h['provider_scope_and_checkpoints']['four_participant_checkpoints']:
 q=load(ROOT/r['path']);v=json.loads(q['stdout']);assert q['exit_code']==0 and not q['stderr'] and v['remaining']==0
 assert [i['message']['message_id'] for i in v['items']]==['G5-CORPUS-IMPL.impl_d02_status_r1']
 checks.append({'reference':r,'exit_code':0,'returned':v['returned'],'remaining':0,'message_ids':[i['message']['message_id'] for i in v['items']]})
q=load(W/'checkpoint-final-pending.json');assert q['exit_code']==0 and not q['stderr'] and json.loads(q['stdout'])['requests']==[]
for name in ['stage','publication']:
 q=load(W/(name+'-execution.json'));assert q['exit_code']==0 and not q['stderr']
 for k in ['wrapper_pid','helper_pid']:assert isinstance(q[k],int)
terminal_pids=[90887,90888,90889,90898,91162,91163,91164,91206,91207,91227,91229,91232,91294]
p=subprocess.run(['ps','-p',','.join(map(str,terminal_pids)),'-o','pid=,ppid=,stat=,command='],capture_output=True,text=True);assert p.returncode==1 and not p.stdout.strip()
completed='7of9 completed the exact round-two map update.\n\n- [Live map](/Volumes/P-SSD/AngryOwl/Sys4AI/Projects/Sys4AI-The-AEther-Flow/Research/lean-migration-map.json): `df3f2ff6ecc4f2c7a619739756cb960cfe2e9b04ec1206ec4c084a387ed0fe9a`\n- [Final handoff](/Volumes/P-SSD/AngryOwl/Sys4AI/Projects/Sys4AI-The-AEther-Flow/Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/work/G5-CORPUS-IMPL/round2/implementation-handoff.json): `fa681b1df8f3e2e7ed365630e757bf8147552cc28e8b67579406d84cad27d421`\n\nAll three installation criteria are evidenced. Post-write checks passed for 411 exact references, all 452 dependency summaries, 16 additional consumer relations, and nine document identities. Both map predecessors, 46 prior own files, and both exposure incidents with their uncertainties remain preserved.\n\nNo new implementation failure, scientific source change, native job, or long reader run occurred. All owned processes and writes stopped; final serializer PID 91294 was observed absent.\n\nManager verification of original014 remains pending.'
term=keep('corpus-IMPL-round2-terminal-observation.json',{'at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'receipt':{'tool':'collaboration.list_agents','result':{'agents':[{'agent_name':'/root/migration_manager_g5/corpus_impl','agent_status':{'completed':completed}}]}},'handoff':rr(W/'implementation-handoff.json'),'real_worker_stop_report':h['process_and_write_stop'],'manager_ps':{'pids':terminal_pids,'exit_code':p.returncode,'stdout':p.stdout,'stderr':p.stderr},'attribution':'Actual native completed return and owner stopped-write declaration observed directly. Stage/publication/final-checkpoint actual exit0 records are retained. The final serializer separate tool chunk/exit is not named in the delivered return; no exit code is inferred from PID absence. No active owner or helper is observed.','writes_stopped':True})
rf=keep('corpus-manager-IMPL-round2-reference-check.json',{'references':list(refs.values()),'count':len(refs),'bytes':size,'mismatches':[]})
ir=keep('corpus-manager-IMPL-round2-inspection.json',{'kind':'current_exact_inventory_implementation_inspection','status':'passed','task_revision':1019,'handoff':rr(W/'implementation-handoff.json'),'terminal_observation':term,'map':rr(ROOT/'Research/lean-migration-map.json'),'preimage':h['immediate_predecessor'],'original_preimage':h['original_baseline_predecessor'],'diff':h['finite_diff'],'criteria':[{'criterion':x['criterion'],'disposition':'passed','evidence':x['reason']} for x in h['criteria']],'reference_check':rf,'postpublication_checks':post['checks'],'checkpoints':checks,'capture_provenance_addendum':h['provider_scope_and_checkpoints']['capture_provenance_addendum'],'manager_observations':['Full handoff, complete implementation checker and finite diff read; all intended metadata and 22 reference replacements checked against exact accepted contract and live map.','All nine document rows match the accepted reference-only successor; all other old fields and original predecessor retained. Current owner baseline/acceptance/lineage reflects real distinct implementer.','All saved post-write references, direct handoff refs and prior own files independently rehashed. Complete semantic data and relation checks are actual worker evidence, with prior manager/current senior review retained; no duplicate long public or native reader executed.','Both separate exposure incidents and unknowns remain attributable; no pristine-context or new proof claim.','Current raw Task capture is distinguished from genuine public collaboration calls and their current producer/input checks.','The historical D02 notice remains visible; current result disposition will bind actual installed data before verification.'],'publication_limits':h['publication_limits'],'remaining_scope':h['remaining_scope']})
assert state()['revision']==1019
print(json.dumps({'inspection':ir,'terminal':term,'reference_check':rf,'count':len(refs),'bytes':size}),flush=True)
