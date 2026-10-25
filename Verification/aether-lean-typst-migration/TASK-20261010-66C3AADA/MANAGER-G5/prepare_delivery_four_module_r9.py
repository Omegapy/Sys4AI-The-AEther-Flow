"""Prepare the same delivery owner's exact affected PDF/runtime renewal."""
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
s=state();o=s['orchestration'];a=o['assignments']['G5-NATIVE-DELIVERY'];st=o['subtasks']['NATIVE-DELIVERY']
assert s['revision']==args.task_revision and o['writer']=='/root/migration_manager_g5' and o['generation']==5 and o['stage']=='active'
assert a['state']=='completed' and a['native_id']=='/root/migration_manager_g5/native_delivery' and st['round']==8
plan=json.loads((ROOT/'Implementation_Plans/Plan_aether-flow-full-lean-4-and-typst-migration_2026-10-10_626FC890/plan.json').read_bytes());units={x['task_id']:x for x in plan['tasks']};assert plan['revision']==423 and units['TASK-010']['status']=='completed' and units['TASK-011']['status']=='in_progress'
assert len(plan['requirements'])==33 and len(plan['tasks'])==34
assert json.loads((BASE/'publication-four-module-r7-tracking-terminal.json').read_bytes())['exit_code']==0
verified={};upstream=[]
for dep in st['baseline']['dependencies']:
 v=owner.verified_current(o,dep,s,ROOT,TASKDIR);verified[dep]=v
 upstream.extend(artifact_ref(x) for x in v['artifacts']);upstream.extend(v['inspection'])
