"""Read-only adoption inspection; writes only this assignment's evidence report."""
from pathlib import Path
import ast, datetime, difflib, hashlib, json
ROOT=Path.cwd()
OUT=ROOT/'Verification/aether-complete-initialization/work/W-ADOPT-SEMANTIC-G3'
OLD=ROOT/'Verification/aether-complete-initialization/work/W-SEMANTIC-SIZE-G2'
def digest(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def ref(p): return {'path':str(p.relative_to(ROOT)),'sha256':digest(p)}
contract_path=ROOT/'Verification/aether-complete-initialization/manager/g3/semantic-adoption-contract.json'
c=json.loads(contract_path.read_text()); prior=json.loads((ROOT/c['prior']['path']).read_text()); result=json.loads((OLD/'result.json').read_text())
refs=[]
def collect(x):
 if isinstance(x,dict):
  if isinstance(x.get('path'),str) and isinstance(x.get('sha256'),str): refs.append({'path':x['path'],'sha256':x['sha256']})
  for v in x.values(): collect(v)
 elif isinstance(x,list):
  for v in x: collect(v)
collect(result);collect(prior['results']);collect(prior['subtask']['verified']);refs += [ref(contract_path),c['baseline'],c['policy'],c['prior']]
unique={(r['path'],r['sha256']):r for r in refs}
checks=[]
for r in unique.values():
 p=ROOT/r['path'];actual=digest(p) if p.is_file() else None
 checks.append({**r,'actual_sha256':actual,'matches':actual==r['sha256']})
measurement=json.loads((OLD/'measurement.json').read_text()); preview_check=json.loads((OLD/'current-reader-verification.json').read_text())
a_raw=(OLD/'actual-index-compact.json').read_bytes();b_raw=(OLD/'actual-index-current-preview.json').read_bytes();a=json.loads(a_raw);b=json.loads(b_raw)
pretty=(json.dumps(a,sort_keys=True,ensure_ascii=False,indent=2)+'\n').encode()
# Reinspection of saved evidence only. No model, index reader, build or tests invoked.
compare={
 'saved_original':ref(OLD/'actual-index-compact.json'),'saved_preview':ref(OLD/'actual-index-current-preview.json'),
 'original_hash_matches_measurement':digest(OLD/'actual-index-compact.json')==measurement['actual_index_compact_sha256'],
 'preview_hash_matches_reader_receipt':digest(OLD/'actual-index-current-preview.json')==preview_check['sha256'],
 'saved_original_bytes':len(a_raw),'saved_preview_bytes':len(b_raw),'original_pretty_bytes':len(pretty),
 'row_count':len(a['rows']),'vector_components':sum(map(len,a['vectors'])),
 'saved_rows_unchanged':a['rows']==b['rows'],'saved_vectors_unchanged':a['vectors']==b['vectors'],
 'saved_float_hex_unchanged':all(x.hex()==y.hex() for u,v in zip(a['vectors'],b['vectors']) for x,y in zip(u,v)),
 'saved_values_equal_except_context':{k:v for k,v in a.items() if k!='context'}=={k:v for k,v in b.items() if k!='context'},
 'compact_under_unchanged_atomic_bound':len(a_raw)<=2_000_000 and len(b_raw)<=2_000_000,
 'original_pretty_exceeded_bound':len(pretty)>2_000_000,
 'scope':'Reopened retained generation2 payload bytes; not a new embedding, root build, or current reader acceptance.'}
current=ROOT/'.agents/skills/ontology/scripts/ontology_semantic.py'; before=OLD/'ontology_semantic.before.py'
functions=lambda p:{n.name:ast.dump(n,include_attributes=False) for n in ast.parse(p.read_text()).body if isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef))}
origfunc=functions(before);nowfunc=functions(current); changed=[n for n in sorted(set(origfunc)|set(nowfunc)) if origfunc.get(n)!=nowfunc.get(n)]
helper_drift=[]
for name,expected in b['context']['helpers'].items():
 p=ROOT/'.agents/skills/ontology/scripts'/name;actual=digest(p) if p.is_file() else None
 if actual!=expected: helper_drift.append({'path':str(p.relative_to(ROOT)),'retained_sha256':expected,'current_sha256':actual})
input_drift=[]
for name,expected in b['context']['inputs'].items():
 p=ROOT/name;actual=digest(p) if p.is_file() else None
 if actual!=expected:input_drift.append({'path':name,'retained_sha256':expected,'current_sha256':actual})
model=[]
for name,expected in a['runtime']['model']['files'].items():
 p=ROOT/a['runtime']['model']['directory']/name;actual=digest(p) if p.is_file() else None
 model.append({'path':str(p.relative_to(ROOT)),'expected_sha256':expected['sha256'],'actual_sha256':actual,'matches':actual==expected['sha256']})
