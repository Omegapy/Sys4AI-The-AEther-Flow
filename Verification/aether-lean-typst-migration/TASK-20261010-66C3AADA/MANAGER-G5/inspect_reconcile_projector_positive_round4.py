from team import *
from pathlib import Path
sys.path.insert(0,str(ROOT/'tools/physics'));import formal_check as fc;import records_v2 as rec
s=state();assert s['revision']==719
w=ROOT/'Verification/aether-lean-typst-migration'/TASK/'work/G5-PROJECTOR-IMPL'
tr=ref(str((w/'positive-terminal-handoff.json').relative_to(ROOT)));assert tr['sha256']=='acdb27930522b124f8066dc4c4317b87c39c34835ca9b67bfaff96f2b0c6cdd5'
t=json.loads((ROOT/tr['path']).read_bytes());h=json.loads((ROOT/t['positive_handoff']['path']).read_bytes());refs={}
def walk(x):
 if isinstance(x,dict):
  if isinstance(x.get('path'),str) and isinstance(x.get('sha256'),str):refs[(x['path'],x['sha256'])]={'path':x['path'],'sha256':x['sha256']}
  for v in x.values():walk(v)
 elif isinstance(x,list):
  for v in x:walk(v)
walk(t);walk(h)
for n in ['positive-installation.json','positive-preservation-baseline.json','positive-resources.json','positive-comparison.json','positive-structure.json']:walk(json.loads((w/n).read_bytes()))
execution={};runs={}
for name,r in h['runs'].items():
 e=json.loads((ROOT/r['path']).read_bytes());fc._shape(e,'execution');walk(e);execution[name]=e
 run=json.loads((ROOT/e['observation']['path']).read_bytes());walk(run);runs[name]=run
 assert run['status']=='passed' and run['exit_code']==0 and run['terminal_reaped'] and run['descendants_terminal'] and not run['descendant_inventory_unknown'] and not run['errors'] and not run['remaining_processes']
 assert e['owner']['binding']==h['binding'] and e['qualification']
for key,kind in [('input-closure','input_closure'),('target-match','target_match'),('axiom-audit','axiom_audit'),('kernel-recheck','kernel_recheck')]:
 v=json.loads((ROOT/h['typed'][key]['path']).read_bytes());fc._shape(v,kind);walk(v)
for r in h['exports']:
 v=json.loads((ROOT/r['path']).read_bytes());rec.shape(v,'declaration_export');walk(v);assert v['source']==h['source'] and v['run']==h['runs']['export'] and v['target']==h['target']
 dep=json.loads((ROOT/v['declaration_dependencies']['path']).read_bytes());fc._shape(dep,'dependencies');walk(dep)
assert h['source']['sha256']=='f4d497498c00c2e56772f1a985a9ffaaaab91e86010407d07cd21f6ba7f326da'
assert execution['compile']['sources']==execution['export']['sources']==execution['replay']['sources']==[h['source']]
assert execution['compile']['objects']==execution['export']['objects']==execution['replay']['objects']
env=json.loads((ROOT/h['environment']['path']).read_bytes())
assert all(e['profile']==env['profile'] and e['qualification']==env['qualification'] and e['imports']==env['additional_imports'] for e in execution.values())
assert execution['trusted_lookup']['compile']==env['trusted_module']
comparison=json.loads((ROOT/h['comparison']['path']).read_bytes());assert comparison['status']=='passed' and comparison['exact_target_types'] and comparison['all_canonical_keys_queried'] and set(comparison['axioms'])=={'Classical.choice','Quot.sound','propext'}
assert not h['independent_reviews_authored'] and not h['formal_acceptance_claimed'] and not t['formal_record_published'] and not t['negative_operations_performed']
assert t['shell']['final_exit_code']==0 and t['shell']['terminal_observed'] and t['writes_stopped_after_this_terminal_receipt']
assert not (ROOT/'Research/Problems/observer-rest-projector').exists()
count=0;total=0
for r in refs.values():
 p=Path(r['path']) if Path(r['path']).is_absolute() else ROOT/r['path']
 with p.open('rb') as f:digest=hashlib.file_digest(f,'sha256').hexdigest()
 assert digest==r['sha256'],r['path'];count+=1;total+=p.stat().st_size
ir=ref(save('projector-positive-manager-inspection-round4.json',{'status':'current_integrated_positive_operational_handoff_passed_pending_independent_reviews','task_revision':719,'terminal':tr,'handoff':t['positive_handoff'],'producer':t['producer'],'source':h['source'],'checked_references':list(refs.values()),'unique_references':count,'bytes_rehashed':total,'mismatches':0,'direct_read_scope':'Complete producer script, full terminal and positive handoff, installation/export and current native-chain descriptors, typed schema/field relationships and resource observations inspected. Accepted source equality verified. Full environment/type/axiom computation is attributed to actual producer; final RB pure independent reopening remains next. No scientific/formal acceptance inferred.','actual_operations':{k:{'status':v['status'],'exit_code':v['exit_code'],'native_seconds':v['elapsed_seconds'],'terminal_reaped':v['terminal_reaped'],'descendants_terminal':v['descendants_terminal'],'inventory_unknown':v['descendant_inventory_unknown']} for k,v in runs.items()},'headroom_positive_only':t['actual_positive_headroom'],'gates_pending':h['remaining'],'failure_disposition':'One corrected relative-payload COLLAB_PATH CLI error and cosmetic linter warning retained; no proof/source/runtime repair or repeated success.','native_calls':0,'actual_native_observation':{'tool':'collaboration.list_agents','agents':[{'agent_name':'/root/migration_manager_g5/projector_impl','agent_status':'completed'}]},'original009':'incomplete'}))
print(json.dumps({'inspection':ir,'refs':count,'bytes':total}),flush=True)
event('assignment.observe',{'assignment_id':'G5-PROJECTOR-IMPL','receipt':{'tool':'collaboration.list_agents','result':{'agents':[{'agent_name':'/root/migration_manager_g5/projector_impl','agent_status':'completed'}]}},'changes':[tr,h['source']]},evidence=['Actual stopped positive-stage handoff. Four native phases/shell51548 terminal; source exact, final RB/formal/negative/restoration/sufficiency gates pending.',ir['path']+' SHA256 '+ir['sha256']])
event('artifact.register',{'artifact_id':'G5-PROJECTOR-IMPL-R4-POSITIVE','assignment_id':'G5-PROJECTOR-IMPL','source_path':tr['path']},evidence=['Intermediate positive operational evidence only; no result.record or subtask verification. Final reviewer input handoff next.',ir['path']+' SHA256 '+ir['sha256']])
print(json.dumps({'revision':state()['revision'],'positive_artifact':artifact_ref('G5-PROJECTOR-IMPL-R4-POSITIVE')}),flush=True)
