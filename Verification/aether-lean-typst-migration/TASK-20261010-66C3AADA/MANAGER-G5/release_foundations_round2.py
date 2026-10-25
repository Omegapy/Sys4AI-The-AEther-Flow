"""Inspect actual current participant checkpoints, then issue own-only releases."""
from team import *
import datetime

TASKPATH=TASKDIR/'task.json'
raw=TASKPATH.read_bytes(); s=json.loads(raw); o=s['orchestration']
assert s['revision']==1205 and o['writer']=='/root/migration_manager_g5' and o['stage']=='active'
task_hash=hashlib.sha256(raw).hexdigest()
assert task_hash=='113865bd2335e8fc93d92b8d9702dbc8d32f81a6ea4fec60f5d668526d5fe2c7'
W=TASKDIR/'artifacts/orchestration/work'; A=W/'G5-FOUNDATIONS-A/round2/checkpoints'; B=W/'G5-FOUNDATIONS-B/round2'
refs={}
def load(p):return json.loads(pathlib.Path(p).read_bytes())
def add(r):
 path=pathlib.Path(r['path']); path=path if path.is_absolute() else ROOT/path
 assert hashlib.sha256(path.read_bytes()).hexdigest()==r['sha256'],r
 refs[(r['path'],r['sha256'])]={k:r[k] for k in ['path','sha256']}
def walk(v):
 if isinstance(v,dict):
  if isinstance(v.get('path'),str) and isinstance(v.get('sha256'),str):add(v)
  for z in v.values():walk(z)
 elif isinstance(v,list):
  for z in v:walk(z)
def read(p,expected=None,scan=True):
 r=ref(p)
 if expected:assert r['sha256']==expected
 add(r);v=load(p)
 if scan:walk(v)
 return v
def keep(n,v):
 p=BASE/n
 with p.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
 return ref(p)
grant=read(BASE/'foundations-round2-committed-grant-exclusion.json','e331f77338157b39d34c4410a3ca7bc4a9fa9b879cb59790485b79b5e47ecf27')
assert grant['status']=='passed' and grant['task_revision']==1205 and grant['task_sha256']==task_hash
assert grant['trusted_closure_refs']==234 and grant['common_input_count']==154 and not grant['overlaps'] and not any(grant['forbidden_entry_counts'].values())
digest=read(BASE/'foundations-round2-manager-start-digest.json','0b504895ace73a4a3c6584b48cb40316f09c9d8b95c30a686cac222dae7bd6b6')
assert digest['returncode']==0 and not digest['stderr'] and digest['task_unchanged'] and digest['task_sha256']==task_hash
dv=json.loads(digest['stdout']);assert dv['items']==[] and dv['remaining']==0
ap=read(A/'checkpoint-package.json','37f606f864a49a685bab95f91c20028683e12a489764ae32d6fb00dd4c4f80c9')
asu=read(ROOT/ap['summary']['path'],'801e7525fc075f39e52e1d87558bb9617d2a9929e0ab2ab445392f1beb9cdfe4')
ae=read(ROOT/ap['execution']['path'],'5900cfb5d93fe32de9193085eafb4f6bb7551346d8951e0ae1f5a31624139990')
assert ap['task_revision']==1205 and ap['task_sha256']==task_hash and asu['task_unchanged']
assert asu['raw_task_before']==asu['raw_task_after'] and asu['raw_task_before']['sha256']==task_hash
assert ae['child_returncode']==0 and not ae['stderr']
at=ap['terminal_observations'];assert at['outer_session_id']==26025 and at['terminal_chunk']=='37368c' and at['actual_exit_code']==0
assert at['unresolved_known_handles']==[] and at['native_jobs_launched']==0
expected_calls={'public_admission_return':'source_records.admitted_scope','public_snapshot_return':'native_delivery.snapshot','supported_reopen_return':'source_records.task_record','retained_scope_return':'source_records.retained_scope'}
for key,call in expected_calls.items():
 v=read(ROOT/asu[key]['path']);assert v['call']==call and v['status']=='returned' and v['arguments']['binding']==asu['binding']
 if key=='public_snapshot_return':assert v['return']==asu['public_snapshot']
 elif key=='supported_reopen_return':assert v['return']['projection_of_actual_public_return']==asu['raw_task_before']['selected_fields']
 else:assert pathlib.Path(v['return'])==A.parent.parent
