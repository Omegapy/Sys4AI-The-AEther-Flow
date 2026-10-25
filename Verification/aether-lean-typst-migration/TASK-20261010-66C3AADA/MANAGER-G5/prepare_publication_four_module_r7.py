"""Prepare the same publication owner's exact two-field successor after current R12 verification."""
from team import *
import datetime
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'))
import orchestration_state as owner

def keep(name,value):
    path=BASE/name
    with path.open('x') as stream:json.dump(value,stream,indent=2);stream.write('\n')
    return ref(path)

s=state();o=s['orchestration'];a=o['assignments']['G5-PUBLICATION-INPUTS'];st=o['subtasks']['PUBLICATION-INPUTS']
assert s['revision']==1243 and s['status']=='open' and o['writer']=='/root/migration_manager_g5' and o['generation']==5 and o['stage']=='active'
assert a['state']=='completed' and a['native_id']=='/root/migration_manager_g5/publication_inputs' and a['round']==st['round']==6
plan_path=ROOT/'Implementation_Plans/Plan_aether-flow-full-lean-4-and-typst-migration_2026-10-10_626FC890/plan.json'
plan=json.loads(plan_path.read_bytes());units={x['task_id']:x for x in plan['tasks']}
assert plan['revision']==418 and units['TASK-010']['status']=='in_progress'
assert all(units[x]['status']=='completed' for x in ['TASK-006','TASK-007','TASK-008'])
assert len(plan['requirements'])==33 and len(plan['tasks'])==34
assert json.loads((BASE/'native-four-module-r12-tracking-terminal.json').read_bytes())['exit_code']==0
verified={};upstream=[]
for dep in st['baseline']['dependencies']:
    v=owner.verified_current(o,dep,s,ROOT,TASKDIR);verified[dep]=v
    upstream.extend(artifact_ref(x) for x in v['artifacts']);upstream.extend(v['inspection'])
