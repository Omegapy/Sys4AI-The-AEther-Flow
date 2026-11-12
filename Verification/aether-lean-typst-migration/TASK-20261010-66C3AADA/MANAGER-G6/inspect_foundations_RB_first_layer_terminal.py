"""Verify the exact stopped Decomposition review and its independent leaves."""

import hashlib,json,subprocess
from pathlib import Path
from formal_check import _shape,_exact
from records_v2 import owner
from rebind_foundations_first_layer_review import FIRST_LAYER,selected_reviewer
from task_operations import MANAGER,ROOT,TASK,artifact,encoded,keep,read,ref,state
s=state();t=ref(TASK);a=selected_reviewer(s,'RB')
assert s['revision']==1687 and a['state']=='active'
p=Path('Tasks/Task-full-lean-4-and-typst-migration-2026-10-10--66C3AADA/artifacts/orchestration/work/G6-FOUNDATIONS-RB/round6/first-layer-decomposition')
h=ref(p/'first-layer-review-handoff.json')
assert h['sha256']=='879591b67378ec74ac34dbb445a66038ea99dc3cba70a65adb399e77e5cf0849'
load=lambda r:json.loads(read(r))
v=load(h); c=load(ref(MANAGER/'G6-FOUNDATIONS-RB-first-layer-contract.json'))
assert v['status']=='ready_for_originating_implementer_public_proof_gate' and v['observed_task_revision']==1687
assert v['binding']['actor']==a['native_id'] and v['selected_settings']=={'model':'gpt-6.1-sol','effort':'max'}
assert v['accepted_synthesis']==c['accepted_synthesis'] and v['acceptance']==c['acceptance']
assert v['original_mapped_review']==c['original_mapped_review'] and v['original_first_assessment']==c['first_assessment']
assert v['scoped_decisions']=={'new_public_checked_credit':0,'nonvacuity':'approved_independent_two_dimensional_real_witness',
                               'scientific':'approved_four_ordered_pointwise_real_bilinear_theorems'}
handoff=artifact(s,FIRST_LAYER); w=load(handoff)
assert v['coverage']==w['coverage']
packet=w['review_packets']['decomposition']
assert v['target']==packet['theorem_target'] and v['source_model']==packet['source_model']
assert v['theorem_exports_in_target_order']==packet['theorem_exports_in_order'] and len(v['theorem_exports_in_target_order'])==4
for name,scopes in [('scientific_review',{'assumptions','definitions','instances','coercions','origin','domain','noncircularity'}),
                    ('nonvacuity_review',{'admissible_model','hypotheses_satisfied'})]:
 r=v[name]; leaf=load(r)
 _shape(leaf,name); _exact(leaf)
 assert owner(leaf['owner'],current=True,writer_paths=[r['path']])['assignment_id']==a['assignment_id']
 assert leaf['decision']=='approved' and not leaf['recovery_claim'] and set(leaf['scope'])==scopes
 assert leaf['target']==packet['theorem_target'] and leaf['source_model']==packet['source_model']
 assert leaf['exports']==packet['theorem_exports_in_order']
for r in v['canonical_sources_reauthenticated']:read(r)
assert v['current_typed_comparison']['source']==packet['typed_result'] and v['current_typed_comparison']['terminal']==packet['terminal']
assert v['current_typed_comparison']['terminal_record']['ref_from_stopped_handoff']==packet['terminal']
assert load(packet['terminal'])['exit_code']==0
refusal=load(v['initial_inspection_scope_refusal'])
assert 'reference_read_scope' in json.dumps(refusal)
visual=ref(MANAGER/'foundations-first-layer-RB-visual-freshness-r1687.json')
vd=load(visual);d=v['review_draft']
assert d['manifest']==vd['manifest'] and d['pdf']==vd['pdf'] and d['pages_inspected']==[1,2]
assert d['page_previews']==[r['image'] for r in vd['direct_all_page_inspection']]
assert vd['current_owner_reader']['record']==d['local_accepted_record']==d['freshness']['record']
for key in ('pdf','manifest','current_pointer','local_accepted_record','editable_source','freshness_observation'):read(d[key])
final_board=load(v['collaboration']['before_final_handoff'])
board_process=final_board['observed_process']
assert final_board['count']==0 and board_process['exit']==0 and not board_process['stderr']
assert json.loads(board_process['stdout'])['items']==[]
st=v['stopped_evidence']
pids={st['final_writer_pid'],board_process['pid']}
for bucket in ('build_processes_first','build_processes_selected'):
 for rr in st[bucket].values():
  raw=load(rr['ref'])
  assert rr['exit']==raw['exit_code']==0 and raw['status']=='passed'
  assert rr['descendants_terminal'] is rr['terminal_reaped'] is True
  assert raw['remaining_processes']==rr['remaining']==[]
  pids.update(rr['pids'])
