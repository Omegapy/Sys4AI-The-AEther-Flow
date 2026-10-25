"""Bounded exact final handoff inspection; no native/formal-reader execution."""
from operate import *
import time
start=time.monotonic();s=state();assert s['revision']==962
w=TASKDIR/'artifacts/orchestration/work/G5-PROJECTOR-SEN/round6'
refs={}
def walk(v):
 if isinstance(v,dict):
  if isinstance(v.get('path'),str) and isinstance(v.get('sha256'),str):refs[(v['path'],v['sha256'])]={'path':v['path'],'sha256':v['sha256']}
  for x in v.values():walk(x)
 elif isinstance(v,list):
  for x in v:walk(x)
def read(r):
 assert ref(r['path'])==r,r
 walk(r);v=json.loads((ROOT/r['path']).read_bytes());walk(v);return v
def keep(n,v):
 p=BASE/n
 with p.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
 return ref(p)
r=ref(w/'synthesis-round6.json');assert r['sha256']=='c2e981293ccd0f73a93145aba444ad348c7a7e2934bdeb1fd4db4cf769caa1ec'
d=read(r);c=read(d['proposal_core']);assert d['round']==6 and d['baseline']['sha256']==s['orchestration']['assignments']['G5-PROJECTOR-SEN']['baseline']
assert [x['criterion'] for x in d['criteria']]==s['orchestration']['subtasks']['PROJECTOR']['baseline']['criteria']
assert [x['candidate_id'] for x in d['candidates']]==['G5-CANDIDATE-PROJECTOR-A-R6','G5-CANDIDATE-PROJECTOR-B-R6']
assert [x['review_id'] for x in d['reviews']]==['G5-REVIEW-PROJECTOR-A-R6','G5-REVIEW-PROJECTOR-B-R6']
changed={k for k in c if d.get(k)!=c[k]};assert changed=={'kind','status','dispositions','discussion','remaining_execution_gates','ledger_dispositions'}
assert {k for k in d['dispositions'] if d['dispositions'][k]!=c['dispositions'][k]}=={'verification'}
assert d['dispositions']['verification'][:-1]==c['dispositions']['verification'][:-1]
assert {k for k in d['discussion'] if d['discussion'][k]!=c['discussion'][k]}=={'native_acknowledgement'}
for k,v in c['ledger_dispositions'].items():assert d['ledger_dispositions'][k]==([v] if isinstance(v,str) else v)
nd=d['native_delivery'];fresh=read(nd['current_check']);assert fresh['status']==fresh['freshness']['status']=='current' and not fresh['forbidden_entry_attempts'] and fresh['task_revision_observed']==962
assert fresh['preservation']==d['verification_result']['preservation'];assert fresh['preservation']['refs']=={'count':88,'mismatches':[]} and fresh['preservation']['prior_senior_files']=={'count':167,'mismatches':[]}
preserve=read(ref(w/'preservation-baseline.json'))
for k in ['manifest','composition','label_inventory','source_review','original_build_result','promotion_result','pointer','current_pixel_metadata_observation']:read(nd[k])
# The exact old owner-admission is a whole Task954 snapshot, not a live-reference graph.
old_admission=nd['original_build_owner_admission'];assert ref(old_admission['path'])==old_admission
admission=json.loads((ROOT/old_admission['path']).read_bytes());assert admission['task_id']==TASK and admission['revision']==954 and admission['orchestration']['assignments']['G5-PROJECTOR-SEN']['native_id']==d['native_id']
accepted=read(nd['accepted_record']);candidate=read(nd['candidate']);layout=read(nd['native_layout_review']);enriched=read(nd['enriched_observation_preserved'])
assert set(accepted)==set(candidate)
assert {k for k in accepted if accepted[k]!=candidate[k]}=={'state','candidate','layout_review'}
assert accepted['state']=='accepted' and candidate['state']=='pending_review'
assert accepted['candidate']==nd['candidate'] and accepted['layout_review']==nd['native_layout_review']
assert all(enriched[k]==v for k,v in layout.items()) and len(set(enriched)-set(layout))==2
assert layout['documents'][0]['pages']==nd['pages'] and layout['documents'][0]['pages_inspected']==[1,2,3,4,5]
assert len(nd['pages'])==nd['page_count']==5 and nd['author_metadata']=='' and nd['channel']=='research_draft'
assert nd['original_build_owner_admission_revision']==954 and nd['current_operation_admission_revision']==962
for row in fresh['retained_original_native_runs']:
 run=read(row['reference'])
 assert all(run[k]==v for k,v in row['observed'].items())
 assert run['status']=='passed' and run['exit_code']==0 and run['terminal_reaped'] and run['descendants_terminal'] and not run['descendant_inventory_unknown'] and not run['remaining_processes'] and not run['errors']
