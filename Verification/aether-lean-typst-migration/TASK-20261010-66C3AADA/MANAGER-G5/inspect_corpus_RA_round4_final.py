"""Exact RA final inspection using actual R4 schemas; no native or public validator replay."""
from operate import *
from datetime import datetime, timezone
W=TASKDIR/'artifacts/orchestration/work';p=W/'G5-CORPUS-RA/round4';s=state();task=ref(TASKDIR/'task.json')
assert s['revision']==1356 and task['sha256']=='a6e71c6ff72fc02247e0b9dba527a16d64459156d2fdba4f559fac38f3b31fb4'
st=s['orchestration']['subtasks']['CORPUS-INVENTORY'];assert st['round']==4
checked={}
def verify(r):
 rr={k:r[k] for k in ['path','sha256']};assert ref(rr['path'])==rr,rr
 size=(ROOT/rr['path']).stat().st_size
 if 'bytes' in r:assert size==r['bytes']
 checked[(rr['path'],rr['sha256'])]=size;return (ROOT/rr['path']).read_bytes()
def refs(v):
 if isinstance(v,dict):
  if isinstance(v.get('path'),str) and isinstance(v.get('sha256'),str):verify(v)
  for q in v.values():refs(q)
 elif isinstance(v,list):
  for q in v:refs(q)
def read(path):return json.loads(verify(ref(path)))
result=read(p/'review-result.json');assert ref(p/'review-result.json')['sha256']=='123a301cd0faff786b0f6388131b02d72090429943138147ec58ec95b8717ade';refs(result)
assert result['round']==4 and result['assignment_id']=='G5-CORPUS-RA' and result['candidate_id']=='G5-CANDIDATE-CORPUS-A-R4'
assert result['verdict']=='pass' and result['mandatory_findings']==[]
assert [x['criterion'] for x in result['criteria']]==st['baseline']['criteria'] and all(x['status']=='passed' for x in result['criteria'])
terminal=read(BASE/'corpus-RA-round4-terminal-observation.json');assert terminal['final_writer_terminal']['exit_code']==0
native=terminal['receipt']['result']['agents'];assert len(native)==1 and native[0]['agent_name']==result['native_id'] and set(native[0]['agent_status'])=={'completed'}
assert ref(p/'review-result.json')['sha256'] in native[0]['agent_status']['completed'];refs(terminal)
preserve=read(p/'terminal-and-final-bindings.json');assert preserve['mismatches']==[] and preserve['reference_count']==len(preserve['reference_checks'])==444
for r in preserve['reference_checks']:
 assert r['actual']==r['expected'];verify({'path':r['path'],'sha256':r['expected'],'bytes':r['bytes']})
assert preserve['fresh_current_admission']['status']=='passed'
audit=read(p/'current-inventory-audit.json');assert audit['errors']==[] and audit['prior_own_A_core_differences']=={} and audit['added_accepted_common_claims']==[]
assert audit['counts']['claims']==138 and audit['counts']['source_requirements']==220 and audit['counts']['dependency_mirrors']==452
assert len(audit['consumer_checks'])==16
semantic=read(p/'review-data.json');refs(semantic);assert semantic['verdict']=='pass' and semantic['mandatory_findings']==[]
assert semantic['sixteen_consumer_duties']==audit['consumer_checks'] and semantic['current_packet_summary']==audit['packet_checks']
app=read(p/'support-applicability.json');refs(app);assert app['exit_code']==0 and app['own_v2_validate_invocations']==app['native_jobs']==0
assert app['common_reuse']['checked_refs']==1480 and app['common_reuse']['mismatches']==[]
for r in app['uncovered_public_readers']:
 o=json.loads(verify(r));assert o.get('exit_code',o.get('returncode'))==0
impl=read(p/'implementation-contract-check.json');assert impl['status']=='passed'
shell=read(p/'native-shell-terminals.json')
for key in ['build','promotion','freshness']:
 assert shell[key][-1]['exit_code']==0 and 'session_id' not in shell[key][-1]
for n in ['build-exec.json','promote-exec.json']:
 o=read(p/n);assert o['exit_code']==0 and o['stderr']==''
