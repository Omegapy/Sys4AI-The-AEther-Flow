"""Continue only the uncommitted Task-open/Plan tail after actual execution resume."""
from operate import *
from track_progress import CMD,PLAN,AUTH
from resume_from_r958 import run,keep
s=state();assert s['revision']==1227 and s['status']=='paused' and s['orchestration']['stage']=='active'
cp=json.loads((BASE/'PAUSED-HANDOFF-r1226.json').read_bytes())
pre=ref(BASE/'resume-r1226-read-only-preflight.json')
prior=json.loads((BASE/'resume-r1226-task-exec.json').read_bytes());assert prior['returncode']==2 and json.loads(prior['stdout'])['mutated'] is False
reason=prior['payload']['status_reason']
cmd=[PYTHON,'-B',str(ROOT/'.agents/skills/agent-task/scripts/task_state.py'),'--project-root',str(ROOT),'--format','json']
run('resume-r1226-task-attempt02-exec.json',prior['argv'],prior['payload'])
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
