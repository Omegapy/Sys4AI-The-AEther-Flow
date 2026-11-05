"""Inspect completed exact senior evidence without repeating native or scientific validators."""
from team import *
from pathlib import Path
raw=(TASKDIR/'task.json').read_bytes();s=json.loads(raw);assert s['revision']==1304
sha=hashlib.sha256(raw).hexdigest();assert sha=='8e8402e2c8b2a3265708db2631ecc40ec0b339de19cbdec200022c5f284e9685'
w=TASKDIR/'artifacts/orchestration/work/G5-PROJECTOR-SEN/round8'
def load(p):return json.loads((ROOT/p).read_bytes())
def keep(n,o):
 p=BASE/n
 with p.open('x') as f:json.dump(o,f,indent=2);f.write('\n')
 return ref(p)
rref=ref(w/'synthesis-round8.json');assert rref['sha256']=='4944d6c1121e98d30ada17e1bb5467afcedb4142817884d85c512d4457a7f9f7';r=load(rref['path']);core=load(r['proposal_core']['path'])
assert r['proposal_core']['sha256']=='28428b42db1c9024c012754d153ee12af0aa0ea1b6a14508e422ce88abdb62f3'
assert all(r[k]==v for k,v in core.items() if k!='status')
st=s['orchestration']['subtasks']['PROJECTOR'];assert r['round']==8 and r['baseline']['sha256']==st['digest'] and [x['text'] for x in r['criteria']]==st['baseline']['criteria'] and [x['criterion'] for x in r['criteria']]==[1,2,3]
assert [x['candidate_id'] for x in r['candidates']]==['G5-CANDIDATE-PROJECTOR-A-R8','G5-CANDIDATE-PROJECTOR-B-R8']
assert [x['review_id'] for x in r['reviews']]==['G5-REVIEW-PROJECTOR-A-R8','G5-REVIEW-PROJECTOR-B-R8']
assert set(r['dispositions']['differences'])=={'complementary','terminology','scope','evidence','exclusive'} and not r['dispositions']['unresolved'] and not r['resolved_conflicts']
assert r['selection']['canonical_source']==ref('aether-flow-ontology/lean/AEtherFlow/GRBenchmark/RestSpace.lean') and r['selection']['source']['sha256']==r['selection']['canonical_source']['sha256']=='f4d497498c00c2e56772f1a985a9ffaaaab91e86010407d07cd21f6ba7f326da'
assert (ROOT/r['selection']['source']['path']).read_bytes()==(ROOT/r['selection']['canonical_source']['path']).read_bytes()
common=load(BASE/'inputs-G5-PROJECTOR-round8.json');assert r['current_prerequisites']['selected_inputs']==common['selected_inputs'] and r['current_prerequisites']['owner_verifications']==common['current_prerequisite_verifications']
material=load(r['material_packet']['path']);assert r['material_dispositions']['exact_material_refs']==material['material_refs'] and r['material_dispositions']['manager_context']==material['manager_dispositions']
assert r['current_settings_evidence']==ref(BASE/'projector-SEN-four-module-round8-native-settings.json') and 'R7 inherited-setting provenance' in r['settings_attribution']
tr=ref(BASE/'projector-senior-four-module-r8-terminal-observation.json');t=load(tr['path']);assert t['final_writer']['exit_code']==0 and not t['live_handles'] and t['writes_stopped']
assert t['native_receipt']['result']['agents'][0]['agent_name']==r['native_id'] and set(t['native_receipt']['result']['agents'][0]['agent_status'])=={'completed'}
writer=load(t['final_writer']['record']['path']);assert writer['exit_code']==0 and writer['actual_child_reaped'] and writer['stderr']==''
assert r['terminal_state']['remaining_native_processes']==r['terminal_state']['remaining_subordinate_shell_handles']==[] and r['terminal_state']['owned_native_operations']==3 and r['terminal_state']['formal_native_campaigns']==r['terminal_state']['qualification_reruns']==0
page_ref=ref(BASE/'projector-senior-four-module-r8-manager-page-observations.json');pv=load(page_ref['path']);assert pv['status']=='passed' and pv['pdf']==r['delivery']['pdf'] and pv['pages']==r['delivery']['pages'] and pv['source']==r['narrative']
a=load(r['delivery']['accepted']['path']);c=load(r['delivery']['candidate']['path']);assert a['state']=='accepted' and c['state']=='pending_review'
assert a['candidate']==r['delivery']['candidate'] and a['layout_review']==r['layout_review']
assert {k:v for k,v in a.items() if k not in ['state','candidate','layout_review']}=={k:v for k,v in c.items() if k not in ['state','candidate','layout_review']}
pointer=load(w/'delivery/current.json');assert pointer['state']=='current' and pointer['record']==r['delivery']['accepted'] and pointer['latest_failure'] is None
assert len(a['documents'])==1;doc=a['documents'][0];detail=load(doc['detail']['path']);ins=load(detail['inspection']['path']);manifest=load(r['manifest']['path'])
assert detail['document_contract']==manifest['documents'][0] and detail['document_contract']['channel']=='research_draft'
assert doc['page_previews']==detail['page_previews']==r['delivery']['pages'] and doc['page_count']==detail['page_count']==ins['page_count']==5
assert doc['outputs']==detail['outputs']==[r['delivery']['pdf']] and ins['pdf_sha256']==r['delivery']['pdf']['sha256']
assert ins['metadata']['author']==ins['metadata']['creationDate']==''
fresh=load(r['delivery']['freshness']['path']);assert fresh['status']=='passed' and fresh['freshness']['status']=='current' and fresh['freshness']['record']==r['delivery']['accepted']
assert fresh['native_calls']==fresh['process_calls']==0 and fresh['native_entry_attempts']==[] and fresh['preservation']['mismatches']==[]
assert fresh['task_revision']==1304 and fresh['task_sha256']==sha
extra=[r,core,a,c,pointer,detail,manifest,fresh,ins,pv,t,writer,load(r['preservation']['baseline']['path'])];native=[]
for key in ['compile_run','query_run','pdf_run']:
 n=load(detail[key]['path']);extra.append(n)
 assert n['status']=='passed' and n['exit_code']==0 and n['terminal_reaped'] and n['descendants_terminal'] and not n['descendant_inventory_unknown'] and not n['errors'] and not n['remaining_processes'] and n['stop_reason'] is None and n['stderr']==''
 assert hashlib.sha256(n['policy'].encode()).hexdigest()==n['policy_sha256']
 native.append(dict(operation=key,record=detail[key],exit_code=0,elapsed_seconds=n['elapsed_seconds'],terminal_reaped=True,descendants_terminal=True))
