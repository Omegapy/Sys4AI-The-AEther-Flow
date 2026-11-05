"""Finite exact current senior data comparison; no native/public-reader replay."""
from team import *
from datetime import datetime,timezone
W=TASKDIR/'artifacts/orchestration/work'
checked={}
def ck(r):
 p=ROOT/r['path'];b=p.read_bytes();assert hashlib.sha256(b).hexdigest()==r['sha256']
 checked[r['path']]={**{k:r[k] for k in ('path','sha256')},'bytes':len(b)}
 return b
def read(r):return json.loads(ck(r))
def readp(p):return read(ref(p))
def refs(v):
 if isinstance(v,dict):
  if {'path','sha256'}<=set(v):yield {k:v[k] for k in ('path','sha256')}
  for x in v.values():yield from refs(x)
 elif isinstance(v,list):
  for x in v:yield from refs(x)
def ptr(v,p):
 for k in p.strip('/').split('/') if p else []:
  k=k.replace('~1','/').replace('~0','~');v=v[int(k)] if isinstance(v,list) else v[k]
 return v
tr=ref(TASKDIR/'task.json');assert state()['revision']==1576
paths={'SEN':W/'G5-CORPUS-SEN/round5/data/inventory-index.json','A':W/'G5-CORPUS-A/round5/correction1/data/inventory-index.json','B':W/'G5-CORPUS-B/round5/data/inventory-index-v2.json','OLD':W/'G5-CORPUS-SEN/round4/data/inventory-index.json'}
assert ref(paths['SEN'])['sha256']=='66eb7c8389010e9e81519781d21afa50943b599d77d1e5f915b041b13423be00'
indices={k:readp(p) for k,p in paths.items()}
rows={k:{r['claim_id']:r for rr in i['claims'] for r in read(rr)['claims']} for k,i in indices.items()}
now=indices['SEN'];nr=rows['SEN']
allowed={'evidence','refresh_scope','producer_assignment','evidence_successor_of','current_candidate_lineage','round4_accepted_candidate_lineage','current_result','inventory_version'}
sections=['sources','source_requirements','crosswalk','coverage','shared_homes','alternative_home_crosswalk','A_line_coverage_sources','A_presentation_map','source_group_count','individual_source_requirement_count','canonical_claim_count','disposition_vocabulary']
differences={}
for k in ('A','B','OLD'):
 assert set(rows[k])==set(nr) and len(nr)==138
 delta={cid:sorted(q for q in set(v)|set(rows[k][cid]) if v.get(q)!=rows[k][cid].get(q)) for cid,v in nr.items() if v!=rows[k][cid]}
 assert set(delta)=={'G06','G07','G48'} and all(set(v)<=allowed for v in delta.values())
 for cid,v in nr.items():assert {a:b for a,b in v.items() if a not in allowed}=={a:b for a,b in rows[k][cid].items() if a not in allowed}
 for section in sections:assert now[section]==indices[k][section],(k,section)
 differences[k]=delta
for section in sections:
 for r in refs(now[section]):ck(r)
register=readp(ROOT/'Research/Problems/observer-rest-projector/results.json')
results={r['result_id']:r for r in register['results']}
for cid in ('G06','G07'):
 cur=nr[cid]['current_result'];actual=results[cur['result_id']]
 assert cur==rows['A'][cid]['current_result']==rows['B'][cid]['current_result']
 assert cur['version']==actual['version'] and cur['dependencies']==actual['dependencies'] and cur['declaration']==actual['statement']
 assert cur['register']==ref(ROOT/'Research/Problems/observer-rest-projector/results.json')
assert [cid for cid,r in nr.items() if r['disposition']=='formalized_checked']==['G06','G07']
assert nr['G48']['disposition']=='formal_statement_only'
assert nr['D02']['disposition']=='requires_specification'
assert nr['G04M']['proposed_home']!=nr['G05T']['proposed_home']
assert nr['G04M']['responsible_later_unit']==nr['G05T']['responsible_later_unit']=='TASK-016'
for cid in ('G06','G07','G48'):
 r=nr[cid];assert r['producer_assignment']=='G5-CORPUS-SEN' and r['inventory_version']=='G5-CORPUS-SEN-round5'
 for k,which in [('evidence_successor_of','OLD')]:
  edge=r[k];assert ptr(read(edge['leaf']),edge['json_pointer'])==rows[which][cid]
 for slot,edge in r['current_candidate_lineage'].items():assert ptr(read(edge['leaf']),edge['json_pointer'])==rows[slot][cid]
 for edge in r['round4_accepted_candidate_lineage'].values():read(edge['leaf']);assert ptr(read(edge['leaf']),edge['json_pointer'])['claim_id']==cid
 for rr in refs(r['evidence']):ck(rr)
