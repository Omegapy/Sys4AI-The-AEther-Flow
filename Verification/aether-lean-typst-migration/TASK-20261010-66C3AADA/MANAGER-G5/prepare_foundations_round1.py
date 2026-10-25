"""Prepare exact original015 common materials; creates no canonical events or native jobs."""
from team import *
import datetime
SID='FOUNDATIONS';PREFIX='G5-FOUNDATIONS';V='Verification/aether-lean-typst-migration/'+TASK+'/'
def keep(name,v):
 p=BASE/name
 with p.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
 return ref(str(p.relative_to(ROOT)))
s=state();o=s['orchestration']
assert s['status']=='open' and o['stage']=='active' and o['writer']=='/root/migration_manager_g5' and o['generation']==5
assert SID not in o['subtasks']
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'));import orchestration_state as owner
assert not owner.unresolved(o,manager=False)
verifications={sid:owner.verified_current(o,sid,s,ROOT,TASKDIR) for sid in ['CORPUS-INVENTORY','PROJECTOR','PILOT-DELIVERY','NATIVE-TRUST','NATIVE-DELIVERY','DELIVERY-CHECK','PUBLICATION-INPUTS']}
assert verifications['CORPUS-INVENTORY']['result_id']=='G5-RESULT-CORPUS-R2'
planpath=ROOT/'Implementation_Plans/Plan_aether-flow-full-lean-4-and-typst-migration_2026-10-10_626FC890/plan.json';plan=json.loads(planpath.read_bytes());units={r['task_id']:r for r in plan['tasks']};unit=units['TASK-015']
assert plan['status']=='in_progress' and unit['status']=='in_progress' and units['TASK-014']['status']=='completed'
assert len(plan['requirements'])==33 and len(plan['tasks'])==34
mapping=json.loads((ROOT/'Research/lean-migration-map.json').read_bytes());assert ref('Research/lean-migration-map.json')['sha256']=='df3f2ff6ecc4f2c7a619739756cb960cfe2e9b04ec1206ec4c084a387ed0fe9a'
index_ref=mapping['corpus_inventory']['index'];index=json.loads((ROOT/index_ref['path']).read_bytes());paper_ref=next(x['packet'] for x in index['packets'] if x['unit']=='TASK-015');paper=json.loads((ROOT/paper_ref['path']).read_bytes())
assert len(paper['claims'])==63 and len(paper['home_owner_claims'])==41 and len(paper['owned_obligations'])==21
assert unit['action']==paper['action']
selected=[ref(str((BASE/'foundations-instructions-round1.md').relative_to(ROOT))),ref('Research/lean-migration-map.json'),index_ref,paper_ref]
assert selected[0]['sha256']=='234950609b617d887e98a2fa3bc1b39fdfb22ac68d894a7265a0c6a2d8a1f300'
# The accepted inventory is shared input, not either new solver's proposal.
selected += index['claims']+index['source_requirements']+index['crosswalk']+index['coverage']+[index['shared_homes'],index['alternative_home_crosswalk']]+index['sources']
selected += [r['packet'] for r in index['packets']]
prior=json.loads((BASE/'inputs-G5-CORPUS-round2.json').read_bytes())
for r in prior['selected_inputs']:
 p=r['path']
 if p.startswith(('Policies/','.agents/skills/communication','docs/','tools/','Research/Problems/','aether-flow-ontology/lean/','aether-flow-ontology/publication/shared/','control_records/physics/')) or p=='Research/manuscript-family.json':selected.append(r)
formal=json.loads((BASE/'inputs-G5-PROJECTOR-round6.json').read_bytes())
for r in formal['selected_inputs']:
 p=r['path']
 if p.startswith(('control_records/physics/','tools/physics/')) or '/work/G5-NATIVE/' in p or '/work/G5-NATIVE-DELIVERY/' in p or p.endswith('producer-interfaces-v2.md'):selected.append(r)
