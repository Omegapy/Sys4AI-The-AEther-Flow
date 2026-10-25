import hashlib,json,datetime
from pathlib import Path
import pymupdf
ROOT=Path(__file__).resolve().parents[4]
BASE=Path(__file__).resolve().parent
WORK=ROOT/'Tasks/Task-full-lean-4-and-typst-migration-2026-10-10--66C3AADA/artifacts/orchestration/work'
def sha(raw):return hashlib.sha256(raw).hexdigest()
def ref(p):return {'path':str(p.relative_to(ROOT)),'sha256':sha(p.read_bytes())}
refs={};spans={};parsed=[];visual=[];native=[]
def walk(v):
 if isinstance(v,dict):
  if isinstance(v.get('path'),str) and isinstance(v.get('sha256'),str) and len(v['sha256'])==64:
   refs[(v['path'],v['sha256'])]=v
  if all(k in v for k in ['source','start_line','end_line','span_sha256']):
   s=v['source']; key=(s['path'],s['sha256'],v['start_line'],v['end_line'],v['span_sha256']);spans[key]=v
  for x in v.values():walk(x)
 elif isinstance(v,list):
  for x in v:walk(x)
def read(p):
 d=json.loads(p.read_bytes());parsed.append(ref(p));walk(d);return d
for slot,attempt in [('A','8acaaa99bed143b8af4732709688a432'),('B','6a6c4fe390034eb09d952e0b305fd149')]:
 p=WORK/f'G5-CORPUS-{slot}/round1';idx=read(p/'inventory-index.json');read(p/'candidate.json')
 selected=(idx['claims']+idx['coverage']+[idx['paper_packets'],idx['comprehensive_mapping'],idx['presentation']]) if slot=='A' else (idx['leaves']+idx['individual_items']+[idx['packets']])
 for x in selected:read(ROOT/x['path'])
 review=read(p/('layout-review.json' if slot=='A' else 'layout-review-r2.json'))
 record=read(ROOT/review['candidate']['path'])
 docdir=p/f'delivery/attempts/{attempt}/documents/corpus-inventory-{slot.lower()}'
 detail=read(docdir/'document.json');inspection=read(docdir/'pages/inspection.json')
 for name in ['compile','query','pdf']:
  r=read(docdir/f'{name}-run.json')
  native.append({'candidate':slot,'operation':name,'reference':ref(docdir/f'{name}-run.json'),'status':r.get('status'),'exit_code':r.get('exit_code'),'termination':r.get('termination'),'errors':r.get('diagnostics',{}).get('errors'),'resource':r.get('resources')})
 pages=[]
 for page in review['documents'][0]['pages']:
  ip=ROOT/page['path'];im=pymupdf.Pixmap(str(ip));raw=im.samples;region=b''.join(raw[y*im.stride+x*im.n:y*im.stride+x*im.n+3] for y in range(1214,1273) for x in range(102,836));pages.append({'page':page,'size':[im.width,im.height],'footer_region_sha256':sha(region)})
 visual.append({'candidate':slot,'pdf':review['documents'][0]['pdf'],'pages':pages,'actual_all_pages_viewed':list(range(1,9)),'visual_observation':'Manager directly viewed every actual PDF-derived PNG after both reviewer launches and the first-assessment barrier. Body text, equations, symbols, draft/proposal limits and page numbers are readable. No material clipping, overlap or broken equations observed. A pages 1,4,7 and B pages 2,5,8 visibly show complete credit; equal pixel-region hashes below substantiate the repeated footer on other pages without rerendering.','metadata':inspection.get('metadata'),'limits':'Layout/context observation only; inventory semantics and mandatory correction findings are separate. No rerender, native build, proof validation or qualification was run.'})
checked=[];bad=[]
for path,want in sorted(refs):
 p=ROOT/path
 try:
  b=p.read_bytes();actual=sha(b);row={'path':path,'expected':want,'actual':actual,'bytes':len(b)};checked.append(row)
  if actual!=want:bad.append(row)
 except Exception as e:bad.append({'path':path,'error':type(e).__name__+': '+str(e)})
span_bad=[]
for (path,source_hash,lo,hi,want),v in spans.items():
 b=(ROOT/path).read_bytes();lines=b.splitlines(keepends=True);got=sha(b''.join(lines[lo-1:hi]))
 if not 1<=lo<=hi<=len(lines) or got!=want:span_bad.append({'path':path,'start':lo,'end':hi,'expected':want,'actual':got})
result={'kind':'manager_corpus_candidate_evidence_and_all_page_inspection','observed_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'reader':ref(Path(__file__).resolve()),'task_revision':json.loads((ROOT/'Tasks/Task-full-lean-4-and-typst-migration-2026-10-10--66C3AADA/task.json').read_bytes())['revision'],'selected_objects':parsed,'exact_reference_checks':checked,'reference_mismatches':bad,'span_count':len(spans),'span_mismatches':span_bad,'visual':visual,'actual_native_records':native,'limits':'Direct selected candidate/index/data/packet/layout/document/run/inspection references and exact spans only, not arbitrary recursive evidence parsing or proof revalidation. Byte/span checks do not establish semantic claim equivalence. Both full mapped reviews and mandatory-correction dispositions remain required.'}
out=BASE/'corpus-manager-candidate-evidence-r1.json'
with out.open('x') as f:json.dump(result,f,indent=2);f.write('\n')
print(json.dumps({'result':ref(out),'references':len(checked),'bytes':sum(x['bytes'] for x in checked),'mismatches':bad,'spans':len(spans),'span_mismatches':span_bad,'footer_hashes':{x['candidate']:sorted(set(p['footer_region_sha256'] for p in x['pages'])) for x in visual},'native':native},ensure_ascii=False))
