"""Exact RB final inspection using actual R5 schemas; no native or public validator replay."""
from operate import *
from datetime import datetime, timezone
W=TASKDIR/'artifacts/orchestration/work';p=W/'G5-CORPUS-RB/round5';s=state();task=ref(TASKDIR/'task.json')
assert s['revision']==1558 and task['sha256']=='7569bbb419ee1d7d519535397f8e7319a0cfbd211e749e23f0c1e389a9acb0c7'
st=s['orchestration']['subtasks']['CORPUS-INVENTORY'];assert st['round']==5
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
result=read(p/'review.json');assert ref(p/'review.json')['sha256']=='ccac97de90cfc7e5dea908e968a3823c68dc97a6da2f25975f8493b9d720268f';refs(result)
assert result['round']==5 and result['assignment_id']=='G5-CORPUS-RB' and result['candidate_id']=='G5-CANDIDATE-CORPUS-B-R5'
assert result['decision']=='pass' and result['mandatory_findings']==[]
assert [x['requirement'] for x in result['criteria']]==st['baseline']['criteria'] and all(x['decision']=='pass' for x in result['criteria'])
terminal=read(BASE/'corpus-RB-reader-round5-terminal-observation.json');assert terminal['final_writer_terminal']['exit_code']==0
native=terminal['receipt']['result']['agents'];assert len(native)==1 and native[0]['agent_name']==result['native_id'] and native[0]['agent_status']=='completed'
assert terminal['reported_review']==ref(p/'review.json');refs(terminal)
preserve=read(p/'final-preservation.json');assert preserve['mismatches']==[] and preserve['checked_unique_versions']==616
preserved_rows=[]
for shard in preserve['shards']:
    obj=json.loads(verify(shard));preserved_rows.extend(obj['rows'])
assert len(preserved_rows)==616
for r in preserved_rows:
    assert r['matched'] is True;verify({**r['source'],'bytes':r['bytes']})
audit=read(p/'inventory-checks.json');app=read(p/'complete-applicability.json')
assert audit['errors']==app['errors']==[]
assert len(app['semantic_comparison_to_own_R4'])==138 and len(app['group_prerequisite_checks'])==190 and len(app['consumer_routes'])==16
assert app['concrete_write_count']==70 and app['map_substitutions']==27 and app['current_dependency_count']==120
semantic=read(p/'scientific-assessment.json');refs(semantic);assert semantic['decision']=='pass' and semantic['material_findings']==[]
common=read(p/'common-reuse-applicability.json');refs(common);assert common['checked_references']==1796 and common['mismatches']==[]
for r in result['own_genuine_legacy_checks']:
    obj=json.loads(verify(r));assert obj.get('exit_code',obj.get('returncode'))==0
summary=read(p/'native-summary.json');refs(summary)
assert summary['new_native_operations']==3 and summary['new_proof_or_qualification'] is False
for op in summary['actual_outer_terminals'].values():
    assert op['exit_code']==0 and op['terminal_chunk']
    proc=json.loads(verify(op['process']));assert proc['exit_code']==0 and proc['terminal'] is True and not proc['stderr']
    assert proc['helper_pid']==op['helper_pid'] and proc['driver_pid']==op['driver_pid']
