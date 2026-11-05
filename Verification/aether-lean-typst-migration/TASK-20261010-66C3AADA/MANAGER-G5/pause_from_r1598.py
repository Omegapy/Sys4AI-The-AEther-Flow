"""Explicit human stop only; normal canonical pause, no automatic retry."""
from operate import *
from track_progress import CMD, PLAN, AUTH
from pause_from_r903 import run
import argparse

p=argparse.ArgumentParser();p.add_argument('--terminal-sha256',required=True);args=p.parse_args()
reason='Human explicitly requested: come to a graceful stop, and then git add, commit, push. Stop implementation and worker progression. Root separately owns the requested Git publication after verified quiescence.'
s=state();o=s['orchestration'];assert s['revision']==1598 and s['status']=='open' and o['stage']=='active'
assert o['writer']=='/root/migration_manager_g5' and o['generation']==5
assert ref(TASKDIR/'task.json')['sha256']=='63f3d39c958bd7d2827b837bee5af3f307d44e7879c6f4753087f3a1c7ce2fc5'
terminal=ref(BASE/'pause-r1598-terminal-observation.json');assert terminal['sha256']==args.terminal_sha256
v=json.loads((ROOT/terminal['path']).read_bytes())
assert v['all_children_terminal'] and not v['unresolved_handles'] and not v['manager_helpers']
assert [x['assignment'] for x in v['owners']]==['G5-FOUNDATIONS-A','G5-FOUNDATIONS-B']
for rr in v['bounded_preservation']+[rr for x in v['owners'] for rr in x['changes']]:assert ref(rr['path'])==rr
pp=ROOT/'Implementation_Plans/Plan_aether-flow-full-lean-4-and-typst-migration_2026-10-10_626FC890/plan.json'
assert ref(pp)['sha256']=='6c6a04f97455eb57a4a4713c1b655bd80cdba3cf84a10f29accfe16e21485bca'
for source,name in [(TASKDIR/'task.json','stop-preimage-task-r1598.json'),(pp,'stop-preimage-plan-r476.json')]:
    with (BASE/name).open('xb') as f:f.write(source.read_bytes())
events=[('stop.request',{'action':'pause','reason':reason})]
events += [('assignment.observe',{'assignment_id':x['assignment'],'receipt':x['receipt'],'changes':x['changes']}) for x in v['owners']]
events += [('stop.finish',{'reason':'Both same original Foundations solvers actually stopped at required-read-only boundaries; all known helpers and writers terminal. Current R4 reads remain uncommitted, no current admission or substantive release. All other original owners retain completed observations.'})]
for i,(kind,data) in enumerate(events,1):
    before=state()
    if kind=='stop.finish':assert all(a['state'] in ('completed','stopped','failed','revoked') for a in before['orchestration']['assignments'].values() if a['function']!='manager')
    payload={'event':{'event_id':'G5-'+str(before['revision']+1),'actor':'/root/migration_manager_g5','execution_id':'EXEC-LEAN-TYPST-20261010','generation':5,'kind':kind,'data':data},
             'response':{'work_completed':['Stop-only '+kind+'.'],'verification_evidence':[terminal['path']+' SHA256 '+terminal['sha256']],
                         'user_response_summary':'Graceful stop with current Foundations R4 read evidence preserved.',
                         'current_summary':'Preserve verified Corpus R5 and Foundations Targets R2, current R4 common inputs and both original read boundaries; all 33 requirements, 34 units and nine papers retained.',
                         'next_step':'Finish supported pause and exact handoff. Root handles authorized Git publication after verified stop; implementation awaits explicit resume.','blockers':[],'open_questions':[],'relevant_files':[]}}
    out=run('pause-r1598-event-%02d-execution.json'%i,[PYTHON,'-B',str(ROOT/'.agents/skills/agent-task/scripts/task_state.py'),'--project-root',str(ROOT),'--format','json','orchestrate',TASK,'--expected-revision',str(before['revision'])],payload)
    assert state()['revision']==before['revision']+1
    print(json.dumps({'event':kind,'revision':state()['revision'],'status':out['status']}),flush=True)
