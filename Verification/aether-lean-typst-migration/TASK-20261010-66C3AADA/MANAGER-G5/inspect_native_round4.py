from team import *
import ast
from unittest.mock import patch
w=ROOT/'Verification/aether-lean-typst-migration'/TASK/'work/G5-NATIVE';r=json.loads((w/'result-round4.json').read_text())
assert ref(str((w/'result-round4.json').relative_to(ROOT)))['sha256']=='2c47e4140b20802b8d947a84e05840a0249f85403bfa18e206263425d184f972'
def refs(v):
 if isinstance(v,dict):
  if set(v)=={'path','sha256'}:yield v
  else:
   for x in v.values():yield from refs(x)
 elif isinstance(v,list):
  for x in v:yield from refs(x)
def check(x):
 assert hashlib.sha256((ROOT/x['path']).read_bytes()).hexdigest()==x['sha256'],x
refs_direct={x['path']:x for x in refs(r)}
for x in refs_direct.values():check(x)
pres=json.loads((w/'round4-preservation.json').read_text())
for row in pres['unchanged']:
 x=row.get('reference',row);check(x)
for row in pres['adaptations']:
 check(row['current']);check(row['exact_preimage']);assert row['expected_sha256']==row['exact_preimage']['sha256']
def nodes(p):return {x.name:x for x in ast.parse(p.read_text()).body if isinstance(x,(ast.FunctionDef,ast.ClassDef))}
old=nodes(w/'round4-preimages/formal_check.py');new=nodes(ROOT/'tools/physics/formal_check.py');assert set(old)==set(new)
changed=sorted(k for k in old if ast.dump(old[k],include_attributes=False)!=ast.dump(new[k],include_attributes=False));assert changed==['_exclude_trusted_writes','_trusted_references','validate_record']
oldloop=next(x for x in ast.walk(old['validate_record']) if isinstance(x,ast.For) and isinstance(x.target,ast.Name) and x.target.id=='candidate_owner')
newloop=next(x for x in ast.walk(new['validate_record']) if isinstance(x,ast.For) and isinstance(x.target,ast.Name) and x.target.id=='candidate_owner')
class Rename(ast.NodeTransformer):
 def visit_Name(self,node):
  if node.id=='candidate_owner':node.id='assignment'
  return node
assert ast.dump(Rename().visit(oldloop.body[0]),include_attributes=False)==ast.dump(new['_exclude_trusted_writes'].body[0],include_attributes=False)
assert isinstance(newloop.body[0],ast.Expr) and newloop.body[0].value.func.id=='_exclude_trusted_writes'
old['validate_record']=nodes(w/'round4-preimages/formal_check.py')['validate_record'];oldloop=next(x for x in ast.walk(old['validate_record']) if isinstance(x,ast.For) and isinstance(x.target,ast.Name) and x.target.id=='candidate_owner');oldloop.body=newloop.body
assert ast.dump(old['validate_record'],include_attributes=False)==ast.dump(new['validate_record'],include_attributes=False)
sys.path.insert(0,str(ROOT/'tools/physics'));import formal_check as fc;import run_confined as rc
with patch.object(rc.NativeSession,'run',side_effect=AssertionError('No native commands during manager check')):
 schema=ref('tools/physics/schema/formal-runtime-v1.json');assert fc._trusted_references([schema])==[schema]
 stale=json.loads((w/'round4-current-graph-stale-final.json').read_text())
 try:fc._trusted_references(stale['roots'])
 except fc.RecordError as e:assert str(e)=='changed_reference:tools/physics/formal_check.py'
 else:raise AssertionError('Stale graph accepted')
 graph=json.loads((w/'round4-preserved-graph-check-final.json').read_text());assert graph['count']==len(graph['references'])==193
 for x in graph['references']:
  if x==graph['logical_adapter_reference']:check(graph['preserved_adapter'])
  else:check(x)
 try:fc._exclude_trusted_writes({'fit':{'writes':['aether-flow-ontology/lean/AEtherFlow/GRBenchmark/RestProjectorModel.lean']}},graph['references'])
 except fc.RecordError as e:assert str(e)=='formal_trusted_write_overlap'
 else:raise AssertionError('Nested shared source grant accepted')
tests=json.loads((w/'round4-focused-test-result.json').read_text());assert tests['returncode']==0 and 'Ran 16 tests' in tests['stderr']
for k in ['adapter','tests']:check(tests[k])
reads=json.loads((w/'round4-current-native-type-reads.json').read_text());assert reads['status']=='passed_lower_pure_reads' and len(reads['executions'])==4 and len(reads['selected'])==2 and reads['declarations']==6089 and all(x['exact_type_match'] for x in reads['selected'])
# Execution/import/type routines are AST-identical, all exact preserved refs match;
# retain independent manager lower inspection and final worker current reopens.
snap=BASE/'native-review-snapshot06';snap.mkdir(exist_ok=False)
for x in r['changes']:(snap/pathlib.Path(x['path']).name).write_bytes((ROOT/x['path']).read_bytes())
(snap/'changes.diff').write_bytes((w/'round4-changes.diff').read_bytes())
record={'status':'passed','result':ref(str((w/'result-round4.json').relative_to(ROOT))),'direct_refs_checked':len(refs_direct),'unchanged_preserved_refs_checked':len(pres['unchanged']),'exact_changes':r['changes'],'changed_functions':changed,'all_other_functions':'AST-identical; no runner/schema/profile/exporter/qualification/scientific source changes.','production_gate':'AST comparison proves unchanged overlap predicate moved into preexisting shared helper; validate_record differs only by calling it with the once-computed closure.','provenance_correction':'The helper was preexisting; earlier manager newly-added wording is explicitly corrected in the board.','pure_actual_schema':'Current complete authentic schema traverses as one trustedfile; property definitions are data.','strict_current_graph':'Correct stale adapter rejection; no preserved graph claimed current.','preserved_graph':'All193 authentic preserved graph refs rehashed, exact prior adapter resolves only to preservedpreimage in evidence. Current shared production predicate rejects real sharedsource write overlap. No productpin exception.','lower_execution_type_applicability':'All lower relevant functions AST-identical; prior independent manager exact-type/source checks remain applicable to unchangednative/typeleaves. Worker independently reopened them under finaladapter with nativecommands forbidden.','focused_test_result':ref(str((w/'round4-focused-test-result.json').relative_to(ROOT))),'review_snapshot':ref(str((snap/'changes.diff').relative_to(ROOT))),'native_commands_launched':False,'required_next':'Proper target owner refreshes adapter-bound environment/nativeinventory, then manager genuine new approvals and fullcurrentgraph/writeexclusion before solverdispatch.','limitations':r['limits']}
save('native-round4-inspection.json',record)
print(json.dumps({'inspection':ref(str((BASE/'native-round4-inspection.json').relative_to(ROOT))),'direct_refs':len(refs_direct),'preserved':len(pres['unchanged']),'status':'passed'}))
