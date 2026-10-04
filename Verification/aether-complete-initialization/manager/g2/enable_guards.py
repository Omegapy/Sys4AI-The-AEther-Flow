from task_ops import *
from datetime import datetime,timedelta,timezone
sys.path.insert(0,str(ROOT/'.agents/skills/ontology/scripts'))
import ontology_guard_setup as gs
from ontology_core import canonical_bytes

def run(evidence,nativefile):
 native=json.loads((ROOT/nativefile).read_text());observed=datetime.fromisoformat(native.pop('observed_at'));assert (datetime.now(timezone.utc)-observed).total_seconds()<60
 preview=gs.preview_enablement(ROOT,operation_id='ONTGUARD-AETHER-G2-ENABLE',contract=ref('reference-assets/ONTOLOGY-depo/actions/contracts-v1.json'),repair=ref('reference-assets/ONTOLOGY-depo/actions/repair-v1.json'),verification=ref(evidence));save(OUT/'guard-enablement-preview.json',preview)
 changes=preview['payload']['changes'];grant={'schema_version':1,'operation':'guard-setup','preview_sha256':preview['preview_sha256'],'actor_id':ACTOR,'actor_kind':'manager','observed_at':observed.isoformat(),'expires_at':(observed+timedelta(minutes=5)).isoformat(),'native_receipt':native,'scope':[x['path'] for x in changes],'reviewed_records':[{k:x[k] for k in ['path','expected_sha256','sha256']} for x in changes],'task':{**ref(FOLDER/'task.json'),'task_id':TASK,'execution_id':'EXEC-AETHER-COMPLETE-20261003','generation':2,'assignment_id':'MGR-COMPLETE-INIT-G2'},'project_id':'sys4ai-the-aether-flow','config_sha256':ref('ontology.yaml')['sha256']};save(OUT/'guard-enablement-grant.json',grant)
 result=gs.apply(ROOT,preview,grant);save(OUT/'guard-enablement-result.json',result)
 reopened=[]
 for c in changes:
  actual=ref(c['path']);assert actual['sha256']==c['sha256'];reopened.append(actual)
 save(OUT/'guard-enablement-reopened.json',{'status':'complete','result':ref(OUT/'guard-enablement-result.json'),'reopened':reopened,'boundary':'Actual manager setup authority; fixture native identities remain synthetic; guarded production semantic publication follows separately.'});print(result.get('status'),result.keys())
if __name__=='__main__':run(sys.argv[1],sys.argv[2])
