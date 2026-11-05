"""Exact completed R9 senior inspection; no scientific/native reader replay."""
from team import *
raw=(TASKDIR/'task.json').read_bytes();s=json.loads(raw);sha=hashlib.sha256(raw).hexdigest()
assert s['revision']==1515 and sha=='4d7954a77297a9ef0f6367c8f2e305282faa84cc6a1d29c8c1a054a7eeaf8c98'
w=TASKDIR/'artifacts/orchestration/work/G5-PROJECTOR-SEN/round9'
def load(p):return json.loads((ROOT/p).read_bytes())
def exact(r):
 assert ref(r['path'])==r
 return load(r['path'])
def keep(n,o):
 p=BASE/n
 with p.open('x') as f:json.dump(o,f,indent=2);f.write('\n')
 return ref(p)
rref=ref(w/'synthesis-round9.json');assert rref['sha256']=='fe81536e1b949c73d499301607a80fb5267c6f1878b5c93e1f2cd0da40505199'
r=exact(rref);core=exact(r['proposal_core']);assert r['proposal_core']['sha256']=='f1783512e465d595c4369223bf9e088ef37b7522c9fdf36a1e00cb23356d1185'
assert all(r[k]==v for k,v in core.items() if k!='status')
st=s['orchestration']['subtasks']['PROJECTOR'];a=s['orchestration']['assignments']['G5-PROJECTOR-SEN']
assert a['state']=='active' and a['round']==r['round']==9 and r['baseline']['sha256']==st['digest']
assert [x['text'] for x in r['criteria']]==st['baseline']['criteria'] and [x['criterion'] for x in r['criteria']]==[1,2,3]
assert [x['candidate_id'] for x in r['candidates']]==['G5-CANDIDATE-PROJECTOR-A-R9','G5-CANDIDATE-PROJECTOR-B-R9']
assert [x['review_id'] for x in r['reviews']]==['G5-REVIEW-PROJECTOR-A-R9','G5-REVIEW-PROJECTOR-B-R9']
assert set(r['dispositions']['differences'])=={'complementary','terminology','scope','evidence','exclusive'} and not r['dispositions']['unresolved'] and not r['resolved_conflicts']
assert r['selection']['canonical_source']==ref('aether-flow-ontology/lean/AEtherFlow/GRBenchmark/RestSpace.lean')
assert r['selection']['source']['sha256']==r['selection']['canonical_source']['sha256']=='f4d497498c00c2e56772f1a985a9ffaaaab91e86010407d07cd21f6ba7f326da'
assert (ROOT/r['selection']['source']['path']).read_bytes()==(ROOT/r['selection']['canonical_source']['path']).read_bytes()
common=exact(ref(BASE/'inputs-G5-PROJECTOR-round9.json'));assert r['current_prerequisites']['selected_inputs']==common['selected_inputs'] and r['current_prerequisites']['owner_verifications']==common['current_prerequisite_verifications']
material=exact(r['material_packet']);assert r['material_dispositions']['exact_material_refs']==material['material_refs'] and r['material_dispositions']['manager_context']==material['manager_dispositions']
assert r['settings']['evidence']==ref(BASE/'projector-SEN-reader-round9-native-settings.json') and r['settings']['actual_resume_evidence']==ref(BASE/'resume-r1512-native-settings.json')
tr=ref(BASE/'projector-senior-reader-r9-terminal-observation.json');t=exact(tr)
assert t['final_writer']['exit_code']==0 and not t['live_handles'] and t['writes_stopped']
entry=t['native_receipt']['result']['agents'][0];assert entry['agent_name']==r['native_id'] and entry['agent_status']=='completed'
writer=exact(t['final_writer']['record']);assert writer['exit_code']==0 and writer['actual_child_reaped'] and not writer['stderr']
assert json.loads(writer['stdout'])['final']==rref
assert r['terminal_state']['remaining_native_processes']==r['terminal_state']['remaining_subordinate_shell_handles']==[]
assert r['terminal_state']['owned_new_native_operations']==3 and r['terminal_state']['formal_native_campaigns']==r['terminal_state']['qualification_reruns']==r['terminal_state']['repeated_long_scientific_audits']==0
page_ref=ref(BASE/'projector-SEN-reader-round9-manager-page-inspection.json');pv=exact(page_ref)
assert pv['status']=='passed_all_six_page_manager_visual_inspection' and pv['pdf']==r['delivery']['pdf'] and pv['pages']==r['delivery']['pages'] and pv['source']==r['narrative']
accepted=exact(r['delivery']['accepted']);candidate=exact(r['delivery']['candidate'])
assert accepted['state']=='accepted' and candidate['state']=='pending_review'
assert accepted['candidate']==r['delivery']['candidate'] and accepted['layout_review']==r['layout_review']
assert {k:v for k,v in accepted.items() if k not in ['state','candidate','layout_review']}=={k:v for k,v in candidate.items() if k not in ['state','candidate','layout_review']}
pointer=load(w/'delivery/current.json');assert pointer['state']=='current' and pointer['record']==r['delivery']['accepted'] and pointer['latest_failure'] is None
assert len(accepted['documents'])==1;doc=accepted['documents'][0];detail=exact(doc['detail']);ins=exact(detail['inspection']);manifest=exact(r['manifest'])
assert detail['document_contract']==manifest['documents'][0] and detail['document_contract']['channel']=='research_draft'
assert doc['page_previews']==detail['page_previews']==r['delivery']['pages'] and doc['page_count']==detail['page_count']==ins['page_count']==6
assert doc['outputs']==detail['outputs']==[r['delivery']['pdf']] and ins['pdf_sha256']==r['delivery']['pdf']['sha256']
assert ins['metadata']['author']==ins['metadata']['creationDate']==''
fresh=exact(r['delivery']['freshness']);assert fresh['status']=='passed' and fresh['freshness']['status']=='current' and fresh['freshness']['record']==r['delivery']['accepted']
assert fresh['native_calls']==fresh['process_calls']==0 and fresh['native_entry_attempts']==[] and not fresh['preservation']['mismatches']
assert fresh['task_revision']==1515 and fresh['task_sha256']==sha
extra=[r,core,accepted,candidate,pointer,detail,manifest,fresh,ins,pv,t,writer,exact(r['preservation']['baseline'])];native=[]
for key in ['compile_run','query_run','pdf_run']:
 n=exact(detail[key]);extra.append(n)
 assert n['status']=='passed' and n['exit_code']==0 and n['terminal_reaped'] and n['descendants_terminal'] and not n['descendant_inventory_unknown'] and not n['errors'] and not n['remaining_processes'] and n['stop_reason'] is None and not n['stderr']
 assert hashlib.sha256(n['policy'].encode()).hexdigest()==n['policy_sha256']
 native.append(dict(operation=key,record=detail[key],exit_code=0,elapsed_seconds=n['elapsed_seconds'],terminal_reaped=True,descendants_terminal=True))
