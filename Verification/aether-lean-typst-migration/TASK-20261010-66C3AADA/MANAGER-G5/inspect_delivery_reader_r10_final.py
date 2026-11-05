from team import *
import os,difflib
W=BASE.parent/'work/G5-NATIVE-DELIVERY/reader-r10'
seen={}
def check(r):
 p=ROOT/r['path'];b=p.read_bytes();assert hashlib.sha256(b).hexdigest()==r['sha256'],r['path'];seen[r['path']]={'path':r['path'],'sha256':r['sha256'],'bytes':len(b)};return b
def read(r):return json.loads(check(r))
def walk(v):
 if isinstance(v,dict):
  if isinstance(v.get('path'),str) and isinstance(v.get('sha256'),str):check(v)
  else:
   for x in v.values():walk(x)
 elif isinstance(v,list):
  for x in v:walk(x)
def keep(n,v):
 p=BASE/n
 with p.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
 return ref(p)
s=state();o=s['orchestration'];assert s['revision']==1454 and o['writer']=='/root/migration_manager_g5' and o['generation']==5
tr=ref(TASKDIR/'task.json');rr=ref(W/'result.json');assert rr['sha256']=='aad8e9c5e3e062f5f0db9a944b34f67eb680d070a814584cf7a1b09efd88b43e';r=read(rr);walk(r)
leaf=ref(W/'result-leaf.json');l=read(leaf);assert l['result']==rr and l['criteria_count']==4 and l['round']==10
assert [x['text'] for x in r['four_criteria']]==o['subtasks']['NATIVE-DELIVERY']['baseline']['criteria']
assert all(x['disposition']=='supported_at_current_engineering_scope' for x in r['four_criteria']) and r['failed_current_checks']==[] and all(v==0 for v in r['new_operations'].values())
a=o['assignments']['G5-NATIVE-DELIVERY'];assert a['state']=='active' and a['round']==10 and a['native_id']==r['native_id']
p=read(r['packet']);assert p['context']==a['context'];walk(p['context'])
ad=read(r['admission']);assert ad['status']=='passed' and ad['revision']==1454 and ad['current_task']==tr and check(ad['snapshot'])==check(tr)
inv=read(r['current_invocation']);assert inv['status']=='passed' and inv['native_calls']==0 and inv['native_entry_attempts']==[] and inv['current_revision']==1454 and inv['retained_revision']==1254 and inv['retained_consumer_freshness']['status']=='current'
sa=read(r['current_inspection']);walk(sa);assert sa['status']=='passed' and sa['formal_reader_excluded_from_this_fingerprint'] and len(sa['implementation'])==9
record=read(sa['selected_engineering_record']);manifest=read(sa['selected_manifest']);assert record['implementation']==sa['implementation'] and record['manifest']==sa['selected_manifest'];walk(record);walk(manifest)
assert len(manifest['documents'])==len(record['documents'])==len(sa['selected_documents'])==1
md=manifest['documents'][0];sd=sa['selected_documents'][0];assert md['id']==sd['id']=='engineering-runtime' and md['channel']==sd['channel']=='research_draft'
assert all(md[k]==v==[] for k,v in sd['fields'].items());assert [x['role'] for x in md['dependencies']]==sd['dependency_roles'] and 'formal' not in sd['dependency_roles']
assert inv['retained_consumer_record']==sa['selected_engineering_record'] and inv['retained_consumer_binding']==record['owner'] and inv['retained_consumer_admission']==record['owner_admission']
pr=read(sa['current_profiles_equal_retained']['manifest']);profiles=pr['old_profile_files']+pr['new_profile_files'];assert len(profiles)==104;walk(profiles);walk(pr['retained_lifecycle']);assert pr['retained_lifecycle']['tests_run_historically']==19 and pr['retained_lifecycle']['tests_rerun']==0
visual=read(r['retained_operation_evidence']['R9_page_review']);walk(visual);doc=record['documents'][0];assert doc['page_count']==visual['page_count']==len(doc['page_previews'])==len(visual['pages'])==1 and len(doc['outputs'])==1
assert check(doc['outputs'][0])==check(visual['pdf']) and check(doc['page_previews'][0])==check(visual['pages'][0])
old=check(r['caller']['preimage']).decode();new=check(r['caller']['current']).decode();assert ''.join(difflib.unified_diff(old.splitlines(True),new.splitlines(True),fromfile='round9/check_current.py',tofile='reader-r10/check_current.py'))==check(r['caller']['narrow_diff']).decode()
ops=read(r['operations']);walk(ops);assert ops['known_live_exec_handles']==[] and ops['new_native_calls']==0 and ops['current_public_reader']['exit_code']==0 and ops['current_public_reader']['terminal']=='7da63a'
pids=[]
for e in ops['joined_helpers']:
 value=read(e['reference']);assert value['exit_code']==e['exit_code']==0 and value['joined'] is True;pids.append(value['pid']);walk(value)
