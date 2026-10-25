"""Prepare the observed APA particle correction through its original owner."""
from team import *
s=state();sid='PUBLICATION-INPUTS';aid='G5-PUBLICATION-INPUTS';a=s['orchestration']['assignments'][aid];st=s['orchestration']['subtasks'][sid]
assert a['state']=='completed' and st['round']==2
assert s['orchestration']['assignments']['G5-PILOT-DELIVERY']['state']=='completed'
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'));import orchestration_state as owner
up=[]
for dep in st['baseline']['dependencies']:
 v=owner.verified_current(s['orchestration'],dep,s,ROOT,TASKDIR)
 up.extend(artifact_ref(i) for i in s['orchestration']['results'][v['result_id']]['artifact_ids']);up.extend(v['inspection'])
cat=json.loads(subprocess.check_output([PYTHON,'.agents/skills/manage-subagent-roles/scripts/role_catalog.py','--repo-root','.','list','--format','json'],text=True));cr=ref(save('catalog-G5-PUBLICATION-INPUTS-r3.json',cat));x=next(x for x in cat['valid_roles'] if x['name']=='physics-delivery-engineer')
role=dict(name=x['name'],agents_path=x['agents_file'],role_path=x['role_file'],agents_sha256=x['agents_sha256'],role_sha256=x['role_sha256'],catalog=cr)
assert all(role[k]==a['role'][k] for k in ['name','agents_sha256','role_sha256'])
old=s['orchestration']['results'][st['verified'][-1]['result_id']]
for x in old['changes']:assert ref(x['path'])==x
shared='aether-flow-ontology/publication/shared/'
selected=[shared+n for n in ['bibliography.yml','pins.json','README.md']]
work=a['fit']['writes'][0]
b=copy.deepcopy(st['baseline']);b.update(objective='Correct the reproduced native APA surname-particle encoding through the original shared-input owner, preserving all original010 criteria and source meaning.',deliverable='Exact three-file shared correction with bounded current qualified native APA probe, all-page evidence and original three-criterion source-preservation result.',writes=[work,*selected],authority='Current full-plan implementation; actual pilot012 rendering exposed an original010/013 citation-preservation defect. Same originating generic owner performs only this bounded correction.',stop='Return exact corrected shared inputs and attributable native probe/source-preservation evidence, or preserve a concrete failure. No pilot promotion or new scientific/native qualification.')
b['protected']=[p for p in b['protected'] if p!='aether-flow-ontology/publication/shared']+[shared+'paper.typ',shared+'notation.typ']
sources=[artifact_ref(old['artifact_ids'][0]),*old['changes'],*up,artifact_ref('G5-PILOT-DELIVERY-PARTIAL012-R1'),ref(str((BASE/'pilot-stage012-terminal-inspection.json').relative_to(ROOT))),ref(str((BASE/'pilot-apa-particle-primary-source-note.json').relative_to(ROOT))),ref('control_records/physics/native-delivery-profiles/delivery-r5.json')]
for path in ['tools/physics/source_records.py','tools/physics/records_v2.py','tools/physics/native_delivery.py','tools/physics/native_pdf.py','tools/physics/run_confined.py','tools/physics/build.py','tools/physics/schema/native-delivery-v1.json']:
 if not (ROOT/path).exists():
  if path.endswith('native-delivery-v1.json'):continue
  raise FileNotFoundError(path)
 sources.append(ref(path))
