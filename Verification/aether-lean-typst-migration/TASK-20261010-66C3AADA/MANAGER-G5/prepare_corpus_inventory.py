"""Conditional original014 definition. Not run before genuine013 verification."""
from prepare import *
from track_progress import call,PLAN
import ast
SID='CORPUS-INVENTORY';PREFIX='G5-CORPUS';V='Verification/aether-lean-typst-migration/'+TASK+'/'
s=state();o=s['orchestration']
assert s['status']=='open' and o['stage']=='active' and o['writer']=='/root/migration_manager_g5' and o['generation']==5
assert SID not in o['subtasks']
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'));import orchestration_state as owner
assert not owner.unresolved(o,manager=False)
verified=owner.verified_current(o,'PILOT-DELIVERY',s,ROOT,TASKDIR)
assert len(verified['criteria'])==6
plan=call(['show',PLAN])['data']['canonical'];unit=next(t for t in plan['tasks'] if t['task_id']=='TASK-014')
assert len(plan['requirements'])==33 and len(plan['tasks'])==34 and plan['status']=='in_progress'
assert next(t for t in plan['tasks'] if t['task_id']=='TASK-013')['status']=='completed' and unit['status']=='in_progress'
prep_ref=ref(str((BASE/'corpus-inventory-instructions-preparation03.json').relative_to(ROOT)))
assert prep_ref['sha256']=='0823f5e85580b00864886e298dbf9f4d009a29e35658709945b8cd7e2d4d302a'
prep=json.loads((ROOT/prep_ref['path']).read_bytes());nav=json.loads((ROOT/prep['source_navigation']['path']).read_bytes())
assert ref(prep['source_navigation']['path'])==prep['source_navigation']
assert unit['acceptance_criteria']==prep['original_criteria'] and unit['verification_steps']==prep['original_verification']
assert ref(prep['baseline_migration_map']['path'])==prep['baseline_migration_map']
# Verify source orientation before any canonical event. Large preserved plan data
# stays behind the bounded source-navigation reference, never a direct Task input.
nav_refs={}
def visit(value):
 if isinstance(value,dict):
  if set(value)=={'path','sha256'}:nav_refs[(value['path'],value['sha256'])]=value
  else:
   for item in value.values():visit(item)
 elif isinstance(value,list):
  for item in value:visit(item)
visit(nav)
for rr in nav_refs.values():assert ref(rr['path'])==rr
selected=[prep_ref,prep['source_navigation'],prep['baseline_migration_map'],*map(artifact_ref,verified['artifacts'])]
for name in ['Research/manuscript-family.json','Policies/physics-research.md','Policies/physics-publication.md','.agents/skills/communication/SKILL.md','.agents/skills/communication-physics-writing/SKILL.md','.agents/skills/communication-physics-writing/references/lean-typst-publication.md','aether-flow-ontology/lean/AEtherFlow/GRBenchmark/RestSpace.lean','aether-flow-ontology/lean/AEtherFlow/GRBenchmark/RestProjectorModel.lean','aether-flow-ontology/publication/shared/paper.typ','aether-flow-ontology/publication/shared/notation.typ','aether-flow-ontology/publication/shared/bibliography.yml','aether-flow-ontology/publication/shared/README.md','control_records/physics/native-delivery-profiles/delivery-r5.json','tools/physics/native_delivery.py','tools/physics/native_pdf.py','tools/physics/records_v2.py','tools/physics/source_records.py','tools/physics/formal_check.py','tools/physics/schema/research-manifest-v2.json','tools/physics/schema/artifact-manifest-v2.json','docs/physics-research-records.md','docs/physics-builds-and-recovery.md']:
 selected.append(ref(name))
for directory in ['Research/Problems/source-boundary-audit','Research/Problems/observer-rest-projector']:
 for path in sorted((ROOT/directory).rglob('*')):
  if path.is_file():selected.append(ref(str(path.relative_to(ROOT))))
