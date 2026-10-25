from team import *

def policy(sid, actors, independent=False):
 p={'version':1,'project':str(ROOT),'task':TASK,'execution':'EXEC-LEAN-TYPST-20261010','generation':4,'manager':'MANAGER-G4','participants':{'MANAGER-G4':{'namespace':str(BASE.relative_to(ROOT))+'/boards/'+sid+'/collaboration','subtask_id':None}},'subtasks':{sid:{'phase':'independent' if independent else 'component','audience':['MANAGER-G4',*actors],'independent_first_pass':independent,'reviewer_first_pass':independent,'exchange_stop':'Stop after the exact handoff or one answered material evidence question.'}},'bounds':{'record_bytes':65536,'output_bytes':32768,'page_items':20},'topology':'common-store-cooperative'}
 for a, f in actors.items():
  w=str((TASKDIR/'artifacts/orchestration/work'/a).relative_to(ROOT)) if f in ('solver','reviewer','senior') else 'Verification/aether-lean-typst-migration/'+TASK+'/work/'+a
  p['participants'][a]={'namespace':w+'/collaboration','subtask_id':sid}
 path=save('policy-'+sid+'.json',p);aid='G4-POLICY-'+sid
 event('artifact.register',{'artifact_id':aid,'assignment_id':'MANAGER-G4','source_path':path})
 return artifact_ref(aid)

if __name__=='__main__':
 sid='BASELINE';aid='G4-BASE';pr=policy(sid,{aid:'worker'})
 bl=copy.deepcopy(state()['orchestration']['subtasks'][sid]['baseline']);bl['objective']='Revalidate preserved migration inventory against current generation4 sources and authorized differences; no recapture.'
 bl['inputs']=[pr]+[r for r in bl['inputs'] if 'POLICY-' not in r['path']]+[ref('Verification/aether-lean-typst-migration/'+TASK+'/MANAGER-G3/retained-current-units.json'),ref('Verification/aether-lean-typst-migration/'+TASK+'/bootstrap-g4/role-adoption-journal.json')]
 bl['writes']=['Verification/aether-lean-typst-migration/'+TASK+'/work/'+aid]
 event('subtask.revise',{'subtask_id':sid,'baseline':bl,'reason':'Generation4 requires current producers and dependency verification; retain original inventory and every criterion.'})
 reserve(sid,aid,'WORKER','project-sub-agent','Deterministic retained-inventory integrity; no narrower scientific role needed.',instructions='Revalidate all three exact criteria using retained inventory, not recapture. Include expected current authorized edits from retained-current-units and root role/plan recovery, distinguishing originally protected files from authorized current changes. Preserve all prior evidence. Write result.json with exact two-key changes/checks refs, original criteria with concise evidence, read hashes, four collaboration checks and limitations. No product edits. Send role-read acknowledgement first and wait until manager records it before work.',available_slots=2)
