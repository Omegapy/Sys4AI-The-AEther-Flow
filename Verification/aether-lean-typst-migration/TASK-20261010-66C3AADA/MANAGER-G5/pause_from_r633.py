"""Explicit human stop: terminal reconciliation and supported lifecycle only."""
from operate import *

assert state()['revision']==633
reason='Human explicitly requested: come to a graceful stop. No new dispatch or implementation.'
pending=[('G5-RUNTIME','runtime_revalidation','G5-RUNTIME/round4/result.json','374076ac7f764705ee3b24c291ff37c22caa31135c7bfe1da869df70c8ece8a1'),('G5-ROLE','role_revalidation','G5-ROLE/round3/result.json','6bdd4e62e88b9d49b613f3161fb4921ac0072454c647629961559cf04601ebd9')]
rows=[]
for aid,native,raw,expected in pending:
 r=ref('Verification/aether-lean-typst-migration/'+TASK+'/work/'+raw)
 assert r['sha256']==expected
 rows.append(dict(assignment=aid,native_id='/root/migration_manager_g5/'+native,result=r,state='completed',evidence='Actual collaboration.list_agents after stop relay returned completed. Final report says writes stopped, all shells terminal, no active native handles.',acceptance='Returned but not registered, recorded or criterion-verified.'))
terminal=ref(save('pause-r633-terminal-observation.json',dict(reason=reason,observations=rows,manager_shells='All prior manager execution sessions returned exit0 before stop; only this bounded lifecycle settlement remains.',no_native_release=True)))

def stop_event(kind,data):
 s=state()
 payload=dict(event=dict(event_id='G5-'+str(s['revision']+1),actor='/root/migration_manager_g5',execution_id='EXEC-LEAN-TYPST-20261010',generation=5,kind=kind,data=data),response=dict(work_completed=['Stop-only '+kind+'.'],verification_evidence=['Actual child terminal observations retained at '+terminal['path']+' SHA '+terminal['sha256']+'.'],user_response_summary='Graceful stop reconciliation in progress; no new implementation or criterion verification.',current_summary='Stopping full Lean/Typst migration at explicit human request; full original scope and returned pending results preserved.',next_step='Finish pause settlement, then wait for explicit continuation.',blockers=[],open_questions=[],relevant_files=[]))
 run=subprocess.run([PYTHON,str(ROOT/'.agents/skills/agent-task/scripts/task_state.py'),'--project-root',str(ROOT),'--format','json','orchestrate',TASK,'--expected-revision',str(s['revision'])],input=json.dumps(payload),capture_output=True,text=True)
 value=json.loads(run.stdout);save('pause-r633-'+kind.replace('.','-')+'-'+str(s['revision']+1)+'-receipt.json',value)
 if run.returncode:raise RuntimeError(run.stdout+run.stderr)
 print(json.dumps({'kind':kind,'revision':state()['revision'],'status':value['status']}),flush=True)

stop_event('stop.request',dict(action='pause',reason=reason))
for row in rows:
 stop_event('assignment.observe',dict(assignment_id=row['assignment'],receipt=dict(tool='collaboration.list_agents',result={'agents':[{'agent_name':row['native_id'],'agent_status':'completed'}]}),changes=[row['result']]))
stop_event('stop.finish',dict(reason='Both actual native workers completed with no handles or writes; pending results preserved without new verification.'))

# No plan task is in progress; preserve completed/blocked/planned task states.
sys.path.insert(0,str(BASE))
from track_progress import call, PLAN
before=call(['show',PLAN]);save('pause-r633-plan-before.json',before)
canonical=before['data']['canonical'];assert canonical['revision']==185 and canonical['status']=='in_progress'
assert not any(x['status']=='in_progress' for x in canonical['tasks'])
meta=before['plan']
receipt=call(['set-status',PLAN,'--expect-revision',str(meta['revision']),'--expect-sha256',meta['sha256'],'--status','paused','--reason',reason,'--confirmed']);save('pause-r633-plan-receipt.json',receipt)
after=call(['show',PLAN]);save('pause-r633-plan-after.json',after)
checked=call(['validate',PLAN]);save('pause-r633-plan-validation.json',checked)
assert after['data']['canonical']['status']=='paused'
print(json.dumps({'plan_revision':after['plan']['revision'],'plan_status':'paused','validation':after['plan']['validation_status']}),flush=True)

s=state();assert s['orchestration']['stage']=='stopped'
payload=dict(actor='/root/migration_manager_g5',execution_id='EXEC-LEAN-TYPST-20261010',generation=5,user_authorized=True,status_reason=reason,
 work_completed=['Settled both actual Runtime and Role worker completions; no active child/process/shell handle remains. Their returned final results remain pending manager acceptance.','Preserved the verified17-file finite capacity/reader repair619 and current Records611/Format627 verification. Paused the plan through its owner without changing original scope or criteria.'],
 verification_evidence=['Stop-only native observation '+terminal['path']+' SHA '+terminal['sha256']+'.','Supported stop.request, two actual terminal observations and stop.finish committed; no new result/criterion verification.','Plan'+str(after['plan']['revision'])+' paused and validated; no plan task was in_progress at stop, so existing completed/blocked/planned states were preserved.'],
 user_response_summary='Gracefully paused full migration. All writes and processes stopped; full original scope and pending returned results preserved.',
 current_summary='Paused full Lean/Typst migration: selected6M/7M reader repair installed/verified; current original units001-006 completed,007-011 affected gates retained blocked. Runtime4 and RolePrep3 returned results at633 await manager registration/verification. No new native qualification was released.',
 next_step='Wait for explicit continuation. Resume same MANAGER-G5 Task/execution and paused plan through current helpers. Inspect/register/verify unchanged returned Runtime4 and RolePrep3 results without needless worker wake. Then issue current installed-source Native qualification contract, followed by genuine affected Delivery/targets/full original009 team and remaining original scope.',
 blockers=[],open_questions=[],relevant_files=[])
path=save('pause-r633-task-payload.json',payload)
run=subprocess.run([PYTHON,str(ROOT/'.agents/skills/agent-task/scripts/task_state.py'),'--project-root',str(ROOT),'--format','json','pause',TASK,'--expected-revision',str(s['revision']),'--payload-file',str(ROOT/path)],capture_output=True,text=True)
value=json.loads(run.stdout);save('pause-r633-task-receipt.json',value)
if run.returncode:raise RuntimeError(run.stdout+run.stderr)
run=subprocess.run([PYTHON,str(ROOT/'.agents/skills/agent-task/scripts/task_state.py'),'--project-root',str(ROOT),'--format','json','validate',TASK],capture_output=True,text=True)
checked=json.loads(run.stdout);save('pause-r633-task-validation.json',checked)
if run.returncode:raise RuntimeError(run.stdout+run.stderr)
print(json.dumps({'task_revision':state()['revision'],'status':state()['status'],'stage':state()['orchestration']['stage'],'task_sha256':ref(str((TASKDIR/'task.json').relative_to(ROOT)))['sha256'],'plan_revision':after['plan']['revision'],'plan_sha256':after['plan']['sha256'],'pending_results':rows}),flush=True)
