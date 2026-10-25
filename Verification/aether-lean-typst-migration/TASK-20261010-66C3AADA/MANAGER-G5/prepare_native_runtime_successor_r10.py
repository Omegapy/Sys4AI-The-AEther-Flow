"""Prepare the original native owner's finite successor; no dispatch or canonical writes."""
from team import *
import datetime
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'))
import orchestration_state as owner
def keep(name,v):
    p=BASE/name
    with p.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
    return ref(p)
s=state();o=s['orchestration'];a=o['assignments']['G5-NATIVE'];st=o['subtasks']['NATIVE-TRUST']
assert s['revision']==1068 and o['writer']=='/root/migration_manager_g5' and o['generation']==5
assert a['state']=='completed' and a['native_id']=='/root/migration_manager_g5/native_trust' and st['round']==9
v=owner.verified_current(o,'RUNTIME',s,ROOT,TASKDIR);assert v['result_id']=='G5-RESULT-RUNTIME-R6'
plan_path=ROOT/'Implementation_Plans/Plan_aether-flow-full-lean-4-and-typst-migration_2026-10-10_626FC890/plan.json'
plan=json.loads(plan_path.read_bytes());units={t['task_id']:t for t in plan['tasks']}
assert plan['revision']==336 and units['TASK-006']['status']=='completed' and units['TASK-007']['status']=='in_progress'
assert len(plan['requirements'])==33 and len(plan['tasks'])==34
cat=json.loads((BASE/'catalog-native-runtime-successor-r10.json').read_bytes());assert cat['index_status']=='current' and not cat['invalid_roles']
selected=next(x for x in cat['valid_roles'] if x['name']=='physics-delivery-engineer')
assert all(selected[k]==a['role'][k] for k in ['agents_sha256','role_sha256'])
role=dict(a['role'],catalog=ref(BASE/'catalog-native-runtime-successor-r10.json'))
settings=json.loads((BASE/'native-runtime-successor-r10-settings.json').read_bytes());assert settings['native_equality'] and settings['effective_effort']=='xhigh'
own='Verification/aether-lean-typst-migration/'+TASK+'/work/G5-NATIVE'
pre=BASE/'native-runtime-successor-r10-preimages';pre.mkdir()
runner=ROOT/'tools/physics/run_confined.py';raw=runner.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='5e2e26fbe6767fd26dc95a922a5fcbebe784e3d32fc7a86691b04fbde1db7439'
with (pre/'run_confined.py').open('xb') as f:f.write(raw)
oldpath=b'control_records/physics/runtime-selection-v2.json';oldhash=b'9a42303a2cc42821de80153e10e916d94cd9bb5725cc25db3aafd4efb9fd0db2'
assert raw.count(oldpath)==raw.count(oldhash)==1
selection=ref('control_records/physics/runtime-selection-dependency-v1.json');assert selection['sha256']=='f627588b9b857a3a6444ced5261f87d929ddab958d42649959dacf75218bc525'
post=raw.replace(oldpath,selection['path'].encode()).replace(oldhash,selection['sha256'].encode())
change=dict(path='tools/physics/run_confined.py',preimage=ref(pre/'run_confined.py'),preimage_sha256=hashlib.sha256(raw).hexdigest(),postimage_sha256=hashlib.sha256(post).hexdigest(),allowed_delta='Only NATIVE_SELECTION.path and NATIVE_SELECTION.sha256; every other byte unchanged.')
profiles=[ref(p) for p in sorted((ROOT/'control_records/physics/native-profiles').glob('*.json'))]
preserved=keep('native-runtime-successor-r10-preserved-profiles.json',dict(profiles=profiles,rule='Every existing profile remains exact; create one new current pilot_calibrated profile through the real API.'))
upstream=[]
for dep in st['baseline']['dependencies']:
    d=owner.verified_current(o,dep,s,ROOT,TASKDIR)
    upstream.extend(artifact_ref(x) for x in d['artifacts']);upstream.extend(d['inspection'])
