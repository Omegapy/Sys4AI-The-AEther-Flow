"""Freeze the original publication owner's finite runtime-reference continuation."""
from team import *
import datetime
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'))
import orchestration_state as owner

def keep(name,value):
 p=BASE/name
 with p.open('x') as f:json.dump(value,f,indent=2);f.write('\n')
 return ref(p)
s=state();o=s['orchestration'];a=o['assignments']['G5-PUBLICATION-INPUTS'];st=o['subtasks']['PUBLICATION-INPUTS']
assert s['revision']==1076 and o['writer']=='/root/migration_manager_g5' and o['generation']==5 and o['stage']=='active'
assert a['state']=='completed' and a['native_id']=='/root/migration_manager_g5/publication_inputs' and st['round']==5
p=ROOT/'Implementation_Plans/Plan_aether-flow-full-lean-4-and-typst-migration_2026-10-10_626FC890/plan.json';plan=json.loads(p.read_bytes());units={t['task_id']:t for t in plan['tasks']}
assert plan['revision']==346 and units['TASK-010']['status']=='in_progress' and all(units[x]['status']=='completed' for x in ['TASK-006','TASK-007','TASK-008'])
assert len(plan['requirements'])==33 and len(plan['tasks'])==34
upstream=[];verified={}
for dep in st['baseline']['dependencies']:
 v=owner.verified_current(o,dep,s,ROOT,TASKDIR);verified[dep]=v
 upstream.extend(artifact_ref(x) for x in v['artifacts']);upstream.extend(v['inspection'])
