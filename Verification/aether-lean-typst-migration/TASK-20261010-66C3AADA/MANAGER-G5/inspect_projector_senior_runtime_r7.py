"""Exact current senior handoff inspection; no scientific or native execution."""
from operate import *
import time
start=time.monotonic();s=state();assert s['revision']==1139
w=TASKDIR/'artifacts/orchestration/work/G5-PROJECTOR-SEN/round7';refs={}
def walk(v):
 if isinstance(v,dict):
  if isinstance(v.get('path'),str) and isinstance(v.get('sha256'),str):refs[(v['path'],v['sha256'])]={'path':v['path'],'sha256':v['sha256']}
  for z in v.values():walk(z)
 elif isinstance(v,list):
  for z in v:walk(z)
def read(r):
 assert ref(r['path'])==r,r;walk(r);v=json.loads((ROOT/r['path']).read_bytes());walk(v);return v
def keep(n,v):
 p=BASE/n
 with p.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
 return ref(p)
full=ref(w/'synthesis-round7.json');assert full['sha256']=='3293101e885d67804f288ea6faeeba90f27094f02ee2111c3a24990228590951'
d=read(full);c=read(d['proposal_core']);assert c==json.loads((w/'proposal-core.json').read_bytes())
assert set(c)-set(d)==set() and {k for k in c if c[k]!=d[k]}=={'kind','status'}
assert d['round']==7 and d['baseline']['sha256']==s['orchestration']['assignments']['G5-PROJECTOR-SEN']['baseline']
assert [x['criterion'] for x in d['criteria']]==[1,2,3] and [x['text'] for x in d['criteria']]==s['orchestration']['subtasks']['PROJECTOR']['baseline']['criteria']
core_inspection=read(ref(BASE/'projector-senior-runtime-r7-core-inspection.json'));assert core_inspection['core']==d['proposal_core'] and core_inspection['semantic_findings']==[]
nd=d['delivery'];fresh=read(nd['freshness']);assert fresh['status']=='passed' and fresh['freshness']==nd['freshness_outcome'] and fresh['freshness']['status']=='current'
assert fresh['freshness']['checkpoint']=='review_handoff' and fresh['accepted_record']==nd['accepted_record']==fresh['freshness']['record']
assert fresh['task_revision']==1139 and fresh['task_sha256']==ref(TASKDIR/'task.json')['sha256'] and fresh['native_calls']==fresh['process_calls']==0 and fresh['native_entry_attempts']==[]
accepted=read(nd['accepted_record']);candidate=read(nd['candidate']);layout=read(nd['owner_layout_review']);pointer=read(nd['current_pointer']);promotion=read(nd['promotion'])
assert set(accepted)==set(candidate) and {k for k in accepted if accepted[k]!=candidate[k]}=={'state','candidate','layout_review'}
assert accepted['state']=='accepted' and accepted['candidate']==nd['candidate'] and accepted['layout_review']==nd['owner_layout_review']
assert pointer['record']==nd['accepted_record']==promotion['record'] and pointer['state']=='current' and promotion['status']=='accepted' and promotion['current_pointer']==nd['current_pointer']
assert nd['channel']=='research_draft' and nd['page_count']==len(nd['pages'])==5
assert layout['documents'][0]['pages_inspected']==[1,2,3,4,5] and layout['documents'][0]['pages']==nd['pages']
pageobs=read(ref(BASE/'projector-senior-runtime-r7-manager-page-observations.json'));assert pageobs['candidate']==nd['candidate'] and pageobs['pages']==nd['pages'] and pageobs['pdf']==nd['pdf'] and not pageobs['findings']
assert nd['metadata']['author']==nd['metadata']['creationDate']==nd['metadata']['modDate']==''
assert nd['native_observations']==fresh['native_observations_inspected'] and len(nd['native_observations'])==3
for row in nd['native_observations']:
 run=read(row['record']);assert all(run[k]==v for k,v in row.items() if k not in ['phase','record'])
 assert run['status']=='passed' and run['exit_code']==0 and run['terminal_reaped'] and run['descendants_terminal'] and not run['descendant_inventory_unknown'] and not run['errors'] and not run['remaining_processes']
