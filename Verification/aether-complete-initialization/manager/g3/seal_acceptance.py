from task_ops import *
from datetime import datetime,timezone
base=Path('Verification/aether-complete-initialization');cov=json.loads((ROOT/base/'criterion-coverage.json').read_text());matrix=json.loads((ROOT/base/'readiness-matrix.json').read_text());audit=json.loads((ROOT/base/'final-preservation.json').read_text());assert audit['all_match'] and audit['checked_files']==845 and audit['prior_task']['artifact_count']==121 and audit['prior_task']['all_artifacts_match'];assert len(matrix['areas'])==18 and len(cov['requirements'])==33 and sum(len(x['criteria']) for x in cov['requirements'])==97
refs={}
def check(v):
 if isinstance(v,dict):
  if 'path' in v and 'sha256' in v and isinstance(v['path'],str) and isinstance(v['sha256'],str):
   actual=ref(v['path']);assert actual['sha256']==v['sha256'],v['path'];refs[v['path']]=actual
  for x in v.values():check(x)
 elif isinstance(v,list):
  for x in v:check(x)
check(cov);check(matrix)
for n in ['post-normalization/health.json','post-normalization/advanced-health.json','post-normalization/memory-health.json']:
 value=json.loads((ROOT/OUT/n).read_text());assert value.get('aggregate')=='ready' or value.get('ready') is True,(n,value.get('status'));refs[str(OUT/n)]=ref(OUT/n)
for n in ['browser-acceptance.json','owned-service-cleanup.json']:
 value=json.loads((ROOT/OUT/n).read_text());assert value['status']=='passed';refs[str(OUT/n)]=ref(OUT/n)
s=state();assert s['orchestration']['generation']==3 and all(st['verified'] for st in s['orchestration']['subtasks'].values())
value={'schema_version':1,'status':'accepted','observed_at':datetime.now(timezone.utc).isoformat(),'task_id':TASK,'execution_id':'EXEC-AETHER-COMPLETE-20261003','generation':3,'manager':ACTOR,'counts':{'requirements':33,'criteria':97,'phases':9,'steps':31,'audit_areas':18,'protected_files':845,'prior_task_artifacts':121,'current_verified_subtasks':7},'requirements':[{'requirement_id':r['requirement_id'],'status':'accepted','criteria':[{'criterion_id':c['criterion_id'],'status':'accepted_at_applicable_scope'} for c in r['criteria']]} for r in cov['requirements']],'terminal_preservation_gate':{'status':'passed','evidence':ref(base/'final-preservation.json'),'observed_after_final_implementation_and_assessment_evidence':True},'reopened_distinct_crosswalk_evidence':len(refs),'evidence':list(refs.values()),'sealed_deliverables':[ref(base/p) for p in ['RESULT.md','criterion-coverage.json','readiness-matrix.json','final-preservation.json']],'current_task_observation':{'revision':s['revision'],'status':s['status'],'stage':s['orchestration']['stage'],'meaning':'Ready for sole-manager execution.finish and complete; completion receipts are separate. This acceptance manifest does not impersonate a future state transition.'},'boundaries':['Source plan remains draft revision1 and exact original bytes; managed-plan mutation was not activated. TRD, Task, native goal and Git states remain separate.','Conditional new-PDF review is not triggered because every delivered PDF remains unchanged; current browser pixels are unobserved.','Archive memory diagnostics retain history; active operational health passes.','All required selected local outcomes are accepted; excluded depot publication, background execution, external publication and new physics remain outside scope.']}
save(OUT/'final-acceptance-manifest.json',value);print('Accepted33 requirements/97 criteria/18 areas; exact crosswalk references reopened',len(refs))
