"""Current selected native/page inspection, without rendering or validator rerun."""
from team import *
q=BASE.parent/'work/G5-PILOT-DELIVERY/round5'
def load(p):return json.loads(p.read_bytes())
import argparse
ap=argparse.ArgumentParser();ap.add_argument('--bindings-sha256',required=True);args=ap.parse_args()
binding_path=BASE/'pilot-stage012-page-inspection-bindings-round5.json'
assert ref(binding_path)['sha256']==args.bindings_sha256
binding=load(binding_path)
for key in ['candidate','build_result','build_terminal','visual_observation','source_inspection']:
 assert ref(binding[key]['path'])==binding[key],key
visual=load(ROOT/binding['visual_observation']['path'])
assert visual['status']=='reviewed_current_three_pages'
build=load(q/'build-stage012-result.json');c_ref=build['result']['record'];c=load(ROOT/c_ref['path']);m=load(q/'manifest-stage012.json')
review=load(q/'layout-review-stage012.json');pages=load(q/'page-observations-stage012.json');term=load(q/'build-stage012-terminal.json')
assert c_ref==binding['candidate'] and visual['candidate']==c_ref
assert ref(q/'build-stage012-result.json')==binding['build_result']
assert ref(q/'build-stage012-terminal.json')==binding['build_terminal']
assert build['result']['status']=='awaiting_all_page_review' and c['state']=='pending_review'
assert term['session_id']==98678 and build['pid']==57047 and term['terminal']==term['returns'][-1]
assert term['terminal']['exit_code']==0 and 'session_id' not in term['terminal'] and term['terminal']==binding['actual_terminal']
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
add(binding['visual_observation']);add(binding['source_inspection']);add(visual['retained_footer_evidence']);add(visual['index_correction'])
for row in visual['exact_output_identity_comparisons']:
 add(row['previous']);add(row['current']);assert (ROOT/row['previous']['path']).read_bytes()==(ROOT/row['current']['path']).read_bytes()
if pages.get('supporting_manager_observation'):add(pages['supporting_manager_observation'])
for row in pages.get('identity_comparisons',[]):
 add(row['previous']);add(row['current']);assert (ROOT/row['previous']['path']).read_bytes()==(ROOT/row['current']['path']).read_bytes()
assert visual['page_refs']==[r for d in c['documents'] for r in d['page_previews']]
assert len(visual['page_refs'])==3 and visual['material_findings']==[]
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
  expected_profile=('019c8aaad7dd0a73d29af198fe985943aa0c007b1ee978f6cda7e41a7738f58c' if operation=='pdf_run' else '8984d585eaf3725d9da7b77a6faabba61f2ba5c363a3a4af81985e130ff96a01')
  expected_qualification=('da969951ac9f6a83cc8d8287c97e0eebdcccc04af2796c0811add29baafa65b4' if operation=='pdf_run' else 'e22781d3ba3196961930d9ead1bdd7296ea75cadca189bf77e109461dbc95c5a')
  assert run['profile']['sha256']==expected_profile and run['qualification']['sha256']==expected_qualification
  native.append({'id':d['id'],'operation':operation,'record':r,'status':run['status'],'exit_code':run['exit_code'],'terminal_reaped':True,'descendants_terminal':True,'descendant_inventory_unknown':False,'remaining_processes':[],'errors':[],'elapsed_seconds':run['elapsed_seconds'],'execution_policy_forms':execution,'profile':run['profile'],'qualification':run['qualification']})
 assert len(labels)==(15 if d['id']=='observer-rest-projector-pilot' else 4)
 docs.append({'id':d['id'],'pdf':d['outputs'][0],'pages':d['page_previews'],'detail':d['detail'],'inspection':detail['inspection'],'page_count':d['page_count'],'labels':labels,'whole_document_milliseconds':detail['elapsed_milliseconds'],'blank_author_and_creationDate':True,'channel':declaration['channel']})
assert len(native)==6 and sum(d['page_count'] for d in docs)==3
out={'status':'passed_current_pages_and_native_records','candidate':c_ref,'task_revision':1325,'worker_layout_review':ref(q/'layout-review-stage012.json'),'worker_page_observations':ref(q/'page-observations-stage012.json'),'source_inspection':binding['source_inspection'],'manager_visual_observation':binding['visual_observation'],'manager_visual_method':visual['method'],'manager_findings':visual['findings'],'documents':docs,'native_operations':native,'operation_counts':{'new':6,'reused':0},'non_tex_route':'Actual selected commands are Typst compile/eval and fixed isolated Python PDF inspection. Each complete policy is hash-checked; balanced top-level forms show deny-default and only the bound selected executable (PDF also sandbox-exec parent). This supports admitted-route TeX unavailability, not host-wide absence. Exact current R12/native and R9/PDF profiles/qualifications are bound without a qualification rerun.','build_result':binding['build_result'],'build_terminal':binding['build_terminal'],'actual_build_terminal':term['terminal'],'build_wrapper_seconds':build['wrapper_seconds'],'current_reference_count':len(refs),'current_reference_bytes':sum((ROOT/r['path']).stat().st_size for r in refs.values()),'mismatches':[],'references':list(refs.values()),'remaining':'Supported draft promotion/linkage and final original012 handoff/terminals; original013 later separate release. No scientific delivery completion claimed.'}
p=BASE/'pilot-stage012-manager-page-observations-round5.json'
with p.open('x') as f:json.dump(out,f,indent=2);f.write('\n')
print(json.dumps({'inspection':ref(p),'references':len(refs),'mismatches':0,'pages':3,'new_operations':6}),flush=True)
