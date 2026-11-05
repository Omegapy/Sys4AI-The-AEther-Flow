"""Inspect the actual stopped R5 handoff; reuse completed public/native evidence."""
from team import *
from datetime import datetime,timezone
W=TASKDIR/'artifacts/orchestration/work/G5-CORPUS-SEN/round5'
checked={}
def two(r):return {k:r[k] for k in ('path','sha256')}
def check(r):
 p=ROOT/r['path'];b=p.read_bytes();assert hashlib.sha256(b).hexdigest()==r['sha256'],r['path']
 if 'bytes' in r:assert len(b)==r['bytes']
 prior=checked.setdefault(r['path'],{**two(r),'bytes':len(b)});assert prior['sha256']==r['sha256'];return b
def read(r):return json.loads(check(r if isinstance(r,dict) else ref(r)))
def walk(v):
 if isinstance(v,dict):
  if {'path','sha256'}<=set(v):check(v)
  for x in v.values():walk(x)
 elif isinstance(v,list):
  for x in v:walk(x)
def keep(n,v):
 p=BASE/n
 with p.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
 return ref(p)
s=state();o=s['orchestration'];task=ref(TASKDIR/'task.json')
assert s['revision']==1576 and s['status']=='open' and o['stage']=='active' and o['writer']=='/root/migration_manager_g5' and o['generation']==5
source=ref(W/'synthesis.json');assert source['sha256']=='2a5c837a632c5108ed367af44711c81c9e9b3ea46d75f5b73d09db69f30946a0'
final=read(source);walk(final)
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'));import orchestration_state as owner
st=owner.current_subtask(o,'CORPUS-INVENTORY',s,ROOT,TASKDIR);assert st['round']==5 and final['baseline']['sha256']==st['digest']
cids=owner.candidate_set(o,'CORPUS-INVENTORY',s,ROOT,TASKDIR);rids=owner.review_set(o,'CORPUS-INVENTORY',cids,ROOT,TASKDIR)
assert set(cids)==set(final['candidate_ids']) and set(rids)==set(final['review_ids'])
assert [x['criterion'] for x in final['criteria']]==st['baseline']['criteria']
assert all(x['disposition']=='satisfied_in_current_senior_synthesis_proposal' for x in final['criteria'])
for key,ids,field in [('current_candidates',cids,'candidates'),('current_reviews',rids,'reviews')]:
 expected=[]
 for ident in ids:
  r=o[field][ident];aid=r['artifact_id'] if field=='candidates' else r['findings'];expected.append(artifact_ref(aid))
 assert [two(r) for r in final[key]]==expected
tr=ref(BASE/'corpus-SEN-reader-round5-terminal-observation.json');terminal=read(tr)
assert terminal['source']==terminal['owner_completion_message']['artifact']==source
assert terminal['writer_terminal']['exit_code']==0 and terminal['writer_terminal']['chunk_id']=='322405'
native=next(r for r in terminal['receipt']['result']['agents'] if r['agent_name']==final['native_id'])
assert set(native['agent_status'])=={'completed'} and str(ROOT/source['path']) in native['agent_status']['completed']
owned=read(final['terminal_observations']);walk(owned)
assert owned['remaining_native_or_helper_handles']==final['stopped_write_return']['remaining_native_handles']==[]
assert final['stopped_write_return']['writer_pid']==owned['final_writer_pid']==terminal['writer_terminal']['pid']==10804
pids=owned['observed_absent_pids']+[10804];assert len(pids)==26 and len(set(pids))==26
ps=subprocess.run(['ps','-p',','.join(map(str,pids)),'-o','pid=,ppid=,stat=,args='],capture_output=True,text=True)
assert ps.returncode==1 and not ps.stdout.strip()
shells=read(owned['actual_outer_returns'])['groups']
for name,chunk in [('current_build','4cec6c'),('promotion','7017d2'),('final_delivery_freshness','0d5a20'),('final_pending','3d00a2')]:
 assert shells[name][-1]['exit_code']==0 and shells[name][-1]['chunk_id']==chunk
assert shells['refused_build']['exit_code']==78 and shells['refused_build']['chunk_id']=='216a27'
for name in ['all_page_review_writer','final_digest','final_checkpoint_content_read','originating_page_applicability','read_provenance_writer']:assert shells[name]['exit_code']==0
support=read(owned['actual_support_returns']);assert support['terminal']['exit_code']==0 and support['terminal']['chunk_id']=='bc32ac'
sub=read(owned['substantive_returns']);failed={(r['result']['chunk_id'],r['result']['exit_code']) for r in sub['results'] if r['result'].get('exit_code',0)!=0}
assert failed=={('5d5ac6',1),('216a27',78)}
assert len(owned['native_runs'])==3
for summary in owned['native_runs']:
 run=read(summary['record']);walk(run)
 for k in ['status','exit_code','terminal_reaped','descendants_terminal','descendant_inventory_unknown','remaining_processes','stdout','stderr']:assert run[k]==summary[k]
 assert run['status']=='passed' and run['exit_code']==0 and run['terminal_reaped'] and run['descendants_terminal']
 assert not run['descendant_inventory_unknown'] and run['remaining_processes']==[] and not run['errors'] and not run['killed']
