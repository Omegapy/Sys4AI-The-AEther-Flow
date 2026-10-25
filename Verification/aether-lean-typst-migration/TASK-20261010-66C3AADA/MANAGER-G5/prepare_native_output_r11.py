"""Prepare the same native owner's exact authorized output change; no canonical write/wake."""
from team import *
import datetime
sys.path.insert(0, str(ROOT/'.agents/skills/agent-task/scripts'))
import orchestration_state as owner

def keep(name, value):
    p = BASE/name
    with p.open('x') as f:
        json.dump(value, f, indent=2); f.write('\n')
    return ref(p)

s=state(); o=s['orchestration']; a=o['assignments']['G5-NATIVE']; st=o['subtasks']['NATIVE-TRUST']
assert s['revision']==1207 and o['writer']=='/root/migration_manager_g5' and o['generation']==5
assert a['state']=='completed' and a['native_id']=='/root/migration_manager_g5/native_trust' and st['round']==10
assert all(o['assignments']['G5-FOUNDATIONS-'+x]['state']=='completed' for x in ['A','B'])
plan_path=ROOT/'Implementation_Plans/Plan_aether-flow-full-lean-4-and-typst-migration_2026-10-10_626FC890/plan.json'
plan=json.loads(plan_path.read_bytes()); units={t['task_id']:t for t in plan['tasks']}
assert plan['revision']==395 and units['TASK-007']['status']=='in_progress' and units['TASK-006']['status']=='completed'
assert units['TASK-010']['status']=='completed' and units['TASK-015']['status']=='blocked'
assert len(plan['requirements'])==33 and len(plan['tasks'])==34
cat=json.loads((BASE/'catalog-native-output-r11.json').read_bytes()); assert cat['index_status']=='current' and not cat['invalid_roles']
r=next(x for x in cat['valid_roles'] if x['name']=='physics-delivery-engineer')
assert all(r[k]==a['role'][k] for k in ['agents_sha256','role_sha256'])
role=dict(a['role'],catalog=ref(BASE/'catalog-native-output-r11.json'))
settings=json.loads((BASE/'native-output-r11-settings.json').read_bytes())
assert settings['native_equality'] and settings['effective_effort']=='xhigh' and settings['available_slots']==2
awareness=json.loads((BASE/'native-output-r11-scoped-awareness.json').read_bytes())
assert len(awareness)==4 and all(x['returncode']==0 for x in awareness)
authority=ref(BASE/'export-ceiling-2000000000-human-authority.json')
assert authority['sha256']=='3634008f44b08465c1d914aa0963fa8534cf8f8f7fb60ebbba834d48c5d9a194'
own='Verification/aether-lean-typst-migration/'+TASK+'/work/G5-NATIVE'
pre=BASE/'native-output-r11-preimages'; pre.mkdir()
preimages=[]
for name, sha in [('tools/physics/run_confined.py','e6210c3bb634d523fe78dc5fed5a57f6d12578f77a4effa000d64fa8461ff1e9'),('tests/physics/test_native_formal_adapter.py','e41f93f340e0103c3f825825779860683fa69ad12fe5577c5e0425a63312b0e8')]:
    raw=(ROOT/name).read_bytes(); assert hashlib.sha256(raw).hexdigest()==sha
    p=pre/pathlib.Path(name).name
    with p.open('xb') as f: f.write(raw)
    preimages.append(dict(path=name,preimage=ref(p),preimage_sha256=sha))
profiles=[ref(p) for p in sorted((ROOT/'control_records/physics/native-profiles').glob('*.json'))]
preserved=keep('native-output-r11-preserved-profiles.json',dict(profiles=profiles,rule='Every old profile and its historical qualification/run bytes remain immutable; the new selected profile has exactly 2000000000 output bytes and truthful human-authorized provenance.'))
upstream=[]; verifications={}
for dep in st['baseline']['dependencies']:
    d=owner.verified_current(o,dep,s,ROOT,TASKDIR); verifications[dep]=d
    upstream.extend(artifact_ref(x) for x in d['artifacts']); upstream.extend(d['inspection'])
