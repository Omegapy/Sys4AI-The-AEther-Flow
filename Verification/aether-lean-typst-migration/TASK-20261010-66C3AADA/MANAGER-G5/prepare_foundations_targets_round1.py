"""Prepare first independent Foundations target scope; no canonical mutation."""
from team import *
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'));import orchestration_state as owner
sid,aid='FOUNDATIONS-TARGETS','G5-FOUNDATIONS-TARGETS'
s=state();o=s['orchestration'];assert s['revision']==1404 and s['status']=='open'
assert o['writer']=='/root/migration_manager_g5' and o['stage']=='active' and o['generation']==5
assert sid not in o['subtasks'] and aid not in o['assignments']
syn=owner.acceptance_current(o,'G5-ACCEPTANCE-FOUNDATIONS-R3',s,ROOT,TASKDIR)
assert syn['synthesis_id']=='G5-SYNTHESIS-FOUNDATIONS-R3'
fst=owner.current_subtask(o,'FOUNDATIONS',s,ROOT,TASKDIR)
assert fst['round']==3 and len(fst['baseline']['slots'])==6
for dep in ('NATIVE-TRUST','INTERFACES','RECORDS-ADMISSION','RUNTIME'):owner.verified_current(o,dep,s,ROOT,TASKDIR)
def keep(n,v):
 p=BASE/n
 with p.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
 return ref(p)
vroot='Verification/aether-lean-typst-migration/'+TASK
work=vroot+'/work/'+aid
policy={'version':1,'project':str(ROOT),'task':TASK,'execution':'EXEC-LEAN-TYPST-20261010','generation':5,'manager':'MANAGER-G5',
 'participants':{'MANAGER-G5':{'namespace':str(BASE.relative_to(ROOT))+'/boards/'+sid+'/collaboration','subtask_id':None},aid:{'namespace':work+'/collaboration','subtask_id':sid}},
 'subtasks':{sid:{'phase':'component','audience':['MANAGER-G5',aid],'independent_first_pass':False,'reviewer_first_pass':False,'exchange_stop':'Stop after the exact finite target handoff or one answered material target/interface question; no speculative repair campaign.'}},
 'bounds':{'record_bytes':65536,'output_bytes':32768,'page_items':20},'topology':'common-store-cooperative'}
policy_ref=keep('policy-FOUNDATIONS-TARGETS.json',policy)
senref=artifact_ref('G5-FOUNDATIONS-SEN-R3-SYNTHESIS');sen=json.loads((ROOT/senref['path']).read_bytes())
selected=[senref,sen['selected_proposal'],sen['selected_implementer_contract'],sen['base_contract_preserved'],sen['target_premise_addendum'],sen['contribution_and_disposition_index'],sen['declaration_map'],sen['material_dispositions'],*sen['current_candidates'].values(),*sen['current_mapped_reviews'].values(),
 ref(BASE/'foundations-manager-SEN-round3-inspection-v2.json'),ref(BASE/'foundations-manager-SEN-round3-board-disposition.json'),ref(BASE/'foundations-SEN-round3-registration-acceptance-terminal.json'),ref(BASE/'foundations-SEN-round3-data-inspection/result.json'),ref(BASE/'foundations-SEN-round3-selection-semantic-observation.json'),ref(BASE/'foundations-round3-senior-material-context.json'),ref(BASE/'foundations-SEN-round3-read-inspection.json'),ref(BASE/'foundations-SEN-round3-admission-inspection.json'),ref(BASE/'inputs-G5-FOUNDATIONS-round3.json')]
common=json.loads((BASE/'inputs-G5-FOUNDATIONS-round3.json').read_bytes())
selected.extend(common['selected_inputs'])
senroot=TASKDIR/'artifacts/orchestration/work/G5-FOUNDATIONS-SEN/round3'
for name in ['data/components.json','data/module-index.json','implementation-dependency-order.json','source-native-correspondence-final.json','substantive-read-coverage.json','learning-proposal.json']:
 selected.append(ref(senroot/name))
for name,key in [('data/module-index.json','modules'),('declaration-disposition-index-v2.json','shards')]:
 d=json.loads((senroot/name).read_bytes());selected.extend(d[key])
for aid0 in ('G5-NATIVE-R12-RESULT','G5-RUNTIME-R8-RESULT','G5-NATIVE-DELIVERY-R9-RESULT','G5-IF-IMPL-RESULT','G5-RECORDS-CAPACITY-RESULT'):
 selected.append(artifact_ref(aid0))
