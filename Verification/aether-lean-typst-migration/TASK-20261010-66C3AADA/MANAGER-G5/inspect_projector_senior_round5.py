from team import *
import time
start=time.monotonic();s=state();assert s['revision']==796
w=TASKDIR/'artifacts/orchestration/work/G5-PROJECTOR-SEN/round5'
refs={}
def walk(x):
 if isinstance(x,dict):
  if isinstance(x.get('path'),str) and isinstance(x.get('sha256'),str): refs[(x['path'],x['sha256'])]={'path':x['path'],'sha256':x['sha256']}
  for v in x.values():walk(v)
 elif isinstance(x,list):
  for v in x:walk(v)
def read(r):
 assert ref(r['path'])==r,r
 walk(r);d=json.loads((ROOT/r['path']).read_bytes());walk(d);return d
rr=ref(str((w/'synthesis-round5.json').relative_to(ROOT)))
assert rr['sha256']=='4978e453f5f4a447f5ae16c8bc46c6765baf1c16f36172ced90435f58cdd1f2a'
d=read(rr);core=read(d['full_proposal_core']);nd=d['native_delivery']
assert d['round']==5 and d['baseline']==baseline_ref('PROJECTOR')
assert [x['criterion'] for x in d['criteria']]==s['orchestration']['subtasks']['PROJECTOR']['baseline']['criteria']
assert [x['candidate_id'] for x in d['candidates']]==['G5-CANDIDATE-PROJECTOR-A-R5','G5-CANDIDATE-PROJECTOR-B-R5']
assert [x['review_id'] for x in d['reviews']]==['G5-REVIEW-PROJECTOR-A-R5','G5-REVIEW-PROJECTOR-B-R5']
for field in ('selection','implementation_sequence','retained_integrated_evidence','resource_summary','current_prerequisites','settings'):assert d[field]==core[field]
for key in ['manifest','composition','label_inventory','source_review','build_result','all_page_layout_review','footer_observation','promotion_result','accepted_record','current_pointer','native_inspection']:read(nd[key])
record=read(nd['candidate_record']);detail=read(nd['document_detail']);fresh=read(nd['freshness_check']);preserve=read(d['actual_checks']['preservation_baseline']);read(d['changed_files']['manifest']);read(d['memory_completion']);correction=read(d['authoring_correction']);read(d['read_provenance'])
assert len(preserve['refs'])==87 and len(preserve['prior_senior_files'])==99
assert fresh['freshness']['status']=='current' and fresh['native_or_process_attempts']==[]
assert fresh['preservation']['refs']['mismatches']==fresh['preservation']['prior_senior_files']['mismatches']==[]
assert nd['page_count']==detail['page_count']==4 and nd['pages_inspected']==[1,2,3,4]
assert detail['elapsed_milliseconds']==12593 and nd['pdf_metadata']['author']==nd['pdf_metadata']['creationDate']==''
assert record['accounting']['limit']==134217728
for row in fresh['native_draft_run_records']:
 run=read(row['record'])
 for key in ('status','exit_code','elapsed_seconds','terminal_reaped','descendants_terminal','descendant_inventory_unknown','remaining_processes','errors'):assert run[key]==row[key]
 assert run['status']=='passed' and run['exit_code']==0 and run['terminal_reaped'] and run['descendants_terminal'] and not run['descendant_inventory_unknown'] and not run['remaining_processes'] and not run['errors']
assert len(fresh['native_draft_run_records'])==6
assert (ROOT/correction['corrected_source']['path']).read_bytes()==(ROOT/correction['initial_source']['path']).read_bytes().replace(b'3,336,192,000 bytes below the 4 GiB bound.',b'3,336,192,000 bytes, below the 4 GiB bound.')
for cp in d['discussion']['checkpoints']:
 checkpoint=read(cp['evidence']);assert (checkpoint['total'],checkpoint['returned'],checkpoint['remaining'])==(1,1,0)
 assert checkpoint['items'][0]['source']==d['discussion']['message_source']
 assert not checkpoint['items'][0]['reported_reading'] and checkpoint['items'][0]['handling']==[]
assert len(d['discussion']['checkpoints'])==4 and not d['discussion']['receipt_published']
assert d['stopping_state']['all_owned_tool_handles_terminal'] and d['stopping_state']['remaining_native_processes']==[]
total=0
for r in refs.values():
 assert ref(r['path'])==r,r
 total+=(ROOT/r['path']).stat().st_size
roster=ref(save('projector-senior-round5-terminal-roster.json',{'receipt':{'tool':'collaboration.list_agents','result':{'agents':[{'agent_name':'/root/migration_manager_g5/projector_senior','agent_status':'completed'}]}},'provenance':'Actual filtered collaboration.list_agents directly returned this exact native completed after its FINAL_ANSWER, full4978e453 packet, all4 shell exits and stopped writes. Normalized completed status; no omitted-entry inference.'}))
ir=ref(save('projector-senior-manager-inspection-round5.json',{'status':'passed_current_senior_handoff','task_revision':796,'synthesis':rr,'core':d['full_proposal_core'],'read_scope':'Full original/corrected narrative read, exact single-comma delta compared; complete core and final semantic fields read. Initial aggregate output truncations were closed with complete implementation/criteria and changed discussion/ledger/delivery field reads. All original criteria, dispositions, scope, current/historical attribution and remaining gates inspected. All4 corrected actual pages directly viewed and post-view rehashed. No duplicate native/whole formal audit.','scientific_disposition':'Coherent current selection retains exact B source/model and A explanation/procedure. Ordered real-bilinear hypotheses, both identities and existence models unchanged; no strengthened geometry/recovery claim. Original distinct integrated RB leaves and actual R4 positive/negative/restoration/resource campaign retained. Separate IMPL genuine current pure applicability remains required, not completed by this synthesis.','criteria':d['criteria'],'current_draft':{'record':nd['accepted_record'],'freshness':'current','pages':4,'whole_document_milliseconds':12593,'accounting':record['accounting'],'native_draft_phases':6,'formal_native_runs':0},'preservation':{'current_refs':87,'prior_senior_files':99,'mismatches':[]},'checked_references':list(refs.values()),'reference_count':len(refs),'bytes_rehashed':total,'mismatches':0,'page_observations':ref(str((BASE/'projector-senior-r5-manager-page-observations.json').relative_to(ROOT))),'collaboration':'Four actual1message/0remaining reads, historical timing and reported no scientific relay kept. Old receipt remains unpublished; native acknowledgement and manager supplied snapshot explicitly separate. Exact final owner assessment required after synthesis recording.','correction':d['authoring_correction'],'memory_completion':d['memory_completion'],'actual_terminal':roster,'manager_native_calls':0,'elapsed_seconds':time.monotonic()-start,'remaining':'Record actual terminal/current synthesis, attributable current assessment and exact acceptance; then same distinct IMPL pure applicability. Original012/013/allnine corpus remain incomplete.'}))
print(json.dumps({'inspection':ir,'roster':roster,'refs':len(refs),'bytes':total}),flush=True)
