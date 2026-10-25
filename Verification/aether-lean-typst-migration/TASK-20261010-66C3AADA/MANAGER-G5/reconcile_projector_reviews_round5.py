from team import *
s=state();assert s['revision']==788
inspection=ref(str((BASE/'projector-reviews-manager-inspection-round5.json').relative_to(ROOT)));assert inspection['sha256']=='7b134bda8418f707a5bc387d01a17a8a2f629f81caebb85e1b277cedac0ee392'
r=json.loads((ROOT/inspection['path']).read_bytes());assert r['status']=='passed_current_review_handoffs'
receipt=json.loads((BASE/'projector-r5-reviewer-terminal-roster.json').read_bytes())['receipt']
for letter in 'AB':
 aid='G5-PROJECTOR-R'+letter;event('assignment.observe',{'assignment_id':aid,'receipt':receipt,'changes':[r['reviews'][aid]['review']]})
for letter in 'AB':
 aid='G5-PROJECTOR-R'+letter;art=aid+'-R5-REVIEW'
 event('artifact.register',{'artifact_id':art,'assignment_id':aid,'source_path':r['reviews'][aid]['review']['path']})
 event('review.record',{'review_id':'G5-REVIEW-PROJECTOR-'+letter+'-R5','assignment_id':aid,'candidate_id':'G5-CANDIDATE-PROJECTOR-'+letter+'-R5','baseline':state()['orchestration']['subtasks']['PROJECTOR']['digest'],'round':5,'outcome':'passed','findings':art},evidence=['Complete exact manager inspection '+inspection['path']+' SHA256 '+inspection['sha256'],'Actual current first-assessment barrier and genuine affected native review drafts; existing integrated campaign requires separate current senior/implementer applicability.'])
print(json.dumps({'revision':state()['revision'],'current_reviews':'both passed','original009':'pending current senior and separate implementation applicability'}),flush=True)
