from task_ops import *
from datetime import datetime,timedelta,timezone
import time
sys.path.insert(0,str(ROOT/'.agents/skills/memory/scripts'))
from memory_core import load_config
from memory_maintenance import reindex_payload,reindex
from basic_memory_projection import digest,canonical_json
from basic_memory_adapter import query,health
from memory_search import search

def snapshot(runtime=False):
 paths=set()
 for raw in ('SOUL.md','AGENTS.md','ROLE.md','SPECS.md','README.md','memory.yaml','project.json','MEMORY','.agents/skills/memory','reference-assets/MEMORY-depo','docs','Research','aether-flow-ontology'):
  base=ROOT/raw;paths.update(p for p in (base.rglob('*') if base.is_dir() else [base]) if p.is_file() and '__pycache__' not in p.parts)
 if runtime:paths.update(p for p in (ROOT/'.sys4ai/memory').rglob('*') if p.is_file())
 return {str(p.relative_to(ROOT)):{'sha256':hashlib.file_digest(p.open('rb'),'sha256').hexdigest(),'mtime_ns':p.stat().st_mtime_ns,'bytes':p.stat().st_size} for p in sorted(paths)}
def rebuild(label):
 payload=reindex_payload(ROOT);native=json.loads((ROOT/OUT/'memory-native-observation.json').read_text());observed=datetime.fromisoformat(native['observed_at']);config=load_config(ROOT)
 grant={'schema_version':1,'grant_id':label,'project_id':config['project']['id'],'actor_id':ACTOR,'actor_kind':'manager','operation':'reindex','payload_sha256':digest(canonical_json(payload)),'config_sha256':ref('memory.yaml')['sha256'],'scope':payload['paths'],'native_receipt':{'tool':native['tool'],'result':native['result']},'observed_at':native['observed_at'],'expires_at':(observed+timedelta(minutes=5)).isoformat(),'task':{**ref(FOLDER/'task.json'),'task_id':TASK,'execution_id':'EXEC-AETHER-COMPLETE-20261003','generation':3,'assignment_id':'MGR-COMPLETE-INIT-G3'},'reviewed_records':[],'privacy_redaction':False}
 save(OUT/(label+'-payload.json'),payload);p=OUT/(label+'-grant.json');save(p,grant);start=time.monotonic();result=reindex(ROOT,grant_file=str(p),actor=ACTOR,expected_payload_sha256=grant['payload_sha256']);result['parent_seconds']=time.monotonic()-start;save(OUT/(label+'-result.json'),result);return result

