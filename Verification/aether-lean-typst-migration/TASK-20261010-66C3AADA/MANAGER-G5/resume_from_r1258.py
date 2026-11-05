"""Resume the exact paused generation through existing public Task/Plan owners."""
from operate import *
from track_progress import CMD,PLAN,AUTH
from resume_from_r958 import run,keep
s=state();o=s['orchestration'];assert s['revision']==1258 and s['status']=='paused' and o['stage']=='stopped'
assert o['writer']=='/root/migration_manager_g5' and o['generation']==5 and o['execution_id']=='EXEC-LEAN-TYPST-20261010'
cp=json.loads((BASE/'PAUSED-HANDOFF-r1258.json').read_bytes());assert ref(BASE/'PAUSED-HANDOFF-r1258.json')['sha256']=='2e800ae0cc6d17e31352104f81be752053693be6c4de7e6631f9bef87d62af0e'
for key in ['task','plan']:assert ref(cp[key]['current']['path'])==cp[key]['current']
pre=ref(BASE/'resume-r1258-read-only-preflight.json');assert pre['sha256']=='d422ca3b85d722b197daf58bcf6d14e361bcdc87f2a76c996b79c1031810ff41'
pv=json.loads((ROOT/pre['path']).read_bytes());assert pv['status']=='passed' and not pv['mismatches'] and pv['native_equality'] and pv['effective_effort']=='xhigh'
reason='Human explicitly resumed implementation from PAUSED-HANDOFF-r1258.json and selected xhigh throughout with the same manager/team. Resume same MANAGER-G5/execution/generation5 and actual inherited settings; full original scope and evidence remain.'
response=dict(work_completed=['Reopened exact paused checkpoint/current authority, full manager role/delegation and all50 handoff references; actual root/manager gpt-6-astra/xhigh verified.','Recorded separately authorized completed Git publication d16e49c as read-only current provenance; checkpoint bytes unchanged, no further Git mutation.'],verification_evidence=[pre['path']+' SHA256 '+pre['sha256']],user_response_summary='Resume the same complete migration from the preserved R9 verification boundary.',current_summary='Verified runtimeR8/NativeR12/publicationR7 and returned PDFR9 remain preserved. R9 final manager inspection/registration/verification is pending; independent consumer and all later scientific/33requirements/34units/ninepapers/sixFoundations functions remain.',next_step='Finish only pending R9 final manager inspection with producer1254 retained provenance/current manager authority; omit already committed stop and bind actual collaboration.notice.message_id. Then missing registration/verification/dispositions and same distinct consumerR6 current material/admission/new-release route. No completed native replay for pause bookkeeping.',blockers=[],open_questions=[],relevant_files=[])
cmd=[PYTHON,'-B',str(ROOT/'.agents/skills/agent-task/scripts/task_state.py'),'--project-root',str(ROOT),'--format','json']
run('resume-r1258-execution-exec.json',cmd+['orchestrate',TASK,'--expected-revision','1258'],dict(event=dict(event_id='G5-1259',actor=o['writer'],execution_id=o['execution_id'],generation=5,kind='execution.resume',data=dict(settings=o['settings'],reason=reason)),response=response))
assert state()['revision']==1259;print(json.dumps(dict(operation='execution.resume',task_revision=1259)),flush=True)
run('resume-r1258-task-exec.json',cmd+['record-response',TASK,'--expected-revision','1259'],dict(response,actor=o['writer'],execution_id=o['execution_id'],generation=5,status_after='open',status_reason=reason))
assert state()['revision']==1260;print(json.dumps(dict(operation='Task open',task_revision=1260)),flush=True)
current=run('resume-r1258-plan-before.json',CMD+['show',PLAN]);m=current['plan'];assert m['revision']==425 and m['plan_status']=='paused'
before=current['data']['canonical']
run('resume-r1258-plan-exec.json',CMD+['set-status',PLAN,'--expect-revision',str(m['revision']),'--expect-sha256',m['sha256'],'--status','in_progress','--reason',reason,'--confirmed'])
current=run('resume-r1258-plan-after-status.json',CMD+['show',PLAN]);m=current['plan']
run('resume-r1258-unit-exec.json',CMD+['update-task',PLAN,'TASK-011','--expect-revision',str(m['revision']),'--expect-sha256',m['sha256'],'--input','-'],dict(patch=dict(status='in_progress',pause_reason=None),summary='Resume original011. Completed and stopped deliveryR9 evidence is preserved; only pending manager verification then actual distinct consumer remain. No native replay or scientific acceptance inferred.',authority_basis=AUTH))
run('resume-r1258-task-validation.json',cmd+['validate',TASK]);run('resume-r1258-plan-validation.json',CMD+['validate',PLAN])
s=state();p=json.loads((ROOT/cp['plan']['current']['path']).read_bytes());assert s['revision']==1260 and p['revision']==427 and len(p['requirements'])==33 and len(p['tasks'])==34
assert before['requirements']==p['requirements']
for old,new in zip(before['tasks'],p['tasks']):
 for key in ['task_id','title','description','requirements','depends_on','acceptance_criteria','verification_steps','target_artifacts']:assert old.get(key)==new.get(key),(old['task_id'],key)
out=dict(task=ref(TASKDIR/'task.json'),task_revision=1260,task_status=s['status'],stage=s['orchestration']['stage'],writer=s['orchestration']['writer'],generation=5,plan=ref(cp['plan']['current']['path']),plan_revision=427,plan_status=p['status'],unit011=next(t['status'] for t in p['tasks'] if t['task_id']=='TASK-011'),preflight=pre,native_goal='Root reports active/unbounded from explicit resume; no manager goal mutation.',curator='Root already completed return collection7601/57eb01; pending maintenance preserved, no duplicate collection.',workers='No worker resumed or woken. Same delivery owner remains completed pending manager evidence inspection; same consumer later only after genuine prerequisite verification.')
assert out['task_status']=='open' and out['stage']=='active' and out['plan_status']=='in_progress' and out['unit011']=='in_progress'
print(json.dumps(dict(outcome=keep('resume-r1258-outcome.json',out),**out)),flush=True)
