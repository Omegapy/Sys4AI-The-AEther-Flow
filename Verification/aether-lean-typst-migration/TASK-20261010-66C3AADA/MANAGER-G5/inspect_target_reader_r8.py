"""Bounded exact final preparation inspection; no scientific reader rerun."""
from operate import *
import copy
W=ROOT/'Verification/aether-lean-typst-migration'/TASK/'work/G5-PROJECTOR-TARGETS'
w=W/'reader-refresh-r8'
def load(p):return json.loads(pathlib.Path(p).read_bytes())
def keep(n,d):
 p=BASE/n
 with p.open('x') as f:json.dump(d,f,indent=2);f.write('\n')
 return ref(p)
s=state();assert s['revision']==914
result=load(w/'result.json');assert ref(w/'result.json')['sha256']=='fb0a7ebbc04cf7b02a893bd7c1981e7f4edc8304345d949dd175f6bf6db08336'
checks=load(w/'checks.json');assembly=load(w/'manager-assembly.json');old=load(W/'manager-assembly-round7.json');operative=load(w/'operative-evidence.json');pres=load(w/'preservation.json');before=load(ROOT/pres['before']['path'])
assert [x['criterion'] for x in result['criteria']]==s['orchestration']['subtasks']['PROJECTOR-TARGETS']['baseline']['criteria']
assert not result['owner_decisions_written'] and assembly['target_payload_pending_trust_policy']['trust_policy'] is None and assembly['axiom_policy_payload_pending_review']['review'] is None
oldenv=load(ROOT/old['environment']['path']);env=load(ROOT/assembly['environment']['path']);assert {k:v for k,v in oldenv.items() if k!='adapter'}=={k:v for k,v in env.items() if k!='adapter'}
assert env['adapter']==ref('tools/physics/formal_check.py')
oldinv=load(ROOT/old['native_inventory']['path']);inv=load(ROOT/assembly['native_inventory']['path']);assert {k:v for k,v in oldinv.items() if k!='sources'}=={k:v for k,v in inv.items() if k!='sources'}
assert len(oldinv['sources'])==len(inv['sources']);diffs=[{'before':a,'after':z} for a,z in zip(oldinv['sources'],inv['sources']) if a!=z];assert diffs==checks['inventory_changes'] and len(diffs)==1
assert diffs[0]['before']==oldenv['adapter'] and diffs[0]['after']==env['adapter']
preimage=ROOT/'Verification/aether-lean-typst-migration'/TASK/'work/G5-NATIVE/reader-performance-stage/preimages/formal_check.py';assert ref(preimage)['sha256']==oldenv['adapter']['sha256']
for field,allowed in [('target_payload_pending_trust_policy',{'target_id','environment_closure'}),('axiom_policy_payload_pending_review',{'policy_id','trusted_execution_closure','native_mechanism_inventory'})]:
 assert {k:v for k,v in old[field].items() if k not in allowed}=={k:v for k,v in assembly[field].items() if k not in allowed}
for k in ['question','source_model','admissibility','witness_source','witness_compile','witness_replay','shared_compile','trusted_template_export']:assert old[k]==assembly[k]
assert checks['status']=='passed_for_pure_typed_refresh' and checks['new_native_operations']==0 and not checks['errors'] and all(not any(x.values()) for x in checks['forbidden_entry_call_counts'])
assert pres['status']=='passed' and pres['references_checked']==len(before['references'])==365 and not pres['mismatches']
assert len(operative['closure'])==operative['closure_count']==206 and not operative['overlaps']
for aid,writes in operative['actual_grants'].items():assert s['orchestration']['assignments'][aid]['fit']['writes']==writes
refs={}
def walk(v):
 if isinstance(v,dict):
  if set(v)=={'path','sha256'}:refs[(v['path'],v['sha256'])]=v
  else:
   for x in v.values():walk(x)
 elif isinstance(v,list):
  for x in v:walk(x)
# Sole temporal preimage mirror is proven above and represented by its exact preserved file.
checked=copy.deepcopy(checks);checked['inventory_changes'][0]['before']=ref(preimage)
docs=[result,load(w/'result-leaf.json'),checked,assembly,operative,pres,before,load(w/'retained-applicability.json'),load(w/'retained-model-types.json'),load(w/'export-type-checks.json'),load(w/'ordinary-leaf-sizes.json')]
for d in docs:walk(d)
for n in ['result.json','result-leaf.json','checks.json','manager-assembly.json','operative-evidence.json','preservation.json','retained-applicability.json','retained-model-types.json','export-type-checks.json','ordinary-leaf-sizes.json']:walk(ref(w/n))
size=0
for v in refs.values():
 p=ROOT/v['path']
 with p.open('rb') as f:actual=hashlib.file_digest(f,'sha256').hexdigest()
 assert actual==v['sha256'],v;size+=p.stat().st_size
terminal=keep('target-reader-r8-terminal-observation-oct18.json',{'assignment_id':'G5-PROJECTOR-TARGETS','receipt':{'tool':'collaboration.list_agents','result':{'agents':[{'agent_name':'/root/migration_manager_g5/projector_targets','agent_status':'completed'}]}},'result':ref(w/'result.json'),'leaf':ref(w/'result-leaf.json'),'changes':result['changes'],'actual_owner_helper_returns':[{'session':77142,'exit_code':0},{'session':68823,'exit_code':0},{'session':65066,'exit_code':0}],'remaining_handles':[],'attribution':'Manager directly observed native completed; all helper returns are separately attributed to original owner messages. No native rerun or fabricated manager wait.'})
inspection=keep('target-reader-r8-manager-inspection-oct18.json',{'status':'passed_exact_preparation_pending_genuine_manager_adoption','result':ref(w/'result.json'),'leaf':ref(w/'result-leaf.json'),'terminal':terminal,'checks':ref(w/'checks.json'),'assembly':ref(w/'manager-assembly.json'),'operative':ref(w/'operative-evidence.json'),'task_revision':914,'references_reopened':len(refs),'bytes_reopened':size,'mismatches':[],'criteria':[{'criterion':x['criterion'],'evidence':x['observation']} for x in result['criteria']],'source_review':'Complete285-line pure driver, final semantic fields/all3criteria and checks/type report read. No successful scientific/native reader repeated. Full source/object/type/witness provenance remains as currently checked by the genuine owner.','exact_delta':'Environment adapter reference and one native-inventory source hash only; pending target/policy identities and associated references/manager instructions change. Original types, assumptions, permitted/forbidden axioms, question/model/admissibility and witness are unchanged.','temporal_reference_disposition':{'reported_before':diffs[0]['before'],'proved_by_old_environment':old['environment'],'proved_by_old_inventory':old['native_inventory'],'exact_preserved_preimage':ref(preimage),'current_after':diffs[0]['after'],'limit':'Only this explicit before mirror is historical; all operative references and every current preserved reference are rehashed normally.'},'native_calls_by_manager':0,'observations':result['observed'],'remaining':['Genuine manager trust-review/policy/frozen-target/approval and complete final approval graph exclusion against current and future grants.','Original PROJECTOR team current reviews/acceptance, integrated full formal validation, pilot and corpus current-link refresh.']})
print(json.dumps({'inspection':inspection,'terminal':terminal,'references':len(refs),'bytes':size}),flush=True)
