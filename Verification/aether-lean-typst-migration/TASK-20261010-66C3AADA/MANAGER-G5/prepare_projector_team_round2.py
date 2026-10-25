"""Refresh the unchanged original009 team with genuine current targets and delivery."""
from team import *
s=state();assert s['orchestration']['stage']=='active'
assert s['orchestration']['subtasks']['PROJECTOR-TARGETS']['verified'][-1]['result_id']=='G5-RESULT-PROJECTOR-TARGETS-R5'
assert json.loads((BASE/'projector-targets-round5-manager-assessment.json').read_text())['eligible']
for aid in ['G5-PROJECTOR-A','G5-PROJECTOR-B']:assert s['orchestration']['assignments'][aid]['state']=='completed'
old=s['orchestration']['subtasks']['PROJECTOR'];assert old['round']==1 and not old['verified']
adoption=json.loads((BASE/'projector-target-adoption-round5.json').read_text());assert adoption['status']=='approved_exact_initial_targets'
unit=copy.deepcopy(json.loads((BASE/'projector-source-context.json').read_text())['original_unit'])
plan=json.loads((ROOT/'Implementation_Plans/Plan_aether-flow-full-lean-4-and-typst-migration_2026-10-10_626FC890/plan.json').read_text());live=next(t for t in plan['tasks'] if t['task_id']=='TASK-009')
assert unit['acceptance_criteria']==live['acceptance_criteria']==old['baseline']['criteria']
unit['dependencies']=live['dependencies'];unit['phase_id']=live['phase_id'];unit['pause_reason']=None;unit['status']='in_progress'
v='Verification/aether-lean-typst-migration/'+TASK+'/'
selected=[artifact_ref(i) for i in ['G5-NATIVE-R5-RESULT','G5-PROJECTOR-TARGETS-R5-RESULT','G5-IF-PROPOSAL','G5-RECORDS-RESULT','G5-NATIVE-DELIVERY-R2-RESULT','G5-SEQUENCING-ADOPTION']]
selected += [adoption[k] for k in ['trust_review','axiom_policy','frozen_target','target_approval','environment','native_inventory','trusted_template_export','shared_compile','shared_definition']]
selected += [ref(v+'MANAGER-G5/'+n) for n in ['projector-source-context.json','projector-target-adoption-round5.json','projector-targets-final-inspection-round5.json','projector-targets-round5-manager-assessment.json','projector-team-instructions-round2.md','native-delivery-round2-inspection.json','native-delivery-round2-manager-assessment.json']]
selected += [ref(v+'work/'+n) for n in ['G5-NATIVE/producer-guide.md','G5-NATIVE/guide-round5.md','RECORDS/producer-interfaces-v2.md','G5-NATIVE-DELIVERY/guide-round2.md','G5-NATIVE-DELIVERY/runtime-current-read-r2b.json']]
selected += [ref(n) for n in ['tools/physics/formal_check.py','tools/physics/run_confined.py','tools/physics/source_records.py','tools/physics/records_v2.py','tools/physics/schema/formal-runtime-v1.json','tools/physics/build.py','tools/physics/native_delivery.py','tools/physics/native_pdf.py','tools/physics/schema/native-delivery-v1.json','tools/physics/schema/artifact-manifest-v2.json','control_records/physics/native-delivery-profiles/delivery-r2.json']]
publication=json.loads((ROOT/(v+'work/G5-PUBLICATION-INPUTS/result.json')).read_text());selected+=publication['changes']
for r in selected:assert ref(r['path'])==r
packet=save('inputs-G5-PROJECTOR-round2.json',{'original_unit':unit,'selected_inputs':selected,'target_approval':adoption['target_approval'],'frozen_target':adoption['frozen_target'],'instructions':(BASE/'projector-team-instructions-round2.md').read_text(),'scope':'Complete original009 under unchanged three criteria and six-slot category team. Fresh draftPDF route is now available from verified011. Actual proof/model/scientificreview/GateA/finalcalibration remain required; initial profile is not final production acceptance.','history':'Earlier target graphs and administrative-only solver settlements retained. No initial scientific candidate has been produced or read.'})
bl=copy.deepcopy(old['baseline']);bl['inputs']=[artifact_ref('G5-POLICY-PROJECTOR'),ref(packet),artifact_ref('G5-MEMORY-PROJECTOR'),ref(v+'MANAGER-G3/frozen-approved-plan.json'),artifact_ref('G5-SEQUENCING-ADOPTION')]
bl['dependencies']=[*bl['dependencies'],'NATIVE-DELIVERY']
assert len(bl['slots'])==6 and bl['category']=='extra-complex'
event('subtask.revise',{'subtask_id':'PROJECTOR','baseline':bl,'reason':'Approved sequencing prerequisite011 is verified, current independentR5 target graph is genuinely approved. Refresh exact operative inputs and add verifiedNATIVE-DELIVERY dependency; retain original criteria/team/scope. Both prior solver identities are terminal after administrative-only settlements.'})
print(json.dumps({'revision':state()['revision'],'round':state()['orchestration']['subtasks']['PROJECTOR']['round'],'baseline':baseline_ref('PROJECTOR'),'inputs':ref(packet),'selected_inputs':len(selected),'status':'prepared_not_rebound_or_released'}))
