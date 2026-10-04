"""Bounded candidate provenance and actual installed-reader fixture inspection."""
from pathlib import Path
import copy, datetime, hashlib, json, re, shutil, sys, time
sys.dont_write_bytecode=True
ROOT=Path.cwd();OUT=ROOT/'Verification/aether-complete-initialization/work/W-ADOPT-KNOWLEDGE-G3';FIX=OUT/'normalization-fixture-r2'
MAN=ROOT/'Verification/aether-complete-initialization/manager/g3/binding-normalization';SCRIPTS=ROOT/'.agents/skills/ontology/scripts'
sys.path.insert(0,str(SCRIPTS))
from ontology_core import load_project,check_locator
from ontology_explorer_snapshot import VerifiedPackage
import ontology_explorer_read as ordinary
sha=lambda b:hashlib.sha256(b).hexdigest()
read=lambda p:json.loads(Path(p).read_text())
ref=lambda p:{'path':str(Path(p).relative_to(ROOT)),'sha256':sha(Path(p).read_bytes())}
def save(name,data):
 p=OUT/name;p.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n');return ref(p)
account=read(MAN/'candidate-accounting.json');candidate=read(MAN/'candidate-bindings.jsonld');before=read(MAN/'bindings-preimage.jsonld')
for r in [account['candidate'],account['preimage'],account['entity_graph'],account['canonical']]:assert sha((ROOT/r['path']).read_bytes())==r['sha256'],r
project=load_project(ROOT);byid=project.by_id;records=project.records
old={r['@id']:r for r in before['@graph']};new={r['@id']:r for r in candidate['@graph']};assert old.keys()==new.keys()
config=read(ROOT/'ontology-explorer.yaml');process_ids={r['id'] for r in config['process_views']};removals=[];changes=[]
for rid,b in old.items():
 a=new[rid];remaining=copy.deepcopy(a);remaining['sources']=b['sources'];assert remaining==b
 assert a['sources'][0]==b['sources'][0]
 assert all(s in b['sources'] for s in a['sources'])
 removed=[s for s in b['sources'] if s not in a['sources']]
 if b['entity'] in process_ids:assert b==a
 if removed:
  changes.append(rid)
  for s in removed:
   entity=byid[b['entity']];assert s in entity['sources'];assert sha((ROOT/s['path']).read_bytes())==s['sha256'];check_locator((ROOT/s['path']).read_bytes(),s['locator'])
   removals.append({'binding':rid,'entity':b['entity'],'source':s,'retained_exactly_on_entity':True})
assert len(changes)==35 and len(removals)==60
canonical_rows=[new.get(r['@id'],r) for r in records]
def source_identity_count(rows):
 ids=set()
 for r in rows:
  for s in r.get('sources',[]):
   obj=dict(owner_id=r['@id'],binding_id=None,path=s['path'],locator=s['locator'],recorded_sha256=s['sha256'])
   ids.add(sha(ordinary.canonical_bytes(obj)))
   if r['kind']=='binding':ids.add(sha(ordinary.canonical_bytes({**obj,'owner_id':r['entity'],'binding_id':r['@id']})))
 return len(ids)
assert source_identity_count(records)==1123 and source_identity_count(canonical_rows)==1003
# Equal exact source tuples per entity, disregarding redundant binding projection identity.
def source_union(rows):
 values={}
 for r in rows:
  owner=r.get('entity',r['@id']) if r['kind']=='binding' else r['@id']
  values.setdefault(owner,set()).update((s['path'],s['sha256'],s['locator']) for s in r.get('sources',[]))
 return values
assert source_union(records)==source_union(canonical_rows)
assert all(a==b for a,b in zip(records,canonical_rows) if a['kind']!='binding')
# Copy only declared immutable input closure, preserving absent selected paths.
assert not FIX.exists(),'Keep prior fixture evidence; use a fresh explicit candidate revision.'
FIX.mkdir()
cfg=read(ROOT/'ontology.yaml');paths={'ontology.yaml','ontology-explorer.yaml','project.json',cfg['context']['path']}
paths.update(cfg['project_files']+cfg['binding_files']+cfg.get('competency_files',[])+cfg['source_allowlist'])
for m in cfg['modules']:
 mp=ROOT/m['path'];paths.update(str(p.relative_to(ROOT)) for p in mp.rglob('*') if p.is_file())
for base in ['control_records/ontology/intents','control_records/ontology/receipts','control_records/ontology/recovery','control_records/ontology/integrations/intents','control_records/ontology/integrations/receipts','control_records/ontology/integrations/recovery']:
 paths.update(str(p.relative_to(ROOT)) for p in (ROOT/base).glob('*.json'))
input_refs=[]
for rel in sorted(paths):
 p=ROOT/rel
 if not p.exists():continue
 assert p.is_file() and not p.is_symlink()
 dest=FIX/rel;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,dest);input_refs.append({'path':rel,'sha256':sha(p.read_bytes()),'mtime_ns':p.stat().st_mtime_ns})
