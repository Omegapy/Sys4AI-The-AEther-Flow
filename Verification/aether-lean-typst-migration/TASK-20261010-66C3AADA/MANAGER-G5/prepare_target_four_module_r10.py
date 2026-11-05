"""Conditional preparation after original 011; no ledger mutation or dispatch."""
from team import *
import datetime
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'));import orchestration_state as owner
if len(sys.argv)!=4:raise SystemExit('Supply fresh exact catalog, settings and native/capacity observation files after original 011 completion.')
def keep(n,v):
 p=BASE/n
 with p.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
 return ref(p)
s=state();o=s['orchestration'];a=o['assignments']['G5-PROJECTOR-TARGETS'];st=o['subtasks']['PROJECTOR-TARGETS']
assert o['writer']=='/root/migration_manager_g5' and o['generation']==5 and o['stage']=='active'
assert a['state']=='completed' and a['native_id']=='/root/migration_manager_g5/projector_targets' and st['round']==9
plan=json.loads((ROOT/'Implementation_Plans/Plan_aether-flow-full-lean-4-and-typst-migration_2026-10-10_626FC890/plan.json').read_bytes());units={x['task_id']:x for x in plan['tasks']}
assert units['TASK-011']['status']=='completed' and units['TASK-009']['status']=='in_progress' and len(plan['requirements'])==33 and len(plan['tasks'])==34
catalog_ref,settings_ref,native_ref=[ref(x) for x in sys.argv[1:]]
cat=json.loads((ROOT/catalog_ref['path']).read_bytes());assert not cat['invalid_roles'] and cat['index_status']=='current'
x=next(x for x in cat['valid_roles'] if x['name']=='physics-mathematics-researcher');assert all(x[k]==a['role'][k] for k in ['agents_sha256','role_sha256'])
for k,h in [('agents_path','agents_sha256'),('role_path','role_sha256')]:assert ref(a['role'][k])['sha256']==a['role'][h]
role=dict(a['role'],catalog=catalog_ref);settings=json.loads((ROOT/settings_ref['path']).read_bytes());assert settings['native_equality'] and settings['effective_model']=='gpt-6-astra' and settings['effective_effort']=='xhigh'
assert hashlib.sha256(pathlib.Path('/Users/alex.omegapy/.codex/config.toml').read_bytes()).hexdigest()==settings['config_sha256']
native=json.loads((ROOT/native_ref['path']).read_bytes());assert native['same_native']==a['native_id'] and native['retained_receipt']==a['observations'][-1]['receipt'] and native['available_slots']>=1
verified={};upstream=[]
for dep in dict.fromkeys(st['baseline']['dependencies']+['NATIVE-DELIVERY','DELIVERY-CHECK','PUBLICATION-INPUTS']):
 v=owner.verified_current(o,dep,s,ROOT,TASKDIR);verified[dep]=v;upstream.extend(artifact_ref(x) for x in v['artifacts']);upstream.extend(v['inspection'])
assert verified['NATIVE-TRUST']['result_id']=='G5-RESULT-NATIVE-R12' and verified['RUNTIME']['result_id']=='G5-RESULT-RUNTIME-R8'
assert verified['NATIVE-DELIVERY']['result_id']=='G5-RESULT-NATIVE-DELIVERY-R9' and verified['DELIVERY-CHECK']['result_id']=='G5-RESULT-DELIVERY-CHECK-R6' and verified['PUBLICATION-INPUTS']['result_id']=='G5-RESULT-PUBLICATION-INPUTS-R7'
own='Verification/aether-lean-typst-migration/'+TASK+'/work/G5-PROJECTOR-TARGETS';w=ROOT/own
names=['witness-derivation-round7.json','template02/AEtherFlow/GRBenchmark/RestSpace.lean','witness-source-r7/AEtherFlow/GRBenchmark/RestProjectorWitness.lean']+[f'runtime-r9/{n}' for n in ['native-driver.py','typed-driver.py','actual-native-evidence.json','native-chain.json','operative-evidence.json','question.json','source-model.json','admissibility.json','result.json','result-leaf.json','manager-assembly.json','environment.json','native-inventory.json','export-type-checks.json','witness-source-checks.json','typed-field-deltas.json','final-terminal-receipt.json']]
sources=[*upstream,*[ref(w/n) for n in names]]
for n in ['tools/physics/formal_check.py','tools/physics/run_confined.py','tools/physics/source_records.py','tools/physics/records_v2.py','tools/physics/schema/formal-runtime-v1.json','aether-flow-ontology/lean/Tools/Export.lean','aether-flow-ontology/lean/AEtherFlow/GRBenchmark/RestProjectorModel.lean','control_records/physics/native-profiles/human-authorized-four-module-v1-r12.json','control_records/physics/runtime-selection-four-module-r7.json','tools/runtime/runtime-inputs.json']:
 sources.append(ref(n))