pres=read(final['preservation']);walk(pres)
prior=read(pres['prior_own_manifest']);assert len(prior['files'])==pres['prior_own_count']==417 and pres['prior_own_checked']
walk(prior)
assert len(pres['current_selected_references'])==pres['current_selected_count']==263 and len(pres['current_native_references'])==46 and pres['mismatches']==[]
assert two(pres['task_before'])==two(pres['task_after'])==task
reader=read(final['reader_applicability']);walk(reader);common=read(reader['source']);operation=read(reader['operation'])
assert operation['operation']==common['operation']=='records_v2.validate'
assert operation['binding']==common['binding'] and operation['arguments']==common['arguments']
assert operation['observed_task_revision']==common['observed_task_revision']==1543
assert two(reader['operation']) in [two(r) for r in common['evidence']]
for a,b in [('actual_result','result'),('actual_terminal','terminal')]:assert two(reader[a])==two(common[b])
assert reader['unique_references']==1796 and reader['bytes']==4873118991 and not reader['mismatches'] and reader['current_register_projections_match']
assert two(reader['task_before'])==two(reader['task_after'])==task
assert len(reader['identity_checks'])==len(common['full_identity_scope']['shards'])==12
identities=[]
for ownref,oldref in zip(reader['identity_checks'],common['full_identity_scope']['shards']):
 own=read(ownref);old=read(oldref);assert own['source']==oldref and not own['mismatches'] and len(own['references'])==len(old)
 for observed,expected in zip(own['references'],old):
  assert two(observed)==expected and observed['bytes']==(ROOT/observed['path']).stat().st_size
 identities+=own['references']
assert len(identities)==len({(r['path'],r['sha256']) for r in identities})==1796 and sum(r['bytes'] for r in identities)==4873118991
check(ref(W/'check_support.py'))
for name in ['own_legacy_audit','own_legacy_family']:
 r=read(final[name]);assert r['exit_code']==0 and r['terminal'] and not r['stderr'] and r['task_before']==r['task_after'];json.loads(r['stdout'])
nd=final['native_delivery'];attempt=read(nd['candidate']);accepted=read(nd['accepted_record']);skip={'state','candidate','layout_review'}
assert {k:v for k,v in attempt.items() if k not in skip}=={k:v for k,v in accepted.items() if k not in skip}
assert attempt['state']=='pending_review' and attempt['candidate'] is None and attempt['layout_review'] is None
assert accepted['state']=='accepted' and accepted['candidate']==two(nd['candidate']) and accepted['layout_review']==two(nd['all_page_review'])
walk(attempt)
for name in ['actual_build','actual_promotion']:
 r=read(nd[name]);assert r['exit_code']==0 and r['process_terminal'] and r['stderr']=='' and json.loads(r['stdout'])==r['result']
fresh=read(nd['freshness']);assert fresh['result']['status']=='current' and fresh['result']['checkpoint']=='final_delivery' and fresh['result']['record']==two(nd['accepted_record'])
pointer=read(nd['current_pointer']);assert pointer['state']=='current' and pointer['record']==two(nd['accepted_record']) and pointer['latest_failure'] is None and pointer['publication'] is None and pointer['manifest']==two(nd['manifest'])
inspections=[ref(BASE/n) for n in ['corpus-manager-SEN-reader-round5-data-inspection.json','corpus-manager-SEN-reader-round5-contract-inspection.json','corpus-manager-SEN-reader-round5-source-inspection.json','corpus-manager-SEN-reader-round5-page-observation.json']]
data,contract,sourceobs,page=[read(r) for r in inspections]
for v in (data,contract,sourceobs,page):walk(v)
assert data['selected_inventory']==contract['selected_inventory']==two(final['selected_inventory'])
assert contract['implementation_contract']==two(final['implementation_contract']) and contract['material_dispositions']==two(final['material_dispositions'])
assert sourceobs['source']==page['source']==two(nd['selected_source']) and page['all_selected_pages_inspected'] and page['page_count']==nd['page_count']==12
assert page['candidate']==two(nd['candidate']) and page['pdf']==two(nd['PDF']) and page['layout_review']==two(nd['all_page_review'])
assert [r['image'] for r in page['pages']]==attempt['documents'][0]['page_previews']
for rr in final['collaboration_checkpoints']['records']:
 r=read(rr);assert r['returncode']==0 and r['stderr']=='' and r['task_before']==r['task_after'] and r['task_before']['sha256']==task['sha256']
 value=json.loads(r['stdout']);assert value['remaining']==0 and value.get('items',[])==[] and value.get('requests',[])==[]
