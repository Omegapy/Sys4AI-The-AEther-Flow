from team import *
import time
start=time.monotonic();s=state();assert s['revision']==788
expected={'G5-PROJECTOR-RA':'1e719165c30f8a8802e48299ceae62b33082e57defa9de3e8b083f2a157ef6a1','G5-PROJECTOR-RB':'54cc1999948e05f20ba6988bec212455307bba8f2d6e26fe646fd3724b1e0595'}
refs={};reviews={}
def walk(x):
 if isinstance(x,dict):
  if isinstance(x.get('path'),str) and isinstance(x.get('sha256'),str):refs[(x['path'],x['sha256'])]={'path':x['path'],'sha256':x['sha256']}
  for v in x.values():walk(v)
 elif isinstance(x,list):
  for v in x:walk(v)
def read(r):
 assert ref(r['path'])==r;walk(r);d=json.loads((ROOT/r['path']).read_bytes());walk(d);return d
for aid,h in expected.items():
 wr=TASKDIR/'artifacts/orchestration/work'/aid;rr=ref(str((wr/'review-round5.json').relative_to(ROOT)));assert rr['sha256']==h;r=read(rr)
 assert r['outcome']=='passed' and r['round']==5 and r['candidate']==artifact_ref('G5-PROJECTOR-'+aid[-1]+'-R5-CANDIDATE')
 contract=read(r['contract']);assert contract['criteria']==s['orchestration']['subtasks']['PROJECTOR']['baseline']['criteria']
 if aid.endswith('RA'):
  assert [x['requirement'] for x in r['criteria']]==contract['criteria']
  pure=read(r['operational_evidence']['pure_check']);assert pure['status']=='passed' and pure['native_calls']==0 and not pure['native_entry_attempts']
  read(r['operational_evidence']['current_handoff_check']);read(r['historical_provenance']['preservation']);dr=r['review_delivery'];record=read(dr['candidate_record']);detail=read(dr['document_detail'])
  for span in r['source_review']['original_source_spans']:
   raw=(ROOT/span['source']['path']).read_bytes();selected=b''.join(raw.splitlines(keepends=True)[span['start_line']-1:span['end_line']]);assert hashlib.sha256(selected).hexdigest()==span['span_sha256']
 else:
  assert [x['criterion'] for x in r['criterion_findings']]==[1,2,3]
  pure=read(r['performed_checks']['pure_current_audit']);assert pure['status']=='passed' and pure['native_calls']==0 and not pure['native_entry_attempts']
  final=read(r['performed_checks']['final_current_checks']);assert final['status']=='passed' and final['native_calls']==0 and not final['process_attempts'];read(r['preservation']['prior_namespace']);read(r['handoff']['shell_receipts']);dr=r['review_delivery'];record=read(dr['build_record']);detail=read(record['documents'][0]['detail'])
 for key in ['manifest','layout_review','current_pointer']:read(dr[key])
 read(dr.get('accepted_draft_record') or dr['accepted']);inspect=read(detail['inspection']);assert inspect['metadata']['author']==''
 assert detail['page_count']==3 and detail['elapsed_milliseconds']<=300000
 runs={}
 for key in ['compile_run','query_run','pdf_run']:
  run=read(detail[key]);assert run['status']=='passed' and run['exit_code']==0 and run['terminal_reaped'] and run['descendants_terminal'] and not run['descendant_inventory_unknown'] and not run['remaining_processes'] and not run['errors']
  runs[key]={k:run[k] for k in ['status','exit_code','elapsed_seconds','terminal_reaped','descendants_terminal','descendant_inventory_unknown','remaining_processes','errors','profile','qualification']}
 reviews[aid]={'review':rr,'candidate':r['candidate'],'outcome':'passed','criteria':r.get('criteria',r.get('criterion_findings')),'pure_evidence_status':pure['status'],'native_formal_calls':0,'native_draft_runs':runs,'whole_document_milliseconds':detail['elapsed_milliseconds'],'retained_accounting':record['accounting'],'scope':'Exact current assigned proposal; original integrated campaign remains separate current senior/implementer applicability, all3criteria preserved.'}
total=0
for r in refs.values():assert ref(r['path'])==r,r;total+=(ROOT/r['path']).stat().st_size
receipt={'tool':'collaboration.list_agents','result':{'agents':[{'agent_name':'/root/migration_manager_g5','agent_status':'running'},{'agent_name':'/root/migration_manager_g5/projector_ra','agent_status':'completed'},{'agent_name':'/root/migration_manager_g5/projector_rb','agent_status':'completed'}]}}
roster=ref(save('projector-r5-reviewer-terminal-roster.json',{'receipt':receipt,'provenance':'Actual direct collaboration.list_agents after both native FINAL_ANSWER returns observed both exact reviewer handles completed. Both reported all owned shell/native handles terminal and writes stopped; normalized completed status only, no omission inference.'}))
p=save('projector-reviews-manager-inspection-round5.json',{'status':'passed_current_review_handoffs','task_revision':788,'reviews':reviews,'read_scope':'Both complete exact final review packets, all criterion/attribution/limit fields and full current Typst sources read. Both full pure audit scripts/results read; initial RA direct-reference array display truncation closed through complete semantic reread plus all113ref hashing. Actual final direct refs, expanded current audit/final preservation and new delivery/run records checked. No duplicate formal native audit or native rendering.','scientific_disposition':'Exact unchanged proofs and explicit models support both original statements with precise adopted-GR pointwise limits. Each genuine current mapped owner independently assessed its assigned source/model and lower evidence. No mandatory correction found; no stronger recovery/dimension claim accepted. Third criterion remains separate current senior/implementer applicability of actual integrated history.','checked_references':list(refs.values()),'unique_reference_count':len(refs),'bytes_rehashed':total,'mismatches':0,'first_assessment_barrier':ref(str((BASE/'projector-round5-first-assessment-barrier.json').relative_to(ROOT))),'page_observations':ref(str((BASE/'projector-reviewers-r5-manager-page-observations.json').relative_to(ROOT))),'root_support':'Director supporting current source/diff/final-page observations delivered only after both current first assessments; no substituted reviewer verdict or new initial-independence claim.','collaboration':'Both final packets preserve four actual empty participant checkpoints and zero posts; no new material exchange or required receipt pending. Manager current board snapshot/disposition still required before senior handoff.','native_observation':roster,'native_calls':0,'elapsed_seconds':time.monotonic()-start,'remaining':'Register both actual terminal current reviews, current manager board disposition, same senior, accepted separate implementation applicability. Original012/013 and full corpus remain later.'})
print(json.dumps({'inspection':ref(p),'refs':len(refs),'bytes':total,'roster':roster}),flush=True)