def log(thread,predicate):
 path=next(Path('/Users/alex.omegapy/.codex/sessions/2026/11/11').glob(f'*-{thread}.jsonl'))
 with path.open('rb') as f:
  f.seek(max(0,path.stat().st_size-(2<<20))); lines=f.read().splitlines()
 hits=[]
 for line in lines:
  try: rr=json.loads(line)
  except ValueError: continue
  if predicate(rr): hits.append((rr,hashlib.sha256(line).hexdigest()))
 assert len(hits)==1,len(hits)
 return hits[0]
call='call_439432113e534ff38cedfe54b419e64e'
obs, obs_hash=log('01a1cbbd-d550-7bb3-ba1d-9a705137b449',lambda rr:
 rr['type']=='response_item' and rr['payload'].get('type')=='function_call_output' and rr['payload'].get('call_id')==call)
receipt={'tool':'collaboration.list_agents','result':json.loads(obs['payload']['output'])}
row=receipt['result']['agents']
assert len(row)==1 and row[0]['agent_name']==a['native_id'] and set(row[0]['agent_status'])=={'completed'}
assert str(ROOT/h['path']) in row[0]['agent_status']['completed']
wr,wr_hash=log(v['thread'],lambda rr: rr['type']=='event_msg' and rr['payload'].get('turn_id')==v['turn']
    and rr['payload'].get('item',{}).get('id')=='exec-d6eb3150-1162-4c42-be47-dec20d5fa8a8')
cmd=wr['payload']['item']
assert cmd['status']=='completed' and cmd['exit_code']==0 and json.loads(cmd['aggregated_output'])['handoff']==h
pids=sorted(pids)
ps=subprocess.run(['ps','-p',','.join(map(str,pids)),'-o','pid=,ppid=,stat='],capture_output=True,text=True)
assert ps.returncode==1 and not ps.stdout and not ps.stderr
terminal=keep('foundations-first-layer-RB-terminal-r1687.json',encoded({
 'task':t,'handoff':h,'actual_native_receipt':receipt,'native_receipt_call_id':call,'receipt_log_line_sha256':obs_hash,
 'actual_final_writer':{k:cmd[k] for k in ('id','process_id','status','exit_code','duration','aggregated_output')},
 'actual_final_writer_log_line_sha256':wr_hash,'checked_pids':pids,'writes_stopped':True,
}))
assert ref(TASK)==t
inspection=keep('foundations-first-layer-RB-final-manager-inspection-r1687.json',encoded({
 'status':'passed_current_independent_first_layer_review','task':t,'component':'decomposition','review':h,
 'assignment':a['assignment_id'],'implementer_handoff':handoff,'registered_artifact_id':'G6-FOUNDATIONS-RB-R6-DECOMPOSITION-INTEGRATED-REVIEW',
 'scientific_review':v['scientific_review'],'nonvacuity_review':v['nonvacuity_review'],
 'original_mapped_review':v['original_mapped_review'],'first_assessment':v['original_first_assessment'],
 'typed_evidence':v['independent_inspection'],'visual_freshness':visual,'native_terminal':terminal,
 'scope_reconciliation':v['initial_inspection_scope_refusal'],
 'proof_status':'Four ordered pointwise real bilinear theorem approvals are eligible for the originating implementer public proof call. The exact dimension-free witness, unchanged resource limits and separate later scopes are preserved.',
}))
print(json.dumps({'inspection':inspection,'terminal':terminal}))