# The disposable fixture grants no authority and contains no fabricated owner receipt.
def new_reader():
 package=VerifiedPackage(SCRIPTS,{'schema':ROOT/'reference-assets/ONTOLOGY-depo/schema/explorer-v1.json'},allowed_modules=ordinary.READ_CLOSURE)
 mod=package.load('ontology_explorer_read');snap=package.load('ontology_explorer_snapshot');store=snap.SnapshotStore(FIX,package)
 reader=mod.Reader(store,service_instance='1'*32,build_id='2'*64,schema_sha256=sha(package.member_bytes['schema']),service_secret=b'x'*32)
 return package,mod,store,reader
package,mod,store,reader=new_reader()
request={'schema_version':1,'request_id':'normalization-before','code_epoch':package.code_epoch,'snapshot':None,'params':{'refresh':False}}
try:
 reader.read('context',request,session_scope='3'*32)
 raise AssertionError('Unnormalized fixture unexpectedly passed hard cap')
except reader.error_type as e:
 assert e.code=='resource_limit';before_failure={'operation':'context','error':e.code,'source_references':1123,'hard_cap':1024,'stage':'SnapshotStore source-reference collection before context response'}
finally:store.close()
(FIX/'ONTOLOGY/bindings/bindings.jsonld').write_bytes((MAN/'candidate-bindings.jsonld').read_bytes())
package,mod,store,reader=new_reader();snapshot=None;responses=[]
def call(op,params,label):
 global snapshot
 request={'schema_version':1,'request_id':'normalization-v2','code_epoch':package.code_epoch,'snapshot':snapshot,'params':params};started=time.monotonic()
 response=reader.read(op,request,session_scope='3'*32)
 assert mod.validate(response,op.title()+'Response',reader.schema)
 assert len(mod.compact(response))<=response['limits']['bytes']
 item={'label':label,'operation':op,'status':response['status'],'elapsed_seconds':round(time.monotonic()-started,5),'response_bytes':len(mod.compact(response)),'limit_bytes':response['limits']['bytes'],'page':response['page'],'coverage':response['coverage'],'diagnostics':response['diagnostics']}
 responses.append(item)
 return response
