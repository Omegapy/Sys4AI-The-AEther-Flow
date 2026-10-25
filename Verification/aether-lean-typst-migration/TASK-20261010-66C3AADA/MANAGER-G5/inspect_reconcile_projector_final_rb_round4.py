from team import *
from pathlib import Path
sys.path.insert(0,str(ROOT/'tools/physics'))
import formal_check as f,records_v2 as r
s=state();assert s['revision']==723
p=TASKDIR/'artifacts/orchestration/work/G5-PROJECTOR-RB/integrated-review-round4.json'
fr=ref(str(p.relative_to(ROOT)));assert fr['sha256']=='08fb15bdc99e5f7b3ea60e3d006202e13ab2dc96c593ec15af7a1b7f2efd6554'
d=json.loads(p.read_bytes()); refs={}
def walk(v):
 if isinstance(v,dict):
  if isinstance(v.get('path'),str) and isinstance(v.get('sha256'),str):refs[(v['path'],v['sha256'])]={'path':v['path'],'sha256':v['sha256']}
  for x in v.values():walk(x)
 elif isinstance(v,list):
  for x in v:walk(x)
walk(d)
def load(rr):
 v=json.loads((ROOT/rr['path']).read_bytes());walk(v);return v
for key,kind in [('scientific_review','scientific_review'),('nonvacuity_review','nonvacuity_review')]:
 leaf=f._leaf(d[key],kind);f._exact(leaf);a,_=f._owned(d[key],leaf);walk(leaf)
 assert a['function']=='reviewer' and leaf['owner']['binding']['assignment']=='G5-PROJECTOR-RB'
 assert leaf['target']==d['target'] and leaf['source_model']==d['source_model'] and leaf['exports']==d['exports'] and leaf['decision']=='approved' and not leaf['recovery_claim']
audit=load(d['performed_checks']['pure_audit']);final=load(d['performed_checks']['current_owner_model_and_freshness']);native=load(d['review_delivery']['native_execution']);shell=load(d['handoff']['shell_receipts'])
assert audit['status']==final['status']=='passed' and audit['native_calls']==final['native_calls']==0
assert not audit['native_entry_attempts'] and not final['native_entry_attempts']
assert audit['declarations']==6667 and audit['protected_reference_count']==205 and len(audit['owned_declarations'])==12
assert final['own_review_handoff_freshness']['status']=='current'
for op in native['operations']:
 run=load(op['record'])
 for key in ['status','exit_code','terminal_reaped','descendants_terminal','descendant_inventory_unknown','remaining_processes','errors']:assert op[key]==run[key]
 assert run['status']=='passed' and run['exit_code']==0 and run['terminal_reaped'] and run['descendants_terminal'] and not run['descendant_inventory_unknown'] and not run['errors'] and not run['remaining_processes']
for k,v in shell.items():
 if isinstance(v,dict):assert v['observed_terminal_exit_code']==0
assert shell['active_handles']==[] and d['handoff']['all_owned_handles_terminal'] and d['handoff']['writes_stop_after_final_packet']
for rr in d['collaboration']['checkpoints']:
 v=load(rr)
 assert '4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945' in json.dumps(v)
assert not d['mandatory_defects'] and d['criterion_findings'][2]['status']=='pending_separate_implementer'
load(d['preservation']['baseline']);load(d['review_delivery']['layout_review'])
count=total=0
for rr in refs.values():
 path=Path(rr['path']) if Path(rr['path']).is_absolute() else ROOT/rr['path']
 with path.open('rb') as stream:dg=hashlib.file_digest(stream,'sha256').hexdigest()
 assert dg==rr['sha256'],rr
 count+=1;total+=path.stat().st_size
ir=ref(save('projector-final-rb-manager-inspection-round4.json',{'status':'passed_current_integrated_owner_review','task_revision':723,'result':fr,'scientific_review':d['scientific_review'],'nonvacuity_review':d['nonvacuity_review'],'read_scope':'Full final packet, full scientific assessment/Typst, complete pure audit/finalizer sources and complete result leaves directly read. Exact typed owner shape/source/target/export relationships reopened through installed reader. Full original mathematical source and positive execution evidence remain previously inspected, unchanged. No duplicate full export computation or native run.','reference_check':{'unique':count,'bytes':total,'mismatches':0,'references':list(refs.values())},'visual_observations':{'manager':'Previously viewed both actual PDF-derived pages, readable body/equations/provisional limits. Page2 footer uncertainty was explicitly retained rather than asserted as defect.','director':'Root directly viewed exact page2 PNG b3134c65d5498e84a5ab9820b67ab194f7c5869ed63f9f409c5f7feb68e232fb at original resolution. Fully visible legible revision/copyright/author/AngryOwl footer and separate page2 number, clear gap, no clipping/overlap/missing glyph. This resolves the manager display uncertainty; no rebuild or edit.','owner':d['review_delivery']['layout_review']},'actual_native_observation':{'tool':'collaboration.list_agents','agent_name':'/root/migration_manager_g5/projector_rb','agent_status':'completed'},'preservation':d['preservation'],'collaboration':'Four exact empty participant checkpoints, no material post or receipt pending. Existing current senior timing dispositions remain unchanged.','decision':'Accept final integrated review evidence as additional genuine scientific/nonvacuity leaves, preserving the original proposal review and current synthesis. Original009 is incomplete pending separate IMPL positive formal assembly, two intended semantic negatives/restorations and final measured sufficiency.','native_calls':0}))
print(json.dumps({'inspection':ir,'refs':count,'bytes':total}),flush=True)
event('assignment.observe',{'assignment_id':'G5-PROJECTOR-RB','receipt':{'tool':'collaboration.list_agents','result':{'agents':[{'agent_name':'/root/migration_manager_g5/projector_rb','agent_status':'completed'}]}},'changes':[fr,d['scientific_review'],d['nonvacuity_review']]},evidence=['Actual same RB completed; four reported shell exits0, native draft terminal, all writes stopped. Final integrated review inspected; no original proposal pass replacement.',ir['path']+' SHA256 '+ir['sha256']])
event('artifact.register',{'artifact_id':'G5-PROJECTOR-RB-R4-INTEGRATED-REVIEW','assignment_id':'G5-PROJECTOR-RB','source_path':fr['path']},evidence=['Additional integrated-source final scientific/nonvacuity review only. Original current mapped proposal review/synthesis remain unchanged; IMPL final stage next.',ir['path']+' SHA256 '+ir['sha256']])
print(json.dumps({'revision':state()['revision'],'artifact':artifact_ref('G5-PROJECTOR-RB-R4-INTEGRATED-REVIEW')}),flush=True)
