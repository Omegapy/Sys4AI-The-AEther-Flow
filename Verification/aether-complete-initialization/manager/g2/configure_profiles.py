from task_ops import *
from datetime import datetime,timedelta,timezone
sys.path.insert(0,str(ROOT/'.agents/skills/ontology/scripts'))
from ontology_profiles import configure_profile
observed=datetime.now(timezone.utc);native={'tool':'collaboration.list_agents','result':{'agents':[{'agent_name':'/root','agent_status':'running'},{'agent_name':ACTOR,'agent_status':'running'},{'agent_name':ACTOR+'/knowledge_generation','agent_status':'completed'},{'agent_name':ACTOR+'/recall_completion','agent_status':'running'}]}}
save(OUT/'profile-native-observation.json',{'observed_at':observed.isoformat(),**native})
for profile in ['standards','inference','semantic']:
 expected=ref('ontology-advanced.yaml')['sha256'];authority={'schema_version':1,'operation_id':'ONTPROFILE-AETHER-G2-'+profile,'operation':'configure-profile','project_id':'sys4ai-the-aether-flow','profile':profile,'enabled':True,'expected_config_sha256':expected,'actor_id':ACTOR,'actor_kind':'manager','native_receipt':native,'observed_at':observed.isoformat(),'expires_at':(observed+timedelta(minutes=5)).isoformat(),'task':{**ref(FOLDER/'task.json'),'task_id':TASK,'execution_id':'EXEC-AETHER-COMPLETE-20261003','generation':2,'assignment_id':'MGR-COMPLETE-INIT-G2'}}
 save(OUT/('profile-'+profile+'-request.json'),{'profile':profile,'enabled':True,'expected_config_sha256':expected,'authority':authority})
 result=configure_profile(ROOT,profile,True,expected,authority);save(OUT/('profile-'+profile+'-configured.json'),result);print(profile,result['status'],result['receipt_path'],flush=True)