core=ROOT/'.agents/skills/ontology/scripts/ontology_core.py'; worker=ROOT/'.agents/skills/ontology/scripts/ontology_semantic_worker.py'; lock=ROOT/'.agents/skills/ontology/requirements-semantic.txt'; profile=ROOT/'.agents/skills/ontology/profiles/semantic-v1.json'
root_index=ROOT/'.sys4ai/ontology/semantic/index-v1.json';ri=json.loads(root_index.read_text()) if root_index.exists() else None
root_helper_drift=[name for name,expected in ri['context']['helpers'].items() if digest(ROOT/'.agents/skills/ontology/scripts'/name)!=expected] if ri else []
report={'schema_version':1,'observed_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'assignment_id':c['assignment'],'generation':3,'subtask_id':c['subtask'],
 'inspection_scope':'Adoption of unchanged compact serialization repair, with retained generation2 execution evidence. No tests rerun and no root/runtime/configuration changes.',
 'original_producer':{'assignment_id':prior['assignment']['assignment_id'],'native_id':prior['assignment']['native_id'],'generation':2,'result':ref(OLD/'result.json'),'baseline':prior['assignment']['baseline'],'native_receipt':prior['assignment']['native_receipt']},
 'reference_checks':checks,'all_referenced_files_match':all(x['matches'] for x in checks),
 'static_source_inspection':{'current_helper':ref(current),'before_helper':ref(before),'current_test':ref(ROOT/'.agents/skills/ontology/tests/test_semantic_index.py'),'changed_function_names':changed,'only_build_index_changed':changed==['build_index'],'load_index_unchanged':origfunc['load_index']==nowfunc['load_index'],'core_unchanged_since_retained_reader_context':digest(core)==b['context']['helpers']['ontology_core.py'],'limits_preserved':[2000,8000,16000000,2000000],'mechanism':'One deterministic compact schema1 JSON byte string retains every value and is reused for length checks, expected-byte atomic_write and reported SHA256. Existing loader, complete corpus, source/model/config checks and limits are unchanged.'},
 'retained_matrix_reinspection':compare,'retained_tests':{'producer':prior['assignment']['native_id'],'command':result['checks']['semantic_index_tests']['command'],'evidence':ref(OLD/'focused-tests.log'),'passed':7,'rerun':False,'scope':'Generation2 deterministic fixtures use mocked embeddings/model metadata. Separate retained real offline model measurement and reader receipt establish the actual former corpus. No generation3 runtime or source-freeze readiness claimed.'},
 'runtime_input_checks':{'worker':ref(worker),'worker_matches':digest(worker)==a['runtime']['worker_sha256'],'requirements':ref(lock),'requirements_match':digest(lock)==a['runtime']['requirements_sha256'],'profile':ref(profile),'profile_matches':digest(profile)==a['runtime']['model']['profile_sha256'],'model_files':model,'current_environment_executed':False},
 'historical_context_limits':{'changed_helpers_since_retained_reader':helper_drift,'changed_inputs_since_retained_reader':input_drift,'current_companion_sha256':digest(ROOT/'ontology-advanced.yaml'),'retained_companion_sha256':b['companion_sha256'],'historical_reader_result_is_current_readiness':False,'reason':'Later owner/guard/configuration work changes full project context. Historical tests retain their actual inputs; the unchanged serialization code can be adopted separately.'},
 'root_index_observation':{'exists':ri is not None,'reference':ref(root_index) if ri else None,'bytes':root_index.stat().st_size if ri else None,'changed_helper_names':root_helper_drift,'current_ready_claim':False,'rebuilt_by_this_worker':False,'required_owner':'MGR-COMPLETE-INIT-G3 rebuilds after final source/configuration freeze and reopens current health and semantic query evidence.'},
 'manager_route':{'command':'.venv/bin/python -B .agents/skills/ontology/scripts/ontology.py --project-root "$PWD" build-semantic-index','after':'Final helper/configuration/canonical source freeze. Do not run during this adoption.','followup':'Reopen actual index, operational semantic health, conceptual semantic search and exact-ID/label precedence with current source/model/configuration hashes.'}}
assert report['all_referenced_files_match'],[x for x in checks if not x['matches']]
assert compare['original_hash_matches_measurement'] and compare['preview_hash_matches_reader_receipt']
assert compare['saved_float_hex_unchanged'] and compare['saved_values_equal_except_context']
assert compare['compact_under_unchanged_atomic_bound'] and compare['original_pretty_exceeded_bound']
assert changed==['build_index']
p=OUT/'adoption-inspection.json';p.write_text(json.dumps(report,indent=2,sort_keys=True)+'\n')
print(json.dumps({'output':ref(p),'references':len(checks),'all_match':report['all_referenced_files_match'],'matrix':compare,'changed_helpers':len(helper_drift),'changed_inputs':len(input_drift),'root_helper_drift':root_helper_drift},indent=2))
