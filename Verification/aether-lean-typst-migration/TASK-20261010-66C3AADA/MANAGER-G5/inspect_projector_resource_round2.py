"""Inspect the terminal partial export as failure evidence, not accepted output."""
from operate import *
import signal
from unittest.mock import patch
w=ROOT/'Verification/aether-lean-typst-migration'/TASK/'work/G5-PROJECTOR-TARGETS'
r=json.loads((w/'result-round2.json').read_text())
assert ref(str((w/'result-round2.json').relative_to(ROOT)))['sha256']=='5f93253beff03232b0b508b55fc6ea8f19ad333c3e6a82c720db253af6220f0f'
def refs(x):
 if isinstance(x,dict):
  if set(x)=={'path','sha256'}:yield x
  else:
   for y in x.values():yield from refs(y)
 elif isinstance(x,list):
  for y in x:yield from refs(y)
direct={x['path']:x for x in refs(r)}
assert all(ref(x['path'])==x for x in direct.values())
preservation=json.loads((ROOT/r['preservation']['path']).read_text())
preserved=list(refs(preservation));assert all(ref(x['path'])==x for x in preserved)
sys.path.insert(0,str(ROOT/'tools/physics'))
import formal_check as fc,run_confined as rc
execution=json.loads((ROOT/r['actual_retry']['execution']['path']).read_text())
row=json.loads((ROOT/execution['observation']['path']).read_text())
output=ROOT/execution['output']['path']
assert row['status']=='tool_failure' and row['exit_code']==-signal.SIGXFSZ
assert row['terminal_reaped'] and row['descendants_terminal'] and not row['remaining_processes']
assert output.stat().st_size==134217728==rc.native_profile(execution['profile'])['limits']['staging_output_bytes']
with output.open('rb') as stream:header=json.loads(stream.readline(fc.RAW_LINE_BYTES+1))
assert {'AEtherFlow.GRBenchmark.RestProjectorModel','AEtherFlow.GRBenchmark.RestSpace'}<=set(header['modules'])
with patch.object(rc.NativeSession,'run',side_effect=AssertionError('Manager inspection cannot launch native work')):
 rc.native_observation_context(row,execution['profile'],scope=w)
 compilation_refs=[execution['compile'],*execution['imports']]
 compilations=[fc._execution(x)[0] for x in compilation_refs]
 view,copies=fc._object_view(execution['object_view'],compilation_refs,compilations,execution['profile'],execution['owner'],ROOT/row['staging'])
 assert row['inputs']==[execution['code'],*copies,execution['request']['query']]
 assert execution['request']['search_roots']==[view['root'],*rc.native_profile(execution['profile'])['lean_paths']]
 try:fc._execution(r['actual_retry']['execution'])
 except fc.RecordError as exc:rejection=str(exc)
 else:raise AssertionError('Failed partial export accepted')
save('projector-targets-resource-inspection-round2.json',{
 'status':'confirmed_partial_resource_failure','result':ref(str((w/'result-round2.json').relative_to(ROOT))),
 'direct_refs_checked':len(direct),'preservation_refs_checked':len(preserved),
 'actual_retry':r['actual_retry'],'signal':signal.Signals(-row['exit_code']).name,
 'exact_native_context':'Current pure native context validates the actual profile, inputs, environment and policy; exact readonly view reconstructs both authenticated compilation object sets.',
 'namespace_resolution':'Actual partial header contains both exact shared and template modules; prior root shadow failure did not recur.',
 'partial_rejected_by_pure_reader':rejection,'output_accepted':False,'native_commands_launched':False,
 'remaining_gate':'Complete export exceeds current128MiB limit; exact full size is unknown. Both native hard ceiling and pure raw-export bound need scoped owner disposition. No other limit failure is shown.',
 'preservation':'Scientific shared/template, current runner/adapter/profile/exporter, source/model/question/assumption leaves and all prior failures retain exact hashes. Old adapter-pinned environment/inventory remain historical.',
 'manager_decisions':'No target approval, type export, proof, admissible model or Gate A acceptance.'})
print(json.dumps({'inspection':ref(str((BASE/'projector-targets-resource-inspection-round2.json').relative_to(ROOT))),'direct':len(direct),'preserved':len(preserved),'rejection':rejection}))
