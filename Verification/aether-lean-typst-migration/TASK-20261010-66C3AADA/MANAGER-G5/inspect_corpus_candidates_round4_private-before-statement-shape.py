"""Bounded private comparison after complete set and mapped continuations; no scientific validator replay."""
from team import *
import copy
import fitz
from datetime import datetime, timezone
W=TASKDIR/'artifacts/orchestration/work'
checked={}
def read(rr):
 assert ref(rr['path'])=={k:rr[k] for k in ('path','sha256')},rr
 p=ROOT/rr['path'];checked[rr['path']]={**ref(p),'bytes':p.stat().st_size};return json.loads(p.read_bytes())
def readp(p):return read(ref(p))
def pointer(o,p):
 for k in p.strip('/').split('/') if p else []:
  k=k.replace('~1','/').replace('~0','~');o=o[int(k)] if isinstance(o,list) else o[k]
 return o
def refs(v):
 if isinstance(v,dict):
  if isinstance(v.get('path'),str) and isinstance(v.get('sha256'),str):yield {k:v[k] for k in ('path','sha256')}
  for q in v.values():yield from refs(q)
 elif isinstance(v,list):
  for q in v:yield from refs(q)
indices={slot:readp(W/p) for slot,p in [('A','G5-CORPUS-A/round4/data/inventory-index.json'),('B','G5-CORPUS-B/round4/data/inventory-index.json'),('SEN3','G5-CORPUS-SEN/round3/data/inventory-index.json')]}
rows={slot:{r['claim_id']:r for rr in i['claims'] for r in read(rr)['claims']} for slot,i in indices.items()}
results={r['result_id']:r for r in readp(ROOT/'Research/Problems/observer-rest-projector/results.json')['results']}
sections=['sources','source_requirements','crosswalk','coverage','shared_homes','alternative_home_crosswalk','A_line_coverage_sources','A_presentation_map','source_group_count','individual_source_requirement_count','canonical_claim_count','disposition_vocabulary']
allowed={'evidence','refresh_scope','producer_assignment','evidence_successor_of','current_candidate_lineage','round3_accepted_candidate_lineage','current_result','inventory_version'}
findings={}
for slot in ('A','B'):
 i=indices[slot];r=rows[slot];assert set(r)==set(rows['SEN3']) and len(r)==138
 delta={k:sorted(q for q in set(v)|set(rows['SEN3'][k]) if v.get(q)!=rows['SEN3'][k].get(q)) for k,v in r.items() if v!=rows['SEN3'][k]}
 assert set(delta)=={'G06','G07','G48'}
 assert all(set(v)<=allowed for v in delta.values())
 for k in sections:assert i[k]==indices['SEN3'][k]
 for k in sections:
  for rr in refs(i[k]):
   assert ref(rr['path'])==rr
   p=ROOT/rr['path'];checked[rr['path']]={**rr,'bytes':p.stat().st_size}
 for k in ['G06','G07']:
  cur=r[k]['current_result'];actual=results[cur['result_id']]
  assert cur==rows['A'][k]['current_result']==rows['B'][k]['current_result']
  assert cur['version']==actual['version'] and cur['dependencies']==actual['dependencies']
  assert cur['declaration']==actual['statement']['declaration']
  assert cur['register']==ref(ROOT/'Research/Problems/observer-rest-projector/results.json')
 assert [k for k,v in r.items() if v['disposition']=='formalized_checked']==['G06','G07']
 assert r['G04M']['responsible_later_unit']==r['G05T']['responsible_later_unit']=='TASK-016'
 assert r['G04M']['proposed_home']!=r['G05T']['proposed_home']
 assert r['D02']['disposition']=='requires_specification'
 mirrors=0;d02=0;bindings=0;owners=0
 for p in i['packets']:
  pkt=read(p['packet']);old=read(next(q['packet'] for q in indices['SEN3']['packets'] if q['unit']==p['unit']))
  for k in set(pkt)|set(old):
   if k not in ['claim_leaf_bindings','owned_obligation_resolution']:assert pkt[k]==old[k],(slot,p['unit'],k)
  for cid,binding in pkt['claim_leaf_bindings'].items():
   selected=pointer(read(binding['leaf']),binding['json_pointer']);assert selected==r[cid];bindings+=1
  for row in pkt['owned_obligation_resolution']:
   assert row['claim_id'] in pkt['home_owner_claims'];owners+=1
  for mirror in pkt['dependency_reuse']:
   c=r[mirror['claim_id']];assert mirror['home']==c['proposed_home'] and mirror['responsible_unit']==c['responsible_later_unit'] and mirror['disposition']==c['disposition'];mirrors+=1
   if mirror['claim_id']=='D02':assert mirror['disposition']=='requires_specification';d02+=1
 assert mirrors==452 and d02==6 and owners==106
 findings[slot]={'claim_count':138,'exact_unchanged_parsed_rows':135,'changed_field_names':delta,'unchanged_index_sections':sections,'packet_count':10,'claim_bindings_resolved':bindings,'owned_obligations_preserved':owners,'mirrors':mirrors,'D02_mirrors':d02,'G06_G07_current_result_equal_between_candidates_and_register_fields':True}