accepted_ref=result['native_research_draft']['accepted'];accepted=json.loads(verify(accepted_ref));refs(accepted)
attempt=json.loads(verify(accepted['candidate']));assert attempt['candidate'] is None and attempt['layout_review'] is None
assert attempt['state']=='pending_review' and accepted['state']=='accepted'
assert accepted['layout_review']==ref(p/'layout-review.json')
assert {k:v for k,v in accepted.items() if k not in ['candidate','layout_review','state']}=={k:v for k,v in attempt.items() if k not in ['candidate','layout_review','state']}
ptr=read(p/'delivery/current.json');assert ptr['record']==accepted_ref and ptr['state']=='current'
fresh=json.loads(read(p/'freshness-process.json')['stdout']);assert fresh==summary['freshness_status'];assert fresh['record']==accepted_ref and fresh['status']=='current' and fresh['checkpoint']=='final_delivery'
assert len(accepted['documents'])==1;doc=accepted['documents'][0];assert doc['page_count']==len(doc['page_previews'])==5
page_inspection=read(BASE/'corpus-reader-round5-reviewer-page-inspection.json')['reviewers']['RB'];assert page_inspection['attempt']==accepted['candidate'];assert [x['image'] for x in page_inspection['pages']]==doc['page_previews']
docdir=(ROOT/doc['detail']['path']).parent;detail=json.loads(verify(doc['detail']));refs(detail);inspection=read(docdir/'pages/inspection.json');assert inspection['metadata']['author']==inspection['metadata']['creationDate']=='' and inspection['page_count']==5
jobs=[]
for name in ['compile-run.json','query-run.json','pdf-run.json']:
 j=read(docdir/name);assert j['status']=='passed' and j['exit_code']==0 and j['terminal_reaped'] and j['descendants_terminal']
 assert not j['descendant_inventory_unknown'] and not j['remaining_processes'] and not j['errors'];verify(j['profile']);verify(j['qualification']);jobs.append(ref(docdir/name))
for name in ['final-handoff-digest.json','final-pending.json']:
 cp=read(p/name);assert cp['returncode']==0;v=json.loads(cp['stdout']);assert v['remaining']==0 and v.get('items',v.get('requests'))==[]
actual_terms=read(p/'terminal-observations.json');assert actual_terms['current_process_observation']['returncode']==1 and actual_terms['current_process_observation']['stdout']==''
assert actual_terms['final_writer']['pid']==2111 and terminal['final_writer_terminal']['chunk_id']=='d9a4ee'
pids=actual_terms['current_process_observation']['argv'][2]+',2111'
ps=subprocess.run(['ps','-p',pids,'-o','pid=,stat=,args='],capture_output=True,text=True);assert ps.returncode==1 and ps.stdout==''
assert ref(TASKDIR/'task.json')==task
v={'assignment_id':'G5-CORPUS-RB','candidate_id':result['candidate_id'],'source':ref(p/'review.json'),'outcome':'passed','criteria_count':3,'final_writer_terminal_confirmed':True,'owned_processes_stopped':True,'terminal_observation':ref(BASE/'corpus-RB-reader-round5-terminal-observation.json'),'preservation':ref(p/'final-preservation.json'),'current_native_jobs':jobs,'accepted_draft':accepted_ref,'all_pages_directly_viewed_by_manager':doc['page_previews'],'page_inspection':ref(BASE/'corpus-reader-round5-reviewer-page-inspection.json'),'content_inspection':ref(BASE/'corpus-reader-round5-candidate-inspection.json'),'manager_final_content_read':'3a6e9e full final review; c8bd14 full scientific assessment','manager_full_terminal_records_read':'001291 full terminal/preservation/native summary;196c15 read-scope and actual shard/process shapes','selected_reference_count':len(checked),'selected_reference_bytes':sum(checked.values()),'references':[{'path':k[0],'sha256':k[1],'bytes':n} for k,n in checked.items()],'mismatches':[],'task_revision':s['revision'],'task':task,'baseline':st['digest'],'semantic_disposition':'All three original criteria are supported by current mapped assessment, complete current relation checks and accountable retained source reasoning. G06/G07 narrow checked credit only; G48 support, G04M/G05T/D02 and all later duties preserved. No mandatory or optional delay finding.','limits':'This complete final handoff inspection does not claim a fresh full manual reread of all manuscripts or repeated reference arrays. Every preserved reference checked; no long public reader/proof/qualification/native operation replay. Historical incidents and all actual failed/corrected wrappers remain attributable.','remaining':'Serial actual review registration; original A mandatory correction and same-RA affected-version review before complete current pass set/SEN. Preserve this exact B pass; no peer defect is attributed to B.'}
v['process_absence']={'argv':ps.args,'returncode':ps.returncode,'stdout':ps.stdout,'stderr':ps.stderr}
out=BASE/'corpus-manager-review-RB-reader-round5.json'
with out.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
print(json.dumps({'inspection':ref(out),'references':len(checked),'bytes':sum(checked.values()),'outcome':'passed','canonical_mutations':0}),flush=True)
