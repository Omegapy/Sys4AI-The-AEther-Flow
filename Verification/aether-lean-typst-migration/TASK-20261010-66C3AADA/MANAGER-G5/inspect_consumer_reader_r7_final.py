from team import *
import os
W=BASE.parent/'work/G5-DELIVERY-CHECK/reader-r7';seen={}
def check(r):
 b=(ROOT/r['path']).read_bytes();assert hashlib.sha256(b).hexdigest()==r['sha256'],r['path'];seen[r['path']]={'path':r['path'],'sha256':r['sha256'],'bytes':len(b)};return b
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
s=state();assert s['revision']==1462 and s['status']=='open';o=s['orchestration'];a=o['assignments']['G5-DELIVERY-CHECK'];assert a['state']=='active' and a['round']==7
tr=ref(TASKDIR/'task.json');rr=ref(W/'result.json');assert rr['sha256']=='977c8748e1a8237f45c89101fe263740b38ab4011fc34bdae7c0172229aba83d';r=read(rr);walk(r)
leaf=ref(W/'result-leaf.json');l=read(leaf);assert l['full_result']==rr and not l['scientific_acceptance'] and not l['full_plan_complete']
criteria=read(r['criteria']);walk(criteria);assert criteria['all_three_supported'] and [x['criterion'] for x in criteria['criteria']]==o['subtasks']['DELIVERY-CHECK']['baseline']['criteria']
assert r['failures']==[] and all(r[k]==0 for k in ['new_native_operations','new_promotion_operations','new_render_or_page_view_operations','private_science_disabled_calls','qualification_replays'])
ad=read(r['current_admission']);assert ad['task_revision']==1462 and check(ad['snapshot'])==check(tr)
release=read(r['release']);assert release['task_revision']==1462 and release['status']=='released'
pr=read(r['preservation']);walk(pr);assert pr['status']=='all_selected_exact_bytes_preserved' and pr['task']['current_sha256']==tr['sha256']
packet=read(pr['context_packet']);assert packet['context']==a['context'] and len(a['context'])==79;walk(packet['context'])
prior=read(pr['prior_own_files']);assert len(prior['files'])==prior['count']==pr['prior_own_count']==251;walk(prior['files'])
app=read(r['source_applicability']);assert app['reference_count']==len(app['references'])==59 and app['document_count']==len(app['documents'])==1 and app['accepted_result_siblings']==0;walk(app)
sep=read(r['qualification_separation']);assert sep['checked_paths']==len(sep['all_contained_reference_paths'])==60 and not sep['overlap'];walk(sep)
assert sep['actual_grants']==a['fit']['writes']
fresh=read(r['public_freshness']);walk(fresh);assert fresh['status']=='passed' and fresh['result']['status']=='current' and fresh['result']['checkpoint']=='final_delivery' and fresh['result']['record']==r['accepted_record']
assert fresh['native_attempts']==[] and fresh['unchanged'] and fresh['before']==fresh['after'] and fresh['before']['task']==tr['sha256']
assert fresh['seconds']==r['public_freshness_seconds']<300 and fresh['new_native_render_view_promotion_operations']==0
record=read(r['accepted_record']);pointer=read(r['current_pointer']);cap=read(r['returned_current_record_capture']);assert cap['record']==record and cap['returned_reference']==r['accepted_record']==pointer['record']
manifest=read(app['manifest']);review=read(record['layout_review']);candidate=read(record['candidate']);walk(record);walk(manifest);walk(review);walk(candidate)
assert record['documents']==candidate['documents'] and record['implementation']==app['implementation']
assert len(manifest['documents'])==len(record['documents'])==len(review['documents'])==1
for md,doc,view in zip(manifest['documents'],record['documents'],review['documents']):
 assert md['channel']=='research_draft' and all(md[k]==[] for k in ['formal_evidence','problem_refs','result_refs','correspondence_refs','scientific_review_refs','editorial_review_refs'])
 assert doc['page_count']==len(doc['page_previews'])==len(view['pages'])==1 and view['pages_inspected']==[1] and view['pages']==doc['page_previews'] and view['pdf']==doc['outputs'][0]
 assert len(doc['outputs'])==1
visual=read(r['retained_observations']['visual_observation']);walk(visual)
for run in r['retained_observations']['three_native_operations']:
 actual=read(run['reference']);assert run['observed_in_round']==6 and actual['status']=='passed' and actual['exit_code']==0 and actual['terminal_reaped'] and actual['descendants_terminal'] and actual['remaining_processes']==[] and not actual['descendant_inventory_unknown'];walk(actual)
