from pathlib import Path
import json,hashlib,datetime,subprocess
ROOT=Path.cwd();BASE=ROOT/'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/MANAGER-G5';W=ROOT/'Tasks/Task-full-lean-4-and-typst-migration-2026-10-10--66C3AADA/artifacts/orchestration/work/G5-CORPUS-SEN/r1'
def ref(p):
 p=Path(p);p=p if p.is_absolute() else ROOT/p
 return {'path':str(p.relative_to(ROOT)),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()}
def read(p):return json.loads(Path(p).read_text())
def save(p,x):
 with p.open('x') as f:json.dump(x,f,indent=2);f.write('\n')
final=read(W/'synthesis.json');assert ref(W/'synthesis.json')['sha256']=='9579c8b0d54f457a3f5651a82f329a813cadc2c00d782bb63dc57877f6e9e7d3'
seen={};parsed=set();todo=[W/'synthesis.json',W/'data/inventory-index.json',W/'data-validation.json',W/'final-checks.json'];total=0
def refs(x):
 if isinstance(x,dict):
  if isinstance(x.get('path'),str) and isinstance(x.get('sha256'),str):yield {'path':x['path'],'sha256':x['sha256']}
  for v in x.values():yield from refs(v)
 elif isinstance(x,list):
  for v in x:yield from refs(v)
while todo:
 p=todo.pop()
 if str(p) in parsed:continue
 parsed.add(str(p));x=read(p)
 for f in refs(x):
  k=(f['path'],f['sha256'])
  if k in seen:continue
  q=ROOT/f['path'];raw=q.read_bytes();assert hashlib.sha256(raw).hexdigest()==f['sha256'],f
  seen[k]=len(raw);total+=len(raw)
  if q.is_relative_to(W) and q.suffix=='.json' and q.name!='owner-admission.json':todo.append(q)
nd=final['native_delivery'];cand=read(ROOT/nd['candidate']['path']);doc=read(ROOT/cand['documents'][0]['detail']['path']);insp=read(ROOT/doc['inspection']['path']);assert doc['page_count']==8 and insp['metadata']['author']==''
runs=[]
for key in ['compile_run','query_run','pdf_run']:
 x=read(ROOT/doc[key]['path']);assert x['status']=='passed' and x['exit_code']==0 and x['errors']==[] and x['terminal_reaped'] and x['descendants_terminal'] and not x['descendant_inventory_unknown'] and not x['remaining_processes']
 runs.append({'ref':doc[key],'status':x['status'],'seconds':x['elapsed_seconds'],'terminal_reaped':True,'descendants_terminal':True,'descendant_inventory_unknown':False,'remaining_processes':[]})
fresh=read(ROOT/nd['freshness']['path']);assert fresh['result']['status']=='current' and fresh['result']['record']==nd['accepted_edition']
for key in ['build_execution','promotion_execution']:
 x=read(ROOT/nd[key]['path']);assert x['exit_code']==0 and x['process_terminal'] and x['stderr']==''
ps=subprocess.run(['/bin/ps','-p','93501,93502,93526,93528,93540,93602,93603,93635','-o','pid=,ppid=,command='],capture_output=True,text=True);assert ps.returncode==1 and not ps.stdout
pages=cand['documents'][0]['page_previews'];assert len(pages)==8
# Pixel comparison of existing PNGs only; no PDF render or native producer call.
import pymupdf
foot=[]
for f in pages:
 x=pymupdf.Pixmap(str(ROOT/f['path']));s=x.samples;pixels=b''.join(s[(y*x.width+102)*x.n:(y*x.width+836)*x.n] for y in range(1214,1273));foot.append(hashlib.sha256(pixels).hexdigest());assert ref(f['path'])==f
assert len(set(foot))==1 and foot[0]=='90672295b4920007b29eebabca229fc26e2126e84262a6efa08c9c00eda6fc6c'
assert ref(nd['pdf']['path'])==nd['pdf']
checks=[]
for rr in final['collaboration_checkpoints']:
 x=read(ROOT/rr['path']);checks.append({'ref':rr,'record':x})