selected=list({r['path']:r for r in selected}.values());assert len(selected)<=150
for rr in selected:assert ref(rr['path'])==rr
plan_ref=ref(save('corpus-plan-context.json',{'plan_id':PLAN,'revision':plan['revision'],'unit':unit,'requirements':[r for r in plan['requirements'] if r['requirement_id'] in unit['requirement_ids']],'scope':'Original014 only, after genuine013 verification; all original33 requirements/34 units remain.'}))
# Relevant retained notes inspected during preparation concern operational
# maintenance, not substantive corpus claims. Do not inject current-execution
# notes or earlier private candidate reasoning into initial independent solvers.
sys.path.insert(0,str(ROOT/'.agents/skills/memory/scripts'));import memory_packet
memory=memory_packet.build_packet(ROOT,task_path=str((TASKDIR/'task.json').relative_to(ROOT)),execution_id='EXEC-LEAN-TYPST-20261010',generation=5,actor='/root/migration_manager_g5',record_ids=[],max_records=0,subtask_id=SID)
mr=memory_packet.freeze_packet(ROOT,memory,str((BASE/'corpus-memory-context.json').relative_to(ROOT)),actor='/root/migration_manager_g5')
event('artifact.register',{'artifact_id':PREFIX+'-MEMORY','assignment_id':'MANAGER-G5','source_path':mr['path']});mr=artifact_ref(PREFIX+'-MEMORY')
pp=policy(SID,{PREFIX+'-A':'solver',PREFIX+'-B':'solver',PREFIX+'-RA':'reviewer',PREFIX+'-RB':'reviewer',PREFIX+'-SEN':'senior',PREFIX+'-IMPL':'implementer'},independent=True)
instructions='''Complete original unit014 as one whole-corpus decision with all three unchanged criteria. Required distinct team: two independent complete proposals, one mapped reviewer per proposal, a distinct senior, then a separate accepted implementer. This is a new corpus question; do not describe earlier projector reviews as this team's independent passes. Exact parent model/effort only; no nested delegation.

Read full SOUL and own role pair, current contract/common packet and frozen policies. Before scientific drafting, read communication, physics-writing and its Lean/Typst adapter in that order. Give accurate fresh/retained/data read acknowledgement; await committed reads, current collaboration checkpoints and release. Return only paths/hashes/status until the complete current candidate set and mapped first-assessment barriers are preserved. No peer proposal or verdict access before the applicable barrier.

The attached original014 instructions and source navigation are bounded preparation, not a completed inventory or accepted scientific disposition. Independently cover every substantive definition, derivation and central claim across all nine papers and active research, including unlabelled prose and repeated claims. Use exact source spans/hashes and per-section forward/reverse evidence; chapter equality is a mapping aid, never equation-count or label-count coverage credit. Distinguish definitions, assumptions, mathematical consequences, interpretation and methodology. Use exactly the seven REQ-010 dispositions with current attributable evidence or an individual precise unresolved obligation.

Preserve quantifiers, ordered pairing, normalization, domains, assumptions, units, dimensions, locality/global scope, regularity, approximation/remainder regimes and solution classes. Do not repair scientific claims by silently adding hypotheses. Existing accepted projector mathematics has its precise narrow scope. Unknown source dynamics/reconstruction and conditional variation identities remain explicit; no universal obstruction or inferred library absence. Keep well-specified existing mathematics as genuine later015-023 proof obligations, not blanket post-pilot deferral. An014 shared home is a proposed ownership/dependency record, not an accepted new Lean definition or theorem.

Provide bounded paper packets for015-024, one shared formal home per object, exact dependency/reuse edges, explicit exclusive writer destinations and a source-change stop/reconciliation procedure. No assumed parallel writers. Propose a complete editable machine-readable inventory and readable coverage analysis, with every repeated occurrence mapped and every gap individually stated. Preserve all original identities, destinations, metadata and historical records.

Use current qualified native delivery for a context-sufficient research_draft PDF explaining each substantive proposal/review/synthesis; inspect all actual PDF-derived pages. Detailed inventory data may remain linked machine-readable evidence when the PDF explains all reasoning and limits. Do not label inventory decisions as accepted scientific results. No new compiler/proof/qualification campaign is required by inventory alone; actual library inspection is allowed within exact selected sources, and any real new execution need is reported to manager. Current bounds and full input closure remain.

Solvers/reviewers/senior write only their own fixed Task work namespace. Only the later accepted separate implementer may update Research/lean-migration-map.json and its own assigned evidence root. Preserve its exact baseline preimage and meaningful predecessor. No original TeX/PDF, shared bibliography/template, accepted Lean/target/model/formal/profile/framework/knowledge publication or Git/external write. Complete the four collaboration checkpoints and return immutable evidence with all three criteria separately disposed, actual process terminal state and all remaining plan duties explicit.'''
packet=ref(save('inputs-G5-CORPUS.json',{'original_unit':unit,'selected_inputs':selected,'source_navigation':prep['source_navigation'],'plan_context':plan_ref,'prerequisite_verification':verified,'instructions':instructions,'disposition_vocabulary':['formalized_checked','formalized_conditional','formal_statement_only','legacy_argument_unformalized','interpretive_or_methodological','requires_specification','superseded_with_reason'],'scope':'Complete original014 inventory/shared-home decision only; later actual formalization remains required.'}))
bl={'objective':unit['action'],'requirements':unit['requirement_ids'],'inputs':[pp,packet,mr,plan_ref,artifact_ref('G5-SEQUENCING-ADOPTION')],'dependencies':['PILOT-DELIVERY'],'criteria':unit['acceptance_criteria'],'category':'extra-complex','rationale':prep['category_proposal']['rationale'],'reads':['SOUL.md','ROLE.md','SPECS.md','README.md','Policies','Roles','.agents/skills','docs',str(TASKDIR.relative_to(ROOT)),V.rstrip('/'),'aether-flow-ontology','Research','control_records/physics','tools/physics','tools/runtime','.sys4ai/physics','.venv','project.json','document-ownership.json'],'writes':['Research/lean-migration-map.json',V+'work/'+PREFIX+'-IMPL'],'protected':['Tasks','Roles','SOUL.md','AGENTS.md','ROLE.md','SPECS.md','Policies','.agents/skills','tools','tests','control_records/physics','.sys4ai/physics','aether-flow-ontology','Research/Problems','Research/manuscript-family.json'],'authority':'Original full-plan implementation and exact MANAGER-G5 delegation. Original014 source-faithful inventory and shared-home records only; no new science, native qualification, shared source, external or knowledge publication.','implementation_required':True,'deliverable':'Complete individually evidenced forward/reverse claim inventory, exact paper packets/dependencies/shared homes and native readable research handoffs; accepted separate implementation of the preserved migration map.','stop':'Return exact complete assigned evidence with all owned processes/writes stopped or a concrete preserved gate; no blanket deferral or omitted paper.','slots':[{'slot':'A','function':'solver','perspective':'Independent whole-corpus mathematical/formal dependency and complete coverage analysis.','solver_slot':None},{'slot':'B','function':'solver','perspective':'Independent whole-corpus physical/source-fidelity and ontological/methodological boundary analysis, including the full mathematics.','solver_slot':None},{'slot':'RA','function':'reviewer','perspective':'Independent complete mapped review of A, exact sources/domains and coverage.','solver_slot':'A'},{'slot':'RB','function':'reviewer','perspective':'Independent complete mapped review of B, physical meaning and full mathematical coverage.','solver_slot':'B'},{'slot':'SEN','function':'senior','perspective':'Synthesize both complete current proposals and mapped passes, retaining all material objections and later proof duties.','solver_slot':None},{'slot':'IMPL','function':'implementer','perspective':'Implement only exact accepted inventory/shared-home records with source and predecessor preservation.','solver_slot':None}]}
prepared=save('corpus-definition-prepared.json',{'baseline':bl,'packet':packet,'memory':mr,'policy':pp,'role_fit_proposal':{'A':'physics-mathematics-researcher','RA':'physics-mathematics-researcher','B':'physics-mathematics-philosophy-researcher','RB':'physics-mathematics-philosophy-researcher','SEN':'physics-mathematics-philosophy-researcher','IMPL':'physics-delivery-engineer'},'role_fit_reason':'The complete corpus jointly requires mathematical/formal coverage, physical tensor and approximation meanings, and explicit ontological/methodological claim classification; combined expertise is selected for that bounded three-domain need. Separate implementation is structured source-faithful editing of accepted decisions, not a new scientific judgment. Current full pairs/catalog and native capacity must be checked before each real reservation.'})
event('subtask.define',{'subtask_id':SID,'baseline':bl})
print(json.dumps({'prepared':ref(prepared),'baseline':baseline_ref(SID),'packet':packet,'dispatch':'No worker reserved or launched by this preparer. Fresh role fit/native receipts and each required read/checkpoint remain before work.'}),flush=True)
