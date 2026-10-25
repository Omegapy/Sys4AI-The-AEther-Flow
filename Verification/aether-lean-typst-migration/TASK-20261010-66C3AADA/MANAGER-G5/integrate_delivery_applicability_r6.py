"""Integrate both actual stopped pure owners without a native rerun."""
from team import *
assert state()['revision']==763
w='Verification/aether-lean-typst-migration/'+TASK+'/work/'
consumer=json.loads((ROOT/(w+'G5-DELIVERY-CHECK/round3/result.json')).read_bytes())
native=json.loads((ROOT/(w+'G5-NATIVE-DELIVERY/round6/result.json')).read_bytes())
assert ref(w+'G5-DELIVERY-CHECK/round3/result.json')['sha256']=='57b417fb21d388d35dc6563b87367b39d9dc8af448432f608043ee5c8f9c10ca'
assert ref(w+'G5-NATIVE-DELIVERY/round6/result.json')['sha256']=='ba0146615cfae356544ba6e78b53982000843abdf1e0cc49c7d05e7f3478d7d8'
assert [x['criterion'] for x in consumer['criteria']]==state()['orchestration']['subtasks']['DELIVERY-CHECK']['baseline']['criteria']
assert [x['requirement'] for x in native['criteria']]==state()['orchestration']['subtasks']['NATIVE-DELIVERY']['baseline']['criteria']
refs={}
def collect(v):
 if isinstance(v,dict):
  if isinstance(v.get('path'),str) and isinstance(v.get('sha256'),str):refs[(v['path'],v['sha256'])]={'path':v['path'],'sha256':v['sha256']}
  for x in v.values():collect(x)
 elif isinstance(v,list):
  for x in v:collect(x)
for n in ['result','result-leaf','preservation-applicability','current-reader-result']:
 collect(json.loads((ROOT/(w+'G5-NATIVE-DELIVERY/round6/'+n+'.json')).read_bytes()))
for rr in refs.values():assert ref(rr['path'])==rr,rr
captured=native['current_admission']['snapshot'];assert ref(str((TASKDIR/'task.json').relative_to(ROOT)))['sha256']==captured['sha256']
ni=ref(save('native-delivery-r6-owner-inspection.json',{'status':'passed','result':ref(w+'G5-NATIVE-DELIVERY/round6/result.json'),'leaf':ref(w+'G5-NATIVE-DELIVERY/round6/result-leaf.json'),'reference_count':len(refs),'references':[rr for rr in refs.values() if rr['path']!=str((TASKDIR/'task.json').relative_to(ROOT))],'task_observation_captured':captured,'mismatches':[],'criteria':native['criteria'],
 'inspection':'Complete current driver and pure result, all four exact criteria, attribution/limits/remaining/terminal fields and preservation semantics read. Initial large result display truncated a middle segment, then every omitted semantic field reread explicitly. All current direct/preservation references including62delivery profile files rehashed. Current763 admission is distinct from retained676consumer subject. Pure runtime/qualification and public freshness pass, actual input closure excludes all3changedsharedpaths, zero native/process/producer attempts. Historical nineteen lifecycle tests retain exact source/AST applicability and limits, not new tests. No failed or stale input omitted.',
 'native':'Actual direct collaboration.list_agents confirms both exact native owners completed; native helper41924 and consumer50803 exited0, no open sessions or remaining writes. No worker restarted for bookkeeping.',
 'limits':native['limitations']}))
ci=ref(str((BASE/'delivery-consumer-r3-inspection.json').relative_to(ROOT)))
snapshots={};digests={}
for sid,label in [('DELIVERY-CHECK','consumer_review03'),('NATIVE-DELIVERY','delivery_review06')]:
 if sid=='NATIVE-DELIVERY':
  pages=[json.loads((BASE/('native-delivery-r6-manager-digest-page'+str(n)+'.json')).read_bytes()) for n in [0,6]]
  assert pages[0]['returned']==6 and pages[0]['remaining']==1 and pages[1]['offset']==6 and pages[1]['remaining']==0
  assert pages[0]['checkpoint']==pages[1]['checkpoint'] and pages[0]['total']==pages[1]['total']==7
  d={**pages[0],'items':pages[0]['items']+pages[1]['items'],'returned':7,'remaining':0,'manager_assembled_supported_pages':[ref(str((BASE/('native-delivery-r6-manager-digest-page'+str(n)+'.json')).relative_to(ROOT))) for n in [0,6]]}
 else:
  d=json.loads((BASE/(label+'-manager-digest.json')).read_bytes());assert d['remaining']==0
 save(label+'-manager-digest.json',d);digests[sid]=d
 for x in d['items']:
  assert ref(x['source']['path'])==x['source'] and json.loads((ROOT/x['source']['path']).read_bytes())['payload']==x['message']
 snapshot_path=BASE/('boards/'+sid+'/collaboration/snapshots/'+label+'.json')
 if snapshot_path.exists():
  payload=json.loads(snapshot_path.read_bytes())['payload']
  assert payload['selected']==[{'message_id':x['message']['message_id'],'source':x['source'],'targets':x['message']['targets']} for x in d['items']]
  assert payload['included']==len(d['items']) and payload['omitted_visible']==0
 else:
  out=collab('G5-POLICY-'+sid,'snapshot',{'operation_id':label,'selected_ids':[x['message']['message_id'] for x in d['items']]});save(label+'-snapshot-receipt.json',out)
 snapshots[sid]=ref(str(snapshot_path.relative_to(ROOT)))
