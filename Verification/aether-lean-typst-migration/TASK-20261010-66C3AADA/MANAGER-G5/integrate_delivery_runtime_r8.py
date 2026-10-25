"""Serial owner reconciliation of the bounded PDF engineering renewal."""
from team import *
import time
s=state();assert s['revision']==1087
w=BASE.parent/'work/G5-NATIVE-DELIVERY/round8';r=json.loads((w/'result.json').read_bytes())
inspection=ref(BASE/'delivery-runtime-r8-final-manager-inspection.json');assert inspection['sha256']=='d52d5eae6b5d9a7e37a14ba68731ef728a0d99d051b11970b9452cb58e724963'
i=json.loads((ROOT/inspection['path']).read_bytes());assert i['status']=='passed' and not i['mismatches']
assert ref(w/'result.json')==i['result'] and ref(w/'result-leaf.json')==i['leaf']
native=json.loads((ROOT/i['native_observation']['path']).read_bytes());assert native['receipt']['result']['agents']==[{'agent_name':r['native_id'],'agent_status':'completed'}]
assert native['actual_writer_return_attribution']['exit_code']==0
assert [x['criterion'] for x in r['four_criteria']]==s['orchestration']['subtasks']['NATIVE-DELIVERY']['baseline']['criteria']
def keep(n,v):
 p=BASE/n
 with p.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
 return ref(p)
ack=collab('G5-POLICY-NATIVE-DELIVERY','acknowledge',{'operation_id':'delivery_runtime_r8_manager_read','mid':'G5-NATIVE-DELIVERY.runtime_pdf_round8','state':'acknowledged','evidence':'Manager read the exact notice, complete current qualification/pure outcomes, four-criterion handoff and guide; directly viewed its exact sole page and verified all selected references, original profiles and actual stopped-owner return. This is an attributed read, not independent consumer acceptance.'})
keep('delivery-runtime-r8-manager-read-receipt.json',ack)
items=[];offset=0;pages=[]
while True:
 d=collab('G5-POLICY-NATIVE-DELIVERY','digest',extra=('--items','20','--offset',str(offset)))
 pages.append(keep('delivery-runtime-r8-final-manager-digest-'+str(offset)+'.json',d));items.extend(d['items'])
 if d['remaining']==0:break
 assert d['returned']>0;offset+=d['returned'];assert offset<40
for x in items:assert ref(x['source']['path'])==x['source'] and json.loads((ROOT/x['source']['path']).read_bytes())['payload']==x['message']
snap=collab('G5-POLICY-NATIVE-DELIVERY','snapshot',{'operation_id':'delivery_runtime_r8_final','selected_ids':[x['message']['message_id'] for x in items]})
keep('delivery-runtime-r8-final-snapshot-receipt.json',snap)
sp=BASE/'boards/NATIVE-DELIVERY/collaboration/snapshots/delivery_runtime_r8_final.json';assert ref(sp)==snap
baseline=s['orchestration']['subtasks']['NATIVE-DELIVERY']['digest']
events=[
 ('stop','assignment.observe',{'assignment_id':'G5-NATIVE-DELIVERY','receipt':native['receipt'],'changes':[ref(w/'result-leaf.json')]}),
 ('artifact','artifact.register',{'artifact_id':'G5-NATIVE-DELIVERY-R8-RESULT','assignment_id':'G5-NATIVE-DELIVERY','source_path':ref(w/'result-leaf.json')['path']}),
 ('snapshot','artifact.register',{'artifact_id':'G5-NATIVE-DELIVERY-R8-SNAPSHOT','assignment_id':'MANAGER-G5','source_path':ref(sp)['path']}),
 ('result','result.record',{'result_id':'G5-RESULT-NATIVE-DELIVERY-R8','assignment_id':'G5-NATIVE-DELIVERY','baseline':baseline,'round':8,'acceptance_id':None,'artifact_ids':['G5-NATIVE-DELIVERY-R8-RESULT'],'changes':[ref('tools/physics/native_pdf.py'),*r['new_profile_files']],'checks':[inspection,i['native_observation'],r['operations'],r['preservation'],r['qualification'],r['current_reader'],r['all_page_observation']],'limitations':r['limitations']+['Original 011 remains active pending genuine same distinct consumer current-runtime integration.']}),
 ('verify','subtask.verify',{'subtask_id':'NATIVE-DELIVERY','baseline':baseline,'round':8,'result_id':'G5-RESULT-NATIVE-DELIVERY-R8','acceptance_id':None,'artifacts':['G5-NATIVE-DELIVERY-R8-RESULT','G5-NATIVE-DELIVERY-R8-SNAPSHOT'],'criteria':[{'criterion':x['criterion'],'evidence':x['evidence']} for x in r['four_criteria']],'inspection':[inspection,i['page_native_inspection'],i['native_observation']]})]
