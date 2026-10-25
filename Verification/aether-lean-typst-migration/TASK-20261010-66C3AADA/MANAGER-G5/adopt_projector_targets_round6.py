"""Genuine current manager trust review and independent target approval."""
from team import *
from unittest.mock import patch
sys.path.insert(0,str(ROOT/'tools/physics'));import formal_check as fc;import records_v2 as rec;import run_confined as rc
revision=state()['revision'];assert revision>=554 and state()['orchestration']['assignments']['G5-PROJECTOR-TARGETS']['state']=='completed'
w=ROOT/'Verification/aether-lean-typst-migration'/TASK/'work/G5-PROJECTOR-TARGETS';assembly=json.loads((w/'manager-assembly-round6.json').read_text())
inspection=ref(str((BASE/'projector-targets-final-inspection-round6.json').relative_to(ROOT)));assert json.loads((ROOT/inspection['path']).read_text())['status']=='passed'
old=json.loads((w/'manager-assembly-round5.json').read_text());expected=copy.deepcopy(old)
for key in ['environment','native_inventory','shared_export','trusted_template_export']:expected[key]=assembly[key]
expected['target_payload_pending_trust_policy']['environment_closure']=assembly['environment']
expected['target_payload_pending_trust_policy']['exporter']=ref('aether-flow-ontology/lean/Tools/Export.lean')
for n,d in enumerate(expected['target_payload_pending_trust_policy']['declarations']):
 current=assembly['target_payload_pending_trust_policy']['declarations'][n]
 old_type=json.loads((ROOT/d['elaborated_type']['path']).read_text());new_type=json.loads((ROOT/current['elaborated_type']['path']).read_text())
 assert {k:v for k,v in old_type.items() if k!='serializer'}=={k:v for k,v in new_type.items() if k!='serializer'}
 d['elaborated_type']=current['elaborated_type'];d['serializer']=current['serializer']
expected['axiom_policy_payload_pending_review']['trusted_execution_closure']=assembly['environment']
expected['axiom_policy_payload_pending_review']['native_mechanism_inventory']=assembly['native_inventory']
assert assembly==expected and assembly['owner_decisions_written']==[]
old_inventory=json.loads((w/'native-inventory-round5.json').read_text());expected_inventory=copy.deepcopy(old_inventory)
changed=[]
for n,row in enumerate(expected_inventory['sources']):
 if row['path'] in ['aether-flow-ontology/lean/Tools/Export.lean','tools/physics/formal_check.py']:
  expected_inventory['sources'][n]=ref(row['path']);changed.append(row['path'])