assert len(fresh['retained_original_native_runs'])==3
assert d['resource_summary']['headroom']==read(d['retained_integrated_evidence']['resources'])['headroom']
assert set(d['collaboration_checkpoints'])=={'start','before-interface','before-revision','final'}
for cp in d['collaboration_checkpoints'].values():
 actual=read(cp['reference']);assert (actual['total'],actual['returned'],actual['remaining'])==(1,1,0)
 assert actual['items'][0]['source']==d['discussion']['message_source'] and actual['items'][0]['reported_reading'] is False and actual['items'][0]['handling']==[]
read(d['memory_completion']);read(d['changed_files']);read(d['source_inspection']);read(d['read_provenance']);read(d['resumed_reads'])
priorpages=read(ref(BASE/'projector-senior-r6-manager-page-observations.json'))
assert d['terminal_status']['live_handles']==[] and d['terminal_status']['all_prior_owned_processes_observed_terminal']
assert [d['terminal_status'][k]['observed_exit_code'] for k in ['build_session','promotion_session','pure_check_session']]==[0,0,0]
total=0
for x in refs.values():
 assert ref(x['path'])==x,x
 total+=(ROOT/x['path']).stat().st_size
roster=keep('projector-senior-round6-terminal-roster.json',{'tool':'collaboration.list_agents','result':{'agents':[{'agent_name':'/root/migration_manager_g5','agent_status':'running'},{'agent_name':'/root/migration_manager_g5/projector_senior','agent_status':{'completed':'Actual native final c2e98129; five-page draft promoted and freshness current; final writer eddd71 exit0; all processes and writes stopped.'}}]}})
ir=keep('projector-senior-manager-inspection-round6.json',{'status':'passed_current_senior_handoff','task_revision':962,'synthesis':r,'core':d['proposal_core'],'core_inspection':ref(BASE/'projector-senior-r6-core-inspection-oct20.json'),'read_scope':'Complete core semantic fields read in bounded parts with truncated steps/criteria recovered; all changed/new final fields read,32 core fields compared exactly. Full scientific selection/dispositions/all8steps/original3criteria and owner limits inspected. Same exact prior all5 actual page observations reused after byte verification; no repeat rendering or formal/native reader.','scientific_disposition':'Coherent selection retains exact B source/product model, A cancellation explanation and causal-negative/restoration procedure, dimension-free ordered-bilinear premises and all original limits. Genuine current IMPL typed handoff/stop, same final RB integrated reviews/stop, same IMPL real positive and both intended negative acceptance still required.','criteria':d['criteria'],'delivery':{'record':nd['accepted_record'],'current_check':nd['current_check'],'status':'current','pages':5,'whole_document_ms':13227,'original_native_phases':3,'new_native_phases':0,'accounting':accepted['accounting']},'page_observations':ref(BASE/'projector-senior-r6-manager-page-observations.json'),'preservation':fresh['preservation'],'checked_references':list(refs.values()),'reference_count':len(refs),'bytes_rehashed':total,'mismatches':0,'compact_mirror':'Exact seven one-element array wrappers verified; full core retained. Native layout removes only two evidence extension keys; source/build unchanged.','collaboration':'All4 actual current checkpoints1/1/0, exact historical timing targets preserved; false store reading/empty handling and old COLLAB_SCOPE remain, native acknowledgements separate. Current manager assessment follows synthesis registration.','memory':d['memory_completion'],'actual_terminal':roster,'final_writer_observation':'Actual senior native message/FINAL_ANSWER and completed roster report synchronous eddd71 exit0, no session/live handle. Owner sessions47095/72727 exit0 separately reported.','current_historical':'Original954 build versus962 current promotion/reader and961 resume explicit; no scientific acceptance from draft.','inspection_correction':'First read-only inspection used an incorrect accepted-record field assumption and stopped before writes (da7a85). Exact delta a88c70 shows existing candidate/layout_review fields null-to-reference and state only. Corrected those assertions, preserving prior script; no owner artifact or validation changed.','historical_admission_boundary':'First expanded inspector traversed the full historical Task954 snapshot and encountered Task-relative artifact paths (037f0a). Exact snapshot hash and954/same-owner identity are now checked as provenance only; its historical ledger contents are not falsely treated as current root-relative references. Current final/delivery/preservation leaves remain fully traversed in the declared bounded scope. No producer change or repeat public validation.','manager_native_calls':0,'elapsed_seconds':time.monotonic()-start,'remaining':'Serial terminal/artifact/synthesis, current material-thread assessment and exact manager acceptance, then original distinct implementer.'})
print(json.dumps({'inspection':ir,'roster':roster,'refs':len(refs),'bytes':total}),flush=True)