assert len(r['retained_observations']['three_native_operations'])==3
adinspection=read(ref(BASE/'consumer-reader-r7-admission-inspection.json'));assert adinspection['qualification_nonoverlap_reconstructed']
read(ref(BASE/'consumer-four-module-r6-final-manager-inspection.json'))
# Same exact page/PDF versions were directly inspected by manager in R6; no new view is claimed.
page=record['documents'][0]['page_previews'][0];pdf=record['documents'][0]['outputs'][0];assert page['sha256']=='e8250ef151f7a977d687db73ed67eb2808e7f23f3934b3a14b910dc31160014e' and pdf['sha256']=='82463788bbb9bbe2399c3475e5d07174c40ee50dfbfaed2ae26536a07f26ab6c'
baseitems=None
for cr in r['checkpoints']:
 cp=read(cr);assert cp['remaining']==0 and cp['total']==cp['returned_total']==5;items=[];offset=0
 for p in cp['pages']:
  pg=read(p);assert pg['exit_code']==0 and pg['stderr']=='';d=pg['result'];assert d['offset']==offset and d['checkpoint']=='609fe66ea361ab3fc0d5bc4231e82de919dc19dc9c8e8b0a57cc3ffd836c5d6b';offset+=d['returned'];items+=d['items']
 assert len(items)==offset==5 and d['remaining']==0
 for item in items:assert read(item['source'])['payload']==item['message']
 if baseitems is not None:assert items==baseitems
 baseitems=items
pend=read(r['final_pending']);assert pend['exit_code']==0 and pend['result']=={'persistence_is_delivery':False,'remaining':0,'requests':[],'wake':False}
ops=read(r['operation_terminals']);walk(ops);assert ops['active_native_or_reader_handles']==[] and ops['public_freshness']=={'exit_code':0,'initial_chunk':'d13da2','session_id':17103,'terminal_chunk':'9f2e49','writer_pid':7085}
termref=ref(W/'final-writer-terminal.json');term=read(termref);walk(term);assert term['final_writer']=={'exec_session_id':None,'exit_code':0,'observed_terminal':True,'pid':7145,'terminal_chunk_id':'39053b'} and term['pending_native_reader_or_result_writer_handles']==[]
assert term['immutable_outputs']['result.json']==rr and term['immutable_outputs']['result-leaf.json']==leaf
pids=[6661,6688,6840,6915,7031,7085,7145,7181];absent=[]
for pid in pids:
 try:os.kill(pid,0)
 except ProcessLookupError:absent.append(pid)
 else:raise AssertionError(('recorded_pid_present',pid))
final='7of9: R7 completed. All three criteria are supported by current admission and a successful public freshness check.\n\nThe R6 build, page review and promotion retain their original attribution. All 251 prior files and 79 inputs remain unchanged. All writers exited successfully; writes are stopped.\n\n[Result handoff](/Volumes/P-SSD/AngryOwl/Sys4AI/Projects/Sys4AI-The-AEther-Flow/Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/work/G5-DELIVERY-CHECK/reader-r7/result-leaf.json)\n\nScientific acceptance and full-plan completion remain separate.\n\n'
nr=keep('consumer-reader-r7-final-native-observation.json',{'receipt':{'tool':'collaboration.list_agents','result':{'agents':[{'agent_name':a['native_id'],'agent_status':{'completed':final}}]}},'actual_native_completed':True,'final_writer':term['final_writer'],'receipt_writer':{'pid':7181,'terminal_chunk':'4f83a4','exit_code':0,'attribution':'Actual same-owner tool return reported separately.'},'pid_absences':absent,'remaining_handles':[],'writes_stopped':True})
ir=keep('consumer-reader-r7-final-manager-inspection.json',{'status':'passed_current_engineering_scope','task_revision':1462,'task_snapshot':ad['snapshot'],'baseline':a['baseline'],'round':7,'result':rr,'leaf':leaf,'criteria':r['criteria'],'native_observation':nr,'terminal':termref,'all_three_original_criteria_supported':True,'current_public_freshness':r['public_freshness'],'current_accepted_record':r['accepted_record'],'current_pointer':r['current_pointer'],'reference_count':len(seen),'reference_bytes':sum(x['bytes'] for x in seen.values()),'references':list(seen.values()),'mismatches':[],'inspection_scope':'Full actual result/leaf/criteria/final-writer54112b, complete public callerfbdd96, current returned record/preservation/three actual R6 operations and all four exact checkpoint captures inspected. Manager retained R6 exact sole-page visual observation with current PDF/page byte equality, no new view or native replay. All251 prior files/79contexts/59own-edition refs/60qualification refs exact.','limitations':r['known_limitations'],'current_scientific_acceptance':False,'full_plan_complete':False})
assert ref(TASKDIR/'task.json')==tr
print(json.dumps({'inspection':ir,'native_observation':nr,'refs':len(seen),'bytes':sum(x['bytes'] for x in seen.values()),'task_revision':1462}),flush=True)