assert verifications['RUNTIME']['result_id']=='G5-RESULT-RUNTIME-R6'
current=keep('native-output-r11-current-observation.json',dict(at=datetime.datetime.now(datetime.timezone.utc).isoformat(),task_revision=s['revision'],plan_revision=plan['revision'],same_native=a['native_id'],canonical_state=a['state'],latest_actual_completion=a['observations'][-1],role_pair_full_read='b34d17',catalog=role['catalog'],settings=ref(BASE/'native-output-r11-settings.json'),awareness=ref(BASE/'native-output-r11-scoped-awareness.json'),upstream_verifications=verifications,stop_inspection=ref(BASE/'foundations-round2-cap-stop-inspection.json'),plan_transition=ref(BASE/'native-output-r11-plan-reopened.json'),plan_terminal=ref(BASE/'native-output-r11-plan-terminal.json'),full_scope='All33 requirements/34 units/ninepapers and six Foundations functions remain; current private partials stay sealed.'))
names=['tools/physics/formal_check.py','tools/physics/source_records.py','tools/physics/records_v2.py','tools/physics/native_delivery.py','tools/physics/native_pdf.py','tools/physics/schema/formal-runtime-v1.json','aether-flow-ontology/lean/Tools/Export.lean','tests/physics/test_formal_reader_reuse.py','control_records/physics/runtime-selection-dependency-v1.json','tools/runtime/runtime-inputs.json']
sources=[ref(n) for n in names]+[ref(own+'/round10/'+n) for n in ['result.json','result-leaf.json','guide.md','qualify.py','check_current.py','boundary-qualification.json','import-qualification.json','final-outer-terminal.json']]+[authority,current,preserved,ref(BASE/'native-output-r11-settings.json'),ref(BASE/'foundations-round2-export-interface-observation.json')]+[x['preimage'] for x in preimages]+upstream
sources=list({x['path']:x for x in sources}.values())
assert len(sources)<200 and all((ROOT/x['path']).stat().st_size<=250000 for x in sources)
assert not any(x['path'] in [p['path'] for p in preimages] for x in sources)
original=(BASE/'native-output-2000000000-r11-instructions-preparation.md').read_text()
head='Preparation only until the actual original-owner definition/input/read/checkpoint release.'
assert original.count(head)==1
instructions=original.replace(head,'Actual same-owner R11 handoff after both original Foundations owners stopped/reconciled at Task1207 and original007 became active at Plan395. This first continuation is required-reading only, then committed assignment.reads, genuine current admission/collaboration checkpoints and a NEW substantive release before any installed edit/profile/native operation.',1)
instructions+='\nThe two mutable installed source paths occur only as named write targets with immutable manager preimages in the current input packet. Before and after installation verify their actual expected bytes; do not make the old live hashes operative current inputs. R10 recipes/results and profiles are explicit historical/prechange provenance after the authorized edit, not current qualifications. Reuse exact prior complete readings with attribution and current hash checks; perform genuinely affected source/semantic/native checks. No private Foundations source, argument, diagnostic, export or page is in this tooling packet.\n'
ip=BASE/'native-output-r11-instructions.md'
with ip.open('x') as f:f.write(instructions)
b=copy.deepcopy(st['baseline'])
b.update(objective='Install the human-authorized exact 2000000000-byte selected native export/staging ceiling, preserving all other protections and qualifying genuinely affected native behavior.',authority='Direct verified human instruction to raise this selected ceiling to decimal2000000000, within the full authorized migration; original generic tooling owner and exact two-file/new-profile scope.',deliverable='Exact native-maximum/comment and affected-test delta, one new selected immutable profile, actual affected test/boundary/import/current-reader evidence, preservation/impact and stopped six-criterion engineering handoff; representative previously blocked full export remains with its original admitted consumer.',rationale='Same originating physics-delivery engineer owns bounded native execution, profiles and provenance; missing runtime objects and scientific candidate work stay separate.',implementation_required=True,writes=[own,'tools/physics/run_confined.py','tests/physics/test_native_formal_adapter.py','control_records/physics/native-profiles'],stop='Return the immutable six-criterion engineering handoff with actual terminals and stop all writes; current independent consumers, representative blocked full export and remaining whole-plan duties remain explicit.')
b['protected']=list(dict.fromkeys([x for x in b['protected'] if x not in b['writes']]+[x['path'] for x in profiles]+['tools/physics/formal_check.py','tests/physics/test_formal_reader_reuse.py','tools/physics/native_pdf.py','control_records/physics/runtime-selection-dependency-v1.json','tools/runtime/runtime-inputs.json']))
policy=artifact_ref('G5-POLICY-NATIVE-TRUST')
contract=dict(task_id=TASK,execution_id=o['execution_id'],generation=5,assignment_id='G5-NATIVE',native_id=a['native_id'],subtask='NATIVE-TRUST',proposed_round=11,role=role,criteria=b['criteria'],requirements=b['requirements'],reads=b['reads'],writes=b['writes'],protected=b['protected'],sources=sources,policy=policy,current_observation=current,human_authority=authority,installed_preimages=preimages,allowed_delta={'runner':'Only native maximum 268435456 to2000000000 and accurate explanatory comment; all other protections/defaults/selection exact.','test':'Only genuinely affected selected-output boundary coverage; preserve default/interim selected gates.','profiles':'Create one new selected immutable native profile through the public API; preserve every old profile.'},instructions_file=ref(ip),instructions=instructions,required_reads=['SOUL.md','ROLE.md','SPECS.md','README.md',role['agents_path'],role['role_path'],'Policies/physics-research.md','Policies/physics-publication.md','.agents/skills/communication/SKILL.md','.agents/skills/collaborate/SKILL.md'],native_limits=dict(total_seconds=300,observed_rss_bytes=4294967296,observed_processes=16,diagnostic_bytes=65536,staging_entries=4096,staging_output_bytes=2000000000),scope='Same original generic owner. No candidate payloads, nested agents, Task/Plan/role/knowledge writes, runtime provisioning, Git mutations or external distribution; no codec prerequisite or extra cap increase.')
cp=keep('contract-G5-NATIVE-output-r11.json',contract); b['inputs']=[policy,cp]
for key in ['category','criteria','requirements','dependencies','slots','reads']:assert b[key]==st['baseline'][key]
fit=copy.deepcopy(a['fit']);fit.update({k:b[k] for k in ['objective','writes','reads','deliverable','stop','rationale','authority']})
definition=dict(subtask_id='NATIVE-TRUST',baseline=b,reason='Direct human authorized decimal2000000000 ceiling; both affected solver owners stopped and original007 active. Same original six criteria/category; only exact native output/test/new-profile scope. Preserve all other protections and actual dependency-specific downstream gates.')
owner.validate_event_data('subtask.revise',definition)
prepared=keep('native-output-r11-prepared.json',dict(contract=cp,definition=definition,fit=fit,role=role,sources=sources,instructions=ref(ip),current_observation=current,prior_context=a['context'],mutable_input_replacements=preimages,canonical_mutations=0,native_wakes=0))
req=keep('native-output-r11-revise-request.json',dict(label='native-output-r11-revise',kind='subtask.revise',data=definition,summary='Freeze same native owner R11 for exact human-authorized 2000000000-byte ceiling and affected qualification, preserving all six original criteria.',evidence=[cp['path']+' SHA256 '+cp['sha256'],prepared['path']+' SHA256 '+prepared['sha256']],current_summary='Both Foundations partial owners stopped; native007 active for authorized selected-output change. Installed change/qualification/representative full export remain pending; all33/34/ninepapers retained.',next_step='After actual definition terminal, exact nonwaking material message, committed assignment.inputs, same native required reads, current admission/checkpoints and NEW release.'))
assert state()['revision']==1207
print(json.dumps(dict(contract=cp,prepared=prepared,request=req,sources=len(sources),profiles_preserved=len(profiles))),flush=True)
