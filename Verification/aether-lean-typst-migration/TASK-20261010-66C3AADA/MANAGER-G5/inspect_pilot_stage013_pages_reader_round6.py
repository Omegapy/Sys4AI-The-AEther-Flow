"""Inspect actual scientific candidate with exact retained all-page visual evidence."""
from team import *
q=BASE.parent/'work/G5-PILOT-DELIVERY/round6';stage=q/'stage013'
def load(p):return json.loads(p.read_bytes())
import argparse
ap=argparse.ArgumentParser();ap.add_argument('--bindings-sha256',required=True);args=ap.parse_args()
bp=BASE/'pilot-stage013-page-inspection-bindings-reader-round6.json'
assert ref(bp)['sha256']==args.bindings_sha256
b=load(bp)
for key in ['candidate','build_result','build_terminal','preparation_inspection']:
 assert ref(b[key]['path'])==b[key],key
build=load(stage/'build-result.json');term=load(ROOT/b['build_terminal']['path']);c_ref=build['result']['record'];c=load(ROOT/c_ref['path']);m=load(stage/'manifest.json');layout=load(stage/'layout-review.json')
assert c_ref==b['candidate'] and ref(stage/'build-result.json')==b['build_result'] and ref(b['build_terminal']['path'])==b['build_terminal']
assert build['result']['status']=='awaiting_all_page_review' and c['state']=='pending_review'
assert term['session_id']==b['build_session_id'] and term['terminal']==term['returns'][-1]==b['actual_terminal'] and term['terminal']['exit_code']==0 and 'session_id' not in term['terminal']
prior_page_ref=ref(BASE/'pilot-stage012-manager-page-observations-reader-round6.json');assert prior_page_ref['sha256']=='4af48582a99cd401ce6128a5902e92980e6de4044a922d0c549ed46d5fc4e0be';prior_pages=load(ROOT/prior_page_ref['path'])
prior_candidate=load(ROOT/prior_pages['candidate']['path']);prior_docs={d['id']:d for d in prior_candidate['documents']}
assert layout['candidate']==c_ref and len(layout['documents'])==2
assert c['owner_admission']['sha256']=='911d87254fa88ac33664fe1793c6c5a1c8f6ff6261bfc7c99bb5d81cfedaa307'
assert c['runtime']==m['runtime_profile'] and c['prior_record']['sha256']=='ea6d661427116ef1b382e82749cce1bdb40fcd4199bbaae2f05a39facab1d1b9'
refs={}
def add(r):assert ref(r['path'])==r,r;refs[(r['path'],r['sha256'])]=r

def collect(v):
 if isinstance(v,dict):
  if set(v)=={'path','sha256'}:add(v)
  else:
   for x in v.values():collect(x)
 elif isinstance(v,list):
  for x in v:collect(x)

def forms(s):
 start=None;depth=0;quoted=False;esc=False;out=[]
 for i,ch in enumerate(s):
  if quoted:
   if esc:esc=False
   elif ch=='\\':esc=True
   elif ch=='"':quoted=False
  elif ch=='"':quoted=True
  elif ch=='(':
   if depth==0:start=i
   depth+=1
  elif ch==')':
   depth-=1
   if depth==0:out.append(s[start:i+1])
 assert depth==0 and not quoted
 return out
