"""Resume the same execution and original015 after explicit human continuation."""
from operate import *
from track_progress import CMD, PLAN, AUTH
from resume_from_r958 import run, keep
s=state();o=s['orchestration']
assert s['revision']==1471 and s['status']=='paused' and o['stage']=='stopped'
assert o['writer']=='/root/migration_manager_g5' and o['generation']==5 and o['execution_id']=='EXEC-LEAN-TYPST-20261010'
cpref=ref(BASE/'PAUSED-HANDOFF-r1471.json');assert cpref['sha256']=='7c32da7d0e3aeabd213888e2e08f6e5ebc8f6dac56072b42b7753d8d9eba39d3'
cp=json.loads((ROOT/cpref['path']).read_bytes())
for k in ('task','plan'):assert ref(cp[k]['current']['path'])==cp[k]['current']
pre=ref(BASE/'resume-r1471-read-only-preflight.json');assert pre['sha256']=='6872a9672b9f44fa8b7e4d85a1b570403afb9092b54a4409f48da6f548e87b1e'
pv=json.loads((ROOT/pre['path']).read_bytes());assert pv['status']=='passed' and pv['mismatches']==[] and pv['native_equality'] and pv['effective_effort']=='xhigh'
reason='Human explicitly resumed full PLAN-20261010-626FC890 from PAUSED-HANDOFF-r1471.json. Retain same MANAGER-G5 execution/generation5, original team, actual gpt-6-astra/xhigh and all scope.'
response={'work_completed':['Reopened exact paused checkpoint, current Task1471/Plan466 and sole manager ownership; all60 direct checkpoint refs match.','Refreshed required guidance/manager pair/delegation and current exact native settings/parent links, valid role catalog and clear scoped awareness.'],
 'verification_evidence':[pre['path']+' SHA256 '+pre['sha256']],
 'user_response_summary':'Resume the same migration at the pending projector target R11 input handoff.',
 'current_summary':'Installed reader R13, delivery R10 and distinct consumer R7 are verified. Target R11 definition committed1468; inputs/wake remain missing. Prior scientific results and all33requirements/34units/ninepapers remain.',
 'next_step':'Reconcile same original projector_targets transport, then commit only missing R11 inputs before same-owner wake, current reads/admission/checkpoints and NEW release. Continue affected renewals and full scope; no completed-operation replay.',
 'blockers':[],'open_questions':[],'relevant_files':[]}
cmd=[PYTHON,'-B',str(ROOT/'.agents/skills/agent-task/scripts/task_state.py'),'--project-root',str(ROOT),'--format','json']
run('resume-r1471-execution-exec.json',cmd+['orchestrate',TASK,'--expected-revision','1471'],{'event':{'event_id':'G5-1472','actor':o['writer'],'execution_id':o['execution_id'],'generation':5,'kind':'execution.resume','data':{'settings':o['settings'],'reason':reason}},'response':response})
assert state()['revision']==1472;print(json.dumps({'operation':'execution.resume','revision':1472}),flush=True)
run('resume-r1471-task-exec.json',cmd+['record-response',TASK,'--expected-revision','1472'],dict(response,actor=o['writer'],execution_id=o['execution_id'],generation=5,status_after='open',status_reason=reason))
assert state()['revision']==1473;print(json.dumps({'operation':'Task open','revision':1473}),flush=True)
current=run('resume-r1471-plan-before.json',CMD+['show',PLAN]);m=current['plan'];before=current['data']['canonical']
assert m['revision']==466 and m['plan_status']=='paused' and m['sha256']==cp['plan']['current']['sha256']
run('resume-r1471-plan-exec.json',CMD+['set-status',PLAN,'--expect-revision',str(m['revision']),'--expect-sha256',m['sha256'],'--status','in_progress','--reason',reason,'--confirmed'])
current=run('resume-r1471-plan-after-status.json',CMD+['show',PLAN]);m=current['plan']
run('resume-r1471-unit-exec.json',CMD+['update-task',PLAN,'TASK-015','--expect-revision',str(m['revision']),'--expect-sha256',m['sha256'],'--input','-'],{'patch':{'status':'in_progress','pause_reason':None},'summary':'Resume original015 while affected projector/scientific dependencies are renewed; retain all completed evidence, individual obligations and full later scope.','authority_basis':AUTH})
run('resume-r1471-task-validation.json',cmd+['validate',TASK]);run('resume-r1471-plan-validation.json',CMD+['validate',PLAN])
s=state();p=json.loads((ROOT/cp['plan']['current']['path']).read_bytes())
assert s['revision']==1473 and s['status']=='open' and s['orchestration']['stage']=='active'
assert p['revision']==468 and p['status']=='in_progress' and len(p['requirements'])==33 and len(p['tasks'])==34
assert before['requirements']==p['requirements']
for old,new in zip(before['tasks'],p['tasks']):
 for k in ('task_id','title','action','requirement_ids','dependencies','design_basis','acceptance_criteria','verification_steps','target_artifacts','phase_id','parallel_group','risks'):assert old[k]==new[k],(old['task_id'],k)
out={'task':ref(TASKDIR/'task.json'),'task_revision':s['revision'],'task_status':s['status'],'stage':s['orchestration']['stage'],'writer':s['orchestration']['writer'],'generation':5,'plan':ref(cp['plan']['current']['path']),'plan_revision':p['revision'],'plan_status':p['status'],'unit015':next(t['status'] for t in p['tasks'] if t['task_id']=='TASK-015'),'preflight':pre,'workers':'Original target assignment remains canonically completed round10; R11 definition is committed, inputs and wake absent. Prior interrupted pending_init is not fresh completion; reconcile transport before missing-only handoff.','root_session':'Root41317f return collection retained; no duplicate.','native_goal':'Root directly reports active; no G5 goal mutation.','next':'Commit only missing R11 inputs after same-target transport and current role/settings/capacity reconciliation; then same native followup and current admission.'}
assert out['unit015']=='in_progress'
print(json.dumps({'outcome':keep('resume-r1471-outcome.json',out),**out}),flush=True)
