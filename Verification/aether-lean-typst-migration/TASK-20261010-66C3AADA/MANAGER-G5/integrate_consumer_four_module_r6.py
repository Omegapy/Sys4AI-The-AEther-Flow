"""Conditional serial consumer reconciliation; requires the actual final inspection."""
from team import *
import time
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'))
import orchestration_state as owner
s=state();assert s['revision']==1267
w=BASE.parent/'work/G5-DELIVERY-CHECK/round6'
r=json.loads((w/'result.json').read_bytes())
inspection=ref(BASE/'consumer-four-module-r6-final-manager-inspection.json')
i=json.loads((ROOT/inspection['path']).read_bytes())
assert i['status']=='passed_current_independent_engineering_delivery' and not i['mismatches']
assert i['task_revision']==1267 and i['round']==6
assert ref(w/'result.json')==i['result'] and ref(w/'result-leaf.json')==i['leaf']
native=json.loads((ROOT/i['native_observation']['path']).read_bytes())
assert native['receipt']['result']['agents']==[{'agent_name':r['native_id'],'agent_status':'completed'}]
assert [x['criterion'] for x in i['criteria']]==s['orchestration']['subtasks']['DELIVERY-CHECK']['baseline']['criteria']
assert all(isinstance(x['evidence'],str) for x in i['criteria'])

def keep(n,v):
    p=BASE/n
    with p.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
    return ref(p)
def envelope(x):return {k:x[k] for k in ['path','sha256']}

notice=json.loads((BASE/'collab-consumer_r3_observed_handoff.json').read_bytes())
notice.update(operation_id='consumer_four_module_r6_observed_handoff',title='Independent engineering delivery under the four-module runtime',body='Manager directly observed the same consumer completed and inspected its exact R6 result, all three criteria and separate writer terminal. Current Task1267 consumer admission, independent qualification write separation and actual qualified runtime consumption preceded the new compile/query/PDF run, every-page review, local engineering draft promotion and native-forbidden public freshness. Exact measured timing, accounting and preservation are recorded in the linked inspected result. This is the manager attributable receipt of native handoff, not a worker board post. Known original bibliography punctuation and every later scientific/full-plan duty remain explicit.',targets=[envelope(r['manifest']),envelope(r['runtime'])],evidence=[ref(w/'result.json'),inspection,i['terminal']],limitations=r['limitations'])
notice_result=collab('G5-POLICY-DELIVERY-CHECK','post',notice)
keep('consumer-four-module-r6-manager-notice-receipt.json',notice_result)
pages=[];offset=0
while True:
    page=collab('G5-POLICY-DELIVERY-CHECK','digest',extra=('--items','12','--offset',str(offset)))
    keep('consumer-four-module-r6-final-manager-digest-page-'+str(offset)+'.json',page);pages.append(page)
    if not page['remaining']:break
    assert page['returned']>0;offset+=page['returned']
assert len({p['checkpoint'] for p in pages})==1
items=[x for p in pages for x in p['items']]
assert len(items)==pages[-1]['total'] and len({x['message']['message_id'] for x in items})==len(items)
d={'kind':'manager_aggregate_of_actual_digest_pages','pages':[ref(BASE/('consumer-four-module-r6-final-manager-digest-page-'+str(p['offset'])+'.json')) for p in pages],'checkpoint':pages[0]['checkpoint'],'items':items,'returned':len(items),'remaining':0,'total':pages[-1]['total']}
keep('consumer-four-module-r6-final-manager-digest.json',d)
for x in items:assert ref(x['source']['path'])==x['source'] and json.loads((ROOT/x['source']['path']).read_bytes())['payload']==x['message']
snap=collab('G5-POLICY-DELIVERY-CHECK','snapshot',{'operation_id':'consumer_four_module_r6_final','selected_ids':[x['message']['message_id'] for x in items]})
keep('consumer-four-module-r6-final-snapshot-receipt.json',snap)
sp=BASE/'boards/DELIVERY-CHECK/collaboration/snapshots/consumer_four_module_r6_final.json';assert ref(sp)==snap
baseline=s['orchestration']['subtasks']['DELIVERY-CHECK']['digest']
events=[
 ('stop','assignment.observe',dict(assignment_id='G5-DELIVERY-CHECK',receipt=native['receipt'],changes=[ref(w/'result-leaf.json')])),
 ('artifact','artifact.register',dict(artifact_id='G5-DELIVERY-CHECK-R6-RESULT',assignment_id='G5-DELIVERY-CHECK',source_path=ref(w/'result-leaf.json')['path'])),
 ('snapshot','artifact.register',dict(artifact_id='G5-DELIVERY-CHECK-R6-SNAPSHOT',assignment_id='MANAGER-G5',source_path=ref(sp)['path'])),
 ('result','result.record',dict(result_id='G5-RESULT-DELIVERY-CHECK-R6',assignment_id='G5-DELIVERY-CHECK',baseline=baseline,round=6,acceptance_id=None,artifact_ids=['G5-DELIVERY-CHECK-R6-RESULT'],changes=[envelope(r[k]) for k in ['manifest','pdf','accepted_record','current_pointer']],checks=[envelope(x) for x in [inspection,i['terminal'],i['admission_inspection'],i['build_page_inspection'],r['runtime_consumption'],r['qualification_nonoverlap'],r['build'],r['layout_review'],r['promotion'],r['public_freshness'],r['retained_accounting'],r['preservation']]],limitations=r['limitations'])),
 ('verify','subtask.verify',dict(subtask_id='DELIVERY-CHECK',baseline=baseline,round=6,result_id='G5-RESULT-DELIVERY-CHECK-R6',acceptance_id=None,artifacts=['G5-DELIVERY-CHECK-R6-RESULT','G5-DELIVERY-CHECK-R6-SNAPSHOT'],criteria=i['criteria'],inspection=[inspection,i['build_page_inspection'],i['native_observation']]))]