assert two(final['collaboration_checkpoints']['producer_snapshot'])['sha256']==task['sha256']
val=read(final['data_validation']);av=read(final['assessment_validation']);assert val['status']==av['status']=='passed'
assert val['canonical_claims']==av['actual_A_claim_reuse_rows_checked']==138 and val['dependency_mirrors']==452 and val['open_obligations']==106
assert val['source_group_closure_checks']==190 and len(val['nonowner_extra_routes'])==16
assert ref(TASKDIR/'task.json')==task
dispositions={
 'retained':['Exact current A-R5-C1/B-R5 and mapped passes, all138claim cores/220source duties/190group closures,325crosswalks,42leaves,452mirrors/106open duties/16typed routes.','All9papers/33requirements/34units and individual later duties; both actual representative exports remain completed.','Original A rejection, current correction/pass, all3distinct exposure chains/unknowns, access-before-feedback chronology and actual failed operations/editions remain attributable.'],
 'omitted':['Duplicate organization only; all underlying arguments, source qualifiers, duties and exact predecessor versions retained. No scientific obligation removed.'],
 'differences':{'complementary':'Corrected per-concept homes and complete source-local refinement duties form one coherent inventory.','terminology':'All7dispositions preserved; G48support-only, D02requires_specification and separateG04M/G05T duties.','scope':'Current inventory renewal proposal, not full mathematics or corpus publication.','evidence':'FullcurrentG06/G07projections equal both candidates/live selected register fields; current SEN producer/lineage retains historical origins. Complete types/serializers equal, exports change only target/environment and targets only environment/identity/trust.','exclusive':'Exact4bf7ac62map preimage,27pointers/18logical references plus actual later owner/current metadata; no competing writer.'},
 'assumptions':['Source arena/untyped source motion and independently adopted GR benchmark remain distinct.','Ordered-bilinear pointwise hypotheses unchanged; inventory graph is not an accepted import/proof graph.'],
 'interfaces':['All9document rows/owner/provenance/predecessors and old current metadata preserved; actual manager acceptance and same separate implementer precede map writing.','Shared definition changes require stopped-owner reconciliation and exact input/affected-review renewal.'],
 'requirements':['All3original criteria satisfied at exact current coherent proposal scope only.'],
 'risks':['Historical exposure/read/terminal limitations remain; no pristine-context or new initial-invention claim.','All affected Foundations/current-publication/individual mathematical duties and later units remain.','Original failed ACK/data/root preparation and manager caller-schema failures remain distinct from successful successors.'],
 'verification':['Direct current data/semantic/material/contract/source and all12native pages inspected. All417prior/263selected/46native preservation refs checked.','All12support shards match original1796two-field identities and current sizes, with actual owner full-byte checker/terminal. No duplicate4.8GBmanager traversal or public validator replay claimed.','Actual current build/promotion/freshness/26absentPIDs/finalwriter/nativecompleted and all participant checkpoints preserved.'],
 'unresolved':[]}
refs=keep('corpus-manager-SEN-reader-round5-final-reference-verification.json',{'status':'passed','reference_count':len(checked),'bytes':sum(r['bytes'] for r in checked.values()),'mismatches':[],'references':sorted(checked.values(),key=lambda r:r['path'])})
out=keep('corpus-manager-SEN-reader-round5-inspection.json',{'status':'passed_for_current_proposal_acceptance_only','at':datetime.now(timezone.utc).isoformat(),'handoff':source,'task':task,'task_revision':1576,'terminal_observation':tr,'owned_processes_stopped':True,'all_selected_pages_inspected':True,'criteria':final['criteria'],'selected_inventory':two(final['selected_inventory']),'implementation_contract':two(final['implementation_contract']),'material_dispositions':two(final['material_dispositions']),'prior_substantive_inspections':inspections,'reference_verification':refs,'canonical_dispositions':dispositions,'checks':{'prior_own_files':417,'selected_preservation':263,'native_preservation':46,'common_dependency_shards':12,'retained_common_dependencies':1796,'native_operations':3,'selected_pages':12,'absent_owned_pids':26,'allowed_native_record_lifecycle':True,'current_pointer_freshness_exact':True},'process_observation':{'argv':ps.args,'exit_code':ps.returncode,'stdout':ps.stdout,'stderr':ps.stderr},'reading_provenance':['6b1149 fullactualfinal;9325casemantic/f6b5ffmaterial/9cbea4contracttype/8c9734source;all12pageimagesdirect.','1a1b4d fullterminal/currentpreservation schema/learning;2671e1allactualshell terminalmetadata;d867f5fullreadprovenance/freshness/promotion.','227b0efullstructuralvalidator/37553ddatawriter/2bf85asupportchecker;eacecfnativeoperationalrecords/fulllegacyandfinitevalidationresults.','Prior read-only combined display truncations b845aa/current-source-reference cba815 are not full manual read claims; finite exact comparison and current-bindings932895 recovery establish their specified scope.'],'limits':'No native/public-reader/proof replay, canonical map mutation, manager acceptance, current014verification or full-plan completion. Actual field shapes use selected_source/accepted_record/PDF/page_count and checkpoint records; byte-count refs are projected only where Task envelopes require path/sha256.'})
assert ref(TASKDIR/'task.json')==task
print(json.dumps({'inspection':out,'refs':len(checked),'bytes':sum(r['bytes'] for r in checked.values())}),flush=True)
