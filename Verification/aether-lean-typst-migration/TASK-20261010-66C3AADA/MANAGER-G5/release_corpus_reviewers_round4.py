"""Inspect actual completed checkpoints and issue unchanged mapped-review releases."""
from team import *
from datetime import datetime, timezone
s=state();assert s['revision']==1356 and s['orchestration']['writer']=='/root/migration_manager_g5'
taskref=ref(TASKDIR/'task.json');before=(TASKDIR/'task.json').read_bytes()
manager=BASE/'corpus-round4-reviewers-manager-start-interface-checkpoint.json'
m=json.loads(manager.read_bytes());assert m['task_revision']==1356 and m['task_sha256']==taskref['sha256']
assert m['items']==[] and m['pending']['requests']==[] and m['pending']['remaining']==0
for r in m['actual_children']:assert r['returncode']==0 and not r['stderr']
checked={}
def check(rr):
 r={k:rr[k] for k in ('path','sha256')};assert ref(r['path'])==r,r
 size=(ROOT/r['path']).stat().st_size
 if 'bytes' in rr:assert size==rr['bytes']
 checked[(r['path'],r['sha256'])]={**r,'bytes':size};return r
def walk(v):
 if isinstance(v,dict):
  if isinstance(v.get('path'),str) and isinstance(v.get('sha256'),str):check(v)
  for q in v.values():walk(q)
 elif isinstance(v,list):
  for q in v:walk(q)
records={}
for slot,summary_name,terminal_name,expected_sum,expected_term in [
 ('RA','admission-checkpoint-handoff.json','checkpoint-shell-terminal.json','4b986ca36998f945b3ddeb97b5c3a07a2df4146128fc95b292ccb3349d03c4aa','7051c410eb6eb8fa55c1ef448ab8a57396e1fdaa6bc7f519afb34dcc4a06b64a'),
 ('RB','checkpoint-summary.json','checkpoint-terminal.json','dffe198d829682bc7e585fa0d88e814aa4df6c33593e83fa860736b1afc78fd9','29862677a807433c9aac827592d2880c9f7eb757bb99edd31462880c7dcd6a6b')]:
 aid='G5-CORPUS-'+slot;a=s['orchestration']['assignments'][aid];assert a['state']=='active' and a['round']==4
 d=TASKDIR/'artifacts/orchestration/work'/aid/'round4'
 cp=BASE/('contract-'+aid+'-round4.json');c=json.loads(cp.read_bytes());assert a['native_id']=='/root/migration_manager_g5/corpus_'+slot.lower()
 assert c['baseline']['sha256']==s['orchestration']['subtasks']['CORPUS-INVENTORY']['digest']
 ri=BASE/f'corpus-{slot}-round4-read-inspection.json';i=json.loads(ri.read_bytes());assert i['status']=='passed_required_read_identity_and_coverage'
 check(i['acknowledgement']);check(i['contract']);check(ref(ri));check(ref(cp))
 summary=d/summary_name;terminal=d/terminal_name
 assert ref(summary)['sha256']==expected_sum and ref(terminal)['sha256']==expected_term
 q=json.loads(summary.read_bytes());t=json.loads(terminal.read_bytes());walk(q);walk(t);check(ref(summary));check(ref(terminal));check(ref(d/'run_admission_checkpoints.py'))
 if slot=='RA':
  assert t['terminal']['exit_code']==0 and t['live_session'] is None
  assert q['before_task']==q['after_task'] and q['before_task']['revision']==1356
  ad=json.loads((ROOT/q['admission']['path']).read_bytes());assert ad['exit_code']==0 and not ad['stderr']
  assert ad['before_task']==ad['after_task'] and ad['before_task']['sha256']==taskref['sha256']
  assert ad['public_return_metadata']['own_assignment']['native_id']==a['native_id'];walk(ad)
  snapshot=ad['exact_task_snapshot'];outs=q['checkpoints']
  provenance=ad['snapshot_provenance']
 else:
  assert t['checkpoint_driver']['exit_code']==0 and t['child_returncodes']==[0,0,0,0]
  ad=json.loads((ROOT/q['records'][0]['path']).read_bytes());assert ad['returncode']==0 and not ad['stderr'];walk(ad)
  assert ad['task_before']==ad['task_after'] and ad['task_before']['sha256']==taskref['sha256']
  returned=json.loads(ad['stdout']);snapshot=returned['snapshot'];assert snapshot=={k:q['snapshot'][k] for k in ('path','sha256')}
  outs=q['records'][1:];provenance=q['snapshot_provenance']
 assert (ROOT/snapshot['path']).read_bytes()==before
 for rr in outs:
  check(rr);v=json.loads((ROOT/rr['path']).read_bytes());assert v.get('exit_code',v.get('returncode'))==0 and not v['stderr']
  lhs=v.get('before_task',v.get('task_before'));rhs=v.get('after_task',v.get('task_after'));assert lhs==rhs and lhs['sha256']==taskref['sha256']
  body=json.loads(v['stdout']);assert body['remaining']==0 and body.get('items',body.get('requests'))==[]
 records[slot]={'assignment':aid,'native_id':a['native_id'],'contract':ref(cp),'read_acknowledgement':i['acknowledgement'],'read_inspection':ref(ri),'read_commit_revision':1355 if slot=='RA' else 1356,'admitted_checkpoint':ref(summary),'terminal':ref(terminal),'snapshot':check(snapshot),'scope_attribution':provenance,'all_current_checkpoint_outcomes':0,'digest_items':0,'pending_requests':0}
