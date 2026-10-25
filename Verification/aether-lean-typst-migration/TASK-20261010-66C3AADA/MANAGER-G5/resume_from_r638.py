"""Supported same-owner resume after the explicit 2026-10-15 human continuation."""
from operate import *
from track_progress import call,PLAN
s=state();assert s['revision']==638 and s['status']=='paused' and s['orchestration']['stage']=='stopped'
assert ref(str((BASE/'PAUSED-HANDOFF-r638.json').relative_to(ROOT)))['sha256']=='17a5fd990637a3f51d5f948e54d170bce1020932bbab748c9ab4fabfc5820029'
checkpoint=json.loads((BASE/'PAUSED-HANDOFF-r638.json').read_text())
refs={}
def visit(v):
 if isinstance(v,dict):
  if set(v)=={'path','sha256'}:refs[v['path']]=v['sha256']
  for x in v.values():visit(x)
 elif isinstance(v,list):
  for x in v:visit(x)
visit(checkpoint)
for path,sha in refs.items():assert ref(path)['sha256']==sha,path
for item in s['orchestration']['assignments']['MANAGER-G5']['context']:assert ref(item['path'])==item
reason='Human explicitly resumed full PLAN-20261010-626FC890 on 2026-10-15; same MANAGER-G5, generation5 and inherited settings. Root completed the single return-session Curator checkpoint; no duplicate collection.'
r=event('execution.resume',{'settings':s['orchestration']['settings'],'reason':reason},evidence=['Reopened immutable r638 checkpoint and all37 direct references without drift; actual manager identity unchanged.'])
save('resume-r638-execution-receipt.json',r)
s=state()
p=dict(actor='/root/migration_manager_g5',execution_id='EXEC-LEAN-TYPST-20261010',generation=5,status_after='open',status_reason=reason,
work_completed=['Resumed the same stopped execution under explicit human continuation; completed Runtime4/RolePrep3 workers remain stopped with returned evidence pending acceptance.'],verification_evidence=['Exact r638 Task/plan/checkpoint/manager context hashes matched before resume.'],user_response_summary='Full migration resumed with unchanged scope and ownership.',current_summary='Full Lean/Typst migration active; current Records/Capacity/Format verified, returned Runtime4 and RolePrep3 evidence ready for manager integration. All33 requirements/34units/nine papers preserved.',next_step='Inspect/register/verify returned Runtime4 and RolePrep3, then admit current installed-source Native qualification.',blockers=[],open_questions=[],relevant_files=[])
run=subprocess.run([PYTHON,str(ROOT/'.agents/skills/agent-task/scripts/task_state.py'),'--project-root',str(ROOT),'--format','json','record-response',TASK,'--expected-revision',str(s['revision'])],input=json.dumps(p),capture_output=True,text=True)
d=json.loads(run.stdout);save('resume-r638-task-receipt.json',d)
if run.returncode:raise RuntimeError(run.stdout+run.stderr)
show=call(['show',PLAN]);m=show['plan'];assert m['revision']==186 and show['data']['canonical']['status']=='paused'
d=call(['set-status',PLAN,'--expect-revision',str(m['revision']),'--expect-sha256',m['sha256'],'--status','in_progress','--reason',reason,'--confirmed']);save('resume-r638-plan-receipt.json',d)
for label,cmd in [('task',[PYTHON,str(ROOT/'.agents/skills/agent-task/scripts/task_state.py'),'--project-root',str(ROOT),'--format','json','validate',TASK]),('plan',[PYTHON,str(ROOT/'.agents/skills/to-implementation-plan/scripts/plan_state.py'),'--project-root',str(ROOT),'validate',PLAN])]:
 run=subprocess.run(cmd,capture_output=True,text=True);d=json.loads(run.stdout);save('resume-r638-'+label+'-validation.json',d)
 if run.returncode:raise RuntimeError(run.stdout+run.stderr)
s=state();m=call(['show',PLAN])['plan'];print(json.dumps({'task_revision':s['revision'],'task_status':s['status'],'stage':s['orchestration']['stage'],'writer':s['orchestration']['writer'],'plan_revision':m['revision'],'plan_status':m['plan_status']}),flush=True)
