"""Prepare the original runtime owner's bounded four-module phase; no canonical write/wake."""
from team import *
import datetime
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'))
import orchestration_state as owner

def keep(name,value):
    p=BASE/name
    if name=='runtime-four-modules-r7-current-observation.json' and p.exists():
        assert ref(p)['sha256']=='581fa9fb143115fd4aaf48fd4bb7302396051fc44f00519c6827179432f8e498'
        prior=json.loads(p.read_bytes())
        for key in ['task_revision','plan_revision','same_native','retained_actual_completion','settings','catalog','scoped_awareness','native_r11_verification','upstream','plan_transition','plan_terminal']:assert prior[key]==value[key]
        return ref(p)
    with p.open('x') as f:json.dump(value,f,indent=2);f.write('\n')
    return ref(p)

s=state();o=s['orchestration'];st=o['subtasks']['RUNTIME'];a=o['assignments']['G5-RUNTIME']
assert s['revision']==1215 and o['writer']=='/root/migration_manager_g5' and o['generation']==5
assert st['round']==6 and a['state']=='completed' and a['native_id']=='/root/migration_manager_g5/runtime_revalidation'
assert all(x['state'] in ('completed','revoked') for x in o['assignments'].values() if x['function']!='manager')
native=owner.verified_current(o,'NATIVE-TRUST',s,ROOT,TASKDIR);assert native['result_id']=='G5-RESULT-NATIVE-R11'
plan_path=ROOT/'Implementation_Plans/Plan_aether-flow-full-lean-4-and-typst-migration_2026-10-10_626FC890/plan.json';plan=json.loads(plan_path.read_bytes());units={t['task_id']:t for t in plan['tasks']}
assert plan['revision']==399 and units['TASK-006']['status']=='in_progress' and all(units[x]['status']=='blocked' for x in ['TASK-007','TASK-008','TASK-010','TASK-015'])
assert len(plan['requirements'])==33 and len(plan['tasks'])==34
cat=json.loads((BASE/'catalog-runtime-four-modules.json').read_bytes());assert cat['index_status']=='current' and not cat['invalid_roles']
selected=next(x for x in cat['valid_roles'] if x['name']==a['role']['name']);assert all(selected[k]==a['role'][k] for k in ['agents_sha256','role_sha256'])
role=dict(a['role'],catalog=ref(BASE/'catalog-runtime-four-modules.json'))
settings=json.loads((BASE/'runtime-four-modules-settings.json').read_bytes());assert settings['native_equality'] and settings['effective_effort']=='xhigh' and settings['available_slots']==2
aware=json.loads((BASE/'runtime-four-modules-scoped-awareness.json').read_bytes());assert len(aware)==4 and all(x['returncode']==0 and x['result']['curator_awareness']['state']=='clear' for x in aware)
intake=ref(BASE/'foundations-round2-four-missing-modules-runtime-intake.json');assert intake['sha256']=='a4ed4359578cae50aef02546a2afb73a84f34364ec74e309bcdd0a237e86a1e7'
gap=json.loads((ROOT/intake['path']).read_bytes());assert len(gap['rows'])==4
own='Verification/aether-lean-typst-migration/'+TASK+'/work/G5-RUNTIME';work=own+'/four-module-runtime-r7';assert not (ROOT/work).exists()
upstream=[];dependencies={}
for dep in st['baseline']['dependencies']:
    d=owner.verified_current(o,dep,s,ROOT,TASKDIR);dependencies[dep]=d;upstream.extend(artifact_ref(x) for x in d['artifacts']);upstream.extend(d['inspection'])