assert verified['RUNTIME']['result_id']=='G5-RESULT-RUNTIME-R6'
native=owner.verified_current(o,'NATIVE-TRUST',s,ROOT,TASKDIR);assert native['result_id']=='G5-RESULT-NATIVE-R10'
cat=json.loads(subprocess.check_output([PYTHON,'-B','.agents/skills/manage-subagent-roles/scripts/role_catalog.py','--repo-root','.','list','--format','json'],text=True))
assert cat==json.loads((BASE/'catalog-publication-runtime-successor-r6.json').read_bytes()) and cat['index_status']=='current' and not cat['invalid_roles']
x=next(x for x in cat['valid_roles'] if x['name']=='physics-delivery-engineer');assert all(x[k]==a['role'][k] for k in ['agents_sha256','role_sha256'])
role=dict(a['role'],catalog=ref(BASE/'catalog-publication-runtime-successor-r6.json'))
settings=json.loads((BASE/'publication-runtime-successor-r6-settings.json').read_bytes());assert settings['native_equality'] and settings['effective_effort']=='xhigh'
assert hashlib.sha256(pathlib.Path('/Users/alex.omegapy/.codex/config.toml').read_bytes()).hexdigest()==settings['config_sha256']
own='Verification/aether-lean-typst-migration/'+TASK+'/work/G5-PUBLICATION-INPUTS';shared='aether-flow-ontology/publication/shared/'
pre=BASE/'publication-runtime-successor-r6-preimages';pre.mkdir()
raw=(ROOT/shared/'pins.json').read_bytes();assert hashlib.sha256(raw).hexdigest()=='7ebcaf353ecc172d53734f52df749d19b583673da96b816110206d6a8490c2f1'
with (pre/'pins.json').open('xb') as f:f.write(raw)
oldsel=ref('control_records/physics/runtime-selection-v2.json');selection=ref('control_records/physics/runtime-selection-dependency-v1.json')
assert selection['sha256']=='f627588b9b857a3a6444ced5261f87d929ddab958d42649959dacf75218bc525'
old=json.loads((ROOT/oldsel['path']).read_bytes());new=json.loads((ROOT/selection['path']).read_bytes());assert old['typst']==new['typst']
assert raw.count(oldsel['path'].encode())==raw.count(oldsel['sha256'].encode())==1
post=raw.replace(oldsel['path'].encode(),selection['path'].encode()).replace(oldsel['sha256'].encode(),selection['sha256'].encode())
assert json.loads(post)==dict(json.loads(raw),runtime_selection=selection)
change=dict(path=shared+'pins.json',preimage=ref(pre/'pins.json'),preimage_sha256=hashlib.sha256(raw).hexdigest(),postimage_sha256=hashlib.sha256(post).hexdigest(),allowed_delta='Only runtime_selection.path and runtime_selection.sha256; every other byte remains unchanged.')
current=keep('publication-runtime-successor-r6-current-observation.json',dict(at=datetime.datetime.now(datetime.timezone.utc).isoformat(),task_revision=s['revision'],plan_revision=plan['revision'],prerequisite_verifications=verified,native_engineering_verification=native,same_native=a['native_id'],canonical_state=a['state'],latest_canonical_observation=a['observations'][-1],retained_final_inspection=ref(BASE/'publication-inputs-r5-final-inspection.json'),retained_stop_receipt=ref(BASE/'publication-inputs-r5-753-receipt.json'),actual_current_roster=dict(tool='collaboration.list_agents',agents=[dict(agent_name='/root/migration_manager_g5',agent_status='running'),dict(agent_name='/root/migration_manager_g5/native_trust',agent_status='completed'),dict(agent_name='/root/migration_manager_g5/runtime_revalidation',agent_status='completed')]),roster_limit='Publication native omitted from current roster; actual retained completed receipt and same canonical terminal identity establish the stopped predecessor. No current completed entry is fabricated.',available_slots=2,role_pair_full_read='67d465',catalog=role['catalog'],native_settings=ref(BASE/'publication-runtime-successor-r6-settings.json'),scoped_awareness=dict(tool_chunk='54215e',scopes=[shared.rstrip('/'),own],exit_code=0,state='clear',notices=[],task_writes=0),typst_object_equal=True,comparison_tool='current direct Python JSON equality',scope='All 33 requirements, 34 units and nine papers; sealed Foundations unchanged.'))
history=['round5/result.json','round5/result-leaf.json','round5/field-correspondence.json','round5/preservation-final.json','round5/probe-result.json','round5/visual-review.json','round5/native-shell-terminals.json','bibliography-source-comparison.json','bibliography-correspondence-v2.json','notation-and-label-correspondence.json','figure-generator-inspection.json','api-provenance.json']
sources=[ref(own+'/'+n) for n in history]+[ref(shared+n) for n in ['paper.typ','notation.typ','bibliography.yml','README.md']]+[change['preimage'],oldsel,selection,ref('tools/runtime/runtime-inputs.json'),ref('tools/physics/run_confined.py'),ref('tools/physics/source_records.py'),ref('tools/physics/native_delivery.py'),ref('tools/physics/native_pdf.py'),ref(BASE.parent/'work/G5-NATIVE/round10/result.json'),ref(BASE.parent/'work/G5-NATIVE/round10/guide.md'),ref(BASE/'native-runtime-r10-final-manager-inspection.json'),ref(BASE/'publication-inputs-r5-final-inspection.json'),current,ref(BASE/'publication-runtime-successor-r6-settings.json'),*upstream]
sources=list({x['path']:x for x in sources}.values());assert all((ROOT/x['path']).stat().st_size<=250000 for x in sources)
assert all(x['path']!=change['path'] for x in sources)
text=(BASE/'publication-runtime-successor-conditional-instructions.md').read_text();parts=text.split('\n\n');assert parts[1].startswith('This is preparation only.')
parts[1]='This is the actual same-owner round 6 material handoff at Task revision 1076 and Plan revision 346, with genuine RUNTIME R6 and NATIVE R10 verification and original 010 active. Resume only the existing G5-PUBLICATION-INPUTS / publication_inputs native. First continuation is required-reading only; actual exact acknowledgement, committed assignment.reads, genuine current participant admission and checkpoints, then a NEW substantive release precede any source or result work.'
text='\n\n'.join(parts)+'\nThe manager compared the complete selected Typst objects and found exact JSON equality. The permitted pins successor is the exact path/hash replacement declared in installed_change; verify this yourself before adoption. The live pins path is deliberately absent from immutable current context, replaced by its immutable preimage; require its real live preimage before mutation and exact postimage afterward. Direct current RUNTIME and NATIVE engineering evidence remains distinct from historical R5 native/page observations and future PDF/consumer/scientific qualification. Do not rerun unchanged qualification or rendering. Use round6 for new own evidence; preserve all earlier files and failures. Current native settings are gpt-6-astra/xhigh as directly observed, without overrides; historical settings retain their old attribution. No current Foundations arguments, diagnostics, sources or pages may be inspected.\n'
ip=BASE/'publication-runtime-successor-r6-instructions.md'
with ip.open('x') as f:f.write(text)
b=copy.deepcopy(st['baseline']);b.update(objective='Reconcile the shared publication runtime pin with the installed dependency successor while preserving all original source-input criteria.',authority='Existing full-plan implementation and actual current runtime/native engineering verification; exact runtime-selection path/hash update only.',deliverable='Exact pins.json runtime-reference successor and immutable three-criterion source/current-applicability handoff, with retained native/page attribution and all prior source evidence preserved.',writes=[own,shared+'pins.json'],stop='Return the exact three-criterion result and actual stopped helper/write handoff. No native rendering, proof, PDF qualification or scientific completion claim.')
b['protected']=list(dict.fromkeys(b['protected']+[shared+'bibliography.yml',shared+'README.md']))
policy=artifact_ref('G5-POLICY-PUBLICATION-INPUTS')
contract=dict(task_id=TASK,execution_id=o['execution_id'],generation=5,assignment_id='G5-PUBLICATION-INPUTS',native_id=a['native_id'],subtask='PUBLICATION-INPUTS',proposed_round=6,role=role,criteria=b['criteria'],requirements=b['requirements'],reads=b['reads'],writes=b['writes'],protected=b['protected'],sources=sources,policy=policy,current_observation=current,installed_change=change,instructions_file=ref(ip),instructions=text,required_reads=['SOUL.md','ROLE.md','SPECS.md','README.md',role['agents_path'],role['role_path'],'Policies/physics-research.md','Policies/physics-publication.md','.agents/skills/communication/SKILL.md','.agents/skills/collaborate/SKILL.md'],scope='Same original generic owner. No nested agents, canonical Task/Plan/role/knowledge writes, Git mutation or external distribution. Full 33 requirements, 34 units and nine papers remain.')
cp=keep('contract-G5-PUBLICATION-INPUTS-runtime-r6.json',contract);b['inputs']=[policy,cp]
for k in ['category','criteria','requirements','dependencies','slots','reads']:assert b[k]==st['baseline'][k]
fit=copy.deepcopy(a['fit']);fit.update(objective=b['objective'],writes=b['writes'],deliverable=b['deliverable'],stop=b['stop'],authority=b['authority'],rationale='Same source-faithful publication owner; exact runtime metadata adoption and current source applicability only, with no new scientific or native operation.')
definition=dict(subtask_id='PUBLICATION-INPUTS',baseline=b,reason='Original 010 is active after current runtime/native engineering verification. Preserve all original criteria and history; update only the shared runtime-selection reference through its same owner.')
owner.validate_event_data('subtask.revise',definition)
prepared=keep('publication-runtime-successor-r6-prepared.json',dict(contract=cp,definition=definition,fit=fit,role=role,sources=sources,instructions=ref(ip),current_observation=current,canonical_mutations=0,native_wakes=0))
req=keep('publication-runtime-successor-r6-revise-request.json',dict(label='publication-runtime-r6-revise',kind='subtask.revise',data=definition,summary='Freeze the same publication-input owner runtime successor with all original criteria and exact protected source scope.',evidence=[cp['path']+' SHA256 '+cp['sha256'],prepared['path']+' SHA256 '+prepared['sha256']],current_summary='Original 010 publication applicability is active after runtime/native qualification. Full 33 requirements, 34 units and nine papers remain; Foundations stays sealed pending current prerequisites.',next_step='After actual helper terminal, send the exact material packet without waking, commit assignment.inputs, then resume the same native for required reads, current admission/checkpoints and new release.'))
print(json.dumps(dict(contract=cp,prepared=prepared,request=req,sources=len(sources),postimage_sha256=change['postimage_sha256'])),flush=True)
