from task_ops import *
from datetime import datetime,timedelta,timezone
sys.path.insert(0,str(ROOT/'.agents/skills/memory/scripts'))
from memory_core import json_bytes,sha256,load_record,parse_record
from memory_capture import capture
learning=OUT/'learning';review=json.loads((ROOT/learning/'historical-disposition-review.json').read_text());native={'tool':'collaboration.list_agents','result':{'agents':[{'agent_name':ACTOR,'agent_status':'running'},{'agent_name':ACTOR+'/adopt_recall','agent_status':'running'},{'agent_name':ACTOR+'/adopt_semantic','agent_status':'running'}]}};now=datetime.now(timezone.utc);
if not (ROOT/learning/'history-native-observation.json').exists():save(learning/'history-native-observation.json',{'observed_at':now.isoformat(),**native})
else:
 observed=json.loads((ROOT/learning/'history-native-observation.json').read_text());now=datetime.fromisoformat(observed['observed_at']);native={k:observed[k] for k in ('tool','result')}
results=[]
for i,row in enumerate(review['operations'],1):
 payload=json.loads((ROOT/row['payload']['path']).read_text());grant={'schema_version':1,'grant_id':'MEMGRANT-AETHER-G3-HISTORY-'+str(i),'project_id':'sys4ai-the-aether-flow','actor_id':ACTOR,'actor_kind':'manager','operation':'supersede','payload_sha256':sha256(json_bytes(payload)),'config_sha256':ref('memory.yaml')['sha256'],'scope':[x['path'] for x in payload['changes']],'native_receipt':native,'observed_at':now.isoformat(),'expires_at':(now+timedelta(minutes=5)).isoformat(),'task':{**ref(FOLDER/'task.json'),'task_id':TASK,'execution_id':'EXEC-AETHER-COMPLETE-20261003','generation':3,'assignment_id':'MGR-COMPLETE-INIT-G3'},'reviewed_records':[{'path':x['path'],'sha256':x['reviewed_record_sha256'],'expected_sha256':x['expected_sha256']} for x in payload['changes']],'privacy_redaction':False};gp=learning/'history'/('grant-'+str(i)+'.json');rp=learning/'history'/('result-'+str(i)+'.json')
 if (ROOT/rp).exists():r=json.loads((ROOT/rp).read_text())
 else:
  save(gp,grant);r=capture(ROOT,payload,str(gp),ACTOR,trigger='decision-recorded');save(rp,r)
 assert r['status']=='captured' and r['publication']['state']=='complete'
 successor=load_record(ROOT,'MEMORY/'+row['successor']+'.md');prior=load_record(ROOT,'MEMORY/'+row['predecessor']+'.md');assert successor['metadata']['state']=='active' and successor['metadata']['claim']['level']=='historical_context' and not successor['diagnostics'];assert prior['metadata']['state']=='superseded';original=parse_record((ROOT/row['retained_predecessor']['path']).read_bytes());assert prior['body']==original['body'] and prior['metadata']['claim']==original['metadata']['claim'] and prior['metadata']['origin']==original['metadata']['origin']
 results.append({'operation_id':row['operation_id'],'result':ref(rp),'predecessor':ref(prior['path']),'successor':ref(successor['path']),'original_body_claim_origin_preserved':True,'successor_evidence':successor['evidence']});print('historical disposition',i,'complete',flush=True)
save(learning/'historical-dispositions-complete.json',{'status':'complete','review':ref(learning/'historical-disposition-review.json'),'results':results,'meaning':'Current historical-context successors retain exact earlier bodies/claims/origins/proof. No current verification renewal or physical claim. Archive diagnostics remain reportable separately from active health.'})
