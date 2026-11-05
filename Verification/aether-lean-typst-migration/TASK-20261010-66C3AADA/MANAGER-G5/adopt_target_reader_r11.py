"""Conditional genuine manager approval of inspected reader-R11 independent targets."""
from team import *
import time
from unittest.mock import patch
from contextlib import ExitStack
import os
sys.path.insert(0,str(ROOT/'tools/physics'))
import formal_check as fc
import records_v2 as rec
import run_confined as rc
from source_records import task_record

assert len(sys.argv)==5, 'Supply actual current revision and inspected inspection/assembly/result SHA256 values.'
s=state();expected=int(sys.argv[1]);assert s['revision']==expected and s['orchestration']['stage']=='active'
assert s['orchestration']['writer']=='/root/migration_manager_g5' and s['orchestration']['generation']==5
assert s['orchestration']['assignments']['G5-PROJECTOR-TARGETS']['state']=='completed'
assert s['orchestration']['subtasks']['PROJECTOR-TARGETS']['round']==11
w=BASE.parent/'work/G5-PROJECTOR-TARGETS/reader-r11'
assembly=json.loads((w/'manager-assembly.json').read_bytes())
assert ref(w/'manager-assembly.json')['sha256']==sys.argv[3]
inspection=ref(BASE/'target-reader-r11-final-manager-inspection.json')
assert inspection['sha256']==sys.argv[2]
ir=json.loads((ROOT/inspection['path']).read_bytes())
assert ir['status']=='passed_exact_preparation_pending_genuine_manager_adoption' and not ir['mismatches']
assert ir['assembly']==ref(w/'manager-assembly.json')
assert ir['result']['sha256']==sys.argv[4]
assert ref(ir['result']['path'])==ir['result']
t=copy.deepcopy(assembly['target_payload_pending_trust_policy']);policy=copy.deepcopy(assembly['axiom_policy_payload_pending_review'])
assert not assembly['owner_decisions_written'] and t['trust_policy'] is None and policy['review'] is None
assert t['toolchain']==policy['toolchain']==rc.NATIVE_SELECTION
assert t['problem_version']=='migration-v2-four-module-r10' and t['target_id']=='observer-rest-projector-target-reader-r11'
assert policy['permitted']==['propext','Classical.choice','Quot.sound']
assert policy['forbidden']==['sorryAx','Lean.trustCompiler','Lean.ofReduceBool','Lean.ofReduceNat'] and policy['native_trust']=='forbidden'
binding={'task_path':str((TASKDIR/'task.json').relative_to(ROOT)),'assignment':'MANAGER-G5','actor':'/root/migration_manager_g5','execution':'EXEC-LEAN-TYPST-20261010','generation':5}
assert task_record(binding)==s
manager=s['orchestration']['assignments']['MANAGER-G5']
assert s['orchestration']['manager_id']=='MANAGER-G5'
assert manager['function']=='manager' and manager['state']=='active' and manager['native_id']==binding['actor']
assert manager['generation']==5 and manager['native_receipt'] and manager['role_reads']
for field,digest_field in [('agents_path','agents_sha256'),('role_path','role_sha256')]:
 assert ref(manager['role'][field])['sha256']==manager['role'][digest_field]==manager['role_reads'][digest_field]
assert sum(BASE==ROOT/grant for grant in manager['fit']['writes'])==1
for context in manager['context']: assert ref(context['path'])==context
raw=(TASKDIR/'task.json').read_bytes();digest=hashlib.sha256(raw).hexdigest();admission=BASE/('projector-reader-r11-manager-admission-'+digest+'.json')
assert json.loads(raw)==s
with admission.open('xb') as f:f.write(raw)
manager=s['orchestration']['assignments']['MANAGER-G5']
owner={'binding':binding,'admission':ref(admission),'baseline':manager['baseline']}
rec.manager_owner(owner)
limits=[
 'Approval covers the exact independent target statements, unchanged ordered real-bilinear assumptions and shared semantics, and current reader R13 environment and six retained genuine R10 preparation operations accepted by current checks; no new native execution.',
 'Two sorry bodies remain unaccepted statement carriers. Later candidate and integrated proof closures must reject sorryAx and forbidden native trust mechanisms.',
 'The independently owned supplied witness source is unchanged; the original genuine independently owned R10 compilation/replay and current exact applicability checks provide bounded construction support. Current scientific/nonvacuity acceptance remains with the original distinct proof team.',
 'Adopted-GR pointwise algebra only; no source recovery, global foliation, universal dimension or strengthened hypotheses.',
 'Original proof, negative, restoration, resource and page records remain history. The isolated reader changed; current adapter-dependent formal/review/delivery acceptance requires the originating owners. Unchanged admitted native/source/page evidence retains its original attribution.',
 'Pinned Lean replay is not an independently implemented verifier. Selected native output is human-authorized decimal2,000,000,000 under initial_qualification; no pilot-calibration claim. Both original Foundations representative COMPLETE exports are retained successful history, with individual strict-evidence and scientific obligations still open. Separate128MiB PDF/default/object and all other caps, complete operative traversal and source/write exclusions remain unchanged. This manager adoption launches no native operation.'
]
review={'schema_version':1,'kind':'formal_trust_review','owner':owner,'decision':'approved','environment':assembly['environment'],
 'toolchain':t['toolchain'],'exporter':t['exporter'],'rechecker':t['rechecker'],'native_inventory':assembly['native_inventory'],'limitations':limits}