for k,r in asu['collaboration_calls'].items():
 ex=read(ROOT/r['path']);assert ex['returncode']==0 and not ex['stderr']
 result=json.loads(ex['stdout']);assert result['remaining']==0
 assert result.get('items',result.get('requests'))==[]
 assert '--assignment' in ex['argv'] and ex['argv'][ex['argv'].index('--assignment')+1]=='G5-FOUNDATIONS-A'
 assert any(row['pid']==ex['pid'] and row['evidence']==r and row['returncode']==0 for row in at['collaboration_helpers'])
bs=read(B/'checkpoint-summary.json','9ca548568deaf14cc6b865e8f677c66d8d177dd4d0d0f83cdbf5156b30af14ee')
bt=read(B/'checkpoint-terminal.json','24b193755c7bb98f227c9acc7335e40a72cb880732806c29f8654fccdcd597e5')
assert bs['task_revision']==bt['task_revision']==1205 and bs['task_before_sha256']==bs['task_after_sha256']==bt['task_sha256']==task_hash and bs['task_unchanged'] and bt['task_unchanged']
assert bt['outer_execution']==dict(tool='exec_command/write_stdin',session=36699,initial_chunk='dccaa1',terminal_chunk='2d85c0',exit_code=0)
expected=[bs['admission'],bs['start_digest'],bs['shared_interface_digest'],bs['pending']]
for i,r in enumerate(bs['executions']):
 ex=read(ROOT/r['path']);assert ex['returncode']==0 and ex['child_reaped']
 assert not (ROOT/ex['stderr']['path']).read_bytes()
 assert json.loads((ROOT/ex['stdout']['path']).read_bytes())==expected[i]
 assert any(row['pid']==ex['pid'] and row['returncode']==0 and row['child_reaped'] and row['stdout']==ex['stdout'] for row in bt['children'])
for d in [bs['start_digest'],bs['shared_interface_digest']]:assert d['items']==[] and d['remaining']==0
assert bs['pending']['requests']==[] and bs['pending']['remaining']==0
assert bt['prelaunch_failure_preserved']['exit_code']==1 and bt['prelaunch_failure_preserved']['resolution_exit_code']==0
snapshots={'A':asu['public_snapshot'],'B':bs['admission']['provider_returned_snapshot']}
records={}
packet=read(BASE/'inputs-G5-FOUNDATIONS-round2.json','2aed5697db6b9d2f3060866495c3d9ff02d8b207a3df4a5c3bc58e275aaf23ca',scan=False)
for r in packet['selected_inputs']:add(r)
for slot in ['A','B']:
 aid='G5-FOUNDATIONS-'+slot;a=o['assignments'][aid];c=read(BASE/('contract-'+aid+'-round2.json'))
 assert a['state']=='active' and a['round']==2 and a['function']=='solver' and a['baseline']==o['subtasks']['FOUNDATIONS']['digest']
 assert a['fit']['writes']==c['writes'] and c['criteria']==o['subtasks']['FOUNDATIONS']['baseline']['criteria']
 assert ref(BASE/('contract-'+aid+'-round2.json')) in a['context']
 for r in a['context']:add(r)
 assert (ROOT/snapshots[slot]['path']).read_bytes()==raw and snapshots[slot]['sha256']==task_hash
 ri=read(BASE/('foundations-'+slot+'-round2-read-inspection.json'))
 term=read(BASE/('foundations-'+slot+'-round2-reads-terminal.json'))
 assert term['terminal']['exit_code']==0 and 'session_id' not in term['terminal']
 if slot=='A':
  for key,value in asu['raw_task_before']['selected_fields']['own_assignment'].items():assert a[key]==value
 else:
  for key in ['native_id','baseline','round','role_reads']:assert bs['admission'][key]==a[key]
  assert bs['admission']['assignment']==aid and bs['admission']['scope']==str(W/aid)
 records[slot]=(a,c)
