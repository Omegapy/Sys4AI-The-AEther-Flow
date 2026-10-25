"""Genuine manager approval of exact current statements and independent support."""
from team import *
from unittest.mock import patch
sys.path.insert(0,str(ROOT/'tools/physics'));import formal_check as fc;import records_v2 as rec;import run_confined as rc
s=state();assert s['revision']==676 and s['orchestration']['assignments']['G5-PROJECTOR-TARGETS']['state']=='completed'
w=ROOT/'Verification/aether-lean-typst-migration'/TASK/'work/G5-PROJECTOR-TARGETS'
assembly=json.loads((w/'manager-assembly-round7.json').read_bytes());previous=json.loads((w/'manager-assembly-round6.json').read_bytes())
inspection=ref(str((BASE/'projector-targets-final-inspection-round7.json').relative_to(ROOT)));assert inspection['sha256']=='86c3c5c3684894dbd7e22a985a2744df70331e7bc40e14d854380e49704df20b'
assert json.loads((ROOT/inspection['path']).read_bytes())['status']=='passed'
assert ref(str((w/'manager-assembly-round7.json').relative_to(ROOT)))['sha256']=='1a1def52eab69df2ab3bb08d53061749279b5ebfec972db002f3f203fc81ce0d'
t=copy.deepcopy(assembly['target_payload_pending_trust_policy']);policy=copy.deepcopy(assembly['axiom_policy_payload_pending_review'])
allowed={'environment_closure','source_model','question','target_id','problem_version'}
assert {k:v for k,v in t.items() if k not in allowed}=={k:v for k,v in previous['target_payload_pending_trust_policy'].items() if k not in allowed}
allowed_policy={'trusted_execution_closure','native_mechanism_inventory','policy_id'}
assert {k:v for k,v in policy.items() if k not in allowed_policy}=={k:v for k,v in previous['axiom_policy_payload_pending_review'].items() if k not in allowed_policy}
assert not assembly['owner_decisions_written'] and t['trust_policy'] is None and policy['review'] is None
raw=(TASKDIR/'task.json').read_bytes();digest=hashlib.sha256(raw).hexdigest();admission=BASE/('projector-manager-admission-'+digest+'.json')
with admission.open('xb') as stream:stream.write(raw)
manager=s['orchestration']['assignments']['MANAGER-G5'];binding=dict(task_path=str((TASKDIR/'task.json').relative_to(ROOT)),assignment='MANAGER-G5',actor='/root/migration_manager_g5',execution='EXEC-LEAN-TYPST-20261010',generation=5)
owner=dict(binding=binding,admission=ref(str(admission.relative_to(ROOT))),baseline=manager['baseline'])
assert (TASKDIR/'task.json').read_bytes()==raw
rec.manager_owner(owner)
limits=['Approval covers exact independent target statements, unchanged shared semantics and current qualified execution environment.',
 'Two sorry bodies are unaccepted statement carriers; actual candidate proof closure must reject sorryAx and forbidden native trust mechanisms.',
 'The independently owned exact supplied witness has current qualified compilation and fresh replay. This is construction support; independent scientific/nonvacuity acceptance remains original009.',
 'Adopted-GR pointwise real-bilinear algebra only; no source recovery, global foliation, universal dimension or strengthened hypotheses.',
 'The pilot_calibrated profile identity is genuinely qualified, but integrated positive, both restored-between negatives and actual final resource sufficiency remain original009.',
 'Pinned Lean fresh replay is not an independently implemented verifier; resource observations retain sampled/cooperative versus per-file limits.']