before=run('pause-r1598-plan-before.json',CMD+['show',PLAN]);assert before['plan']['revision']==476 and before['plan']['sha256']==ref(BASE/'stop-preimage-plan-r476.json')['sha256']
original=before['data']['canonical'];assert len(original['requirements'])==33 and len(original['tasks'])==34
assert next(x for x in original['tasks'] if x['task_id']=='TASK-015')['status']=='in_progress'
run('pause-r1598-plan-unit-execution.json',CMD+['update-task',PLAN,'TASK-015','--expect-revision',str(before['plan']['revision']),'--expect-sha256',before['plan']['sha256'],'--input','-'],{'patch':{'status':'paused','pause_reason':reason},'summary':'Explicit human stop after current Corpus R5 and independent Targets R2 verification; preserve R4 read-only partials, all original scope and actual completed evidence.','authority_basis':AUTH})
cur=run('pause-r1598-plan-after-unit.json',CMD+['show',PLAN])
run('pause-r1598-plan-status-execution.json',CMD+['set-status',PLAN,'--expect-revision',str(cur['plan']['revision']),'--expect-sha256',cur['plan']['sha256'],'--status','paused','--reason',reason,'--confirmed'])
after=run('pause-r1598-plan-after.json',CMD+['show',PLAN]);run('pause-r1598-plan-validation.json',CMD+['validate',PLAN])
assert after['data']['canonical']['status']=='paused' and after['plan']['revision']==478
for k in ('requirements','objective','scope','sources','coverage'):assert original[k]==after['data']['canonical'][k]
for x,y in zip(original['tasks'],after['data']['canonical']['tasks']):
    for k in ('task_id','title','action','requirement_ids','dependencies','design_basis','acceptance_criteria','verification_steps','target_artifacts','phase_id','parallel_group','risks'):assert x[k]==y[k],(x['task_id'],k)
s=state();assert s['revision']==1602 and s['orchestration']['stage']=='stopped'
payload={'actor':'/root/migration_manager_g5','execution_id':'EXEC-LEAN-TYPST-20261010','generation':5,'user_authorized':True,'status_reason':reason,
         'work_completed':['Preserved current verified Corpus R5 installation, independently verified Foundations target R2 and genuine limited manager target/trust decisions.','Reconciled both original Foundations R4 solvers at required-read-only stops; current ACK/partial evidence retained without read commitment or substantive release.'],
         'verification_evidence':[terminal['path']+' SHA256 '+terminal['sha256'],'Supported stop events and validated paused Plan478 preserve all 33 requirements and 34 unit definitions.'],
         'user_response_summary':'Gracefully paused; current Foundations read evidence is preserved. Root owns the separately requested Git publication.',
         'current_summary':'Same MANAGER-G5 generation5 paused. Fourteen units complete, original015 paused, nineteen planned. Current Foundations R4 review/acceptance/implementation and all later scientific/publication duties remain.',
         'next_step':'On explicit implementation resume, reopen exact handoff/current Task/Plan/identity/role/settings and genuinely affected inputs. Use same-manager execution.resume, Task open and Plan/TASK015 resume. If exact R4 inputs remain unchanged, assignment.resume SAME A/B, retain sealed ACK/partial read evidence and finish only missing manager read inspections/commits, fresh current admission/start/interface checkpoints and NEW substantive releases. Preserve current candidate seals, original six-function mapped review/senior/separate implementation, all individual unresolved duties and full33/34/ninepapers. Both representative COMPLETE exports already succeeded; do not repeat unchanged native work. Root Git publication does not resume implementation.',
         'blockers':[],'open_questions':[],'relevant_files':[]}
run('pause-r1598-task-execution.json',[PYTHON,'-B',str(ROOT/'.agents/skills/agent-task/scripts/task_state.py'),'--project-root',str(ROOT),'--format','json','pause',TASK,'--expected-revision','1602'],payload)
run('pause-r1598-task-validation.json',[PYTHON,'-B',str(ROOT/'.agents/skills/agent-task/scripts/task_state.py'),'--project-root',str(ROOT),'--format','json','validate',TASK])
print(json.dumps({'task_revision':state()['revision'],'status':state()['status'],'stage':state()['orchestration']['stage'],'task':ref(TASKDIR/'task.json'),'plan_revision':after['plan']['revision'],'plan_sha256':after['plan']['sha256'],'terminal':terminal}),flush=True)