sources.extend(ref(BASE/n) for n in ['target-runtime-r9-final-manager-inspection.json','projector-target-adoption-runtime-r9.json','target-runtime-r9-native-terminal-observation.json','export-ceiling-2000000000-human-authority.json'])
sources.extend([catalog_ref,settings_ref,native_ref]);sources=list({x['path']:x for x in sources}.values());assert len(sources)<200
for rr in sources:assert ref(rr['path'])==rr and (ROOT/rr['path']).stat().st_size<=250000
current=keep('target-four-module-r10-current-observation.json',dict(at=datetime.datetime.now(datetime.timezone.utc).isoformat(),task_revision=s['revision'],plan_revision=plan['revision'],prerequisite_verifications=verified,native_observation=native_ref,settings=settings_ref,scope='Original 011 genuinely complete and 009 active; full original six-function scientific team and all later units retained.'))
sources.append(current)
text=(BASE/'target-four-module-r10-conditional-instructions.md').read_text();parts=text.split('\n\n');assert parts[1].startswith('This is preparation only.')
parts[1]='This is the actual same-owner independent target round 10 handoff at Task revision '+str(s['revision'])+' and Plan revision '+str(plan['revision'])+'. Original 011 is genuinely complete and 009 active. Current NATIVE R12, RUNTIME R8, PUBLICATION R7, DELIVERY R9, independent CONSUMER R6, INTERFACES and RECORDS-ADMISSION are verified. The same stopped G5-PROJECTOR-TARGETS native, role, inherited gpt-6-astra/xhigh and original three criteria remain. Required reading only follows the committed material input handoff; fresh actual acknowledgement/read commit, genuine current admission/checkpoints and a NEW substantive release precede work. All 33 requirements, 34 units and nine papers and separate six-function scientific team remain.'
text='\n\n'.join(parts);ip=BASE/'target-four-module-r10-instructions.md'
with ip.open('x') as f:f.write(text)
b=copy.deepcopy(st['baseline']);b.update(objective='Renew independently owned projector target, environment and witness execution bindings under the verified prepared-runtime successor, preserving exact mathematical source and types.',authority='Existing full-plan implementation after current runtime/native/independent delivery gates, limited to originating independent target evidence.',deliverable='Genuine affected qualified execution successors, exact source/type/provenance comparisons and immutable pending target/policy assembly with complete operative closure.',stop='Bounded original three-criterion current preparation or exact observed gate; stop helpers/writes. No scientific redesign, manager approval, protected source change or qualification campaign.')
policy=artifact_ref('G5-POLICY-PROJECTOR-TARGETS');contract=dict(task_id=TASK,execution_id=o['execution_id'],generation=5,assignment_id=a['assignment_id'],native_id=a['native_id'],subtask='PROJECTOR-TARGETS',proposed_round=10,role=role,criteria=b['criteria'],requirements=b['requirements'],reads=b['reads'],writes=b['writes'],protected=b['protected'],sources=sources,policy=policy,current_observation=current,instructions_file=ref(ip),instructions=text,required_reads=['SOUL.md','ROLE.md','SPECS.md','README.md',role['agents_path'],role['role_path'],'Policies/physics-research.md','Policies/physics-publication.md','.agents/skills/communication/SKILL.md','.agents/skills/collaborate/SKILL.md'],scope='Same generic independent target owner; own evidence root only. No nested agent, current Foundations content, canonical Task/Plan/role/knowledge/Git mutation or external distribution.')
cp=keep('contract-G5-PROJECTOR-TARGETS-four-module-r10.json',contract);b['inputs']=[policy,cp]
for k in ['category','criteria','requirements','dependencies','slots','reads','writes','protected','implementation_required']:assert b[k]==st['baseline'][k]
fit=copy.deepcopy(a['fit']);fit.update(objective=b['objective'],deliverable=b['deliverable'],stop=b['stop'],authority=b['authority'],rationale='Same independent mathematical target producer renews genuine affected qualified chains with unchanged source/type meaning and distinct later proof/scientific acceptance.')
definition=dict(subtask_id='PROJECTOR-TARGETS',baseline=b,reason='Prepared-runtime/profile successor requires genuine affected independent target and witness execution renewal; retain all original scientific premises, criteria and separate proof team.');owner.validate_event_data('subtask.revise',definition)
prepared=keep('target-four-module-r10-prepared.json',dict(contract=cp,definition=definition,fit=fit,role=role,sources=sources,instructions=ref(ip),current_observation=current,canonical_mutations=0,native_wakes=0))
request=keep('target-four-module-r10-revise-request.json',dict(label='target-four-module-r10-revise',kind='subtask.revise',data=definition,summary='Freeze same independent target runtime renewal after current original 011 completion.',evidence=[cp['path']+' SHA256 '+cp['sha256'],prepared['path']+' SHA256 '+prepared['sha256']],current_summary='Original 009 active for current target and full originating proof-team renewal; all 33 requirements, 34 units and nine papers remain.',next_step='Observe actual definition terminal, then exact nonwaking packet/input commit/same-native required reading and fresh admission/checkpoint/new release.'))
print(json.dumps(dict(contract=cp,prepared=prepared,request=request,sources=len(sources))),flush=True)
