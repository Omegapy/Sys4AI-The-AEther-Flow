"""Current originating format owner verification; no source or native changes."""
from team import *

assert state()['revision']==622
w='Verification/aether-lean-typst-migration/'+TASK+'/work/G5-FORMAT/round5/'
r=json.loads((ROOT/(w+'result.json')).read_bytes())
assert ref(w+'result.json')['sha256']=='59eb3066778434b35926e635a41759f6259ad7b7dd6b21987600453e40a1ecdf'
assert ref(w+'result-leaf.json')['sha256']=='c9071ff843d97b109e96ded9314a3847dadb8a190a043c6406ff6a43f6410728'
refs={}
def collect(value):
 if isinstance(value,dict):
  if set(value)=={'path','sha256'}:refs[value['path']]=value
  else:
   for x in value.values():collect(x)
 elif isinstance(value,list):
  for x in value:collect(x)
for value in [r,*[json.loads((ROOT/(w+n+'.json')).read_bytes()) for n in ['result-leaf','source-checks','owner-checks','reads']]]:collect(value)
for raw,expected in refs.items():assert ref(raw)==expected,raw
assert not r['failures'] and not r['unresolved'] and r['product_files_written']==[]
assert [x['criterion'] for x in r['criteria']]==state()['orchestration']['subtasks']['FORMAT-POLICY']['baseline']['criteria']
digest=collab('G5-POLICY-FORMAT-POLICY','digest');save('format-reader-r5-manager-digest.json',digest)
assert digest['total']==digest['remaining']==0
snapshot=collab('G5-POLICY-FORMAT-POLICY','snapshot',dict(operation_id='format_reader_r5_review',selected_ids=[]));save('format-reader-r5-snapshot-receipt.json',snapshot)
sp=str((BASE/'boards/FORMAT-POLICY/collaboration/snapshots/format_reader_r5_review.json').relative_to(ROOT))
ir=ref(save('format-reader-r5-inspection.json',dict(status='passed',result=ref(w+'result.json'),leaf=ref(w+'result-leaf.json'),references=list(refs.values()),reference_count=len(refs),reference_bytes=sum((ROOT/x).stat().st_size for x in refs),criteria=r['criteria'],snapshot=ref(sp),
 direct_inspection='Complete current result and pure check.py/owner/source checks read. Five exact delivered files and protected root/writing bytes preserve previous accepted implementation. Genuine current and retained2,013,509-byte provider admission succeeds; map16/original9 and static collaboration health pass. No native/runtime or product operation occurred.',
 native_observation='Actual collaboration.list_agents returned same format_revalidation completed with exact result/leaf hashes, writes stopped and all shells terminal.',
 attribution='Original G3/G4/G5 source adoption/link/classification/role evidence retains historical attribution. Current capacity/reader successors are explicit; superseded live maintenance pins are not falsely rehashed as current.',limits=r['limits'])))
def record(kind,data):
 response=event(kind,data,evidence=['Exact originating format owner current source/admission evidence inspected; no native/product changes.']);save('format-reader-r5-'+str(state()['revision'])+'-receipt.json',response)
record('assignment.observe',dict(assignment_id='G5-FORMAT',receipt=dict(tool='collaboration.list_agents',result={'agents':[{'agent_name':r['native_id'],'agent_status':'completed'}]}),changes=[ref(w+'result-leaf.json')]))
record('artifact.register',dict(artifact_id='G5-FORMAT-R5-RESULT',assignment_id='G5-FORMAT',source_path=w+'result-leaf.json'))
record('artifact.register',dict(artifact_id='G5-FORMAT-R5-SNAPSHOT',assignment_id='MANAGER-G5',source_path=sp))
record('result.record',dict(result_id='G5-RESULT-FORMAT-R5',assignment_id='G5-FORMAT',baseline=r['baseline']['sha256'],round=5,acceptance_id=None,artifact_ids=['G5-FORMAT-R5-RESULT'],changes=r['changes'],checks=[ir,*r['checks']],limitations=r['limits']))
record('subtask.verify',dict(subtask_id='FORMAT-POLICY',baseline=r['baseline']['sha256'],round=5,result_id='G5-RESULT-FORMAT-R5',acceptance_id=None,artifacts=['G5-FORMAT-R5-RESULT','G5-FORMAT-R5-SNAPSHOT'],criteria=[dict(criterion=x['criterion'],evidence=x['disposition']) for x in r['criteria']],inspection=[ir]))
assessment=collab('G5-POLICY-FORMAT-POLICY','assess',dict(subtask='FORMAT-POLICY',assessments=[]));save('format-reader-r5-manager-assessment.json',assessment)
assert assessment['eligible'] and not assessment['pending']
print(json.dumps({'revision':state()['revision'],'bytes':(TASKDIR/'task.json').stat().st_size,'inspection':ir,'eligible':True}),flush=True)
