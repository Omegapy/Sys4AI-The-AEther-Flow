"""Prepare unchanged original010 source applicability after current prerequisites."""
from team import *
s=state();sid='PUBLICATION-INPUTS';aid='G5-PUBLICATION-INPUTS';a=s['orchestration']['assignments'][aid];st=s['orchestration']['subtasks'][sid]
assert a['state']=='completed' and st['round']==1
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'));import orchestration_state as owner
upstream=[]
for dep in st['baseline']['dependencies']:
 v=owner.verified_current(s['orchestration'],dep,s,ROOT,TASKDIR)
 upstream.extend(artifact_ref(i) for i in s['orchestration']['results'][v['result_id']]['artifact_ids'])
 upstream.extend(v['inspection'])
cat=json.loads(subprocess.check_output([PYTHON,'.agents/skills/manage-subagent-roles/scripts/role_catalog.py','--repo-root','.','list','--format','json'],text=True));cr=ref(save('catalog-G5-PUBLICATION-INPUTS-r2.json',cat));x=next(x for x in cat['valid_roles'] if x['name']=='physics-delivery-engineer')
role=dict(name=x['name'],agents_path=x['agents_file'],role_path=x['role_file'],agents_sha256=x['agents_sha256'],role_sha256=x['role_sha256'],catalog=cr)
assert all(role[k]==a['role'][k] for k in ['name','agents_sha256','role_sha256'])
old=s['orchestration']['results'][st['verified'][-1]['result_id']]
for x in old['changes']:assert ref(x['path'])==x
b=copy.deepcopy(st['baseline']);b.update(objective='Revalidate unchanged original010 publication source inputs against current FORMAT/RUNTIME and Task reader.',deliverable='Immutable three-criterion current source-applicability result; unchanged native source files.',writes=[a['fit']['writes'][0]],authority='Authorized full-plan original010 applicability refresh after source-reader/dependency maintenance.',stop='Original three source-input criteria revalidated or exact current defect preserved; no native/PDF/product operation.')
b['protected']=list(dict.fromkeys(b['protected']+['aether-flow-ontology/publication/shared']))
sources=[artifact_ref(old['artifact_ids'][0]),*old['changes'],*upstream,ref('tools/physics/source_records.py'),ref('control_records/physics/runtime-selection-v2.json'),ref(str((BASE/'capacity-owner-readers-r603-v2/adoption-manifest.json').relative_to(ROOT)))]
contract=dict(task_id=TASK,execution_id='EXEC-LEAN-TYPST-20261010',generation=5,assignment_id=aid,subtask=sid,round=2,native_id=a['native_id'],role=role,criteria=b['criteria'],reads=b['reads'],writes=b['writes'],protected=b['protected'],sources=sources,
 required_reads=['SOUL.md','ROLE.md','SPECS.md','README.md',role['agents_path'],role['role_path'],'.agents/skills/communication/SKILL.md','.agents/skills/collaborate/SKILL.md','Policies/physics-research.md','Policies/physics-publication.md'],
 instructions=[
 'Same originating generic producer, exact inherited settings, no nested agents. Read all direct current inputs and complete contract; acknowledge exact role/context hashes by send_message and remain in wait_agent. No writes before assignment.reads, current collaboration checkpoints and explicit work release.',
 'Pure source/provenance applicability only. All five original shared Typst/notation/bibliography/pins/README files remain protected; no source edits, templates, fonts, packages, environment changes, native Lean/Typst/PDF calls, conversion, promotion, publication, Git or Task/plan/role/index/knowledge operations.',
 'Reopen exact prior full result and source comparisons; verify current delivered files, authoritative original bibliography/comprehensive embedded block and preservation references unchanged. Reassess all original three criteria with source-specific attribution. Preserve all16 keys, dates/notes, author accents/prefixes/corporate name, DOI/URL and zero-prefixed eids; do not correct historical metadata from memory.',
 'Current FORMAT and RUNTIME owners revalidated unchanged sources and provisioning under current reader. Reuse their exact evidence and original full source/API/font/notation/bibliography comparisons where unchanged; do not repeat full-tree or executable qualification. Actual current provider admission and exact captured-state read are the changed context check. Historical snapshots establish provenance only, never a current lease.',
 'Preserve original source-only acceptance boundary: native parser/APA rendering/blank PDF author/all-page/corpus delivery remain actual later013/other owners. Historical (1997,) punctuation remains an unverified rendering issue until the real native-YAML pilot. No new scientific authoring or full writing-specialization claim; if prose source changes become necessary, stop for scope/input reassessment.',
 'Complete all four current collaboration checkpoints; report exact drift only if found. Return immutable own round2 result with all original criteria, exact refs, attribution/limits and stopped shell/writes. An optional thin leaf may reference the complete result. Preserve all prior evidence and failures.'
 ])
cp=ref(save('contract-G5-PUBLICATION-INPUTS-r2.json',contract));b['inputs']=[artifact_ref('G5-POLICY-PUBLICATION-INPUTS'),cp]
f=copy.deepcopy(a['fit']);f.update(reads=b['reads'],writes=b['writes'],deliverable=b['deliverable'],stop=b['stop'],rationale='Same exact source-preservation owner; only current applicability is assigned, no new design or science.')
save('publication-inputs-r2-prepared.json',dict(baseline=b,role=role,fit=f,contract=cp,native_id=a['native_id']))
print(json.dumps({'contract':cp,'sources':len(sources)}))