pids=[62617,62618,62625,62629,62635,62683,62650,62651,62657,62658,62660,62690]
ps=subprocess.run(['ps','-p',','.join(map(str,pids)),'-o','pid=,ppid=,stat=,command='],capture_output=True,text=True)
assert ps.returncode==1 and not ps.stdout.strip() and not ps.stderr
assert TASKPATH.read_bytes()==raw
terminals={'A':{'outer_session':26025,'launch_chunk':'1aa6fa','terminal_chunk':'37368c','exit_code':0,'serializer_pid':62683,'serializer_chunk':'6bb58e','serializer_exit':0},'B':{'outer_session':36699,'launch_chunk':'dccaa1','terminal_chunk':'2d85c0','exit_code':0,'serializer_pid':62690,'serializer_chunk':'12eda8','serializer_exit':0}}
inspection=keep('foundations-round2-admission-inspection.json',dict(status='passed_for_substantive_release',task_revision=1205,task_sha256=task_hash,
 A_package=ref(A/'checkpoint-package.json'),B_summary=ref(B/'checkpoint-summary.json'),B_terminal=ref(B/'checkpoint-terminal.json'),
 actual_terminals=terminals,terminal_attribution='Actual separate participant messages report final serializer exits; saved packages correctly leave their own writer terminal external. Driver/child records and public returns were independently read; PID absence supports stopped known helpers but is not the source of exit codes.',
 roster_observation='Direct scoped collaboration.list_agents separately observed both original Foundations A/B running after checkpoint completion. Earlier partial-name prefix returned no matches and supplied no terminal inference.',
 source_inspection='Complete two checkpoint drivers, both summaries, A outer execution/package, B terminal, every public return and seven collaboration/admission child outcomes read. A reopening selected fields compared exactly; full producer snapshots treated as opaque bytes. B prelaunch local static assertion failure and unchanged correct driver retained.',
 caller_corrections=[ref(BASE/'foundations-round2-external-reference-correction.json'),ref(BASE/'foundations-round2-historical-reference-correction.json')],manager_digest=ref(BASE/'foundations-round2-manager-start-digest.json'),committed_grant_check=ref(BASE/'foundations-round2-committed-grant-exclusion.json'),
 references=list(refs.values()),exact_reference_count=len(refs),exact_reference_bytes=sum((ROOT/r['path']).stat().st_size for r in refs.values()),mismatches=[],
 known_checkpoint_pids=pids,manager_ps=dict(returncode=ps.returncode,stdout=ps.stdout,stderr=ps.stderr),
 limits='Admission/read/checkpoint/reference gates only. No candidate argument, prior partial body, diagnostic, export or page was opened. Retained read attribution and before-use scientific/source/interface duties remain; no new proof, formal acceptance, runtime qualification or draft delivery is inferred. Both actual grants exclude all234 accepted operative references and all154 common inputs.'))
for slot,(a,c) in records.items():
 aid=a['assignment_id']
 release=keep('foundations-'+slot+'-round2-NEW-release.json',dict(kind='new_substantive_release',at=datetime.datetime.now(datetime.timezone.utc).isoformat(),assignment_id=aid,native_id=a['native_id'],task_revision=1205,task_sha256=task_hash,baseline=c['baseline'],contract=ref(BASE/('contract-'+aid+'-round2.json')),common_packet=ref(BASE/'inputs-G5-FOUNDATIONS-round2.json'),read_acknowledgement=ref(W/aid/'round2/read-acknowledgement.json'),read_commit=ref(BASE/('native-reader-stage-foundations-'+slot+'-r2-reads-execution.json')),current_snapshot=snapshots[slot],manager_admission=inspection,criteria=c['criteria'],writes=c['writes'],
 instructions='Begin the complete independent Foundations candidate now within the exact unchanged contract/common packet and own namespace. Read every deferred applicable scientific source, qualification, obligation, library and producer interface before use. Make actual bounded attempts at all well-specified mathematics in dependency order, preserve precise unresolved duties and full native source content. Use genuine current qualified confined native routes for new candidate operations; retain actual failures, resources and terminals. Do not repeat unchanged qualifications, pilot proof evidence or the long whole-Research reader merely for owner advancement. New candidate compilation/replay is not accepted theorem credit; genuine independently owned target and final integrated scientific/nonvacuity/formal acceptance remain later. Complete remaining before-candidate/final collaboration checkpoints, real native research draft/all-page review/current freshness and immutable complete handoff, then stop all owned processes and writes. Keep current candidate arguments, diagnostics, exports and pages sealed until the complete current canonical set; report operational milestones and paths/hashes only. No sibling material, broad recall, shared/canonical mutation, nested agent, Git mutation or external distribution.',
 scope='All63 selected claims,41 home-owner claims,21 individual open owner obligations and all3 original criteria; all33 requirements/34 units/nine papers retained. Counts are navigation only. No invented source laws or blanket deferral.',
 provenance='Same originating solver with exact own partial history and current inputs. Preserve earlier actual missing-object failures and disclosed early manager compiler-warning exposure; no pristine-context claim. Fresh admission is distinct from raw integrity observations, and retained scope is provenance, not a current lease.'))
 print(json.dumps(dict(slot=slot,release=release,inspection=inspection)),flush=True)