walk(m);check(ref(manager));assert (TASKDIR/'task.json').read_bytes()==before
inspection={'status':'passed_current_read_admission_checkpoint_boundary','observed_at':datetime.now(timezone.utc).isoformat(),'task_revision':1356,'task':taskref,'baseline':s['orchestration']['subtasks']['CORPUS-INVENTORY']['digest'],'reviewers':records,'manager_checkpoint':ref(manager),'manager_actual_terminal':{'chunk_id':'b5f272','exit_code':0},'manager_complete_record_reads':['20f57d','fbc8ae','96c22b','126b78','3f3204'],'current_reference_count':len(checked),'current_reference_bytes':sum(v['bytes'] for v in checked.values()),'references':list(checked.values()),'mismatches':[],'historical_boundary':'Empty current digest and pending results do not erase historical material threads or any of the three distinct incidents. All exact originating dispositions remain in current contracts.','scientific_feedback':'None supplied to either reviewer or Root; manager private findings remain withheld until both immutable current first assessments.','scope':'Current read/admission/checkpoint inspection only. No semantic pass, proof credit, public-reader or native rerun.'}
ip=BASE/'corpus-reviewers-round4-admission-inspection.json'
with ip.open('x') as f:json.dump(inspection,f,indent=2);f.write('\n')
for slot in ('RA','RB'):
 r=records[slot];old=json.loads((BASE/f'corpus-release-{slot}-round3.json').read_bytes())
 for k in ['contract','read_acknowledgement','read_commit_revision','admitted_checkpoint','terminal']:old[k]=r[k]
 old.update(task_revision=1356,task_sha256=taskref['sha256'],round=4,baseline=inspection['baseline'],admission_inspection=ref(ip),common_observation=ref(BASE/'corpus-round4-common-reader/common-observation.json'))
 old['release']='NEW substantive current mapped corpus R4 review release under the unchanged exact contract. Complete the assigned-candidate semantic, source, relation, evidence-lineage and original three-criterion assessment across all nine papers. Preserve an immutable own substantive current first assessment with precise unread limits before any other current verdict or comparative feedback. Report its path/hash and actual process state. Reuse the exact G5 common public observation only after current dependency/applicability checks within its explicit coverage; attribute it to G5, never an unperformed reviewer invocation or current lease. Retain successful unchanged evidence wherever the contract permits; perform genuine affected or explicitly required checks. Complete actual qualified research_draft/all-page delivery, current freshness and remaining participant checkpoints, then stop all owned processes/writes and return exact immutable handoff plus actual terminals.'
 old['limits']='No current peer proposal/verdict access before prescribed gates, source/framework/profile/qualification/proof changes, canonical writes, extra delegation, Git or external distribution. Preserve all failures and current-versus-historical attribution. Exact decimal2000000000 native ceiling and separate PDF limits remain; no new workload guarantee or discharge of Foundations COMPLETE-export duty. Full original later mathematical and implementation duties remain.'
 p=BASE/f'corpus-release-{slot}-round4.json'
 with p.open('x') as f:json.dump(old,f,indent=2);f.write('\n')
 print(json.dumps({'slot':slot,'release':ref(p),'inspection':ref(ip),'references':len(checked),'bytes':inspection['current_reference_bytes']}),flush=True)
