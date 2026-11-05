"""Exact RB final inspection using actual R4 schemas; no native or public validator replay."""
from operate import *
from datetime import datetime, timezone
W=TASKDIR/'artifacts/orchestration/work';p=W/'G5-CORPUS-RB/round4';s=state();task=ref(TASKDIR/'task.json')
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
result=read(p/'review.json');assert ref(p/'review.json')['sha256']=='92db91ef4d3be67e8a226724220297f36691a7d842ab876974cacda621b81e78';refs(result)
assert result['round']==4 and result['assignment_id']=='G5-CORPUS-RB' and result['candidate_id']=='G5-CANDIDATE-CORPUS-B-R4'
assert result['decision']=='pass' and result['mandatory_findings']==[]
assert [x['requirement'] for x in result['criteria']]==st['baseline']['criteria'] and all(x['decision']=='pass' for x in result['criteria'])
terminal=read(BASE/'corpus-RB-round4-terminal-observation.json');assert terminal['final_writer_terminal']['exit_code']==0
native=terminal['receipt']['result']['agents'];assert len(native)==1 and native[0]['agent_name']==result['native_id'] and set(native[0]['agent_status'])=={'completed'}
assert ref(p/'review.json')['sha256'] in native[0]['agent_status']['completed'];refs(terminal)
preserve=read(p/'final-preservation.json');assert preserve['mismatches']==[] and preserve['checked_unique_versions']==546
preserved_rows=[]
for shard in preserve['shards']:
    obj=json.loads(verify(shard));preserved_rows.extend(obj['rows'])
assert len(preserved_rows)==546
for r in preserved_rows:
    assert r['matched'] is True;verify({**r['source'],'bytes':r['bytes']})
audit=read(p/'inventory-checks.json');app=read(p/'complete-applicability.json')
assert audit['errors']==app['errors']==[]
assert len(app['semantic_comparison_to_own_R3'])==138 and len(app['group_prerequisite_checks'])==190 and len(app['consumer_routes'])==16
assert app['concrete_write_count']==70 and app['map_substitutions']==27 and app['current_dependency_count']==116
semantic=read(p/'scientific-assessment.json');refs(semantic);assert semantic['decision']=='pass' and semantic['material_findings']==[]
common=read(p/'common-reuse-applicability.json');refs(common);assert common['checked_references']==1480 and common['mismatches']==[]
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
page_inspection=read(BASE/'corpus-round4-reviewer-page-inspection.json')['reviewers']['RB'];assert page_inspection['attempt']==accepted['candidate'];assert [x['image'] for x in page_inspection['pages']]==doc['page_previews']
docdir=(ROOT/doc['detail']['path']).parent;detail=json.loads(verify(doc['detail']));refs(detail);inspection=read(docdir/'pages/inspection.json');assert inspection['metadata']['author']==inspection['metadata']['creationDate']=='' and inspection['page_count']==5
jobs=[]
for name in ['compile-run.json','query-run.json','pdf-run.json']:
 j=read(docdir/name);assert j['status']=='passed' and j['exit_code']==0 and j['terminal_reaped'] and j['descendants_terminal']
 assert not j['descendant_inventory_unknown'] and not j['remaining_processes'] and not j['errors'];verify(j['profile']);verify(j['qualification']);jobs.append(ref(docdir/name))
for name in ['final-handoff-digest.json','final-pending.json']:
 cp=read(p/name);assert cp['returncode']==0;v=json.loads(cp['stdout']);assert v['remaining']==0 and v.get('items',v.get('requests'))==[]
assert ref(TASKDIR/'task.json')==task
v={'assignment_id':'G5-CORPUS-RB','candidate_id':result['candidate_id'],'source':ref(p/'review.json'),'outcome':'passed','criteria_count':3,'final_writer_terminal_confirmed':True,'owned_processes_stopped':True,'terminal_observation':ref(BASE/'corpus-RB-round4-terminal-observation.json'),'preservation':ref(p/'final-preservation.json'),'current_native_jobs':jobs,'accepted_draft':accepted_ref,'all_pages_directly_viewed_by_manager':doc['page_previews'],'page_inspection':ref(BASE/'corpus-round4-reviewer-page-inspection.json'),'content_inspection':ref(BASE/'corpus-round4-review-content-inspection.json'),'manager_final_content_read':'f45616','manager_full_terminal_records_read':'deb5e6 and 1ce185','selected_reference_count':len(checked),'selected_reference_bytes':sum(checked.values()),'references':[{'path':k[0],'sha256':k[1],'bytes':n} for k,n in checked.items()],'mismatches':[],'task_revision':s['revision'],'task':task,'baseline':st['digest'],'semantic_disposition':'All three original criteria are supported by current mapped assessment, complete current relation checks and accountable retained source reasoning. G06/G07 narrow checked credit only; G48 support, G04M/G05T/D02 and all later duties preserved. No mandatory or optional delay finding.','limits':'This complete final handoff inspection does not claim a fresh full manual reread of all manuscripts or repeated reference arrays. Every preserved reference checked; no long public reader/proof/qualification/native operation replay. Historical incidents and all actual failed/corrected wrappers remain attributable.','remaining':'Serial current review registration, same senior, actual acceptance, separate implementer and all later original scope.'}
out=BASE/'corpus-manager-review-RB-round4.json'
with out.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
print(json.dumps({'inspection':ref(out),'references':len(checked),'bytes':sum(checked.values()),'outcome':'passed','canonical_mutations':0}),flush=True)
