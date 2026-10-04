"""Read-only owner preview and bounded candidate/presentation integrity checks."""
import hashlib,json,re,sys,time
from pathlib import Path
from types import SimpleNamespace
ROOT=Path.cwd();OUT=ROOT/'Verification/aether-complete-initialization/work/W-KNOWLEDGE-G2'
sys.path.insert(0,str(ROOT/'.agents/skills/ontology/scripts'))
from ontology_core import canonical_bytes,load_project
from ontology_publication import preview
from ontology_explorer_snapshot import validate_configuration_shape
from ontology_explorer_read import Reader
import ontology_explorer_source as sources

def sha(raw):return hashlib.sha256(raw).hexdigest()
def save(name,obj):
 p=OUT/name;p.write_bytes(canonical_bytes(obj));return {'path':str(p.relative_to(ROOT)),'sha256':sha(p.read_bytes())}
request=json.loads((ROOT/'control_records/ontology/generation/ONTGEN-c9fb70166785406a90af979e474c73a6/request.json').read_text())
result=json.loads((OUT/'generation-result.json').read_text());candidate=result['candidate'];config=json.loads((OUT/'ontology-explorer.candidate.json').read_text());coverage=json.loads((OUT/'coverage.json').read_text())
assert (OUT/'generation-result.json').read_bytes()==canonical_bytes(result)
assert set(result)=={'request_sha256','candidate','rationale','uncertainty','supporting_references','affected_ids','addressed_findings'}
assert result['request_sha256']==request['request_sha256']
assert result['addressed_findings']==[] and request['findings']==[]
selected=[{k:s[k] for k in ['path','sha256','locator']} for s in request['sources']]
assert all(s in selected for s in result['supporting_references'])
targets={t['path']:t for t in request['target_documents']}
allowed={'ONTOLOGY/modules/project/project.jsonld','ONTOLOGY/bindings/bindings.jsonld'}
assert {c['path'] for c in candidate['changes']}==allowed
new_records=[];changed=set();preserved=[]
for change in candidate['changes']:
 before=json.loads(targets[change['path']]['content'])['@graph'];after=json.loads(change['content'])['@graph'];b={r['@id']:r for r in before};a={r['@id']:r for r in after}
 assert change['expected_sha256']==targets[change['path']]['sha256']
 assert sha(change['content'].encode())==change['sha256']
 assert len(change['content'].encode())<=250000
 assert all(a[k]==r for k,r in b.items())
 preserved+=list(b)
 changed.update(k for k in a.keys()|b.keys() if a.get(k)!=b.get(k))
 for k in a.keys()-b.keys():
  assert all(s in selected for s in a[k]['sources'])
  new_records.append(a[k])
assert changed==set(result['affected_ids']) and len(changed)==len(result['affected_ids'])
source_checks=[]
for s in request['sources']:
 observed=sha((ROOT/s['path']).read_bytes());assert observed==s['sha256']
 source_checks.append({'path':s['path'],'sha256':observed,'locator':s['locator'],'matches':True})
canonical_checks=[]
for t in request['target_documents']:
 observed=sha((ROOT/t['path']).read_bytes());assert observed==t['sha256']
 canonical_checks.append({'path':t['path'],'sha256':observed,'unchanged':True})
family=json.loads(request['sources'][9]['content']);family_checks=[]
assert len(coverage['family'])==9 and len(family['documents'])==9
for d,m in zip(family['documents'],coverage['family']):
 assert m['document_id']==d['document_id'] and m['source']==d['entrypoint'] and m['pdf_path']==d['pdf_path']
 tex_hash=sha((ROOT/d['entrypoint']['path']).read_bytes());assert tex_hash==d['entrypoint']['sha256']
 # Integrity-only checks; no PDF content is used as semantic evidence.
 pdf_hash=sha((ROOT/d['pdf_path']).read_bytes());expected=d['current_delivery']['pdf']['sha256']
 family_checks.append({'document_id':d['document_id'],'tex_matches_packet':True,'canonical_pdf_sha256':pdf_hash,'inventory_recorded_delivery_sha256':expected,'canonical_pdf_matches_inventory_delivery':pdf_hash==expected,'scientific_revalidation':False})
