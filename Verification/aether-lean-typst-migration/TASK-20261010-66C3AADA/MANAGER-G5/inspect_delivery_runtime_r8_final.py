"""Bounded delivered-reference and terminal inspection, without producer replay."""
from team import *
s=state(); assert s['revision']==1087
w=BASE.parent/'work/G5-NATIVE-DELIVERY/round8'
st=s['orchestration']['subtasks']['NATIVE-DELIVERY'];a=s['orchestration']['assignments']['G5-NATIVE-DELIVERY']
r=json.loads((w/'result.json').read_bytes());p=json.loads((w/'preservation.json').read_bytes())
assert ref(w/'result.json')['sha256']=='bb5148c01669059577864e720287d3f7eddb3b230ee02c175108f26f4c5c6a28'
assert ref(w/'result-leaf.json')['sha256']=='ddb94688017fe88e5ff5763a7378c854ea136b52ab99cb7fde6b167775ec40ca'
assert [x['criterion'] for x in r['four_criteria']]==st['baseline']['criteria']
assert r['owner']['baseline']==st['digest'] and r['round']==8 and r['native_id']==a['native_id']
assert r['actual_native_calls']==4 and r['pure_native_calls']==0 and r['lifecycle_tests_repeated']==0
assert r['native_boundary_import_campaigns_repeated']==0 and not r['native_qualification_failures']
before=(ROOT/r['source_delta']['preimage']['path']).read_bytes();after=(ROOT/r['source_delta']['path']).read_bytes()
expected=before.replace(b'control_records/physics/runtime-selection-v2.json',b'control_records/physics/runtime-selection-dependency-v1.json').replace(b'9a42303a2cc42821de80153e10e916d94cd9bb5725cc25db3aafd4efb9fd0db2',b'f627588b9b857a3a6444ced5261f87d929ddab958d42649959dacf75218bc525').replace(b'5e2e26fbe6767fd26dc95a922a5fcbebe784e3d32fc7a86691b04fbde1db7439',b'e6210c3bb634d523fe78dc5fed5a57f6d12578f77a4effa000d64fa8461ff1e9')
assert after==expected and hashlib.sha256(after).hexdigest()==r['source_delta']['postimage_sha256']
assert len(p['old_profile_files'])==62 and len(p['new_profile_files'])==21 and p['new_profile_files']==r['new_profile_files']
refs={}
def collect(v):
 if isinstance(v,dict):
  if isinstance(v.get('path'),str) and isinstance(v.get('sha256'),str):refs[(v['path'],v['sha256'])]={k:v[k] for k in ['path','sha256']}
  for x in v.values():collect(x)
 elif isinstance(v,list):
  for x in v:collect(x)
for n in ['result.json','result-leaf.json','guide.md','preservation.json','file-inventory.json','operation-terminals.json','final-current-admission.json','adapter-adoption.json','qualification-result.json','qualification.json','current-reader-result.json','visual-observation.json','read-stage-observation.json','final-checkpoint-execution.json','final-checkpoint-page2-execution.json','final-pending-execution.json']:
 collect(ref(w/n))
 if n.endswith('.json'):collect(json.loads((w/n).read_bytes()))
for rr in refs.values():assert ref(rr['path'])==rr,rr
assert (TASKDIR/'task.json').read_bytes()==(ROOT/r['owner']['admission']['path']).read_bytes()
assert json.loads((w/'final-current-admission.json').read_bytes())['task_revision']==1087
ops=json.loads((w/'operation-terminals.json').read_bytes())
assert not ops['active_exec_handles']
for name,session,terminal in [('adapter_adoption',59736,'905352'),('qualification',1353,'497434'),('pure_reader',11371,'b06b73')]:
 o=ops[name];assert o['exit_code']==0 and o['session']==session and o['terminal']==terminal
assert not r['terminal']['known_exec_handles'] and not r['terminal']['remaining_native_processes'] and not r['terminal']['unknown_descendants']
digests=[]
for n in ['final-checkpoint-execution.json','final-checkpoint-page2-execution.json','final-pending-execution.json']:
 e=json.loads((w/n).read_bytes());assert e['exit_code']==0
 for k in ['stdout','stderr']:assert ref(e[k]['path'])==e[k]
 assert (ROOT/e['stderr']['path']).read_bytes()==b''
 d=json.loads((ROOT/e['stdout']['path']).read_bytes())
 if 'pending' in n:assert d['requests']==[] and d['remaining']==0
 else:digests.append(d)
assert sum(x['returned'] for x in digests)==7 and digests[-1]['remaining']==0
assert all(x['checkpoint']==r['collaboration']['digest'] for x in digests)
for x in digests:
 for item in x['items']:assert ref(item['source']['path'])==item['source'];collect(item['source'])
native={'native_id':a['native_id'],'receipt':{'tool':'collaboration.list_agents','result':{'agents':[{'agent_name':a['native_id'],'agent_status':'completed'}]}},'observed_by':'/root/migration_manager_g5','observation':'Direct current native roster reports same native completed. Its addressed final message reports final writer PID 16804 / tool chunk fa04bd exit 0, no active exec handles, no remaining native children, and writes stopped. This external actual return is separate from the result file written before the writer returned.','actual_writer_return_attribution':{'source':'Native owner addressed message and completed final, received by manager','pid':16804,'chunk_id':'fa04bd','exit_code':0},'result':ref(w/'result.json'),'known_handles':[]}
np=BASE/'delivery-runtime-r8-final-native-observation.json'
with np.open('x') as f:json.dump(native,f,indent=2);f.write('\n')
v={'status':'passed','task_revision':1087,'baseline':st['digest'],'round':8,'result':ref(w/'result.json'),'leaf':ref(w/'result-leaf.json'),'native_observation':ref(np),'criteria':r['four_criteria'],'source_delta':r['source_delta'],'exact_three_reference_replacement':True,'old_profile_files_preserved':62,'new_profile_files':21,'reference_count':len(refs),'reference_bytes':sum((ROOT/x['path']).stat().st_size for x in refs.values()),'references':list(refs.values()),'mismatches':[],'page_native_inspection':ref(BASE/'delivery-runtime-r8-native-page-inspection.json'),'inspection':'Final substantive fields, all four exact criteria, guide, actual operation terminals, final admission and checkpoint outcomes read; repetitive reference arrays machine rehashed. Prior source/native/pure checks and manager direct original-detail sole-page view remain exact. No producer, native run, whole-runtime traversal or unchanged fixture replay.','limits':r['limitations'],'remaining':r['remaining_owners'],'plan_gate':'Original 011 remains active until the distinct current consumer exercises the new combined runtime.'}
out=BASE/'delivery-runtime-r8-final-manager-inspection.json'
with out.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
print(json.dumps({'inspection':ref(out),'native_observation':ref(np),'references':len(refs),'bytes':v['reference_bytes']}),flush=True)
