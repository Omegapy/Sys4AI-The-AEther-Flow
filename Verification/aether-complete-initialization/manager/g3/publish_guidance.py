from task_ops import *
from datetime import datetime,timedelta,timezone
sys.path.insert(0,str(ROOT/'.agents/skills/ontology/scripts'))
from ontology_proposals import open_proposal
from ontology_authority import review_binding
from ontology_proposal_validation import publish_revision
from ontology_core import sha256,canonical_bytes
pid='ONTPROP-b4ff79acfab64fa0970d93fa4c35d180';current=open_proposal(ROOT,pid);c=current['revision']['candidate'];now=datetime.now(timezone.utc)
native={'tool':'collaboration.list_agents','result':{'agents':[{'agent_name':'/root','agent_status':'running'},{'agent_name':ACTOR,'agent_status':'running'},{'agent_name':ACTOR+'/adopt_semantic','agent_status':'completed'},{'agent_name':ACTOR+'/adopt_recall','agent_status':'completed'}]}}
save(OUT/'guidance-current-publish-native.json',{'observed_at':now.isoformat(),**native})
grant={'schema_version':2,'grant_id':'ONTGRANT-AETHER-G3-GUIDANCE-003','project_id':'sys4ai-the-aether-flow','actor_id':ACTOR,'actor_kind':'manager','operation':'publish','payload_sha256':sha256(canonical_bytes(c)),'preview_sha256':current['validation']['preview']['preview_sha256'],'config_sha256':ref('ontology.yaml')['sha256'],'scope':[x['path'] for x in c['changes']],'native_receipt':native,'observed_at':now.isoformat(),'expires_at':(now+timedelta(minutes=5)).isoformat(),'task':{**ref(FOLDER/'task.json'),'task_id':TASK,'execution_id':'EXEC-AETHER-COMPLETE-20261003','generation':3,'assignment_id':'MGR-COMPLETE-INIT-G3'},'reviewed_records':[{k:x[k] for k in ['path','sha256','expected_sha256']} for x in c['changes']],'advanced_config_sha256':ref('ontology-advanced.yaml')['sha256'],'proposal_review':review_binding(current)}
save(OUT/'guidance-current-publish-grant.json',grant)
r=publish_revision(ROOT,pid,grant,expected_revision=1,expected_review_sha256=current['head']['review_sha256']);save(OUT/'guidance-current-published.json',r)
assert r['status']=='published';assert all(x['matches_candidate'] for x in r['reopened']);print(r['status'],r['reopened'])
