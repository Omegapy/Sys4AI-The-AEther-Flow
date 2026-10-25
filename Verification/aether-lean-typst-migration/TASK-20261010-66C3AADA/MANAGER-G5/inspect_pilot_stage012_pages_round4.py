"""Current selected native/page inspection, without rendering or validator rerun."""
from team import *
q=BASE.parent/'work/G5-PILOT-DELIVERY/round4'
def load(p):return json.loads(p.read_bytes())
build=load(q/'build-stage012-result.json');c_ref=build['result']['record'];c=load(ROOT/c_ref['path']);m=load(q/'manifest-stage012.json')
review=load(q/'layout-review-stage012.json');pages=load(q/'page-observations-stage012.json');term=load(q/'build-stage012-terminal.json')
assert c_ref['sha256']=='4272b3d2f4d9c23773a39f91b668be9a2e749c8da1875366d4b61ef1f87b1c4b'
assert build['result']['status']=='awaiting_all_page_review' and c['state']=='pending_review'
assert term['session_id']==30689 and term['pid']==44861 and term['terminal']==term['returns'][-1]
assert term['terminal']['exit_code']==0 and 'session_id' not in term['terminal'] and term['terminal']['chunk_id']=='6d3ad5'
assert review['candidate']==c_ref and c['accounting']['reused_jobs']==[]
refs={}
def add(r):
 assert ref(r['path'])==r,r;refs[(r['path'],r['sha256'])]=r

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
collect(c);collect(review)
for n in ['build-stage012-result.json','build-stage012-terminal.json','page-observations-stage012.json','preparation-and-before-use-provenance.json','prior-runtime-reuse-boundary.json']:add(ref(q/n))
add(pages['supporting_manager_observation'])
for row in pages['identity_comparisons']:
 add(row['previous']);add(row['current']);assert (ROOT/row['previous']['path']).read_bytes()==(ROOT/row['current']['path']).read_bytes()
assert len(pages['identity_comparisons'])==5
native=[];docs=[]
for d in c['documents']:
 detail=load(ROOT/d['detail']['path']);collect(detail)
 declaration=next(x for x in m['documents'] if x['id']==d['id']);assert detail['document_contract']==declaration
 info=load(ROOT/detail['inspection']['path']);assert info['page_count']==d['page_count'] and not info['metadata']['author'] and not info['metadata']['creationDate']
 assert d['page_previews']==detail['page_previews'] and d['outputs']==detail['outputs']
 for image_ref,image_row in zip(d['page_previews'],info['pages']):assert image_ref['sha256']==image_row['sha256']
 labels=None
 for operation in ['compile_run','query_run','pdf_run']:
  r=detail[operation];run=load(ROOT/r['path']);add(r)
  assert run['status']=='passed' and run['exit_code']==0 and run['terminal_reaped'] and run['descendants_terminal']
  assert not run['descendant_inventory_unknown'] and run['remaining_processes']==[] and run['errors']==[] and run['stderr']=='' and run['killed']==[] and run['stop_reason'] is None
  assert hashlib.sha256(run['policy'].encode()).hexdigest()==run['policy_sha256']
  top=forms(run['policy']);execution=[x for x in top if 'process-' in x]
  assert '(version 1)' in top and '(deny default)' in top and len(execution)==1
  if operation=='pdf_run':
   assert run['kind']=='native_pdf_run' and run['argv'][1:4]==['-I','-S','-B'] and run['argv'][5]=='_child'
   assert json.loads(run['argv'][6])['operation']=='inspect'
   assert 'process-path "/usr/bin/sandbox-exec"' in execution[0]
  else:
   assert run['tool']=='typst' and run['requested_arguments'][0]==('compile' if operation=='compile_run' else 'eval')
   assert run['argv'][0].endswith('/typst') and execution[0]=='(allow process-exec (literal '+json.dumps(run['argv'][0])+'))'
  if operation=='query_run':
   labels=json.loads(run['stdout']);assert len({r['label'] for r in labels})==len(labels) and all(r['matches']==1 for r in labels)
  add(run['profile']);add(run['qualification'])
  native.append({'id':d['id'],'operation':operation,'record':r,'status':run['status'],'exit_code':run['exit_code'],'terminal_reaped':True,'descendants_terminal':True,'descendant_inventory_unknown':False,'remaining_processes':[],'errors':[],'elapsed_seconds':run['elapsed_seconds'],'execution_policy_forms':execution,'profile':run['profile'],'qualification':run['qualification']})
 assert len(labels)==(15 if d['id']=='observer-rest-projector-pilot' else 4)
 docs.append({'id':d['id'],'pdf':d['outputs'][0],'pages':d['page_previews'],'detail':d['detail'],'inspection':detail['inspection'],'page_count':d['page_count'],'labels':labels,'whole_document_milliseconds':detail['elapsed_milliseconds'],'blank_author_and_creationDate':True,'channel':declaration['channel']})