assert sorted(changed)==['aether-flow-ontology/lean/Tools/Export.lean','tools/physics/formal_check.py'] and expected_inventory==json.loads((w/'native-inventory-round6.json').read_text())
raw=(TASKDIR/'task.json').read_bytes();digest=hashlib.sha256(raw).hexdigest();admission=BASE/('projector-manager-admission-'+digest+'.json')
with admission.open('xb') as stream:stream.write(raw)
s=json.loads(raw);a=s['orchestration']['assignments']['MANAGER-G5'];binding={'task_path':str((TASKDIR/'task.json').relative_to(ROOT)),'assignment':'MANAGER-G5','actor':'/root/migration_manager_g5','execution':'EXEC-LEAN-TYPST-20261010','generation':5}
owner={'binding':binding,'admission':ref(str(admission.relative_to(ROOT))),'baseline':a['baseline']}
assert (TASKDIR/'task.json').read_bytes()==raw
rec.manager_owner(owner)
limits=['Approval covers exact independent target statements, shared definition and initial qualified execution context only.','The two sorry bodies are unaccepted type carriers, not proofs; accepted candidate closure must reject sorryAx and native trust mechanisms.','AdoptedGR pointwise real-bilinear algebra only; no source recovery, globalfoliation or dimension claim.','Concrete admissible model, independent scientific/nonvacuity review, actual negatives and final pilot-calibrated production context remain original009.','Pinned Lean fresh kernel replay is not an independently implemented verifier; native boundary aggregate bounds remain sampled.']
t=copy.deepcopy(assembly['target_payload_pending_trust_policy']);policy=copy.deepcopy(assembly['axiom_policy_payload_pending_review'])
review={'schema_version':1,'kind':'formal_trust_review','owner':owner,'decision':'approved','environment':assembly['environment'],'toolchain':t['toolchain'],'exporter':t['exporter'],'rechecker':t['rechecker'],'native_inventory':assembly['native_inventory'],'limitations':limits}
fc._shape(review,'trust_review');review_ref=fc._write_once(BASE/'projector-trust-review-initial-r6.json',review);rec.manager_owner(owner,record=review_ref)
policy['review']=review_ref;rec.shape(policy,'axiom_policy');policy_ref=fc._write_once(BASE/'projector-axiom-policy-initial-r6.json',policy)
t['trust_policy']=policy_ref;rec.shape(t,'frozen_target');target_ref=fc._write_once(BASE/'projector-frozen-target-initial-r6.json',t)
with patch.object(rc.NativeSession,'run',side_effect=AssertionError('Native launch forbidden during manager target adoption')), patch.object(rc,'_supervise_native',side_effect=AssertionError('Native supervisor forbidden during manager target adoption')):rec.target(target_ref)
evidence=[ref('aether-flow-ontology/lean/AEtherFlow/GRBenchmark/RestProjectorModel.lean'),t['declarations'][0]['target_specification_source'],*[d['elaborated_type'] for d in t['declarations']],assembly['environment'],assembly['native_inventory'],assembly['trusted_template_export']]
approval={'schema_version':2,'target':target_ref,'owner':owner,'decision':'approved','evidence':evidence,'limitations':limits}
rec.shape(approval,'target_approval');approval_ref=fc._write_once(BASE/'projector-target-approval-initial-r6.json',approval);rec.manager_owner(owner,record=approval_ref)
closure=fc._trusted_references([target_ref,approval_ref,review_ref,assembly['native_inventory']])
forbidden_future=['Tasks/Task-full-lean-4-and-typst-migration-2026-10-10--66C3AADA/artifacts/orchestration/work/G5-PROJECTOR-A','Tasks/Task-full-lean-4-and-typst-migration-2026-10-10--66C3AADA/artifacts/orchestration/work/G5-PROJECTOR-B','Verification/aether-lean-typst-migration/'+TASK+'/work/G5-PROJECTOR-IMPL','aether-flow-ontology/lean/AEtherFlow/GRBenchmark/RestSpace.lean','Research/Problems/observer-rest-projector']
fc._exclude_trusted_writes({'fit':{'writes':forbidden_future}},closure)
actual_reserved_grants={}
for aid in ['G5-PROJECTOR-A','G5-PROJECTOR-B']:
 candidate_assignment=s['orchestration']['assignments'][aid];fc._exclude_trusted_writes(candidate_assignment,closure);actual_reserved_grants[aid]=candidate_assignment['fit']['writes']
record={'status':'approved_exact_initial_targets','task_revision':revision,'owner':owner,'trust_review':review_ref,'axiom_policy':policy_ref,'frozen_target':target_ref,'target_approval':approval_ref,'environment':assembly['environment'],'native_inventory':assembly['native_inventory'],'trusted_template_export':assembly['trusted_template_export'],'shared_compile':assembly['shared_compile'],'shared_definition':evidence[0],'manager_inspection':inspection,'selected_types':[d['elaborated_type'] for d in t['declarations']],'trusted_closure_refs':len(closure),'trusted_closure':closure,'future_write_exclusion_design':forbidden_future,'actual_reserved_candidate_grants':actual_reserved_grants,'scope':'Planned candidate grants must remain disjoint from this exact closure; actual assignment fit checks still precede dispatch. This owner review accepts target preparation, not science/proof/model/finalproduction.','verification':'Genuine current manager admission and separate review/policy/target/approval pass closed schemas, manager_owner and pure target validation. No native execution.','limitations':limits}
p=save('projector-target-adoption-round6.json',record)
print(json.dumps({'adoption':ref(p),'target':target_ref,'approval':approval_ref,'trusted_closure_refs':len(closure)}))
