"""Evidence-only current-byte adoption inspection; no source or runtime writes."""
import copy, datetime, hashlib, json, re, sys, time
from pathlib import Path
from types import SimpleNamespace
ROOT=Path.cwd()
OUT=ROOT/'Verification/aether-complete-initialization/work/W-ADOPT-KNOWLEDGE-G3'
OLD=ROOT/'Verification/aether-complete-initialization/work/W-KNOWLEDGE-G2'
sys.dont_write_bytecode=True
sys.path.insert(0,str(ROOT/'.agents/skills/ontology/scripts'))
from ontology_core import load_project, check_locator
from ontology_explorer_snapshot import validate_configuration_shape
from ontology_explorer_read import Reader
import ontology_explorer_source as source_owner

def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def read(p): return json.loads(Path(p).read_text())
def ref(p):
 p=Path(p);return {'path':str(p.relative_to(ROOT)),'sha256':sha(p)}
def verify_ref(r):
 p=ROOT/r['path']; assert p.is_file(),r
 h=sha(p);assert h==r['sha256'],(r,h)
 return {**r,'current_match':True}
def sources_current(items):
 result=[]
 for s in items:
  verify_ref(s);check_locator((ROOT/s['path']).read_bytes(),s['locator'])
  result.append({**s,'current_match':True,'locator_valid':True})
 return result

prior=read(ROOT/'Verification/aether-complete-initialization/manager/g3/knowledge-prior-subtask.json')
original=read(OLD/'result.json');coverage=read(OLD/'coverage.json')
baseline=read(ROOT/'Tasks/Task-implement-aether-flow-complete-sys4ai-initialization-2026-10-03--F0EBF352/artifacts/orchestration/baseline_1ecf178cf4276fc060fabf9d40d6d0b1b3bbf5eaee1c748e84e9901cf2b18b9f.json')
assert prior['subtask']['baseline']['criteria']==baseline['criteria']
original_refs=[verify_ref(r) for r in original['outputs'].values()]
prior_manager_refs=[verify_ref(r) for v in prior['subtask']['verified'] for r in v['inspection']]
for r in baseline['inputs']:verify_ref(r)
request=read(ROOT/'control_records/ontology/generation/ONTGEN-c9fb70166785406a90af979e474c73a6/request.json')
assert original['request_sha256']==request['request_sha256']
source_refs=[{k:s[k] for k in ['path','sha256','locator']} for s in request['sources']]
source_checks=sources_current(source_refs)
project_path=ROOT/'ONTOLOGY/modules/project/project.jsonld';bindings_path=ROOT/'ONTOLOGY/bindings/bindings.jsonld';explorer_path=ROOT/'ontology-explorer.yaml'
assert project_path.read_bytes()==(OLD/'project.jsonld').read_bytes()
assert explorer_path.read_bytes()==(OLD/'ontology-explorer.candidate.json').read_bytes()
current=read(bindings_path);before=read(OLD/'bindings.jsonld')
a={r['@id']:r for r in before['@graph']};b={r['@id']:r for r in current['@graph']}
assert a.keys()==b.keys()
binding_changes=[]
for rid in b:
 if a[rid]==b[rid]:continue
 other=copy.deepcopy(b[rid]);other['sources']=a[rid]['sources'];assert other==a[rid]
 assert b[rid]['sources'][:len(a[rid]['sources'])]==a[rid]['sources']
 added=b[rid]['sources'][len(a[rid]['sources']):];assert added
 binding_changes.append({'id':rid,'change':'append_sources_only','added_sources':sources_current(added),'removed_sources':[]})
assert len(binding_changes)==5
assert {r['id'].rsplit(':',1)[1] for r in binding_changes}=={'binding-research-workflow','binding-research-review','binding-manuscript-delivery','binding-memory-knowledge','binding-ontology-knowledge'}
guidance=read(ROOT/'Verification/aether-complete-initialization/manager/g3/guidance-published-summary.json')
assert guidance['status']=='passed' and guidance['result_status']=='complete'
assert guidance['reopened'][0]['actual_sha256']==sha(bindings_path)
assert guidance['semantic_conformance']['semantic_status']=='conformant'
assert guidance['semantic_conformance']['lock_rechecked'] is True
assert guidance['owner_permission']['actor_id']=='/root/aether_complete_manager_g3'
verify_ref(guidance['raw_result']);verify_ref(guidance['request']);verify_ref(guidance['native_result']);verify_ref(guidance['validation'])
health_path=ROOT/'Verification/aether-complete-initialization/manager/g3/final-core-health.json';health=read(health_path)
assert health['aggregate']=='ready' and health['ready'] is True
iv=health['assessment']['input_versions'];health_checks=[]
for group in ['inputs','helpers']:
 for p,h in iv[group].items():
  selected=ROOT/p if group=='inputs' else ROOT/'.agents/skills/ontology/scripts'/p
  health_checks.append(verify_ref({'path':str(selected.relative_to(ROOT)),'sha256':h}))