for verified in verifications.values():selected += [artifact_ref(aid) for aid in verified['artifacts']]
selected += [ref('aether-flow-ontology/aether_flow_manuscript-sets/TeX/shared/preamble.tex'),ref('aether-flow-ontology/lean/lake-manifest.json'),ref('aether-flow-ontology/lean/lean-toolchain')]
selected=list({r['path']:r for r in selected}.values())
for r in selected:assert ref(r['path'])==r,r
plancontext=keep('foundations-plan-context-round1.json',{'plan_id':plan['plan_id'],'revision':plan['revision'],'unit':unit,'requirements':[r for r in plan['requirements'] if r['requirement_id'] in unit['requirement_ids']],'scope':'Original015 complete mathematical/native-content work; all33requirements34units9papers remain.'})
packet=keep('inputs-G5-FOUNDATIONS-round1.json',{'kind':'frozen_foundations_common_input','original_unit':unit,'selected_inputs':selected,'accepted_inventory':index_ref,'paper_packet':paper_ref,'plan_context':plancontext,'current_prerequisite_verifications':verifications,'workload_counts':{'selected_claims':63,'home_owner_claims':41,'open_owner_obligations':21},'instructions':(BASE/'foundations-instructions-round1.md').read_text(),'dispositions':index['disposition_vocabulary'],'scientific_boundary':'Only existing G06/G07 have checked credit. All other exact well-specified claims require real attempts and current support or individual precise unresolved obligations, retaining source arguments. Phi_src remains untyped.','native_scope':'New owned candidate math and native draft may use genuine current confined routes; no unrelated qualification or unchanged public-reader rerun. No new formal acceptance before genuine independent target/owner reviews.','independence':'Identical initial packet for both new full-scope solvers. No current Foundations sibling proposal exists in manager history. Accepted corpus data is common context; its two disclosed exposure incidents remain history and do not establish pristine prior corpus context.'})
# Identical empty recall selection. Current authoritative files supply this new mathematical workload;
# private previous execution reasoning and operational lesson proposals are not solver inputs.
sys.path.insert(0,str(ROOT/'.agents/skills/memory/scripts'));import memory_packet
memory=memory_packet.build_packet(ROOT,task_path=str((TASKDIR/'task.json').relative_to(ROOT)),execution_id='EXEC-LEAN-TYPST-20261010',generation=5,actor='/root/migration_manager_g5',record_ids=[],max_records=0,subtask_id=SID)
mr=memory_packet.freeze_packet(ROOT,memory,str((BASE/'foundations-memory-context-round1.json').relative_to(ROOT)),actor='/root/migration_manager_g5')
actors={PREFIX+'-A':'solver',PREFIX+'-B':'solver',PREFIX+'-RA':'reviewer',PREFIX+'-RB':'reviewer',PREFIX+'-SEN':'senior',PREFIX+'-IMPL':'implementer'}
policy={'version':1,'project':str(ROOT),'task':TASK,'execution':'EXEC-LEAN-TYPST-20261010','generation':5,'manager':'MANAGER-G5','participants':{'MANAGER-G5':{'namespace':str(BASE.relative_to(ROOT))+'/boards/'+SID+'/collaboration','subtask_id':None}},'subtasks':{SID:{'phase':'independent','audience':['MANAGER-G5',*actors],'independent_first_pass':True,'reviewer_first_pass':True,'exchange_stop':'Stop at exact handoff or one answered material interface question; failed substantive target returns to manager.'}},'bounds':{'record_bytes':65536,'output_bytes':32768,'page_items':20},'topology':'common-store-cooperative'}
for aid,function in actors.items():
 work=str((TASKDIR/'artifacts/orchestration/work'/aid).relative_to(ROOT)) if function!='implementer' else V+'work/'+aid
 policy['participants'][aid]={'namespace':work+'/collaboration','subtask_id':SID}
pp=keep('policy-FOUNDATIONS.json',policy)
protected=['Tasks','Roles','SOUL.md','AGENTS.md','ROLE.md','SPECS.md','Policies','.agents/skills','tools','tests','control_records/physics','.sys4ai/physics','Research','aether-flow-ontology/aether_flow_manuscript-sets','aether-flow-ontology/lean/AEtherFlow/GRBenchmark/RestSpace.lean','aether-flow-ontology/lean/AEtherFlow/GRBenchmark/RestProjectorModel.lean','aether-flow-ontology/lean/.lake','aether-flow-ontology/lean/lakefile.toml','aether-flow-ontology/lean/lake-manifest.json','aether-flow-ontology/lean/lean-toolchain']
protected += ['aether-flow-ontology/publication/shared/'+n for n in ['bibliography.yml','README.md','pins.json','paper.typ','notation.typ','fonts']]
for doc in mapping['documents']:
 if doc['document_id']!=paper['document_id']:
  p=doc['corpus_inventory_proposal']['native_entrypoint'];protected.append(p['path'] if isinstance(p,dict) else p)