# Preserve the actual observed native status, with normalized bounded final prose.
receipt={'tool':'collaboration.list_agents','result':{'agents':[{'agent_name':'/root/migration_manager_g5','agent_status':'running'},{'agent_name':'/root/migration_manager_g5/corpus_senior','agent_status':{'completed':'Senior synthesis complete at 9579c8b0d54f457a3f5651a82f329a813cadc2c00d782bb63dc57877f6e9e7d3; all three proposal criteria addressed, eight-page research draft accepted/current, native processes terminal and writes stopped. Canonical map unchanged. Exact manager acceptance and distinct implementation remain required.'}}]}}
terminal=BASE/'corpus-SEN-r1-terminal-observation.json';save(terminal,{'receipt':receipt,'attribution':'Direct collaboration.list_agents after final answer; selected actual entries and normalized bounded completion prose. Not inferred from roster absence. Finalizer exit0 is worker-reported in the actual message, not an independently consumed session.','handoff':ref(W/'synthesis.json'),'process_observation':{'argv':ps.args,'returncode':ps.returncode,'stdout':ps.stdout,'stderr':ps.stderr},'remaining_gates':'Exact manager acceptance then separate implementer; no unit014 completion yet.'})
report={'schema_version':1,'kind':'manager_exact_corpus_senior_inspection','actor':'/root/migration_manager_g5','observed_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'passed_for_current_proposal_acceptance_only','handoff':ref(W/'synthesis.json'),'index':ref(W/'data/inventory-index.json'),'terminal_observation':ref(terminal),'reference_check':{'distinct_path_hash_refs':len(seen),'bytes':total,'own_jsons_read_for_reference_closure':len(parsed),'mismatches':0,'captured_Task_boundary':'Exact owner-admission.json remains hashed opaque retained Task evidence; its Task-relative historical artifact paths are not reinterpreted as project-relative current evidence.'},'data_check':{'direct_semantic_scope':'All 135 corrected A core semantics compared to their exact originating rows; only D02 specification and G48 support wording changed, individually inspected. All 190 B groups and 51 refinements read; 169 exact parent copies compared. Full final exposition, all dispositions, implementation contract and all three criterion narratives read. No new scientific proof or arbitrary semantic-equivalence claim.','data_validation':ref(W/'data-validation.json'),'independent_current_reference_manifest':{'files':200,'bytes':17344178,'mismatches':0},'independent_pointer_identity_checks':2327,'historical_split_disposition':'Initial strict same-ID check flagged G04M/G05T predecessor_row. Direct examination confirms the exact corrected lineage intentionally derives G04M from old G04 and G05T from old G05. Both current originating_A_row identities match. These are historical parent links, not current-row substitution; no source correction required.','prospective_path_grants':70,'cross_owner_prefix_overlaps':0,'future_scope_placeholder':'TASK024 actual admitted evidence root and reviewed map successor is descriptive, not a present grant; later exact manager admission remains required.','claims':138,'individual_source_requirements':220,'crosswalk_rows':325},'pages':{'pdf':nd['pdf'],'pages':pages,'directly_viewed':[1,2,3,4,5,6,7,8],'findings':'All actual pages directly viewed at original detail. Text, ordered projector/tensor equations, conditional coefficient, derivative decomposition, source limits, owner decisions and remaining duties are legible. No clipping, missing glyph or overlap observed. Title hyphenation and compact paragraphs are cosmetic; no optional edit requested.','footer':'Complete credit directly visible on pages1/4/7; identical existing RGB region x102..836,y1214..1273 confirmed across all eight pages. No rerender or image mutation.','footer_rgb_sha256':foot[0],'author_blank':True,'post_view_hashes_exact':True},'native_runs':runs,'document_milliseconds':doc['elapsed_milliseconds'],'freshness':{'ref':nd['freshness'],'status':'current','seconds':fresh['elapsed_seconds'],'no_duplicate_reader':True},'criteria_disposition':final['criteria'],'material_dispositions':final['material_dispositions'],'implementation_contract':final['implementation_contract'],'collaboration_evidence':final['collaboration_checkpoints'],'manager_inspection_attempts':['Read-only schema discovery first assumed packet refs were unnested; KeyError before writes, corrected to packet key.','Read-only PNG comparison first tried absent PIL; ModuleNotFoundError before writes, then used installed pymupdf to inspect existing PNG pixels.','Strict historical parent ID check disposition above retained; no changed source or relaxed current identity check.','First closure inspector descended into captured owner-admission Task history and treated a Task-relative artifact as project-relative (1ff436 FileNotFoundError before report/terminal writes). The exact captured Task remains hashed, not recursively reinterpreted; no dependency predicate was altered.'],'limits':'Acceptance is exact inventory/synthesis proposal only. Canonical map remains unchanged. Distinct implementation, current014 verification and all later scientific/publication/knowledge/qualification work remain. No new native proof/build/qualification or code changes.'}
p=BASE/'corpus-manager-SEN-r1-inspection.json';save(p,report);print(json.dumps({'inspection':ref(p),'terminal':ref(terminal),'refs':len(seen),'bytes':total}))
