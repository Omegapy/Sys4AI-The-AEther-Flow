from team import *
p='Verification/aether-lean-typst-migration/'+TASK+'/work/G5-PILOT-DELIVERY/partial-stage012-handoff.json'
h=json.loads((ROOT/p).read_bytes());assert ref(p)['sha256']=='d12a60ad237a26b28fd15ea917604233eaeb768f1339c92aae5ba18bb3faab31'
refs={}
def visit(x):
 if isinstance(x,dict):
  if set(x)=={'path','sha256'}:refs[x['path']]=x['sha256']
  else:
   for v in x.values():visit(v)
 elif isinstance(x,list):
  for v in x:visit(v)
visit(h)
for path,sha in refs.items():assert ref(path)['sha256']==sha,path
assert h['all_owned_processes_terminal'] and h['active_shell_handles']==[] and h['writes_stop_after_this_packet']
terminal=json.loads((ROOT/h['terminal']['path']).read_bytes())
checks=json.loads((ROOT/h['checks']['path']).read_bytes())
inspection=ref(save('pilot-stage012-terminal-inspection.json',dict(partial=ref(p),direct_references_checked=len(refs),mismatches=[],earlier_inspection=ref(str((BASE/'pilot-stage012-operational-inspection.json').relative_to(ROOT))),native_observation={'tool':'collaboration.list_agents','actual_status':'completed','native_id':h['native_id']},shell_terminal=terminal,checks=checks,root_footer_observation={'attribution':'Actual root native message following direct existing-PNG crop; manager did not perform this pixel analysis.','finding':'Complete note footer revision16October2026/copyright2026/name/AngryOwl legible; identical cropped footer RGB across all three pages.','region':[102,1214,836,1273],'rgb_sha256':'b466ca30f9d577c1dc1c6aa3d9b9bdbfddd584e897ee70fe0004a0db33f961ec','dark_pixels_each':1565,'whole_file_hashes_rechecked_by_root':True},disposition='Preserve actual passing native build, semantic source/correspondence and draft boundary. Particle defect holds promotion; no original012/013 completion. Ordinary shared-input owner successor required.')))
s=state();assert s['revision']==737
receipt={'tool':'collaboration.list_agents','result':{'agents':[{'agent_name':h['native_id'],'agent_status':'completed'}]}}
event('assignment.observe',dict(assignment_id='G5-PILOT-DELIVERY',receipt=receipt,changes=h['preservation']['changed_product_files']+[ref(p)]),evidence=['Actual native list_agents observed completed; all owned shells/native children terminal and writes stopped. Exact partial handoff and direct refs reopened; actual APA finding holds promotion.'])
event('artifact.register',dict(artifact_id='G5-PILOT-DELIVERY-PARTIAL012-R1',assignment_id='G5-PILOT-DELIVERY',source_path=p),evidence=['Immutable partial only; no result or verification claim.'])
print(json.dumps({'inspection':inspection,'revision':state()['revision']}))