for row in r['actual_terminals']:
 assert row['exit_code']==0
 if 'record' in row:
  terminal=exact(row['record']);extra.append(terminal)
  if 'actual_responses' in terminal:
   assert row['operation']=='before-candidate checkpoint' and terminal['receipt_mutations']==0
  else:assert terminal['exit_code']==0 and terminal['actual_child_reaped'] and not terminal['stderr']
expected=load(BASE/'projector-reader-r9-senior-manager-start-interface-checkpoint.json')['items'][0];checkpoint_rows=[]
for cp in [*r['discussion']['checkpoints'],r['final_collaboration']['checkpoint']]:
 ck=exact(cp);extra.append(ck);assert ck['task_sha256']==sha
 for rr in ck['actual_responses']:
  ch=exact(rr);extra.append(ch);assert ch['exit_code']==0 and ch['actual_child_reaped'] and not ch['stderr'];out=json.loads(ch['stdout']);assert out['remaining']==0
  if 'items' in out:
   assert len(out['items'])==out['total']==out['returned']==1;item=out['items'][0]
   assert item['message']==expected['message'] and item['source']==expected['source'] and item['handling']==expected['handling'] and item['reported_reading'] is False
  else:assert out['requests']==[] and out['wake'] is False
  checkpoint_rows.append(dict(reference=rr,exit_code=0,reaped=True))
