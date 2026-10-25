"""Reviewable independent maintenance successor and non-executing prefix model."""
from team import *
import difflib

s=state(); assert s['revision']==611
o=s['orchestration']; a=o['assignments']['G5-CAPACITY']; st=o['subtasks']['CAPACITY-MAINTENANCE']
assert a['state']=='completed' and st['round']==2
catalog=json.loads(subprocess.check_output([PYTHON,'.agents/skills/manage-subagent-roles/scripts/role_catalog.py','--repo-root','.','list','--format','json'],text=True))
cr=ref(save('catalog-G5-CAPACITY-readers.json',catalog))
chosen=next(x for x in catalog['valid_roles'] if x['name']=='project-sub-agent')
role=dict(name=chosen['name'],agents_path=chosen['agents_file'],role_path=chosen['role_file'],agents_sha256=chosen['agents_sha256'],role_sha256=chosen['role_sha256'],catalog=cr)
assert all(role[k]==a['role'][k] for k in ('name','agents_path','role_path','agents_sha256','role_sha256'))
manifest_ref=ref(str((BASE/'capacity-owner-readers-r603-v2/adoption-manifest.json').relative_to(ROOT)))
manifest=json.loads((ROOT/manifest_ref['path']).read_bytes())
targets=['tools/physics/run_confined.py','tools/physics/native_pdf.py','tools/physics/native_delivery.py']
changes=[next(x for x in manifest['changes'] if x['target']==raw) for raw in targets]
for x in changes:
 assert ref(x['target'])['sha256']==x['expected_sha256'] and ref(x['candidate'])['sha256']==x['sha256']
b=copy.deepcopy(st['baseline'])
b.update(objective='Complete reviewed Task-capacity maintenance by exact three-reader adoption; preserve original operational dependencies and qualification gates.',
 authority='Existing full-plan bounded maintenance; proposed Director-reviewed successor of CAPACITY-MAINTENANCE. No bypass of native or delivery verification.',
 deliverable='Exact three reviewed postimages with durable preserved preimages, pure import/reader checks and full immutable applicability handoff.',
 rationale='Independent existing maintenance owner can finish finite reader installation while genuine original owners later revalidate every dependency and operational criterion.',
 stop='Exact reviewed three-file adoption and pure checks, or concrete gate; no native/profile/scientific operations.')
b['criteria']=b['criteria']+['Adopt only the three reviewed runner/PDF/delivery Task-reader postimages with exact preimage checks and pure coherent imports; retain every old profile/qualification and explicitly hold operational acceptance for original owners.']
b['writes']=[a['fit']['writes'][0],*targets]
b['reads']=list(dict.fromkeys(b['reads']+['control_records/physics']))
sources=[manifest_ref]
for raw in ['capacity-successor-final-r603/core-adoption-result.json','capacity-successor-final-r603/root-review-final-r603.json','capacity-owner-readers-r603-v2/focused-verification.json','records-capacity-inspection.json','records-capacity-manager-assessment.json','native-capacity-prerequisite-check-r611.json','capacity-prefix-transitive-r611.json']:
 sources.append(ref(str((BASE/raw).relative_to(ROOT))))
sources += [ref('Verification/aether-lean-typst-migration/'+TASK+'/work/G5-CAPACITY/round2/'+raw) for raw in ['result.json','consumer-checkpoint-v3.json']]
sources += [ref(p) for p in ['tools/physics/source_records.py','tools/physics/records_v2.py']]
protected=[]
for directory in ['control_records/physics/native-profiles','control_records/physics/native-delivery-profiles']:
 protected.extend(ref(str(p.relative_to(ROOT))) for p in sorted((ROOT/directory).rglob('*')) if p.is_file())