assert verified['NATIVE-TRUST']['result_id']=='G5-RESULT-NATIVE-R12' and verified['PUBLICATION-INPUTS']['result_id']=='G5-RESULT-PUBLICATION-INPUTS-R7'
cat=json.loads(subprocess.check_output([PYTHON,'-B','.agents/skills/manage-subagent-roles/scripts/role_catalog.py','--repo-root','.','list','--format','json'],text=True));assert cat==json.loads((BASE/'catalog-delivery-four-module-r9.json').read_bytes()) and cat['index_status']=='current' and not cat['invalid_roles']
x=next(x for x in cat['valid_roles'] if x['name']=='physics-delivery-engineer');assert all(x[k]==a['role'][k] for k in ['agents_sha256','role_sha256'])
role=dict(a['role'],catalog=ref(BASE/'catalog-delivery-four-module-r9.json'))
settings=json.loads((BASE/'delivery-four-module-r9-settings.json').read_bytes());assert settings['native_equality'] and settings['effective_effort']=='xhigh';assert hashlib.sha256(pathlib.Path('/Users/alex.omegapy/.codex/config.toml').read_bytes()).hexdigest()==settings['config_sha256']
own='Verification/aether-lean-typst-migration/'+TASK+'/work/G5-NATIVE-DELIVERY';native=BASE.parent/'work/G5-NATIVE/round12';shared='aether-flow-ontology/publication/shared/'
pre=BASE/'delivery-four-module-r9-preimages';pre.mkdir();adapter=ROOT/'tools/physics/native_pdf.py';raw=adapter.read_bytes();assert hashlib.sha256(raw).hexdigest()=='20cf078a1cd706fc97e0cd6ff223ab9fb3026b9b89da776096998e9d8c493d10'
with (pre/'native_pdf.py').open('xb') as f:f.write(raw)
selection=ref('control_records/physics/runtime-selection-four-module-r7.json');runner=ref('tools/physics/run_confined.py');assert runner['sha256']=='0dba0538bdb50df4ba1aa1e88701f3bf259282caa74a764889bbf53be6141ceb'
assert selection['sha256']=='b0cfa830185c29ed8dc1d610b144b0793acde29faea17a556075d7966e5e4bd3'
replacements=[('control_records/physics/runtime-selection-dependency-v1.json',selection['path']),('f627588b9b857a3a6444ced5261f87d929ddab958d42649959dacf75218bc525',selection['sha256']),('e6210c3bb634d523fe78dc5fed5a57f6d12578f77a4effa000d64fa8461ff1e9',runner['sha256'])]
post=raw
for before,after in replacements:assert post.count(before.encode())==1;post=post.replace(before.encode(),after.encode())
change=dict(path='tools/physics/native_pdf.py',preimage=ref(pre/'native_pdf.py'),preimage_sha256=hashlib.sha256(raw).hexdigest(),postimage_sha256=hashlib.sha256(post).hexdigest(),allowed_delta='Exactly SELECTION.path, SELECTION.sha256 and RUNNER.sha256; every other byte unchanged.')
profiles=[ref(p) for p in sorted((ROOT/'control_records/physics/native-delivery-profiles').rglob('*')) if p.is_file()]
assert profiles and len({x['path'] for x in profiles})==len(profiles)
assert all(ref(x['path'])==x for x in settings['preserved_profile_bindings'])
assert profiles==settings['preserved_profile_bindings']
preserved=keep('delivery-four-module-r9-preserved-profiles.json',dict(files=profiles,rule='Every existing profile and inventory shard remains byte-identical; new profiles/shards only through the actual API.'))
for name in ['pdf-delivery-r9.json','delivery-r9.json']:assert not (ROOT/'control_records/physics/native-delivery-profiles'/name).exists()
prior_observation=json.loads((BASE/'delivery-runtime-r8-final-native-observation.json').read_bytes())
assert prior_observation['receipt']==a['observations'][-1]['receipt']
current=keep('delivery-four-module-r9-current-observation.json',dict(at=datetime.datetime.now(datetime.timezone.utc).isoformat(),task_revision=s['revision'],plan_revision=plan['revision'],prerequisite_verifications=verified,same_native=a['native_id'],canonical_state=a['state'],retained_actual_stop=a['observations'][-1],retained_native_observation=ref(BASE/'delivery-runtime-r8-final-native-observation.json'),retained_final_inspection=ref(BASE/'delivery-runtime-r8-final-manager-inspection.json'),actual_current_narrow_roster=settings['actual_narrow_roster'],roster_limit=settings['roster_limit'],available_slots=2,capacity_basis=settings['capacity_basis'],role_pair_full_read=settings['role_pair_full_read'],catalog=role['catalog'],settings=ref(BASE/'delivery-four-module-r9-settings.json'),scoped_awareness=ref(BASE/'delivery-four-module-r9-scoped-awareness.json'),scope='Full 33 requirements,34 units,nine papers,six Foundations functions; no sealed content.'))
names=['tools/physics/source_records.py','tools/physics/native_delivery.py','tools/physics/build.py','tools/physics/validate_delivery.py','tools/physics/refresh_publication.py','tools/physics/records_v2.py','tools/physics/formal_check.py','tools/physics/historical_records.py','tools/physics/schema/native-delivery-v1.json','tools/physics/schema/artifact-manifest-v2.json','tools/physics/schema/research-manifest-v2.json','tests/physics/test_changed_delivery_adapter.py','control_records/physics/native-profiles/human-authorized-four-module-v1-r12.json','control_records/physics/runtime-selection-v2.json','tools/runtime/runtime-inputs.json','Verification/aether-lean-typst-migration/'+TASK+'/work/RUNTIME/runtime-compatibility.pdf']
oldnames=['round8/result.json','round8/result-leaf.json','round8/guide.md','round8/qualify.py','round8/check_current.py','round8/qualification-result.json','round8/qualification.json','round8/runtime.json','round8/visual-observation.json','round8/current-reader-result.json','round8/preservation.json','round8/operation-terminals.json','round5/result.json','round5/guide.md','round5/qualify.py','round5/check_current.py','round5/qualification-result.json','round5/qualification.json','round5/runtime.json','round5/visual-observation.json']
sources=[ref(p) for p in names]+[ref(own+'/'+p) for p in oldnames]+[ref(native/n) for n in ['result.json','guide.md','boundary-qualification.json','import-qualification.json']]+[ref(shared+n) for n in ['paper.typ','notation.typ','bibliography.yml','README.md','pins.json']]+[selection,runner,change['preimage'],preserved,current,ref(BASE/'delivery-four-module-r9-settings.json'),*upstream]
sources=list({x['path']:x for x in sources}.values());assert len(sources)<200 and all((ROOT/x['path']).stat().st_size<=250000 for x in sources);assert all(x['path']!='tools/physics/native_pdf.py' for x in sources)
text=(BASE/'delivery-four-module-r9-conditional-instructions.md').read_text();parts=text.split('\n\n');assert parts[1].startswith('This is preparation only.')
parts[1]='This is the actual same-owner Delivery round9 handoff at Task revision '+str(s['revision'])+' and Plan423. PUBLICATION-INPUTS R7, NATIVE R12 and RECORDS-ADMISSION have genuine current verifications; original010 is complete and011 active. The same G5-NATIVE-DELIVERY / native_delivery continues for required reads only, then exact acknowledgement, committed reads, genuine current admission/checkpoints and NEW substantive release. All four original criteria and full33/34/nine-paper scope remain.'
parts[0]='# Original 011 delivery continuation, round 9'
text='\n\n'.join(parts).replace('This remains conditional R9 preparation while the same publication owner completes R7.', 'The same publication owner has completed R7 and its current verification is recorded.')+'\nUse new own round9 paths and new pdf-delivery-r9.json / delivery-r9.json destinations. Verify immutable adapter preimage/current input closure and all unchanged sources before mutation; actual postimage and real current admission afterward. Preserve PDF limits (300 seconds,4GiB sampled RSS,one sampled process,65536 diagnostics,4096entries,128MiB output), separate selected native decimal2000000000 and every other protection. Same actual gpt-6-astra/xhigh with no override. No new provisioning, scientific redesign, native boundary/import rerun or unchanged19-test lifecycle campaign. R5/R8 recipes and evidence retain historical scope.\n'

