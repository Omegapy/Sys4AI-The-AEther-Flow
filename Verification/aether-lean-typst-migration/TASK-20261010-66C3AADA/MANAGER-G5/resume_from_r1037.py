"""Resume the same paused manager and plan through existing public owners."""
from operate import *
from track_progress import CMD, PLAN, AUTH
from resume_from_r958 import run, keep

s=state();assert s['revision']==1037 and s['status']=='paused' and s['orchestration']['stage']=='stopped'
assert s['orchestration']['writer']=='/root/migration_manager_g5' and s['orchestration']['generation']==5
assert s['orchestration']['assignments']['MANAGER-G5']['native_id']=='/root/migration_manager_g5'
cp=json.loads((BASE/'PAUSED-HANDOFF-r1037.json').read_bytes())
assert ref(BASE/'PAUSED-HANDOFF-r1037.json')['sha256']=='8d31dbf7878cbf560895844167c32516d9d8c70d57f796ed095e9a5828fb6004'
for n in ['task','plan']:assert ref(cp[n]['current']['path'])==cp[n]['current']
pre=ref(BASE/'resume-r1037-read-only-preflight.json');assert pre['sha256']=='d4f334571212ae669cd44cf40afe75bea77a5e63f4d650ac8be63ccf6a53c34e'
pv=json.loads((ROOT/pre['path']).read_bytes())
for r in pv['references']:assert ref(r['path'])==r
catalog=json.loads(json.loads((BASE/'resume-r1037-catalog-read.json').read_bytes())['stdout']);assert not catalog['invalid_roles'] and catalog['index_status']=='current'
role=next(x for x in catalog['valid_roles'] if x['name']=='task-manager')
for k in ['agents_sha256','role_sha256']:assert role[k]==s['orchestration']['assignments']['MANAGER-G5']['role'][k]
assert not [a for a in s['orchestration']['assignments'].values() if a['function']!='manager' and a['state'] not in ['completed','stopped','failed','revoked']]
reason='The human explicitly resumed full PLAN-20261010-626FC890 on 2026-10-22 from exact PAUSED-HANDOFF-r1037. Retain the same manager/execution/generation 5 and inherited settings.'
response={'work_completed':['Reopened exact paused Task/Plan/checkpoint, current manager authority and settings, role catalog and 156 exact current/preserved reference bindings.'],
'verification_evidence':[pre['path']+' SHA256 '+pre['sha256']],
'user_response_summary':'Resume the same full migration execution after explicit user continuation.',
'current_summary':'Fourteen original units retain completed evidence. Foundations has two stopped partial candidates, real native successes/failures and an unresolved prepared Mathlib dependency route. All 33 requirements, 34 units, nine papers and original logical teams remain in scope.',
'next_step':'Assess the narrowest supported existing runtime/formal owner route while preserving sealed partial candidates. Re-admit unchanged workers only with current assignment resume, checkpoints and a new release; actual changed inputs require stopped-team material rebinding.',
'blockers':[],'open_questions':[],'relevant_files':[]}
taskcmd=[PYTHON,'-B',str(ROOT/'.agents/skills/agent-task/scripts/task_state.py'),'--project-root',str(ROOT),'--format','json']
run('resume-r1037-execution-exec.json',taskcmd+['orchestrate',TASK,'--expected-revision','1037'],{'event':{'event_id':'G5-1038','actor':'/root/migration_manager_g5','execution_id':s['orchestration']['execution_id'],'generation':5,'kind':'execution.resume','data':{'settings':s['orchestration']['settings'],'reason':reason}},'response':response})
assert state()['revision']==1038
print(json.dumps({'operation':'execution.resume','task_revision':1038}),flush=True)
s=state();run('resume-r1037-task-exec.json',taskcmd+['record-response',TASK,'--expected-revision',str(s['revision'])],{**response,'actor':'/root/migration_manager_g5','execution_id':s['orchestration']['execution_id'],'generation':5,'status_after':'open','status_reason':reason})
assert state()['revision']==1039
print(json.dumps({'operation':'Task open','task_revision':1039}),flush=True)
current=run('resume-r1037-plan-before.json',CMD+['show',PLAN]);m=current['plan'];assert m['revision']==311 and m['plan_status']=='paused'
run('resume-r1037-plan-exec.json',CMD+['set-status',PLAN,'--expect-revision',str(m['revision']),'--expect-sha256',m['sha256'],'--status','in_progress','--reason',reason,'--confirmed'])
current=run('resume-r1037-plan-after-status.json',CMD+['show',PLAN]);m=current['plan']
run('resume-r1037-unit-exec.json',CMD+['update-task',PLAN,'TASK-015','--expect-revision',str(m['revision']),'--expect-sha256',m['sha256'],'--input','-'],{'patch':{'status':'in_progress','pause_reason':None},'summary':'Resume original Foundations scope with exact partial-stop evidence. Runtime readiness remains unresolved; no current candidate, mathematical acceptance or completed native draft is inferred. Same six logical functions and all original criteria remain.','authority_basis':AUTH})
run('resume-r1037-task-validation.json',taskcmd+['validate',TASK]);run('resume-r1037-plan-validation.json',CMD+['validate',PLAN])
s=state();p=json.loads((ROOT/cp['plan']['current']['path']).read_bytes())
assert s['revision']==1039 and p['revision']==313 and len(p['requirements'])==33 and len(p['tasks'])==34
outcome={'task':ref(TASKDIR/'task.json'),'task_revision':s['revision'],'task_status':s['status'],'execution_stage':s['orchestration']['stage'],'writer':s['orchestration']['writer'],'generation':5,'plan':ref(cp['plan']['current']['path']),'plan_revision':p['revision'],'plan_status':p['status'],'unit015':next(x['status'] for x in p['tasks'] if x['task_id']=='TASK-015'),'preflight':pre,'worker_dispatches':0,'native_goal':'Root reports already active; no competing goal mutation.','curator':'Root completed the one October22 return-session collection; no duplicate collection.'}
print(json.dumps({'outcome':keep('resume-r1037-outcome.json',outcome),**outcome}),flush=True)
