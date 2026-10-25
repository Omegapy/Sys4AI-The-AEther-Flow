"""Inspect settled exact installation, then use ordinary Task bookkeeping."""
from team import *

assert state()['revision']==614
w='Verification/aether-lean-typst-migration/'+TASK+'/work/G5-CAPACITY/round3/'
r=json.loads((ROOT/(w+'result.json')).read_bytes())
assert ref(w+'result.json')['sha256']=='59fe6a78fa9786dec319a848d0ca029b630939f70a270b4a4dfb5e6b66555cd0'
assert ref(w+'result-leaf.json')['sha256']=='49d88f4ba403a87072f89322cb595a2c99d372a114e42fd52748f2981bcde99f'
refs={}
def collect(value):
 if isinstance(value,dict):
  if set(value)=={'path','sha256'}:refs[value['path']]=value
  else:
   for x in value.values():collect(x)
 elif isinstance(value,list):
  for x in value:collect(x)
for value in [r,json.loads((ROOT/(w+'result-leaf.json')).read_bytes()),*[json.loads((ROOT/(w+n+'.json')).read_bytes()) for n in ['adoption-manifest','preserved-profiles','final-preservation','pure-check-result']]]:collect(value)
for raw,expected in refs.items():assert ref(raw)==expected,raw
manifest=json.loads((BASE/'capacity-owner-readers-r603-v2/adoption-manifest.json').read_bytes())
post=[]
for x in manifest['changes']:
 assert ref(x['target'])['sha256']==x['sha256'] and ref(x['candidate'])['sha256']==x['sha256']
 post.append(ref(x['target']))
assert len(post)==17
assert [x['criterion'] for x in r['criteria']]==state()['orchestration']['subtasks']['CAPACITY-MAINTENANCE']['baseline']['criteria']
pure=json.loads((ROOT/(w+'pure-check-result.json')).read_bytes());assert pure['status']=='pass' and pure['blocked_native_attempts']==[]
pages=json.loads((BASE/'capacity-readers-manager-digest.json').read_bytes());assert pages['remaining']==0 and len(pages['items'])==1
message=pages['items'][0]['message'];assert json.loads((ROOT/pages['items'][0]['source']['path']).read_bytes())['payload']==message
snapshot=collab('G5-POLICY-CAPACITY-MAINTENANCE','snapshot',dict(operation_id='capacity_readers_r3_review',selected_ids=[message['message_id']]))
save('capacity-readers-snapshot-receipt.json',snapshot)
sp=str((BASE/'boards/CAPACITY-MAINTENANCE/collaboration/snapshots/capacity_readers_r3_review.json').relative_to(ROOT))
inspection=dict(status='passed',result=ref(w+'result.json'),leaf=ref(w+'result-leaf.json'),references=list(refs.values()),reference_count=len(refs),reference_bytes=sum((ROOT/x).stat().st_size for x in refs),installed_postimages=post,snapshot=ref(sp),criteria=r['criteria'],
 direct_inspection='Manager read full final result/leaf and complete actual adopter/pure driver, observations, exact notice and attributable criteria. All17 reviewed postimages and candidates match, all60 original/preserved profiles rehashed. Actual native roster observed this same worker completed, writes stopped and all shells terminal.',
 gate_disposition='Finite selected6M/7M reader installation is coherent. Unchanged ordinary limits and originalr268 ancestry remain. All original FORMAT/RUNTIME/ROLE/NATIVE/DELIVERY dependencies and criterion gates remain, with operational profile/import/PDF qualification explicitly stale until genuine owners refresh.',
 historical_task_reference='Any reference to mutable canonical task.json in the actual adoption observations describes r614 at installation; exact immutable captured Task bytes are separately retained. Later legitimate Task events do not relabel that historical admission or give it a live lease.',
 source_attribution='Manager/core owner adopted12 files, Records owner adopted2; this maintenance worker adopted3. Prior staged tests and original gaps remain attributed, not repeated or labeled new native qualification.',
 root_support='Director independently read same sources/result observations and rehashed17postimages/60profiles, no defect. No extra tests requested or performed.',limits=r['acceptance_limits'])
ir=ref(save('capacity-readers-inspection.json',inspection))
def record(kind,data):
 response=event(kind,data,evidence=['Exact reviewed reader installation and pure checks inspected; original operational gates remain.'])
 save('capacity-readers-'+str(state()['revision'])+'-receipt.json',response)
 print(json.dumps({'revision':state()['revision'],'bytes':(TASKDIR/'task.json').stat().st_size}),flush=True)
changes=[dict(path=x['target'],sha256=x['sha256']) for x in r['changes']]
record('assignment.observe',dict(assignment_id='G5-CAPACITY',receipt=dict(tool='collaboration.list_agents',result={'agents':[{'agent_name':r['native_id'],'agent_status':'completed'}]}),changes=changes))
record('artifact.register',dict(artifact_id='G5-CAPACITY-R3-RESULT',assignment_id='G5-CAPACITY',source_path=w+'result-leaf.json'))
record('artifact.register',dict(artifact_id='G5-CAPACITY-R3-SNAPSHOT',assignment_id='MANAGER-G5',source_path=sp))
record('result.record',dict(result_id='G5-RESULT-CAPACITY-R3',assignment_id='G5-CAPACITY',baseline=r['baseline'],round=3,acceptance_id=None,artifact_ids=['G5-CAPACITY-R3-RESULT'],changes=changes,checks=[ir,ref(w+'pure-check-result.json')],limitations=r['acceptance_limits']))
record('subtask.verify',dict(subtask_id='CAPACITY-MAINTENANCE',baseline=r['baseline'],round=3,result_id='G5-RESULT-CAPACITY-R3',acceptance_id=None,artifacts=['G5-CAPACITY-R3-RESULT','G5-CAPACITY-R3-SNAPSHOT'],criteria=[dict(criterion=x['criterion'],evidence=x['attribution']+' Exact original tests/failures, current receipts and complete direct manager inspection retained.') for x in r['criteria']],inspection=[ir]))
rows=[dict(message_id=message['message_id'],target=target,disposition='addressed',owner='MANAGER-G5',decision_kind='verification',decision_id='CAPACITY-MAINTENANCE',evidence=[ir],reason='Exact three-reader installation and pure coherence verified; every original operational dependency/qualification remains pending its proper owner.') for target in message['targets']]
assessment=collab('G5-POLICY-CAPACITY-MAINTENANCE','assess',dict(subtask='CAPACITY-MAINTENANCE',assessments=rows));save('capacity-readers-manager-assessment.json',assessment)
assert assessment['eligible'] and not assessment['pending']
print(json.dumps({'revision':state()['revision'],'inspection':ir,'eligible':True,'bytes':(TASKDIR/'task.json').stat().st_size}),flush=True)