protected_ref=ref(save('capacity-reader-adoption-protected-profiles.json',dict(files=protected,scope='Preserve all existing native and PDF/delivery profiles. Qualification leaves remain immutable in each original owner namespace.')))
sources.append(protected_ref)
contract=dict(task_id=TASK,execution_id='EXEC-LEAN-TYPST-20261010',generation=5,assignment_id='G5-CAPACITY',subtask='CAPACITY-MAINTENANCE',round=3,native_id=a['native_id'],role=role,criteria=b['criteria'],reads=b['reads'],writes=b['writes'],protected=b['protected'],changes=changes,sources=sources,
 instructions=[
 'This is a proposed material successor until Director exact contract review and ordinary committed input/read/work release. Read SOUL, unchanged role pair, exact baseline/policy and this complete contract. Acknowledge hashes via send_message and remain live in wait_agent for assignment.reads, current collaboration checkpoint and explicit release.',
 'Use SAME G5-CAPACITY/capacity_stage with exact inherited settings, generic prescriptive maintenance scope. No nested agents or Task/plan/roles/guard/app/knowledge/Git/external writes. New evidence only own round3 namespace. All prior round1/2 candidates/results/tests remain immutable.',
 'After release, adopt exactly these three previously independently reviewed candidates: run_confined.py, native_pdf.py and native_delivery.py. Recheck each current preimage, candidate hash/size, regular path/no alias; preserve exact preimages and durable intent; make durable replacements and reopen postimages. Stop on unknown bytes. Do not change code, source pins, numerical bounds, schemas or other files.',
 'Hold every native operation throughout this maintenance. No subprocess running Lean/Lake/Typst/PDF driver, no NativeSession/PDFSession/_supervise_native, no profile creation, no qualification refresh, no build/query/render/replay or scientific source. Merely importing reviewed modules and read-only captured Task/admission validation are permitted. Install all three before coherent pure import checks; no claim of atomic batch replacement.',
 'Check complete installed parent-module imports and current provider-backed Task/admission read against the actual current assignment. Preserve the actual canonical Task bytes. Use fail-if-called sentinels for native operations in any pure consumer checks. Reuse exact complete-module staging evidence for selected >2M behavior; do not pad/edit live Task or repeat unchanged boundary tests.',
 'The reviewed PDF child isolation/import path has existing staged evidence; attribute it accurately without launching a PDF child or calling it qualification. Preserve all existing profile bytes and retained qualification/evidence. Their runner/adapter pins become historical after adoption and must fail current use until genuine owner refresh; do not relabel or consume them.',
 'This scope completes finite storage/reader installation only. FORMAT-POLICY, RUNTIME, ROLE-CUTOVER-PREP, NATIVE-TRUST and NATIVE-DELIVERY retain all original dependencies and criteria. Their actual current owner rebinding/reverification and affected boundary/import/PDF qualification remain required after the repair. No dependency removal or pass flag replaces those gates.',
 'Retain all three original maintenance criteria plus the new adoption criterion: first three use unchanged exact staged evidence/current core receipts, fourth requires actual three-file adoption and narrow pure checks. Return full immutable result with exact source/criterion/evidence refs and a <=2000-byte thin reference leaf. Distinguish original owner tests from your new observations, preserve every failure, and state no native or scientific acceptance.',
 'Complete four collaboration checkpoints and one concise exact three-file change notice for manager disposition. End with actual writes stopped and all owned read-only shell processes terminal. No source work outside the three authorized destinations.'
 ],required_reads=['SOUL.md','ROLE.md','SPECS.md','README.md',role['agents_path'],role['role_path'],'.agents/skills/collaborate/SKILL.md','.agents/skills/communication/SKILL.md'],
 scope='Exact finite reader installation only; operational qualification remains with genuine original owners.',
 reason='The genuine unchanged format/runtime/role prerequisites cannot refresh before2M: current pure owner gate rejects stale dependencies; nonexecuting full prefix projects2,043,081bytes. This independent maintenance scope finishes already-reviewed reader installation before that limit without weakening any original gate.')
