"""Genuine manager adoption of the exact inspected adapter-bound target refresh."""
from team import *
import time
from unittest.mock import patch
sys.path.insert(0,str(ROOT/'tools/physics'))
import formal_check as fc
import records_v2 as rec
import run_confined as rc

s=state();expected=int(sys.argv[1]);assert s['revision']==expected and s['orchestration']['stage']=='active'
assert s['orchestration']['assignments']['G5-PROJECTOR-TARGETS']['state']=='completed'
w=ROOT/'Verification/aether-lean-typst-migration'/TASK/'work/G5-PROJECTOR-TARGETS';new=w/'reader-refresh-r8'
assembly=json.loads((new/'manager-assembly.json').read_bytes());previous=json.loads((w/'manager-assembly-round7.json').read_bytes())
assert ref(new/'manager-assembly.json')['sha256']=='5629898d051f76dec9851ed226501c3072147df5a8f7412b4402fd4089fbad69'
inspection=ref(BASE/'target-reader-r8-manager-inspection-oct18.json');assert inspection['sha256']=='357b1bfe7889e7ff13a6a90fcb52019477af7fc65219f6922ca36bf34688e19f'
assert json.loads((ROOT/inspection['path']).read_bytes())['status']=='passed_exact_preparation_pending_genuine_manager_adoption'
t=copy.deepcopy(assembly['target_payload_pending_trust_policy']);policy=copy.deepcopy(assembly['axiom_policy_payload_pending_review'])
for current,old,allowed in [(t,previous['target_payload_pending_trust_policy'],{'target_id','environment_closure'}),(policy,previous['axiom_policy_payload_pending_review'],{'policy_id','trusted_execution_closure','native_mechanism_inventory'})]:
 assert {k:v for k,v in current.items() if k not in allowed}=={k:v for k,v in old.items() if k not in allowed}
assert not assembly['owner_decisions_written'] and t['trust_policy'] is None and policy['review'] is None
raw=(TASKDIR/'task.json').read_bytes();digest=hashlib.sha256(raw).hexdigest();admission=BASE/('projector-reader-r8-manager-admission-'+digest+'.json')
with admission.open('xb') as f:f.write(raw)
manager=s['orchestration']['assignments']['MANAGER-G5'];binding={'task_path':str((TASKDIR/'task.json').relative_to(ROOT)),'assignment':'MANAGER-G5','actor':'/root/migration_manager_g5','execution':'EXEC-LEAN-TYPST-20261010','generation':5}
owner={'binding':binding,'admission':ref(admission),'baseline':manager['baseline']}
rec.manager_owner(owner)
limits=['Approval covers exact independent target statements, unchanged shared semantics and the current whole-adapter-bound environment with genuine retained qualified execution evidence.',
 'Two sorry bodies remain unaccepted statement carriers; candidate proof closure must reject sorryAx and forbidden native trust mechanisms.',
 'The independently owned supplied witness and its original qualified compilation/replay remain exact and pass current readers. This is construction support; current scientific/nonvacuity acceptance stays with the original proof team.',
 'Adopted-GR pointwise real-bilinear algebra only; no source recovery, global foliation, universal dimension or strengthened hypotheses.',
 'The original integrated positive, two causal negatives, two exact restorations and measured resource evidence remain attributable history. Genuine current target/review/formal binding and full original009 acceptance remain required.',
 'Pinned Lean replay is not an independently implemented verifier. Retained resource observations preserve sampled/cooperative versus per-file limits; this adoption launches no native run.']
review={'schema_version':1,'kind':'formal_trust_review','owner':owner,'decision':'approved','environment':assembly['environment'],'toolchain':t['toolchain'],'exporter':t['exporter'],'rechecker':t['rechecker'],'native_inventory':assembly['native_inventory'],'limitations':limits}
fc._shape(review,'trust_review');review_ref=fc._write_once(BASE/'projector-trust-review-reader-r8.json',review);rec.manager_owner(owner,record=review_ref)
policy['review']=review_ref;rec.shape(policy,'axiom_policy');policy_ref=fc._write_once(BASE/'projector-axiom-policy-reader-r8.json',policy)
t['trust_policy']=policy_ref;rec.shape(t,'frozen_target');target_ref=fc._write_once(BASE/'projector-frozen-target-reader-r8.json',t)
print(json.dumps({'phase':'typed_review_policy_target_written','task_revision':expected,'target':target_ref}),flush=True)
started=time.monotonic()
with patch.object(rc.NativeSession,'run',side_effect=AssertionError('Native launch forbidden during manager adoption')) as native,patch.object(rc,'_supervise_native',side_effect=AssertionError('Supervisor forbidden during manager adoption')) as supervisor:
 rec.target(target_ref)
 assert native.call_count==supervisor.call_count==0