assert len(checkpoint_rows)==12
assert r['discussion']['source']==expected['source'] and {json.dumps(x['target'],sort_keys=True) for x in r['discussion']['target_dispositions']}=={json.dumps(x,sort_keys=True) for x in expected['message']['targets']}
aux=load(w/'synthesis-ledger.json');assert aux['full_proposal']==rref and aux['proposal_core']==r['proposal_core']
correction=exact(t['failure_correction']);failed=exact(t['failed_final_writer']);assert failed['exit_code']==1 and correction['actual_failure']['terminal']==t['failed_final_writer'];extra.extend([correction,failed])
refs={}
def gather(x):
 if isinstance(x,dict):
  if isinstance(x.get('path'),str) and isinstance(x.get('sha256'),str):refs[(x['path'],x['sha256'])]={'path':x['path'],'sha256':x['sha256']}
  for y in x.values():gather(y)
 elif isinstance(x,list):
  for y in x:gather(y)
for x in [*extra,rref,tr,page_ref,ref(w/'synthesis-ledger.json'),ref(BASE/'projector-SEN-reader-round9-core-inspection.json'),ref(BASE/'projector-SEN-reader-round9-preliminary-source-inspection.json')]:gather(x)
rows=[];total=0
for rr in refs.values():
 p=ROOT/rr['path'];h=hashlib.sha256();n=0
 with p.open('rb') as f:
  while data:=f.read(1048576):h.update(data);n+=len(data)
 assert h.hexdigest()==rr['sha256'],rr
 rows.append(dict(rr,bytes=n));total+=n
assert (TASKDIR/'task.json').read_bytes()==raw
inventory=keep('projector-senior-reader-r9-final-reference-inventory.json',dict(references=rows,count=len(rows),bytes=total,mismatches=[],scope='Unique exact refs in final/core and selected delivery/native/checkpoint/preservation/terminal objects. Historical transitive live-path pins retain original attribution; no old dependency graph relabeled current.'))
result=keep('projector-senior-reader-r9-final-inspection.json',dict(status='passed',task_revision=1515,task_sha256=sha,round=9,baseline=st['digest'],synthesis=rref,proposal_core=r['proposal_core'],terminal_observation=tr,final_writer=t['final_writer'],criteria=r['criteria'],source=r['selection'],reference_inventory=inventory,reference_count=len(rows),reference_bytes=total,all_pages=page_ref,accepted_draft=r['delivery']['accepted'],freshness=r['delivery']['freshness'],native_operations=native,checkpoints=checkpoint_rows,mandatory_findings=[],material_dispositions=r['material_dispositions'],discussion=r['discussion'],current_settings=r['settings'],canonical_dispositions=r['dispositions'],core_semantic_inspection=ref(BASE/'projector-SEN-reader-round9-core-inspection.json'),source_semantic_inspection=ref(BASE/'projector-SEN-reader-round9-preliminary-source-inspection.json'),auxiliary_ledger=dict(reference=ref(w/'synthesis-ledger.json'),disposition='Preserved auxiliary compact summary, not selected event payload: its differences.selection is not the full five-category shape. Existing registrar uses full valid synthesis.dispositions with all five categories and array fields; no worker rewrite needed.'),preserved_final_writer_failure=t['failure_correction'],inspection_scope='Complete source and all6 actual PNG views; full current core semantic fields with exact retained historical resource block and bounded truncation recovery recorded in core inspection. Final d239bb differs only status from core and adds full observed fields read completely; writer/correction8af208. No scientific/native/qualification validator replay.',remaining='Actual manager proposal acceptance then same distinct IMPL positive-current handoff/stop, genuine sameRB integrated review/stop, sameIMPL actual current positive/intended negatives/restorations/final positive/resources. Affected original012/013/shared-edition/Research/014 and active015 plus full33/34/ninepapers remain. Both Foundations representative COMPLETE exports already succeeded; individual unresolved obligations retained.'))
print(json.dumps(dict(inspection=result,refs=len(rows),bytes=total)),flush=True)