cp=ref(save('contract-G5-CAPACITY-reader-adoption.json',contract))
b['inputs']=[artifact_ref('G5-POLICY-CAPACITY-MAINTENANCE'),cp]
fit=copy.deepcopy(a['fit']);fit.update(reads=b['reads'],writes=b['writes'],objective=b['objective'],deliverable=b['deliverable'],stop=b['stop'],rationale=b['rationale'])
nr=ref(save('native-G5-CAPACITY-readers.json',dict(observation='Actual collaboration.list_agents observed same capacity_stage and records_revalidation completed; manager running. No worker is active. Root remains coordinator. Same native model/effort inherited and unchanged.',native_id=a['native_id'],available_slots=1)))
runtime=copy.deepcopy(a['runtime']);runtime.update(available_slots=1,evidence=[nr])
prepared=dict(baseline=b,role=role,fit=fit,runtime=runtime,contract=cp,scope_assessment='General project-sub-agent is suitable for prescriptive reviewed byte adoption and pure reader checks; domain-sensitive profile/qualification decisions remain excluded and retain original physics owner.',selected_role_alternative='physics-delivery-engineer remains required for subsequent actual execution and scientific delivery; this maintenance performs neither.')
save('capacity-reader-adoption-prepared.json',prepared)
(BASE/'capacity-reader-adoption-baseline.diff').write_text(''.join(difflib.unified_diff(json.dumps(st['baseline'],indent=2).splitlines(True),json.dumps(b,indent=2).splitlines(True),fromfile='current-independent-capacity-round2',tofile='proposed-independent-capacity-round3')))

# Non-executing dimension model, with explicitly non-authoritative sizing tokens.
enc=lambda x:json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()
h=lambda x:hashlib.sha256(enc(x)).hexdigest()
before=len((TASKDIR/'task.json').read_bytes()); rows=[]
def append(kind,data):
 event_value=dict(event_id='G5-'+str(s['revision']+1),actor=o['writer'],execution_id=o['execution_id'],generation=5,kind=kind,data=data)
 o['events'].append({**event_value,'sha256':h(event_value),'revision':s['revision']+1});s['revision']+=1;s['response_count']+=1
 rows.append(dict(stage=kind,projected_bytes=len(enc(s))+1))
prior={k:st[k] for k in ('baseline','digest','task_digest','round','dependency_versions','active_conflicts')}
new=dict(baseline=b,digest=h(b),task_digest=st['task_digest'],round=3,versions=st['versions']+[prior],verified=[],dependency_versions={},active_conflicts=[])
o['subtasks']['CAPACITY-MAINTENANCE']=new
ar='baseline_'+new['digest'];o['artifacts'][ar]=dict(path='artifacts/orchestration/'+ar+'.json',sha256=h(b),size=len(enc(b)),assignment_id='MANAGER-G5',generation=5)
append('subtask.revise',dict(subtask_id='CAPACITY-MAINTENANCE',baseline=b,reason='Reviewed independent three-reader installation; all original operational gates remain.'))
context=[dict(path=str(TASKDIR.relative_to(ROOT))+'/artifacts/orchestration/'+ar+'.json',sha256=h(b)),*b['inputs']]
receipt=dict(tool='collaboration.send_message',native_id=a['native_id'],artifact_sha256s=[x['sha256'] for x in context],evidence='SIZING TOKEN ONLY; actual native message receipt required before publication.')
a.update(role=role,fit=fit,runtime=runtime,context=context,input_receipt=receipt,baseline=new['digest'],round=3,state='active')
append('assignment.inputs',dict(assignment_id='G5-CAPACITY',role=role,fit=fit,runtime=runtime,context=context,receipt=receipt,reason='Exact independent reader installation handoff.'))
reads=dict(agents_sha256=role['agents_sha256'],role_sha256=role['role_sha256'],evidence='SIZING TOKEN ONLY: actual required read acknowledgement precedes release.')
a['role_reads']=reads;append('assignment.reads',dict(assignment_id='G5-CAPACITY',role_reads=reads))
budget=dict(kind='nonexecuting_dimension_only',initial_revision=611,initial_bytes=before,rows=rows,modeled_end=len(enc(s))+1,metadata_allowance=1500,conservative_end=len(enc(s))+1501,headroom=2000000-(len(enc(s))+1501),limits=['No actual receipt, helper mutation, worker wake or live source write occurred.','Three exact files adopt after real admission/read gate and before further canonical events.','All existing original subtask dependencies and criteria remain untouched.'])
assert budget['headroom']>0,budget
save('capacity-reader-adoption-budget-r611.json',budget)
print(json.dumps({'contract':cp,'prepared':ref(str((BASE/'capacity-reader-adoption-prepared.json').relative_to(ROOT))),'budget':budget,'protected_profiles':len(protected)}))