counts={'packets':0,'claim_bindings':0,'owner_obligations':0,'mirrors':0,'D02_mirrors':0}
for p in now['packets']:
 packet=read(p['packet']);counts['packets']+=1
 for slot in ('A','B','OLD'):
  prior=read(next(q['packet'] for q in indices[slot]['packets'] if q['unit']==p['unit']))
  assert {k:v for k,v in packet.items() if k not in ('claim_leaf_bindings','owned_obligation_resolution')}=={k:v for k,v in prior.items() if k not in ('claim_leaf_bindings','owned_obligation_resolution')}
  assert len(packet['owned_obligation_resolution'])==len(prior['owned_obligation_resolution'])
  for row in packet['owned_obligation_resolution']:
   old=next(x for x in prior['owned_obligation_resolution'] if x['claim_id']==row['claim_id'])
   assert {k:v for k,v in row.items() if k!='row'}=={k:v for k,v in old.items() if k!='row'}
 for cid,binding in packet['claim_leaf_bindings'].items():assert ptr(read(binding['leaf']),binding['json_pointer'])==nr[cid];counts['claim_bindings']+=1
 for row in packet['owned_obligation_resolution']:
  assert ptr(read(row['row']['leaf']),row['row']['json_pointer'])==nr[row['claim_id']] and row['claim_id'] in packet['home_owner_claims'];counts['owner_obligations']+=1
 for row in packet['dependency_reuse']:
  cr=nr[row['claim_id']];assert row['home']==cr['proposed_home'] and row['responsible_unit']==cr['responsible_later_unit'] and row['disposition']==cr['disposition'];counts['mirrors']+=1
  if row['claim_id']=='D02':assert row['disposition']=='requires_specification';counts['D02_mirrors']+=1
assert counts=={'packets':10,'claim_bindings':602,'owner_obligations':106,'mirrors':452,'D02_mirrors':6}
assert 'Both original Foundations representative COMPLETE exports already succeeded' in now['remaining']
assert now['current_candidate_indexes']=={k:ref(paths[k]) for k in ('A','B')}
assert ck(now['current_map_preimage'])==(ROOT/'Research/lean-migration-map.json').read_bytes()
old_leaves={r['path']:r for key in ['claims','source_requirements','crosswalk','coverage'] for r in indices['OLD'][key]}
for key in ['shared_homes','alternative_home_crosswalk']:old_leaves[indices['OLD'][key]['path']]=indices['OLD'][key]
for r in indices['OLD']['packets']:old_leaves[r['packet']['path']]=r['packet']
new_leaves=[r for key in ['claims','source_requirements','crosswalk','coverage'] for r in now[key]]+[now[k] for k in ['shared_homes','alternative_home_crosswalk']]+[r['packet'] for r in now['packets']]
assert len(new_leaves)==42
reused=[r for r in new_leaves if r['path'] in old_leaves and r==old_leaves[r['path']]];assert len(reused)==30
for r in new_leaves:ck(r)
assert ref(TASKDIR/'task.json')==tr
out={'status':'passed_finite_current_senior_data_only','at':datetime.now(timezone.utc).isoformat(),'task':tr,'task_revision':1576,'selected_inventory':ref(paths['SEN']),'candidate_indexes':{k:ref(paths[k]) for k in ('A','B')},'prior_senior_index':ref(paths['OLD']),'all138_scientific_cores_equal':True,'unchanged_full_claim_rows':135,'changed_field_names':differences,'unchanged_sections':sections,'full_current_result_projection_equal_to_both_candidates':True,'current_register_selected_fields_equal':True,'current_producer_and_lineage_resolved':True,'counts':counts,'leaves':{'total':42,'exact_reused':30,'affected':12},'all42_selected_refs':new_leaves,'reference_count':len(checked),'reference_bytes':sum(r['bytes'] for r in checked.values()),'checked_references':list(checked.values()),'semantic_scope':'Ordered-bilinear G06/G07 remain the only formalized_checked claims; G48 remains statement-only support. Distinct geometry/connection homes, D02 and every owner obligation retained. Current producer selection and originating histories are distinct. Correct completed exports/Plan history versus remaining renewal/science preserved.','reading_limits':'662adf complete field inventory/scalars; b845aa complete changed-row fields/current_result and metadata but combined later display truncated. Full repetitive packet/core equality is established by this exact finite comparison, not a new manuscript read. Remaining current nonrepetitive semantic/material/contract/lineage and all selected page inspections are still due.','limits':'No public scientific validator/native replay, map mutation, synthesis acceptance or full-plan completion. Actual final source/material/delivery/terminal inspection remains required.'}
p=BASE/'corpus-manager-SEN-reader-round5-data-inspection.json'
with p.open('x') as f:json.dump(out,f,indent=2);f.write('\n')
print(json.dumps({'inspection':ref(p),'counts':counts,'refs':len(checked),'bytes':out['reference_bytes']}),flush=True)