for label,kind,data in events:
 before=state()['revision'];spec={'label':'delivery-runtime-r8-'+label,'kind':kind,'data':data,'summary':'Record current PDF engineering R8 '+label+' after exact source, qualification, page and actual terminal inspection.','evidence':[inspection['path']+' SHA256 '+inspection['sha256'],i['native_observation']['path']+' SHA256 '+i['native_observation']['sha256']],'current_summary':'Original 011 is active: current PDF engineering renewal evidenced; distinct current consumer integration remains pending. All 33 requirements, 34 units and nine papers remain in scope.','next_step':'Complete serial engineering verification and current board disposition, then continue the same distinct consumer under a genuine new admission; retain all later scientific work.'}
 sr=keep('delivery-runtime-r8-'+label+'-request.json',spec);argv=[PYTHON,'-B','-u',str(BASE/'native_reader_event.py'),sr['path']];t=time.monotonic();p=subprocess.run(argv,capture_output=True,text=True)
 rr=keep('delivery-runtime-r8-'+label+'-outer-return.json',dict(argv=argv,returncode=p.returncode,seconds=time.monotonic()-t,stdout=p.stdout,stderr=p.stderr));print(json.dumps({'operation':label,'returncode':p.returncode,'return':rr,'task_revision':state()['revision']}),flush=True)
 assert p.returncode==0 and state()['revision']==before+1
reasons={
 'native_delivery_dependency_round4':'Historical dependency notice remains attributable; subsequent native/PDF owners adopted the supported changes. Current R8 reopens only the affected PDF source/profile chain; no old pass is relabeled.',
 'native_delivery_round2':'Original explicit v2 lifecycle and historical/family boundaries remain byte-preserved with exact retained tests. Current R8 renews the changed PDF dependency and leaves independent consumer use separate.',
 'owner_traversal_round3':'The measured owner traversal and associated adopted correction remain historical with exact source/evidence applicability. No new timeout or limit change follows from that prior observation.',
 'pdf_qualification_round5':'Original four-case PDF qualification remains preserved under its old profile. Current R8 supplies genuine successor cases and actual old-profile refusal instead of claiming old currentness.',
 'publication_applicability_round6':'Historical publication source applicability is preserved; current Publication R6 verified the exact successor pins, while R8 renews PDF bindings. Scientific page/corpus acceptance remains separate.',
 'supervisor_extraction_proposal':'Prior scoped supervisor proposal retains its later owner-disposition history. Current source body equality, actual affected qualification and separate consumer route cover the adopted interface without additional refactoring.',
 'delivery_pilot_timing_round3':'Historical pilot timing and its bounded measured-cost disposition are retained. Reader/supervisor changes passed their originating owners; no unchanged campaign or new deadline is inferred.',
 'runtime_pdf_round8':'Exact three-reference adapter successor, four affected PDF cases, actual refusal gates, page inspection and 62 preserved old files verify this engineering scope. Original 011 completion still requires the distinct current consumer.'}
rows=[]
for x in items:
 mid=x['message']['message_id'];why=reasons[mid.split('.')[-1]]
 for target in x['message']['targets'] or [None]:rows.append({'message_id':mid,'target':target,'disposition':'addressed','owner':'MANAGER-G5','decision_kind':'verification','decision_id':'NATIVE-DELIVERY','evidence':[inspection],'reason':why})
assessment=collab('G5-POLICY-NATIVE-DELIVERY','assess',{'subtask':'NATIVE-DELIVERY','assessments':rows});ar=keep('delivery-runtime-r8-manager-assessment.json',assessment);assert assessment['eligible'] and not assessment['pending']
print(json.dumps({'task_revision':state()['revision'],'inspection':inspection,'assessment':ar,'message_count':len(items),'target_dispositions':len(rows),'plan':'011 remains active pending distinct consumer'}),flush=True)
