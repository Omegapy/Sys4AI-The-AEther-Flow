"""Resume the same execution and original015 after explicit human continuation."""
from operate import *
from track_progress import CMD, PLAN, AUTH
from resume_from_r958 import run, keep
s=state();o=s['orchestration']
assert s['revision']==1413 and s['status']=='paused' and o['stage']=='stopped'
assert o['writer']=='/root/migration_manager_g5' and o['generation']==5 and o['execution_id']=='EXEC-LEAN-TYPST-20261010'
cpref=ref(BASE/'PAUSED-HANDOFF-r1413.json');assert cpref['sha256']=='f8c9918d294922d6c691d4f0ac7aec203e2c7988f437fe4818cdc48e3264a742'
cp=json.loads((ROOT/cpref['path']).read_bytes())
for k in ('task','plan'):assert ref(cp[k]['current']['path'])==cp[k]['current']
pre=ref(BASE/'resume-r1413-read-only-preflight.json');assert pre['sha256']=='c9d2e8c730ca938aa734f725ce145921d504a8178d26da1e20fcfdf574ce8381'
pv=json.loads((ROOT/pre['path']).read_bytes());assert pv['status']=='passed' and pv['mismatches']==[] and pv['native_equality'] and pv['effective_effort']=='xhigh'
reason='Human explicitly resumed full PLAN-20261010-626FC890 from PAUSED-HANDOFF-r1413.json. Retain same MANAGER-G5 execution/generation5, original team, actual gpt-6-astra/xhigh and all scope.'
response={'work_completed':['Reopened exact paused checkpoint, current Task1413/Plan459 and sole manager ownership; all93 checkpoint refs and289 affected direct refs match.','Refreshed required guidance/manager pair/delegation and current exact native settings/parent links, valid role catalog and clear scoped awareness.'],
 'verification_evidence':[pre['path']+' SHA256 '+pre['sha256']],
 'user_response_summary':'Resume the same migration at partial independent Foundations target preparation.',
 'current_summary':'Foundations R3 proposal acceptance, both mapped passes,22-page draft and original successful COMPLETE exports are retained. Target owner stopped after21 donor sources/63 claim projections/45 of134 qualification projections; no target/native work or implementer. All33requirements/34units/ninepapers remain.',
 'next_step':'Resume SAME foundations_targets only with exact unchanged inputs, retain reads and partial findings, obtain fresh current admission/collaboration checkpoints and NEW release. Finish finite registry/usable first layer/staged dependencies, then distinct implementer and full remaining scope. No pause-only replay or all-pass prerequisite.',
 'blockers':[],'open_questions':[],'relevant_files':[]}
cmd=[PYTHON,'-B',str(ROOT/'.agents/skills/agent-task/scripts/task_state.py'),'--project-root',str(ROOT),'--format','json']
run('resume-r1413-execution-exec.json',cmd+['orchestrate',TASK,'--expected-revision','1413'],{'event':{'event_id':'G5-1414','actor':o['writer'],'execution_id':o['execution_id'],'generation':5,'kind':'execution.resume','data':{'settings':o['settings'],'reason':reason}},'response':response})
assert state()['revision']==1414;print(json.dumps({'operation':'execution.resume','revision':1414}),flush=True)
run('resume-r1413-task-exec.json',cmd+['record-response',TASK,'--expected-revision','1414'],dict(response,actor=o['writer'],execution_id=o['execution_id'],generation=5,status_after='open',status_reason=reason))
assert state()['revision']==1415;print(json.dumps({'operation':'Task open','revision':1415}),flush=True)
current=run('resume-r1413-plan-before.json',CMD+['show',PLAN]);m=current['plan'];before=current['data']['canonical']
assert m['revision']==459 and m['plan_status']=='paused' and m['sha256']==cp['plan']['current']['sha256']
run('resume-r1413-plan-exec.json',CMD+['set-status',PLAN,'--expect-revision',str(m['revision']),'--expect-sha256',m['sha256'],'--status','in_progress','--reason',reason,'--confirmed'])
current=run('resume-r1413-plan-after-status.json',CMD+['show',PLAN]);m=current['plan']
run('resume-r1413-unit-exec.json',CMD+['update-task',PLAN,'TASK-015','--expect-revision',str(m['revision']),'--expect-sha256',m['sha256'],'--input','-'],{'patch':{'status':'in_progress','pause_reason':None},'summary':'Resume original015 with current accepted Foundations R3 and exact partial independent-target work; preserve all individual obligations, genuine later operative/integrated gates and later full-plan scope.','authority_basis':AUTH})
run('resume-r1413-task-validation.json',cmd+['validate',TASK]);run('resume-r1413-plan-validation.json',CMD+['validate',PLAN])
s=state();p=json.loads((ROOT/cp['plan']['current']['path']).read_bytes())
assert s['revision']==1415 and s['status']=='open' and s['orchestration']['stage']=='active'
assert p['revision']==461 and p['status']=='in_progress' and len(p['requirements'])==33 and len(p['tasks'])==34
assert before['requirements']==p['requirements']
for old,new in zip(before['tasks'],p['tasks']):
 for k in ('task_id','title','action','requirement_ids','dependencies','design_basis','acceptance_criteria','verification_steps','target_artifacts','phase_id','parallel_group','risks'):assert old[k]==new[k],(old['task_id'],k)
out={'task':ref(TASKDIR/'task.json'),'task_revision':s['revision'],'task_status':s['status'],'stage':s['orchestration']['stage'],'writer':s['orchestration']['writer'],'generation':5,'plan':ref(cp['plan']['current']['path']),'plan_revision':p['revision'],'plan_status':p['status'],'unit015':next(t['status'] for t in p['tasks'] if t['task_id']=='TASK-015'),'preflight':pre,'workers':'Same independent target owner remains completed until its separate assignment.resume/current admission/new release. No replacement or proof/native replay.','root_session':'Root71515/61e41e collection retained; no duplicate.','native_goal':'Reported paused despite explicit human resume; separate from actual resumed Task/Plan. No goal mutation.','next':'Resume exact same target owner under unchanged-input current-role/runtime/capacity gates.'}
assert out['unit015']=='in_progress'
print(json.dumps({'outcome':keep('resume-r1413-outcome.json',out),**out}),flush=True)
