from team import *
from datetime import datetime, timezone
w=TASKDIR/'artifacts/orchestration/work/G5-CORPUS-SEN/round4'
checked={}
def check(r):
 d=(ROOT/r['path']).read_bytes();assert hashlib.sha256(d).hexdigest()==r['sha256'],r['path']
 assert 'bytes' not in r or len(d)==r['bytes']
 checked[r['path']]={'path':r['path'],'sha256':r['sha256'],'bytes':len(d)};return d
def read(p):return json.loads(check(p if isinstance(p,dict) else ref(p)))
def walk(v):
 if isinstance(v,dict):
  if isinstance(v.get('path'),str) and isinstance(v.get('sha256'),str):check(v)
  for x in v.values():walk(x)
 elif isinstance(v,list):
  for x in v:walk(x)
def pointer(v,p):
 for x in p.lstrip('/').split('/') if p else []:
  x=x.replace('~1','/').replace('~0','~');v=v[int(x)] if isinstance(v,list) else v[x]
 return v
def assign(v,p,value):
 parts=p.lstrip('/').split('/');parent=pointer(v,'/'+('/'.join(parts[:-1]))) if len(parts)>1 else v
 k=parts[-1].replace('~1','/').replace('~0','~');parent[int(k) if isinstance(parent,list) else k]=value
s=state();assert s['revision']==1364
c=read(w/'implementation-contract.json');assert ref(c['current_map']['path'])==c['current_map']
m=read(c['current_map']);assert check(c['current_map'])==check(c['exact_preimage'])
assert c['preserved_document_rows']==m['documents'] and len(m['documents'])==9
assert c['preserved_owner']==m['owner']
assert c['preserved_provenance']==m['provenance']
assert c['preserved_original_predecessor']==m['predecessor']
assert c['preserve_under_historical_round3_current_metadata']=={k:v for k,v in m['corpus_inventory'].items() if k.startswith('current_') or k in ['version','status','material_dispositions','implementation_contract']}
sub=c['reference_substitutions'];assert len(sub)==27 and len({r['pointer'] for r in sub})==27
proposed=copy.deepcopy(m);replacement={}
for r in sub:
 assert pointer(m,r['pointer'])==r['expected'];check(r['expected']);check(r['proposed'])
 key=(r['expected']['path'],r['expected']['sha256']);assert key not in replacement or replacement[key]==r['proposed']
 replacement[key]=r['proposed'];assign(proposed,r['pointer'],r['proposed'])
def replace(v):
 if isinstance(v,dict):
  k=(v.get('path'),v.get('sha256'))
  if k in replacement:return {**v,**replacement[k]}
  return {k:replace(x) for k,x in v.items()}
 if isinstance(v,list):return [replace(x) for x in v]
 return v
assert replace(m)==proposed
assert c['selected_inventory']==pointer(proposed,'/corpus_inventory/index')
for k,v in c['current_metadata_values'].items():assert isinstance(v,dict);check(v)
assert not c['parallel_execution_authorized'] and not c['cross_file_atomicity_claimed'] and not c['canonical_write_now']
assert c['later_exclusive_map_path']=='Research/lean-migration-map.json'
mat=read(w/'material-dispositions.json');sem=read(w/'semantic-assessment.json');ty=read(w/'type-and-evidence-applicability.json')
for value in [c,mat,sem,ty]:walk(value)
assert len(mat['D02_seven_target_dispositions'])==7 and not mat['unresolved_incompatible_commitments']
for r in mat['D02_seven_target_dispositions']:
 row=pointer(read(r['target']['leaf']),r['target']['json_pointer'])
 assert row['claim_id']=='D02' and row['disposition']==r['selected_status']=='requires_specification'
 assert r['owner_unit']=='TASK-017' and row.get('responsible_later_unit',row.get('responsible_unit'))=='TASK-017'
for r in ty['own_exact_type_checks']:
 old,new=read(r['old_type']),read(r['current_type'])
 assert sorted(k for k in old.keys()|new.keys() if old.get(k)!=new.get(k))==r['complete_type_changed_fields']==['serializer']
 old,new=read(r['serializer_predecessor']),read(r['serializer_successor'])
 assert sorted(k for k in old.keys()|new.keys() if old.get(k)!=new.get(k))==r['serializer_changed_fields']==['toolchain']
assert len(ty['own_exact_type_checks'])==2 and sem['no_new_scientific_acceptance'] is True
check(ref(w/'paper/synthesis.typ'));assert state()['revision']==s['revision']
v={'status':'passed_finite_current_contract_and_semantic_inspection','at':datetime.now(timezone.utc).isoformat(),'task_revision':s['revision'],'selected_inventory':c['selected_inventory'],'implementation_contract':ref(w/'implementation-contract.json'),'material_dispositions':ref(w/'material-dispositions.json'),'semantic_assessment':ref(w/'semantic-assessment.json'),'editable_source':ref(w/'paper/synthesis.typ'),'actual_contract_checks':{'unique_pointers':27,'logical_references':len(replacement),'all_preconditions_exact':True,'all_successors_exact':True,'full_recursive_reference_substitution_equals_pointer_proposal':True,'all9_preserved_document_rows_exact':True,'old_owner_provenance_original_predecessor_exact':True,'all_old_current_metadata_preserved':True,'all7_D02_target_dispositions_resolve':True,'both_whole_type_objects_change_only_serializer':True,'serializer_changes_only_toolchain':True},'semantic_judgment':'Coherent current producer/version and explicit A/B/origin lineage preserve original ordered-bilinear scope, source-versus-GR distinction and individual scientific/specification duties. Both current proposal meanings contribute; no incompatible commitment or mandatory issue found. All3 separate incidents/current failures and exact temporal/metadata limits remain; G48 support-only; later full mathematics and Foundations COMPLETE export remain.','full_content_reads':['543577 full semantic assessment','5d0871 full material decisions/all7 D02 targets','01095e full31611-byte native exposition','2c41b7 full nonrepetitive contract fields and complete type-applicability record; all27 substitutions/all9rows machine-compared here'],'reference_count':len(checked),'reference_bytes':sum(x['bytes'] for x in checked.values()),'checked_references':sorted(checked.values(),key=lambda x:x['path']),'prior_inspector_failure':{'chunk':'aedbd8','exit_code':1,'cause':'Inline manager probe assumed map accepted_map_provenance/original_predecessor field names; actual map fields are provenance/predecessor. No output file or canonical mutation occurred.','recovery':'b9e8fa bounded actual field-shape read; corrected saved inspector compares both full actual values.'},'limits':'No canonical map mutation or acceptance, native rerun, public-reader replay, new proof or full-plan completion. Proposed native pages/promotion/freshness and exact final handoff/terminal remain pending. Reference-only in-memory expected map excludes later genuine accepted/current owner metadata additions.'}
p=BASE/'corpus-manager-SEN-round4-contract-inspection.json'
with p.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
print(json.dumps({'inspection':ref(p),'checks':v['actual_contract_checks'],'references':len(checked),'bytes':v['reference_bytes']}),flush=True)
