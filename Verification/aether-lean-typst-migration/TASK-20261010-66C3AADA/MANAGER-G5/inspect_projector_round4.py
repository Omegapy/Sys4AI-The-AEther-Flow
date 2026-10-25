"""Current exact metadata delta, preserved evidence and pure environment inspection."""
from team import *
from unittest.mock import patch
sys.path.insert(0,str(ROOT/'tools/physics'));import formal_check as fc;import run_confined as rc;import records_v2 as rec
w=ROOT/'Verification/aether-lean-typst-migration'/TASK/'work/G5-PROJECTOR-TARGETS'
r=json.loads((w/'result-round4.json').read_text());old=json.loads((w/'manager-assembly-round3.json').read_text());new=json.loads((w/'manager-assembly-round4.json').read_text())
expected=copy.deepcopy(old);envref=ref(str((w/'environment-round4.json').relative_to(ROOT)));invref=ref(str((w/'native-inventory-round4.json').relative_to(ROOT)))
expected['environment']=envref;expected['native_inventory']=invref;expected['target_payload_pending_trust_policy']['environment_closure']=envref;expected['axiom_policy_payload_pending_review']['trusted_execution_closure']=envref;expected['axiom_policy_payload_pending_review']['native_mechanism_inventory']=invref
assert new==expected and new['owner_decisions_written']==[]
e=json.loads((w/'environment-round3.json').read_text());e['adapter']=ref('tools/physics/formal_check.py');assert e==json.loads((w/'environment-round4.json').read_text())
inv=json.loads((w/'native-inventory-round3.json').read_text());changed=0
for i,x in enumerate(inv['sources']):
 if x['path']=='tools/physics/formal_check.py':inv['sources'][i]=e['adapter'];changed+=1
assert changed==1 and inv==json.loads((w/'native-inventory-round4.json').read_text())
refs={}
for x in rec.refs(r):refs[(x['path'],x['sha256'])]=x
for x in refs.values():assert ref(x['path'])==x and (ROOT/x['path']).stat().st_size<=250000
preserved=json.loads((w/'preservation-before-round4.json').read_text())['references']
for x in preserved:assert ref(x['path'])==x
check=json.loads((w/'pure-refresh-checks-round4.json').read_text());assert check['status']=='passed' and check['native_calls']==0 and check['native_run_patched_to_fail'] and check['declaration_count']==6089
assert check['environment']==envref and check['inventory']==invref and check['assembly']==ref(str((w/'manager-assembly-round4.json').relative_to(ROOT)))
assert len(check['retained_executions'])==4 and all(x['status']=='passed' and x['terminal_reaped'] for x in check['retained_executions'])
assert [x['exact_type'] for x in check['selected_type_checks']]==[x['elaborated_type'] for x in new['target_payload_pending_trust_policy']['declarations']]
with patch.object(rc.NativeSession,'run',side_effect=AssertionError('Native execution forbidden in manager metadata inspection')) as launch:
 env,compiled,serializer=fc._environment(envref);fc._shape(inv,'native_inventory');fc._exact(inv)
 assert env==e and rc.native_profile(env['profile'])['purpose']=='initial_qualification' and launch.call_count==0
assert ref('aether-flow-ontology/lean/AEtherFlow/GRBenchmark/RestProjectorModel.lean')['sha256']=='16e34c22234a67d023db015ff20b271036876e60e681a24226672a366a8c28f5'
assert ref('aether-flow-ontology/lean/AEtherFlow.lean')['sha256']=='41a2f8b1cdbb1d04288e7356beebeef29cfdcfbeba141970cc23fc560922fd89'
assert not (ROOT/'aether-flow-ontology/lean/AEtherFlow/GRBenchmark/RestSpace.lean').exists()
out={'status':'passed','result':ref(str((w/'result-round4.json').relative_to(ROOT))),'assembly':check['assembly'],'environment':envref,'native_inventory':invref,'current_adapter':e['adapter'],'direct_references_checked':len(refs),'preserved_references_checked':len(preserved),'unchanged_execution_refs':[x['reference'] for x in check['retained_executions']],'selected_types':[x['exact_type'] for x in check['selected_type_checks']],'delta':'Only the environment adapter and one native-inventory source change; the assembly replaces the corresponding five references. All other content is exactly equal to the independently inspected round3 assembly.','pure_checks':ref(str((w/'pure-refresh-checks-round4.json').relative_to(ROOT))),'reused_independent_lower_inspection':ref(str((BASE/'projector-targets-lower-inspection-round3.json').relative_to(ROOT))),'reused_source_inspection':ref(str((BASE/'projector-targets-final-inspection-round3.json').relative_to(ROOT))),'current_native_adapter_inspection':ref(str((BASE/'native-round4-inspection.json').relative_to(ROOT))),'manager_native_calls':0,'source_review':'Exact shared definition, template, source model, question, assumptions, serializer and both complete elaborated-type references are unchanged from independent direct inspection. No scientific premise or proof has been introduced.','limits':['Genuine new manager trust review/policy/target/approval and full current graph are the next gate before solver dispatch.','Preserved old adapter graphs remain historical.','Initial qualification profile only; original009 full proof/model/independent review/Gate A and measured production calibration remain pending.']}
p=save('projector-targets-final-inspection-round4.json',out);print(json.dumps({'inspection':ref(p),'references':len(refs),'preserved':len(preserved),'native_calls':0}))