for c in ['compile','build-wiki','link-memory']:
 assert health['assessment']['components'][c]=={'next_operation':None,'ready':True,'required':True,'status':'current'}
# Snapshot only exact relevant canonical, source, helper and companion files.
protected=set(r['path'] for r in source_checks+health_checks)|{str(p.relative_to(ROOT)) for p in [project_path,bindings_path,explorer_path]}
for m in coverage['family']:protected.add(m['pdf_path']);protected.add(m['recorded_delivery_pdf']['path']);protected.update(d['path'] for d in m['dependencies'])
state_before={p:{'sha256':sha(ROOT/p),'mtime_ns':(ROOT/p).stat().st_mtime_ns} for p in protected}
project=load_project(ROOT)
records={r['@id']:r for r in project.records}
family=[]
N='urn:sys4ai:ontology:project:sys4ai-the-aether-flow:'
relations=[r for r in project.records if r['kind']=='relation']
for m in coverage['family']:
 assert m['ontology_id'] in records and m['pdf_id'] in records
 assert records[m['ontology_id']]['definition']==m['role']
 verify_ref(m['source']);verify_ref(m['recorded_delivery_pdf'])
 assert sha(ROOT/m['pdf_path'])==m['recorded_delivery_pdf']['sha256']
 for d in m['dependencies']:verify_ref(d)
 edges=[r for r in relations if r['subject']==m['ontology_id']]
 assert any(r['predicate']==N+'manuscript-in-family' and r['object']==N+'manuscript-family' for r in edges)
 assert any(r['predicate']==N+'has-pdf-companion' and r['object']==m['pdf_id'] for r in edges)
 for eid in m['dependency_edges']:assert records[eid] in edges and records[eid]['predicate']==N+'build-requires'
 family.append({'document_id':m['document_id'],'manuscript_id':m['ontology_id'],'pdf_id':m['pdf_id'],'role':m['role'],'source':m['source'],'pdf':{'path':m['pdf_path'],'sha256':sha(ROOT/m['pdf_path'])},'recorded_delivery_matches':True,'dependency_edges':m['dependency_edges'],'sources':sources_current(m['sources'])})
assert len(family)==9
assert sum(len(m['dependency_edges']) for m in family)==16
assert len([r for r in relations if r['predicate']==N+'contains-scientific-content-of'])==8
concepts=[]
for m in coverage['concepts']:
 r=records[m['id']];assert r['scope_note']==m['status'];assert r['sources']==m['sources']
 concepts.append({'id':m['id'],'definition':r['definition'],'scope_note':r['scope_note'],'sources':sources_current(m['sources']),'linked_relation_ids':[e['@id'] for e in relations if m['id'] in [e['subject'],e['object']]]})
for key in ['verified-derivation','counterexample-to-entailment','scoped-obstruction','unresolved-search']:
 assert any(c['id']==N+key and c['linked_relation_ids'] for c in concepts)
traversals=[]
for t in coverage['representative_traversals']:
 edges=[]
 for i,(left,right) in enumerate(zip(t['ids'],t['ids'][1:])):
  matches=[r for r in relations if {r['subject'],r['object']}=={left,right}]
  assert matches
  direction,predicate=t['directions'][i].split(' ',1)
  assert any(r['predicate'].endswith(':'+predicate) and (r['subject']==left if direction=='outgoing' else r['object']==left) for r in matches)
  edges.append([{'id':r['@id'],'subject':r['subject'],'predicate':r['predicate'],'object':r['object'],'sources':sources_current(r['sources'])} for r in matches])
 traversals.append({**t,'edges':edges,'directions_verified':True})
