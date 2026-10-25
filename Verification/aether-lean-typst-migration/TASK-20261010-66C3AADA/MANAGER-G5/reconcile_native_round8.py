"""Verify genuine current engineering qualification and exact current dispositions."""
from team import *
w='Verification/aether-lean-typst-migration/'+TASK+'/work/G5-NATIVE/round8/'
r=json.loads((ROOT/(w+'result.json')).read_bytes());assert ref(w+'result.json')['sha256']=='77adc1df3327f2cf447486a7ebabf176d3b55dc79dd838b3046d688e7f361b44'
assert ref(w+'result-leaf.json')['sha256']=='5ca913e5320d8256d7a078d726b1548103e45e8590c851d7259f0e4acc956975'
assert state()['revision']==652 and state()['orchestration']['assignments']['G5-NATIVE']['state']=='completed'
refs={}
def collect(v):
 if isinstance(v,dict):
  if isinstance(v.get('path'),str) and isinstance(v.get('sha256'),str):
   rr={'path':v['path'],'sha256':v['sha256']};assert rr['path'] not in refs or refs[rr['path']]==rr;refs[rr['path']]=rr
  for x in v.values():collect(x)
 elif isinstance(v,list):
  for x in v:collect(x)
for name in ['result','result-leaf','preservation','qualification-result','current-reader-result','direct-size-check','boundary-qualification','import-qualification','reads']:
 collect(json.loads((ROOT/(w+name+'.json')).read_bytes()))
iq=json.loads((ROOT/(w+'import-qualification.json')).read_bytes())
for k in ['compilation','control_run','export_run','replay_run']:collect(json.loads((ROOT/iq[k]['path']).read_bytes()))
for path,rr in refs.items():assert ref(path)==rr,path
assert [c['requirement'] for c in r['criteria']]==state()['orchestration']['subtasks']['NATIVE-TRUST']['baseline']['criteria']
assert r['failure_history']['new_failed_gate'] is None and not r['existing_source_changes'] and r['native_handles_remaining']==0
pure=json.loads((ROOT/(w+'current-reader-result.json')).read_bytes());assert pure['native_calls']==0 and pure['old_profile_rejection']=='native_owner_changed' and pure['qualification_only_proof_rejection']=='formal_probe_export_not_proof'
q=json.loads((ROOT/(w+'boundary-qualification.json')).read_bytes())
for key,rr in q['checks'].items():
 row=json.loads((ROOT/rr['path']).read_bytes());assert row['terminal_reaped'] and row['descendants_terminal'] and not row['descendant_inventory_unknown'] and not row['remaining_processes'] and not row['errors']
pages=json.loads((BASE/'native-round8-manager-digest-pages.json').read_bytes());assert pages[-1]['remaining']==0 and len({p['checkpoint'] for p in pages})==1
items=[i for p in pages for i in p['items']]
for x in items:assert ref(x['source']['path'])==x['source']
snap=collab('G5-POLICY-NATIVE-TRUST','snapshot',dict(operation_id='native_final_review08',selected_ids=[x['message']['message_id'] for x in items]));save('native-round8-snapshot-receipt.json',snap)
sp=str((BASE/'boards/NATIVE-TRUST/collaboration/snapshots/native_final_review08.json').relative_to(ROOT))
ir=ref(save('native-round8-inspection.json',dict(status='passed',result=ref(w+'result.json'),leaf=ref(w+'result-leaf.json'),references=list(refs.values()),reference_count=len(refs),reference_bytes=sum((ROOT/p).stat().st_size for p in refs),criteria=r['criteria'],snapshot=ref(sp),
 direct_inspection='Complete final result/leaf, guide, qualify.py and check_current.py read. Eight actual boundary leaves reopened with exact hashes and expected EPERM/access-denied/offline/cancellation/version outcomes; every process known-terminal. Four fresh import phases bind source/object/profile/owner; control emits markers and trusted export/replay omit them. Pure reopening forbids native execution, rejects old profile and qualification-only proof use. Exact17 reader postimages and19 old profiles preserved; one supported new pilot profile. Four monitor/policy AST identities support reuse only as unchanged component evidence, not relabeled old execution.',
 current_scope='Original six engineering criteria. Proper target/scientific consumers, real009 positive/restored-between negatives/final calibration and Delivery/PDF qualification remain pending. Typst DNS failure alone is not OS denial; bounds retain sampled/per-file distinction.',
 board_disposition='29 existing messages match exact previously inspected round7 snapshots and retain resolved source-findings/history applicability. New R8 qualification notice is addressed by these current results; no outstanding source defect or new requested scope. All30 messages and each target receive current attributable verification disposition.',
 native_observation='Actual filtered collaboration.list_agents returned same native_trust completed after final handoff; all actual sessions terminal and writes stopped.',limits=r['limits'])))
def record(kind,data):
 response=event(kind,data,evidence=['Current exact R8 engineering qualification directly inspected; '+str(len(refs))+' references match, six original criteria and all current message targets retained.']);save('native-round8-'+str(state()['revision'])+'-receipt.json',response)
record('artifact.register',dict(artifact_id='G5-NATIVE-R8-RESULT',assignment_id='G5-NATIVE',source_path=w+'result-leaf.json'))
record('artifact.register',dict(artifact_id='G5-NATIVE-R8-REVIEW-SNAPSHOT',assignment_id='MANAGER-G5',source_path=sp))
record('result.record',dict(result_id='G5-RESULT-NATIVE-R8',assignment_id='G5-NATIVE',acceptance_id=None,baseline=r['baseline']['sha256'],round=8,artifact_ids=['G5-NATIVE-R8-RESULT'],changes=r['changes'],checks=[ir,*r['checks']],limitations=r['limits']))
record('subtask.verify',dict(subtask_id='NATIVE-TRUST',baseline=r['baseline']['sha256'],round=8,result_id='G5-RESULT-NATIVE-R8',acceptance_id=None,artifacts=['G5-NATIVE-R8-RESULT','G5-NATIVE-R8-REVIEW-SNAPSHOT'],criteria=[dict(criterion=c['requirement'],evidence=c['observation']) for c in r['criteria']],inspection=[ir]))
rows=[]
for x in items:
 for target in x['message']['targets'] or [None]:
  rows.append(dict(message_id=x['message']['message_id'],target=target,disposition='addressed',owner='MANAGER-G5',decision_kind='verification',decision_id='NATIVE-TRUST',evidence=[ir],reason='Current R8 engineering qualification verified; resolved prior source findings retain exact unchanged-component attribution. New target/scientific/Delivery gates remain separate.'))
assessment=collab('G5-POLICY-NATIVE-TRUST','assess',dict(subtask='NATIVE-TRUST',assessments=rows));save('native-round8-manager-assessment.json',assessment)
assert assessment['eligible'] and not assessment['pending']
print(json.dumps({'revision':state()['revision'],'inspection':ir,'references':len(refs),'messages':len(items),'targets':len(rows),'eligible':True}),flush=True)