contract=dict(task_id=TASK,execution_id='EXEC-LEAN-TYPST-20261010',generation=5,assignment_id=aid,subtask=sid,round=3,native_id=a['native_id'],role=role,criteria=b['criteria'],reads=b['reads'],writes=b['writes'],protected=b['protected'],sources=sources,preimages=[ref(p) for p in selected],
 required_reads=['SOUL.md','ROLE.md','SPECS.md','README.md',role['agents_path'],role['role_path'],'.agents/skills/communication/SKILL.md','.agents/skills/collaborate/SKILL.md','Policies/physics-research.md','Policies/physics-publication.md'],
 instructions=[
 'Same originating generic shared-publication worker, exact inherited settings, no nested agents. Read complete contract/direct sources and current role guidance; send exact read acknowledgement and remain in wait_agent. No writes/native work before committed assignment.reads, current collaboration checkpoints and explicit release.',
 'The actual current pilot PDF prints (Ellis & Elst, 1999) and Elst,H.van. Root primary-source observations identify Henk van Elst and APA surname-particle preservation. These remote observations remain attributed to root; the current pinned native output is direct evidence. No proof or footer defect is established. Root resolved the existing page-footer uncertainty without rerender; paper.typ/notation.typ remain protected.',
 'Preserve exact old three-file bytes and original42 pilot inputs/failure evidence before any adopted change. Stage the smallest representation correction for EllisVanElst1999, proposed name="van Elst", given-name="Henk", removing only separate prefix="van" for this same person. Determine correctness from exact source identity plus the pinned native output; retain all16 keys/73 author identities, all other entry fields/notes/diacritics/URLs/DOIs/date/eids unchanged. Do not silently normalize other entries.',
 'Stage matching pins.json bibliography digest only and the README sentence explaining the new native encoding and actual reason; retain every other pin, font, package, producer contract and shared source byte. No TeX/BibTeX/originalPDF, template/notation, Lean/formal record, runtime/profile/framework/helper/test or Research edit. Record exact before/after semantic comparison and byte diff for all three selected files.',
 'Use current qualified delivery-r5 and its existing distinct R8/PDF qualification owners for one minimal nonscientific citation probe in your own work namespace. Use only a local staged copy of the exact candidate bibliography and declared pinned shared inputs/fonts. Include EllisVanElst1999 and Carroll1997 to inspect actual particle output and already-known punctuation in the same probe. No direct/unconfined runtime or profile creation/qualification/provisioning, no Lean execution. Inspect every actual PDF-derived page and blank-author metadata; source text or extracted text alone is not all-page visual evidence.',
 'After the bounded actual probe passes, adopt only the exact three selected postimages coherently, preserving old preimages/failed attempts and exact source reopens. Return source/type/name preservation, actual probe evidence and all original threecriteria with accurate limits. No need to promote this engineering probe or publish any PDF. The genuine pilot owner will later rebuild its affected documents under a current material input handoff; this probe is not scientific/corpus delivery acceptance.',
 'Reopen exact original source-preservation comparisons where inputs are unchanged; compare complete 16-entry semantic content and 73 author identities with only the intentional same-person encoding difference. Preserve all22 original TeX/BibTeX/PDF hashes and unchanged shared paper/notation/fonts/packages. Reuse unchanged evidence with explicit attribution; do not rerun unrelated native qualifications or formal proofs.',
 'Complete four collaboration checkpoints and report the exact changed shared-interface notice. Stop on unexpected source drift, inability to obtain a legitimate qualified consumer route, or need to change any ungranted file; preserve actual failure without retrying unchanged. Return immutable own round3 full result/optional thin leaf and actual shell/native/writes-stopped evidence. No Task/plan/role/index/knowledge/Git/external publication.'
 ])
cp=ref(save('contract-G5-PUBLICATION-INPUTS-r3.json',contract));b['inputs']=[artifact_ref('G5-POLICY-PUBLICATION-INPUTS'),cp]
f=copy.deepcopy(a['fit']);f.update(reads=b['reads'],writes=b['writes'],deliverable=b['deliverable'],stop=b['stop'],rationale='Original source-preservation owner corrects one observed native APA encoding and its exact companions; unchanged source mathematics and original category retained.')
save('publication-inputs-r3-prepared.json',dict(baseline=b,role=role,fit=f,contract=cp,native_id=a['native_id']))
print(json.dumps({'contract':cp,'sources':len(sources),'writes':b['writes']}))
