"""Prepare genuine current consumer applicability after shared input correction."""
from team import *
s=state();aid='G5-DELIVERY-CHECK';sid='DELIVERY-CHECK';a=s['orchestration']['assignments'][aid];st=s['orchestration']['subtasks'][sid]
assert a['state']=='completed' and st['round']==2
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'));import orchestration_state as owner
upstream=[]
for dep in st['baseline']['dependencies']:
 v=owner.verified_current(s['orchestration'],dep,s,ROOT,TASKDIR)
 if v['result_id']:upstream.extend(artifact_ref(i) for i in s['orchestration']['results'][v['result_id']]['artifact_ids'])
 upstream.extend(v['inspection'])
assert s['orchestration']['subtasks']['PUBLICATION-INPUTS']['verified'][-1]['result_id']=='G5-RESULT-PUBLICATION-INPUTS-R5'
cat=json.loads(subprocess.check_output([PYTHON,'.agents/skills/manage-subagent-roles/scripts/role_catalog.py','--repo-root','.','list','--format','json'],text=True));cr=ref(save('catalog-G5-DELIVERY-CHECK-r3.json',cat));x=next(x for x in cat['valid_roles'] if x['name']=='physics-delivery-engineer')
role=dict(name=x['name'],agents_path=x['agents_file'],role_path=x['role_file'],agents_sha256=x['agents_sha256'],role_sha256=x['role_sha256'],catalog=cr)
assert all(role[k]==a['role'][k] for k in ['name','agents_sha256','role_sha256'])
b=copy.deepcopy(st['baseline']);b.update(objective='Revalidate unchanged independent engineering delivery evidence under current publication-input dependency bindings.',deliverable='Immutable three-criterion pure current applicability result, exact retained native/visual/promotion attribution and unchanged accepted pointer/output evidence.',authority='Existing full-plan original011 engineering dependency refresh after bounded publication metadata correction; no new delivery, qualification or source implementation.',stop='Exact current pure evidence or preserved concrete reader/input failure; no native/build/render/promotion/source/profile operation.')
w=b['writes'][0];runtime=ref('control_records/physics/native-delivery-profiles/delivery-r5.json');rt=json.loads((ROOT/runtime['path']).read_bytes())
sources=[*upstream,runtime,artifact_ref('G5-DELIVERY-CHECK-R2-RESULT'),*st['verified'][-1]['inspection'],*rt.values()]
sources=[r for r in sources if isinstance(r,dict) and set(r)=={'path','sha256'}]
for p in ['tools/physics/build.py','tools/physics/native_delivery.py','tools/physics/native_pdf.py','tools/physics/run_confined.py','tools/physics/source_records.py','tools/physics/records_v2.py','tools/physics/schema/native-delivery-v1.json','tools/physics/schema/artifact-manifest-v2.json',w+'/round2/manifest.json',w+'/round2/read_current.py',w+'/round2/freshness-result.json']:
 sources.append(ref(p))
c=dict(task_id=TASK,execution_id='EXEC-LEAN-TYPST-20261010',generation=5,assignment_id=aid,subtask=sid,round=3,native_id=a['native_id'],role=role,criteria=b['criteria'],reads=b['reads'],writes=b['writes'],protected=b['protected'],sources=sources,runtime=runtime,required_reads=['SOUL.md','ROLE.md','SPECS.md','README.md',role['agents_path'],role['role_path'],'.agents/skills/communication/SKILL.md','.agents/skills/collaborate/SKILL.md','Policies/physics-research.md','Policies/physics-publication.md'],instructions=[
 'Same distinct original engineering consumer, unchanged native/role/model/effort and original threecriteria. Read exact contract/current inputs and role guidance, send accurate acknowledgement and remain live waiting for assignment.reads, admitted checkpoints and explicit release. No nested agents/canonical Task/plan/role/knowledge/Git/external writes.',
 'Write only new immutable own round3 evidence under existing fixed whole-workroot grant. Every older own source/manifest/candidate/accepted/current pointer/PDF/page/admission/run/read result stays byte-identical; declare preservation. All shared product/source/framework/profile/qualification roots remain protected. No source edit, newmanifest/build/query/compile/render/promotion, profile/qualification, process/native execution or unrelated tests.',
 'The actual retained R2 manifest declares only own exact runtime-compatibility.typ/references.bib/labels and17pinnedfonts under unchanged delivery-r5. The three corrected shared publication paths are not declared render inputs. This source inspection supports applicability but does not replace actual current reader checks; preserve any concrete failure rather than assume it passes.',
 'Use current real provider admission and capture/reopen exact current Task. Reopen retained R2 accepted record/current pointer/full native run/dependency/accounting/page-review/promotion evidence through current pure readers with process/native entry forbidden. Keep old native subject/admission as genuine historical provenance, not present lease; current participant is a separate current call with legitimate exact whole-workroot read scope.',
 'Cover all original threecriteria using exact unchanged native observations and all-page review with source attribution. Current source/runtime/qualification/record/ref closure and no mutation must actually pass. Retain old engineering Carroll(1997,) as that exact historical source limitation, not a corrected native-YAML or scientific/corpus claim. Actual current shared bibliography/real pilot delivery is separately owned.',
 'Complete four current collaboration checkpoints and concise affected-version notice within permitted own namespace. Return immutable full result/optional thin leaf, exact all-threecriteria evidence and stopped helper/native/write state. If pure current validation needs changed input or any native operation, preserve exact gate and stop before doing it. No new native success may be inferred from this applicability check.'
 ])
cp=ref(save('contract-G5-DELIVERY-CHECK-r3.json',c));b['inputs']=[artifact_ref('G5-POLICY-DELIVERY-CHECK'),cp]
f=copy.deepcopy(a['fit']);f.update(reads=b['reads'],writes=b['writes'],objective=b['objective'],deliverable=b['deliverable'],stop=b['stop'],rationale='Same separate engineering consumer reopens genuinely unchanged prior actual delivery under new dependency context; pure evidence only.')
save('delivery-consumer-r3-prepared.json',dict(baseline=b,role=role,fit=f,contract=cp,native_id=a['native_id']))
print(json.dumps({'contract':cp,'sources':len(sources)}))