accepted_ref=result['delivery']['accepted_record'];accepted=json.loads(verify(accepted_ref));refs(accepted)
attempt=json.loads(verify(accepted['candidate']));assert attempt['candidate'] is None and attempt['layout_review'] is None
assert attempt['state']=='pending_review' and accepted['state']=='accepted'
assert accepted['layout_review']==ref(p/'layout-review.json')
assert {k:v for k,v in accepted.items() if k not in ['candidate','layout_review','state']}=={k:v for k,v in attempt.items() if k not in ['candidate','layout_review','state']}
ptr=read(p/'delivery/current.json');assert ptr['record']==accepted_ref and ptr['state']=='current'
fresh=read(p/'freshness-result.json')['result'];assert fresh['record']==accepted_ref and fresh['status']=='current' and fresh['checkpoint']=='final_delivery'
assert len(accepted['documents'])==1;doc=accepted['documents'][0];assert doc['page_count']==len(doc['page_previews'])==3
page_inspection=read(BASE/'corpus-round4-reviewer-page-inspection.json')['reviewers']['RA'];assert page_inspection['attempt']==accepted['candidate'];assert [x['image'] for x in page_inspection['pages']]==doc['page_previews']
docdir=(ROOT/doc['detail']['path']).parent;detail=json.loads(verify(doc['detail']));refs(detail);inspection=read(docdir/'pages/inspection.json');assert inspection['metadata']['author']==inspection['metadata']['creationDate']=='' and inspection['page_count']==3
jobs=[]
for name in ['compile-run.json','query-run.json','pdf-run.json']:
 j=read(docdir/name);assert j['status']=='passed' and j['exit_code']==0 and j['terminal_reaped'] and j['descendants_terminal']
 assert not j['descendant_inventory_unknown'] and not j['remaining_processes'] and not j['errors'];verify(j['profile']);verify(j['qualification']);jobs.append(ref(docdir/name))
for name in ['checkpoint-final-handoff.json','checkpoint-final-pending.json']:
 cp=read(p/name);assert cp['exit_code']==0;v=json.loads(cp['stdout']);assert v['remaining']==0 and v.get('items',v.get('requests'))==[]
assert ref(TASKDIR/'task.json')==task
v={'assignment_id':'G5-CORPUS-RA','candidate_id':result['candidate_id'],'source':ref(p/'review-result.json'),'outcome':'passed','criteria_count':3,'final_writer_terminal_confirmed':True,'owned_processes_stopped':True,'terminal_observation':ref(BASE/'corpus-RA-round4-terminal-observation.json'),'preservation':ref(p/'terminal-and-final-bindings.json'),'current_native_jobs':jobs,'accepted_draft':accepted_ref,'all_pages_directly_viewed_by_manager':doc['page_previews'],'page_inspection':ref(BASE/'corpus-round4-reviewer-page-inspection.json'),'content_inspection':ref(BASE/'corpus-round4-review-content-inspection.json'),'manager_final_content_read':'3074e2','manager_full_terminal_records_read':'925a56','selected_reference_count':len(checked),'selected_reference_bytes':sum(checked.values()),'references':[{'path':k[0],'sha256':k[1],'bytes':n} for k,n in checked.items()],'mismatches':[],'task_revision':s['revision'],'task':task,'baseline':st['digest'],'semantic_disposition':'All three original criteria are supported by current mapped assessment, complete current relation checks and accountable retained source reasoning. G06/G07 narrow checked credit only; G48 support, G04M/G05T/D02 and all later duties preserved. No mandatory or optional delay finding.','limits':'This complete final handoff inspection does not claim a fresh full manual reread of all manuscripts or repeated reference arrays. Every preserved reference checked; no long public reader/proof/qualification/native operation replay. Historical incidents and all actual failed/corrected wrappers remain attributable.','remaining':'Other mapped final, serial registration, same senior, actual acceptance, separate implementer and all later original scope.'}
out=BASE/'corpus-manager-review-RA-round4.json'
with out.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
print(json.dumps({'inspection':ref(out),'references':len(checked),'bytes':sum(checked.values()),'outcome':'passed','canonical_mutations':0}),flush=True)
