"""Prepare the same independent consumer; no canonical mutation or wake."""
from team import *
import datetime
import argparse
parser=argparse.ArgumentParser()
parser.add_argument("--task-revision",required=True,type=int)
args=parser.parse_args()
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'));import orchestration_state as owner
def keep(n,v):
 p=BASE/n
 with p.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
 return ref(p)
s=state();o=s['orchestration'];assert s['revision']==args.task_revision and o['writer']=='/root/migration_manager_g5' and o['generation']==5 and o['stage']=='active'
aid='G5-DELIVERY-CHECK';sid='DELIVERY-CHECK';a=o['assignments'][aid];st=o['subtasks'][sid]
assert a['state']=='completed' and a['native_id']=='/root/migration_manager_g5/delivery_consumer' and st['round']==5
plan=json.loads((ROOT/'Implementation_Plans/Plan_aether-flow-full-lean-4-and-typst-migration_2026-10-10_626FC890/plan.json').read_bytes());assert plan['revision']==427 and next(x for x in plan['tasks'] if x['task_id']=='TASK-011')['status']=='in_progress'
assert len(plan['requirements'])==33 and len(plan['tasks'])==34
preserved_plan=json.loads((BASE/'paused-plan-r425.json').read_bytes());assert plan['requirements']==preserved_plan['requirements']
for old,new in zip(preserved_plan['tasks'],plan['tasks']):
 for k in ['task_id','title','description','requirements','depends_on','acceptance_criteria','verification_steps','target_artifacts']:assert old.get(k)==new.get(k),(old['task_id'],k)
terminal=json.loads((BASE/'delivery-four-module-r9-integration-terminal.json').read_bytes());assert terminal['actual_terminal']['exit_code']==0 and terminal['task_revision']==1264

upstream=[];verified={}
for dep in [*st['baseline']['dependencies'],'NATIVE-DELIVERY']:
 v=owner.verified_current(o,dep,s,ROOT,TASKDIR);verified[dep]=v;upstream.extend(artifact_ref(x) for x in v['artifacts']);upstream.extend(v['inspection'])