assert len(native)==6 and sum(d['page_count'] for d in docs)==3
out={'status':'passed_current_pages_and_native_records','candidate':c_ref,'task_revision':1160,'worker_layout_review':ref(q/'layout-review-stage012.json'),'worker_page_observations':ref(q/'page-observations-stage012.json'),'source_inspection':ref(BASE/'pilot-stage012-source-inspection-round4.json'),'manager_visual_method':'Direct view_image(original) of all three selected current PNGs, no PDF rendering or generated image file.','manager_findings':{'main_page1':'Complete abstract, explicit positive c and ordered bilinear premises, normalization, projector definition and cancellation readable; equations and citation resolved. Pointwise/no-source-recovery scope explicit. Revision/credit line directly legible.','main_page2':'Idempotence follows orthogonality, concrete product model and separate nonzero argument readable; dimensions/units, no positivity/image-dimension/global/source claims and full remaining-migration limit explicit. van Elst citation/reference, Cargese/Lachieze-Rey diacritics, pages1-116 and URL legible. No material clipping/overlap/glyph issue.','note_page1':'Unresolved specification and not accepted proof stated in title/subtitle/body; four sections and formula readable, no reconstruction or impossibility claim. research_draft visible. No material page issue.','footer_limit':'Small page2/note footer not fully resolved in this fullpage view; exact whole-PDF/PNG byte equality to the retained manager all-page/pixel observation fc29c5f5 supports that unchanged credit. No new crop/pixel computation claimed.'},'retained_footer_evidence':pages['supporting_manager_observation'],'exact_output_identity_comparisons':pages['identity_comparisons'],'documents':docs,'native_operations':native,'operation_counts':{'new':6,'reused':0},'non_tex_route':'Actual selected commands are Typst compile/eval and fixed isolated Python PDF inspection. Each complete policy is hash-checked; balanced top-level forms show deny-default and only the bound selected executable (PDF also sandbox-exec parent). This supports admitted-route TeX unavailability, not host-wide absence. Current R10/native and R8/PDF profiles/qualifications are exact; no qualification rerun.','build_result':ref(q/'build-stage012-result.json'),'build_terminal':ref(q/'build-stage012-terminal.json'),'actual_build_terminal':term['terminal'],'build_wrapper_seconds':build['wrapper_seconds'],'display_boundaries':'Combined initial765671/1982a2 inspection truncated repeated font/reference arrays; relevant candidate/document/inspection metadata recovered5e4f9e and complete declaration equality checked. Policy print995ed9 truncated; balanced operative-form reads7f8c2c/cc95b0 recover exact required forms. No complete manual graph or policy-file read claimed.','read_only_inspection_failure':{'tool_chunk':'7f8c2c','exit_code':1,'error':"KeyError: 'tool' on PDF record after two complete native rows",'disposition':'Read-only schema projection corrected to present fields; remaining four records inspected cc95b0. No source/owner/producer change or repeat run.'},'current_reference_count':len(refs),'current_reference_bytes':sum((ROOT/r['path']).stat().st_size for r in refs.values()),'mismatches':[],'references':list(refs.values()),'remaining':'Supported draft promotion/linkage and final original012 handoff/terminals; original013 later separate release. No scientific delivery completion claimed.'}
p=BASE/'pilot-stage012-manager-page-observations-round4.json'
with p.open('x') as f:json.dump(out,f,indent=2);f.write('\n')
print(json.dumps({'inspection':ref(p),'references':len(refs),'mismatches':0,'pages':3,'new_operations':6}),flush=True)
