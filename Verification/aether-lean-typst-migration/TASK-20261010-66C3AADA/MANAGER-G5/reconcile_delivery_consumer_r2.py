"""Verify actual distinct current engineering delivery with attributable notices."""
from team import *
assert state()['revision']==677 and state()['orchestration']['assignments']['G5-DELIVERY-CHECK']['state']=='completed'
w='Verification/aether-lean-typst-migration/'+TASK+'/work/G5-DELIVERY-CHECK/round2/'
r=json.loads((ROOT/(w+'result.json')).read_bytes());ir=ref(str((BASE/'delivery-consumer-r2-inspection.json').relative_to(ROOT)));inspection=json.loads((ROOT/ir['path']).read_bytes());assert inspection['status']=='passed'
sp=str((BASE/'boards/DELIVERY-CHECK/collaboration/snapshots/delivery_consumer_review02.json').relative_to(ROOT))
pages=json.loads((BASE/'delivery-consumer-r2-manager-digest-pages.json').read_bytes());items=[x for p in pages for x in p['items']];assert len(items)==2 and pages[-1]['remaining']==0
def record(kind,data):
 d=event(kind,data,evidence=['Current distinct engineering consumer and all three exact criteria independently inspected; native notice attribution preserved.']);save('delivery-consumer-r2-'+str(state()['revision'])+'-receipt.json',d)
record('artifact.register',dict(artifact_id='G5-DELIVERY-CHECK-R2-RESULT',assignment_id='G5-DELIVERY-CHECK',source_path=w+'result.json'))
record('artifact.register',dict(artifact_id='G5-DELIVERY-CHECK-R2-REVIEW-SNAPSHOT',assignment_id='MANAGER-G5',source_path=sp))
baseline=state()['orchestration']['assignments']['G5-DELIVERY-CHECK']['baseline']
record('result.record',dict(result_id='G5-RESULT-DELIVERY-CHECK-R2',assignment_id='G5-DELIVERY-CHECK',acceptance_id=None,baseline=baseline,round=2,artifact_ids=['G5-DELIVERY-CHECK-R2-RESULT'],changes=[r['accepted_record'],r['current_pointer']],checks=[ir,r['candidate'],r['layout_review'],r['pure_current_read'],r['source_preservation'],r['retained_accounting']],limitations=r['limitations']))
record('subtask.verify',dict(subtask_id='DELIVERY-CHECK',baseline=baseline,round=2,result_id='G5-RESULT-DELIVERY-CHECK-R2',acceptance_id=None,artifacts=['G5-DELIVERY-CHECK-R2-RESULT','G5-DELIVERY-CHECK-R2-REVIEW-SNAPSHOT'],criteria=[dict(criterion=c['criterion'],evidence=c['observation']) for c in inspection['criteria']],inspection=[ir,ref(sp),r['layout_review'],r['pure_current_read']]))
rows=[]
for x in items:
 m=x['message']
 for target in m['targets'] or [None]:rows.append(dict(message_id=m['message_id'],target=target,disposition='addressed',owner='MANAGER-G5',decision_kind='verification',decision_id='DELIVERY-CHECK',evidence=[ir],reason='Current R2 distinct engineering build/review/promotion/freshness verified. Prior consumer remains historical; manager note accurately attributes actual native notices without a worker post or extra wake.'))
a=collab('G5-POLICY-DELIVERY-CHECK','assess',dict(subtask='DELIVERY-CHECK',assessments=rows));save('delivery-consumer-r2-manager-assessment.json',a);assert a['eligible'] and not a['pending']
print(json.dumps({'revision':state()['revision'],'inspection':ir,'messages':len(items),'eligible':True}),flush=True)
