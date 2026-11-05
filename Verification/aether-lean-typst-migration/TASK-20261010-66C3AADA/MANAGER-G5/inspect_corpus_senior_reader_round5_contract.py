"""Current finite contract/material/type inspection, before draft/final acceptance."""
from team import *
import copy
from datetime import datetime,timezone
W=TASKDIR/'artifacts/orchestration/work/G5-CORPUS-SEN/round5'
checked={}
def check(r):
 p=ROOT/r['path'];b=p.read_bytes();assert hashlib.sha256(b).hexdigest()==r['sha256'],r
 if 'bytes' in r:assert len(b)==r['bytes']
 checked[r['path']]={**{k:r[k] for k in ('path','sha256')},'bytes':len(b)};return b
def read(p):return json.loads(check(p if isinstance(p,dict) else ref(p)))
def walk(v):
 if isinstance(v,dict):
  if {'path','sha256'}<=set(v):check(v)
  for x in v.values():walk(x)
 elif isinstance(v,list):
  for x in v:walk(x)
def pointer(v,p):
 for k in p.strip('/').split('/') if p else []:
  k=k.replace('~1','/').replace('~0','~');v=v[int(k)] if isinstance(v,list) else v[k]
 return v
def assign(v,p,value):
 a=p.strip('/').split('/');par=pointer(v,'/'+('/'.join(a[:-1]))) if len(a)>1 else v;k=a[-1].replace('~1','/').replace('~0','~');par[int(k) if isinstance(par,list) else k]=value
tr=ref(TASKDIR/'task.json');assert state()['revision']==1576
c=read(W/'implementation-contract.json');assert ref(W/'implementation-contract.json')['sha256']=='fed3e50aa93dcacef221af03a9ee8a2bcc0bafff36ce183d9d03f433b3245272'
m=read(c['current_map']);assert check(c['current_map'])==check(c['exact_preimage'])
assert c['preserved_document_rows']==m['documents'] and len(m['documents'])==9
for k in ('owner','provenance'):assert c['preserved_'+k]==m[k]
assert c['preserved_original_predecessor']==m['predecessor']
assert c['preserve_under_historical_round4_current_metadata']=={k:v for k,v in m['corpus_inventory'].items() if k.startswith('current_') or k in ['version','status','material_dispositions','implementation_contract']}
subs=c['reference_substitutions'];assert len(subs)==27 and len({r['pointer'] for r in subs})==27
proposed=copy.deepcopy(m);mapping={}
for r in subs:
 assert pointer(m,r['pointer'])==r['expected'];check(r['expected']);check(r['proposed'])
 key=(r['expected']['path'],r['expected']['sha256']);assert key not in mapping or mapping[key]==r['proposed'];mapping[key]=r['proposed'];assign(proposed,r['pointer'],r['proposed'])
def replace(v):
 if isinstance(v,dict):
  key=(v.get('path'),v.get('sha256'))
  if key in mapping:return {**v,**mapping[key]}
  return {k:replace(x) for k,x in v.items()}
 if isinstance(v,list):return [replace(x) for x in v]
 return v
assert replace(m)==proposed and c['selected_inventory']==pointer(proposed,'/corpus_inventory/index')
for r in c['current_metadata_values'].values():check(r)
assert not c['parallel_execution_authorized'] and not c['cross_file_atomicity_claimed'] and not c['canonical_write_now']
assert c['later_exclusive_map_path']=='Research/lean-migration-map.json'
mat=read(W/'material-dispositions.json');sem=read(W/'semantic-assessment.json');ty=read(W/'type-and-evidence-applicability.json')
for v in (c,mat,sem,ty):walk(v)
assert len(mat['decisions'])==10 and not mat['unresolved_incompatible_commitments'] and len(mat['D02_seven_target_dispositions'])==7
for r in mat['D02_seven_target_dispositions']:
 row=pointer(read(r['target']['leaf']),r['target']['json_pointer']);assert row['claim_id']=='D02' and row['disposition']==r['selected_status']=='requires_specification'
 assert r['owner_unit']=='TASK-017' and row.get('responsible_later_unit',row.get('responsible_unit'))=='TASK-017'
for r in ty['own_exact_type_checks']:
 assert check(r['old_type'])==check(r['current_type']) and r['complete_type_equal']
 assert check(r['serializer_predecessor'])==check(r['serializer_successor']) and r['complete_serializer_equal']
 old,new=read(r['predecessor_export']),read(r['current_export'])
 assert sorted(k for k in old.keys()|new.keys() if old.get(k)!=new.get(k))==r['export_changed_fields']==['environment_closure','target']
assert len(ty['own_exact_type_checks'])==2 and sem['no_new_scientific_acceptance']
old=read(BASE/'projector-frozen-target-four-module-r10.json');new=read(BASE/'projector-frozen-target-reader-r11.json')
assert sorted(k for k in old.keys()|new.keys() if old.get(k)!=new.get(k))==ty['target_changed_fields']==['environment_closure','target_id','trust_policy']
assert ref(TASKDIR/'task.json')==tr
out={'status':'passed_finite_current_contract_semantic_material_scope_only','at':datetime.now(timezone.utc).isoformat(),'task':tr,'task_revision':1576,'selected_inventory':c['selected_inventory'],'implementation_contract':ref(W/'implementation-contract.json'),'material_dispositions':ref(W/'material-dispositions.json'),'semantic_assessment':ref(W/'semantic-assessment.json'),'type_applicability':ref(W/'type-and-evidence-applicability.json'),'actual_contract_checks':{'unique_pointers':27,'logical_references':len(mapping),'all_preconditions_and_successors_exact':True,'full_recursive_reference_substitution_equals_pointer_proposal':True,'all9_document_rows_and_owner_provenance_predecessor_exact':True,'all11_old_current_metadata_fields_preserved':True,'all7_D02_targets_resolved':True,'both_whole_types_and_serializers_identical':True,'exports_changed_only_environment_target':True,'target_changed_only_environment_identity_trust':True},'semantic_judgment':'Coherent current SEN producer/version and exact A-C1/B/origin lineage preserve original ordered-bilinear scope and source-versus-GR distinction. G48 remains support only; all individual obligations and complete original scope retained. Ten current accountable decisions explicitly preserve all3incidents, original rejection/current correction and access-not-existence chronology. Completed exports remain complete without current scientific renewal credit. No incompatible commitment or mandatory issue found at this inspected scope.','manual_content_reads':['9325ca complete semantic assessment','f6b5ff complete10material decisions/all7D02 targets','9cbea4 complete nonrepetitive implementation contract and type-applicability. All27substitutions/9rows/preserved fields compared in full by this inspector.'],'reference_count':len(checked),'reference_bytes':sum(r['bytes'] for r in checked.values()),'checked_references':list(checked.values()),'limits':'No canonical mutation/acceptance, new proof, native/validator replay or complete scientific coverage inferred. Native editable source/pages/promotion/freshness and final handoff/terminal remain due. In-memory proposed map excludes later genuine current owner/acceptance metadata.'}
p=BASE/'corpus-manager-SEN-reader-round5-contract-inspection.json'
with p.open('x') as f:json.dump(out,f,indent=2);f.write('\n')
print(json.dumps({'inspection':ref(p),'checks':out['actual_contract_checks'],'refs':len(checked),'bytes':out['reference_bytes']}),flush=True)
