from team import *
import time
start=time.monotonic();refs={};summaries={};temporal=[]
def walk(v):
 if isinstance(v,dict):
  if isinstance(v.get('path'),str) and isinstance(v.get('sha256'),str):refs[(v['path'],v['sha256'])]={'path':v['path'],'sha256':v['sha256']}
  for x in v.values():walk(x)
 elif isinstance(v,list):
  for x in v:walk(x)
def read(r):
 assert ref(r['path'])==r
 d=json.loads((ROOT/r['path']).read_bytes());walk(d);return d
assert state()['revision']==786
for tag in ['A','B']:
 wr=TASKDIR/'artifacts/orchestration/work'/('G5-PROJECTOR-'+tag)
 cr=ref(str((wr/'candidate-round5.json').relative_to(ROOT)));c=read(cr);walk(cr)
 prior=read(ref(str((wr/'candidate-round4.json').relative_to(ROOT)))) if False else json.loads((wr/'candidate-round4.json').read_bytes())
 assert c['source']==prior['source'];assert ref(c['source']['path'])==c['source']
 app=c['formal'].get('current_pure_applicability') or c['formal']['current_applicability'];d=read(app)
 if tag=='A':
  assert d['status']=='passed_current_retained_formal_applicability' and d['native_process_attempts']==0 and d['attempts']==[]
  dr=c['draft_delivery'];cand=read(dr['candidate_record']);detailref=dr['document_detail'];accepted=read(dr['accepted_draft_record']);pointer=read(dr['current_pointer'])
 else:
  assert d['status']=='current' and d['native_attempts']==0 and d['process_attempts']==[]
  dr=c['draft'];cand=read(dr['pending_review_record']);detailref=cand['documents'][0]['detail'];accepted=read(dr['promoted_owner_result']['record']);pointer=read(dr['promoted_owner_result']['current_pointer'])
 detail=read(detailref);read(dr['manifest']);read(dr['layout_review']);inspect=read(detail['inspection'])
 assert detail['page_count']==3 and len(detail['page_previews'])==3 and detail['elapsed_milliseconds']<=300000
 runs={}
 for k in ['compile_run','query_run','pdf_run']:
  run=read(detail[k]);assert run['status']=='passed' and run['exit_code']==0 and run['terminal_reaped'] and run['descendants_terminal'] and not run['descendant_inventory_unknown'] and not run['remaining_processes'] and not run['errors']
  runs[k]={x:run[x] for x in ['status','exit_code','elapsed_seconds','terminal_reaped','descendants_terminal','descendant_inventory_unknown','remaining_processes','errors','profile','qualification','peak_sampled_rss_bytes','peak_sampled_staging_bytes']}
 assert any(r['path']=='aether-flow-ontology/publication/shared/bibliography.yml' and r['sha256']=='28cb37b30a50ec7a5b78a0d4d0a1acc9850c42697c0949d03cd1f2edbfc97acf' for r in detail['sources'])
 summaries[tag]={'candidate':cr,'source':c['source'],'current_pure_applicability':app,'document':detailref,'document_elapsed_milliseconds':detail['elapsed_milliseconds'],'page_count':3,'runs':runs,'accounting':cand['accounting'],'pdf_inspection':detail['inspection']}
total=0;checked=[]
for (path,h),r in sorted(refs.items()):
 actual=ref(path)
 if actual!=r:
  assert path==str((TASKDIR/'task.json').relative_to(ROOT)) and h=='203b13f8900da3a5698481d8a8b13c463e3dbd825337864d9556596c10d64e05',(r,actual)
  captured=ref(str((TASKDIR/'artifacts/orchestration/work/G5-PROJECTOR-A/current-read-admission-round5.json').relative_to(ROOT)));assert captured['sha256']==h
  temporal.append({'historical_live_path_at_read':r,'exact_retained_capture':captured,'disposition':'Task778 read-time binding, not current canonical Task786. Captured exact bytes preserve the old admission; later serial owner events are expected.'});continue
 total+=(ROOT/path).stat().st_size;checked.append(r)
report={'status':'exact_reference_and_operational_inspection_passed','candidate_read_boundary':ref(str((BASE/'projector-r5-mapped-native-roster.json').relative_to(ROOT))),'task_revision':786,'scope':'Both full current candidate packets, both current pure reader sources and both narrative sources read after actual mapped continuations. This report verifies exact direct references, expanded pure reports/new delivery/manifest/detail/run records and unchanged source identity. No duplicate compiler, raw-export audit or producer operation. Scientific/comparative feedback remains withheld pending both current first assessments. Actual page visual inspection separately pending.','summaries':summaries,'checked_references':checked,'unique_current_references':len(checked),'bytes_rehashed':total,'temporal_references':temporal,'unexplained_mismatches':0,'native_calls':0,'elapsed_seconds':time.monotonic()-start}
p=save('projector-r5-candidate-operational-inspection.json',report);print(json.dumps({'reference':ref(p),'refs':len(checked),'bytes':total,'temporal':len(temporal)}))