current=keep('native-runtime-successor-r10-current-observation.json',dict(at=datetime.datetime.now(datetime.timezone.utc).isoformat(),task_revision=s['revision'],runtime_verification=v,plan_revision=plan['revision'],same_native=a['native_id'],canonical_state=a['state'],latest_canonical_observation=a['observations'][-1],
 role_pair_full_read='1a1990',catalog=role['catalog'],native_settings=ref(BASE/'native-runtime-successor-r10-settings.json'),
 actual_roster='Direct collaboration.list_agents reported same native_trust completed, runtime_revalidation completed and manager running; root coordinator remains running, leaving two of four slots.',available_slots=2,
 scoped_awareness=dict(tool_chunk='6c84ed',scopes=['tools/physics','control_records/physics/native-profiles'],state='clear',notices=[],task_writes=0),
 full_scope='33 requirements,34 units,nine papers; six logical Foundations functions and sealed stopped candidates preserved.'))
names=['tools/physics/formal_check.py','tools/physics/source_records.py','tools/physics/records_v2.py','tools/physics/native_delivery.py','tools/physics/schema/formal-runtime-v1.json','aether-flow-ontology/lean/Tools/Export.lean','tests/physics/test_native_formal_adapter.py','tests/physics/test_formal_reader_reuse.py','control_records/physics/runtime-selection-v2.json','tools/runtime/runtime-inputs.json',selection['path'],
 own+'/round8/result.json',own+'/round8/guide.md',own+'/round8/qualify.py',own+'/round8/check_current.py',own+'/round8/boundary-qualification.json',own+'/round8/import-qualification.json',own+'/reader-adoption-r9/result.json',own+'/dependency-route-stage/result.json',own+'/dependency-route-stage/proposal.md',
 str((TASKDIR/'artifacts/orchestration/work/G5-PROJECTOR-SEN/round6/synthesis-round6.json').relative_to(ROOT)),
 'Verification/aether-lean-typst-migration/'+TASK+'/work/G5-PROJECTOR-IMPL/round6-final/resource-applicability.json']
runtime_root=BASE.parent/'work/G5-RUNTIME/dependency-runtime-v5'
sources=[ref(p) for p in names]+[ref(runtime_root/n) for n in ['result.json','result-leaf.json','installed-change-manifest.json','runtime-owner-handoff.json','final-terminal-preservation-receipt.json','apply-attempt5/observation.json','apply-attempt5-outer-terminal.json','compatibility/observation.json','compatibility-outer-terminal.json']]+[
 ref(BASE/'runtime-dependency-round6-final-manager-inspection.json'),ref(BASE/'runtime-dependency-round6-final-native-observation.json'),change['preimage'],preserved,current,ref(BASE/'native-runtime-successor-r10-settings.json'),*upstream]
sources=list({x['path']:x for x in sources}.values())
assert len(sources)<200 and all((ROOT/x['path']).stat().st_size<=250000 for x in sources)
assert all(x['path']!='tools/physics/run_confined.py' for x in sources)
original=(BASE/'native-runtime-successor-conditional-instructions.md').read_text()
paragraphs=original.split('\n\n');assert paragraphs[1].startswith('This preparation grants')
paragraphs[1]='This is the actual same-owner round 10 material handoff after genuine RUNTIME R6 verification at Task1068 and completed original006 to active007 at Plan336. First continuation is required-reading only, followed by committed assignment.reads, genuine current admission and participant checkpoints, then a NEW substantive release. No source write, profile creation or native invocation precedes that release.'
instructions='\n\n'.join(paragraphs)+'\nThe direct current packet replaces the mutable old runner reference with the exact immutable manager preimage. Preserve historical old hashes in prior records; require actual live preimage/postimage checks around the authorized two-field reference edit. Do not restore an operative old runner hash to current immutable assignment/provider inputs. Current public admission and every other input check remain required. Prior R8 recipes/results are historical recipes and observations, not current qualifications. No current Foundation source, argument, export, diagnostic or page is an input.\n'
ip=BASE/'native-runtime-successor-r10-instructions.md'
with ip.open('x') as f:f.write(instructions)
b=copy.deepcopy(st['baseline']);b.update(objective='Adopt the exact installed prepared-runtime selection in the native runner and renew its genuinely affected boundary/import qualification under unchanged limits.',authority='Already authorized full-plan local engineering implementation and current original runtime verification; exact runner-only reference change and actual qualification through the original owner.',
 deliverable='Exact selection-only runner successor, one current pilot profile, genuine eight-observation boundary and four-phase import qualification, complete six-criterion engineering result and stopped handoff.',rationale='Same originating systems/physics-delivery engineer owns confined execution and provenance, without runtime provisioning or scientific acceptance.',implementation_required=True,
 writes=[own,'tools/physics/run_confined.py','control_records/physics/native-profiles'],
 stop='Return actual immutable complete six-criterion engineering handoff and stop all helpers/writes; downstream PDF, target, proof-team, pilot, corpus and Foundations gates remain separate.')