assert verified['NATIVE-DELIVERY']['result_id']=='G5-RESULT-NATIVE-DELIVERY-R9' and o['assignments']['G5-NATIVE-DELIVERY']['state']=='completed'
assert verified['NATIVE-TRUST']['result_id']=='G5-RESULT-NATIVE-R12' and verified['PUBLICATION-INPUTS']['result_id']=='G5-RESULT-PUBLICATION-INPUTS-R7'
cat=json.loads((BASE/'catalog-consumer-four-module-r6.json').read_bytes());assert not cat['invalid_roles'] and cat['index_status']=='current';x=next(x for x in cat['valid_roles'] if x['name']=='physics-delivery-engineer')
assert all(x[k]==a['role'][k] for k in ['agents_sha256','role_sha256'])
for k,h in [('agents_path','agents_sha256'),('role_path','role_sha256')]:assert ref(a['role'][k])['sha256']==a['role'][h]
role=dict(a['role'],catalog=ref(BASE/'catalog-consumer-four-module-r6.json'))
settings=json.loads((BASE/'consumer-four-module-r6-settings.json').read_bytes());assert settings['native_equality'] and settings['effective_effort']=='xhigh'
assert hashlib.sha256(pathlib.Path('/Users/alex.omegapy/.codex/config.toml').read_bytes()).hexdigest()==settings['config_sha256']
oldstop=ref(BASE/'consumer-runtime-r5-final-native-observation.json');old=json.loads((ROOT/oldstop['path']).read_bytes());assert old['receipt']==a['observations'][-1]['receipt']
own='Verification/aether-lean-typst-migration/'+TASK+'/work/G5-DELIVERY-CHECK';d=BASE.parent/'work/G5-NATIVE-DELIVERY/round9'
rt=ref('control_records/physics/native-delivery-profiles/delivery-r9.json');rv=json.loads((ROOT/rt['path']).read_bytes());assert rv['native_profile']==ref('control_records/physics/native-profiles/human-authorized-four-module-v1-r12.json')
current=keep('consumer-four-module-r6-current-observation.json',dict(at=datetime.datetime.now(datetime.timezone.utc).isoformat(),task_revision=s['revision'],plan_revision=plan['revision'],prerequisite_verifications=verified,same_native=a['native_id'],canonical_state=a['state'],retained_actual_stop=oldstop,retained_receipt=old['receipt'],actual_narrow_roster=settings['actual_narrow_roster'],roster_limit=settings['roster_limit'],available_slots=2,capacity_basis=settings['capacity_basis'],role_pair_full_read=settings['role_pair_full_read'],settings=ref(BASE/'consumer-four-module-r6-settings.json'),awareness=ref(BASE/'consumer-four-module-r6-scoped-awareness.json')))
names=['tools/physics/build.py','tools/physics/native_delivery.py','tools/physics/native_pdf.py','tools/physics/run_confined.py','tools/physics/source_records.py','tools/physics/records_v2.py','tools/physics/formal_check.py','tools/physics/validate_delivery.py','tools/physics/schema/artifact-manifest-v2.json','tools/physics/schema/native-delivery-v1.json','control_records/physics/runtime-selection-four-module-r7.json','tools/runtime/runtime-inputs.json','Verification/aether-lean-typst-migration/'+TASK+'/work/RUNTIME/runtime-compatibility.typ']
oldnames=['round5/result.json','round5/result-leaf.json','round5/manifest.json','round5/input-preservation.json','round5/final-preservation.json','round5/runtime-consumption.json','round5/freshness-result.json','round5/final-writer-terminal.json','round5/observed-operation-terminals.json','round2/result.json','round2/manifest.json','round2/input-verification.json','round2/composition.json','round2/source-preservation.json','round4/oct18/result.json','round4/oct18/result-leaf.json']
sources=[*upstream,rt,*[rv[k] for k in ['native_profile','native_qualification','pdf_profile','pdf_qualification']],*[ref(d/n) for n in ['result.json','guide.md','preservation.json','current-reader-result.json']],*[ref(p) for p in names],*[ref(own+'/'+n) for n in oldnames],oldstop,ref(BASE/'consumer-runtime-r5-final-manager-inspection.json'),ref(BASE/'consumer-four-module-r6-settings.json'),current]
sources=list({x['path']:x for x in sources}.values());assert len(sources)<200
for rr in sources:assert ref(rr['path'])==rr and (ROOT/rr['path']).stat().st_size<=250000
conditional=(BASE/'consumer-four-module-r6-conditional-instructions.md').read_text();parts=conditional.split('\n\n');assert parts[1].startswith('This is preparation only')
parts[0]='# Current same independent engineering consumer, round 6'
parts[1]='This is the actual same-owner independent consumer R6 handoff at Task'+str(s['revision'])+' / Plan427, after actual current NATIVE R12, PUBLICATION R7 and stopped/verified NATIVE-DELIVERY R9. The SAME G5-DELIVERY-CHECK / delivery_consumer retains its original role/native identity/inherited settings, all three criteria and sole original own evidence root. Original011 remains active until this distinct consumer is genuinely verified. First followup is required-reading only; exact acknowledgement, committed reads, genuine current admission/checkpoints and NEW release precede native work. All33 requirements/34 units/nine papers/six Foundations functions and sealed partials remain.'
instructions='\n\n'.join(parts)
ip=BASE/'consumer-four-module-r6-instructions.md'
with ip.open('x') as stream:stream.write(instructions)
b=copy.deepcopy(st['baseline']);b.update(objective='Validate one genuine independent engineering delivery under the current runtime successor, Native R12 and PDF R9 qualifications.',authority='Existing full-plan implementation with genuine current native/publication/delivery verification; original consumer and write grant retained.',deliverable='Immutable current engineering candidate/promoted research_draft, all-page review, real freshness and three original criteria with actual timing and process evidence.',stop='One genuine current delivery and immutable stopped handoff, or first concrete preserved owner gate. No scientific/corpus acceptance, profile/source changes or qualification replay.')
policy=artifact_ref('G5-POLICY-DELIVERY-CHECK')
contract=dict(task_id=TASK,execution_id=o['execution_id'],generation=5,assignment_id=aid,subtask=sid,proposed_round=6,native_id=a['native_id'],role=role,criteria=b['criteria'],requirements=b['requirements'],reads=b['reads'],writes=b['writes'],protected=b['protected'],sources=sources,runtime=rt,policy=policy,current_observation=current,required_reads=['SOUL.md','ROLE.md','SPECS.md','README.md',role['agents_path'],role['role_path'],'.agents/skills/communication/SKILL.md','.agents/skills/collaborate/SKILL.md','Policies/physics-research.md','Policies/physics-publication.md'],instructions_file=ref(ip),instructions=instructions,scope='Same distinct original generic consumer, fixed own evidence root only. No nested agent, installed/profile/Research/canonical PDF/Task/Plan/role/index/knowledge/Git mutation or external distribution. Preserve all 33 requirements, 34 units and nine papers.')
cp=keep('contract-G5-DELIVERY-CHECK-four-module-r6.json',contract);b['inputs']=[policy,cp]
for k in ['category','criteria','requirements','dependencies','slots','reads','writes','protected']:assert b[k]==st['baseline'][k]
fit=copy.deepcopy(a['fit']);fit.update(objective=b['objective'],deliverable=b['deliverable'],stop=b['stop'],authority=b['authority'],rationale='Same independent engineering consumer with genuine nonoverlapping grant; one actually affected current delivery, preserving scientific and qualification separation.')
definition=dict(subtask_id=sid,baseline=b,reason='Runtime and PDF qualification successors require the same independent consumer to exercise one actual current delivery; original three criteria and write scope unchanged.');owner.validate_event_data('subtask.revise',definition)
prepared=keep('consumer-four-module-r6-prepared.json',dict(contract=cp,definition=definition,fit=fit,role=role,sources=sources,instructions=ref(ip),current_observation=current,canonical_mutations=0,native_wakes=0))
request=keep('consumer-four-module-r6-revise-request.json',dict(label='consumer-four-module-r6-revise',kind='subtask.revise',data=definition,summary='Freeze the same independent consumer current runtime delivery after verified native, publication and PDF prerequisites.',evidence=[cp['path']+' SHA256 '+cp['sha256'],prepared['path']+' SHA256 '+prepared['sha256']],current_summary='Original 011 active: PDF engineering verified; independent current delivery pending. Full 33 requirements, 34 units and nine papers retained.',next_step='After actual revision terminal, exact non-waking material message and committed assignment.inputs precede same-native reads, current admission/checkpoints and a new substantive release.'))
print(json.dumps(dict(contract=cp,prepared=prepared,request=request,sources=len(sources))),flush=True)
