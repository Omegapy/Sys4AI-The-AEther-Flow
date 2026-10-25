"""Direct final-byte manager inspection; no native commands or Task mutation."""
from operate import *
import ast, difflib
from unittest.mock import patch

w = ROOT / 'Verification/aether-lean-typst-migration' / TASK / 'work/G5-NATIVE'
result = json.loads((w / 'result-round2.json').read_text())
assert ref(str((w / 'result-round2.json').relative_to(ROOT)))['sha256'] == 'bd177d037bd536436eadda9d82152afc812b7e9f203379088bb0b50dffb9d838'
assert result['baseline']['sha256'] == state()['orchestration']['subtasks']['NATIVE-TRUST']['digest']
assert [x['requirement'] for x in result['criteria']] == state()['orchestration']['subtasks']['NATIVE-TRUST']['baseline']['criteria']

def references(value):
 if isinstance(value,dict):
  if set(value)=={'path','sha256'}: yield value
  else:
   for v in value.values(): yield from references(v)
 elif isinstance(value,list):
  for v in value: yield from references(v)

direct={r['path']:r for r in references(result)}
assert all(ref(r['path'])==r for r in direct.values())
preservation=json.loads((w/'round2-preservation.json').read_text())
assert all(ref(row['reference']['path'])==row['reference'] for row in preservation['unchanged'])
for row in preservation['explicit_live_adaptations']:
 assert ref(row['current_reference']['path'])==row['current_reference']
 assert ref(row['preserved_preimage']['path'])==row['preserved_preimage']
 assert row['old_live_reference']['sha256']==row['preserved_preimage']['sha256']

snapshot=BASE/'native-review-snapshot04';snapshot.mkdir(exist_ok=False)
diffs=[]
for r in result['changes']:
 p=ROOT/r['path'];old=w/'round2-preimages'/p.name
 (snapshot/p.name).write_bytes(p.read_bytes())
 diffs.extend(difflib.unified_diff(old.read_text().splitlines(True),p.read_text().splitlines(True),fromfile='prior/'+r['path'],tofile='current/'+r['path']))
(snapshot/'changes.diff').write_text(''.join(diffs))

def nodes(p):
 return {x.name:ast.dump(x,include_attributes=False) for x in ast.parse(p.read_text()).body if isinstance(x,(ast.FunctionDef,ast.ClassDef))}
old=nodes(w/'round2-preimages/formal_check.py');new=nodes(ROOT/'tools/physics/formal_check.py')
changed=sorted(k for k in old if old[k]!=new[k])
assert changed==sorted(['_execution_body','_finish_execution','compile_module','export_module','replay_module'])
assert set(new)-set(old)=={'_view_sources','_object_view','_make_object_view'}
old_schema=json.loads((w/'round2-preimages/formal-runtime-v1.json').read_text());new_schema=json.loads((ROOT/'tools/physics/schema/formal-runtime-v1.json').read_text())
schema_copy=json.loads(json.dumps(new_schema));del schema_copy['$defs']['object_view'];del schema_copy['$defs']['object_view_entry'];del schema_copy['$defs']['execution']['properties']['object_view']
assert schema_copy==old_schema

sys.path.insert(0,str(ROOT/'tools/physics'))
import formal_check as fc
import run_confined as rc
ops=json.loads((w/'round2-operational-result.json').read_text())
observations=[]
with patch.object(rc.NativeSession,'run',side_effect=AssertionError('Native launch forbidden in manager read inspection')):
 rc.validate_native_qualification(result['qualification'],result['current_profile'])
 fc._import_qualification(result['import_qualification'],{'profile':result['current_profile'],'qualification':result['qualification'],'toolchain':rc.NATIVE_SELECTION})
 for r in [*ops['compilations'],ops['export'],ops['replay']]:
  value,row,_=fc._execution(r,qualified=False)
  assert row['status']=='passed' and row['terminal_reaped'] and row['descendants_terminal']
  observations.append({'execution':r,'phase':value['phase'],'object_view':value.get('object_view'),'status':row['status'],'terminal_reaped':row['terminal_reaped'],'descendants_terminal':row['descendants_terminal']})
 exported,header,declarations=fc._raw_export(ops['export'],qualified=False)
 assert set(ops['actual_names'])<=set(declarations)
 denial=json.loads((w/'round2-view-write-result.json').read_text())
 _,denied,_=fc._execution(denial['execution'],qualified=False)
 assert 'operation not permitted' in denied['stdout'] and denied['terminal_reaped'] and denied['descendants_terminal']

tests=json.loads((w/'round2-focused-test-result.json').read_text())
assert tests['exit_code']==0 and tests['status']=='passed' and 'Ran 10 tests' in tests['stderr']
assert all(ref(tests[k]['path'])==tests[k] for k in ('adapter','schema','tests'))
inspection={
 'status':'passed','result':ref(str((w/'result-round2.json').relative_to(ROOT))),
 'direct_references_checked':len(direct),'unchanged_preservation_references_checked':len(preservation['unchanged']),
 'exact_live_changes':result['changes'],'preserved_preimages':preservation['explicit_live_adaptations'],
 'changed_existing_functions':changed,'new_functions':sorted(set(new)-set(old)),
 'unchanged_existing_functions':sorted(set(old)-set(changed)),
 'schema_change':'Only additive optional execution.object_view and two closed object-view definitions; all previous definitions exactly retained.',
 'source_review':'Complete changed mapping, producer, stored execution, schema and focused test diff directly read. Exact original compilation/module/source-to-copy set, readonly regular single-link complete tree, aliases/collisions/runtime namespace and stage overlap checks; deterministic native input/root binding preserved. No new source defect found.',
 'pure_reader_inspection':observations,'exported_expected_names':ops['actual_names'],
 'native_commands_launched':False,'write_denial':'Actual retained native attempt returned operation not permitted; current pure execution context and terminal state reopened.',
 'focused_test_result':ref(str((w/'round2-focused-test-result.json').relative_to(ROOT))),
 'applicability':'Runner/profile/exporter/runtime and boundary/import qualification bytes unchanged; reopened with current pure readers. Prior adapter-pinned environments remain historical. Real independent target retry, model/proof review, Gate A and measured final limits remain subsequent work.',
 'review_snapshot':ref(str((snapshot/'changes.diff').relative_to(ROOT)))
}
save('native-round2-inspection.json',inspection)
print(json.dumps({'status':'passed','direct_refs':len(direct),'preserved':len(preservation['unchanged']),'inspection':ref(str((BASE/'native-round2-inspection.json').relative_to(ROOT)))}))
