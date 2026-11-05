"""Stop-only settlement after the explicit human pause; no automatic retry."""
from operate import *
from track_progress import CMD, PLAN, AUTH
from pause_from_r903 import run
import argparse
parser=argparse.ArgumentParser();parser.add_argument('--terminal-sha256',required=True);args=parser.parse_args()
reason='Human explicitly requested: come to a graceful stop. No new implementation, target/native run, release or dispatch until explicit resume.'
s=state();assert s['revision']==1409 and s['orchestration']['writer']=='/root/migration_manager_g5' and s['orchestration']['generation']==5
terminal=ref(BASE/'pause-r1409-terminal-observation.json');assert terminal['sha256']==args.terminal_sha256
v=json.loads((ROOT/terminal['path']).read_bytes());assert v['all_children_terminal'] and not v['unresolved_handles'] and not v['manager_helpers']
assert [a['assignment'] for a in v['owners']]==['G5-FOUNDATIONS-TARGETS']
for r in v['bounded_preservation']+[r for a in v['owners'] for r in a['changes']]:assert ref(r['path'])==r
events=[('stop.request',{'action':'pause','reason':reason})]
events += [('assignment.observe',{'assignment_id':a['assignment'],'receipt':a['receipt'],'changes':a['changes']}) for a in v['owners']]
events += [('stop.finish',{'reason':'The independent Foundations target owner actually stopped after partial source/API reading only; no target source or native run. All known helpers/writers are terminal, all other children were already reconciled, and no implementer was launched.'})]
for i,(kind,data) in enumerate(events,1):
 s=state()
 if kind=='stop.finish':assert all(a['state'] in ('completed','stopped','failed','revoked') for a in s['orchestration']['assignments'].values() if a['function']!='manager')
 payload={'event':{'event_id':'G5-'+str(s['revision']+1),'actor':'/root/migration_manager_g5','execution_id':'EXEC-LEAN-TYPST-20261010','generation':5,'kind':kind,'data':data},'response':{'work_completed':['Stop-only '+kind+'.'],'verification_evidence':[terminal['path']+' SHA256 '+terminal['sha256']],'user_response_summary':'Graceful stop after Foundations senior proposal acceptance; independent target preparation remains partial.','current_summary':'Preserve original14 completed units, current015, all33requirements/34units/ninepapers, original six functions, exact failures and stopped target owner.','next_step':'Finish supported pause and exact checkpoint, then await explicit human resume.','blockers':[],'open_questions':[],'relevant_files':[]}}
 r=run('pause-r1409-event-%02d-execution.json'%i,[PYTHON,'-B',str(ROOT/'.agents/skills/agent-task/scripts/task_state.py'),'--project-root',str(ROOT),'--format','json','orchestrate',TASK,'--expected-revision',str(s['revision'])],payload)
 assert state()['revision']==s['revision']+1
 print(json.dumps({'event':kind,'revision':state()['revision'],'status':r['status']}),flush=True)
before=run('pause-r1409-plan-before.json',CMD+['show',PLAN]);assert before['plan']['revision']==457 and before['plan']['sha256']=='b736aa659129d75e6f037a0dd475838885f0439681a121b3b771404eb9f1d4e5'
canonical=before['data']['canonical'];assert len(canonical['requirements'])==33 and len(canonical['tasks'])==34
assert next(t for t in canonical['tasks'] if t['task_id']=='TASK-015')['status']=='in_progress'
run('pause-r1409-plan-unit-execution.json',CMD+['update-task',PLAN,'TASK-015','--expect-revision',str(before['plan']['revision']),'--expect-sha256',before['plan']['sha256'],'--input','-'],{'patch':{'status':'paused','pause_reason':reason},'summary':'Human stop: exact Foundations R3 senior proposal accepted, independent target owner stopped during source/API preparation without target/native runs; separate implementer remains unassigned. Preserve all original criteria and later scope.','authority_basis':AUTH})
cur=run('pause-r1409-plan-after-unit.json',CMD+['show',PLAN])
run('pause-r1409-plan-status-execution.json',CMD+['set-status',PLAN,'--expect-revision',str(cur['plan']['revision']),'--expect-sha256',cur['plan']['sha256'],'--status','paused','--reason',reason,'--confirmed'])
after=run('pause-r1409-plan-after.json',CMD+['show',PLAN]);run('pause-r1409-plan-validation.json',CMD+['validate',PLAN])
assert after['data']['canonical']['status']=='paused' and canonical['requirements']==after['data']['canonical']['requirements']
for a,b in zip(canonical['tasks'],after['data']['canonical']['tasks']):
 for key in ('task_id','title','action','requirement_ids','dependencies','design_basis','acceptance_criteria','verification_steps','target_artifacts','phase_id','parallel_group','risks'):assert a[key]==b[key],(a['task_id'],key)
s=state();assert s['orchestration']['stage']=='stopped'
payload={'actor':'/root/migration_manager_g5','execution_id':'EXEC-LEAN-TYPST-20261010','generation':5,'user_authorized':True,'status_reason':reason,
 'work_completed':['Stopped the exact independent target owner with partial read/analysis evidence preserved and no target/native execution or implementer launch.','Preserved actual Foundations R3 solver/mapped reviewer/SEN outcomes, manager proposal acceptance, all22-page review/promotion/freshness and precise current export/reader limitations.'],
 'verification_evidence':[terminal['path']+' SHA256 '+terminal['sha256'],'Supported stop sequence and paused valid Plan '+str(after['plan']['revision'])+' preserve all33/34 definitions.'],
 'user_response_summary':'Gracefully paused after Foundations proposal acceptance. Independent target preparation remains partial and the separate implementer has not started.',
 'current_summary':'Same MANAGER-G5/execution/generation5 paused;14 original units complete,015paused,19laterplanned. All33requirements/34units/ninepapers and six Foundations functions retained.',
 'next_step':'Require explicit human resume. Reopen exact checkpoint/live Task/Plan/current identity/settings/affected inputs. Use same-manager execution.resume, Task open and Plan/TASK015 resume. With exact unchanged target inputs use SAME foundations_targets assignment.resume, retain completed reads and partial source/API findings, obtain fresh current admission/collaboration checkpoints and NEW substantive release. Do not replay completed SEN/solver/reviewer/native evidence or re-register accepted synthesis. Finish finite independent target registry/usable first-layer trust and exact staged dependencies, then distinct original Foundations implementer and current independent scientific/nonvacuity/formal gates. Preserve individual unresolved mathematical/source/library/reader duties and all later original units. No new Root approval gate or consumed recovery reuse.',
 'blockers':[],'open_questions':[],'relevant_files':[]}
run('pause-r1409-task-execution.json',[PYTHON,'-B',str(ROOT/'.agents/skills/agent-task/scripts/task_state.py'),'--project-root',str(ROOT),'--format','json','pause',TASK,'--expected-revision',str(s['revision'])],payload)
run('pause-r1409-task-validation.json',[PYTHON,'-B',str(ROOT/'.agents/skills/agent-task/scripts/task_state.py'),'--project-root',str(ROOT),'--format','json','validate',TASK])
print(json.dumps({'task_revision':state()['revision'],'status':state()['status'],'stage':state()['orchestration']['stage'],'task':ref(TASKDIR/'task.json'),'plan_revision':after['plan']['revision'],'plan_sha256':after['plan']['sha256'],'terminal':terminal}),flush=True)
