from team import *
from track_progress import CMD,PLAN,AUTH
import time
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'));import orchestration_state as owner
s=state();assert s['revision']==1467;tr=ref(TASKDIR/'task.json')
for sid,rid,roundno in [('NATIVE-DELIVERY','G5-RESULT-NATIVE-DELIVERY-R10',10),('DELIVERY-CHECK','G5-RESULT-DELIVERY-CHECK-R7',7)]:
 v=owner.verified_current(s['orchestration'],sid,s,ROOT,TASKDIR);assert v['result_id']==rid and v['round']==roundno
for n in ['delivery-reader-r10-integration-terminal.json','consumer-reader-r7-integration-terminal.json']:assert json.loads((BASE/n).read_bytes())['exit_code']==0
seq=0
def call(label,args,payload=None):
 global seq
 seq+=1;argv=CMD+args;started=time.monotonic();run=subprocess.run(argv,input=json.dumps(payload) if payload is not None else None,capture_output=True,text=True)
 p=BASE/('delivery-reader-plan-'+str(seq).zfill(2)+'-'+label+'.json')
 with p.open('x') as f:json.dump({'argv':argv,'payload':payload,'returncode':run.returncode,'seconds':time.monotonic()-started,'stdout':run.stdout,'stderr':run.stderr},f,indent=2);f.write('\n')
 result=json.loads(run.stdout);assert run.returncode==0 and result['status']=='ok',ref(p);return result
before=call('before',['show',PLAN]);plan=before['data']['canonical'];meta=before['plan'];assert plan['revision']==463 and plan['status']=='in_progress' and len(plan['requirements'])==33 and len(plan['tasks'])==34
unit=next(x for x in plan['tasks'] if x['task_id']=='TASK-011');assert unit['status']=='completed' and next(x for x in plan['tasks'] if x['task_id']=='TASK-015')['status']=='in_progress'
assert unit['acceptance_criteria']==s['orchestration']['subtasks']['NATIVE-DELIVERY']['baseline']['criteria']
refs=[ref(BASE/n) for n in ['delivery-reader-r10-integration.json','consumer-reader-r7-integration.json','delivery-reader-r10-final-manager-inspection.json','consumer-reader-r7-final-manager-inspection.json']]
payload={'evidence_type':'inspection','result_status':'passed','description':'Exact criteria: '+' | '.join(unit['acceptance_criteria'])+' Planned verification steps: '+' | '.join(unit['verification_steps']),'locator_or_command':'; '.join(x['path']+' SHA256 '+x['sha256'] for x in refs),'observed_result':'R10 same delivery owner verified all4 original engineering criteria with exact implementation/profile/lifecycle source applicability and actual public qualification/runtime/retained-record reading. Same distinct R7 consumer then passed current1462 admission,60-path qualification-write separation and actual runtime(binding)14.6615s plus one public freshness14.3904s. Currentness returns exact R6 complete engineering edition/record dabebc4b, with Task/pointer/record unchanged. R6 genuine compile/query/PDF, sole-page review and local promotion retain original attribution; no new native/render/qualification/promotion run. All104 profile files,251 prior consumer files and79 inputs remain exact; actual stopped owners/final writers and29+13 target dispositions verified at Task1459/1467. This finite edition has no accepted-result sibling or formal dependencies. Scientific Pilot/shared-edition/Research renewals and final real nine-document batch/all-page audit remain later full-plan duties; no blanket science exemption or whole-plan completion.','verification_level':'runtime_or_manual_behavior_observed','observation_source':'agent','summary':'Append current affected engineering delivery and distinct-consumer evidence after formal reader R13; preserve completed011 and sole active015.','authority_basis':AUTH}
call('apply',['record-evidence',PLAN,'TASK-011','--expect-revision',str(meta['revision']),'--expect-sha256',meta['sha256'],'--input','-'],payload)
after=call('after',['show',PLAN]);call('validate',['validate',PLAN]);final=after['data']['canonical'];assert after['plan']['revision']==464
assert {t['task_id']:t['status'] for t in final['tasks']}=={t['task_id']:t['status'] for t in plan['tasks']}
keys=('task_id','title','action','acceptance_criteria','dependencies','design_basis','parallel_group','phase_id','requirement_ids','risks','target_artifacts','verification_steps')
assert [{k:t[k] for k in keys} for t in final['tasks']]==[{k:t[k] for k in keys} for t in plan['tasks']]
for k in ['requirements','objective','scope','sources','coverage']:assert final[k]==plan[k]
assert ref(TASKDIR/'task.json')==tr
out=save('delivery-reader-r10-consumer-r7-plan-evidence.json',{'status':'current_observed_evidence_appended','task_revision':1467,'plan_revision':464,'plan_sha256':after['plan']['sha256'],'unit':'TASK-011','unit_status':'completed','sole_active_unit':'TASK-015','requirements':33,'units_total':34,'definitions_scope_statuses_preserved':True,'evidence':refs})
print(json.dumps({'tracking':ref(out),'plan_revision':464,'task_revision':1467}),flush=True)
