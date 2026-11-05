"""Inspect actual current public admissions and issue own-only round3 releases."""
from team import *
import datetime
W=TASKDIR/'artifacts/orchestration/work';A=W/'G5-FOUNDATIONS-A/round3/checkpoints';B=W/'G5-FOUNDATIONS-B/round3'
raw=(TASKDIR/'task.json').read_bytes();s=json.loads(raw);o=s['orchestration']
assert s['revision']==1379 and o['writer']=='/root/migration_manager_g5' and o['stage']=='active'
task_hash=hashlib.sha256(raw).hexdigest();assert task_hash=='e300e124e4d255c7c62eddc9e3066016f7f4cc77c944ff6f10491abd149f4a24'
refs={}
def load(p):return json.loads(pathlib.Path(p).read_bytes())
def add(r):
 key=(r['path'],r['sha256'])
 if key in refs:return
 p=pathlib.Path(r['path']);p=p if p.is_absolute() else ROOT/p
 with p.open('rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest()==r['sha256'],r
 refs[key]={k:r[k] for k in ('path','sha256')}
def walk(v):
 if isinstance(v,dict):
  if isinstance(v.get('path'),str) and isinstance(v.get('sha256'),str):add(v)
  for x in v.values():walk(x)
 elif isinstance(v,list):
  for x in v:walk(x)
def read(p,sha=None,scan=True):
 r=ref(p)
 if sha:assert r['sha256']==sha
 add(r);v=load(p)
 if scan:walk(v)
 return v
def keep(n,v):
 p=BASE/n
 with p.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
 return ref(p)
grant=read(BASE/'foundations-round3-committed-grant-exclusion.json','feecba2a780eaf1d97e2c4336faa380e3275e99b12f2778b82baed3de6c30ae8')
assert grant['status']=='passed' and grant['task_revision']==1379 and grant['task_sha256']==task_hash
assert grant['trusted_closure_refs']==244 and grant['common_input_count']==155 and grant['overlaps']==[] and not any(grant['forbidden_entry_counts'].values())
manager=read(BASE/'foundations-round3-manager-pre-release-checkpoint.json','12721a45c6ce905e196fb5567c6c9f07ed35a26595e329516719ba34aa9e350a')
md=read(ROOT/manager['digest']['path']);assert md['items']==[] and md['remaining']==0 and md['returned']==md['total']==0
assert manager['pending']['requests']==[] and manager['pending']['remaining']==0
mt=read(BASE/'foundations-round3-manager-pre-release-checkpoint-terminal.json');assert mt['actual_terminal']['exit_code']==0
ap=read(A/'checkpoint-package.json','ba6f234c40bb279b9d0a39b668f76f1a45b93903520a54a1e4655508d67c9653')
asu=read(ROOT/ap['summary']['path'],'655d73eca5f4457bb16195ecaa39255249c9edcad2951d1fbbbebdb4104e1745')
ae=read(ROOT/ap['outer_execution']['path'],'7eb6cbac1faacdf7341cc9400b98c75b9b8ef553d5f418647efaa93065fd66b5')
assert ap['task_revision']==1379 and ap['task_sha256']==task_hash and asu['task_unchanged']
assert asu['raw_task_before']==asu['raw_task_after'] and asu['raw_task_before']['sha256']==task_hash
assert ae['child_returncode']==0 and not ae['stderr']
at=ap['actual_terminals'];assert at['outer_session_id']==48289 and at['terminal_chunk']=='84ea81' and at['outer_exit_code']==at['driver_exit_code']==0
assert at['unresolved_known_handles']==[] and at['native_jobs_launched']==0
for key,call in {'public_admission_return':'source_records.admitted_scope','public_snapshot_return':'native_delivery.snapshot','supported_reopen_return':'source_records.task_record','retained_scope_return':'source_records.retained_scope'}.items():
 v=read(ROOT/asu[key]['path']);assert v['call']==call and v['status']=='returned' and v['arguments']['binding']==asu['binding']
 if key=='public_snapshot_return':assert v['return']==asu['public_snapshot']
 elif key=='supported_reopen_return':assert v['return']['projection_of_actual_public_return']==asu['raw_task_before']['selected_fields']
 else:assert pathlib.Path(v['return'])==A.parent.parent
for phase,r in asu['collaboration_calls'].items():
 ex=read(ROOT/r['path']);assert ex['returncode']==0 and not ex['stderr']
 out=json.loads(ex['stdout']);assert out['remaining']==0 and out.get('items',out.get('requests'))==[]
 assert ex['argv'][ex['argv'].index('--assignment')+1]=='G5-FOUNDATIONS-A'
 assert any(row['phase']==phase and row['pid']==ex['pid'] and row['returncode']==0 and row['evidence']==r for row in at['collaboration_calls'])
bs=read(B/'checkpoint-summary.json','6d93d97aad1b2fd6ce4ba7d4aa6f82fa7aa77b83caf12bc84bca702ba822a89d')
bt=read(B/'checkpoint-terminal.json','f3466e619f2ababb945b017b68c45034691b8b472d5ffbd7d8ff8fb3078da776')
assert bs['task_revision']==bt['task_revision']==1379 and bs['task_before_sha256']==bs['task_after_sha256']==bt['task_sha256']==task_hash
assert bs['task_unchanged'] and bt['task_unchanged']
assert bt['outer_execution']=={'tool':'exec_command/write_stdin','session_id':99023,'initial_chunk':'869964','terminal_chunk':'f693e0','exit_code':0}
for r,expected in zip(bs['executions'],[bs['admission'],bs['start_digest'],bs['shared_interface_digest'],bs['pending']]):
 ex=read(ROOT/r['path']);assert ex['returncode']==0 and ex['child_reaped']
 assert not (ROOT/ex['stderr']['path']).read_bytes() and json.loads((ROOT/ex['stdout']['path']).read_bytes())==expected
 assert any(row['pid']==ex['pid'] and row['returncode']==0 and row['child_reaped'] and row['stdout']==ex['stdout'] and row['stderr']==ex['stderr'] for row in bt['children'])
assert len(bs['executions'])==len(bt['children'])==4
assert all(v['items']==[] and v['remaining']==0 for v in [bs['start_digest'],bs['shared_interface_digest']])
assert bs['pending']['requests']==[] and bs['pending']['remaining']==0
assert bt['post_terminal_process_observation']['returncode']==1 and not bt['post_terminal_process_observation']['stdout'] and not bt['post_terminal_process_observation']['stderr']
snapshots={'A':asu['public_snapshot'],'B':bs['admission']['provider_returned_snapshot']}
packet=read(BASE/'inputs-G5-FOUNDATIONS-round3.json','872bc3a9e9779ee4242a1dab5128beb9b2cdfc3ec8338ba7fb7cf211fb216dbd',scan=False)
assert len(packet['selected_inputs'])==155
for r in packet['selected_inputs']:add(r)
reads_terminal=read(BASE/'foundations-round3-reads-terminal.json','f0e39a24c2d030bd8f1522a76960ccc561975d917c8ec772e9ec8e14abb6377f');assert reads_terminal['actual_terminal']['exit_code']==0 and reads_terminal['revision_after']==1379
records={}
for slot in ('A','B'):
 aid='G5-FOUNDATIONS-'+slot;a=o['assignments'][aid];c=read(BASE/('contract-'+aid+'-round3.json'))
 assert a['state']=='active' and a['round']==3 and a['function']=='solver' and a['baseline']==o['subtasks']['FOUNDATIONS']['digest']
 assert a['fit']['writes']==c['writes'] and c['criteria']==o['subtasks']['FOUNDATIONS']['baseline']['criteria']
 assert ref(BASE/('contract-'+aid+'-round3.json')) in a['context']
 for r in a['context']:add(r)
 assert snapshots[slot]['sha256']==task_hash and (ROOT/snapshots[slot]['path']).read_bytes()==raw
 ri=read(BASE/('foundations-'+slot+'-round3-read-inspection.json'),scan=False);assert ri['status']=='passed_required_read_gate_only'
 assert ri['acknowledgement']['sha256'] in a['role_reads']['evidence']
 if slot=='A':
  for key,value in asu['raw_task_before']['selected_fields']['own_assignment'].items():assert a[key]==value
 else:
  for key in ('native_id','baseline','round','role_reads'):assert bs['admission'][key]==a[key]
  assert bs['admission']['assignment']==aid and bs['admission']['scope']==str(W/aid)
 records[slot]=(a,c)
pids=[77486,77487,77491,77494,77499,77583,77556,77557,77560,77567,77570,77598]
ps=subprocess.run(['ps','-p',','.join(map(str,pids)),'-o','pid=,ppid=,stat=,command='],capture_output=True,text=True)
assert ps.returncode==1 and not ps.stdout and not ps.stderr
assert (TASKDIR/'task.json').read_bytes()==raw
terminals={'A':{'outer_session':48289,'initial_chunk':'522ffa','terminal_chunk':'84ea81','exit_code':0,'serializer_pid':77583,'serializer_chunk':'0fdbaa','serializer_exit':0},'B':{'outer_session':99023,'initial_chunk':'869964','terminal_chunk':'f693e0','exit_code':0,'serializer_pid':77598,'serializer_chunk':'7d4aa4','serializer_exit':0}}
inspection=keep('foundations-round3-admission-inspection.json',{'status':'passed_for_substantive_release','task_revision':1379,'task_sha256':task_hash,'A_package':ref(A/'checkpoint-package.json'),'B_summary':ref(B/'checkpoint-summary.json'),'B_terminal':ref(B/'checkpoint-terminal.json'),'actual_terminals':terminals,'terminal_attribution':'Actual originating owner tool-return messages and saved real subprocess records; manager did not consume worker sessions. Final serializer exits are external observations, not predicted by their running records.','source_inspection':['b1db6d full A package','8840f4 full A driver','388c3f full A summary','282b5b full B summary/terminal','422972 A outer/three public returns; actual reopen projection verified equal fully read own fields','34d911 full B admission code and four child command/terminal records','9fed36 complete manager current empty digest/pending'], 'manager_checkpoint':ref(BASE/'foundations-round3-manager-pre-release-checkpoint.json'),'committed_grant_check':ref(BASE/'foundations-round3-committed-grant-exclusion.json'),'references':list(refs.values()),'exact_reference_count':len(refs),'exact_reference_bytes':sum((pathlib.Path(r['path']) if pathlib.Path(r['path']).is_absolute() else ROOT/r['path']).stat().st_size for r in refs.values()),'mismatches':[],'known_pids':pids,'manager_ps':{'returncode':ps.returncode,'stdout':ps.stdout,'stderr':ps.stderr},'limits':'Admission/read/current-reference and grant-exclusion only; no candidate argument, private partial body, diagnostic/export/page inspection or scientific acceptance. Public snapshots checked as opaque exact bytes; stored historical input references are not relabeled current. All155selectedcurrent inputs and244adoptedoperative references excluded from current own writes. Each owner must complete deferred before-use duties and real current candidate operations under qualified bounds.'})
for slot,(a,c) in records.items():
 own=keep('foundations-'+slot+'-round3-admission-inspection.json',{'status':'passed_for_substantive_release','assignment_id':a['assignment_id'],'native_id':a['native_id'],'task_revision':1379,'task_sha256':task_hash,'contract':ref(BASE/('contract-'+a['assignment_id']+'-round3.json')),'read_inspection':ref(BASE/('foundations-'+slot+'-round3-read-inspection.json')),'current_snapshot':snapshots[slot],'own_checkpoint':ref(A/'checkpoint-package.json') if slot=='A' else ref(B/'checkpoint-summary.json'),'own_actual_terminals':terminals[slot],'manager_checkpoint':ref(BASE/'foundations-round3-manager-pre-release-checkpoint.json'),'grant_exclusion':{'own_writes':a['fit']['writes'],'trusted_current_refs':244,'common_current_inputs':155,'overlaps':[],'native_process_calls':0,'method':'Manager actual complete current adopted-target graph traversal and current committed role/input/grant comparison. Full combined manager inspection remains manager-only evidence; this worker projection supplies no peer partial or checkpoint body.'},'limits':'Current admission and scope only. All private payloads remain sealed, before-use scientific/native obligations and later independent acceptance remain.'})
 release=keep('foundations-'+slot+'-round3-NEW-release.json',{'kind':'new_substantive_release','at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'assignment_id':a['assignment_id'],'native_id':a['native_id'],'task_revision':1379,'task_sha256':task_hash,'baseline':c['baseline'],'contract':ref(BASE/('contract-'+a['assignment_id']+'-round3.json')),'common_packet':ref(BASE/'inputs-G5-FOUNDATIONS-round3.json'),'read_acknowledgement':ref(W/a['assignment_id']/'round3/read-acknowledgement.json'),'read_commit':ref(BASE/('native-reader-stage-foundations-'+slot+'-round3-reads-execution.json')),'current_snapshot':snapshots[slot],'manager_admission':own,'criteria':c['criteria'],'writes':c['writes'],
 'instructions':'Begin the complete independent Foundations candidate now within the exact current contract/common packet and own namespace. Read every deferred applicable scientific source, qualification, individual obligation, library and producer interface before dependent use. Preserve exact own prior partials and every actual failure/success; attribute any owned successor. Make real bounded attempts at well-specified mathematics in dependency order and retain precise unresolved proof/definition/model/library duties with readable original arguments. Use actual current qualified confined native routes for genuinely affected/new compile/export/replay and own native Typst/PDF delivery. Obtain the original-solver representative previously blocked COMPLETE export under the human-authorized decimal2000000000 initial_qualification profile, preserving whole declaration/dependency/proof output, actual bytes/resources and terminal evidence; no selected-name/truncated/fixture/qualification-only substitute or automatic cap increase. Preserve separate128MiB PDF/document bounds and all other protections. No ownership-only repeated qualification, unchanged successful proof or long whole-Research campaign. Candidate compilation/replay is not accepted theorem credit; genuinely independent target/trust and integrated scientific/nonvacuity/formal acceptance remain later. Complete before-candidate/final collaboration checkpoints, context-sufficient research draft/all-page review/current freshness and immutable full three-criterion handoff, then stop actual processes/writes. Keep current arguments/diagnostics/exports/pages sealed through complete canonical set and assigned mapped first assessments; report only operational milestones and exact paths/hashes to manager until permitted. No sibling material, broad recall, shared/canonical/runtime/profile/framework/knowledge/Task/Plan/Git/external mutation or nested delegation.',
 'scope':'All63selectedclaims,41home-ownerclaims,21individual open-owner obligations,original3criteria/6logicalfunctions,all33requirements/34units/ninepapers remain. Counts are navigation, no invented source laws, weakened premises or blanket deferral.',
 'provenance':'Same originating solver/current identical common inputs plus only own exact partial history. Preserve earlier manager compiler-warning exposure and all unknowns without pristine-context claim. Fresh current public admission is distinct from raw integrity and retained provenance. Original failed missing-object/output-limit records remain failures; current repaired/qualified engineering evidence grants no new scientific conclusion.'})
 print(json.dumps({'slot':slot,'release':release,'own_admission':own,'manager_only_inspection':inspection}),flush=True)
