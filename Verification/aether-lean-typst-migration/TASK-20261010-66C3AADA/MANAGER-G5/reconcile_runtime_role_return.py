"""Accept unchanged completed worker evidence after supported October15 resume."""
from team import *
assert state()['revision']==640
specs=[('RUNTIME','G5-RUNTIME',4,'374076ac7f764705ee3b24c291ff37c22caa31135c7bfe1da869df70c8ece8a1','result-leaf.json','G5-POLICY-RUNTIME','runtime-reader-r4',
 'Complete current result, check.py, source/owner checks and retained provenance read. Six delivered declarations, selected binaries/provenance, eight installed official sources,17fonts and10Python inputs match; actual current and captured2,043,753-byte provider admission passed at633. Previous fulltree/Git/version/executable compatibility checks remain explicitly attributed history. No new provisioning/native/product operation.'),
 ('ROLE-CUTOVER-PREP','G5-ROLE',3,'6bdd4e62e88b9d49b613f3161fb4921ac0072454c647629961559cf04601ebd9','result.json','G5-POLICY-ROLE-CUTOVER-PREP','role-reader-r3',
 'Complete result, seven-pair matrix, source/preservation/current admission and corrected inspection-literal failure read. All7 relevant pairs,7adopted/15untouchedfiles/23paths and15scientific-authority sections remain exact. Eleven-role catalog is current. Actual current633 provider admission is separate from retained role-adoption history; no role/index/package/native operation. The preserved sole-canonical phrase assertion was an inspection-literal defect, corrected against actual text without product changes.')]
for sid,aid,round_,sha,leaf,policy,tag,narrative in specs:
 w='Verification/aether-lean-typst-migration/'+TASK+'/work/'+aid+'/round'+str(round_)+'/'
 r=json.loads((ROOT/(w+'result.json')).read_bytes());assert ref(w+'result.json')['sha256']==sha
 refs={}
 def collect(v):
  if isinstance(v,dict):
   if isinstance(v.get('path'),str) and isinstance(v.get('sha256'),str):
    rr={'path':v['path'],'sha256':v['sha256']}
    assert rr['path'] not in refs or refs[rr['path']]==rr
    refs[rr['path']]=rr
   for x in v.values():collect(x)
  elif isinstance(v,list):
   for x in v:collect(x)
 collect(r)
 for name in (['result-leaf','source-checks','owner-checks','reads'] if aid=='G5-RUNTIME' else ['source-checks','current-admission','reads','seven-pair-assessment']):collect(json.loads((ROOT/(w+name+'.json')).read_bytes()))
 if aid=='G5-RUNTIME':
  src=json.loads((ROOT/(w+'source-checks.json')).read_bytes())
  for path,v in src['current_references'].items():refs[path]={'path':path,'sha256':v['sha256']}
 for path,rr in refs.items():assert ref(path)==rr,path
 assert not r.get('failures',[]) and not r['unresolved']
 s=state();st=s['orchestration']['subtasks'][sid];a=s['orchestration']['assignments'][aid]
 assert a['state']=='completed' and a['native_id']==r['native_id']
 assert [x['criterion'] for x in r['criteria']]==st['baseline']['criteria']
 baseline=r['baseline']['sha256'] if 'baseline' in r else r['context'][0]['sha256']
 assert st['digest']==baseline and st['round']==round_
 digest=collab(policy,'digest');save(tag+'-manager-digest.json',digest);assert digest['total']==digest['remaining']==0
 snapshot=collab(policy,'snapshot',dict(operation_id=tag.replace('-','_')+'_review',selected_ids=[]));save(tag+'-snapshot-receipt.json',snapshot)
 sp=str((BASE/'boards'/sid/'collaboration/snapshots'/(tag.replace('-','_')+'_review.json')).relative_to(ROOT))
 ir=ref(save(tag+'-inspection.json',dict(status='passed',result=ref(w+'result.json'),registered_leaf=ref(w+leaf),references=list(refs.values()),reference_count=len(refs),reference_bytes=sum((ROOT/x).stat().st_size for x in refs),criteria=r['criteria'],snapshot=ref(sp),direct_inspection=narrative,
 actual_terminal='Existing native terminal observation at'+('635' if aid=='G5-RUNTIME' else '636')+' preserved through explicit stop and same-manager resume; no worker wake or new work lease. Original result bytes unchanged.',limits=r['limitations'])))
 def record(kind,data):
  response=event(kind,data,evidence=['Exact returned owner result and original criteria directly inspected after resume; '+str(len(refs))+' references match.']);save(tag+'-'+str(state()['revision'])+'-receipt.json',response)
 art=aid+'-R'+str(round_)+'-RESULT';snap=aid+'-R'+str(round_)+'-SNAPSHOT';rid='G5-RESULT-'+aid[3:]+'-R'+str(round_)
 record('artifact.register',dict(artifact_id=art,assignment_id=aid,source_path=w+leaf))
 record('artifact.register',dict(artifact_id=snap,assignment_id='MANAGER-G5',source_path=sp))
 record('result.record',dict(result_id=rid,assignment_id=aid,baseline=baseline,round=round_,acceptance_id=None,artifact_ids=[art],changes=r['changes'],checks=[ir,*r['checks']],limitations=r['limitations']))
 record('subtask.verify',dict(subtask_id=sid,baseline=baseline,round=round_,result_id=rid,acceptance_id=None,artifacts=[art,snap],criteria=[dict(criterion=x['criterion'],evidence=x['disposition']) for x in r['criteria']],inspection=[ir]))
 assessment=collab(policy,'assess',dict(subtask=sid,assessments=[]));save(tag+'-manager-assessment.json',assessment);assert assessment['eligible'] and not assessment['pending']
 print(json.dumps({'subtask':sid,'revision':state()['revision'],'inspection':ir,'references':len(refs),'eligible':True}),flush=True)