writes=paper['proposed_exclusive_writes']+[V+'work/'+PREFIX+'-IMPL']
for w in writes:
 assert not any(w==p or w.startswith(p+'/') or p.startswith(w+'/') for p in protected),(w,'protected overlap')
bl={'objective':unit['action'],'requirements':unit['requirement_ids'],'inputs':[pp,packet,mr,plancontext,artifact_ref('G5-SEQUENCING-ADOPTION')],'dependencies':['CORPUS-INVENTORY'],'criteria':unit['acceptance_criteria'],'category':'extra-complex','rationale':'Complete new formalization across source specification, Lorentzian geometry, observer algebra, proper time, recovery logic and faithful exposition needs independent full-scope mathematical and physical reasoning, mapped current reviews, coherent senior synthesis and separate accepted implementation.','reads':['SOUL.md','ROLE.md','SPECS.md','README.md','Policies','Roles','.agents/skills','docs',str(TASKDIR.relative_to(ROOT)),V.rstrip('/'),'aether-flow-ontology','Research','control_records/physics','tools/physics','tools/runtime','.sys4ai/physics','.venv','project.json','document-ownership.json'],'writes':writes,'protected':protected,'authority':'Original full-plan implementation, original015 only. Solvers/reviewers/senior own namespaces; later separate implementer only actual accepted homes/native source and own evidence. No original TeX/PDF, existing accepted theorem, shared runtime/profile/framework, Task/role/knowledge/Git/external mutation. New formal target ownership and current integrated acceptance remain separate gates.','implementation_required':True,'deliverable':'Complete Foundations formal attempt/current evidence or individual obligation for every packet item, source-faithful native exposition and exact semantic correspondence; current reviewed proposal, separate accepted source integration and genuine formal acceptance for each newly credited theorem.','stop':'Return immutable complete assigned evidence and native draft/all-page/current checks with actual terminal and stopped writes, or concrete exact unresolved gate; do not blanket defer or silently weaken claims.','slots':[{'slot':'A','function':'solver','perspective':'Independent complete formal mathematics, exact domains, constructions and proof attempts plus physical/source-faithful exposition.','solver_slot':None},{'slot':'B','function':'solver','perspective':'Independent complete physical geometry and source/model/measurement semantics, with full formal constructions, proof attempts and exposition.','solver_slot':None},{'slot':'RA','function':'reviewer','perspective':'Full mapped A formal/scientific/nonvacuity and source/correspondence review.','solver_slot':'A'},{'slot':'RB','function':'reviewer','perspective':'Full mapped B formal/scientific/nonvacuity and source/correspondence review.','solver_slot':'B'},{'slot':'SEN','function':'senior','perspective':'One coherent complete selection from both current passed proposals, all material findings and full remaining obligations.','solver_slot':None},{'slot':'IMPL','function':'implementer','perspective':'Implement exact accepted homes/native content and evidence; preserve source/owner independence and actual integrated acceptance gates.','solver_slot':None}]}
prepared=keep('foundations-definition-prepared-round1.json',{'subtask_id':SID,'baseline':bl,'packet':packet,'memory':mr,'policy':pp,'role_fit_proposal':{'A':'physics-mathematics-researcher','B':'physics-mathematics-philosophy-researcher','RA':'physics-mathematics-researcher','RB':'physics-mathematics-philosophy-researcher','SEN':'physics-mathematics-philosophy-researcher','IMPL':'physics-mathematics-researcher'},'scope':'Preparation only; actual fresh role-pair fit/catalog/settings/capacity and public reservation/read/newrelease required per assignment.'})
print(json.dumps({'prepared':prepared,'selected_inputs':len(selected),'packet':packet,'policy':pp,'memory':mr,'canonical_events':0,'native_dispatches':0}),flush=True)