assert verified['RUNTIME']['result_id']=='G5-RESULT-RUNTIME-R8'
native=owner.verified_current(o,'NATIVE-TRUST',s,ROOT,TASKDIR)
assert native['result_id']=='G5-RESULT-NATIVE-R12' and o['assignments']['G5-NATIVE']['state']=='completed'
cat=json.loads(subprocess.check_output([PYTHON,'-B','.agents/skills/manage-subagent-roles/scripts/role_catalog.py','--repo-root','.','list','--format','json'],text=True))
assert cat==json.loads((BASE/'catalog-publication-four-module-r7.json').read_bytes()) and cat['index_status']=='current' and not cat['invalid_roles']
selected=next(x for x in cat['valid_roles'] if x['name']=='physics-delivery-engineer')
assert all(selected[k]==a['role'][k] for k in ['agents_sha256','role_sha256'])
role=dict(a['role'],catalog=ref(BASE/'catalog-publication-four-module-r7.json'))
settings=json.loads((BASE/'publication-four-module-r7-settings.json').read_bytes())
assert settings['native_equality'] and settings['effective_model']=='gpt-6-astra' and settings['effective_effort']=='xhigh'
assert hashlib.sha256(pathlib.Path('/Users/alex.omegapy/.codex/config.toml').read_bytes()).hexdigest()==settings['config_sha256']
own='Verification/aether-lean-typst-migration/'+TASK+'/work/G5-PUBLICATION-INPUTS'
shared='aether-flow-ontology/publication/shared/'
pre=BASE/'publication-four-module-r7-preimages';pre.mkdir()
raw=(ROOT/shared/'pins.json').read_bytes();assert hashlib.sha256(raw).hexdigest()=='258245fa41f2e2a20246c3186ac56719e01a1a5ee366cf8e7c9a969004326deb'
with (pre/'pins.json').open('xb') as stream:stream.write(raw)
oldsel=ref('control_records/physics/runtime-selection-dependency-v1.json')
selection=ref('control_records/physics/runtime-selection-four-module-r7.json')
assert oldsel['sha256']=='f627588b9b857a3a6444ced5261f87d929ddab958d42649959dacf75218bc525'
assert selection['sha256']=='b0cfa830185c29ed8dc1d610b144b0793acde29faea17a556075d7966e5e4bd3'
assert json.loads((ROOT/oldsel['path']).read_bytes())['typst']==json.loads((ROOT/selection['path']).read_bytes())['typst']
assert raw.count(oldsel['path'].encode())==raw.count(oldsel['sha256'].encode())==1
post=raw.replace(oldsel['path'].encode(),selection['path'].encode()).replace(oldsel['sha256'].encode(),selection['sha256'].encode())
assert json.loads(post)==dict(json.loads(raw),runtime_selection=selection)
assert hashlib.sha256(post).hexdigest()=='d7cfacb398b69d90d82003d299c429b4ad6c5ca9f821d3eec49aa8ca3a38e05c'
change=dict(path=shared+'pins.json',preimage=ref(pre/'pins.json'),preimage_sha256=hashlib.sha256(raw).hexdigest(),postimage_sha256=hashlib.sha256(post).hexdigest(),allowed_delta='Only runtime_selection.path and runtime_selection.sha256; every other byte remains unchanged.')
prior_observation=json.loads((BASE/'publication-runtime-r6-final-native-observation.json').read_bytes())
assert prior_observation['receipt']==a['observations'][-1]['receipt']
current=keep('publication-four-module-r7-current-observation.json',dict(at=datetime.datetime.now(datetime.timezone.utc).isoformat(),task_revision=s['revision'],plan_revision=plan['revision'],plan=ref(plan_path),prerequisite_verifications=verified,native_engineering_verification=native,same_native=a['native_id'],canonical_state=a['state'],retained_actual_terminal_observation=ref(BASE/'publication-runtime-r6-final-native-observation.json'),retained_final_inspection=ref(BASE/'publication-runtime-r6-final-manager-inspection.json'),retained_stop_receipt=ref(own+'/round6/final-terminal-receipt.json'),latest_canonical_observation=a['observations'][-1],actual_current_narrow_roster=settings['actual_narrow_roster'],roster_limit=settings['roster_limit'],available_slots=2,capacity_basis=settings['capacity_basis'],role_pair_full_read='f5ccff',catalog=role['catalog'],native_settings=ref(BASE/'publication-four-module-r7-settings.json'),scoped_awareness=ref(BASE/'publication-four-module-r7-scoped-awareness.json'),typst_object_equal=True,scope='Same stopped generic source-input owner; all 33 requirements,34 units,nine papers and sealed Foundations retained.'))
history=['round6/result.json','round6/result-leaf.json','round6/source-applicability.json','round6/adoption.json','round6/execution-terminals.json','round6/final-terminal-receipt.json','round5/result.json','round5/result-leaf.json','round5/field-correspondence.json','round5/preservation-final.json','round5/probe-result.json','round5/visual-review.json','round5/native-shell-terminals.json','bibliography-source-comparison.json','bibliography-correspondence-v2.json','notation-and-label-correspondence.json','figure-generator-inspection.json','api-provenance.json']
sources=[ref(own+'/'+n) for n in history]+[ref(shared+n) for n in ['paper.typ','notation.typ','bibliography.yml','README.md']]+[change['preimage'],oldsel,selection,ref('tools/runtime/runtime-inputs.json'),ref('tools/physics/run_confined.py'),ref('tools/physics/source_records.py'),ref('tools/physics/native_delivery.py'),ref('tools/physics/native_pdf.py'),ref(BASE.parent/'work/G5-NATIVE/round12/result.json'),ref(BASE.parent/'work/G5-NATIVE/round12/guide.md'),ref(BASE/'native-four-module-r12-final-manager-inspection.json'),ref(BASE/'native-four-module-r12-manager-assessment.json'),ref(BASE/'publication-runtime-r6-final-manager-inspection.json'),ref(BASE/'publication-runtime-r6-final-native-observation.json'),current,ref(BASE/'publication-four-module-r7-settings.json'),*upstream]
sources=list({x['path']:x for x in sources}.values())
assert all((ROOT/x['path']).stat().st_size<=250000 for x in sources)
assert all(x['path']!=change['path'] for x in sources)
text=(BASE/'publication-four-module-r7-conditional-instructions.md').read_text();parts=text.split('\n\n');assert parts[1].startswith('This is preparation only.')
parts[1]='This is the actual same-owner round 7 material handoff at Task1243 and Plan418, with genuine RUNTIME R8 and NATIVE R12 verification, stopped original native owner and original010 active. Continue only the SAME stopped G5-PUBLICATION-INPUTS / publication_inputs actor. The initial followup is required-reading only; acknowledge exact fresh/retained/bounded reading and any issues, then wait for committed assignment.reads, genuine current public admission/collaboration checkpoints and a NEW substantive release. No source/result work before that release.'
text='\n\n'.join(parts).replace('future R12 engineering results','current R12 engineering results')+'\nThe manager freshly verified the exact complete old/new Typst-object equality and declared two-field pins postimage. Use round7 under the original own evidence root. Current native model/effort is gpt-6-astra/xhigh with no override; the separately recorded global default does not relabel the existing native. The live mutable pins path is excluded from current immutable sources and replaced with its exact preimage; independently preserve the real current provider/input closure and actual live pre/post checks. Retain prior result/source/native/page evidence with its actual attribution, without rereading unchanged large sources solely for this handoff.\n'
ip=BASE/'publication-four-module-r7-instructions.md'
with ip.open('x') as stream:stream.write(text)
b=copy.deepcopy(st['baseline']);b.update(objective='Reconcile the shared publication runtime pin with the installed four-module successor while preserving all original source-input criteria.',authority='Existing full-plan implementation and actual R8 runtime/R12 native verification; exact runtime-selection path/hash update only.',deliverable='Exact pins.json runtime-reference successor and immutable three-criterion source/current-applicability handoff with original evidence and all historical native/page attribution preserved.',writes=[own,shared+'pins.json'],stop='Return exact three-criterion result and actual stopped helper/write handoff. No native rendering, proof, PDF qualification or scientific completion claim.')
policy=artifact_ref('G5-POLICY-PUBLICATION-INPUTS')
contract=dict(task_id=TASK,execution_id=o['execution_id'],generation=5,assignment_id='G5-PUBLICATION-INPUTS',native_id=a['native_id'],subtask='PUBLICATION-INPUTS',proposed_round=7,role=role,criteria=b['criteria'],requirements=b['requirements'],reads=b['reads'],writes=b['writes'],protected=b['protected'],sources=sources,policy=policy,current_observation=current,installed_change=change,instructions_file=ref(ip),instructions=text,required_reads=['SOUL.md','ROLE.md','SPECS.md','README.md',role['agents_path'],role['role_path'],'Policies/physics-research.md','Policies/physics-publication.md','.agents/skills/communication/SKILL.md','.agents/skills/collaborate/SKILL.md'],scope='Same original generic owner. No nested agents, canonical Task/Plan/role/knowledge writes, Git mutation or external distribution. All 33 requirements,34 units,nine papers,six Foundations functions and decimal2000000000 remain.')
cp=keep('contract-G5-PUBLICATION-INPUTS-four-module-r7.json',contract);b['inputs']=[policy,cp]
for k in ['category','criteria','requirements','dependencies','slots','reads','writes','protected']:assert b[k]==st['baseline'][k]
fit=copy.deepcopy(a['fit']);fit.update(objective=b['objective'],writes=b['writes'],deliverable=b['deliverable'],stop=b['stop'],authority=b['authority'],rationale='Same source-faithful publication owner; exact runtime metadata adoption and current source applicability only. No new scientific or native operation.')
definition=dict(subtask_id='PUBLICATION-INPUTS',baseline=b,reason='Original010 is active after current runtime/native engineering verification. Preserve the original three criteria and all history; update only the shared runtime-selection reference through the same owner.')
owner.validate_event_data('subtask.revise',definition)
prepared=keep('publication-four-module-r7-prepared.json',dict(contract=cp,definition=definition,fit=fit,role=role,sources=sources,instructions=ref(ip),current_observation=current,canonical_mutations=0,native_wakes=0))
request=keep('publication-four-module-r7-revise-request.json',dict(label='publication-four-module-r7-revise',kind='subtask.revise',data=definition,summary='Freeze same publication-input owner exact runtime-reference successor with all original criteria and protected source scope.',evidence=[cp['path']+' SHA256 '+cp['sha256'],prepared['path']+' SHA256 '+prepared['sha256']],current_summary='Original010 source applicability active after current runtime/native verification. All 33 requirements,34 units,nine papers and sealed Foundations remain.',next_step='After actual definition terminal, send exact material packet without waking, commit assignment.inputs, then same-native required reads, current admission/checkpoints and new release.'))
print(json.dumps(dict(contract=cp,prepared=prepared,request=request,sources=len(sources),postimage_sha256=change['postimage_sha256'])),flush=True)
