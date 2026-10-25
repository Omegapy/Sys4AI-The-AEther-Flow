"""Bounded manager byte/source/run inspection; no native invocation or verdict publication."""
from team import *
import time
started=time.monotonic(); allrefs={}; summaries={}
def refs(v):
 if isinstance(v,dict):
  if isinstance(v.get('path'),str) and isinstance(v.get('sha256'),str) and len(v['sha256'])==64:
   key=(v['path'],v['sha256']);allrefs[key]={'path':key[0],'sha256':key[1]}
  for x in v.values():refs(x)
 elif isinstance(v,list):
  for x in v:refs(x)
def load(r):
 assert ref(r['path'])==r
 return json.loads((ROOT/r['path']).read_bytes())
profile=ref('control_records/physics/native-profiles/pilot-calibrated-v1-r8.json');qualification=ref('Verification/aether-lean-typst-migration/'+TASK+'/work/G5-NATIVE/round8/boundary-qualification.json')
for letter in ['A','B']:
 aid='G5-PROJECTOR-'+letter;cr=artifact_ref(aid+'-R4-CANDIDATE');d=load(cr);refs(d);old=load(artifact_ref(aid+'-R3-CANDIDATE'));assert d['source']==old['source'];assert ref(d['source']['path'])==d['source']
 assert d['round']==4 and d['formal']['target']['sha256']=='33625c23ac176aa29ef86e3f11089d402c9c60a5b3f4c10e936d0b905d467b0d'
 if letter=='A':ex={k:v['execution'] for k,v in d['formal']['native_measurements'].items()};draft=d['draft_delivery'];pr=draft['accepted_draft_record'];pointer=draft['current_pointer'];pagecount=draft['page_count']
 else:ex={k:d['formal'][k] for k in ['compilation','candidate_export','trusted_lookup_export','fresh_replay']};draft=d['draft'];pr=draft['promoted_owner_result']['record'];pointer=draft['promoted_owner_result']['current_pointer'];pagecount=draft['page_count']
 observations={}
 for operation,r in ex.items():
  e=load(r);refs(e);assert e['profile']==profile and e['qualification']==qualification
  n=load(e['observation']);refs(n)
  assert n['status']=='passed' and n['exit_code']==0 and n['terminal_reaped'] and n['descendants_terminal'] and not n['descendant_inventory_unknown'] and not n['remaining_processes'] and not n['errors']
  observations[operation]={'execution':r,'run':e['observation'],'elapsed_seconds':n['elapsed_seconds'],'peak_sampled_rss_bytes':n['peak_sampled_rss_bytes'],'peak_sampled_staging_bytes':n['peak_sampled_staging_bytes'],'known_terminal':True,'stderr':n['stderr']}
 p=load(pointer);a=load(pr);refs(a);assert pagecount==3
 summaries[aid]={'candidate':cr,'source':d['source'],'source_equal_own_round3':True,'current_native_operations':observations,'accepted_research_draft':pr,'current_pointer':pointer,'page_count':pagecount,'scientific_boundary':'Both candidate records keep independent current scientific/nonvacuity review and final integrated positive/negatives/calibration pending.'}
bytes_checked=0
for r in allrefs.values():
 p=ROOT/r['path'];raw=p.read_bytes();assert hashlib.sha256(raw).hexdigest()==r['sha256'],r['path'];bytes_checked+=len(raw)
report={'status':'current_bytes_source_preservation_and_operational_records_passed','basis':'Manager completed both candidate JSON reads, closed initial output truncation through bounded complete field reads, and read both exact Lean sources and native Typst arguments. No scientific/comparative finding has been transmitted before current mapped first assessments.','candidates':summaries,'checked_references':list(allrefs.values()),'unique_reference_count':len(allrefs),'bytes_rehashed':bytes_checked,'elapsed_seconds':round(time.monotonic()-started,6),'native_calls':0,'validation_scope':'Direct candidate refs plus each current formal execution/run and accepted draft refs were byte-checked. This does not duplicate full pure consumer semantic traversal; actual supplied audit scripts/results and current mapped reviews remain under inspection. It does not accept science or original009.','independence_timing':ref(str((BASE/'projector-r4-director-read-timing-disposition.json').relative_to(ROOT))),'mapped_native_observation':ref(str((BASE/'projector-r4-mapped-native-roster.json').relative_to(ROOT)))}
p=save('projector-r4-candidate-byte-inspection.json',report);print(json.dumps({'inspection':ref(p),'refs':len(allrefs),'bytes':bytes_checked,'elapsed':report['elapsed_seconds']}),flush=True)
