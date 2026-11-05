"""Finite manager inspection of already completed exact mapped reviews; no producer calls."""
from team import *
import hashlib
from pathlib import Path
W=TASKDIR/'artifacts/orchestration/work'
EXPECTED={'RA':'a90ff24451fad9595ac211e648f9b07ead313ac3aca238a03e083422e8976c40','RB':'bf8f75ced71f2c56d8f31ad5c4dfe4e7ec09fbe37c21dc8a0818ed8190d70991'}
TASKSHA='f6362a5e6342031fd4167ac49d2cf743d2b5dbb58517af5fd46f41693edb7ec8'
def keep(name,o):
 p=BASE/name
 with p.open('x') as f:json.dump(o,f,indent=2);f.write('\n')
 return ref(p)
def load(p):return json.loads((ROOT/Path(p)).read_bytes())
def refs(o):
 if isinstance(o,dict):
  if isinstance(o.get('path'),str) and isinstance(o.get('sha256'),str) and len(o['sha256'])==64:yield {'path':o['path'],'sha256':o['sha256']}
  for v in o.values():yield from refs(v)
 elif isinstance(o,list):
  for v in o:yield from refs(v)
def main():
 s=state();assert s['revision']==1296 and ref(TASKDIR/'task.json')['sha256']==TASKSHA
 st=s['orchestration']['subtasks']['PROJECTOR'];assert st['round']==8
 obsref=ref(BASE/'projector-four-module-r8-reviewer-terminal-observations.json');obs=load(obsref['path'])
 barrierref=ref(BASE/'projector-four-module-r8-first-assessment-barrier.json');bar=load(barrierref['path']);assert bar['status']=='both_current_immutable_first_assessments_preserved'
 out={}
 for tag in ['RA','RB']:
  aid='G5-PROJECTOR-'+tag;p=W/aid/'review-round8.json';rr=ref(p);assert rr['sha256']==EXPECTED[tag];r=load(p);d=W/aid/'round8'
  assert r['round']==8 and r['outcome']=='pass' and r['baseline']['sha256']==st['digest']
  assert [x['criterion'] for x in r['criteria']]==st['baseline']['criteria']
  assert not r.get('mandatory_corrections',r.get('mandatory_revisions'))
  assert s['orchestration']['assignments'][aid]['state']=='active'
  assert next(x for x in obs['agents'] if x['agent_name']=='/root/migration_manager_g5/projector_'+tag.lower())['agent_status'].keys()=={'completed'}
  assert obs['owners'][tag]['final_writer']['exit_code']==0 and obs['owners'][tag]['active_handles']==[]
  rd=r['draft_delivery'] if tag=='RA' else r['review_draft']
  ar=rd['accepted_draft_record'] if tag=='RA' else rd['accepted_record'];a=load(ar['path'])
  cr=rd['candidate_record'] if tag=='RA' else rd['candidate_build'];c=load(cr['path'])
  lr=rd['all_page_review'] if tag=='RA' else rd['layout_review'];layout=load(lr['path'])
  pointer=load(rd['current_pointer']['path']);assert pointer['record']==ar and pointer['state']=='current' and pointer['latest_failure'] is None
  assert a['state']=='accepted' and c['state']=='pending_review' and a['candidate']==cr and a['layout_review']==lr
  assert {k:v for k,v in a.items() if k not in ['state','candidate','layout_review']}=={k:v for k,v in c.items() if k not in ['state','candidate','layout_review']}
  assert len(a['documents'])==1;doc=a['documents'][0];detail=load(doc['detail']['path']);inspection=load(detail['inspection']['path'])
  pages=rd['pages'] if tag=='RA' else rd['page_previews'];assert len(pages)==doc['page_count']==detail['page_count']==inspection['page_count']==4
  assert doc['page_previews']==detail['page_previews']==pages and doc['outputs']==detail['outputs']==[rd['pdf']]
  assert inspection['pdf_sha256']==rd['pdf']['sha256'] and inspection['metadata']['author']==inspection['metadata']['creationDate']==''
  assert detail['document_contract']['channel']=='research_draft' and detail['elapsed_milliseconds']<300000
  manifest=load(rd['manifest']['path']);assert detail['document_contract']==manifest['documents'][0]
  freshnessref=rd['freshness'] if tag=='RA' else rd['final_checks'];fresh=load(freshnessref['path'])
  assert fresh['freshness']['status']=='current' and fresh['freshness']['record']==ar
  assert fresh.get('native_calls',fresh.get('native_calls_during_final_read'))==0
  assert fresh.get('process_entry_attempts',fresh.get('entry_attempts'))==[]
  auditref=r['pure_evidence_audit'] if tag=='RA' else r['operational_audit']['report'];audit=load(auditref['path'])
  assert audit['status']=='passed' and audit['native_calls']==0 and audit['native_entry_attempts']==[]
  extra=[a,c,detail,inspection,manifest,fresh,audit,layout,load(r['contract']['path']),load(r['first_assessment']['path'])]
  native=[]
  for op in ['compile_run','query_run','pdf_run']:
   n=load(detail[op]['path']);assert n['status']=='passed' and n['exit_code']==0 and n['terminal_reaped'] and n['descendants_terminal'] and not n['descendant_inventory_unknown']
   assert not n['remaining_processes'] and not n['errors'] and n['stop_reason'] is None and n['stderr']==''
   assert hashlib.sha256(n['policy'].encode()).hexdigest()==n['policy_sha256']
   extra.append(n);native.append(dict(operation=op,record=detail[op],status=n['status'],exit_code=n['exit_code'],terminal_reaped=True,descendants_terminal=True,elapsed_seconds=n['elapsed_seconds']))
  pr=r['history']['preservation'] if tag=='RA' else r['history']['prior_namespace_baseline'];prior=load(pr['path']);priorrefs=list(refs(prior));assert len(priorrefs)==(256 if tag=='RA' else 517);extra.append(prior)
  tr=r['operation_terminals'] if tag=='RA' else r['handoff']['actual_terminals'];terms=load(tr['path']);extra.append(terms)
  if tag=='RA':
   assert all(x['exit_code']==0 for x in terms['operations']) and not terms['owned_helpers_running']
   wr=load(d/'final-writer-receipt.json');assert wr['exit_code']==0 and wr['terminal_chunk']=='8b53ca' and wr['review']==rr and wr['active_handles']==[];extra.append(wr)
   ckrefs=r['collaboration_checkpoints'];checkpoint_summary=[]
   for k in ckrefs:
    kobj=load(k['path']);extra.append(kobj)
    checkpoint_refs=kobj['results'] if 'results' in kobj else kobj['digest_pages']+[kobj['pending']]
    for v in checkpoint_refs:
     child=load(v['path']);extra.append(child);assert child['exit_code']==0 and child['child_terminal_reaped'];z=json.loads(child['stdout']);assert not z.get('items',z.get('requests',[])) and z.get('remaining',0)==0;checkpoint_summary.append({'reference':v,'exit_code':0,'empty':True})
  else:
   assert terms['active_handles']==[] and terms['all_prior_helpers_terminal'];checkpoint_summary=[]
   for k,row in terms['terminal_receipts'].items():
    term=load(row['receipt']['path']);extra.append(term);last=term['observations'][-1];assert last['exit_code']==row['exit_code']==0 and last['chunk_id']==row['final_chunk'] and 'session_id' not in last
   for k in r['collaboration']['four_actual_checkpoints']:
    kobj=load(k['path']);extra.append(kobj);assert kobj['children_all_waited']
    for v in kobj['results']:
     child=load(v['reference']['path']);extra.append(child);assert child['exit_code']==0;z=v['result'];assert not z.get('items',z.get('requests',[])) and z.get('remaining',0)==0;checkpoint_summary.append({'reference':v['reference'],'exit_code':0,'empty':True})
  selected=load(BASE/'inputs-G5-PROJECTOR-round8.json');extra.append(selected)
  candidates=list(refs(r))+[rr,obsref,barrierref,pr,tr]+[v for o in extra for v in refs(o)]
  by={}
  for v in candidates:
   key=(v['path'],v['sha256']);by[key]=v
  total=0;rows=[]
  for key,v in sorted(by.items()):
   f=ROOT/v['path'];h=hashlib.sha256();size=0
   with f.open('rb') as stream:
    while block:=stream.read(1024*1024):h.update(block);size+=len(block)
   assert h.hexdigest()==v['sha256'],v
   total+=size;rows.append(dict(v,bytes=size))
  inventory=keep('projector-'+tag+'-four-module-r8-final-reference-inventory.json',{'references':rows,'count':len(rows),'bytes':total,'mismatches':[],'scope':'Exact bytes of all direct final fields and selected current delivery/native/admission/checkpoint and retained own inventories; not a new semantic reading of each historical file.'})
  assert ref(TASKDIR/'task.json')['sha256']==TASKSHA
  result=dict(schema_version=1,status='passed',round=8,baseline=st['digest'],task_revision=1296,task_sha256=TASKSHA,review=rr,criteria=r['criteria'],mandatory_findings=[],final_writer=obs['owners'][tag]['final_writer'],terminal_observation=obsref,first_assessment_barrier=barrierref,reference_inventory=inventory,reference_count=len(rows),reference_bytes=total,prior_own_files_preserved=len(priorrefs),pure_audit=auditref,current_draft=ar,accepted_transition_fields=['state','candidate','layout_review'],freshness=freshnessref,all_four_pages_directly_viewed=pages,source=rd['source'] if tag=='RA' else rd['typst'],native_records=native,checkpoints=checkpoint_summary,findings='Exact hypotheses, ordered cancellation, derived idempotence and genuine concrete model remain sound. No added dimension/symmetry/source-recovery premise. Four current own review pages readable with visible credit and no material clipping or glyph defect. Sparse continuation/reference pages do not require a cosmetic rebuild.',reading_attribution='Sources and first assessments previously fully read; final objects recovered through bounded complete field reads e00929/103b64/057c6f/ca985f/fc2942 after oversized67c072 parallel display. Repetitive reference inventories/native records are machine-checked; no full human raw export reading claimed. Actual eight PNGs viewed at original detail after ef5b98 exact hash check. Oversized47420f supplemental display is not claimed complete; e64578 recovered exact terminal/record shapes.',remaining='Current senior/manager synthesis acceptance, separate integrated positive production and genuine reviewer leaves, actual positive/causal negatives/restorations/final positive/resource judgment; original012/013/014/015 and full33/34/ninepapers. Original Foundations COMPLETE export remains separate. No proof/native/qualification replay by this inspection.')
  out[tag]=keep('projector-'+tag+'-four-module-r8-final-inspection.json',result)
  print(json.dumps({'owner':tag,'status':'passed','inspection':out[tag],'refs':len(rows),'bytes':total,'prior':len(priorrefs)}),flush=True)
 bundle=keep('projector-four-module-r8-reviewer-final-inspection-bundle.json',dict(schema_version=1,status='ready_for_serial_review_registration',round=8,task_revision=1296,task_sha256=TASKSHA,terminal_observation=obsref,inspections=out,criteria_scope='Mapped proposals pass; original integrated implementation criterion remains pending.',native_calls=0))
 print(json.dumps({'bundle':bundle}),flush=True)
if __name__=='__main__':main()
