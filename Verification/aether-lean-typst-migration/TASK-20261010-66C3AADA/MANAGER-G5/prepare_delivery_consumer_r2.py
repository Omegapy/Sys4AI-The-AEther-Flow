"""Prepare the existing independent consumer after genuine R5 producer return."""
from team import *
if len(sys.argv)!=3:raise SystemExit('Expected exact new runtime and producer result paths; no state changes.')
runtime_ref=ref(sys.argv[1]);producer_ref=ref(sys.argv[2]);rt=json.loads((ROOT/runtime_ref['path']).read_bytes())
s=state();aid='G5-DELIVERY-CHECK';sid='DELIVERY-CHECK';a=s['orchestration']['assignments'][aid];st=s['orchestration']['subtasks'][sid]
assert a['state']=='completed' and st['round']==1
assert s['orchestration']['assignments']['G5-NATIVE-DELIVERY']['state']=='completed'
assert rt['native_profile']==ref('control_records/physics/native-profiles/pilot-calibrated-v1-r8.json')
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'));import orchestration_state as owner
upstream=[]
for dep in st['baseline']['dependencies']:
 v=owner.verified_current(s['orchestration'],dep,s,ROOT,TASKDIR)
 if v['result_id']:upstream.extend(artifact_ref(i) for i in s['orchestration']['results'][v['result_id']]['artifact_ids'])
 upstream.extend(v['inspection'])
cat=json.loads(subprocess.check_output([PYTHON,'.agents/skills/manage-subagent-roles/scripts/role_catalog.py','--repo-root','.','list','--format','json'],text=True));cr=ref(save('catalog-G5-DELIVERY-CHECK-r2.json',cat));x=next(x for x in cat['valid_roles'] if x['name']=='physics-delivery-engineer')
role=dict(name=x['name'],agents_path=x['agents_file'],role_path=x['role_file'],agents_sha256=x['agents_sha256'],role_sha256=x['role_sha256'],catalog=cr)
assert all(role[k]==a['role'][k] for k in ['name','agents_sha256','role_sha256'])
b=copy.deepcopy(st['baseline']);b.update(objective='Validate one actual independent engineering delivery under current reader/R8/PDF qualification context.',deliverable='Immutable current engineering candidate/promoted draft, all-page review and three original criteria with timings and complete input closure.',stop='One actual current delivery or first concrete preserved owner gate; no scientific/corpus acceptance or source/profile changes.')
sources=[*upstream,runtime_ref,producer_ref,artifact_ref('G5-DELIVERY-CHECK-RESULT')]
sources.extend(rt[k] for k in ['native_profile','native_qualification','pdf_profile','pdf_qualification'])
for p in ['tools/physics/build.py','tools/physics/native_delivery.py','tools/physics/native_pdf.py','tools/physics/run_confined.py','tools/physics/source_records.py','tools/physics/records_v2.py','tools/physics/schema/artifact-manifest-v2.json','tools/physics/schema/native-delivery-v1.json','control_records/physics/runtime-selection-v2.json','.agents/skills/agent-task/scripts/orchestration_state.py','Verification/aether-lean-typst-migration/'+TASK+'/work/RUNTIME/runtime-compatibility.typ','Verification/aether-lean-typst-migration/'+TASK+'/work/G5-NATIVE-DELIVERY/guide-round2.md']:
 sources.append(ref(p))
contract=dict(task_id=TASK,execution_id='EXEC-LEAN-TYPST-20261010',generation=5,assignment_id=aid,subtask=sid,round=2,native_id=a['native_id'],role=role,criteria=b['criteria'],reads=b['reads'],writes=b['writes'],protected=b['protected'],sources=sources,runtime=runtime_ref,required_reads=['SOUL.md','ROLE.md','SPECS.md','README.md',role['agents_path'],role['role_path'],'.agents/skills/communication/SKILL.md','.agents/skills/collaborate/SKILL.md','Policies/physics-research.md','Policies/physics-publication.md'],instructions=[
 'Same distinct original engineering consumer, unchanged role/model/effort and three criteria. Read exact current context/contract and source references, acknowledge actual hashes via send_message and remain live waiting for assignment.reads, admitted collaboration checks and explicit substantive release. No nested agents or Task/plan/index/knowledge/Git/external writes.',
 'Use only a new immutable round2 subtree in your existing fixed evidence root. All current Native/PDF profiles, qualifications, producer roots, installed sources and old own delivery artifacts remain read-only. Genuine current consumer binding must exclude every trusted qualification/profile/admission/check path; no impersonation or qualification=None route.',
 'Perform exactly one real engineering research_draft with the retained public runtime-compatibility source and complete declared bibliography/fonts/labels/composition. Preserve source bytes and known historical APA punctuation as an engineering-source limitation; no native-YAML pilot, new science or corpus proof claim. Adapt only own new manifest/source bundle and explicit runtime binding.',
 'Use installed build for actual qualified compile, label query and inspection/rendering of the exact candidate PDF, within unchanged300000ms whole-document/128MiB retained limits. Preserve actual wrapper/phase/native timing distinctions, full input/output accounting and known-terminal process evidence. No alternate renderer, unconfined native command, increased/reset budget, code patch, provisioning, qualification rerun or unrelated test suite.',
 'Visually inspect every exact rendered candidate page; promptly send PDF/PNG paths and hashes for optional independent manager/Director review. After complete exact all-page review, promote only this local provisional engineering draft through the normal owner. No canonical family/nine-paper publication or accepted_result scientific assertion.',
 'Run current pure freshness reopening with native execution forbidden, preserving exact current source/runtime/qualification/record refs and current pointer. Stop at the first concrete owner/interface failure and preserve the attempt; do not repeat an unchanged failure. Complete all four collaboration checkpoints and concise affected notice.',
 'Return complete immutable result with all three criteria, actual build/query/render/promotion/current-reader evidence, source preservation, exact all-page observations and limitations. Stop writes and reap every handle at handoff. Original011 final integration,009 full scientific team/final calibration and all remaining plan scope remain manager-owned.'
 ])
cp=ref(save('contract-G5-DELIVERY-CHECK-r2.json',contract));b['inputs']=[artifact_ref('G5-POLICY-DELIVERY-CHECK'),cp]
fit=copy.deepcopy(a['fit']);fit.update(reads=b['reads'],writes=b['writes'],objective=b['objective'],deliverable=b['deliverable'],stop=b['stop'],rationale='Same independent engineering consumer, no writable overlap with genuine qualification producers.')
save('delivery-consumer-r2-prepared.json',dict(baseline=b,role=role,fit=fit,contract=cp,native_id=a['native_id']))
print(json.dumps({'contract':cp,'sources':len(sources)}),flush=True)
