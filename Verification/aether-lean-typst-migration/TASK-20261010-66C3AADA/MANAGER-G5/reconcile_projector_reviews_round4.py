from team import *
s=state();assert s['revision']==704
inspection=ref(str((BASE/'projector-reviews-manager-inspection-round4.json').relative_to(ROOT)));assert inspection['sha256']=='d87bc43808fb5927fa934f091a1fdf91d5c5faab1addc4dc10e54f0b9d78395e'
r=json.loads((ROOT/inspection['path']).read_bytes());assert r['status']=='passed_current_review_handoffs'
receipt={'tool':'collaboration.list_agents','result':{'agents':[{'agent_name':'/root/migration_manager_g5','agent_status':'running'},{'agent_name':'/root/migration_manager_g5/projector_ra','agent_status':'completed'},{'agent_name':'/root/migration_manager_g5/projector_rb','agent_status':'completed'}]}}
save('projector-r4-reviewers-terminal-roster.json',{'receipt':receipt,'provenance':'Actual direct collaboration.list_agents after both final reviewer returns observed both exact mapped handles completed. Each reported all handles terminal and stopped writes; supported status normalization only, no absence inference.'})
for letter in 'AB':
 aid='G5-PROJECTOR-R'+letter;event('assignment.observe',{'assignment_id':aid,'receipt':receipt,'changes':[r['reviews'][aid]['review']]})
for letter in 'AB':
 aid='G5-PROJECTOR-R'+letter;art=aid+'-R4-REVIEW'
 event('artifact.register',{'artifact_id':art,'assignment_id':aid,'source_path':r['reviews'][aid]['review']['path']})
 event('review.record',{'review_id':'G5-REVIEW-PROJECTOR-'+letter+'-R4','assignment_id':aid,'candidate_id':'G5-CANDIDATE-PROJECTOR-'+letter+'-R4','baseline':state()['orchestration']['subtasks']['PROJECTOR']['digest'],'round':4,'outcome':'passed','findings':art},evidence=['Complete manager review inspection '+inspection['path']+' SHA256 '+inspection['sha256'],'Actual distinct current first assessments and qualified native draft handoffs; final integrated implementation/negative/calibration duties remain.'])
print(json.dumps({'revision':state()['revision'],'current_reviews':'both passed','original009':'not completed'}),flush=True)
