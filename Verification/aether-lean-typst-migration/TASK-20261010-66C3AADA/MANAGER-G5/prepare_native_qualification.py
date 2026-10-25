"""Prepare genuine native qualification against the installed reader successor."""
from team import *

s=state(); a=s['orchestration']['assignments']['G5-NATIVE']; st=s['orchestration']['subtasks']['NATIVE-TRUST']
assert a['state']=='completed' and st['round']==7
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'))
import orchestration_state as owner
upstream=[]
for dependency in st['baseline']['dependencies']:
 verification=owner.verified_current(s['orchestration'],dependency,s,ROOT,TASKDIR)
 if verification['result_id']:
  delivered=s['orchestration']['results'][verification['result_id']]
  upstream.extend(artifact_ref(identity) for identity in delivered['artifact_ids'])
 upstream.extend(verification['inspection'])
catalog=json.loads(subprocess.check_output([PYTHON,'.agents/skills/manage-subagent-roles/scripts/role_catalog.py','--repo-root','.','list','--format','json'],text=True))
cr=ref(save('catalog-G5-NATIVE-qualification-r8.json',catalog))
chosen=next(x for x in catalog['valid_roles'] if x['name']=='physics-delivery-engineer')
role=dict(name=chosen['name'],agents_path=chosen['agents_file'],role_path=chosen['role_file'],agents_sha256=chosen['agents_sha256'],role_sha256=chosen['role_sha256'],catalog=cr)
assert role['agents_sha256']==a['role']['agents_sha256'] and role['role_sha256']==a['role']['role_sha256']
old_profiles=[ref(str(p.relative_to(ROOT))) for p in sorted((ROOT/'control_records/physics/native-profiles').glob('*.json'))]
pres=ref(save('native-qualification-r8-protected-profiles.json',dict(profiles=old_profiles,rule='Every existing profile remains byte-identical. Only new unique profile destination is authorized.')))
mr=ref(str((BASE/'capacity-owner-readers-r603-v2/adoption-manifest.json').relative_to(ROOT)))
manifest=json.loads((ROOT/mr['path']).read_bytes())
change=next(x for x in manifest['changes'] if x['target']=='tools/physics/run_confined.py')
assert ref(change['target'])['sha256']==change['sha256']
assert ref(change['candidate'])['sha256']==change['sha256']
b=copy.deepcopy(st['baseline'])
controls='control_records/physics/native-profiles'
b.update(objective='Qualify original NATIVE-TRUST under current installed readers and genuine pilot profile.',
 deliverable='Current six-criterion engineering evidence and genuine pilot profile/import qualification; unchanged installed source.',
 authority='Existing full-plan affected operational qualification under current original dependencies.',
 rationale='Same native owner qualifies the already installed reader/runner context using genuine observations.',
 stop='Affected qualification verified or concrete gate preserved; no source adoption or science work.')
b['writes']=[a['fit']['writes'][0],controls]
b['protected']=list(dict.fromkeys([p for p in b['protected'] if p not in b['writes']]+['tools/physics/run_confined.py','tools/physics/formal_check.py','aether-flow-ontology/lean/Tools/Export.lean','tests/physics/test_native_formal_adapter.py']))
sources=[mr,pres,*upstream,ref('Verification/aether-lean-typst-migration/'+TASK+'/work/G5-CAPACITY/round3/result.json')]
for raw in ['capacity-successor-final-r603/core-adoption-result.json','capacity-successor-final-r603/root-review-final-r603.json','records-capacity-inspection.json','native-round7-inspection.json']:
 sources.append(ref(str((BASE/raw).relative_to(ROOT))))
for raw in ['work/G5-NATIVE/result-round7.json','work/G5-NATIVE/guide-round7.md','work/G5-NATIVE/boundary-qualification-r5.json','work/G5-NATIVE/import-qualification-r7.json','work/G5-CAPACITY/round2/result.json']:
 sources.append(ref('Verification/aether-lean-typst-migration/'+TASK+'/'+raw))
