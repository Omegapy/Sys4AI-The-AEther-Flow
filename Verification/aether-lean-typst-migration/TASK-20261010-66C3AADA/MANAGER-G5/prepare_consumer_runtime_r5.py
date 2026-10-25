"""Prepare the same independent consumer; no canonical mutation or wake."""
from team import *
import datetime
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'));import orchestration_state as owner
def keep(n,v):
 p=BASE/n
 with p.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
 return ref(p)
s=state();o=s['orchestration'];assert s['revision']==1092 and o['writer']=='/root/migration_manager_g5' and o['generation']==5 and o['stage']=='active'
aid='G5-DELIVERY-CHECK';sid='DELIVERY-CHECK';a=o['assignments'][aid];st=o['subtasks'][sid]
assert a['state']=='completed' and a['native_id']=='/root/migration_manager_g5/delivery_consumer' and st['round']==4
plan=json.loads((ROOT/'Implementation_Plans/Plan_aether-flow-full-lean-4-and-typst-migration_2026-10-10_626FC890/plan.json').read_bytes());assert plan['revision']==351 and next(x for x in plan['tasks'] if x['task_id']=='TASK-011')['status']=='in_progress'
assert len(plan['requirements'])==33 and len(plan['tasks'])==34
upstream=[];verified={}
for dep in [*st['baseline']['dependencies'],'NATIVE-DELIVERY']:
 v=owner.verified_current(o,dep,s,ROOT,TASKDIR);verified[dep]=v;upstream.extend(artifact_ref(x) for x in v['artifacts']);upstream.extend(v['inspection'])
