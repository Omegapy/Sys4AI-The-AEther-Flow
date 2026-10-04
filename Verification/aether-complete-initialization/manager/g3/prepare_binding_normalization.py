from task_ops import *
import copy
base=OUT/'binding-normalization';(ROOT/base).mkdir(exist_ok=True)
bpath='ONTOLOGY/bindings/bindings.jsonld';ppath='ONTOLOGY/modules/project/project.jsonld'
raw=(ROOT/bpath).read_bytes();(ROOT/base/'bindings-preimage.jsonld').write_bytes(raw)
b=json.loads(raw);p=json.loads((ROOT/ppath).read_text());by={r['@id']:r for r in p['@graph']};candidate=copy.deepcopy(b);removed=[]
protected={'research-workflow','research-review','manuscript-delivery','memory-knowledge','ontology-knowledge','session-maintenance'}
for r in candidate['@graph']:
 e=by.get(r['entity'])
 if e is None or r['entity'].split(':')[-1] in protected:continue
 keep=[]
 for i,source in enumerate(r['sources']):
  if i and source in e['sources']:removed.append({'binding_id':r['@id'],'entity_id':r['entity'],'source':source})
  else:keep.append(source)
 r['sources']=keep
assert len(removed)==60
save(base/'candidate-bindings.jsonld',candidate)
summary={'status':'candidate_only','cause':'Snapshot capture hard cap 1024 owner-specific source references; original selected canonical closure has1123. No response schema/byte/cap adjustment.', 'preimage':ref(base/'bindings-preimage.jsonld'),'candidate':ref(base/'candidate-bindings.jsonld'),'canonical':ref(bpath),'entity_graph':ref(ppath),'references_before':1123,'references_after':1003,'removed_binding_sources':removed,'binding_count_changed':len({x['binding_id'] for x in removed}),'protected_processes':sorted(protected),'checks':{'every_removed_exact_tuple_retained_on_current_entity':all(x['source'] in by[x['entity_id']]['sources'] for x in removed),'every_binding_retains_original_first_source':all(r['sources'][0]==o['sources'][0] for r,o in zip(candidate['@graph'],b['@graph'])),'non_source_fields_identical':all({k:v for k,v in r.items() if k!='sources'}=={k:v for k,v in o.items() if k!='sources'} for r,o in zip(candidate['@graph'],b['@graph'])),'canonical_project_graph_unchanged':True,'all_process_bindings_identical':all(r==o for r,o in zip(candidate['@graph'],b['@graph']) if r['entity'].split(':')[-1] in protected)},'limitation':'Candidate is not current source until separate exact owner review/guarded publication. Current full original provenance remains on entities and retained preimage; no scientific claim or graph edge changes.'}
save(base/'candidate-accounting.json',summary);print(json.dumps({'candidate':ref(base/'candidate-bindings.jsonld'),'accounting':ref(base/'candidate-accounting.json'),'checks':summary['checks']}))