for k in ['manifest','composition','label_inventory','source_review','build','owner_page_observations']:read(nd[k])
# Whole Task admission is exact immutable provenance, not a recursively current ledger graph.
admission=accepted['owner_admission'];assert ref(admission['path'])==admission
ad=json.loads((ROOT/admission['path']).read_bytes());assert ad['revision']==1139 and ad['task_id']==TASK and ad['orchestration']['assignments']['G5-PROJECTOR-SEN']['native_id']==d['native_id']
walk(admission)
preservation=read(d['preservation']['baseline']);assert d['preservation']['checked']==fresh['preservation'] and fresh['preservation']['mismatches']==[]
assert len(preservation['selected_refs'])==92 and len(preservation['prior_own_round6_files'])==48
notice=read(d['discussion']['source'])['payload'];assert [x['target'] for x in d['discussion']['target_dispositions']]==notice['targets']
for rr in [*d['discussion']['checkpoints'],d['final_collaboration']['checkpoint']]:
 cp=read(rr);assert cp['task_revision']==1139 and cp['task_sha256']==fresh['task_sha256'] and len(cp['actual_responses'])==3
 for x in cp['actual_responses']:
  result=read(x);assert result['exit_code']==0 and result['stderr']=='' and result['actual_child_reaped'];z=json.loads(result['stdout']);assert z['remaining']==0
  if 'items' in z:assert z['returned']==z['total']==1 and z['items'][0]['message']==notice and z['items'][0]['reported_reading'] is False
  else:assert z['requests']==[] and z['wake'] is False
ops={x['operation']:x for x in d['actual_terminals']};assert len(ops)==len(d['actual_terminals'])
expected={'Resumed genuine admission/checkpoints':(69203,'398ff3'),'Resumed before-candidate checkpoint':(35830,'62e798'),'Native draft build':(53322,'232896'),'All-page draft promotion':(71100,'1722ca'),'Correct supported pure freshness':(26704,'958b3e'),'Final participant checkpoint':(57999,'b55c5e')}
for name,(session,chunk) in expected.items():
 row=ops[name];assert row['session_id']==session and row['chunk_id']==chunk and row['exit_code']==0
 rec=read(row['record']);assert rec['returncode']==0 and rec['stderr']=='' and (rec.get('actual_child_reaped') is True or rec.get('child_reaped') is True)
for x in d['late_caller_failures']:
 f=read(x['failure']);tr=read(x['terminal']);assert tr['returncode']==x['exit_code']==1 and x['actual_public_result']['code']=='delivery_checkpoint' and x['native_entry_attempts']==[]
read(d['completion_learning_handoff']);assert d['terminal_state']['known_live_handles']==d['terminal_state']['unresolved_handles']==d['terminal_state']['child_remaining_processes']==[]
terminal=read(ref(BASE/'projector-senior-runtime-r7-terminal-observation.json'));assert terminal['final_writer']['chunk_id']=='7c2233' and terminal['final_writer']['exit_code']==0 and terminal['live_handles']==[] and terminal['writes_stopped']
entry=next(x for x in terminal['native_receipt']['result']['agents'] if x['agent_name']==d['native_id']);assert entry['agent_status'].get('completed')
total=0
for r in refs.values():assert ref(r['path'])==r,r;total+=(ROOT/r['path']).stat().st_size
assert state()['revision']==1139
out=keep('projector-senior-runtime-r7-final-inspection.json',{'status':'passed','task_revision':1139,'task_sha256':ref(TASKDIR/'task.json')['sha256'],'synthesis':full,'core':d['proposal_core'],'core_inspection':ref(BASE/'projector-senior-runtime-r7-core-inspection.json'),'terminal_observation':ref(BASE/'projector-senior-runtime-r7-terminal-observation.json'),'page_observations':ref(BASE/'projector-senior-runtime-r7-manager-page-observations.json'),'read_scope':'All core fields read across0b4bf5/16b660/7baacf/611047; every final new/changed field read c68a7d and exact core comparison. Current pure source43e972/result76f23a and actual terminal metadata6bed37. Full source135a11 and all5 exact native PNGs directly inspected; no native rerender/formal reader repeated.','criteria':d['criteria'],'semantic_disposition':'Coherent current full proposal preserves exact B module/product witness and A explanation/procedure, all original premises/limits, genuine distinct integrated sequence and current resource judgment. No mandatory unresolved issue. This is proposal acceptance evidence, not current integrated or whole-plan completion.','preservation':fresh['preservation'],'delivery':{'accepted':nd['accepted_record'],'freshness':nd['freshness'],'page_count':5,'native_operations':3,'whole_document_ms':17558,'channel':'research_draft'},'collaboration':'All4 current checkpoints/six initial plus later children succeeded with exact historical payload, both target dispositions, empty pending. Native reading remains distinct from false store receipt and two manager handling records. All own caller failures preserved.','references':list(refs.values()),'reference_count':len(refs),'bytes_rehashed':total,'mismatches':[],'manager_native_calls':0,'elapsed_seconds':time.monotonic()-start,'remaining':'Serial actual stop/artifact/synthesis, current board disposition/exact acceptance, same IMPL positive typed stop, same RB integrated review, same IMPL real final current acceptance and later fullscope.'})
print(json.dumps({'inspection':out,'reference_count':len(refs),'bytes':total}),flush=True)
