"""Resume the same execution and original015 after explicit human continuation."""
from operate import *
from track_progress import CMD, PLAN, AUTH
from resume_from_r958 import run, keep
s=state();o=s['orchestration']
assert s['revision']==1512 and s['status']=='paused' and o['stage']=='stopped'
assert o['writer']=='/root/migration_manager_g5' and o['generation']==5 and o['execution_id']=='EXEC-LEAN-TYPST-20261010'
cpref=ref(BASE/'PAUSED-HANDOFF-r1512.json');assert cpref['sha256']=='d94ed841bf9769402aa63112c6c98a24b02ac0304ba43a78a429603f25f02e90'
cp=json.loads((ROOT/cpref['path']).read_bytes())
for k in ('task','plan'):assert ref(cp[k]['current']['path'])==cp[k]['current']
pre=ref(BASE/'resume-r1512-read-only-preflight.json');assert pre['sha256']=='7565c1a9f25c2329f842d359cfc678b60a315572055f0ca71f6726d195571834'
pv=json.loads((ROOT/pre['path']).read_bytes());assert pv['status']=='passed' and pv['mismatches']==[] and pv['native_equality'] and pv['effective_effort']=='xhigh'
reason='Human explicitly resumed full PLAN-20261010-626FC890 from PAUSED-HANDOFF-r1512.json. Retain same MANAGER-G5 execution/generation5, original team, actual gpt-6-astra/xhigh and all scope.'
response={'work_completed':['Reopened exact paused checkpoint, current Task1512/Plan470 and sole manager ownership; all103 direct checkpoint refs match.','Refreshed required guidance/manager pair/delegation and current exact native settings/parent links, valid role catalog and clear scoped awareness.'],
 'verification_evidence':[pre['path']+' SHA256 '+pre['sha256']],
 'user_response_summary':'Resume the same migration at the stopped projector senior R9 synthesis.',
 'current_summary':'Installed capacity8M/9M, reader R13, target R11, delivery R10 and distinct consumer R7 are verified. Both R9 candidates and mapped passes are registered. Same SEN stopped with reads1508 and partial work preserved; all33requirements/34units/ninepapers remain.',
 'next_step':'Resume same SEN with unchanged exact inputs and committed1508 reads, then current admission/start/interface checkpoints and NEW release; finish outstanding synthesis before genuine acceptance and separate implementation/review gates.',
 'blockers':[],'open_questions':[],'relevant_files':[]}
cmd=[PYTHON,'-B',str(ROOT/'.agents/skills/agent-task/scripts/task_state.py'),'--project-root',str(ROOT),'--format','json']
run('resume-r1512-retry1-execution-exec.json',cmd+['orchestrate',TASK,'--expected-revision','1512'],{'event':{'event_id':'G5-1513','actor':o['writer'],'execution_id':o['execution_id'],'generation':5,'kind':'execution.resume','data':{'settings':o['settings'],'reason':reason}},'response':response})
assert state()['revision']==1513;print(json.dumps({'operation':'execution.resume','revision':1513}),flush=True)
run('resume-r1512-retry1-task-exec.json',cmd+['record-response',TASK,'--expected-revision','1513'],dict(response,actor=o['writer'],execution_id=o['execution_id'],generation=5,status_after='open',status_reason=reason))
assert state()['revision']==1514;print(json.dumps({'operation':'Task open','revision':1514}),flush=True)
current=run('resume-r1512-retry1-plan-before.json',CMD+['show',PLAN]);m=current['plan'];before=current['data']['canonical']
assert m['revision']==470 and m['plan_status']=='paused' and m['sha256']==cp['plan']['current']['sha256']
run('resume-r1512-retry1-plan-exec.json',CMD+['set-status',PLAN,'--expect-revision',str(m['revision']),'--expect-sha256',m['sha256'],'--status','in_progress','--reason',reason,'--confirmed'])
current=run('resume-r1512-retry1-plan-after-status.json',CMD+['show',PLAN]);m=current['plan']
run('resume-r1512-retry1-unit-exec.json',CMD+['update-task',PLAN,'TASK-015','--expect-revision',str(m['revision']),'--expect-sha256',m['sha256'],'--input','-'],{'patch':{'status':'in_progress','pause_reason':None},'summary':'Resume original015 while affected projector/scientific dependencies are renewed; retain all completed evidence, individual obligations and full later scope.','authority_basis':AUTH})
run('resume-r1512-retry1-task-validation.json',cmd+['validate',TASK]);run('resume-r1512-retry1-plan-validation.json',CMD+['validate',PLAN])
s=state();p=json.loads((ROOT/cp['plan']['current']['path']).read_bytes())
assert s['revision']==1514 and s['status']=='open' and s['orchestration']['stage']=='active'
assert p['revision']==472 and p['status']=='in_progress' and len(p['requirements'])==33 and len(p['tasks'])==34
assert before['requirements']==p['requirements']
for old,new in zip(before['tasks'],p['tasks']):
 for k in ('task_id','title','action','requirement_ids','dependencies','design_basis','acceptance_criteria','verification_steps','target_artifacts','phase_id','parallel_group','risks'):assert old[k]==new[k],(old['task_id'],k)
out={'task':ref(TASKDIR/'task.json'),'task_revision':s['revision'],'task_status':s['status'],'stage':s['orchestration']['stage'],'writer':s['orchestration']['writer'],'generation':5,'plan':ref(cp['plan']['current']['path']),'plan_revision':p['revision'],'plan_status':p['status'],'unit015':next(t['status'] for t in p['tasks'] if t['task_id']=='TASK-015'),'preflight':pre,'workers':'Same SEN remains canonically completed round9 with actual stopped native receipt and partial work; assignment.resume and new admission/release remain pending.','root_session':'Rootd65307 return collection retained; no duplicate.','native_goal':'Root directly reports active; no G5 goal mutation.','next':'Commit same-SEN assignment.resume for exact unchanged inputs, then same-native followup, current admission/checkpoints and NEW substantive release; no repeated native qualification.'}
assert out['unit015']=='in_progress'
print(json.dumps({'outcome':keep('resume-r1512-retry1-outcome.json',out),**out}),flush=True)
