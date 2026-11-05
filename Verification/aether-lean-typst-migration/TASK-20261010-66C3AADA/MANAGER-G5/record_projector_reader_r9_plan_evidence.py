"""Append genuine R9 evidence to completed009; no lifecycle transition."""
from team import *
from track_progress import CMD,PLAN,AUTH
import time
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'))
import orchestration_state as owner
s=state();task_ref=ref(TASKDIR/'task.json');o=s['orchestration']
assert s['status']=='open' and o['stage']=='active' and o['writer']=='/root/migration_manager_g5'
v=owner.verified_current(o,'PROJECTOR',s,ROOT,TASKDIR)
assert v['result_id']=='G5-RESULT-PROJECTOR-R9' and v['round']==9
assert o['assignments']['G5-PROJECTOR-IMPL']['state']=='completed'
def read_exact(r):
 assert ref(r['path'])==r
 return json.loads((ROOT/r['path']).read_bytes())
ir=ref(BASE/'projector-final-reader-r9-manager-inspection.json');i=read_exact(ir);assert i['status']=='passed'
terminal=ref(BASE/'projector-reader-r9-integration-terminal.json');tv=read_exact(terminal)
assert tv['exit_code']==0 and tv['task_revision_after']==s['revision']
rr=artifact_ref('G5-PROJECTOR-IMPL-R9-RESULT');handoff=read_exact(rr);result=read_exact(handoff['result'])
assert result['round']==9 and result['acceptance']=='G5-ACCEPTANCE-PROJECTOR-R9'
assert rr['sha256']==i['handoff']['sha256'] and (ROOT/rr['path']).read_bytes()==(ROOT/i['handoff']['path']).read_bytes()
assessment=ref(BASE/'projector-final-reader-r9-manager-assessment.json');av=read_exact(assessment);assert av['eligible'] and not av['pending']
seq=0
def call(label,args,payload=None):
 global seq
 seq+=1;argv=CMD+args;start=time.monotonic();run=subprocess.run(argv,input=json.dumps(payload) if payload is not None else None,capture_output=True,text=True)
 p=BASE/('projector-reader-r9-plan-'+str(seq).zfill(2)+'-'+label+'.json')
 with p.open('x') as f:json.dump(dict(argv=argv,payload=payload,returncode=run.returncode,seconds=time.monotonic()-start,stdout=run.stdout,stderr=run.stderr),f,indent=2);f.write('\n')
 returned=json.loads(run.stdout);assert run.returncode==0 and returned['status']=='ok',ref(p)
 return returned
before=call('before',['show',PLAN]);plan=before['data']['canonical'];meta=before['plan']
assert plan['status']=='in_progress' and len(plan['requirements'])==33 and len(plan['tasks'])==34
unit=next(t for t in plan['tasks'] if t['task_id']=='TASK-009')
assert unit['status']=='completed' and [t['task_id'] for t in plan['tasks'] if t['status']=='in_progress']==['TASK-015']
assert unit['acceptance_criteria']==o['subtasks']['PROJECTOR']['baseline']['criteria']
assert [x['criterion'] for x in result['criteria']]==unit['acceptance_criteria']
refs=[ir,terminal,rr,handoff['result'],assessment]
observed='Current PROJECTOR R9 result '+v['result_id']+' is verified after the actual stopped six-function team, exact current TargetR11, accepted synthesis and genuine same-RB integrated leaves. Actual current positive publication/final reopening and both intended causal rejections follow their prior gates; exact same-file restorations and current resource-applicability judgment are inspected. All twelve native associations retain honest original-versus-new invocation attribution; no unchanged qualification/native run is relabeled. '+i['resource_observation_summary']+' Currentness here renews original009 only. Scientific Pilot/shared-edition/Research, corpus, Foundations and later full-plan duties remain;015 stays active.'
payload={'evidence_type':'inspection','result_status':'passed','description':'Exact criteria: '+' | '.join(unit['acceptance_criteria'])+' Planned verification steps: '+' | '.join(unit['verification_steps']),'locator_or_command':'; '.join(x['path']+' SHA256 '+x['sha256'] for x in refs),'observed_result':observed,'verification_level':'runtime_observed','observation_source':'agent','summary':'Append actual R9 current scientific/formal/causal evidence after readerR13 while preserving completed009 and sole active015.','authority_basis':AUTH}
call('apply',['record-evidence',PLAN,'TASK-009','--expect-revision',str(meta['revision']),'--expect-sha256',meta['sha256'],'--input','-'],payload)
after=call('after',['show',PLAN]);call('validate',['validate',PLAN]);final=after['data']['canonical']
assert after['plan']['revision']==meta['revision']+1
keys=('task_id','title','action','status','acceptance_criteria','dependencies','design_basis','parallel_group','phase_id','requirement_ids','risks','target_artifacts','verification_steps')
assert [{k:t[k] for k in keys} for t in final['tasks']]==[{k:t[k] for k in keys} for t in plan['tasks']]
for k in ('requirements','objective','scope','sources','coverage'):assert final[k]==plan[k]
assert ref(TASKDIR/'task.json')==task_ref
p=BASE/'projector-reader-r9-plan-evidence.json'
with p.open('x') as f:json.dump(dict(status='current_observed_evidence_appended',task_revision=s['revision'],plan_revision=after['plan']['revision'],plan_sha256=after['plan']['sha256'],unit='TASK-009',unit_status='completed',sole_active_unit='TASK-015',requirements=33,units_total=34,definitions_scope_statuses_preserved=True,evidence=refs),f,indent=2);f.write('\n')
print(json.dumps(dict(tracking=ref(p),plan_revision=after['plan']['revision'],task_revision=s['revision'])),flush=True)
