from team import *

def policy(sid, actors, independent=False):
 p={'version':1,'project':str(ROOT),'task':TASK,'execution':'EXEC-LEAN-TYPST-20261010','generation':5,'manager':'MANAGER-G5','participants':{'MANAGER-G5':{'namespace':str(BASE.relative_to(ROOT))+'/boards/'+sid+'/collaboration','subtask_id':None}},'subtasks':{sid:{'phase':'independent' if independent else 'component','audience':['MANAGER-G5',*actors],'independent_first_pass':independent,'reviewer_first_pass':independent,'exchange_stop':'Stop after the exact handoff or one answered material evidence question.'}},'bounds':{'record_bytes':65536,'output_bytes':32768,'page_items':20},'topology':'common-store-cooperative'}
 for a, f in actors.items():
  w=str((TASKDIR/'artifacts/orchestration/work'/a).relative_to(ROOT)) if f in ('solver','reviewer','senior') else 'Verification/aether-lean-typst-migration/'+TASK+'/work/'+a
  p['participants'][a]={'namespace':w+'/collaboration','subtask_id':sid}
 path=save('policy-'+sid+'.json',p);aid='G5-POLICY-'+sid
 event('artifact.register',{'artifact_id':aid,'assignment_id':'MANAGER-G5','source_path':path})
 return artifact_ref(aid)

