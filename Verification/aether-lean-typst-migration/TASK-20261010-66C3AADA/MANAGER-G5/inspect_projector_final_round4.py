"""Bounded exact final integration inspection; no native call or Task mutation."""
from team import *
from pathlib import Path
sys.path.insert(0,str(ROOT/'tools/physics'));import formal_check as f,records_v2 as rec
s=state();assert s['revision']==727
w=ROOT/'Verification/aether-lean-typst-migration'/TASK/'work/G5-PROJECTOR-IMPL';d=w/'final-stage-r4'
refs={};temporal=[]
temp=str((d/'temporary/AEtherFlow/GRBenchmark/RestSpace.lean').relative_to(ROOT))
def walk(v):
 if isinstance(v,dict):
  if isinstance(v.get('path'),str) and isinstance(v.get('sha256'),str):
   rr={k:v[k] for k in ('path','sha256')}
   if rr['path']==temp:temporal.append(rr)
   else:refs[(rr['path'],rr['sha256'])]=rr
  for x in v.values():walk(x)
 elif isinstance(v,list):
  for x in v:walk(x)
def read(rr):
 assert ref(rr['path'])==rr;v=json.loads((ROOT/rr['path']).read_bytes());walk(v);return v
rr=ref(str((d/'result.json').relative_to(ROOT)));r=read(rr)
assert r['status']=='all_original009_implementation_criteria_evidenced_pending_manager_verification'
assert r['acceptance']=='G5-ACCEPTANCE-PROJECTOR-R4' and r['native_positive_runs_repeated']==0
assert [x['criterion'] for x in r['criteria']]==s['orchestration']['subtasks']['PROJECTOR']['baseline']['criteria']
assert all(x['status']=='supported' for x in r['criteria'])
p=read(r['positive_stage']);formal=read(r['positive_formal']);rec.shape(formal,'formal_check')
pub=read(r['positive_publication']);final=read(r['final_positive_reopen'])
assert pub['status']=='current' and pub['record']==r['positive_formal'] and pub['native_runs_repeated']==0
assert final['result']['status']=='current' and final['result']['record']==r['positive_formal'] and final['native_runs_repeated']==0
assert formal['exports']==p['exports'] and formal['target']==p['target'] and formal['scientific_review']==[r['independent_scientific_review']] and formal['nonvacuity_review']==[r['independent_nonvacuity_review']]
for key,kind in [('independent_scientific_review','scientific_review'),('independent_nonvacuity_review','nonvacuity_review')]:
 leaf=f._leaf(r[key],kind);f._exact(leaf);walk(leaf);owner,_=f._owned(r[key],leaf)
 assert owner['function']=='reviewer' and leaf['exports']==p['exports'] and leaf['decision']=='approved' and not leaf['recovery_claim']
positive=(ROOT/p['source']['path']).read_bytes();assert hashlib.sha256(positive).hexdigest()=='f4d497498c00c2e56772f1a985a9ffaaaab91e86010407d07cd21f6ba7f326da'
initial=read(r['temporary_baseline']);assert initial['same_bytes'] and initial['temporary']['path']==temp
marker=b'\nend AEtherFlow.GRBenchmark\n';expected_first=positive.replace(marker,b'\ntheorem incompleteLocal : True := by sorry\n'+marker)
start=positive.index(b'theorem restProjector_idempotent');i=positive.index(b'    restProjector g c u (restProjector g c u v) = restProjector g c u v := by\n',start);j=positive.index(b'\n/-- A concrete bilinear form',i)
expected_second=positive[:i]+b'    restProjector g c u v = restProjector g c u v := by\n  rfl\n'+positive[j:]
negative=[];restorations=[]
for index,nr in enumerate(r['negatives']):
 n=read(nr);mutation=read(n['mutation']);semantic=read(n['semantic']);rejection=read(n['rejection']);rest=read(n['restoration']);attempt=read(rejection['rejected_attempt']);rec.shape(attempt,'formal_check')
 assert n['status']=='intended_negative_passed' and n['accepted'] is False and n['all_native_processes_terminal']
 assert (ROOT/n['source']['path']).read_bytes()==[expected_first,expected_second][index]
 assert mutation['temporary_path']==temp and mutation['positive_before']['sha256']==p['source']['sha256']
 assert rejection['status']=='rejected' and rejection['accepted'] is False and rejection['observed_error']==rejection['expected_error']==['formal_unapproved_axiom','formal_dependency_semantics_changed'][index]
 assert semantic['changed_target_types']==[[],['AEtherFlow.GRBenchmark.restProjector_idempotent']][index]
 assert semantic['unapproved_axioms']==[['sorryAx'],[]][index] and semantic['full_canonical_key_lookup']
 assert attempt['target']==p['target'] and attempt['scientific_review']==formal['scientific_review'] and attempt['nonvacuity_review']==formal['nonvacuity_review']
 assert attempt['target_match']['state']==['passed','failed'][index] and attempt['axiom_audit']['state']==['failed','passed'][index]
 assert rest['temporary']['path']==rest['before']['path']==temp and rest['temporary']['sha256']==p['source']['sha256']
 assert rest['before']['sha256']==rest['immutable_variant']['sha256']==n['source']['sha256'] and rest['byte_comparison']
 negative.append(n);restorations.append(n['restoration'])