review=dict(schema_version=1,kind='formal_trust_review',owner=owner,decision='approved',environment=assembly['environment'],toolchain=t['toolchain'],exporter=t['exporter'],rechecker=t['rechecker'],native_inventory=assembly['native_inventory'],limitations=limits)
fc._shape(review,'trust_review');review_ref=fc._write_once(BASE/'projector-trust-review-r7.json',review);rec.manager_owner(owner,record=review_ref)
policy['review']=review_ref;rec.shape(policy,'axiom_policy');policy_ref=fc._write_once(BASE/'projector-axiom-policy-r7.json',policy)
t['trust_policy']=policy_ref;rec.shape(t,'frozen_target');target_ref=fc._write_once(BASE/'projector-frozen-target-r7.json',t)
with patch.object(rc.NativeSession,'run',side_effect=AssertionError('Native launch forbidden during manager adoption')) as native,patch.object(rc,'_supervise_native',side_effect=AssertionError('Supervisor forbidden during manager adoption')) as supervisor:
 rec.target(target_ref)
 assert native.call_count==supervisor.call_count==0
# Approval uses operative support only; complete original derivation remains in the separately inspected full result.
evidence=[ref('aether-flow-ontology/lean/AEtherFlow/GRBenchmark/RestProjectorModel.lean'),t['declarations'][0]['target_specification_source'],*[d['elaborated_type'] for d in t['declarations']],assembly['environment'],assembly['native_inventory'],assembly['trusted_template_export'],assembly['question'],assembly['source_model'],assembly['admissibility'],assembly['witness_source'],assembly['witness_compile'],assembly['witness_replay']]
approval=dict(schema_version=2,target=target_ref,owner=owner,decision='approved',evidence=evidence,limitations=limits)
rec.shape(approval,'target_approval');approval_ref=fc._write_once(BASE/'projector-target-approval-r7.json',approval);rec.manager_owner(owner,record=approval_ref)
closure=fc._trusted_references([target_ref,approval_ref,review_ref,assembly['native_inventory']])
taskwork=str((TASKDIR/'artifacts/orchestration/work').relative_to(ROOT));future=[taskwork+'/'+a for a in ['G5-PROJECTOR-A','G5-PROJECTOR-B','G5-PROJECTOR-IMPL']]+['Verification/aether-lean-typst-migration/'+TASK+'/work/G5-PROJECTOR-IMPL','aether-flow-ontology/lean/AEtherFlow/GRBenchmark/RestSpace.lean','Research/Problems/observer-rest-projector']
fc._exclude_trusted_writes({'fit':{'writes':future}},closure)
actual={}
for aid in ['G5-PROJECTOR-A','G5-PROJECTOR-B']:
 a=s['orchestration']['assignments'][aid];fc._exclude_trusted_writes(a,closure);actual[aid]=a['fit']['writes']
assert (TASKDIR/'task.json').read_bytes()==raw
record=dict(status='approved_exact_current_targets_and_supported_witness',task_revision=s['revision'],owner=owner,trust_review=review_ref,axiom_policy=policy_ref,frozen_target=target_ref,target_approval=approval_ref,environment=assembly['environment'],native_inventory=assembly['native_inventory'],shared_compile=assembly['shared_compile'],trusted_template_export=assembly['trusted_template_export'],question=assembly['question'],source_model=assembly['source_model'],admissibility=assembly['admissibility'],witness_source=assembly['witness_source'],witness_compile=assembly['witness_compile'],witness_replay=assembly['witness_replay'],manager_inspection=inspection,derivation_provenance=ref(str((w/'witness-derivation-round7.json').relative_to(ROOT))),selected_types=[d['elaborated_type'] for d in t['declarations']],trusted_closure_refs=len(closure),trusted_closure=closure,future_write_exclusion_design=future,actual_reserved_candidate_grants=actual,pending_register_updates=assembly['pending_register_updates'],native_calls=0,verification='Actual manager admission and separate immutable review/policy/target/approval pass existing schemas, manager owner and pure target reader. Complete unchanged closure traversal excludes actual A/B and planned implementation writes. Full originating-team/current-version and actual future IMPL grant verification remain required before work.',limitations=limits)
p=ref(save('projector-target-adoption-round7.json',record));print(json.dumps({'adoption':p,'target':target_ref,'approval':approval_ref,'trusted_closure_refs':len(closure)}),flush=True)
