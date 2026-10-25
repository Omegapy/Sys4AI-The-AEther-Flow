"""Resume the same paused execution through public owners after actual checks."""
from operate import *
from track_progress import CMD, PLAN, AUTH
import time

def keep(name,value):
 p=BASE/name
 with p.open('x') as f:json.dump(value,f,indent=2);f.write('\n')
 return ref(p)
def run(name,args,payload=None):
 start=time.monotonic();v=subprocess.run(args,input=json.dumps(payload) if payload is not None else None,capture_output=True,text=True)
 keep(name,{'argv':args,'payload':payload,'returncode':v.returncode,'duration_seconds':time.monotonic()-start,'stdout':v.stdout,'stderr':v.stderr})
 assert v.returncode==0,(v.stdout,v.stderr)
 return json.loads(v.stdout)

if __name__=='__main__':
 s=state();assert s['revision']==958 and s['status']=='paused' and s['orchestration']['stage']=='stopped'
 assert s['orchestration']['writer']=='/root/migration_manager_g5' and s['orchestration']['generation']==5
 cp=json.loads((BASE/'PAUSED-HANDOFF-r958.json').read_bytes())
 assert ref(BASE/'PAUSED-HANDOFF-r958.json')['sha256']=='c5752538dcd291edc79da68094127e21bdb758e7a865358405fcd6bb8ce39941'
 for n in ['task','plan']:assert ref(cp[n]['path'])==cp[n]
 pre=ref(BASE/'resume-r958-read-only-preflight.json');assert pre['sha256']=='361811eb2e27182d8f822527c4963955ed5ed408720dba52738de7b3b5e263ed'
 reason='Human explicitly resumed full PLAN-20261010-626FC890 on 2026-10-20. Preserve the same MANAGER-G5, execution, generation 5, inherited settings and full scope.'
 response={'work_completed':['Exact paused checkpoint, current manager/owner inputs, role catalog, actual native state and settings revalidated.'],
 'verification_evidence':[pre['path']+' SHA256 '+pre['sha256']],
 'user_response_summary':'Resume the same full migration execution after the explicit human instruction.',
 'current_summary':'Reader R9, target R8 and delivery/consumer prerequisites are verified. PROJECTOR round6 has current mapped passes and a partial senior draft; its synthesis, integrated acceptance and later pilot/corpus/Foundations remain incomplete. All 33 requirements, 34 units and nine papers remain in scope.',
 'next_step':'Resume SAME G5-PROJECTOR-SEN with exact unchanged inputs, obtain fresh participant checkpoints and issue a new release before finishing the saved synthesis draft. No implementer before current acceptance.',
 'blockers':[],'open_questions':[],'relevant_files':[]}
 taskcmd=[PYTHON,'-B',str(ROOT/'.agents/skills/agent-task/scripts/task_state.py'),'--project-root',str(ROOT),'--format','json']
 run('resume-r958-execution-exec.json',taskcmd+['orchestrate',TASK,'--expected-revision','958'],{'event':{'event_id':'G5-959','actor':'/root/migration_manager_g5','execution_id':s['orchestration']['execution_id'],'generation':5,'kind':'execution.resume','data':{'settings':s['orchestration']['settings'],'reason':reason}},'response':response})
 print(json.dumps({'operation':'execution.resume','task_revision':state()['revision']}),flush=True)
 s=state();run('resume-r958-task-exec.json',taskcmd+['record-response',TASK,'--expected-revision',str(s['revision'])],{**response,'actor':'/root/migration_manager_g5','execution_id':s['orchestration']['execution_id'],'generation':5,'status_after':'open','status_reason':reason})
 print(json.dumps({'operation':'Task open','task_revision':state()['revision']}),flush=True)
 current=run('resume-r958-plan-before.json',CMD+['show',PLAN]);m=current['plan'];assert m['revision']==287 and m['plan_status']=='paused'
 run('resume-r958-plan-exec.json',CMD+['set-status',PLAN,'--expect-revision',str(m['revision']),'--expect-sha256',m['sha256'],'--status','in_progress','--reason',reason,'--confirmed'])
 current=run('resume-r958-plan-after-status.json',CMD+['show',PLAN]);m=current['plan']
 run('resume-r958-unit-exec.json',CMD+['update-task',PLAN,'TASK-009','--expect-revision',str(m['revision']),'--expect-sha256',m['sha256'],'--input','-'],{'patch':{'status':'in_progress','pause_reason':None},'summary':'Resume original TASK-009 after explicit user continuation. Current mapped passes and successful senior five-page draft remain exact; old release stays superseded until new current checkpoints and release. No synthesis acceptance is inferred.','authority_basis':AUTH})
 taskvalid=run('resume-r958-task-validation.json',taskcmd+['validate',TASK]);planvalid=run('resume-r958-plan-validation.json',CMD+['validate',PLAN])
 s=state();p=json.loads((ROOT/cp['plan']['path']).read_bytes())
 outcome={'task':ref(TASKDIR/'task.json'),'task_revision':s['revision'],'task_status':s['status'],'execution_stage':s['orchestration']['stage'],'writer':s['orchestration']['writer'],'generation':5,'plan':ref(cp['plan']['path']),'plan_revision':p['revision'],'plan_status':p['status'],'unit009':next(x['status'] for x in p['tasks'] if x['task_id']=='TASK-009'),'preflight':pre,'native_goal':'Root reports already active; no competing manager goal mutation.','curator':'Root performed the one Oct20 return-session checkpoint; pending maintenance preserved, no duplicate collection.'}
 assert outcome['task_revision']==960 and outcome['plan_revision']==289
 print(json.dumps({'outcome':keep('resume-r958-outcome.json',outcome),**outcome}),flush=True)
