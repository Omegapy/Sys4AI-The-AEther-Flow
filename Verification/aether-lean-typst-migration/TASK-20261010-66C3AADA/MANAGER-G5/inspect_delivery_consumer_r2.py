"""Inspect actual independent current delivery; no native launch or authority reuse."""
from team import *
w='Verification/aether-lean-typst-migration/'+TASK+'/work/G5-DELIVERY-CHECK/round2/'
assert ref(w+'result.json')['sha256']=='06db085e9b36687980f8f1308d35ce1352ad707c1c4b30e910ca19714a22395d'
r=json.loads((ROOT/(w+'result.json')).read_bytes());refs={}
def collect(v):
 if isinstance(v,dict):
  if isinstance(v.get('path'),str) and isinstance(v.get('sha256'),str):
   rr={k:v[k] for k in ('path','sha256')};assert rr['path'] not in refs or refs[rr['path']]==rr;refs[rr['path']]=rr
  for x in v.values():collect(x)
 elif isinstance(v,list):
  for x in v:collect(x)
def load(rr):
 d=json.loads((ROOT/rr['path']).read_bytes());collect(d);return d
collect(r)
for field in ['candidate','accepted_record','current_pointer','manifest','composition','qualification_separation','source_preservation','old_artifacts','selected_sources','files','pure_current_read','layout_review','build','promotion','retained_accounting']:
 load(r[field])
old=json.loads((ROOT/r['old_artifacts']['path']).read_bytes());load(old['old_inventory'])
candidate=json.loads((ROOT/r['candidate']['path']).read_bytes());accepted=json.loads((ROOT/r['accepted_record']['path']).read_bytes());pointer=json.loads((ROOT/r['current_pointer']['path']).read_bytes())
assert len(candidate['documents'])==1 and accepted['documents']==candidate['documents']
doc=load(candidate['documents'][0]['detail'])
for phase in r['native_runs']:load(phase['record'])
for rr in refs.values():assert hashlib.sha256((ROOT/rr['path']).read_bytes()).hexdigest()==rr['sha256'],rr['path']
assert [c['criterion'] for c in r['criteria']]==state()['orchestration']['subtasks']['DELIVERY-CHECK']['baseline']['criteria']
assert not r['observed_failures'] and r['page_count']==1 and r['terminal']['actual_native_calls']==3
assert r['terminal']['all_native_reaped'] and r['terminal']['all_descendants_terminal'] and not r['terminal']['unknown_descendants'] and not r['terminal']['remaining_processes']
for phase in r['native_runs']:
 row=json.loads((ROOT/phase['record']['path']).read_bytes());assert row['status']=='passed' and row['exit_code']==0 and row['terminal_reaped'] and row['descendants_terminal'] and not row['descendant_inventory_unknown'] and not row['remaining_processes'] and not row['errors']
 assert row['qualification'] is not None
pure=json.loads((ROOT/r['pure_current_read']['path']).read_bytes());assert pure['result']['status']=='current' and pure['native_attempts']==[] and pure['before']==pure['after'] and pure['unchanged']
assert pure['result']['record']==r['accepted_record'] and accepted['candidate']==r['candidate']
assert pointer['record']==r['accepted_record'] and pointer['manifest']==r['manifest'] and pointer['state']=='current' and pointer['publication'] is None
account=json.loads((ROOT/r['retained_accounting']['path']).read_bytes());assert account['total_bytes']==2626083 and account['limit']==134217728 and account['total_bytes']<account['limit']
assert r['timings']['whole_document_milliseconds']==11862<r['limits']['total_milliseconds']==300000
visual=json.loads((ROOT/r['layout_review']['path']).read_bytes());assert visual['candidate']==r['candidate'] and visual['documents'][0]['pages_inspected']==[1] and visual['documents'][0]['pdf']==r['pdf']
prior_visual=json.loads((BASE/'delivery-r5-manager-page-observation.json').read_bytes());assert r['pdf']['sha256']==prior_visual['pdf']['sha256'] and r['actual_pdf_pages'][0]['sha256']==prior_visual['page']['sha256']
observations=[
 'Actual distinct consumer admission at676 took0.252605s. New R8/PDF runtime and19 direct qualification/profile/admission/check refs exclude the actual sole consumer write root; real producer checks also enforce this separation.',
 'One actual source-preserved research_draft passed qualified compile/query/PDF inspection with known terminal processes and no errors. Whole-document11862ms, CLI34.910759s and0.380338s native sum remain distinct;2,626,083B retained accounting is below134,217,728B.17font inputs declared; original sources and49 inventoried prior own artifacts preserved.',
 'The actual one-page PDF/PNG hashes equal the complete engineering page independently viewed by manager; fresh worker all-page review and normal local promotion bind exact candidate/review/runtime. Pure freshness current at676 with0native attempts and unchangedTask/pointer/acceptedrecord. Local research_draft only; known1997 punctuation remains and no scientific/corpus acceptance follows.'
]
ir=ref(save('delivery-consumer-r2-inspection.json',dict(status='passed',result=ref(w+'result.json'),references=list(refs.values()),reference_count=len(refs),reference_bytes=sum((ROOT/p).stat().st_size for p in refs),criteria=[dict(criterion=c['criterion'],observation=o) for c,o in zip(r['criteria'],observations)],timings=r['timings'],accounting=account,manager_visual=ref(str((BASE/'delivery-r5-manager-page-observation.json').relative_to(ROOT))),visual_applicability='Actual current output PDF and sole page rehashed equal the previously directly viewed complete bytes; fresh independent consumer all-page observation also exact.',direct_inspection='Complete result, read_current.py, freshness, accounting, layout review and actual build/promotion/runtime/record linkage inspected. Exact direct source/output/admission refs and historical inventory rehashed. No manager native run, false live-worker lease or stale observation relabeling.',collaboration='Four actual read checkpoints and native material notices preserved. Round2-only worker instruction retained; manager will post its own attributable board note, not fabricate a worker post or wake it for bookkeeping.',native_observation='Actual list_agents same delivery_consumer completed; all build/promotion/pure handles terminal and writes stopped.',limits=r['limitations'])))
print(json.dumps({'inspection':ir,'references':len(refs),'native_calls':0}),flush=True)