assert verified['NATIVE-DELIVERY']['result_id']=='G5-RESULT-NATIVE-DELIVERY-R8'
assert verified['NATIVE-TRUST']['result_id']=='G5-RESULT-NATIVE-R10' and verified['PUBLICATION-INPUTS']['result_id']=='G5-RESULT-PUBLICATION-INPUTS-R6'
cat=json.loads((BASE/'catalog-consumer-runtime-r5.json').read_bytes());assert not cat['invalid_roles'] and cat['index_status']=='current';x=next(x for x in cat['valid_roles'] if x['name']=='physics-delivery-engineer')
assert all(x[k]==a['role'][k] for k in ['agents_sha256','role_sha256'])
for k,h in [('agents_path','agents_sha256'),('role_path','role_sha256')]:assert ref(a['role'][k])['sha256']==a['role'][h]
role=dict(a['role'],catalog=ref(BASE/'catalog-consumer-runtime-r5.json'))
settings=json.loads((BASE/'consumer-runtime-r5-settings.json').read_bytes());assert settings['native_equality'] and settings['effective_effort']=='xhigh'
assert hashlib.sha256(pathlib.Path('/Users/alex.omegapy/.codex/config.toml').read_bytes()).hexdigest()==settings['config_sha256']
oldstop=ref(BASE/'consumer-r4-terminal-observation-oct18.json');old=json.loads((ROOT/oldstop['path']).read_bytes());assert old['receipt']==a['observations'][-1]['receipt']
own='Verification/aether-lean-typst-migration/'+TASK+'/work/G5-DELIVERY-CHECK';d=BASE.parent/'work/G5-NATIVE-DELIVERY/round8'
rt=ref('control_records/physics/native-delivery-profiles/delivery-r8.json');rv=json.loads((ROOT/rt['path']).read_bytes());assert rv['native_profile']==ref('control_records/physics/native-profiles/pilot-calibrated-v1-r10.json')
current=keep('consumer-runtime-r5-current-observation.json',dict(at=datetime.datetime.now(datetime.timezone.utc).isoformat(),task_revision=1092,plan_revision=351,prerequisite_verifications=verified,same_native=a['native_id'],canonical_state=a['state'],retained_actual_stop=oldstop,retained_receipt=old['receipt'],actual_roster={'tool':'collaboration.list_agents','agents':[{'agent_name':'/root','agent_status':'running'},{'agent_name':'/root/migration_manager_g5','agent_status':'running'},{'agent_name':'/root/migration_manager_g5/native_delivery','agent_status':'completed'},{'agent_name':'/root/migration_manager_g5/publication_inputs','agent_status':'completed'}]},roster_limit='Consumer omitted from current roster; its exact genuine completed receipt equals the latest canonical observation. Omission is not fabricated completion.',available_slots=2,role_pair_full_read='Complete current paired files directly read by manager in this turn',settings=ref(BASE/'consumer-runtime-r5-settings.json'),awareness={'tool_chunk':'bcb99d','scope':own,'state':'clear','exit_code':0,'notices':[],'task_writes':0}))
names=['tools/physics/build.py','tools/physics/native_delivery.py','tools/physics/native_pdf.py','tools/physics/run_confined.py','tools/physics/source_records.py','tools/physics/records_v2.py','tools/physics/formal_check.py','tools/physics/validate_delivery.py','tools/physics/schema/artifact-manifest-v2.json','tools/physics/schema/native-delivery-v1.json','control_records/physics/runtime-selection-dependency-v1.json','tools/runtime/runtime-inputs.json','Verification/aether-lean-typst-migration/'+TASK+'/work/RUNTIME/runtime-compatibility.typ']
oldnames=['round2/result.json','round2/manifest.json','round2/input-verification.json','round2/composition.json','round2/source-preservation.json','round4/oct18/result.json','round4/oct18/result-leaf.json']
sources=[*upstream,rt,*[rv[k] for k in ['native_profile','native_qualification','pdf_profile','pdf_qualification']],*[ref(d/n) for n in ['result.json','guide.md','preservation.json','current-reader-result.json']],*[ref(p) for p in names],*[ref(own+'/'+n) for n in oldnames],oldstop,ref(BASE/'consumer-r4-manager-inspection-oct18.json'),ref(BASE/'consumer-runtime-r5-settings.json'),current]
sources=list({x['path']:x for x in sources}.values());assert len(sources)<200
for rr in sources:assert ref(rr['path'])==rr and (ROOT/rr['path']).stat().st_size<=250000
ip=BASE/'consumer-runtime-successor-r5-instructions.md';instructions=ip.read_text()
b=copy.deepcopy(st['baseline']);b.update(objective='Validate one genuine independent engineering delivery under the current runtime successor, Native R10 and PDF R8 qualifications.',authority='Existing full-plan implementation with genuine current native/publication/delivery verification; original consumer and write grant retained.',deliverable='Immutable current engineering candidate/promoted research_draft, all-page review, real freshness and three original criteria with actual timing and process evidence.',stop='One genuine current delivery and immutable stopped handoff, or first concrete preserved owner gate. No scientific/corpus acceptance, profile/source changes or qualification replay.')
policy=artifact_ref('G5-POLICY-DELIVERY-CHECK')
contract=dict(task_id=TASK,execution_id=o['execution_id'],generation=5,assignment_id=aid,subtask=sid,proposed_round=5,native_id=a['native_id'],role=role,criteria=b['criteria'],requirements=b['requirements'],reads=b['reads'],writes=b['writes'],protected=b['protected'],sources=sources,runtime=rt,policy=policy,current_observation=current,required_reads=['SOUL.md','ROLE.md','SPECS.md','README.md',role['agents_path'],role['role_path'],'.agents/skills/communication/SKILL.md','.agents/skills/collaborate/SKILL.md','Policies/physics-research.md','Policies/physics-publication.md'],instructions_file=ref(ip),instructions=instructions,scope='Same distinct original generic consumer, fixed own evidence root only. No nested agent, installed/profile/Research/canonical PDF/Task/Plan/role/index/knowledge/Git mutation or external distribution. Preserve all 33 requirements, 34 units and nine papers.')
cp=keep('contract-G5-DELIVERY-CHECK-runtime-r5.json',contract);b['inputs']=[policy,cp]
for k in ['category','criteria','requirements','dependencies','slots','reads','writes','protected']:assert b[k]==st['baseline'][k]
fit=copy.deepcopy(a['fit']);fit.update(objective=b['objective'],deliverable=b['deliverable'],stop=b['stop'],authority=b['authority'],rationale='Same independent engineering consumer with genuine nonoverlapping grant; one actually affected current delivery, preserving scientific and qualification separation.')
definition=dict(subtask_id=sid,baseline=b,reason='Runtime and PDF qualification successors require the same independent consumer to exercise one actual current delivery; original three criteria and write scope unchanged.');owner.validate_event_data('subtask.revise',definition)
prepared=keep('consumer-runtime-r5-prepared.json',dict(contract=cp,definition=definition,fit=fit,role=role,sources=sources,instructions=ref(ip),current_observation=current,canonical_mutations=0,native_wakes=0))
request=keep('consumer-runtime-r5-revise-request.json',dict(label='consumer-runtime-r5-revise',kind='subtask.revise',data=definition,summary='Freeze the same independent consumer current runtime delivery after verified native, publication and PDF prerequisites.',evidence=[cp['path']+' SHA256 '+cp['sha256'],prepared['path']+' SHA256 '+prepared['sha256']],current_summary='Original 011 active: PDF engineering verified; independent current delivery pending. Full 33 requirements, 34 units and nine papers retained.',next_step='After actual revision terminal, exact non-waking material message and committed assignment.inputs precede same-native reads, current admission/checkpoints and a new substantive release.'))
print(json.dumps(dict(contract=cp,prepared=prepared,request=request,sources=len(sources))),flush=True)
