from team import *
s=state();assert s['revision']==794
snapshot_name='projector_senior_r5_manager'
digest=collab('G5-POLICY-PROJECTOR','digest',extra=('--items','20'));save('projector-senior-r5-manager-digest.json',digest)
assert digest['remaining']==0
rows=[];ids=[]
for item in digest['items']:
 m=item['message'];ids.append(m['message_id']);assert m['message_id']=='MANAGER-G5.projector_r4_timing_disposition'
 if not m['material']:continue
 for target in m['targets']:
  letter='A' if 'G5-PROJECTOR-A-R4-CANDIDATE' in target['path'] else 'B';assert 'G5-PROJECTOR-'+letter+'-R4-CANDIDATE' in target['path']
  rows.append({'message_id':m['message_id'],'target':target,'disposition':'addressed','owner':'MANAGER-G5','decision_kind':'review','decision_id':'G5-REVIEW-PROJECTOR-'+letter+'-R5','evidence':[ref(str((BASE/'projector-reviews-manager-inspection-round5.json').relative_to(ROOT))),ref(str((BASE/'projector-round5-first-assessment-barrier.json').relative_to(ROOT)))],'reason':'Historical Director early R4 view remains disclosed with actual no-scientific-relay disposition, never erased or relabeled. Genuine current mapped review preserves own first assessment and exact unchanged source; current manager/Director body reads followed complete set and both mapped continuations, findings held until both current firsts. Current senior still receives full timing/history. No new independent initial-pass claim; old unpublished participant receipt remains historical and is not declared successful.'})
assessment=collab('G5-POLICY-PROJECTOR','assess',{'subtask':'PROJECTOR','assessments':rows});p=save('projector-senior-r5-manager-assessment.json',assessment);assert assessment['eligible'] and not assessment['pending']
snapshot=collab('G5-POLICY-PROJECTOR','snapshot',{'operation_id':snapshot_name,'selected_ids':ids,'assessments':rows});q=save('projector-senior-r5-manager-snapshot-receipt.json',snapshot)
print(json.dumps({'assessment':ref(p),'snapshot_receipt':ref(q),'snapshot':ref(str((BASE/('boards/PROJECTOR/collaboration/snapshots/'+snapshot_name+'.json')).relative_to(ROOT))),'messages':len(ids),'targets':len(rows)}),flush=True)