for row in r['actual_terminals']:
 assert row['exit_code']==0
 if 'record' in row:
  terminal=load(row['record']['path']);extra.append(terminal);assert terminal.get('exit_code',terminal.get('returncode'))==0 and terminal['actual_child_reaped'] and terminal['stderr']==''
expected=load(BASE/'projector-round8-senior-manager-start-interface-checkpoint.json')['items'][0];checkpoint_rows=[]
for cp in [*r['discussion']['checkpoints'],r['final_collaboration']['checkpoint']]:
 ck=load(cp['path']);extra.append(ck);assert ck['task_sha256']==sha
 for rr in ck['actual_responses']:
  ch=load(rr['path']);extra.append(ch);assert ch['exit_code']==0 and ch['actual_child_reaped'] and ch['stderr']=='';out=json.loads(ch['stdout']);assert out['remaining']==0
  if 'items' in out:
   assert len(out['items'])==out['total']==out['returned']==1;item=out['items'][0];assert item['message']==expected['message'] and item['source']==expected['source'] and item['handling']==expected['handling'] and item['reported_reading'] is False
  else:assert out['requests']==[] and out['wake'] is False
  checkpoint_rows.append(dict(reference=rr,exit_code=0,reaped=True))
assert len(checkpoint_rows)==12
assert r['discussion']['source']==expected['source'] and {json.dumps(x['target'],sort_keys=True) for x in r['discussion']['target_dispositions']}=={json.dumps(x,sort_keys=True) for x in expected['message']['targets']}
aux=load(w/'synthesis-ledger.json');assert aux['full_proposal']==rref and aux['proposal_core']==r['proposal_core']
refs={}
def gather(o):
 if isinstance(o,dict):
  if isinstance(o.get('path'),str) and isinstance(o.get('sha256'),str):refs[(o['path'],o['sha256'])]={'path':o['path'],'sha256':o['sha256']}
  for v in o.values():gather(v)
 elif isinstance(o,list):
  for v in o:gather(v)
for o in [*extra,rref,tr,page_ref,ref(w/'synthesis-ledger.json')]:gather(o)
rows=[];total=0
for rr in refs.values():
 p=ROOT/rr['path'];h=hashlib.sha256();n=0
 with p.open('rb') as f:
  while data:=f.read(1024*1024):h.update(data);n+=len(data)
 assert h.hexdigest()==rr['sha256'],rr
 rows.append(dict(rr,bytes=n));total+=n
assert (TASKDIR/'task.json').read_bytes()==raw
inventory=keep('projector-senior-four-module-r8-final-reference-inventory.json',dict(references=rows,count=len(rows),bytes=total,mismatches=[],scope='Unique exact path/hash references in full final/core and selected current admission/delivery/native/checkpoint/preservation objects; absolute historical preimage paths retain original attribution. Not recursive validation of old live-path dependencies.'))
result=keep('projector-senior-four-module-r8-final-inspection.json',dict(status='passed',task_revision=1304,task_sha256=sha,round=8,baseline=st['digest'],synthesis=rref,proposal_core=r['proposal_core'],terminal_observation=tr,final_writer=t['final_writer'],criteria=r['criteria'],source=r['selection'],reference_inventory=inventory,reference_count=len(rows),reference_bytes=total,all_pages=page_ref,accepted_draft=r['delivery']['accepted'],freshness=r['delivery']['freshness'],native_operations=native,checkpoints=checkpoint_rows,mandatory_findings=[],material_dispositions=r['material_dispositions'],discussion=r['discussion'],current_settings=r['current_settings_evidence'],settings_attribution=r['settings_attribution'],canonical_dispositions=r['dispositions'],unused_auxiliary_ledger={'reference':ref(w/'synthesis-ledger.json'),'disposition':'Preserve as auxiliary summary, not the event payload. Its differences only has selection; installed synthesis.record requires complementary/terminology/scope/evidence/exclusive. Full selected synthesis.dispositions has all five and correct array fields; existing registrar uses that full valid object. No worker rewrite/wake/native rerun required.'},inspection_scope='Full sealed narrative dad79f and all5PNG actual views; core semantics/selection/eightsteps/criteria/dispositions/resources read f2e215/a29c3c/976b1b. Complete52 selected inputs and full prerequisite-verification objects equal the already read exact common packet. Final32cec5 changes only status versus core and supplies actual final fields read completely. No new scientific/native/qualification validator; record/hash/lifecycle and actual terminal checks only.',remaining='Exact manager proposal acceptance then same separate IMPL current integrated positive typed stop, genuine sameRB scientific/nonvacuity leaves, sameIMPL realpositive/intendednegatives/exactrestoration/finalpositive/resourcejudgment; original012/013/014/015 and full33/34/ninepapers, original Foundations COMPLETE export still pending.'))
print(json.dumps({'inspection':result,'refs':len(rows),'bytes':total}),flush=True)
