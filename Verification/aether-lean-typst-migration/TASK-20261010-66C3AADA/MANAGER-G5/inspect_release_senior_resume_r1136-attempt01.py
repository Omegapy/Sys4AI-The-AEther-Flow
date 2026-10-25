from pathlib import Path
import json,hashlib,datetime
ROOT=Path.cwd();BASE=ROOT/'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/MANAGER-G5';TD=ROOT/'Tasks/Task-full-lean-4-and-typst-migration-2026-10-10--66C3AADA';S=TD/'artifacts/orchestration/work/G5-PROJECTOR-SEN/round7';D=S/'resume-r1136'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def ref(p):return {'path':str(p.relative_to(ROOT)),'sha256':sha(p)}
def read(p):return json.loads(p.read_text())
def save(p,v):
 with p.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
 return ref(p)
expected='02f423258a184fa5fb02686cafba7bf3772ac575dfbd0ae693b11a34fa9ad941';tp=TD/'task.json';assert sha(tp)==expected
current=read(tp);assignment=current['orchestration']['assignments']['G5-PROJECTOR-SEN'];assert current['revision']==1139 and assignment['status']=='active'
old=read(BASE/'projector-SEN-runtime-round7-NEW-release.json');ack=read(S/'read-acknowledgement.json');app=read(D/'read-applicability.json');admission=read(D/'public-admission.json');result=read(D/'admission-checkpoints-result.json');terminal=read(D/'admission-checkpoints-terminal.json')
assert app['context']==ack['context']==assignment['context']==old['context']
assert app['role']==assignment['role'] and app['baseline']==assignment['baseline']==old['baseline']
assert not app['current_substantive_input_changes'] and not app['substantive_work_started'] and app['native_calls']==0
for newkey,oldkey in [('fresh_complete_from_prior','fresh_complete'),('retained_exact_complete','retained_exact_complete'),('bounded_reading','bounded_reading'),('hash_only_not_new_full_read','hash_only_not_new_full_read'),('ordered_scientific_guidance','ordered_scientific_guidance')]:assert app['retained_read_scope'][newkey]==ack[oldkey]
assert read(D/'public-current-owner-return.json')['returned_assignment']==assignment
assert (D/'owner-admission-task1139.json').read_bytes()==tp.read_bytes()
assert read(D/'public-snapshot-return.json')['returned']==ref(D/'owner-admission-task1139.json')
assert read(D/'current-owner.json')['admission']==ref(D/'owner-admission-task1139.json')
assert admission['status']=='passed' and admission['task_sha256']==expected and admission['native_calls']==0 and admission['process_calls_during_admission']==0
assert result['status']=='completed' and result['task_sha256']==expected and result['collaboration_helper_calls']==6 and result['native_calls']==result['other_process_calls']==result['receipt_mutations']==0
assert terminal['returncode']==0 and terminal['stderr']=='' and terminal['child_reaped']
refs={}
def collect(v):
 if isinstance(v,dict):
  if isinstance(v.get('path'),str) and isinstance(v.get('sha256'),str):
   p=ROOT/v['path']; assert p.is_file(),p;assert sha(p)==v['sha256'],p;refs[(v['path'],v['sha256'])]=dict(v)
  for z in v.values():collect(z)
 elif isinstance(v,list):
  for z in v:collect(z)
files=['read-applicability.json','public-admission.json','admission-checkpoints-result.json','admission-checkpoints-terminal.json','current-owner.json','public-admitted-scope-return.json','public-snapshot-return.json','admission_checkpoints.py']
for name in files:
 collect(ref(D/name))
 if name.endswith('.json'):collect(read(D/name))
notice=read(BASE/'boards/PROJECTOR/collaboration/messages/projector_r4_timing_disposition.json')['payload']; digests=[];children=[]
for stage in ['before-resume','before-shared-interface']:
 cp=read(D/(stage+'.json'));collect(ref(D/(stage+'.json')));collect(cp)
 for mode in ['current','unread','pending']:
  p=D/(stage+'-'+mode+'-0.json');r=read(p);collect(ref(p));assert r['exit_code']==0 and r['stderr']=='' and r['actual_child_reaped'];assert r['task_sha256_before']==r['task_sha256_after']==expected
  z=json.loads(r['stdout']);assert z['remaining']==0
  if mode=='pending':assert z['requests']==[] and z['wake'] is False
  else:
   assert z['total']==z['returned']==1 and len(z['items'])==1
   assert z['items'][0]['message']==notice and z['items'][0]['reported_reading'] is False
   assert [h['assignment'] for h in z['items'][0]['handling']]==['MANAGER-G5','MANAGER-G5']
   digests.append(z)
  children.append({'reference':ref(p),'exit_code':0,'child_reaped':True,'mode':mode,'stage':stage})