try:
 context=call('context',{'refresh':False},'candidate context');snapshot=context['snapshot'];assert context['status']=='ok'
 assert len(context['data']['starting_points'])==12 and len(context['data']['process_ids'])==6
 context_ref=save('normalization-context-response.json',context)
 # Same live production presentation and policy bytes, no limits provided/changed.
 assert read(FIX/'ontology-explorer.yaml')==config and config['limits']=={}
 assert reader.policy(store.current)['response_bytes']==32000
 search=call('search',{'query':'source manifold','category':None,'lifecycles':['approved'],'fact_kinds':['asserted'],'sort':'relevance','limit':20,'cursor':None},'source manifold search')
 assert search['page']['returned']>0
 source_id='urn:sys4ai:ontology:project:sys4ai-the-aether-flow:source-manifold'
 header=call('entry',{'id':source_id,'section':'header','cursor':None},'source manifold entry');assert header['data']['header']['id']==source_id
 definition=call('entry',{'id':source_id,'section':'definition','cursor':None},'source manifold definition');assert 'smooth four-dimensional' in ''.join(c['text'] for c in definition['data']['chunks'])
 graph={'id':source_id,'direction':'both','predicate_ids':[],'lifecycles':['approved'],'fact_kinds':['asserted'],'limit':20,'cursor':None}
 relationships=call('relationships',graph,'source manifold relationships');assert relationships['page']['returned']>0
 neighborhood=call('neighborhood',{**graph,'node_limit':20},'source manifold map');assert neighborhood['data']['nodes']
 entry_sources=call('entry',{'id':source_id,'section':'sources','cursor':None},'source manifold references');refs=entry_sources['data']['references'];assert refs
 source_result=call('source',{'owner_id':source_id,'reference_id':refs[0]['reference_id'],'cursor':None},'current selected source preview');assert source_result['status'] in ['ok','incomplete']
 # Every process selector is validated and extracted through the actual private source module.
 src=package.load('ontology_explorer_source');selector_checks=[]
 for mapping in config['process_views']:
  for field,selectors in mapping['field_sources'].items():
   for sel in selectors:
    r=src.resolve(store.current,sel['owner_id'],sel['reference_id']);assert r['source_state']=='current';raw=src.candidate_bytes(store.current,r)
    parent=src.extract(raw,r['locator']);child=src.extract(raw,sel['extract_locator'] or r['locator']);assert child.supported and src.contained(parent,child)
    selector_checks.append({'process':mapping['id'],'field':field,'owner_id':sel['owner_id'],'reference_id':sel['reference_id'],'source':r['path'],'locator':child.locator,'current':True})
 process_checks=[]
 for mapping in config['process_views']:
  params={'id':mapping['id'],'section':'process','cursor':None};items=[];pages=[]
  for n in range(20):
   response=call('entry',params,'process '+mapping['id'].rsplit(':',1)[1]);pages.append(response);items.extend(response['data']['process_items'])
   cursor=response['page']['next_cursor']
   if cursor is None:break
   params={**params,'cursor':cursor}
  else:raise AssertionError('process continuation exceeded bounded20pages')
  text=''.join(i['text'] for i in items if i['kind']=='field' and i['name']=='purpose');assert text==store.current.project.by_id[mapping['id']]['definition']
  state=pages[0]['data']['process']['order_state'];steps=[i for i in items if i['kind']=='ordered_step'];expected='recorded' if mapping['ordered_source'] else 'missing';assert state==expected
  if mapping['ordered_source']:assert len(steps)==8
  process_checks.append({'id':mapping['id'],'order_state':state,'pages':len(pages),'items':len(items),'ordered_steps':len(steps),'purpose_matches':True,'response_refs':[save('normalization-process-'+mapping['id'].rsplit(':',1)[1]+f'-page{n+1}.json',r) for n,r in enumerate(pages)]})
 # All selected starting points open with current source state.
 for ident in config['starting_ids']:
  response=call('entry',{'id':ident,'section':'header','cursor':None},'starting entry '+ident.rsplit(':',1)[1]);assert response['data']['header']['id']==ident and response['data']['header']['source_state']=='current'
 # Reuse exact scientific graph/content evidence with current candidate source unions.
 coverage=read(ROOT/'Verification/aether-complete-initialization/work/W-KNOWLEDGE-G2/coverage.json');assert len(coverage['family'])==9 and len(coverage['concepts'])==23
 for m in coverage['family']:
  assert ordinary.thaw(store.current.project.by_id[m['ontology_id']])==byid[m['ontology_id']]
  assert sha((ROOT/m['pdf_path']).read_bytes())==m['recorded_delivery_pdf']['sha256']
 for c in coverage['concepts']:assert ordinary.thaw(store.current.project.by_id[c['id']])==byid[c['id']]
 result={'schema_version':1,'status':'passed','candidate':ref(MAN/'candidate-bindings.jsonld'),'preimage':ref(MAN/'bindings-preimage.jsonld'),'accounting':ref(MAN/'candidate-accounting.json'),'original_result':ref(OUT/'result.json'),'source_reference_counts':{'before':1123,'after':1003,'hard_cap_unchanged':1024},'removed_tuples':removals,'changed_binding_ids':changes,'checks':{'all_exact_source_unions_per_entity_equal':True,'all_original_first_binding_sources_retained':True,'all_non_source_binding_fields_unchanged':True,'all_six_process_bindings_unchanged':True,'scientific_entities_and_edges_unchanged':True,'all_35_process_selectors_current':len(selector_checks)==35,'all_12_starting_entries_open':True,'all_nine_pdf_hashes_unchanged':True,'all_23_concept_records_unchanged':True},'before_failure_reproduced':before_failure,'context':context_ref,'reader_routes':responses,'processes':process_checks,'process_selector_checks':selector_checks,'fixture':{'root':str(FIX.relative_to(ROOT)),'input_refs':input_refs,'changed_fixture_file':'ONTOLOGY/bindings/bindings.jsonld','package_helpers':package.helpers,'schema_sha256':sha(package.member_bytes['schema']),'snapshot':snapshot,'source_reference_count':1003,'response_byte_cap':32000,'production_reader_limits_unchanged':True,'scope':'Actual installed SnapshotStore/Reader with copied exact canonical and source closure. Synthetic service/session identifiers stay inside fixture; no live browser or authenticated service claim. No root canonical, helper, configuration or journal writes.'},'limitations':['The original V1 report proved mapping validation but did not exercise full snapshot capture; that narrow result did not prove production context readiness.','This candidate removes redundant binding projections and therefore retires their binding-specific reference IDs; each exact provenance tuple remains available on the same entity, every first binding source remains, and all configured process selectors remain unchanged. Existing display snapshots must refresh after publication.','No new physics, source-corpus qualification, PDF rendering/all-page review, network service, canonical publication, guard-owner dispatch or actual browser session is performed by this worker.']}
finally:store.close()
for row in input_refs:
 p=ROOT/row['path'];assert sha(p.read_bytes())==row['sha256'] and p.stat().st_mtime_ns==row['mtime_ns'],row
result['root_input_preservation']={'files':len(input_refs),'bytes_and_mtimes_unchanged':True}
save('normalization-inspection-v2.json',result)
print(json.dumps({'status':'passed','references':result['source_reference_counts'],'routes':len(responses),'processes':len(process_checks),'selectors':len(selector_checks),'root_inputs_preserved':len(input_refs),'evidence':ref(OUT/'normalization-inspection-v2.json')},indent=2))