ip=BASE/'delivery-four-module-r9-instructions.md'
with ip.open('x') as f:f.write(text)
b=copy.deepcopy(st['baseline']);b.update(objective='Adopt only current PDF adapter runtime/runner references and renew genuinely affected PDF and combined-delivery qualification.',authority='Existing full-plan local engineering implementation and actual current runtime/native/publication verification; exact reference-only adapter change and affected PDF qualification through the original owner.',deliverable='Exact adapter successor, new PDF profile/four actual observations/combined runtime, pure current readers and all four original delivery criteria with stopped handoff.',writes=[own,'tools/physics/native_pdf.py','control_records/physics/native-delivery-profiles'],stop='Complete exact four-criterion engineering handoff and stop every helper/write. The distinct current delivery consumer and later scientific/pilot/corpus owners remain required.')
b['protected']=[x for x in b['protected'] if x not in ['tools/physics','tools/physics/native_pdf.py','control_records/physics/native-delivery-profiles']]
b['protected']=list(dict.fromkeys(b['protected']+[x['path'] for x in profiles]+['control_records/physics/runtime-selection-four-module-r7.json']))
policy=artifact_ref('G5-POLICY-NATIVE-DELIVERY')
contract=dict(task_id=TASK,execution_id=o['execution_id'],generation=5,assignment_id=a['assignment_id'],native_id=a['native_id'],subtask='NATIVE-DELIVERY',proposed_round=9,role=role,criteria=b['criteria'],requirements=b['requirements'],reads=b['reads'],writes=b['writes'],protected=b['protected'],sources=sources,policy=policy,current_observation=current,installed_change=change,instructions_file=ref(ip),instructions=text,required_reads=['SOUL.md','ROLE.md','SPECS.md','README.md',role['agents_path'],role['role_path'],'Policies/physics-research.md','Policies/physics-publication.md','.agents/skills/communication/SKILL.md','.agents/skills/collaborate/SKILL.md'],scope='Same original generic engineering owner; no nested agents, canonical Task/Plan/role/knowledge writes, Git mutation, sealed Foundations content or external distribution.')
cp=keep('contract-G5-NATIVE-DELIVERY-four-module-r9.json',contract);b['inputs']=[policy,cp]
for k in ['category','criteria','requirements','dependencies','slots','reads']:assert b[k]==st['baseline'][k]
fit=copy.deepcopy(a['fit']);fit.update(objective=b['objective'],writes=b['writes'],deliverable=b['deliverable'],stop=b['stop'],authority=b['authority'],rationale='Same systems and physics-delivery engineer renews only actually affected qualified PDF/runtime bindings, preserving original source/lifecycle semantics and distinct consumer.')
definition=dict(subtask_id='NATIVE-DELIVERY',baseline=b,reason='Current native runner/runtime and publication pins require the original delivery owner to renew exact PDF adapter/profile/runtime applicability; all four original criteria and independent consumer retained.')
owner.validate_event_data('subtask.revise',definition)
prepared=keep('delivery-four-module-r9-prepared.json',dict(contract=cp,definition=definition,fit=fit,role=role,sources=sources,instructions=ref(ip),current_observation=current,canonical_mutations=0,native_wakes=0))
req=keep('delivery-four-module-r9-revise-request.json',dict(label='delivery-four-module-r9-revise',kind='subtask.revise',data=definition,summary='Freeze the same delivery owner current PDF/runtime renewal after genuine publication and native prerequisites.',evidence=[cp['path']+' SHA256 '+cp['sha256'],prepared['path']+' SHA256 '+prepared['sha256']],current_summary='Original 010 completed; 011 active for actually affected PDF/delivery qualification. All 33 requirements, 34 units and nine papers remain; no scientific completion.',next_step='Observe actual definition terminal, then exact material message, current assignment.inputs, same-native read-only continuation and fresh admission/checkpoint/new release.'))
print(json.dumps(dict(contract=cp,prepared=prepared,request=req,sources=len(sources),preserved_profiles=len(profiles),adapter_postimage=change['postimage_sha256'])),flush=True)
