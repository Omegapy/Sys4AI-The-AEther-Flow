"""Prepare the same stopped runtime owner's exact installed scope; no Task writes."""
from team import *
import datetime
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'))
import orchestration_state as owner

def keep(name,value):
    p=BASE/name
    if p.exists() and name in ['runtime-four-modules-r7-manager-serial-terminals.json','runtime-four-module-adoption-r8-current-observation.json']:
        prior=json.loads(p.read_bytes())
        if 'observed_at' in value:value['observed_at']=prior['observed_at']
        assert prior==value
        return ref(p)
    with p.open('x') as f:json.dump(value,f,indent=2);f.write('\n')
    return ref(p)
s=state();o=s['orchestration'];a=o['assignments']['G5-RUNTIME'];st=o['subtasks']['RUNTIME']
assert s['revision']==1220 and o['writer']=='/root/migration_manager_g5' and o['generation']==5 and o['stage']=='active'
assert st['round']==7 and a['state']=='completed' and a['native_id']=='/root/migration_manager_g5/runtime_revalidation'
assert all(x['state'] in ('completed','revoked') for x in o['assignments'].values() if x['function']!='manager')
own='Verification/aether-lean-typst-migration/'+TASK+'/work/G5-RUNTIME';r7=own+'/four-module-runtime-r7';install=r7+'/installation';stage=own+'/four-module-adoption-v1'
assert not (ROOT/stage).exists()
scope=json.loads((ROOT/install/'proposed-write-scope.json').read_bytes());writes=scope['write_paths'];assert len(writes)==len(set(writes))==482 and own in writes
inspection=ref(BASE/'runtime-four-modules-r7-final-inspection.json');iv=json.loads((ROOT/inspection['path']).read_bytes());assert iv['status']=='passed_at_staged_scope' and iv['reference_count']==280 and not iv['mismatches']
assert artifact_ref('G5-RUNTIME-R7-STAGING')['sha256']=='d490417abb3017727f9ad8d4536465bde6f2b5a5716050f2307cc0f138dc023a'
native=json.loads((BASE/'runtime-four-modules-r7-native-terminal-observation.json').read_bytes());assert a['observations'][-1]['receipt']==native
catalog=ref(BASE/'catalog-runtime-four-module-adoption-r8.json');cat=json.loads((ROOT/catalog['path']).read_bytes());assert cat['index_status']=='current' and not cat['invalid_roles']
cr=next(x for x in cat['valid_roles'] if x['name']==a['role']['name']);assert all(cr[k]==a['role'][k] for k in ['agents_sha256','role_sha256'])
role=dict(a['role'],catalog=catalog)
settings=ref(BASE/'runtime-four-module-adoption-r8-settings.json');sv=json.loads((ROOT/settings['path']).read_bytes());assert sv['native_equality'] and sv['effective_effort']=='xhigh' and sv['available_slots']==2
awareness=ref(BASE/'runtime-four-module-adoption-r8-awareness.json');aw=json.loads((ROOT/awareness['path']).read_bytes());assert len(aw)==4 and all(x['returncode']==0 and x['result']['curator_awareness']['state']=='clear' for x in aw)
planpath=ROOT/'Implementation_Plans/Plan_aether-flow-full-lean-4-and-typst-migration_2026-10-10_626FC890/plan.json';plan=json.loads(planpath.read_bytes());assert plan['revision']==399 and len(plan['requirements'])==33 and len(plan['tasks'])==34
assert next(x for x in plan['tasks'] if x['task_id']=='TASK-006')['status']=='in_progress'
oldpointer=ref('tools/runtime/runtime-inputs.json');preimage=ref(install+'/runtime-inputs-preimage.json');assert oldpointer['sha256']==preimage['sha256']=='9af01a7882ea85343210be640a05469d61a968fc77d299ce9993052c5c247714'
assert (ROOT/oldpointer['path']).read_bytes()==(ROOT/preimage['path']).read_bytes()
assert sum(x['path']==oldpointer['path'] for x in a['context'])==1
assert ref('tools/physics/run_confined.py')['sha256']=='e720f6208c94694c849551772ace5b7cfdf476b65e247a3ae82c007e64d063fe'
term=keep('runtime-four-modules-r7-manager-serial-terminals.json',dict(stop_failed={'session_id':59443,'initial_chunk':'97ef59','terminal_chunk':'c00208','exit_code':2,'failure':ref(BASE/'runtime-four-modules-r7-stop-failure01.json')},stop={'session_id':61960,'initial_chunk':'ece956','terminal_chunk':'7c34cc','exit_code':0,'revision_after':1219,'execution':ref(BASE/'native-reader-stage-runtime-four-modules-r7-stop-attempt02-execution.json')},artifact={'session_id':68027,'initial_chunk':'014ece','terminal_chunk':'f4bdc9','exit_code':0,'revision_after':1220,'execution':ref(BASE/'native-reader-stage-runtime-four-modules-r7-register-execution.json')},live_manager_helpers=[]))
obs=keep('runtime-four-module-adoption-r8-current-observation.json',dict(observed_at=datetime.datetime.now(datetime.timezone.utc).isoformat(),task_revision=1220,plan_revision=399,task_sha256=ref(TASKDIR/'task.json')['sha256'],same_native=a['native_id'],actual_completed_observation=ref(BASE/'runtime-four-modules-r7-native-terminal-observation.json'),canonical_observation=a['observations'][-1],current_settings=settings,catalog=catalog,role_pair_full_read='1d85ae',scoped_awareness=awareness,serial_terminals=term,inspection=inspection,all_nonmanager_assignments_completed_or_revoked=True,available_slots=2,limits='Current native equality; no override/replacement/roster-omission terminal inference. Foundation private content remains sealed.'))
names=['result.json','result-leaf.json','runtime-stage-report.md','final-handoff-terminal.json','large-provisioning-data-binding.json','installation-preparation-outer-terminals.json','final-checkpoint-outer-terminal.json']
selected=[ref(r7+'/'+n) for n in names]
names=['installation-handoff.json','publisher-operation-manifest.json','publisher-packet-summary.json','publisher-write-language-proof.json','publisher-write-clauses.sb','future-offline-compatibility.json','OfflineFourModuleImports.lean','proposed-write-scope.json','projected-postimages.json','projected-record-publications.json','input-reconciliation.json','trace-retention-preservation.json','python-inputs-preservation.json','runtime-inputs-preimage.json']
selected.extend(ref(install+'/'+n) for n in names)
selected.extend(ref(own+'/dependency-runtime-v5/'+n) for n in ['adoption_supervisor.py','adoption-operation-manifest-v6.json','adoption-apply-intersection.sb','compatibility_supervisor.py','offline-compatibility-manifest-v2.json'])
selected.extend([ref(own+'/dependency-runtime-v4/runtime_publisher_v3.py'),ref(own+'/dependency-runtime-v4/fixture-observations-run1/summary.json'),ref(own+'/dependency-runtime-v5/compatibility/observation.json'),inspection,ref(BASE/'runtime-four-modules-r7-publisher-data-inspection.json'),ref(BASE/'runtime-four-modules-r7-extraction-result-summary.json')])
selected.extend([settings,awareness,obs,term])
selected=list({x['path']:x for x in selected}.values())
for x in selected:assert ref(x['path'])==x and (ROOT/x['path']).stat().st_size<=250000,x['path']
policy=artifact_ref('G5-POLICY-RUNTIME');ip=ref(BASE/'runtime-four-module-adoption-r8-instructions.md');instructions=(ROOT/ip['path']).read_text()
protected=[x for x in st['baseline']['protected'] if x not in ['aether-flow-ontology/lean/.lake','tools/runtime/runtime-inputs.json']]
protected=list(dict.fromkeys(protected+[r7,'control_records/physics/native-profiles/human-authorized-output-v1-r11.json']))
contract=dict(task_id=TASK,execution_id=o['execution_id'],generation=5,assignment_id='G5-RUNTIME',native_id=a['native_id'],subtask='RUNTIME',proposed_round=8,role=role,criteria=st['baseline']['criteria'],requirements=st['baseline']['requirements'],reads=st['baseline']['reads'],writes=writes,protected=protected,policy=policy,sources=selected,current_observation=obs,new_work_root=stage,instructions_file=ip,instructions=instructions,selected_native_output_bytes_preserved=2000000000,closed_installed_destinations=4569,cache_additions=4410,record_additions=69,new_directories=87,immutable_runtime_inputs_preimage=preimage,mutable_input_replacement={'old':oldpointer,'new':preimage},scope='482 Task scope entries do not authorize arbitrary descendants. Only exact publisher data/proof destinations may be changed under current manager executable release; existing files inside envelopes remain protected.',initial_continuation='required_reads_only',actual_apply_requires_exact_new_release=True,no_private_candidate_access=True,large_data_boundary='Use exact bounded provisioning data binding; no Task/physics size/reference expansion.',required_reads=['SOUL.md','ROLE.md','SPECS.md','README.md',role['agents_path'],role['role_path'],'Policies/physics-research.md','Policies/physics-publication.md','.agents/skills/communication/SKILL.md','.agents/skills/collaborate/SKILL.md'])
cp=keep('contract-G5-RUNTIME-four-module-adoption-r8.json',contract)
b=copy.deepcopy(st['baseline']);b.update(objective='Install the exact staged pinned four-module dependency successor and observe separate offline four-import compatibility, preserving existing runtime bytes and the authorized native export ceiling.',authority='Explicit full-plan local provisioning authority, now limited to the reviewed 482 envelopes and exact 4569 publisher destinations; genuine current manager executable releases required for apply and compatibility.',deliverable='Actual coherent installed successor and complete old/new inventory, real offline four-import compatibility, current original three-criterion runtime result and stopped owner handoff.',rationale='Same originating runtime owner adopts its completed authenticated R7 delta through the unchanged tested journaled publisher; qualification and scientific acceptance stay with their distinct original owners.',stop='After actual adoption/compatibility and current original three-criterion evidence, stop all helpers/writes for manager verification; preserve any concrete failed partial state without automatic recovery or bypass.',writes=writes,protected=protected,inputs=[policy,cp])
for k in ['category','criteria','requirements','dependencies','slots','reads','implementation_required']:assert b[k]==st['baseline'][k]
definition=dict(subtask_id='RUNTIME',baseline=b,reason='Actual R7 staging and owner stop are reconciled at Task1220. Bind the exact finite installed scope and frozen pointer preimage for authorized adoption/compatibility, preserving original criteria, pinned versions, 2b native ceiling and separate downstream functions.')
owner.validate_event_data('subtask.revise',definition)
fit=copy.deepcopy(a['fit']);fit.update({k:b[k] for k in ['objective','writes','reads','deliverable','stop','rationale','authority']})
p=keep('runtime-four-module-adoption-r8-prepared.json',dict(contract=cp,definition=definition,fit=fit,role=role,sources=selected,instructions=ip,current_observation=obs,prior_context=a['context'],mutable_input_replacement={'old':oldpointer,'new':preimage},canonical_mutations=0,native_wakes=0))
req=keep('runtime-four-module-adoption-r8-revise-request.json',dict(label='runtime-four-module-adoption-r8-revise',kind='subtask.revise',data=definition,summary='Freeze exact same-owner installed four-module adoption scope, preserving original three runtime criteria and authorized 2b ceiling.',evidence=[cp['path']+' SHA256 '+cp['sha256'],p['path']+' SHA256 '+p['sha256']],current_summary='Four-module staging is complete/stopped and registered. Exact installed adoption and offline compatibility are next; original representative complete export and all 33 requirements/34 units/nine papers remain pending.',next_step='After actual revision terminal, exact nonwaking material packet, committed same-native assignment.inputs, required reads/current public admission/checkpoints and NEW releases.'))
assert state()['revision']==1220
print(json.dumps(dict(contract=cp,prepared=p,instructions=ip,request=req,selected_refs=len(selected),write_scope_count=len(writes))),flush=True)