for _,kind,data in events:owner.validate_event_data(kind,data)
for label,kind,data in events:
    before=state()['revision'];spec=dict(label='consumer-four-module-r6-'+label,kind=kind,data=data,summary='Record current independent consumer R6 '+label+' after exact native, every-page, freshness and terminal inspection.',evidence=[inspection['path']+' SHA256 '+inspection['sha256'],i['terminal']['path']+' SHA256 '+i['terminal']['sha256']],current_summary='Original011 current PDF and independent consumer evidence complete at engineering scope; serial canonical integration precedes plan completion. All33 requirements/34 units/nine papers remain.',next_step='Finish only missing owner events/current board dispositions, then actual011 completion/009 activation and same-target/full original scientific-team continuation.')
    sr=keep('consumer-four-module-r6-'+label+'-request.json',spec);argv=[PYTHON,'-B','-u',str(BASE/'native_reader_event.py'),sr['path']]
    t=time.monotonic();p=subprocess.run(argv,capture_output=True,text=True)
    rr=keep('consumer-four-module-r6-'+label+'-outer-return.json',dict(argv=argv,returncode=p.returncode,seconds=time.monotonic()-t,stdout=p.stdout,stderr=p.stderr))
    print(json.dumps(dict(operation=label,returncode=p.returncode,return_evidence=rr,task_revision=state()['revision'])),flush=True)
    assert p.returncode==0 and state()['revision']==before+1
reasons={
 'engineeringdelivery01':'Original engineering recipe and first native delivery remain historical. Current R6 independently exercised the same human source under the actual four-module runtime and current qualification with exact every-page/promotion/freshness evidence.',
 'consumer_r2_observed_handoff':'R2 timings/output/pointer remain byte-preserved history; current R6 has its own executions and observations. No old profile success is relabeled.',
 'consumer_r3_observed_handoff':'R3 shared-source applicability and engineering-versus-native-YAML distinction remain historical and explicit. Current R6 preserves that scientific boundary while exercising the affected current runtime.',
 'consumer_runtime_r5_observed_handoff':'R5 runtime successor observations remain attributable to R10/PDF R8. R6 independently uses R12/PDF R9 and retains all R5 bytes, without replaying unchanged qualification campaigns.',
 'consumer_four_module_r6_observed_handoff':'Actual current independent R6 admission/qualification separation, compile/query/PDF, every-page local draft promotion and native-forbidden public freshness satisfy the three engineering criteria. Known punctuation and all scientific/nine-paper/Foundations COMPLETE-export duties remain.'}
rows=[]
for x in items:
    mid=x['message']['message_id'];reason=reasons[mid.split('.')[-1]]
    for target in x['message']['targets'] or [None]:rows.append(dict(message_id=mid,target=target,disposition='addressed',owner='MANAGER-G5',decision_kind='verification',decision_id='DELIVERY-CHECK',evidence=[inspection],reason=reason))
assessment_payload=keep('consumer-four-module-r6-manager-assessment-payload.json',dict(subtask='DELIVERY-CHECK',assessments=rows))
assessment=collab('G5-POLICY-DELIVERY-CHECK','assess',extra=('--payload-file',assessment_payload['path']))
ar=keep('consumer-four-module-r6-manager-assessment.json',assessment);assert assessment['eligible'] and not assessment['pending']
print(json.dumps(dict(task_revision=state()['revision'],assessment=ar,targets=len(rows),plan_tracking='Separate after actual wrapper exit')),flush=True)