seconds=time.monotonic()-started
# Use operative independently owned leaves only; full result and original candidate derivation remain inspection provenance.
evidence=[ref('aether-flow-ontology/lean/AEtherFlow/GRBenchmark/RestProjectorModel.lean'),t['declarations'][0]['target_specification_source'],*[d['elaborated_type'] for d in t['declarations']],assembly['environment'],assembly['native_inventory'],assembly['trusted_template_export'],assembly['question'],assembly['source_model'],assembly['admissibility'],assembly['witness_source'],assembly['witness_compile'],assembly['witness_replay']]
approval={'schema_version':2,'target':target_ref,'owner':owner,'decision':'approved','evidence':evidence,'limitations':limits}
rec.shape(approval,'target_approval');approval_ref=fc._write_once(BASE/'projector-target-approval-reader-r8.json',approval);rec.manager_owner(owner,record=approval_ref)
closure=fc._trusted_references([target_ref,approval_ref,review_ref,assembly['native_inventory']])
taskwork=str((TASKDIR/'artifacts/orchestration/work').relative_to(ROOT));future=[taskwork+'/'+a for a in ['G5-PROJECTOR-A','G5-PROJECTOR-B','G5-PROJECTOR-IMPL']]+['Verification/aether-lean-typst-migration/'+TASK+'/work/G5-PROJECTOR-IMPL','aether-flow-ontology/lean/AEtherFlow/GRBenchmark/RestSpace.lean','Research/Problems/observer-rest-projector']
fc._exclude_trusted_writes({'fit':{'writes':future}},closure)
actual={}
for aid in ['G5-PROJECTOR-A','G5-PROJECTOR-B','G5-PROJECTOR-IMPL']:
 a=s['orchestration']['assignments'][aid];fc._exclude_trusted_writes(a,closure);actual[aid]=a['fit']['writes']
assert (TASKDIR/'task.json').read_bytes()==raw
record={'status':'approved_exact_current_adapter_bound_targets','task_revision':expected,'owner':owner,'trust_review':review_ref,'axiom_policy':policy_ref,'frozen_target':target_ref,'target_approval':approval_ref,'environment':assembly['environment'],'native_inventory':assembly['native_inventory'],'shared_compile':assembly['shared_compile'],'trusted_template_export':assembly['trusted_template_export'],'question':assembly['question'],'source_model':assembly['source_model'],'admissibility':assembly['admissibility'],'witness_source':assembly['witness_source'],'witness_compile':assembly['witness_compile'],'witness_replay':assembly['witness_replay'],'manager_inspection':inspection,'source_derivation_provenance':ref(w/'witness-derivation-round7.json'),'prior_adoption':ref(BASE/'projector-target-adoption-round7.json'),'selected_types':[d['elaborated_type'] for d in t['declarations']],'trusted_closure_refs':len(closure),'trusted_closure':closure,'future_write_exclusion_design':future,'actual_current_grants':actual,'pending_register_updates':assembly['pending_register_updates'],'native_calls':0,'pure_target_validation_seconds':seconds,'verification':'Genuine current manager admission and separate immutable review/policy/target/approval pass unchanged schemas/owner/pure target reader. Full final closure excludes actual A/B/IMPL and prescribed future writes. Later actual rebindings and originating-team scientific/current acceptance remain separate.','limitations':limits}
p=BASE/'projector-target-adoption-reader-r8.json'
with p.open('x') as f:json.dump(record,f,indent=2);f.write('\n')
print(json.dumps({'adoption':ref(p),'target':target_ref,'approval':approval_ref,'trusted_closure_refs':len(closure),'pure_seconds':seconds}),flush=True)
