"""Ordinary same-owner resume after the exact completed recovery."""
import ast
from operate import *
from track_progress import call,progress,PLAN
s=state();assert s['revision']==814 and s['status']=='paused' and s['orchestration']['stage']=='stopped'
receipt='control_records/ontology/guard-bootstrap/ONTGUARD-AETHER-SNAPSHOT-R814-G5-recovery-receipt.json'
assert ref(receipt)['sha256']=='cfca6967c10491e0cbad98a7cd19457e8e7f2ce8564ba7766e0c1642dcb64a9f'
r=json.loads((ROOT/receipt).read_bytes());assert r['status']=='complete' and r['verification']['guard_evaluation_seconds']<=5
for binding in r['files']:assert ref(binding['path'])==binding
source=BASE/'resume_from_r814.py'
for n in ast.parse(source.read_text()).body:
 if isinstance(n,ast.FunctionDef) and n.name=='task_call':exec(compile(ast.Module(body=[n],type_ignores=[]),str(source),'exec'))
reason='Human explicitly resumed full migration on 17 October 2026 and approved the exact reviewed guard recovery. Same MANAGER-G5, generation 5 and inherited settings; root already completed the single return-session Curator checkpoint.'
response={'work_completed':['Exact reviewed guard recovery completed; paused authority and all postimages reopened.'],
'verification_evidence':[receipt+' SHA256 '+ref(receipt)['sha256'],'Fresh real guard passed in 3.6564 seconds under the unchanged five-second budget; no native proof/PDF or owner dispatch.'],
'user_response_summary':'Resume the same full migration after the approved bounded repair.',
'current_summary':'Original unit 013 promotion remains incomplete; preserve the successful build/pages, interrupted edition and prior accepted draft.',
'next_step':'Resume the same pilot owner through normal admission, finish public promotion/freshness and all six criteria before original unit 014.','blockers':[],'open_questions':[],'relevant_files':[]}
task_call('resume-r814-execution-after-recovery',['orchestrate',TASK,'--expected-revision',str(s['revision'])],{'event':{'event_id':'G5-815','actor':'/root/migration_manager_g5','execution_id':'EXEC-LEAN-TYPST-20261010','generation':5,'kind':'execution.resume','data':{'settings':s['orchestration']['settings'],'reason':reason}},'response':response})
s=state();task_call('resume-r814-task-after-recovery',['record-response',TASK,'--expected-revision',str(s['revision'])],{**response,'actor':'/root/migration_manager_g5','execution_id':'EXEC-LEAN-TYPST-20261010','generation':5,'status_after':'open','status_reason':reason})
show=call(['show',PLAN]);meta=show['plan'];assert meta['revision']==246 and show['data']['canonical']['status']=='paused'
result=call(['set-status',PLAN,'--expect-revision',str(meta['revision']),'--expect-sha256',meta['sha256'],'--status','in_progress','--reason',reason,'--confirmed']);save('resume-r814-plan-after-recovery.json',result)
progress('update-task','TASK-013',{'patch':{'status':'in_progress','pause_reason':None},'summary':'Resume original unit 013 after the human-approved exact guard recovery. Preserved intermediate edition is not current acceptance; actual promotion, freshness and all original criteria remain required.'})
for name,args in [('task',[PYTHON,str(ROOT/'.agents/skills/agent-task/scripts/task_state.py'),'--project-root',str(ROOT),'--format','json','validate',TASK]),('plan',[PYTHON,str(ROOT/'.agents/skills/to-implementation-plan/scripts/plan_state.py'),'--project-root',str(ROOT),'validate',PLAN])]:
 run=subprocess.run(args,capture_output=True,text=True);save('resume-r814-'+name+'-after-recovery-validation-exec.json',{'argv':args,'returncode':run.returncode,'stdout':run.stdout,'stderr':run.stderr})
 if run.returncode:raise RuntimeError(run.stdout+run.stderr)
s=state();meta=call(['show',PLAN])['plan'];print(json.dumps({'task_revision':s['revision'],'task_status':s['status'],'stage':s['orchestration']['stage'],'writer':s['orchestration']['writer'],'plan_revision':meta['revision'],'plan_status':meta['plan_status']}),flush=True)