b['protected']=list(dict.fromkeys([x for x in b['protected'] if x not in b['writes']]+[x['path'] for x in profiles]+['tools/physics/formal_check.py','tests/physics/test_formal_reader_reuse.py','tools/physics/native_pdf.py','control_records/physics/runtime-selection-dependency-v1.json','tools/runtime/runtime-inputs.json']))
policy=artifact_ref('G5-POLICY-NATIVE-TRUST')
contract=dict(task_id=TASK,execution_id=o['execution_id'],generation=5,assignment_id='G5-NATIVE',native_id=a['native_id'],subtask='NATIVE-TRUST',proposed_round=10,role=role,criteria=b['criteria'],requirements=b['requirements'],reads=b['reads'],writes=b['writes'],protected=b['protected'],sources=sources,policy=policy,current_observation=current,installed_change=change,instructions_file=ref(ip),instructions=instructions,
 required_reads=['SOUL.md','ROLE.md','SPECS.md','README.md',role['agents_path'],role['role_path'],'Policies/physics-research.md','Policies/physics-publication.md','.agents/skills/communication/SKILL.md','.agents/skills/collaborate/SKILL.md'],
 native_limits=dict(total_seconds=300,observed_rss_bytes=4294967296,observed_processes=16,diagnostic_bytes=65536,staging_entries=4096,staging_output_bytes=268435456),
 scope='Original generic engineering owner only; no sealed candidates, nested agents, Task/Plan/role/memory writes, Git mutation or external distribution.')
cp=keep('contract-G5-NATIVE-runtime-successor-r10.json',contract);b['inputs']=[policy,cp]
for k in ['category','criteria','requirements','dependencies','slots','reads']:assert b[k]==st['baseline'][k]
fit=copy.deepcopy(a['fit']);fit.update(objective=b['objective'],writes=b['writes'],reads=b['reads'],deliverable=b['deliverable'],stop=b['stop'],rationale=b['rationale'],authority=b['authority'])
definition=dict(subtask_id='NATIVE-TRUST',baseline=b,reason='Current RUNTIME R6 is verified and original007 is active. Adopt only the installed successor selection reference and renew actually affected qualifications. Preserve all six original criteria, category, numerical limits and distinct downstream scientific owners.')
owner.validate_event_data('subtask.revise',definition)
prepared=keep('native-runtime-successor-r10-prepared.json',dict(contract=cp,definition=definition,fit=fit,role=role,sources=sources,instructions=ref(ip),current_observation=current,prior_context=a['context'],mutable_input_replacement=dict(old=ref(runner),new=change['preimage']),canonical_mutations=0,native_wakes=0))
req=keep('native-runtime-successor-r10-revise-request.json',dict(label='native-runtime-successor-r10-revise',kind='subtask.revise',data=definition,summary='Freeze the same native owner successor after actual current runtime verification, preserving all original engineering criteria and downstream gates.',evidence=[cp['path']+' SHA256 '+cp['sha256'],prepared['path']+' SHA256 '+prepared['sha256']],current_summary='Runtime unit006 completed; original007 active. Actual affected native qualifications are next; full33 requirements/34units/ninepapers and sealed Foundations retained.',next_step='Observe actual revision terminal, then nonwaking exact material message, current assignment.inputs, same-native followup and fresh required reads/checkpoints/new release.'))
print(json.dumps(dict(contract=cp,prepared=prepared,request=req,sources=len(sources),profiles_preserved=len(profiles),runner_postimage=change['postimage_sha256'])),flush=True)
