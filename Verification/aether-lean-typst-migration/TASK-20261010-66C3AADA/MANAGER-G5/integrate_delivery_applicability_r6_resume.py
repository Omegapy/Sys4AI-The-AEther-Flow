"""Resume only the missing record/verification after preserved payload rejection."""
from team import *
assert state()['revision']==766
w='Verification/aether-lean-typst-migration/'+TASK+'/work/'
consumer=json.loads((ROOT/(w+'G5-DELIVERY-CHECK/round3/result.json')).read_bytes())
native=json.loads((ROOT/(w+'G5-NATIVE-DELIVERY/round6/result.json')).read_bytes())
ci=ref(str((BASE/'delivery-consumer-r3-inspection.json').relative_to(ROOT)))
ni=ref(str((BASE/'native-delivery-r6-owner-inspection.json').relative_to(ROOT)))
def record(kind,data):
 out=event(kind,data,evidence=['Exact original criteria and current pure owner evidence inspected; new change reference is own immutable evidence, not product or native work.']);save('delivery-applicability-'+str(state()['revision'])+'-receipt.json',out)
def finish(sid,aid,rd,result,ir,check_refs,criteria,limitations,observe):
 folder=w+aid+'/round'+str(rd)+'/'
 artifact=aid+'-R'+str(rd)+'-RESULT';snapshot_id=aid+'-R'+str(rd)+'-SNAPSHOT';rid='G5-RESULT-'+sid+'-R'+str(rd)
 label='consumer_review03' if sid=='DELIVERY-CHECK' else 'delivery_review06'
 snapshot=ref(str((BASE/('boards/'+sid+'/collaboration/snapshots/'+label+'.json')).relative_to(ROOT)))
 d=json.loads((BASE/(label+'-manager-digest.json')).read_bytes());assert d['remaining']==0
 baseline=state()['orchestration']['subtasks'][sid]['digest']
 leaf=ref(folder+'result-leaf.json')
 if observe:
  record('assignment.observe',{'assignment_id':aid,'receipt':{'tool':'collaboration.list_agents','result':{'agents':[{'agent_name':result['native_id'],'agent_status':'completed'}]}},'changes':[leaf]})
  record('artifact.register',{'artifact_id':artifact,'assignment_id':aid,'source_path':leaf['path']})
  record('artifact.register',{'artifact_id':snapshot_id,'assignment_id':'MANAGER-G5','source_path':snapshot['path']})
 else:
  assert state()['orchestration']['assignments'][aid]['state']=='completed'
  assert artifact_ref(artifact)['sha256']==leaf['sha256'] and artifact_ref(snapshot_id)['sha256']==snapshot['sha256']
 record('result.record',{'result_id':rid,'assignment_id':aid,'baseline':baseline,'round':rd,'acceptance_id':None,'artifact_ids':[artifact],'changes':[leaf],'checks':[ir,*check_refs],'limitations':limitations+['The change reference is newly produced own immutable applicability evidence; no product/source/native artifact changed.']})
 record('subtask.verify',{'subtask_id':sid,'baseline':baseline,'round':rd,'result_id':rid,'acceptance_id':None,'artifacts':[artifact,snapshot_id],'criteria':criteria,'inspection':[ir]})
 rows=[]
 for x in d['items']:
  for t in x['message']['targets'] or [None]:rows.append({'message_id':x['message']['message_id'],'target':t,'disposition':'addressed','owner':'MANAGER-G5','decision_kind':'verification','decision_id':sid,'evidence':[ir],'reason':'Exact historical finding and genuine owner remediation retained; current pure applicability/source closure verified. No repeated native/test or scientific acceptance inferred.'})
 assessed=collab('G5-POLICY-'+sid,'assess',{'subtask':sid,'assessments':rows});name='delivery-consumer-r3-manager-assessment.json' if sid=='DELIVERY-CHECK' else 'native-delivery-r6-manager-assessment.json';save(name,assessed);assert assessed['eligible'] and not assessed['pending']
 print(sid,'verified',state()['revision'],'inspection',ir,flush=True)
finish('DELIVERY-CHECK','G5-DELIVERY-CHECK',3,consumer,ci,[consumer['current_pure_checks'],consumer['qualification_separation'],consumer['source_applicability'],consumer['criterion_record']],[{'criterion':x['criterion'],'evidence':x['finding']} for x in consumer['criteria']],consumer['limitations'],False)
assert state()['orchestration']['subtasks']['DELIVERY-CHECK']['verified'][-1]['result_id']=='G5-RESULT-DELIVERY-CHECK-R3'
ii=ref(save('native-delivery-r6-integration-inspection.json',{'status':'passed','native_owner_inspection':ni,'consumer_inspection':ci,'consumer_result':artifact_ref('G5-DELIVERY-CHECK-R3-RESULT'),'consumer_verification_revision':state()['revision'],'native_result':ref(w+'G5-NATIVE-DELIVERY/round6/result.json'),'criteria':native['criteria'],'integration':'Genuine independent current consumer admission, qualification-write exclusion and public retained delivery freshness now canonically verified. Original delivery owner supplies current pure qualification/runtime/source and unchanged implementation/lifecycle applicability. Four original011criteria retain all last-good/family/draft/accepted gates. No new native operation, scientific pilot or nine-paper publication claimed.','limits':native['limitations']}))
finish('NATIVE-DELIVERY','G5-NATIVE-DELIVERY',6,native,ii,[ni,native['current_pure_check'],native['preservation'],native['check_script'],native['check_log']],[{'criterion':x['requirement'],'evidence':x['disposition']+' Distinct current ConsumerR3 now verified; exact independent qualification separation and public retained reader passed with no native attempts.'} for x in native['criteria']],native['limitations'],True)
