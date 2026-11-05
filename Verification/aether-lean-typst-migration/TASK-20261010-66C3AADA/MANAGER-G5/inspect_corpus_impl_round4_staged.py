"""Independent exact-value comparison of the accepted finite map successor."""
from team import *
import difflib
W=ROOT/'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/work/G5-CORPUS-IMPL/round4'
def load(p):return json.loads(p.read_bytes())
def sized(p):return dict(ref(p),bytes=p.stat().st_size)
def at(v,p):
    for x in p.lstrip('/').split('/'):
        x=x.replace('~1','/').replace('~0','~');v=v[int(x)] if isinstance(v,list) else v[x]
    return v
assert state()['revision']==1370
cr=ref(BASE/'contract-G5-CORPUS-IMPL-round4.json');c=load(ROOT/cr['path'])
syn=load(ROOT/c['accepted_synthesis']['path']);ic=load(ROOT/syn['implementation_contract']['path'])
pre=W/'migration-map-preimage-exact.json';staged=W/'migration-map-successor.json'
assert ref(pre)['sha256']=='3215d67cf45841d808e9a53767ff2ea8d49c19c053463dee529ed0c2933f67cd'
assert ref(staged)['sha256']=='4bf7ac62c126827aa91254dd2e0a1f28bf5794eda9f305527cdfeb8a4fb17e0e'
old=load(pre);actual=load(staged);expected=copy.deepcopy(old)
assert old['documents']==ic['preserved_document_rows'] and len(old['documents'])==9
assert old['owner']==ic['preserved_owner'] and old['provenance']==ic['preserved_provenance'] and old['predecessor']==ic['preserved_original_predecessor']
pointers=[]
for row in ic['reference_substitutions']:
    assert at(expected,row['pointer'])==row['expected'] and at(actual,row['pointer'])==row['proposed']
    assert ref(ROOT/row['proposed']['path'])==row['proposed']
    parent,key=row['pointer'].rsplit('/',1);obj=at(expected,parent)
    obj[int(key) if isinstance(obj,list) else key]=copy.deepcopy(row['proposed'])
    pointers.append(row['pointer'])
assert len(pointers)==len(set(pointers))==27
assert expected['documents']==actual['documents']
ci=expected['corpus_inventory'];ci['historical_round3_current_metadata']=copy.deepcopy(ic['preserve_under_historical_round3_current_metadata'])
assert all(old['corpus_inventory'][k]==v for k,v in ci['historical_round3_current_metadata'].items())
ci.update(copy.deepcopy(ic['current_metadata_values']))
ci.update(version=ic['selected_version'],status=ic['status_after_actual_acceptance'],current_synthesis=c['accepted_synthesis'],implementation_contract=syn['implementation_contract'])
expected['owner']['baseline']=c['baseline']['sha256']
expected['provenance']={'acceptance_id':c['acceptance_id'],'synthesis_id':c['synthesis_id'],'accepted_synthesis':c['accepted_synthesis'],'contract':sized(ROOT/cr['path']),'release':sized(BASE/'corpus-release-IMPL-round4.json'),'scope':'Finite original014 round4 evidence-reference integration only; no new proof, scientific result, future write admission or PDF publication.'}
expected['round4_predecessor']={'historical_path':'Research/lean-migration-map.json','historical_sha256':ref(pre)['sha256'],'exact_copy':sized(pre),'meaning':'Complete immediate prior installed map, including its owner, acceptance, original baseline predecessor and all document rows. Prior current values remain exact history.'}
assert expected==actual
diff=''.join(difflib.unified_diff(pre.read_text().splitlines(True),staged.read_text().splitlines(True),fromfile='Research/lean-migration-map.json (round4 preserved preimage)',tofile='Research/lean-migration-map.json (round4 staged successor)'))
assert diff==(W/'migration-map.diff').read_text()
stage=load(W/'staged-result.json');report=load(W/'pre-publication-validation.json')
assert report['status']=='passed' and report['phase']=='pre_publication'
assert report['checks']['exact_reference_substitutions']==27 and report['checks']['all_dependency_mirrors']==452
assert report['checks']['identity_checked_pointer_kinds']['owned_obligation_row']==106
assert report['checks']['nine_complete_original_document_rows_preserved']
assert report['checks']['common_public_observation_current_applicability']['public_validator_calls_here']==0
for r in stage.values():assert ref(ROOT/r['path'])['sha256']==r['sha256']
out=BASE/'corpus-manager-IMPL-round4-staged-map-inspection.json'
v={'status':'passed_exact_staged_successor','task_revision':1370,'contract':cr,'accepted_synthesis':c['accepted_synthesis'],'finite_contract':syn['implementation_contract'],'preimage':sized(pre),'staged_map':sized(staged),'staged_result':ref(W/'staged-result.json'),'diff':ref(W/'migration-map.diff'),'prepublication_validation':ref(W/'pre-publication-validation.json'),'complete_expected_json_value_equal':True,'exact_reference_substitutions':27,'all_nine_document_rows_equal_reference_only_expected':True,'all_unaffected_map_fields_and_complete_predecessor_preserved':True,'exact_diff_regenerated':True,'source_review':['0c3f95/c24e17/79f676 complete exact315d19f2 implementation','4f6f57 exactcf35e16c common identity reader','ca37f5 unchanged source hashes'],'scope':'Finite staged data/provenance comparison, not actual map publication/terminal or new scientific validation. Actual installed bytes and post-write/stop evidence remain due.'}
with out.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
print(json.dumps({'inspection':ref(out),'staged_map':sized(staged)}),flush=True)
