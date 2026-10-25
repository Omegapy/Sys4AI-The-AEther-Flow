from team import *
assert state()['revision']==584
reports=[]
for letter,expected in [('A','7cb221047d14e2901abbc3e10f5d0b0b10cba76d9dac7a11b6fdf8130bbc6ff3'),('B','5fbe4d077b1310b3127b8f888dad1744837d71f32e612c0e5bc5e89f6fc8eb4f')]:
 aid='G5-PROJECTOR-R'+letter;p=TASKDIR/'artifacts/orchestration/work'/aid/'review.json';r=ref(str(p.relative_to(ROOT)));assert r['sha256']==expected
 d=json.loads(p.read_text());assert d['outcome']=='passed' and (d['baseline']['sha256'] if isinstance(d['baseline'],dict) else d['baseline'])==state()['orchestration']['subtasks']['PROJECTOR']['digest'] and d['round']==3
 refs={}
 def walk(x):
  if isinstance(x,dict):
   if set(x)=={'path','sha256'} and isinstance(x['path'],str) and isinstance(x['sha256'],str):refs[(x['path'],x['sha256'])]=x
   else:
    for v in x.values():walk(v)
  elif isinstance(x,list):
   for v in x:walk(v)
 walk(d)
 total=0
 for q in refs.values():
  assert ref(q['path'])==q,q['path'];total+=(ROOT/q['path']).stat().st_size
 reports.append({'assignment':aid,'review':r,'direct_refs':len(refs),'bytes':total,'mismatches':0,'decision':'pass exact initial proposal only','inspection':'Manager directly read the exact candidate proof/exposition, independent first assessment, final review/narrative and current operational limits. Both statements and concrete models preserve the frozen hypotheses. Final negative executions, owner-issued calibrated profile with genuine qualification, affected current evidence and accepted result/correspondence remain implementation duties. Reviewer actual all-page observations and promoted draft receipts inspected; no manager native rerun or new visual review claimed.'})
ir=ref(save('projector-reviews-manager-inspection-round3.json',{'task_revision':584,'baseline':state()['orchestration']['subtasks']['PROJECTOR']['digest'],'round':3,'first_assessment_barrier':ref(str((BASE/'projector-round3-first-assessment-barrier.json').relative_to(ROOT))),'reports':reports,'root_support':'Root independently checked both final packets and direct refs; no further source finding. Root mathematical observations were held until both first assessments were preserved.','remaining':'Senior synthesis, separate implementation, actual restored-between negative variants, final owner-qualified calibrated context, current accepted formal/correspondence evidence. No original009 completion claimed.','preflight_correction':'Initial local inspection assertion assumed both review baseline fields were strings; RB carries an exact path/hash reference. Corrected normalization before any Task mutation; candidate/review bytes unchanged.','native_calls':0}))
for letter,report in zip('AB',reports):
 aid=report['assignment'];r=report['review'];ar='G5-PROJECTOR-R'+letter+'-R3-REVIEW'
 event('assignment.observe',{'assignment_id':aid,'receipt':{'tool':'collaboration.list_agents','result':{'agents':[{'agent_name':'/root/migration_manager_g5/projector_r'+letter.lower(),'agent_status':'completed'}]}},'changes':[r]},evidence=['Actual native completed observation; final review and all direct references reopened with exact hashes. All owned processes terminal and writes stopped.'])
 event('artifact.register',{'artifact_id':ar,'assignment_id':aid,'source_path':r['path']},evidence=[ir['path']+' sha256 '+ir['sha256']])
 event('review.record',{'review_id':'G5-REVIEW-PROJECTOR-'+letter+'-R3','assignment_id':aid,'candidate_id':'G5-CANDIDATE-PROJECTOR-'+letter+'-R3','baseline':state()['orchestration']['subtasks']['PROJECTOR']['digest'],'round':3,'outcome':'passed','findings':ar},evidence=['Exact mapped initial-proposal review passed, mandatory corrections absent; implementation and final qualification remain pending.',ir['path']+' sha256 '+ir['sha256']])
print(json.dumps({'revision':state()['revision'],'inspection':ir,'reports':reports,'task_bytes':(TASKDIR/'task.json').stat().st_size}),flush=True)