sources += [ref(p) for p in ['tools/physics/source_records.py','tools/physics/records_v2.py','tools/physics/formal_check.py','tools/physics/schema/formal-runtime-v1.json','aether-flow-ontology/lean/Tools/Export.lean','control_records/physics/runtime-selection-v2.json']]
sen=str((TASKDIR/'artifacts/orchestration/work/G5-PROJECTOR-SEN/proposal-core.json').relative_to(ROOT))
sources.append(ref(sen))
contract=dict(task_id=TASK,execution_id='EXEC-LEAN-TYPST-20261010',generation=5,assignment_id='G5-NATIVE',subtask='NATIVE-TRUST',round=8,native_id=a['native_id'],function='worker',role=role,criteria=b['criteria'],reads=b['reads'],writes=b['writes'],protected=b['protected'],changes=[],installed_runner=ref(change['target']),sources=sources,
 profile=dict(purpose='pilot_calibrated',limits=dict(total_seconds=300,observed_rss_bytes=4294967296,observed_processes=16,diagnostic_bytes=65536,staging_entries=4096,staging_output_bytes=268435456),
 justification='Accepted senior proposal-core implementation_sequence steps2-3 and actual A/B pilot measurements justify the same numerical ceiling. Actual selected positive and two restored-between negative variants still determine final Gate A/calibration acceptance in009. This owner establishes genuine bounded engineering qualification only.'),
 instructions=[
 'Read exact new baseline, registered policy, this complete contract and selected source references; acknowledge actual role/input hashes via send_message and remain in wait_agent for assignment.reads, admitted collaboration checkpoint and explicit work release. No work before release.',
 'Same G5-NATIVE/native_trust generic owner of original007/008, unchanged six criteria and inherited model/effort. No nested agents, Task/plan/role/index/knowledge/Git/external writes. New evidence only own round8 namespace plus new uniquely named profiles; every old result/profile/qualification/run remains immutable.',
 'All17 reviewed files are already installed by the exact completed owners. Reopen installed runner5e2e26fb and source_records d89722e pins; do not attempt old-preimage adoption. No source file writes or redesign, altered policy/caps/exporter/schema/test files. Report any necessary shared change before editing outside scope.',
 'Create one genuine purpose pilot_calibrated native profile via supported create_native_profile, using exactly the stated existing numerical bounds and actual senior pilot evidence. Preserve readonly object-view128MiB and all parser/query/module limits. Do not first create another interim profile then repeat identical qualification.',
 'Run all eight actual named boundary observations bound to this exact new profile: lean_boundary, lean_cancel, lake_boundary, lake_cancel, typst_read, typst_offline_attempt, typst_cancel, typst_version. Validate the resulting genuine current qualification. Retain Typst DNS/download evidence limitation; ordinary network failure does not alone prove OS denial. Retain sampled-versus-hard/per-file distinctions and inventory uncertainty semantics.',
 'Create genuinely affected import qualification against the exact new profile and boundary through actual compile, frontend control, trusted export and fresh replay phases. Reuse prior nonscientific fixtures/producer recipes with new immutable tags; no scientific candidate bodies are needed. Require canonical row keys and complete owned helper/environment checks; qualification-only export cannot become a proof export. Do not relabel stale observations.',
 'Own qualification production uses legitimate qualification=None authority in the exact native-profiles grant; do not consume own writable qualification as an independent proof consumer or impersonate another actor. Record current pure reader validation with native calls forbidden after actual producer operations. Downstream distinct consumers/target owners remain genuine separate duties.',
 'Inspect affected runner/helper behavior and reuse exact reviewed staging tests plus unchanged monitor/name-codec evidence with explicit attribution. No blind stale-fixture suite run or repeated unrelated runtime provisioning. Use focused current engineering evidence for all original six criteria. Existing formal_check/Export/schema/test files stay unchanged.',
 'Broad read grant does not authorize revisiting sealed scientific candidate bodies. Use only accepted senior profile proposal and public aggregate measured resources for numerical justification. No target/trust/science/model/PDF acceptance or new candidate source work. Selected B implementation and two required negatives remain original009.',
 'Delivery/PDF readers are installed, but their old runtime profiles/qualifications remain stale. Do not import/run that PDF route or create delivery profiles; its genuine owner will refresh it after this verification. Selected Task capacity is6M; ordinary parser/output/native bounds remain unchanged. Full immutable result must have all six attributable criteria and exact evidence; additionally return a <=2000-byte thin reference leaf binding full result, current qualification/profile and changes. No evidence deletion or pruning.',
 'Complete four current collaboration checkpoints and concise exact material notice. Report early concrete gate; at completion stop writes and reap all shells/native descendants. Return complete result and thin leaf with exact hashes, current applicability and pending downstream owner gates.'
 ],required_reads=['SOUL.md','ROLE.md','SPECS.md','README.md',role['agents_path'],role['role_path'],'.agents/skills/collaborate/SKILL.md','.agents/skills/communication/SKILL.md','Policies/physics-research.md','Policies/physics-publication.md'],scope='Genuine affected engineering qualification of installed readers; original scientific acceptance remains pending.')
cp=ref(save('contract-G5-NATIVE-qualification-r8.json',contract))
b['inputs']=[artifact_ref('G5-POLICY-NATIVE-TRUST'),cp]
fit=copy.deepcopy(a['fit']);fit.update(reads=b['reads'],writes=b['writes'],deliverable=b['deliverable'],stop=b['stop'],rationale=b['rationale'])
out=dict(baseline=b,role=role,fit=fit,contract=cp,fresh_runtime_observation_required=True,scope_assessment='Same physics-delivery-engineer pair specifically owns confined execution/provenance/resource qualification; no scientific role substitution.',prior_native_state='Canonical genuine completed observation retained; restore same native instance only after committed material handoff.')
save('native-qualification-r8-prepared.json',out)
print(json.dumps({'contract':cp,'profile_history_count':len(old_profiles),'definition_payload_bytes':len(json.dumps(b,separators=(',',':')).encode()),'sources':len(sources)}))
