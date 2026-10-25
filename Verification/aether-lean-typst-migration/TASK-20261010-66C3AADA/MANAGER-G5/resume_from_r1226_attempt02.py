"""Resume the exact paused generation through existing public Task and Plan owners."""
from operate import *
from track_progress import CMD,PLAN,AUTH
from resume_from_r958 import run,keep
s=state();o=s['orchestration'];assert s['revision']==1226 and s['status']=='paused' and o['stage']=='stopped'
assert o['writer']=='/root/migration_manager_g5' and o['generation']==5 and o['execution_id']=='EXEC-LEAN-TYPST-20261010'
cp=json.loads((BASE/'PAUSED-HANDOFF-r1226.json').read_bytes());assert ref(BASE/'PAUSED-HANDOFF-r1226.json')['sha256']=='782888e352c1f7e8ad301fac4e45ccf2a8d3de3865f71b3a120690016dc35d3a'
for key in ['task','plan']:assert ref(cp[key]['current']['path'])==cp[key]['current']
pre=ref(BASE/'resume-r1226-read-only-preflight.json');assert pre['sha256']=='fe514d45a4104d41537a4cb9ad0a75a5e89059e522964f82c7cdfa36d7a083f5'
pv=json.loads((ROOT/pre['path']).read_bytes());assert pv['status']=='passed' and not pv['mismatches'] and pv['native_equality']
reason='Human explicitly resumed implementing PLAN-20261010-626FC890 from PAUSED-HANDOFF-r1226.json. Resume same MANAGER-G5/execution/generation5 and inherited settings, preserving all original scope and evidence.'
response=dict(work_completed=['Reopened exact paused checkpoint, current manager authority/settings/role catalog and all92 runtime input references.'],verification_evidence=[pre['path']+' SHA256 '+pre['sha256']],user_response_summary='Resume the same complete migration from its exact paused checkpoint.',current_summary='R7 coverage/acquisition/extraction/preservation and installedR11 decimal2,000,000,000-byte ceiling remain preserved. RUNTIME R8 installed inputs are exact; required reads, admission, new releases, apply and four-import compatibility remain pending. All33requirements/34units/ninepapers and original six Foundations functions remain.',next_step='Resume SAME G5-RUNTIME R8 unchanged after actual execution/Task/Plan006 resume terminal, finish incomplete reads/current read commitment, fresh public admission/participant checkpoints and NEW preparation release. Separate exact apply and compatibility releases precede their operations; representative original-solver COMPLETE export and all later scope remain.',blockers=[],open_questions=[],relevant_files=[])
cmd=[PYTHON,'-B',str(ROOT/'.agents/skills/agent-task/scripts/task_state.py'),'--project-root',str(ROOT),'--format','json']
run('resume-r1226-execution-attempt02-exec.json',cmd+['orchestrate',TASK,'--expected-revision','1226'],dict(event=dict(event_id='G5-1227',actor=o['writer'],execution_id=o['execution_id'],generation=5,kind='execution.resume',data=dict(settings=o['settings'],reason=reason)),response=response))
assert state()['revision']==1227;print(json.dumps(dict(operation='execution.resume',task_revision=1227)),flush=True)
s=state();run('resume-r1226-task-exec.json',cmd+['record-response',TASK,'--expected-revision','1227'],dict(response,actor=o['writer'],execution_id=o['execution_id'],generation=5,status_after='open',status_reason=reason))
assert state()['revision']==1228;print(json.dumps(dict(operation='Task open',task_revision=1228)),flush=True)
current=run('resume-r1226-plan-before.json',CMD+['show',PLAN]);m=current['plan'];assert m['revision']==401 and m['plan_status']=='paused'
run('resume-r1226-plan-exec.json',CMD+['set-status',PLAN,'--expect-revision',str(m['revision']),'--expect-sha256',m['sha256'],'--status','in_progress','--reason',reason,'--confirmed'])
current=run('resume-r1226-plan-after-status.json',CMD+['show',PLAN]);m=current['plan']
run('resume-r1226-unit-exec.json',CMD+['update-task',PLAN,'TASK-006','--expect-revision',str(m['revision']),'--expect-sha256',m['sha256'],'--input','-'],dict(patch=dict(status='in_progress',pause_reason=None),summary='Resume original006 with actual R7 staging preserved and exact same-owner R8 installed inputs. Required reads/current checkpoints/new releases and actual apply/four-import compatibility remain; no completed runtime or scientific acceptance inferred.',authority_basis=AUTH))
run('resume-r1226-task-validation.json',cmd+['validate',TASK]);run('resume-r1226-plan-validation.json',CMD+['validate',PLAN])
s=state();p=json.loads((ROOT/cp['plan']['current']['path']).read_bytes());assert s['revision']==1228 and p['revision']==403 and len(p['requirements'])==33 and len(p['tasks'])==34
out=dict(task=ref(TASKDIR/'task.json'),task_revision=1228,task_status=s['status'],stage=s['orchestration']['stage'],writer=s['orchestration']['writer'],generation=5,plan=ref(cp['plan']['current']['path']),plan_revision=403,plan_status=p['status'],unit006=next(t['status'] for t in p['tasks'] if t['task_id']=='TASK-006'),preflight=pre,native_goal='Root reports actual active from explicit resume; no manager goal mutation.',curator='Root completed this return collection once; pending maintenance preserved with no duplicate collection.')
assert out['task_status']=='open' and out['stage']=='active' and out['plan_status']=='in_progress' and out['unit006']=='in_progress'
print(json.dumps(dict(outcome=keep('resume-r1226-outcome.json',out),**out)),flush=True)