cp=read(r['collaboration']['final']);walk(cp);assert cp['remaining']==0 and cp['returned_count']==cp['visible_count']==9 and cp['pending']['remaining']==0
items=[];offset=0
for p in cp['pages']:
 pg=read(p);assert pg['offset']==offset and pg['total']==9 and pg['checkpoint']==cp['checkpoint'];offset+=pg['returned'];items+=pg['items']
assert offset==len(items)==9 and pg['remaining']==0
mgr=read(ref(BASE/'delivery-reader-r10-manager-digest.json'));walk(mgr['actual_pages']);assert len(mgr['items'])==10 and mgr['remaining']==0
mm={i['message']['message_id']:i for i in mgr['items']}
for i in items:assert i['source']==mm[i['message']['message_id']]['source'] and i['message']==mm[i['message']['message_id']]['message'];assert read(i['source'])['payload']==i['message']
prior=read(ref(BASE/'delivery-four-module-r9-final-manager-digest-complete.json'));om={i['message']['message_id']:i for i in prior['items']}
for mid,item in om.items():assert mm[mid]['source']==item['source'] and mm[mid]['message']==item['message']
termref=ref(W/'final-outer-terminal.json');term=read(termref);walk(term);assert term['result']==rr and term['leaf']==leaf and term['actual_result_writer']=={'chunk':'241eb1','exit_code':0,'pid':5531} and term['known_live_exec_handles']==[] and term['writes_stopped_after_this_receipt']
pids+= [4788,5531,5553]
absence={}
for pid in sorted(set(pids)):
 try:os.kill(pid,0)
 except ProcessLookupError:absence[str(pid)]='absent'
 else:raise AssertionError(('recorded_pid_still_present',pid))
final='R10 revalidation passed. [Result](/Volumes/P-SSD/AngryOwl/Sys4AI/Projects/Sys4AI-The-AEther-Flow/Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/work/G5-NATIVE-DELIVERY/reader-r10/result.json) covers all four criteria.\n\nPublic readers passed; R9 native/page evidence and all 104 profile files remain preserved. No installed code or profiles changed. Helpers exited cleanly; writes stopped.\n\nManager integration and distinct-consumer validation remain pending.'
nr=keep('delivery-reader-r10-final-native-observation.json',{'receipt':{'tool':'collaboration.list_agents','result':{'agents':[{'agent_name':a['native_id'],'agent_status':{'completed':final}}]}},'actual_native_completed':True,'preceding_observation':'Earlier exact prefix returned running; intervening observation aborted before dispatch on actual final delivery. Subsequent actual prefix observation returned this completed text.','final_writer':term['actual_result_writer'],'receipt_writer':{'pid':5553,'chunk':'d1499c','exit_code':0,'attribution':'Actual original owner tool return reported separately before native final.'},'remaining_handles':[],'writes_stopped':True,'pid_absence':absence})
check(nr);ir=keep('delivery-reader-r10-final-manager-inspection.json',{'status':'passed_current_engineering_scope','task_revision':1454,'task_snapshot':ad['snapshot'],'round':10,'baseline':a['baseline'],'result':rr,'leaf':leaf,'native_observation':nr,'terminal':termref,'current_invocation':r['current_invocation'],'all_four_original_criteria_supported':True,'references':list(seen.values()),'reference_count':len(seen),'reference_bytes':sum(x['bytes'] for x in seen.values()),'mismatches':[],'content_reads':['Complete current result/leaf/terminal a79648, guide11b3ed, source/diff b286af, full public caller01c0d2, actual returned record14ce75, terminal/admission/checkpoint d2f56a.','Actual selected manifest/record fields6c0970/75ce3d and finite source/profile/page/reference equality checked here. No public/native replay; retained manager R9 all-page observation, exact full page and PDF bytes, no new page viewing.','Nine exact historical manager message source/payloads cd280c plus complete new notice529b36; three fresh handling records4ea7a5, current recipient and read receipts preserved.'], 'engineering_limits':r['scope_limits'],'new_native_calls':0,'distinct_current_consumer_pending':True,'current_scientific_acceptance':False,'full_plan_complete':False})
assert ref(TASKDIR/'task.json')==tr
print(json.dumps({'inspection':ir,'native_observation':nr,'refs':len(seen),'bytes':sum(x['bytes'] for x in seen.values()),'task_revision':1454}),flush=True)
