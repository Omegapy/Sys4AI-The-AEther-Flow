import json,pathlib,hashlib,datetime
ROOT=pathlib.Path(__file__).resolve().parents[4];BASE=pathlib.Path(__file__).resolve().parent
TASK=ROOT/'Tasks/Task-full-lean-4-and-typst-migration-2026-10-10--66C3AADA';WORK=TASK/'artifacts/orchestration/work'
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for c in iter(lambda:f.read(4*1024*1024),b''):h.update(c)
 return h.hexdigest()
def ref(p):return {'path':str(p.relative_to(ROOT)),'sha256':sha(p)}
def read(p):return json.loads(p.read_text())
def save(p,d):
 with p.open('x') as f:json.dump(d,f,indent=2);f.write('\n')
expected='579bbeb1d6f10ba82f283d291d08e76be1b8a8d67ffe78b8a253117554a01f69';assert sha(TASK/'task.json')==expected
s=read(TASK/'task.json');baseline=s['orchestration']['subtasks']['PROJECTOR']['digest']
observation={'kind':'actual_current_native_terminal_observation','observed_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'tool':'collaboration.list_agents','normalization':'Actual direct roster completed objects normalized to completed; terminal text and owner messages independently identify final artifacts and writer returns. No omission inferred as completion.','agents':[{'agent_name':'/root','agent_status':'running'},{'agent_name':'/root/migration_manager_g5','agent_status':'running'},{'agent_name':'/root/migration_manager_g5/projector_ra','agent_status':'completed'},{'agent_name':'/root/migration_manager_g5/projector_rb','agent_status':'completed'}],'owners':{'RA':{'final_review_sha256':'647ef3aed8873df5d57c18cfb3d9bee9fd6c4db45229a5b1369fac2c92422ff7','writer':{'chunk_id':'24d368','exit_code':0},'receipt_writer':{'chunk_id':'2a16b5','exit_code':0},'active_handles':[]},'RB':{'final_review_sha256':'c1cbc5f6c19ce4adfc27c2961e972d8b6422f25a61558687d5d4e673e9d67efd','writer':{'chunk_id':'45346c','exit_code':0},'active_handles':[]}},'attribution':'Writer exits are the actual originating native messages/retained receipts, not manager session polling; both native completed statuses were directly observed after their final messages.'}
np=BASE/'projector-runtime-r7-reviewer-terminal-observation.json';retained_observation=read(np);assert retained_observation['owners']==observation['owners'] and retained_observation['agents']==observation['agents'];observation=retained_observation
for tag,expected_review in [('RA','647ef3aed8873df5d57c18cfb3d9bee9fd6c4db45229a5b1369fac2c92422ff7'),('RB','c1cbc5f6c19ce4adfc27c2961e972d8b6422f25a61558687d5d4e673e9d67efd')]:
 if tag=='RA':
  assert sha(BASE/'projector-RA-runtime-r7-final-inspection.json')=='7b5c1624c97e24c2ce24fb83080753d62d45d48a1a5f8fead2b49605a3c9ff8a'
  continue
 own=WORK/('G5-PROJECTOR-'+tag);p=own/'review-round7.json';assert sha(p)==expected_review;d=read(p);w=own/'round7'
 assert d['round']==7 and d['assignment_id']=='G5-PROJECTOR-'+tag and d['outcome']=='pass' and d['baseline']['sha256']==baseline
 refs={}
 def walk(v):
  if isinstance(v,dict):
   if isinstance(v.get('path'),str) and isinstance(v.get('sha256'),str) and len(v['sha256'])==64:refs[(v['path'],v['sha256'])]=v
   for x in v.values():walk(x)
  elif isinstance(v,list):
   for x in v:walk(x)
 selected=[p,w/('pure-evidence-review.json' if tag=='RA' else 'current-check.json'),w/('handoff-integrity.json' if tag=='RA' else 'final-checks.json')]
 if tag=='RA':selected += [w/'prior-own-file-inventory.json',w/'operation-terminals.json',w/'final-writer-receipt.json',w/'before-final-handoff.json']
 else:selected += [w/n for n in ['continuation-bindings.json','audit-initial-terminal.json','audit-continuation-terminal.json','build-terminal.json','promotion-terminal.json','final-checks-terminal.json','final-handoff-terminal.json','final-handoff-checkpoint.json']]
 for f in selected:walk(read(f));walk(ref(f))
 checked=[]
 for (path,digest),v in sorted(refs.items()):
  q=ROOT/path;assert q.is_file(),path;assert sha(q)==digest,(path,digest,sha(q));checked.append({'path':path,'sha256':digest,'bytes':q.stat().st_size})
 delivery=d['draft_delivery' if tag=='RA' else 'review_draft'];acc=delivery['accepted_draft_record' if tag=='RA' else 'accepted_local_draft'];fresh=read(ROOT/delivery['freshness']['path'])['freshness'] if tag=='RA' else delivery['freshness'];assert fresh['status']=='current' and fresh['record']==acc
 pointer=read(ROOT/delivery['current_pointer']['path']);assert pointer['record']==acc
 accepted=read(ROOT/acc['path']);detail=read(ROOT/accepted['documents'][0]['detail']['path']);inspection=read(ROOT/detail['inspection']['path']);assert inspection['metadata']['author']=='' and inspection['metadata']['creationDate']==''
 assert len(delivery['pages'])==(3 if tag=='RA' else 4)
 native=[]
 for k in ['compile_run','query_run','pdf_run']:
  rr=detail[k];run=read(ROOT/rr['path']);assert sha(ROOT/rr['path'])==rr['sha256'];assert run['status']=='passed' and run['exit_code']==0 and run['terminal_reaped'] and run['descendants_terminal'] and not run['descendant_inventory_unknown'] and not run['remaining_processes'] and not run['errors'];native.append({'operation':k,'record':rr,'exit_code':0,'terminal_reaped':True,'descendants_terminal':True})
 audit=read(selected[1]);assert audit['status']=='passed'
 terminals=[]
 if tag=='RB':
  assert audit['checks'][:13]==read(w/'current-check-failure.json')['checks']
  for n in ['admission-terminal.json','audit-initial-terminal.json','audit-continuation-terminal.json','build-terminal.json','promotion-terminal.json','final-checks-terminal.json','final-handoff-terminal.json']:
   x=read(w/n);last=x['observations'][-1];expected_exit=1 if n=='audit-initial-terminal.json' else 0;assert last['exit_code']==expected_exit and x['process_exited'];assert (n=='admission-terminal.json' and last['session_id']==41514 and last['chunk_id']=='68f982' and x['kind']=='actual_outer_tool_terminal_observation') or ('session_id' not in last and x['actual_exit_code']==expected_exit);terminals.append({'record':ref(w/n),'terminal_chunk':last['chunk_id'],'exit_code':expected_exit})
  assert d['handoff']['all_owned_helpers_stopped'] and not d['handoff']['active_helper_handles']
 else:
  assert read(w/'final-writer-receipt.json')['exit_code']==0
  for n in ['pure-audit-terminal.json','build-terminal.json']:
   x=read(w/n);terminals.append({'record':ref(w/n),'actual_receipt':x})
 assert sha(TASK/'task.json')==expected
 out={'status':'passed','kind':'manager_current_mapped_review_inspection','assignment_id':d['assignment_id'],'round':7,'baseline':baseline,'review':ref(p),'native_terminal_observation':ref(np),'criteria':d['criteria'],'mandatory_findings':[],'source_and_math_reading':'Complete exact current review fields, own Typst source, preserved originating Lean/shared definition reasoning and current pure-check driver/results inspected; RA formal_evidence exact-equal previously fully read candidate. No compiler or long scientific validator rerun.','visual_review':{'all_actual_pages_viewed':True,'pages':delivery['pages'],'pdf':delivery['pdf'],'mandatory_layout_findings':[],'observation':'Every exact existing PNG viewed at original detail; no clipping, missing glyph or unreadable equation. Sparse continuation pages retained; no optional redesign. RA view preserved from immediately preceding same-manager context; RB current direct four-page view.'},'current_delivery':{'accepted':acc,'pointer':delivery['current_pointer'],'freshness':fresh,'blank_author_and_creation_date':True,'native_operations':native},'terminals':terminals,'final_writer':observation['owners'][tag]['writer'],'reference_verification':{'count':len(checked),'total_bytes':sum(x['bytes'] for x in checked),'mismatches':[],'refs':checked},'preserved_limits':'Proposal review pass only. Current integrated native and attributable reviewer leaves, genuine positive/two causal-negative/restoration/calibration/final positive and all later plan work remain. Full 33 requirements, 34 units, nine papers unchanged.','reading_recovery':'Oversized intermediate display outputs were not treated as full reads; substantive packet/source/audit fields and selected complete terminal/native metadata were recovered in bounded reads.','task_revision_observed':1124,'task_sha256_unchanged':expected}
 dest=BASE/('projector-'+tag+'-runtime-r7-final-inspection.json');save(dest,out);print(json.dumps({'inspection':ref(dest),'refs':len(checked),'bytes':sum(x['bytes'] for x in checked)}),flush=True)
