from task_ops import *
sys.path[:0]=[str(ROOT/'.agents/skills/ontology/scripts'),str(ROOT/'.agents/skills/memory/scripts')]
from ontology_core import load_project
from ontology_semantic import search
from ontology_wiki import validate_links
from memory_core import load_record
post=OUT/'post-normalization';p=load_project(ROOT)
for name,q in [('conceptual','how to distinguish unresolved assumptions from recovery of general relativity'),('stable-id',p.namespace+'source-structure'),('exact-vocabulary','Source structure')]:
 path=post/('semantic-'+name+'.json')
 r=json.loads((ROOT/path).read_text()) if (ROOT/path).exists() else search(p,q,limit=5)
 if not (ROOT/path).exists():save(path,r)
 assert r['results'],r
 if name=='conceptual':assert r['semantic']['used'] is True
 else:assert r['semantic']['used'] is False and r['semantic']['status']=='exact_resolution_precedes_semantic'
 print(name,r['semantic']['status'],flush=True)
r=json.loads((ROOT/OUT/'final-wiki-memory-walk.json').read_text());links=json.loads((ROOT/'.sys4ai/ontology/links/memory-records.json').read_text())
for key in ['wiki_page','canonical_graph','selected_relationship_page','wiki_manifest','memory_links']:r[key]=ref(r[key]['path'])
r['wiki_link_validation']=validate_links(ROOT);assert r['wiki_link_validation']['valid']
for row in r['source_status']:assert ref(row['path'])['sha256']==row['sha256']
for w in r['walks']:
 assert w['association'] in links['associations'];note=load_record(ROOT,w['note']['path']);assert note['metadata']['state']=='active';assert ref(w['note']['path'])==w['note'];assert bool(note['evidence']['verified_current'])==w['verified_current']
 for src in w['sources_reopened']:assert ref(src['path'])['sha256']==src['sha256']
r['status']='passed';r['current_bindings']=ref('ONTOLOGY/bindings/bindings.jsonld');r['current_core_health']=ref(post/'health.json');save(post/'wiki-memory-walk.json',r);print('wiki/source and both active association walks passed')