# Verify all A per-claim reuse relationships as data, not a fresh prose reading.
a=readp(W/'G5-CORPUS-A/round4/semantic-assessment.json')
assert len(a['claim_reuse'])==138
for row in a['claim_reuse']:
 cid=row['claim_id'];now=pointer(read(row['current_row']['leaf']),row['current_row']['json_pointer']);old=pointer(read(row['accepted_round3_row']['leaf']),row['accepted_round3_row']['json_pointer']);own=pointer(read(row['own_round3_row']['leaf']),row['own_round3_row']['json_pointer'])
 assert now==rows['A'][cid] and old==rows['SEN3'][cid]
 for k in set(now)|set(old)|set(own):
  if k not in allowed:assert now.get(k)==old.get(k)==own.get(k),(cid,k)
# Finite map substitutions, proposed only.
pre=readp(BASE/'corpus-round4-map-preimage.json');assert ref(ROOT/'Research/lean-migration-map.json')==ref(BASE/'corpus-round4-map-preimage.json')|{'path':'Research/lean-migration-map.json'}
a=readp(W/'G5-CORPUS-A/round4/implementation-contract-current.json')
b=readp(W/'G5-CORPUS-B/round4/map-integration-proposal.json');aux=readp(W/'G5-CORPUS-B/round4/map-integration-auxiliary-proposal.json')
assert len(a['data_reference_replacements'])==13 and len(a['document_updates'])==9
for x in a['data_reference_replacements']:read(x['from']);read(x['to'])
for x in b['reference_substitutions']+aux['additional_reference_substitutions']:
 assert pointer(pre,x['pointer'])==x['expected'];read(x['expected']);read(x['proposed'])
assert len({x['pointer'] for x in b['reference_substitutions']+aux['additional_reference_substitutions']})==27
for k in ['claims','source_requirements','crosswalk','coverage','shared_homes','alternative_home_crosswalk','packets','A_line_coverage_sources','A_presentation_map']:
 assert a['selected_corpus_inventory'][k]==indices['A'][k]
# Existing page assets; decoded footer equality and PDF text supplement full-page visual reads.
visual={}
for slot,attempt,doc,n in [('A','8526ec585c5e453aa2beff3fd883003d','corpus-inventory-a',6),('B','873d48d4e5504e2e8743e51c592f73f6','corpus-inventory-b-round4',5)]:
 d=W/f'G5-CORPUS-{slot}/round4/delivery/attempts'/attempt/'documents'/doc
 pdf=fitz.open(d/'document.pdf');assert len(pdf)==n and not pdf.metadata.get('author')
 pages=[]
 for j in range(1,n+1):
  p=d/'pages'/f'page-{j:04}.png';pix=fitz.Pixmap(p);assert pix.width==1020 and pix.height==1320
  samples=pix.samples;region=b''.join(samples[y*pix.stride+100*pix.n:y*pix.stride+800*pix.n] for y in range(1200,1260));text=pdf[j-1].get_text();assert 'Alexander Samuel Ricciardi' in text and 'AngryOwl' in text
  pages.append({'page':j,'image':ref(p),'footer_region_sha256':hashlib.sha256(region).hexdigest(),'pdf_credit_present':True})
 assert len({p['footer_region_sha256'] for p in pages})==1
 visual[slot]={'pages':pages,'pdf':ref(d/'document.pdf'),'page_count':n,'author':'','all_footer_regions_equal':True,'method':'All current full PNGs visually inspected by manager; unchanged decoded pixels and PDF text corroborate repeated footer rendering. No image edit or new native render.'}
 pdf.close()
v={'kind':'private_bounded_candidate_comparison','created_at':datetime.now(timezone.utc).isoformat(),'task_revision':state()['revision'],'complete_set_and_continuation':ref(BASE/'corpus-round4-reviewer-launch-observation.json'),'candidate_refs':{s:ref(TASKDIR/f'artifacts/orchestration/G5-CORPUS-{s}-R4-CANDIDATE.json') for s in ['A','B']},'indices':{s:ref(W/f'G5-CORPUS-{s}/round4/data/inventory-index.json') for s in ['A','B']},'data_comparison':findings,'A_claim_reuse_relationships_checked':138,'map_scope':{'A_logical_ref_substitutions':13,'A_document_updates':9,'B_main_pointers':22,'B_auxiliary_pointers':5,'all_preconditions_and_successor_refs_match':True,'installed_write':False},'visual':visual,'selected_reference_count':len(checked),'selected_reference_bytes':sum(q['bytes'] for q in checked.values()),'selected_references':list(checked.values()),'meaning':'No mandatory defect established in this finite inspection. Both complete current_result objects agree; A refreshes actual current producer/version/lineage while B explicitly retains origin metadata. Senior must make coherent attributable selection, not infer byte equality from two proposals. All later scientific duties remain.','visual_note':'B title has a readable discretionary word break; no clipping/overlap/missing glyph found. This is at most optional editorial refinement, not a mandatory delay.','reading_limits':'Both candidate leaves, all11 page images, A semantic prose excluding repetitive claim_reuse table, B complete semantic assessment and selected implementation fields read. A claim_reuse table checked by exact full in-memory comparisons. Earlier oversized displays8cac97/17a054 were truncated; bounded selected fields recovered672ed4/539a47; no full repetitive-array manual-read claim. No new full manuscript reread or expensive Research validator replay; final mapped reviews/SEN/acceptance remain due.','visibility':'Private manager record. Withhold scientific/comparative/layout findings from reviewers and Root until BOTH exact current immutable first assessments are preserved.','canonical_mutations':0}
p=BASE/'corpus-round4-private-candidate-inspection.json'
with p.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
print(json.dumps({'inspection':ref(p),'data':findings,'visual_pages':11,'reference_count':len(checked)}),flush=True)
