"""Bounded current source and actual terminal inspection; no native replay."""
from team import *
s=state();assert s['revision']==1079
w=BASE.parent/'work/G5-PUBLICATION-INPUTS/round6';a=s['orchestration']['assignments']['G5-PUBLICATION-INPUTS'];st=s['orchestration']['subtasks']['PUBLICATION-INPUTS']
r=json.loads((w/'result.json').read_bytes());leaf=json.loads((w/'result-leaf.json').read_bytes());terminal=json.loads((w/'final-terminal-receipt.json').read_bytes());c=json.loads((BASE/'contract-G5-PUBLICATION-INPUTS-runtime-r6.json').read_bytes())
assert ref(w/'result.json')['sha256']=='64ae6ca1b0d8f7ea0e4953958b41a64cb47021d88f71af6af687ba28de698ee2'
assert ref(w/'result-leaf.json')['sha256']=='eb13dabaaba2a835e569203b571224c464308ff9469dcd2848b98527f7b57697'
assert ref(w/'final-terminal-receipt.json')['sha256']=='a6df801a5b16e3f0cffd08b82cfba921dfa5165f67ed71a8cd088d2f16de0c64'
assert [x['criterion'] for x in r['criteria']]==c['criteria']==st['baseline']['criteria'] and leaf['criteria']==r['criteria']
assert len(r['changes'])==1 and r['actual_operation_counts']['native']==0 and not r['failures']['current_work_failures']
change=c['installed_change'];before=(ROOT/change['preimage']['path']).read_bytes();after=(ROOT/change['path']).read_bytes();old=json.loads(before)['runtime_selection'];new=json.loads(after)['runtime_selection']
assert after==before.replace(old['path'].encode(),new['path'].encode()).replace(old['sha256'].encode(),new['sha256'].encode())
assert hashlib.sha256(after).hexdigest()==change['postimage_sha256'] and new==ref('control_records/physics/runtime-selection-dependency-v1.json')
assert json.loads((ROOT/old['path']).read_bytes())['typst']==json.loads((ROOT/new['path']).read_bytes())['typst']
refs={}
def collect(v):
 if isinstance(v,dict):
  if isinstance(v.get('path'),str) and isinstance(v.get('sha256'),str):refs[(v['path'],v['sha256'])]={k:v[k] for k in ['path','sha256']}
  for x in v.values():collect(x)
 elif isinstance(v,list):
  for x in v:collect(x)
for n in ['result.json','result-leaf.json','adoption.json','source-applicability.json','source-applicability-preflight.json','execution-terminals.json','final-terminal-receipt.json','admission-checkpoint-observation.json','admission-checkpoint-receipt.json']:
 collect(ref(w/n));collect(json.loads((w/n).read_bytes()))
# Every listed current reference is checked; explicit historical live-path scalars are paired with immutable copies in the source records.
for rr in refs.values():assert ref(rr['path'])==rr,rr
originals=json.loads((w.parent/'preserved-before.json').read_bytes())['files'];assert len(originals)==22
copies=json.loads((w.parent/'round3/preservation-before.json').read_bytes())['pilot_inputs'];assert len(copies)==42
for rr in originals+[x['preserved'] for x in copies]:assert ref(rr['path'])==rr;collect(rr)
assert (TASKDIR/'task.json').read_bytes()==(ROOT/r['retained_admission_provenance']['snapshot']['path']).read_bytes()
ops=json.loads((w/'execution-terminals.json').read_bytes())['actual_outer_tool_returns'];assert len(ops)==5 and all(x['exit_code']==0 and 'session_id' not in x for x in ops)
assert terminal['actual_result_writer_return']['exit_code']==0 and 'session_id' not in terminal['actual_result_writer_return'] and terminal['actual_completed_writer_pid']==14897
assert terminal['owned_child_helpers_joined']==9 and terminal['owned_shells_remaining']==terminal['owned_native_processes']==0
for rr in r['collaboration']['checkpoint_executions']:
 e=json.loads((ROOT/rr['path']).read_bytes());assert e['exit_code']==0 and e['joined']
 for k in ['stdout','stderr']:assert ref(e[k]['path'])==e[k];collect(e[k])
 assert (ROOT/e['stderr']['path']).read_bytes()==b''
d=json.loads((ROOT/r['collaboration']['final_digest']['path']).read_bytes());assert d['returned']==5 and d['remaining']==0
# Board message historical targets retain their original versions; only message bytes, not historical targets, are claimed current here.
for x in d['items']:assert ref(x['source']['path'])==x['source'];collect(x['source'])
no={'native_id':a['native_id'],'receipt':{'tool':'collaboration.list_agents','result':{'agents':[{'agent_name':a['native_id'],'agent_status':'completed'}]}},'observation':'Manager directly observed same publication_inputs completed after its actual final handoff. Result writer 14897 / 518d9b exit0 and later read-only digest check 14926 / 9d8a73 exit0 reported by that native. No owned active handles/writes reported; no extra bookkeeping wake.','final_terminal':ref(w/'final-terminal-receipt.json')}
np=BASE/'publication-runtime-r6-final-native-observation.json'
with np.open('x') as f:json.dump(no,f,indent=2);f.write('\n')
v={'status':'passed','task_revision':1079,'baseline':st['digest'],'round':6,'result':ref(w/'result.json'),'leaf':ref(w/'result-leaf.json'),'native_observation':ref(np),'terminal':ref(w/'final-terminal-receipt.json'),'criteria':r['criteria'],'source_delta':change,'exact_two_field_replacement':True,'original_files':22,'historical_pilot_copies':42,'reference_count':len(refs),'reference_bytes':sum((ROOT/x['path']).stat().st_size for x in refs.values()),'references':list(refs.values()),'mismatches':[],'actual_operation_counts':r['actual_operation_counts'],'inspection':'Full final result and leaf read with truncated historical-ref middle recovered separately; complete preflight/adoption/applicability and exact source diff inspected. Every selected current ref rehashed; explicit historical pins scalar mapped to both immutable preimages. All three original criteria preserved. Actual nine collaboration child returns and five substantive tool terminals checked, result writer exit observed separately; direct current native completion.','historical_limits':'R5 native/page observations retain their original producer/profile identity; no new native/render/qualification/science acceptance. Current source/protected reference identity is not a full new manuscript review.','remaining':r['remaining_owners'],'scope':r['scope']}
p=BASE/'publication-runtime-r6-final-manager-inspection.json'
with p.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
print(json.dumps({'inspection':ref(p),'native_observation':ref(np),'references':len(refs),'bytes':v['reference_bytes']}),flush=True)