assert all(x==digests[0] for x in digests)
collect(digests[0])
for name,h in [('narrative/synthesis.typ','e17ef5a8ca31d41d5adddd9d5073922d02edd8ab7f28bdf8e96d8bfdd990cd6c'),('manifest.json','2bba5159da61738c5f610c413a4b02094bf04b9b965aa79c4ba9ce91bd97a7aa'),('partial-stop-handoff-20261023.json','d9d16d5b84c27d0a953c451cbaf02635eafa786565cbd526f681309f8f23bc38')]:assert sha(S/name)==h;collect(ref(S/name))
assert sha(tp)==expected
inspection={'status':'passed','scope':'Same unchanged SEN resume admission and checkpoint inspection only; no mathematical/native validation rerun.','task_revision':1139,'task_sha256':expected,'assignment_id':'G5-PROJECTOR-SEN','read_applicability':ref(D/'read-applicability.json'),'public_admission':ref(D/'public-admission.json'),'aggregate':ref(D/'admission-checkpoints-result.json'),'inner_terminal':ref(D/'admission-checkpoints-terminal.json'),'actual_outer_terminal':{'session_id':69203,'chunk_id':'398ff3','exit_code':0,'source':'Actual same-native SEN message reports observed tool return, separate from subprocess receipt.','no_live_handles_reported':True},'children':children,'checks':{'exact_current_assignment_and_snapshot':True,'unchanged_context_and_reading_scope':True,'all_six_child_returns_successful':True,'all_four_current_unread_payloads_equal':True,'both_pending_empty':True,'partial_source_manifest_stop_preserved':True},'collaboration_disposition':'Exact historical timing notice read in full with both targets. Same SEN native acknowledgement is attributable; store reported_reading remains false and both handling records belong to MANAGER-G5. Preserve existing unpublished scope refusal; no retry or new pristine-context claim.','reading_scope':'Full current operational metadata/source read; exact reference arrays machine rehashed. Initial overlarge displays truncated and recovered by focused metadata reads; no new complete transitive content or raw-tree reading claim.','reference_count':len(refs),'reference_bytes':sum((ROOT/r['path']).stat().st_size for r in refs.values()),'mismatches':[],'references':list(refs.values())}
iref=save(BASE/'projector-SEN-runtime-round7-resume-r1136-admission-inspection.json',inspection)
release={k:v for k,v in old.items() if k not in ['task_revision','task_snapshot','admission_inspection','public_admission','checkpoints','released_at','instructions']}
release.update(task_revision=1139,task_snapshot=ref(D/'owner-admission-task1139.json'),admission_inspection=iref,public_admission=ref(D/'public-admission.json'),checkpoints=[ref(D/'before-resume.json'),ref(D/'before-shared-interface.json')],read_applicability=ref(D/'read-applicability.json'),resume_event=ref(BASE/'native-reader-stage-projector-SEN-runtime-round7-resume-r1136-execution.json'),resume_actual_terminal={'session_id':72607,'chunk_id':'e5a649','exit_code':0},admission_actual_terminal=inspection['actual_outer_terminal'],supersedes_release=ref(BASE/'projector-SEN-runtime-round7-NEW-release.json'),partial_stop=ref(S/'partial-stop-handoff-20261023.json'),instructions='User explicitly resumed the same execution from r1136. This is the NEW substantive release at actual Task1139; the prior1132 release remains historical and superseded. Continue only outstanding work from the exact preserved partial source/manifest/stop. '+old['instructions'],released_at=datetime.datetime.now(datetime.timezone.utc).isoformat())
assert sha(tp)==expected
rr=save(BASE/'projector-SEN-runtime-round7-resume-r1136-NEW-release.json',release)
print(json.dumps({'inspection':iref,'release':rr,'reference_count':len(refs),'bytes':inspection['reference_bytes'],'task_revision':1139,'mismatches':[]}))