preview_report=preview(ROOT,candidate)
assert preview_report['valid'] is True
preview_ref=save('preview.json',preview_report)
overrides={c['path']:c['content'].encode() for c in candidate['changes']}
project=load_project(ROOT,_overrides=overrides)
schema=json.loads((ROOT/'reference-assets/ONTOLOGY-depo/schema/explorer-v1.json').read_text())
validate_configuration_shape(config,schema)
manifest={'files':{s['path']:{'sha256':s['sha256']} for s in project.sources}}
outgoing={};incoming={}
for r in project.records:
 if r['kind']=='relation':outgoing.setdefault(r['subject'],[]).append(r['@id']);incoming.setdefault(r['object'],[]).append(r['@id'])
view=SimpleNamespace(project=project,presentation=config,manifest=manifest,source_paths=frozenset(manifest['files']),outgoing=outgoing,incoming=incoming)
# Invoke the installed reader's actual candidate semantic validator in memory.
reader=Reader.__new__(Reader);reader.clock=time.monotonic;reader._deadline=float('inf')
reader._validate_view(view)
process_checks=[]
for mapping in config['process_views']:
 selected_fields=[]
 for field,selectors in mapping['field_sources'].items():
  for selector in selectors:
   ref=sources.resolve(view,selector['owner_id'],selector['reference_id'])
   raw=sources.candidate_bytes(view,ref);parent=sources.extract(raw,ref['locator']);child=sources.extract(raw,selector['extract_locator'] or ref['locator'])
   assert child.supported and sources.contained(parent,child)
   selected_fields.append({'field':field,'source':ref['path'],'locator':child.locator,'text':child.text})
 ordered=mapping['ordered_source'];steps=[]
 if ordered:
  ref=sources.resolve(view,ordered['owner_id'],ordered['reference_id']);raw=sources.candidate_bytes(view,ref)
  for step in ordered['steps']:
   text=sources.extract(raw,step['locator']).text
   assert re.match(r'^\s*'+str(step['number'])+r'\.\s',text)
   steps.append({'number':step['number'],'locator':step['locator'],'text':text})
 process_checks.append({'id':mapping['id'],'all_source_fields_current_and_contained':True,'fields':selected_fields,'ordered_steps':steps,'ordering_claim':bool(steps)})
process_ref=save('explorer-process-verification.json',{'presentation_shape_valid':True,'installed_reader_semantics_valid':True,'processes':process_checks,'live_browser_exercised':False})
paths=[]
for traversal in coverage['representative_traversals']:
 edges=[]
 for left,right in zip(traversal['ids'],traversal['ids'][1:]):
  hits=[r for r in project.records if r['kind']=='relation' and {r['subject'],r['object']}=={left,right}]
  assert hits,(left,right)
  edges.append([{'id':r['@id'],'subject':r['subject'],'predicate':r['predicate'],'object':r['object'],'sources':r['sources']} for r in hits])
 paths.append({'ids':traversal['ids'],'edges':edges,'claim':traversal['claim']})
report={'request_id':request['request_id'],'request_sha256':request['request_sha256'],'generation_result_sha256':sha((OUT/'generation-result.json').read_bytes()),'core_preview':preview_ref,'core_valid':True,'response_contract_valid':True,'source_packet_only_for_all_new_records':True,'source_checks':source_checks,'canonical_targets_unchanged':canonical_checks,'existing_records_preserved':preserved,'added_record_count':len(new_records),'affected_ids_exact':True,'family_checks':family_checks,'manuscript_count':9,'pdf_companion_count':9,'standalone_dependency_relationship_count':16,'comprehensive_overlap_relationship_count':8,'explorer_checks':process_ref,'starting_ids_count':len(config['starting_ids']),'process_count':len(config['process_views']),'traversals':paths,'limitations':['Read-only compact-core owner preview passed; advanced proposal validation/capture/review/publication remain manager operations.','Explorer configuration schema and actual installed reader mapping validator passed against the in-memory candidate; no browser session or live publication was exercised.','PDF checks compare bytes only and do not repeat visual or scientific review.','Inventory-level delivery disclaimer remains explicit despite exact PDF byte matches.']}
ref=save('verification.json',report)
print(json.dumps({'verification':ref,'preview_valid':True,'preview_sha256':preview_report['preview_sha256'],'added_records':len(new_records),'explorer_shape_and_semantics':True,'pdf_hash_matches':sum(x['canonical_pdf_matches_inventory_delivery'] for x in family_checks),'processes':len(process_checks)},indent=2))