obs=keep('runtime-four-modules-r7-current-observation.json',dict(at=datetime.datetime.now(datetime.timezone.utc).isoformat(),task_revision=1215,plan_revision=399,same_native=a['native_id'],retained_actual_completion=a['observations'][-1],settings=ref(BASE/'runtime-four-modules-settings.json'),catalog=role['catalog'],role_pair_full_read='5b6776',scoped_awareness=ref(BASE/'runtime-four-modules-scoped-awareness.json'),native_r11_verification=native,upstream=dependencies,plan_transition=ref(BASE/'runtime-four-modules-plan-reopened.json'),plan_terminal=ref(BASE/'runtime-four-modules-plan-terminal.json'),scope='No current scientific candidate payloads; actual stopped owners and whole-plan scope preserved.'))
paths=['control_records/physics/runtime-selection-dependency-v1.json','tools/runtime/runtime-inputs.json','aether-flow-ontology/lean/lean-toolchain','aether-flow-ontology/lean/lakefile.toml','aether-flow-ontology/lean/lake-manifest.json','tools/physics/run_confined.py','tools/physics/formal_check.py','tools/physics/source_records.py','tools/physics/native_pdf.py','tools/physics/native_delivery.py','control_records/physics/native-profiles/human-authorized-output-v1-r11.json',own+'/prepared-dependency-v1/prepared-inventory.json']
paths += [own+'/dependency-runtime-v5/'+x for x in ['result.json','result-leaf.json','runtime-owner-report.md','final-terminal-preservation-receipt.json','installed-change-manifest.json','runtime-owner-handoff.json','adoption_supervisor.py']]
paths += [own+'/dependency-runtime-v4/'+x for x in ['result.json','trace-retention.json','runtime_publisher_v3.py']]
paths += [own+'/dependency-runtime-v3/'+x for x in ['result.json','acquisition_driver_v3.py','attempt4/acquisition-manifest.json','attempt4/run-acquisition/result.json','extraction_driver.py','extraction_supervisor.py','extraction/result.json']]
paths += [own+'/dependency-runtime-v2/'+x for x in ['result.json','CacheCoverageV2.lean','entry_index.py','provisioning_supervisor_v3.py','future-operation-packet-v3.json','run-coverage-positive-v2/result.json','run-coverage-missing-v2/result.json','run-entry-fixtures-v4/result.json']]
native_root=BASE.parent/'work/G5-NATIVE/round11'
sources=[ref(x) for x in paths]+[ref(native_root/x) for x in ['result.json','result-leaf.json','guide.md','final-outer-terminal.json']]+[intake,obs,ref(BASE/'runtime-four-modules-settings.json'),ref(BASE/'native-output-r11-final-manager-inspection.json'),ref(BASE/'native-output-r11-manager-assessment.json')]+[x['source'] for x in gap['rows']]+upstream
sources=list({x['path']:x for x in sources}.values());assert len(sources)<200
for x in sources:assert ref(x['path'])==x and (ROOT/x['path']).stat().st_size<=250000
original=(BASE/'runtime-four-modules-conditional-instructions.md').read_text();needle='Conditional preparation only. It grants no assignment, wake, acquisition, installation or current completion.';assert original.count(needle)==1
instructions=original.replace(needle,'Actual same-owner R7 initial material packet after verified and stopped NATIVE R11 at Task1215 and runtime006 activation at Plan399. First continuation is required-reading only; committed reads, genuine current admission/checkpoints and a NEW substantive release precede source/helper/acquisition/extraction work. This phase grants no installed writes.',1)
instructions+='\nWrite new work under `'+work+'`, with existing own collaboration namespace retained. Every previously produced runtime phase and installed/control/tool/profile file is preserved. Reuse exact existing complete source reads with attributed hashes and perform before-use checks; do not rerun settled unchanged fixtures or perform another general route assessment. Operative large provisioning maps remain in the existing bounded provisioning route, not enlarged Task/physics JSON/reference limits. Only the four public source identities from the intake are inputs; linked private solver-native records are provenance-only and must not be opened for payload/diagnostic/source argument content.\n'
ip=BASE/'runtime-four-modules-r7-instructions.md'
with ip.open('x') as f:f.write(instructions)
b=copy.deepcopy(st['baseline']);b.update(objective='Prepare the exact pinned dependency additions for the four observed missing Mathlib modules through bounded coverage/acquisition/extraction, preserving installed runtime until a later exact installation grant.',authority='Existing explicit full-plan local provisioning authority for observed required dependencies. This initial phase is confined to the original runtime evidence root and concrete manager-released provisioning operations; no installed write or additional output-cap change.',deliverable='Actual four-root source/key/artifact map, attributable reuse/missing disposition, bounded acquisition/extraction outcomes and exact no-clobber delta/closed installation packet with preservation and actual terminals. Original runtime criteria remain pending final installed compatibility/verification.',rationale='Same original general runtime worker executing its already validated pinned provisioning pipeline for four concrete source-backed gaps; no new scientific reasoning or unbounded infrastructure design.',writes=[own],implementation_required=True,stop='Return the finite immutable prepared delta/installation packet and actual helper/native stop for material installed-scope admission. Do not claim original006 complete before actual installed offline compatibility and all three criteria.')
b['protected']=list(dict.fromkeys(st['baseline']['protected']+['.sys4ai/physics/runtime','aether-flow-ontology/lean/.lake','tools/runtime/runtime-inputs.json','control_records/physics/runtime-selection-dependency-v1.json',own+'/prepared-dependency-v1']+[own+'/dependency-runtime-v'+str(i) for i in range(1,6)]))
policy=artifact_ref('G5-POLICY-RUNTIME')
contract=dict(task_id=TASK,execution_id=o['execution_id'],generation=5,assignment_id='G5-RUNTIME',native_id=a['native_id'],subtask='RUNTIME',proposed_round=7,role=role,criteria=b['criteria'],requirements=b['requirements'],reads=b['reads'],writes=b['writes'],protected=b['protected'],sources=sources,policy=policy,current_observation=obs,selected_roots=gap['selected_roots'],new_work_root=work,installed_writes_authorized=False,selected_native_output_bytes_preserved=2000000000,instructions_file=ref(ip),instructions=instructions,required_reads=['SOUL.md','ROLE.md','SPECS.md','README.md',role['agents_path'],role['role_path'],'Policies/physics-research.md','Policies/physics-publication.md','.agents/skills/communication/SKILL.md','.agents/skills/collaborate/SKILL.md'],scope='Original generic runtime worker only. No private candidate payload, nested agents, Task/Plan/role/knowledge writes, Git mutation, external distribution, tool/version replacement or extra resource increase. Explicit later exact operation and installed-scope gates retained.')
cp=keep('contract-G5-RUNTIME-four-modules-r7.json',contract);b['inputs']=[policy,cp]
for k in ['category','criteria','requirements','dependencies','slots','reads']:assert b[k]==st['baseline'][k]
fit=copy.deepcopy(a['fit']);fit.update({k:b[k] for k in ['objective','writes','reads','deliverable','stop','rationale','authority']})
definition=dict(subtask_id='RUNTIME',baseline=b,reason='Four exact missing prepared objects are separately evidenced; R11 cap installed/qualified and all affected owners stopped. Preserve original3criteria/category/pinned versions; own-root preparation first, closed installed delta only after real evidence and later material grant.')
owner.validate_event_data('subtask.revise',definition)
prepared=keep('runtime-four-modules-r7-prepared.json',dict(contract=cp,definition=definition,fit=fit,role=role,sources=sources,instructions=ref(ip),current_observation=obs,prior_context=a['context'],canonical_mutations=0,native_wakes=0))
request=keep('runtime-four-modules-r7-revise-request.json',dict(label='runtime-four-modules-r7-revise',kind='subtask.revise',data=definition,summary='Freeze same original runtime owner four-module preparation with exact R11 preservation and original three criteria.',evidence=[cp['path']+' SHA256 '+cp['sha256'],prepared['path']+' SHA256 '+prepared['sha256']],current_summary='Native2b installed and R11engineeringverified; four observed prepared-module gaps are next under original006. Sealed Foundations/current representative full export and all33/34/ninepapers remain.',next_step='After actual definition terminal, exact nonwaking input packet, committed same-owner assignment.inputs, required reads/current admission/checkpoints and NEW bounded preparation release. No installed runtime write yet.'))
assert state()['revision']==1215
print(json.dumps(dict(contract=cp,prepared=prepared,request=request,sources=len(sources),installed_writes=False)),flush=True)
