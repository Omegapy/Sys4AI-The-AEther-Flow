"""Independent complete expected-value comparison of the accepted map successor."""
from team import *
import difflib
W=ROOT/'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/work/G5-CORPUS-IMPL/round5'
def load(p): return json.loads(p.read_bytes())
def two(r): return {k:r[k] for k in ('path','sha256')}
def sized(p): return dict(ref(p),bytes=p.stat().st_size)
def at(v,p):
    for x in p.lstrip('/').split('/'):
        x=x.replace('~1','/').replace('~0','~');v=v[int(x)] if isinstance(v,list) else v[x]
    return v
s=state();tr=ref(TASKDIR/'task.json');assert s['revision']==1582
cr=ref(BASE/'contract-G5-CORPUS-IMPL-reader-round5.json');c=load(ROOT/cr['path'])
assert cr['sha256']=='2b6e1c494ae366d7a0048f1d0dff4a8f0bedef4f8e0d9dfc5ebb8233858657e7'
assert c['acceptance_id']=='G5-ACCEPTANCE-CORPUS-R5'
assert c['accepted_synthesis']==artifact_ref('G5-CORPUS-SEN-R5-SYNTHESIS')
syn=load(ROOT/c['accepted_synthesis']['path']);ic=load(ROOT/syn['implementation_contract']['path'])
assert ref(ROOT/syn['implementation_contract']['path'])==two(syn['implementation_contract'])
pre=W/'migration-map-preimage-exact.json';staged=W/'migration-map-successor.json'
assert ref(pre)['sha256']=='4bf7ac62c126827aa91254dd2e0a1f28bf5794eda9f305527cdfeb8a4fb17e0e'
assert ref(staged)['sha256']=='81cc703cdf8e162f13dc04c9b3d7bbb1266eb75636fcc85592d294f417588a7f'
old=load(pre);actual=load(staged);expected=copy.deepcopy(old)
assert old['documents']==ic['preserved_document_rows'] and len(old['documents'])==9
assert old['owner']==ic['preserved_owner'] and old['provenance']==ic['preserved_provenance'] and old['predecessor']==ic['preserved_original_predecessor']
pointers=[]
for row in ic['reference_substitutions']:
    assert at(expected,row['pointer'])==row['expected'] and at(actual,row['pointer'])==row['proposed']
    assert ref(ROOT/row['proposed']['path'])==row['proposed']
    parent,key=row['pointer'].rsplit('/',1);obj=at(expected,parent)
    obj[int(key) if isinstance(obj,list) else key]=copy.deepcopy(row['proposed']);pointers.append(row['pointer'])
assert len(pointers)==len(set(pointers))==27 and expected['documents']==actual['documents']
ci=expected['corpus_inventory'];ci['historical_round4_current_metadata']=copy.deepcopy(ic['preserve_under_historical_round4_current_metadata'])
assert all(old['corpus_inventory'][k]==v for k,v in ci['historical_round4_current_metadata'].items())
ci.update(copy.deepcopy(ic['current_metadata_values']))
ci.update(version=ic['selected_version'],status=ic['status_after_actual_acceptance'],current_synthesis=c['accepted_synthesis'],implementation_contract=two(syn['implementation_contract']))
expected['owner']['baseline']=c['baseline']['sha256']
expected['provenance']={'acceptance_id':c['acceptance_id'],'synthesis_id':c['synthesis_id'],'accepted_synthesis':c['accepted_synthesis'],'contract':sized(ROOT/cr['path']),'release':sized(BASE/'corpus-release-IMPL-reader-round5.json'),'scope':'Finite original014 round5 evidence-reference integration only; no new proof, scientific result, future write admission or PDF publication.'}
expected['round5_predecessor']={'historical_path':'Research/lean-migration-map.json','historical_sha256':ref(pre)['sha256'],'exact_copy':sized(pre),'meaning':'Complete immediate prior installed map, including its owner, acceptance, original baseline predecessor and all document rows. Prior current values remain exact history.'}
assert expected==actual
diff=''.join(difflib.unified_diff(pre.read_text().splitlines(True),staged.read_text().splitlines(True),fromfile='Research/lean-migration-map.json (round4 preserved preimage)',tofile='Research/lean-migration-map.json (round5 staged successor)'))
assert diff==(W/'migration-map.diff').read_text()
stage=load(W/'staged-result.json');report=load(W/'pre-publication-validation.json')
assert report['status']=='passed' and report['phase']=='pre_publication'
for k,n in [('exact_reference_substitutions',27),('all_dependency_mirrors',452),('prior_own_files_preserved',118),('resolved_data_pointers',2965)]:assert report['checks'][k]==n
assert report['checks']['identity_checked_pointer_kinds']['owned_obligation_row']==106
assert report['checks']['nine_complete_original_document_rows_preserved']
assert report['checks']['common_public_observation_current_applicability']['public_validator_calls_here']==0
for r in stage.values():assert sized(ROOT/r['path'])==r
assert stage['script']['sha256']=='f3b57cdc03e1a425dad7f40b755258d97ede8451a626f81217868ef697f3f3e9'
assert ref(TASKDIR/'task.json')==tr
out=BASE/'corpus-manager-IMPL-reader-round5-staged-map-inspection.json'
v={'status':'passed_exact_staged_successor','task_revision':1582,'task':tr,'contract':cr,'accepted_synthesis':c['accepted_synthesis'],'finite_contract':two(syn['implementation_contract']),'preimage':sized(pre),'staged_map':sized(staged),'staged_result':ref(W/'staged-result.json'),'diff':ref(W/'migration-map.diff'),'prepublication_validation':ref(W/'pre-publication-validation.json'),'complete_expected_json_value_equal':True,'exact_reference_substitutions':27,'all_nine_document_rows_equal_reference_only_expected':True,'all_unaffected_map_fields_and_complete_predecessor_preserved':True,'exact_diff_regenerated':True,'source_review':['aedfa7/db8cc1/43e55a/b68e02 complete original driver eec9c920','3bd97b complete support helper2c63725d','c1dac1 complete exact successor source delta f3b57cdc; preserves accepted two-field refs and saved preimage','60e425 exact original sources/provenance;946801 actual failed staging;91fff8 complete successful prevalidation control fields'],'scope':'Finite staged data/provenance comparison, not actual publication/terminal or new scientific validation. Installed bytes and post-write/stop evidence remain due.'}
with out.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
print(json.dumps({'inspection':ref(out),'staged_map':sized(staged)}),flush=True)