assert (ROOT/temp).read_bytes()==positive and r['final_temporary']==ref(temp)
resources=read(r['resources']);profile=read(resources['profile']);env=read(p['environment']);operation_count=0
operations=[p['runs'],*[n['runs'] for n in negative]]
for label,runs in zip(('positive','incomplete-local','changed-target'),operations):
 compiled=None
 for name,er in runs.items():
  e=read(er);f._shape(e,'execution');run=read(e['observation']);operation_count+=1
  measured=resources['operations'][label][name]
  assert measured['execution']==er and measured['observation']==e['observation']
  assert measured['native_seconds']==run['elapsed_seconds']
  for field in ('peak_sampled_rss_bytes','peak_sampled_processes','peak_sampled_staging_bytes'):assert measured[field]==run[field]
  assert run['status']=='passed' and run['exit_code']==0 and run['terminal_reaped'] and run['descendants_terminal'] and not run['descendant_inventory_unknown'] and not run['remaining_processes'] and not run['errors']
  assert e['profile']==resources['profile'] and e['qualification']==resources['qualification'] and e['imports']==env['additional_imports']
  if name=='compile':compiled=e
  elif name in ('export','replay'):assert e['sources']==compiled['sources'] and e['objects']==compiled['objects']
  elif name=='trusted_lookup':assert e['compile']==env['trusted_module']
  assert run['elapsed_seconds']<=profile['limits']['total_seconds'] and run['peak_sampled_rss_bytes']<=profile['limits']['observed_rss_bytes'] and run['peak_sampled_staging_bytes']<=profile['limits']['staging_output_bytes']
  if e['output']:
   path=ROOT/e['output']['path'];assert path.stat().st_size<=profile['limits']['staging_output_bytes']
   assert measured['raw_bytes']==path.stat().st_size
 for key in ('target_match','axiom_audit','kernel_recheck'):
  if key in formal:walk(formal[key])
assert operation_count==12
for label,limits in resources['headroom'].items():
 assert label in ('positive','incomplete-local','changed-target')
 for key,v in limits.items():assert v['unused']==v['bound']-v['observed']>0 and abs(v['unused_fraction']-v['unused']/v['bound'])<1e-12
 assert limits['selected_output_bytes']['bound']==profile['limits']['staging_output_bytes'] and limits['raw_line_bytes']['bound']==f.RAW_LINE_BYTES and limits['copied_object_bytes']['bound']==f.OBJECT_VIEW_BYTES
 for limit_key,field in [('native_seconds','native_seconds'),('sampled_rss_bytes','peak_sampled_rss_bytes'),('sampled_processes','peak_sampled_processes'),('selected_output_bytes','peak_sampled_staging_bytes'),('raw_line_bytes','max_line_bytes'),('query_bytes','query_bytes'),('copied_object_bytes','copied_object_bytes'),('retained_staging_entries','staging_entries')]:
  assert limits[limit_key]['observed']==max(op.get(field,0) for op in resources['operations'][label].values())
preserved=read(r['preservation']['evidence']);assert r['preservation']['mismatches']==[] and r['preservation']['canonical_root_imports_unchanged']
for cp in r['checkpoints']:
 v=read(cp)
 if 'stdout' in v:v=json.loads(v['stdout'])
 assert v.get('items')==[] and v.get('remaining')==0
count=total=0
for rr2 in refs.values():
 path=Path(rr2['path']) if Path(rr2['path']).is_absolute() else ROOT/rr2['path']
 with path.open('rb') as stream:dg=hashlib.file_digest(stream,'sha256').hexdigest()
 assert dg==rr2['sha256'],rr2
 count+=1;total+=path.stat().st_size
allowed_temp={p['source']['sha256'],*[n['source']['sha256'] for n in negative]}
assert all(t['sha256'] in allowed_temp for t in temporal)
inspection=ref(save('projector-final-manager-inspection-round4.json',{'status':'passed_original009_three_criteria','task_revision':727,'result':rr,'positive_formal':r['positive_formal'],'actual_positive_publication':r['positive_publication'],'final_positive_reopen':r['final_positive_reopen'],'negative_results':r['negatives'],'restorations':restorations,'resources':r['resources'],'criteria':r['criteria'],'references':list(refs.values()),'reference_check':{'unique':count,'bytes':total,'mismatches':0},'historical_temporary_observations':{'path':temp,'observed_digests':sorted(allowed_temp),'interpretation':'Time-specific before/mutated/restored observations, not simultaneous current references. Both negative digests independently match preserved immutable snapshots; same working path and exact positive between/after assertions are recorded by the actual producer. Final path independently reopened at positive bytes.','final_sha256':ref(temp)['sha256']},'inspection_scope':'Complete final-stage producer source directly read before completion, exact immutable source diffs directly read, complete current scientific reviews and accepted positive payload inspected, actual returned rejection codes/causal semantics and all12 execution/run relationships reopened. Exact refs/preservation/resource arithmetic independently checked. Full structural semantic computations attributed to actual unchanged validator and genuine reviewer, not represented as repeated manager raw-export validation.','native_calls':0,'original012_013':'Still pending; original009 evidence is not manuscript/corpus/publication/knowledge completion.'}))
print(json.dumps({'inspection':inspection,'unique_refs':count,'bytes':total,'operations':operation_count}),flush=True)