selected.extend(ref(p) for p in ['tools/physics/formal_check.py','tools/physics/source_records.py','tools/physics/records_v2.py','tools/physics/schema/formal-runtime-v1.json','tools/physics/run_confined.py','aether-flow-ontology/lean/Tools/Export.lean',vroot+'/work/G5-NATIVE/round12/guide.md',vroot+'/work/G5-NATIVE/round12/boundary-qualification.json',vroot+'/work/G5-NATIVE/round12/import-qualification.json',vroot+'/work/RECORDS/producer-interfaces-v2.md','control_records/physics/native-profiles/human-authorized-four-module-v1-r12.json'])
selected=list({(r['path'],r['sha256']):r for r in selected}.values())
for r in selected:assert ref(r['path'])==r,r
instruction=ref(BASE/'foundations-target-r1-instructions.md')
packet=keep('inputs-G5-FOUNDATIONS-TARGETS-round1.json',{'kind':'first_independent_foundations_target_packet','original_unit':'TASK-015','acceptance_id':'G5-ACCEPTANCE-FOUNDATIONS-R3','selected_inputs':selected,'instructions':instruction,'scope':'Auxiliary target/environment preparation only. Original six Foundations functions and all33requirements/34units/ninepapers retained. Current original projector targets remain untouched.','provenance':'The accepted donor sources and their exported/proof history are specification/provenance, never automatically operative independent trust. Construct exact typed target/environment evidence in the granted separate root.','common_reuse':'Exact original G5 public common observation retains its actual owner/time/coverage only. No new owner lease or fresh invocation is inferred; no duplicate wholeResearch operation for identity changes.','read_display':'Read actual relevant source/specification and complete contract; preserve exact references. Avoid expanding embedded native receipt/private historical bodies for administrative checks.','exposures':'Retain manager early/compiler and all three corpus incidents, RB truncated global-memory disclosure and separate SEN untruncated two-line disclosure with actual limits.'})
criteria=[
 'The complete independent Foundations target registry preserves the accepted selected statements, exact domains and interface premises, one-home declaration map and all original individual unresolved obligations without new source laws or proof credit.',
 'Actual admitted independent source/template and available model-witness compile, COMPLETE export and required replay establish only their precise typed/environment/closure coverage under unchanged qualified bounds; every refusal and missing applicability remains individually attributed.',
 'Exact current typed target/policy/environment preparation and finite manager assembly keep operative trust outside every later implementer/candidate write grant, preserve all existing projector/shared inputs, and stop before manager target approval or integrated scientific acceptance.'
]
baseline={'objective':'Prepare the first independently owned complete Foundations target/environment/model-witness registry from the exact accepted R3 synthesis for original TASK-015 integration.',
 'requirements':fst['baseline']['requirements'],'inputs':[policy_ref,packet,instruction,senref,ref(BASE/'foundations-SEN-round3-registration-acceptance-terminal.json')],
 'dependencies':['NATIVE-TRUST','INTERFACES','RECORDS-ADMISSION','RUNTIME'],'criteria':criteria,'category':'generic',
 'rationale':'One accountable independent statement/trust preparation owner translates the already accepted finite synthesis; original015 retains its two solvers, mapped reviewers, senior and distinct implementer. This adds no original Plan unit or replacement owner.',
 'reads':fst['baseline']['reads']+[work],'writes':[work],
 'protected':list(dict.fromkeys(fst['baseline']['protected']+['Tasks','Roles','Policies','.agents/skills','tools','tests','control_records/physics','.sys4ai/physics','Research','aether-flow-ontology'])),
 'authority':'Existing full-plan implementation and accepted finite Foundations contract; bounded independent evidence only. MANAGER-G5 alone owns canonical Task state, target/trust approvals and acceptance.',
 'implementation_required':False,'deliverable':'Complete source-to-target registry, independently prepared exact source/typed/native leaves, finite manager trust/target assembly, individual unresolved outcomes and actual stopped-owner result.json.',
 'stop':'Finite original target-preparation criteria evidenced or concrete preventing boundary, with exact partial results/failures and stopped helpers/writes. No optional source physics, shared repair, cap change or repeated unchanged validation.',
 'slots':[{'slot':'WORKER','function':'worker','perspective':'Independent exact formal target, premise/domain, source-model and operative trust preparation for the accepted Foundations integration.','solver_slot':None}]}
out=keep('foundations-target-definition-prepared-round1.json',{'baseline':baseline,'policy':policy_ref,'packet':packet,'instructions':instruction,'acceptance':o['acceptances']['G5-ACCEPTANCE-FOUNDATIONS-R3'],'task':ref(TASKDIR/'task.json'),'original_foundations_digest':fst['digest'],'original_projector_target_digest':o['subtasks']['PROJECTOR-TARGETS']['digest'],'no_original_plan_change':True,'no_launch':True})
assert state()==s
print(json.dumps({'prepared':out,'packet':packet,'policy':policy_ref,'selected_inputs':len(selected),'task_revision':s['revision']}),flush=True)
