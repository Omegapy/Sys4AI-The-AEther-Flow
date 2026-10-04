from task_ops import *
from types import SimpleNamespace
import time
sys.path.insert(0,str(ROOT/'.agents/skills/ontology/scripts'))
from ontology_core import load_project,atomic_write
from ontology_explorer_snapshot import validate_configuration_shape
from ontology_explorer_read import Reader
candidate='Verification/aether-complete-initialization/work/W-KNOWLEDGE-G2/ontology-explorer.candidate.json'
assert ref(candidate)['sha256']=='c4c896f813d89196d88523e18519578e96bda84eda744ef5bba4f01285c0de26'
config=json.loads((ROOT/candidate).read_text());project=load_project(ROOT)
validate_configuration_shape(config,json.loads((ROOT/'reference-assets/ONTOLOGY-depo/schema/explorer-v1.json').read_text()))
manifest={'files':{s['path']:{'sha256':s['sha256']} for s in project.sources}};outgoing={};incoming={}
for r in project.records:
 if r['kind']=='relation':outgoing.setdefault(r['subject'],[]).append(r['@id']);incoming.setdefault(r['object'],[]).append(r['@id'])
view=SimpleNamespace(project=project,presentation=config,manifest=manifest,source_paths=frozenset(manifest['files']),outgoing=outgoing,incoming=incoming)
reader=Reader.__new__(Reader);reader.clock=time.monotonic;reader._deadline=float('inf');reader._validate_view(view)
assert not (ROOT/'ontology-explorer.yaml').exists()
atomic_write(ROOT,'ontology-explorer.yaml',(ROOT/candidate).read_bytes(),None)
save(OUT/'explorer-adoption.json',{'status':'complete','source':ref(candidate),'target':ref('ontology-explorer.yaml'),'before':None,'schema_valid':True,'installed_reader_semantics_valid':True,'published_project':ref('ONTOLOGY/modules/project/project.jsonld'),'starting_entries':len(config['starting_ids']),'processes':len(config['process_views']),'authority':'Current manager scoped project presentation configuration; reviewed worker candidate and live published graph.'})
print('Explorer adopted')
