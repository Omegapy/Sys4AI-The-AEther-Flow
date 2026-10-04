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
 grant={'schema_version':1,'grant_id':label,'project_id':config['project']['id'],'actor_id':ACTOR,'actor_kind':'manager','operation':'reindex','payload_sha256':digest(canonical_json(payload)),'config_sha256':ref('memory.yaml')['sha256'],'scope':payload['paths'],'native_receipt':{'tool':native['tool'],'result':native['result']},'observed_at':native['observed_at'],'expires_at':(observed+timedelta(minutes=5)).isoformat(),'task':{**ref(FOLDER/'task.json'),'task_id':TASK,'execution_id':'EXEC-AETHER-COMPLETE-20261003','generation':2,'assignment_id':'MGR-COMPLETE-INIT-G2'},'reviewed_records':[],'privacy_redaction':False}
 save(OUT/(label+'-payload.json'),payload);p=OUT/(label+'-grant.json');save(p,grant);start=time.monotonic();result=reindex(ROOT,grant_file=str(p),actor=ACTOR,expected_payload_sha256=grant['payload_sha256']);result['parent_seconds']=time.monotonic()-start;save(OUT/(label+'-result.json'),result);return result

def main():
 isolated=json.loads((ROOT/OUT/'memory-isolated-assessment.json').read_text());assert all(isolated['checks'].values());assert isolated['adapter_sha256']==ref('.agents/skills/memory/scripts/basic_memory_adapter.py')['sha256'];config=load_config(ROOT);assert not config['backend']['enabled'] and not config['backend']['semantic_enabled'];before=snapshot();r={'schema_version':1,'observed_at':datetime.now(timezone.utc).isoformat(),'evidence_level':'actual-current-child-root-pilot','profile_sha256':ref('reference-assets/MEMORY-depo/profiles/basic-memory-v0.23.0.json')['sha256'],'adapter_sha256':isolated['adapter_sha256'],'config_sha256':ref('memory.yaml')['sha256'],'checks':{}}
 r['first_rebuild']=rebuild('root-memory-pilot-g2-001');print('first',r['first_rebuild']['status'],flush=True)
 r['second_rebuild']=rebuild('root-memory-pilot-g2-002');print('second',r['second_rebuild']['status'],flush=True)
 r['checks']['rebuilds_preserved_canonical']=snapshot()==before;read_before=snapshot(True);r['ordinary_disabled_health']=health(ROOT);r['ordinary_disabled_search']=search(ROOT,'Separate retained snapshot validation',mode='hybrid');r['queries']=[]
 cases=[('exact-note','Separate retained snapshot validation','MEMORY/MEM-20261003-4E82C0A6.md',['text','hybrid']),('conceptual-note','Distinguish old stored evidence from the current permission to modify a project Task','MEMORY/MEM-20261003-4E82C0A6.md',['vector','hybrid']),('exact-source','source-to-GR','README.md',['text','hybrid']),('absent-identifier','AETHER-ABSENT-9923847',None,['text'])]
 for name,phrase,expected,modes in cases:
  for mode in modes:
   result=query(ROOT,phrase,mode=mode,pilot=True);passed=result['available'] and (any(x['path']==expected for x in result['results']) if expected else not result['results']);r['queries'].append({'id':name,'query':phrase,'requested_mode':mode,'expected_path':expected,'result':result,'passed':passed});print(name,mode,passed,flush=True)
 try:query(ROOT,'invalid operation',mode='delete',pilot=True);r['checks']['writer_rejected']=False
 except Exception as e:r['checks']['writer_rejected']=getattr(e,'code',None)=='backend_query'
 wrong=json.loads(json.dumps(config));wrong['project']['id']='wrong-project';r['wrong_project']=query(ROOT,'source-to-GR',config=wrong,pilot=True);r['checks']['wrong_project_rejected']=not r['wrong_project']['available'];r['checks']['disabled_public_route_preserved']=r['ordinary_disabled_search']['mode']=='lexical' and not r['ordinary_disabled_health']['available'];r['checks']['queries_passed']=all(q['passed'] for q in r['queries']);r['checks']['read_bytes_and_mtimes_preserved']=snapshot(True)==read_before;r['checks']['canonical_preserved']=snapshot()==before;r['status']='passed' if all(r['checks'].values()) else 'failed';save(OUT/'memory-root-pilot.json',r);save(OUT/'memory-root-pilot-preservation.json',{'before':before,'after':snapshot(),'before_reads':read_before,'after_reads':snapshot(True)});print(r['status'],r['checks'],flush=True)
if __name__=='__main__':main()