config=read(explorer_path);validate_configuration_shape(config,read(ROOT/'reference-assets/ONTOLOGY-depo/schema/explorer-v1.json'))
assert config['project_id']=='sys4ai-the-aether-flow'
manifest={'files':{s['path']:{'sha256':s['sha256']} for s in project.sources}}
outgoing={};incoming={}
for r in relations:outgoing.setdefault(r['subject'],[]).append(r['@id']);incoming.setdefault(r['object'],[]).append(r['@id'])
view=SimpleNamespace(project=project,presentation=config,manifest=manifest,source_paths=frozenset(manifest['files']),outgoing=outgoing,incoming=incoming)
reader=Reader.__new__(Reader);reader.clock=time.monotonic;reader._deadline=float('inf');reader._validate_view(view)
processes=[]
for mapping in config['process_views']:
 fields=[]
 for field,selectors in mapping['field_sources'].items():
  for sel in selectors:
   r=source_owner.resolve(view,sel['owner_id'],sel['reference_id']);raw=source_owner.candidate_bytes(view,r)
   parent=source_owner.extract(raw,r['locator']);child=source_owner.extract(raw,sel['extract_locator'] or r['locator'])
   assert child.supported and source_owner.contained(parent,child)
   fields.append({'field':field,'owner_id':sel['owner_id'],'reference_id':sel['reference_id'],'source':r['path'],'sha256':r['recorded_sha256'],'source_state':r['source_state'],'locator':child.locator,'text':child.text})
 ordered=mapping['ordered_source'];steps=[]
 if ordered:
  r=source_owner.resolve(view,ordered['owner_id'],ordered['reference_id']);raw=source_owner.candidate_bytes(view,r)
  for step in ordered['steps']:
   text=source_owner.extract(raw,step['locator']).text;assert re.match(r'^\s*'+str(step['number'])+r'\.\s',text)
   steps.append({**step,'text':text})
 expected=next(p for p in coverage['processes'] if p['id']==mapping['id'])
 assert any(r['subject']==mapping['id'] and r['predicate'].endswith(':definedBy') and r['object']==expected['current_entry_id'] for r in relations)
 processes.append({'id':mapping['id'],'current_entry_id':expected['current_entry_id'],'owner_boundary':expected['scope'],'field_sources':fields,'ordered_steps':steps})
assert len(processes)==6 and sum(len(p['ordered_steps']) for p in processes)==8
assert len(config['starting_ids'])==12 and all(i in records for i in config['starting_ids'])
state_after={p:{'sha256':sha(ROOT/p),'mtime_ns':(ROOT/p).stat().st_mtime_ns} for p in protected}
assert state_before==state_after
report={'schema_version':1,'observed_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'assignment':'W-ADOPT-KNOWLEDGE-G3','native_id':'/root/aether_complete_manager_g3/adopt_knowledge','baseline_sha256':'1ecf178cf4276fc060fabf9d40d6d0b1b3bbf5eaee1c748e84e9901cf2b18b9f','status':'passed','original_producer':{'assignment':original['assignment_id'],'native_id':original['native_id'],'request_id':original['request_id'],'request_sha256':original['request_sha256'],'result':ref(OLD/'result.json'),'outputs_reopened':original_refs,'prior_manager_evidence_reopened':prior_manager_refs},'current_canonical':{'project':ref(project_path),'bindings':ref(bindings_path),'explorer':ref(explorer_path),'project_bytes_equal_original':True,'explorer_bytes_equal_original':True,'bindings_changes':binding_changes,'guidance_publication':ref(ROOT/'Verification/aether-complete-initialization/manager/g3/guidance-published-summary.json')},'source_checks':source_checks,'family':family,'concepts':concepts,'traversals':traversals,'explorer':{'schema_valid':True,'current_installed_reader_mapping_validation':True,'starting_ids':config['starting_ids'],'processes':processes,'live_browser_observed_by_this_worker':False},'core_health':{'receipt':ref(health_path),'components':health['assessment']['components'],'input_helper_refs_reopened':health_checks},'preservation':{'files':state_after,'byte_and_mtime_equal_before_after':True,'count':len(protected)},'verification_scope':'Fresh exact-byte/source-locator/relationship/presentation-map inspection using current installed read helpers. Original G2 preview/generation checks retain G2 provenance; no original production or scientific qualification is re-executed or reattributed.','limitations':original['limitations'][:5]+['The earlier proposal-only limit has been superseded only for actual published canonical/configuration bytes verified here. This worker neither publishes nor claims the manager/root live UI session, global operational completion, new all-page PDF observations or new scientific results.']}
(OUT/'adoption-inspection.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'status':report['status'],'family':len(family),'concepts':len(concepts),'traversals':len(traversals),'processes':len(processes),'starting_entries':len(config['starting_ids']),'binding_changes':len(binding_changes),'preserved_files':len(protected),'inspection':ref(OUT/'adoption-inspection.json')},indent=2))
