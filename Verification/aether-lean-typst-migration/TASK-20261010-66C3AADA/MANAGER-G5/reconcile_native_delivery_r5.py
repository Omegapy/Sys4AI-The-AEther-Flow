"""Integrate genuine qualification and the separately verified current consumer."""
from team import *
s=state();assert s['orchestration']['assignments']['G5-NATIVE-DELIVERY']['state']=='completed'
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'));import orchestration_state as owner
cv=owner.verified_current(s['orchestration'],'DELIVERY-CHECK',s,ROOT,TASKDIR);assert cv['result_id']=='G5-RESULT-DELIVERY-CHECK-R2'
w='Verification/aether-lean-typst-migration/'+TASK+'/work/G5-NATIVE-DELIVERY/round5/';r=json.loads((ROOT/(w+'result.json')).read_bytes())
producer=ref(str((BASE/'delivery-r5-producer-inspection.json').relative_to(ROOT)));consumer=ref(str((BASE/'delivery-consumer-r2-inspection.json').relative_to(ROOT)))
assert json.loads((ROOT/producer['path']).read_bytes())['status']=='passed_producer_qualification_pending_independent_delivery'
assert json.loads((ROOT/consumer['path']).read_bytes())['status']=='passed'
consumer_result=artifact_ref('G5-DELIVERY-CHECK-R2-RESULT')
sp=str((BASE/'boards/NATIVE-DELIVERY/collaboration/snapshots/delivery_final_review05.json').relative_to(ROOT))
pages=json.loads((BASE/'delivery-r5-manager-digest-pages.json').read_bytes());items=[x for p in pages for x in p['items']];assert len(items)==6 and pages[-1]['remaining']==0
criteria=[dict(criterion=c['requirement'],evidence=c['disposition']+' The separately owned current R2 consumer is now verified: qualified compile/query/actual-PDF render, fresh every-page review/local provisional promotion and pure current reopening all pass. Whole-document11862ms and2626083B retained accounting remain within unchanged300000ms/128MiB. Existing19 lifecycle fixtures retain unchanged-function attribution; no scientific/native-YAML pilot/nine-paper publication acceptance is inferred.') for c in r['criteria']]
ir=ref(save('native-delivery-r5-integration-inspection.json',dict(status='passed_original_four_engineering_criteria',producer=producer,consumer=consumer,consumer_result=consumer_result,consumer_verification=cv,producer_result=ref(w+'result.json'),runtime=r['runtime'],profile=r['profile'],qualification=r['qualification'],criteria=criteria,board_snapshot=ref(sp),scope='Integrates attributable current producer and distinct consumer without a producer wake or fabricated self-consumption. Original011 implementation/runtime restored; original009 scientific/model/negatives/final calibration, native-YAML pilot and actual nine-paper publication remain.',limits=r['limits'])))
def record(kind,data):
 d=event(kind,data,evidence=['All four original delivery criteria supported by unchanged implementation/lifecycle evidence, genuine current PDF qualification and separately verified real consumer.']);save('native-delivery-r5-'+str(state()['revision'])+'-receipt.json',d)
record('artifact.register',dict(artifact_id='G5-NATIVE-DELIVERY-R5-REVIEW-SNAPSHOT',assignment_id='MANAGER-G5',source_path=sp))
baseline=state()['orchestration']['assignments']['G5-NATIVE-DELIVERY']['baseline']
record('result.record',dict(result_id='G5-RESULT-NATIVE-DELIVERY-R5',assignment_id='G5-NATIVE-DELIVERY',acceptance_id=None,baseline=baseline,round=5,artifact_ids=['G5-NATIVE-DELIVERY-R5-RESULT'],changes=r['new_inventory_files'],checks=[ir,producer,consumer,consumer_result,r['qualification'],r['current_reader'],r['preservation']],limitations=r['limits']+['Producer pending-consumer statement remains truthful to its handoff at670; manager separately integrates verified current consumer, without rewriting producer evidence.']))
record('subtask.verify',dict(subtask_id='NATIVE-DELIVERY',baseline=baseline,round=5,result_id='G5-RESULT-NATIVE-DELIVERY-R5',acceptance_id=None,artifacts=['G5-NATIVE-DELIVERY-R5-RESULT','G5-NATIVE-DELIVERY-R5-REVIEW-SNAPSHOT'],criteria=criteria,inspection=[ir,producer,consumer,consumer_result,ref(sp)]))
rows=[]
for x in items:
 m=x['message']
 for target in m['targets'] or [None]:rows.append(dict(message_id=m['message_id'],target=target,disposition='addressed',owner='MANAGER-G5',decision_kind='verification',decision_id='NATIVE-DELIVERY',evidence=[ir],reason='Current R5 qualification plus distinct R2 full delivery verified. Exact prior implementation/owner fixes and19 lifecycle fixtures retain historical attribution; source/limits preserved. Science/corpus gates remain.'))
a=collab('G5-POLICY-NATIVE-DELIVERY','assess',dict(subtask='NATIVE-DELIVERY',assessments=rows));save('native-delivery-r5-manager-assessment.json',a);assert a['eligible'] and not a['pending']
print(json.dumps({'revision':state()['revision'],'inspection':ir,'messages':len(items),'targets':len(rows),'eligible':True}),flush=True)