collect(c);collect(layout);add(prior_page_ref);add(b['preparation_inspection']);add(b['build_terminal'])
for n in ['build-result.json','page-observations.json','layout-review.json','manifest.json']:add(ref(stage/n))
identities=[];docs=[];operations=[];counts={'new':0,'reused':0};roots={row['root'] for row in c['accounting']['reused_jobs']}
for doc in c['documents']:
 prior=prior_docs[doc['id']];detail=load(ROOT/doc['detail']['path']);collect(detail)
 declaration=next(d for d in m['documents'] if d['id']==doc['id']);assert detail['document_contract']==declaration
 reused=str((ROOT/doc['detail']['path']).parent.relative_to(ROOT)) in roots;counts['reused' if reused else 'new']+=3
 if reused:assert doc==prior
 observed=next(d for d in layout['documents'] if d['id']==doc['id'])
 assert observed['pages']==doc['page_previews'] and observed['pdf']==doc['outputs'][0] and observed['pages_inspected']==list(range(1,doc['page_count']+1)) and observed['context_sufficient'] and not observed['material_clipping']
 assert doc['page_count']==prior['page_count'] and len(doc['page_previews'])==len(prior['page_previews'])==doc['page_count']
 assert len(doc['outputs'])==len(prior['outputs']) and len(doc['outputs']+doc['page_previews'])==len(prior['outputs']+prior['page_previews'])
 for current,previous in zip(doc['outputs']+doc['page_previews'],prior['outputs']+prior['page_previews']):
  add(current);add(previous);assert current['sha256']==previous['sha256'] and (ROOT/current['path']).read_bytes()==(ROOT/previous['path']).read_bytes()
  identities.append({'current':current,'previous_actual_viewed':previous,'exact_bytes_equal':True})
 info=load(ROOT/detail['inspection']['path']);assert info['page_count']==doc['page_count'] and not info['metadata']['author'] and not info['metadata']['creationDate']
 labels=[]
 for op in ['compile_run','query_run','pdf_run']:
  r=detail[op];run=load(ROOT/r['path']);add(r)
  assert run['status']=='passed' and run['exit_code']==0 and run['terminal_reaped'] and run['descendants_terminal']
  assert not run['descendant_inventory_unknown'] and run['remaining_processes']==[] and run['errors']==[] and run['stderr']=='' and run['killed']==[] and run['stop_reason'] is None
  assert hashlib.sha256(run['policy'].encode()).hexdigest()==run['policy_sha256']
  top=forms(run['policy']);exec_forms=[f for f in top if 'process-' in f];assert '(deny default)' in top and len(exec_forms)==1
  if op=='pdf_run':
   assert run['argv'][1:4]==['-I','-S','-B'] and run['argv'][5]=='_child' and json.loads(run['argv'][6])['operation']=='inspect'
   assert 'process-path "/usr/bin/sandbox-exec"' in exec_forms[0]
  else:
   assert run['tool']=='typst' and run['requested_arguments'][0]==('compile' if op=='compile_run' else 'eval')
   assert exec_forms==['(allow process-exec (literal '+json.dumps(run['argv'][0])+'))']
  if op=='query_run':labels=json.loads(run['stdout']);assert all(x['matches']==1 for x in labels)
  add(run['profile']);add(run['qualification'])
  assert run['profile']['sha256']==('019c8aaad7dd0a73d29af198fe985943aa0c007b1ee978f6cda7e41a7738f58c' if op=='pdf_run' else '8984d585eaf3725d9da7b77a6faabba61f2ba5c363a3a4af81985e130ff96a01')
  assert run['qualification']['sha256']==('da969951ac9f6a83cc8d8287c97e0eebdcccc04af2796c0811add29baafa65b4' if op=='pdf_run' else 'e22781d3ba3196961930d9ead1bdd7296ea75cadca189bf77e109461dbc95c5a')
  operations.append({'document':doc['id'],'operation':op,'reused':reused,'record':r,'elapsed_seconds':run['elapsed_seconds'],'status':'passed','exit_code':0,'terminal_reaped':True,'descendants_terminal':True,'unknown_descendants':False,'remaining_processes':[],'errors':[],'policy_sha256':run['policy_sha256'],'execution_policy_forms':exec_forms,'profile':run['profile'],'qualification':run['qualification']})
 assert len(labels)==(15 if not reused else 4) and len({x['label'] for x in labels})==len(labels)
 docs.append({'id':doc['id'],'detail':doc['detail'],'pdf':doc['outputs'][0],'pages':doc['page_previews'],'reused':reused,'channel':declaration['channel'],'labels':labels,'inspection':detail['inspection'],'blank_author_and_creationDate':True,'whole_document_milliseconds':detail['elapsed_milliseconds']})
assert counts=={'new':3,'reused':3} and len(identities)==5
out={'status':'current_candidate_pages_and_native_records_inspected','candidate':c_ref,'task_revision':1538,'manifest':ref(stage/'manifest.json'),'worker_layout':ref(stage/'layout-review.json'),'worker_page_observations':ref(stage/'page-observations.json'),'prior_manager_visual_observation':prior_page_ref,'visual_scope':'Every current selected PDF/PNG is independently hash- and byte-equal to the exact pages directly viewed by manager at original detail in current round6 original012. Retain those full-page judgments and explicit small-footer/pixel attribution; no fresh manager image view, crop, rerender or new visual judgment is claimed. Worker separately performed fresh original-detail views of all selected pages. The only current declaration changes are main channel/argument metadata; source/claims/context remain exact.','exact_output_identity':identities,'documents':docs,'native_operation_counts':counts,'native_operations':operations,'reuse_scope':'Actual public candidate accounting selects only the exact original012 note root, its1536 admission, genuine accepted record and layout. Three main operations are new current work; note operations retain their original current qualified runtime provenance. No fabricated job reuse or new note execution.','non_tex_route':'Each selected record has passed/exit0/known terminal descendants/no remaining processes. Whole policy hashes match; complete balanced operative execution forms allow only selected Typst compile/eval or fixed isolated PDF Python child under sandbox-exec, with deny-default. Current R12/native and R9/PDF qualification refs exact. Admitted-route unavailability of TeX is supported; no host-wide absence or new qualification claim.','source_inspection':ref(BASE/'pilot-stage012-manager-source-inspection-reader-round6.json'),'preparation_inspection':b['preparation_inspection'],'build_result':ref(stage/'build-result.json'),'build_terminal':b['build_terminal'],'actual_build_terminal':term['terminal'],'build_wrapper_seconds':build['wrapper_seconds'],'reference_count':len(refs),'reference_bytes':sum((ROOT/r['path']).stat().st_size for r in refs.values()),'mismatches':[],'references':list(refs.values()),'reading_limit':b['actual_reading_provenance'],'findings':[],'remaining':'Scientific promotion/current pointer, Research linkage, separate full final_delivery freshness and complete owner/writer/native terminal handoff are pending.'}
p=BASE/'pilot-stage013-manager-page-observations-reader-round6.json'
with p.open('x') as f:json.dump(out,f,indent=2);f.write('\n')
print(json.dumps({'inspection':ref(p),'references':len(refs),'mismatches':0,'operation_counts':counts,'exact_selected_file_equalities':len(identities)}),flush=True)
