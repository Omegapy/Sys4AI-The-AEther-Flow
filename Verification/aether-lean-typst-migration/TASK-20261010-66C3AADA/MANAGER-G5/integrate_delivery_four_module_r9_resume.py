"""Serial owner reconciliation of the bounded PDF engineering renewal."""
from team import *
import time, argparse
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'))
import orchestration_state as owner
ap=argparse.ArgumentParser();ap.add_argument('--task-revision',type=int,required=True);ap.add_argument('--inspection-sha256',required=True);args=ap.parse_args()
s=state();assert s['revision']==args.task_revision
w=BASE.parent/'work/G5-NATIVE-DELIVERY/round9';r=json.loads((w/'result.json').read_bytes())
inspection=ref(BASE/'delivery-four-module-r9-final-manager-inspection.json');assert inspection['sha256']==args.inspection_sha256
i=json.loads((ROOT/inspection['path']).read_bytes());assert i['status']=='passed' and not i['mismatches']
assert ref(w/'result.json')==i['result'] and ref(w/'result-leaf.json')==i['leaf']
native=json.loads((ROOT/i['native_observation']['path']).read_bytes());assert native['receipt']['result']['agents']==[{'agent_name':r['native_id'],'agent_status':'completed'}]
assert native['actual_writer_return_attribution']['exit_code']==0
assert s['orchestration']['assignments']['G5-NATIVE-DELIVERY']['state']=='completed'
assert s['orchestration']['assignments']['G5-NATIVE-DELIVERY']['observations'][-1]['receipt']==native['receipt']
assert i['producer_admission_revision']==1254
assert i['task_revision']==args.task_revision and i['round']==r['round']==9
assert r['owner']['baseline']==s['orchestration']['subtasks']['NATIVE-DELIVERY']['digest']
assert [x['criterion'] for x in r['four_criteria']]==s['orchestration']['subtasks']['NATIVE-DELIVERY']['baseline']['criteria']
def keep(n,v):
 p=BASE/n
 with p.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
 return ref(p)
ack=collab('G5-POLICY-NATIVE-DELIVERY','acknowledge',{'operation_id':'delivery_four_module_r9_manager_read','mid':r['collaboration']['notice']['message_id'],'state':'acknowledged','evidence':'Manager read the exact notice, complete current qualification/pure outcomes, four-criterion handoff and guide; directly viewed its exact sole page and verified all selected references, original profiles and actual stopped-owner return. This is an attributed read, not independent consumer acceptance.'})
keep('delivery-four-module-r9-manager-read-receipt.json',ack)
items=[];offset=0;pages=[]
while True:
 d=collab('G5-POLICY-NATIVE-DELIVERY','digest',extra=('--items','20','--offset',str(offset)))
 pages.append(keep('delivery-four-module-r9-final-manager-digest-'+str(offset)+'.json',d));items.extend(d['items'])
 if d['remaining']==0:break
 assert d['returned']>0;offset+=d['returned'];assert offset<40
assert len(items)==9 and len({x['message']['message_id'] for x in items})==9
keep('delivery-four-module-r9-final-manager-digest-complete.json',{'kind':'manager_aggregate_of_actual_digest_pages','items':items,'returned':len(items),'remaining':0,'actual_pages':pages})
for x in items:assert ref(x['source']['path'])==x['source'] and json.loads((ROOT/x['source']['path']).read_bytes())['payload']==x['message']
snap=collab('G5-POLICY-NATIVE-DELIVERY','snapshot',{'operation_id':'delivery_four_module_r9_final','selected_ids':[x['message']['message_id'] for x in items]})
keep('delivery-four-module-r9-final-snapshot-receipt.json',snap)
sp=BASE/'boards/NATIVE-DELIVERY/collaboration/snapshots/delivery_four_module_r9_final.json';assert ref(sp)==snap
reasons={
 'native_delivery_dependency_round4':'Historical dependency notice remains attributable; subsequent native/PDF owners adopted the supported changes. Current R9 reopens only the affected PDF source/profile chain; no old pass is relabeled.',
 'native_delivery_round2':'Original explicit v2 lifecycle and historical/family boundaries remain byte-preserved with exact retained tests. Current R9 renews the changed PDF dependency and leaves independent consumer use separate.',
 'owner_traversal_round3':'The measured owner traversal and associated adopted correction remain historical with exact source/evidence applicability. No new timeout or limit change follows from that prior observation.',
 'pdf_qualification_round5':'Original four-case PDF qualification remains preserved under its old profile. Current R9 supplies genuine successor cases and actual old-profile refusal instead of claiming old currentness.',
 'publication_applicability_round6':'Historical publication source applicability is preserved; current Publication R7 verified the exact successor pins, while R9 renews PDF bindings. Scientific page/corpus acceptance remains separate.',
 'supervisor_extraction_proposal':'Prior scoped supervisor proposal retains its later owner-disposition history. Current source body equality, actual affected qualification and separate consumer route cover the adopted interface without additional refactoring.',
 'delivery_pilot_timing_round3':'Historical pilot timing and its bounded measured-cost disposition are retained. Reader/supervisor changes passed their originating owners; no unchanged campaign or new deadline is inferred.',
 'runtime_pdf_round8':'Historical R8 adapter/profile/current-reader renewal remains preserved under its previous runtime. R9 supplies current successor dependency bindings; retained outcomes are historical.',
 'current_r9':'Exact three-reference adapter successor, four affected PDF cases, actual refusal gates, page inspection and 83 preserved old files verify this engineering scope. Original 011 completion still requires the distinct current consumer.'}