fc._shape(review,'trust_review');review_ref=fc._write_once(BASE/'projector-trust-review-reader-r11.json',review);rec.manager_owner(owner,record=review_ref)
policy['review']=review_ref;rec.shape(policy,'axiom_policy');policy_ref=fc._write_once(BASE/'projector-axiom-policy-reader-r11.json',policy)
t['trust_policy']=policy_ref;rec.shape(t,'frozen_target');target_ref=fc._write_once(BASE/'projector-frozen-target-reader-r11.json',t)
print(json.dumps({'phase':'typed_review_policy_target_written','task_revision':expected,'target':target_ref}),flush=True)
started=time.monotonic()
with ExitStack() as stack:
 guards=[(name,stack.enter_context(patch.object(obj,name,side_effect=AssertionError('Native or process entry forbidden during manager adoption'))))
         for obj,name in [(rc.NativeSession,'run'),(rc,'_supervise_native'),(subprocess,'Popen'),(os,'system')]]
 rec.target(target_ref)
 guard_counts={name:mock.call_count for name,mock in guards};assert not any(guard_counts.values())
seconds=time.monotonic()-started
evidence=[ref('aether-flow-ontology/lean/AEtherFlow/GRBenchmark/RestProjectorModel.lean'),t['declarations'][0]['target_specification_source'],
 *[d['elaborated_type'] for d in t['declarations']],assembly['environment'],assembly['native_inventory'],assembly['trusted_template_export'],
 assembly['question'],assembly['source_model'],assembly['admissibility'],assembly['witness_source'],assembly['witness_compile'],assembly['witness_replay']]
approval={'schema_version':2,'target':target_ref,'owner':owner,'decision':'approved','evidence':evidence,'limitations':limits}
rec.shape(approval,'target_approval');approval_ref=fc._write_once(BASE/'projector-target-approval-reader-r11.json',approval);rec.manager_owner(owner,record=approval_ref)
closure=fc._trusted_references([target_ref,approval_ref,review_ref,assembly['native_inventory']])
taskwork=str((TASKDIR/'artifacts/orchestration/work').relative_to(ROOT))
future=[taskwork+'/'+a for a in ['G5-PROJECTOR-A','G5-PROJECTOR-B','G5-PROJECTOR-RA','G5-PROJECTOR-RB','G5-PROJECTOR-SEN','G5-PROJECTOR-IMPL','G5-PROJECTOR-REVIEW-A','G5-PROJECTOR-REVIEW-B']]+[
 'Verification/aether-lean-typst-migration/'+TASK+'/work/G5-PROJECTOR-IMPL','aether-flow-ontology/lean/AEtherFlow/GRBenchmark/RestSpace.lean','Research/Problems/observer-rest-projector']
fc._exclude_trusted_writes({'fit':{'writes':future}},closure)
actual={}
for aid in sorted(k for k in s['orchestration']['assignments'] if k.startswith('G5-PROJECTOR-') and k != 'G5-PROJECTOR-TARGETS'):
 a=s['orchestration']['assignments'][aid];fc._exclude_trusted_writes(a,closure);actual[aid]=a['fit']['writes']
assert (TASKDIR/'task.json').read_bytes()==raw
record={'status':'approved_exact_current_runtime_targets','task_revision':expected,'owner':owner,'trust_review':review_ref,'axiom_policy':policy_ref,
 'frozen_target':target_ref,'target_approval':approval_ref,'environment':assembly['environment'],'native_inventory':assembly['native_inventory'],
 'shared_compile':assembly['shared_compile'],'trusted_template_export':assembly['trusted_template_export'],'question':assembly['question'],
 'source_model':assembly['source_model'],'admissibility':assembly['admissibility'],'witness_source':assembly['witness_source'],
 'witness_compile':assembly['witness_compile'],'witness_replay':assembly['witness_replay'],'manager_inspection':inspection,
 'source_derivation_provenance':ref(w.parent/'witness-derivation-round7.json'),'prior_adoption':ref(BASE/'projector-target-adoption-four-module-r10.json'),
 'selected_types':[d['elaborated_type'] for d in t['declarations']],'trusted_closure_refs':len(closure),'trusted_closure':closure,
 'future_write_exclusion_design':future,'actual_current_grants':actual,'pending_register_updates':assembly['pending_register_updates'],
 'native_calls':0,'forbidden_entry_counts':guard_counts,'pure_target_validation_seconds':seconds,
 'admission_attribution':'Public task_record and explicit current active manager/native/generation/role/context/exact-grant checks precede the immutable Task capture; installed manager_owner validates the exact saved authority and each approval namespace. The worker-only admitted_scope rejection is preserved; no worker scope is fabricated. Capture alone supplies no authority.',
 'verification':'Genuine current manager review/policy/target/approval and public target reader; complete final approval graph excludes actual and prescribed future writes. Later current participant grants and full scientific acceptance remain separate.',
 'limitations':limits}
p=BASE/'projector-target-adoption-reader-r11.json'
with p.open('x') as f:json.dump(record,f,indent=2);f.write('\n')
print(json.dumps({'adoption':ref(p),'target':target_ref,'approval':approval_ref,'trusted_closure_refs':len(closure),'pure_seconds':seconds}),flush=True)
