"""Current original010 source applicability, without rendering acceptance."""
from team import *
assert state()['revision']==659
w='Verification/aether-lean-typst-migration/'+TASK+'/work/G5-PUBLICATION-INPUTS/round2/'
r=json.loads((ROOT/(w+'result.json')).read_bytes());assert ref(w+'result.json')['sha256']=='29e066f0777641d5f7aeddef96c251ae2fcfc4021ecf3873c16fd305e592ba3d'
refs={}
def collect(v):
 if isinstance(v,dict):
  if isinstance(v.get('path'),str) and isinstance(v.get('sha256'),str):
   rr={'path':v['path'],'sha256':v['sha256']};assert rr['path'] not in refs or refs[rr['path']]==rr;refs[rr['path']]=rr
  for x in v.values():collect(x)
 elif isinstance(v,list):
  for x in v:collect(x)
for name in ['result','result-leaf','source-checks','owner-checks','reads','receipt-attempt-failure']:collect(json.loads((ROOT/(w+name+'.json')).read_bytes()))
for path,rr in refs.items():assert ref(path)==rr,path
assert [c['criterion'] for c in r['criteria']]==state()['orchestration']['subtasks']['PUBLICATION-INPUTS']['baseline']['criteria']
assert not r['source_drift'] and not r['unresolved_source_ambiguities'] and not r['product_files_written']
d=collab('G5-POLICY-PUBLICATION-INPUTS','digest');save('publication-inputs-r2-manager-digest.json',d);assert d['remaining']==0 and len(d['items'])==1
for x in d['items']:
 assert ref(x['source']['path'])==x['source'];assert json.loads((ROOT/x['source']['path']).read_bytes())['payload']==x['message']
snap=collab('G5-POLICY-PUBLICATION-INPUTS','snapshot',dict(operation_id='publication_inputs_review_r2',selected_ids=[x['message']['message_id'] for x in d['items']]));save('publication-inputs-r2-snapshot-receipt.json',snap)
sp=str((BASE/'boards/PUBLICATION-INPUTS/collaboration/snapshots/publication_inputs_review_r2.json').relative_to(ROOT))
ir=ref(save('publication-inputs-r2-inspection.json',dict(status='passed',result=ref(w+'result.json'),leaf=ref(w+'result-leaf.json'),references=list(refs.values()),reference_count=len(refs),reference_bytes=sum((ROOT/p).stat().st_size for p in refs),criteria=r['criteria'],snapshot=ref(sp),
 inspection='Complete result/check.py/source and provider observations read. All5 shared files/22 originals and72 worker refs remain exact; all16keys/73authors and preserved dates/notes/diacritics/prefix/corporate author/eids/source fields match. Embedded5028-byte bibliography equals authoritative shared bytes. Actual current659 admission and exact2,098,979-byte snapshot read passed. Original source/API/font/notation/figure evidence remains attributed unchanged history; no native/parser/APA/PDF metadata/page success is claimed.',
 receipt_failure='Actual acknowledgement command exited2 after checks saved. Exact CLI diagnostic was not retained; recipient-only explanation is source-inspected from unchanged collaboration_read. No retry or source/helper change. Full reading checkpoints and existing manager acknowledgement remain valid.',
 native='Actual collaboration.list_agents confirmed same publication_inputs completed, all shells terminal/writes stopped.',limits=r['limits'])))
def record(kind,data):
 rr=event(kind,data,evidence=['Current exact source applicability directly inspected with '+str(len(refs))+' matching refs; original3 criteria and deferred rendering boundaries preserved.']);save('publication-inputs-r2-'+str(state()['revision'])+'-receipt.json',rr)
record('assignment.observe',dict(assignment_id='G5-PUBLICATION-INPUTS',receipt=dict(tool='collaboration.list_agents',result={'agents':[{'agent_name':r['native_id'],'agent_status':'completed'}]}),changes=[ref(w+'result-leaf.json')]))
record('artifact.register',dict(artifact_id='G5-PUBLICATION-INPUTS-R2-RESULT',assignment_id='G5-PUBLICATION-INPUTS',source_path=w+'result-leaf.json'))
record('artifact.register',dict(artifact_id='G5-PUBLICATION-INPUTS-R2-SNAPSHOT',assignment_id='MANAGER-G5',source_path=sp))
record('result.record',dict(result_id='G5-RESULT-PUBLICATION-INPUTS-R2',assignment_id='G5-PUBLICATION-INPUTS',baseline=r['context'][0]['sha256'],round=2,acceptance_id=None,artifact_ids=['G5-PUBLICATION-INPUTS-R2-RESULT'],changes=r['changes'],checks=[ir,*r['checks']],limitations=r['limits']))
record('subtask.verify',dict(subtask_id='PUBLICATION-INPUTS',baseline=r['context'][0]['sha256'],round=2,result_id='G5-RESULT-PUBLICATION-INPUTS-R2',acceptance_id=None,artifacts=['G5-PUBLICATION-INPUTS-R2-RESULT','G5-PUBLICATION-INPUTS-R2-SNAPSHOT'],criteria=[dict(criterion=c['criterion'],evidence=c['disposition']) for c in r['criteria']],inspection=[ir]))
rows=[dict(message_id=x['message']['message_id'],target=t,disposition='addressed',owner='MANAGER-G5',decision_kind='verification',decision_id='PUBLICATION-INPUTS',evidence=[ir],reason='Original source-preservation notice remains supported by current exact unchanged source evidence; rendering and real pilot gates remain separate.') for x in d['items'] for t in x['message']['targets'] or [None]]
a=collab('G5-POLICY-PUBLICATION-INPUTS','assess',dict(subtask='PUBLICATION-INPUTS',assessments=rows));save('publication-inputs-r2-manager-assessment.json',a);assert a['eligible'] and not a['pending']
print(json.dumps({'revision':state()['revision'],'inspection':ir,'references':len(refs),'eligible':True}),flush=True)