rows=[]
for x in items:
 mid=x['message']['message_id'];why=reasons['current_r9' if mid==r['collaboration']['notice']['message_id'] else mid.split('.')[-1]]
 for target in x['message']['targets'] or [None]:rows.append({'message_id':mid,'target':target,'disposition':'addressed','owner':'MANAGER-G5','decision_kind':'verification','decision_id':'NATIVE-DELIVERY','evidence':[inspection],'reason':why})
assert len({x['message']['message_id'] for x in items})==len(items)
assert len(json.dumps({'subtask':'NATIVE-DELIVERY','assessments':rows},indent=2).encode())+1<32768
baseline=s['orchestration']['subtasks']['NATIVE-DELIVERY']['digest']
events=[
 ('artifact','artifact.register',{'artifact_id':'G5-NATIVE-DELIVERY-R9-RESULT','assignment_id':'G5-NATIVE-DELIVERY','source_path':ref(w/'result-leaf.json')['path']}),
 ('snapshot','artifact.register',{'artifact_id':'G5-NATIVE-DELIVERY-R9-SNAPSHOT','assignment_id':'MANAGER-G5','source_path':ref(sp)['path']}),
 ('result','result.record',{'result_id':'G5-RESULT-NATIVE-DELIVERY-R9','assignment_id':'G5-NATIVE-DELIVERY','baseline':baseline,'round':9,'acceptance_id':None,'artifact_ids':['G5-NATIVE-DELIVERY-R9-RESULT'],'changes':[ref('tools/physics/native_pdf.py'),*r['new_profile_files']],'checks':[inspection,i['native_observation'],r['operations'],r['preservation'],r['qualification'],r['current_reader'],r['all_page_observation']],'limitations':r['limitations']+['Original 011 remains active pending genuine same distinct consumer current-runtime integration.']}),
 ('verify','subtask.verify',{'subtask_id':'NATIVE-DELIVERY','baseline':baseline,'round':9,'result_id':'G5-RESULT-NATIVE-DELIVERY-R9','acceptance_id':None,'artifacts':['G5-NATIVE-DELIVERY-R9-RESULT','G5-NATIVE-DELIVERY-R9-SNAPSHOT'],'criteria':[{'criterion':x['criterion'],'evidence':x['evidence']} for x in r['four_criteria']],'inspection':[inspection,i['page_native_inspection'],i['native_observation']]})]
def evidence_only(v):
 if isinstance(v,dict):
  if isinstance(v.get('path'),str) and isinstance(v.get('sha256'),str):return {k:v[k] for k in ['path','sha256']}
  return {k:evidence_only(x) for k,x in v.items()}
 if isinstance(v,list):return [evidence_only(x) for x in v]
 return v
events=[(label,kind,evidence_only(data)) for label,kind,data in events]
for _,kind,data in events:owner.validate_event_data(kind,data)
for label,kind,data in events:
 before=state()['revision'];spec={'label':'delivery-four-module-r9-'+label,'kind':kind,'data':data,'summary':'Record current PDF engineering R9 '+label+' after exact source, qualification, page and actual terminal inspection.','evidence':[inspection['path']+' SHA256 '+inspection['sha256'],i['native_observation']['path']+' SHA256 '+i['native_observation']['sha256']],'current_summary':'Original 011 is active: current PDF engineering renewal evidenced; distinct current consumer integration remains pending. All 33 requirements, 34 units and nine papers remain in scope.','next_step':'Complete serial engineering verification and current board disposition, then continue the same distinct consumer under a genuine new admission; retain all later scientific work.'}
 sr=keep('delivery-four-module-r9-'+label+'-request.json',spec);argv=[PYTHON,'-B','-u',str(BASE/'native_reader_event.py'),sr['path']];t=time.monotonic();p=subprocess.run(argv,capture_output=True,text=True)
 rr=keep('delivery-four-module-r9-'+label+'-outer-return.json',dict(argv=argv,returncode=p.returncode,seconds=time.monotonic()-t,stdout=p.stdout,stderr=p.stderr));print(json.dumps({'operation':label,'returncode':p.returncode,'return':rr,'task_revision':state()['revision']}),flush=True)
 assert p.returncode==0 and state()['revision']==before+1
verified=owner.verified_current(state()['orchestration'],'NATIVE-DELIVERY',state(),ROOT,TASKDIR)
assert verified['round']==9 and verified['result_id']=='G5-RESULT-NATIVE-DELIVERY-R9'
payload=keep('delivery-four-module-r9-assessment-payload.json',{'subtask':'NATIVE-DELIVERY','assessments':rows});assert (ROOT/payload['path']).stat().st_size<32768
policy=artifact_ref('G5-POLICY-NATIVE-DELIVERY')
argv=[PYTHON,'-B','.agents/skills/collaborate/scripts/collaborate.py','--project-root',str(ROOT),'--task-path',str((TASKDIR/'task.json').relative_to(ROOT)),'--assignment','MANAGER-G5','--actor','/root/migration_manager_g5','--execution','EXEC-LEAN-TYPST-20261010','--generation','5','--policy-path',policy['path'],'--policy-sha256',policy['sha256'],'assess','--payload-file',payload['path']]
t=time.monotonic();p=subprocess.run(argv,capture_output=True,text=True);er=keep('delivery-four-module-r9-assessment-execution.json',dict(argv=argv,returncode=p.returncode,seconds=time.monotonic()-t,stdout=p.stdout,stderr=p.stderr));assert p.returncode==0,er
assessment=json.loads(p.stdout);assert assessment['eligible'] and not assessment['pending'] and assessment['assessments']==rows
ar=keep('delivery-four-module-r9-manager-assessment.json',assessment)
print(json.dumps({'task_revision':state()['revision'],'inspection':inspection,'assessment':ar,'message_count':len(items),'target_dispositions':len(rows),'plan':'011 remains active pending distinct consumer'}),flush=True)