def record(kind,data):
 out=event(kind,data,evidence=['Both actual current pure owner returns and full original criteria independently inspected; unchanged native/proof evidence retained with exact attribution.']);save('delivery-applicability-'+str(state()['revision'])+'-receipt.json',out)
def integrate(sid,aid,rd,result,ir,check_refs,criteria,limitations):
 folder=w+aid+'/round'+str(rd)+'/'
 artifact=aid+'-R'+str(rd)+'-RESULT';snapshot_id=aid+'-R'+str(rd)+'-SNAPSHOT';rid='G5-RESULT-'+sid+'-R'+str(rd)
 baseline=state()['orchestration']['subtasks'][sid]['digest']
 record('assignment.observe',{'assignment_id':aid,'receipt':{'tool':'collaboration.list_agents','result':{'agents':[{'agent_name':result['native_id'],'agent_status':'completed'}]}},'changes':[ref(folder+'result-leaf.json')]})
 record('artifact.register',{'artifact_id':artifact,'assignment_id':aid,'source_path':folder+'result-leaf.json'})
 record('artifact.register',{'artifact_id':snapshot_id,'assignment_id':'MANAGER-G5','source_path':snapshots[sid]['path']})
 record('result.record',{'result_id':rid,'assignment_id':aid,'baseline':baseline,'round':rd,'acceptance_id':None,'artifact_ids':[artifact],'changes':[],'checks':[ir,*check_refs],'limitations':limitations})
 record('subtask.verify',{'subtask_id':sid,'baseline':baseline,'round':rd,'result_id':rid,'acceptance_id':None,'artifacts':[artifact,snapshot_id],'criteria':criteria,'inspection':[ir]})
 rows=[]
 for x in digests[sid]['items']:
  for t in x['message']['targets'] or [None]:rows.append({'message_id':x['message']['message_id'],'target':t,'disposition':'addressed','owner':'MANAGER-G5','decision_kind':'verification','decision_id':sid,'evidence':[ir],'reason':'Exact historical finding and original owner remediation retained; genuine current pure applicability and source closure now verified. No repeated native/test or scientific acceptance inferred.'})
 assessed=collab('G5-POLICY-'+sid,'assess',{'subtask':sid,'assessments':rows});name='delivery-consumer-r3-manager-assessment.json' if sid=='DELIVERY-CHECK' else 'native-delivery-r6-manager-assessment.json';save(name,assessed);assert assessed['eligible'] and not assessed['pending']
 print(sid,'verified',state()['revision'],'inspection',ir,flush=True)
integrate('DELIVERY-CHECK','G5-DELIVERY-CHECK',3,consumer,ci,[consumer['current_pure_checks'],consumer['qualification_separation'],consumer['source_applicability'],consumer['criterion_record']],[{'criterion':x['criterion'],'evidence':x['finding']} for x in consumer['criteria']],consumer['limitations'])
assert state()['orchestration']['subtasks']['DELIVERY-CHECK']['verified'][-1]['result_id']=='G5-RESULT-DELIVERY-CHECK-R3'
ii=ref(save('native-delivery-r6-integration-inspection.json',{'status':'passed','native_owner_inspection':ni,'consumer_inspection':ci,'consumer_result':artifact_ref('G5-DELIVERY-CHECK-R3-RESULT'),'consumer_verification_revision':state()['revision'],'native_result':ref(w+'G5-NATIVE-DELIVERY/round6/result.json'),'criteria':native['criteria'],'integration':'Genuine independent current consumer admission, qualification-write exclusion and public retained delivery freshness now canonically verified. Same original delivery owner supplies current pure qualification/runtime/source and unchanged implementation/lifecycle applicability. Four original011criteria retain all last-good/family/draft/accepted gates. No new native operation, actual scientific pilot or nine-paper publication claimed.','limits':native['limitations']}))
integrate('NATIVE-DELIVERY','G5-NATIVE-DELIVERY',6,native,ii,[ni,native['current_pure_check'],native['preservation'],native['check_script'],native['check_log']],[{'criterion':x['requirement'],'evidence':x['disposition']+' Distinct current ConsumerR3 now verified; exact independent qualification separation and public retained reader passed with no native attempts.'} for x in native['criteria']],native['limitations'])
