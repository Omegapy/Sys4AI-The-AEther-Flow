from team import *
w=ROOT/'Verification/aether-lean-typst-migration'/TASK/'work/G5-PROJECTOR-TARGETS'
r=json.loads((w/'result-round3.json').read_text());assert ref(str((w/'result-round3.json').relative_to(ROOT)))['sha256']=='73e6f1c7772304792820ff1ea763bf0805e4cc8a6f5f2ef1c8c4a4665c4ca68e'
def refs(v):
 if isinstance(v,dict):
  if set(v)=={'path','sha256'}:yield v
  else:
   for x in v.values():yield from refs(x)
 elif isinstance(v,list):
  for x in v:yield from refs(x)
direct={x['path']:x for x in refs(r)}
for x in direct.values():assert ref(x['path'])==x,x
before=json.loads((w/'preservation-before-round3.json').read_text());preserved=list(refs(before))
for x in preserved:assert ref(x['path'])==x,x
assert not (ROOT/'aether-flow-ontology/lean/AEtherFlow/GRBenchmark/RestSpace.lean').exists()
assert r['unresolved_child_defects']==[] and r['product_files_written']==[]
lower=json.loads((BASE/'projector-targets-lower-inspection-round3.json').read_text());assert lower['status']=='lower_preparation_inspection_passed_pending_terminal_result'
assert [x['criterion'] for x in r['criteria']]==state()['orchestration']['subtasks']['PROJECTOR-TARGETS']['baseline']['criteria']
record={'status':'passed','result':ref(str((w/'result-round3.json').relative_to(ROOT))),'direct_result_refs_checked':len(direct),'preserved_refs_checked':len(preserved),'lower_inspection':ref(str((BASE/'projector-targets-lower-inspection-round3.json').relative_to(ROOT))),'source_type_correspondence':'Complete actual structural selected types, origins, universes, exact nine-binder signatures and unchanged shared declaration checked by pure consumers. Sources, model/question and assumptions directly read; source-faithful adoptedGR only.','native_evidence':'Four fresh current qualified operations by actual independent target owner; no oldobjects reused. Pure environment/export/typed checks independently passed with native launch forbidden.','preservation':'All selected current and historical refs match; accepted root remains exact and canonical proof module absent. Worker made no product edits.','typed_assembly':'Exact acyclic draft with only genuine manager decisions pending. No target/proof/model approval was fabricated.','scope':'Target preparation only; original009 complete categoryteam, scientific/nonvacuity reviews, actualnegativevariants and measuredfinalresources remain mandatory.','native_completion':{'tool':'collaboration.list_agents','result':{'agents':[{'agent_name':'/root/migration_manager_g5/projector_targets','agent_status':'completed'}]}},'native_commands_launched':False,'remaining_implementation_defects':[]}
p=save('projector-targets-final-inspection-round3.json',record)
event('assignment.observe',{'assignment_id':'G5-PROJECTOR-TARGETS','changes':r['changes'],'receipt':record['native_completion']})
print(json.dumps({'revision':state()['revision'],'inspection':ref(p),'direct_refs':len(direct),'preserved':len(preserved)}))
