"""Final-byte manager inspection. No native commands or canonical mutation."""
from operate import *
import ast
from unittest.mock import patch
w=ROOT/'Verification/aether-lean-typst-migration'/TASK/'work/G5-NATIVE'
def read(n): return json.loads((w/n).read_text())
def refs(v):
 if isinstance(v,dict):
  if set(v)=={'path','sha256'}: yield v
  else:
   for x in v.values():yield from refs(x)
 elif isinstance(v,list):
  for x in v:yield from refs(x)
r=read('result-round3.json');s=state()
assert ref(str((w/'result-round3.json').relative_to(ROOT)))['sha256']=='24512d306d021d43bdd7666cba2ad74d3a265c940facd390546a9e552d0d8442'
assert r['baseline']['sha256']==s['orchestration']['subtasks']['NATIVE-TRUST']['digest']
assert [x['requirement'] for x in r['criteria']]==s['orchestration']['subtasks']['NATIVE-TRUST']['baseline']['criteria']
direct={x['path']:x for x in refs(r)}
for x in direct.values():assert ref(x['path'])==x,x
pres=read('round3-preservation.json')
for row in pres['unchanged']:assert ref(row['reference']['path'])==row['reference']
for row in pres['adaptations']:
 for key in ['current_reference','preserved_preimage']:assert ref(row[key]['path'])==row[key]
 assert row['historical_live_reference']['sha256']==row['preserved_preimage']['sha256']
snap=BASE/'native-review-snapshot05';snap.mkdir(exist_ok=False)
for x in r['changes']:(snap/pathlib.Path(x['path']).name).write_bytes((ROOT/x['path']).read_bytes())
(snap/'changes.diff').write_bytes((w/'round3-changes.diff').read_bytes())
def nodes(p):return {x.name:ast.dump(x,include_attributes=False) for x in ast.parse(p.read_text()).body if isinstance(x,(ast.FunctionDef,ast.ClassDef))}
changes={}
for name in ['formal_check.py','run_confined.py']:
 old=nodes(w/'round3-preimages'/name);new=nodes(ROOT/'tools/physics'/name)
 assert set(old)==set(new)
 changes[name]=sorted(k for k in old if old[k]!=new[k])
assert changes=={'formal_check.py':['_raw_export','_view_sources'],'run_confined.py':['create_native_profile']}
sys.path.insert(0,str(ROOT/'tools/physics'));import formal_check as fc;import run_confined as rc
observations=[]
with patch.object(rc.NativeSession,'run',side_effect=AssertionError('Native launch forbidden during manager read inspection')):
 profile=rc.native_profile(r['current_profile']);assert profile['purpose']=='initial_qualification'
 assert profile['limits']==dict(rc.NATIVE_DEFAULTS,staging_output_bytes=256<<20)
 assert rc.native_profile(r['default_profile_status']['profile'])['limits']==rc.NATIVE_DEFAULTS
 assert fc.OBJECT_VIEW_BYTES==128<<20
 rc.validate_native_qualification(r['qualification'],r['current_profile'])
 fc._import_qualification(r['import_qualification'],{'profile':r['current_profile'],'qualification':r['qualification'],'toolchain':rc.NATIVE_SELECTION})
 ops=read('round3-operational-result.json');cal=read('round3-calibration-result.json')
 for x in [*ops['compilations'],ops['export'],ops['replay'],*cal['compilations'],cal['export']]:
  value,row,_=fc._execution(x,qualified=False)
  assert row['status']=='passed' and row['terminal_reaped'] and row['descendants_terminal']
  observations.append({'execution':x,'phase':value['phase'],'object_view':value.get('object_view'),'status':row['status'],'terminal_reaped':row['terminal_reaped'],'descendants_terminal':row['descendants_terminal']})
 _,h,d=fc._raw_export(ops['export'],qualified=False);assert set(ops['actual_names'])<=set(d)
 _,h,d=fc._raw_export(cal['export'],qualified=False)
 assert set(cal['selected'])<=set(d) and len(d)==6089 and cal['output_bytes']==(ROOT/cal['output']['path']).stat().st_size==222333599
 assert ref(cal['output']['path'])==cal['output']
 selected={n:{'kind':d[n].get('kind'),'module':d[n].get('module')} for n in cal['selected']}
 denial=read('round3-view-write-result.json');_,row,_=fc._execution(denial['execution'],qualified=False)
 assert 'operation not permitted' in row['stdout'] and row['terminal_reaped'] and row['descendants_terminal']
 cap=read('round3-output-interim.json');rc.native_observation_context(cap,r['current_profile'])
 assert cap['exit_code']==-25 and cap['terminal_reaped'] and cap['descendants_terminal'] and cap['peak_sampled_staging_bytes']==256<<20
 try:rc.native_profile(ref('control_records/physics/native-profiles/initial-v1-route07.json'))
 except fc.RecordError as e:assert 'native_owner_changed' in str(e)
 else:raise AssertionError('Stale runner profile accepted')
 iq=read('import-qualification-r3.json')
 try:fc._raw_export(iq['export_run'],qualified=False)
 except fc.RecordError as e:assert 'formal_probe_export_not_proof' in str(e)
 else:raise AssertionError('Qualification-only export accepted')
tests=read('round3-focused-test-result.json');assert tests['exit_code']==0 and tests['status']=='passed' and 'Ran 13 tests' in tests['stderr']
for k in ['adapter','runner','tests']:assert ref(tests[k]['path'])==tests[k]
inspection={'status':'passed','result':ref(str((w/'result-round3.json').relative_to(ROOT))),'direct_references_checked':len(direct),'unchanged_preservation_references_checked':len(pres['unchanged']),'exact_live_changes':r['changes'],'changed_existing_functions':changes,'source_review':'Complete final diff directly read: only explicit profile output ceiling/default separation and selected-profile raw-export bound; object view remains128MiB. Schema/exporter/source/accepted root exact. No additional source defect found.','pure_reader_inspection':observations,'boundary_and_import_qualification':'Current exact owner/profile/runner checks passed with native launch forbidden.','measured_template_export':{'output':cal['output'],'bytes':222333599,'declarations':len(d),'selected':selected,'scope':h['scope']},'actual_output_enforcement':{'signal':'SIGXFSZ','bytes':268435456,'terminal_reaped':True},'negative_reads':['stale runner profile rejected','qualification-only export rejected as proof'],'native_commands_launched':False,'focused_test_result':ref(str((w/'round3-focused-test-result.json').relative_to(ROOT))),'review_snapshot':ref(str((snap/'changes.diff').relative_to(ROOT))),'limitations':r['limits'],'applicability':'Current engineering implementation and interim profile verified. Older runner-bound executions remain historical. Independent target preparation, real009 proof/model and final production calibration remain subsequent work.'}
save('native-round3-inspection.json',inspection)
print(json.dumps({'status':'passed','direct_refs':len(direct),'preserved':len(pres['unchanged']),'inspection':ref(str((BASE/'native-round3-inspection.json').relative_to(ROOT)))}))
