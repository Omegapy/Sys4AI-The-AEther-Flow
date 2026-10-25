"""Opaque preservation and actual operational stop reconciliation only."""
from team import *
import datetime
W=TASKDIR/'artifacts/orchestration/work'; raw=(TASKDIR/'task.json').read_bytes(); s=json.loads(raw)
assert s['revision']==1205 and s['orchestration']['writer']=='/root/migration_manager_g5'
refs={};byte_count=0
def add(r):
 global byte_count
 key=(r['path'],r['sha256'])
 if key in refs:return
 p=ROOT/r['path'];h=hashlib.sha256()
 with p.open('rb') as f:
  while chunk:=f.read(1<<20):h.update(chunk)
 assert h.hexdigest()==r['sha256'],r
 if 'bytes' in r:assert p.stat().st_size==r['bytes']
 refs[key]={'path':r['path'],'sha256':r['sha256']};byte_count+=p.stat().st_size
def walk(v):
 if isinstance(v,dict):
  if isinstance(v.get('path'),str) and isinstance(v.get('sha256'),str):add(v)
  for x in v.values():walk(x)
 elif isinstance(v,list):
  for x in v:walk(x)
def load(p):return json.loads(pathlib.Path(p).read_bytes())
def read(r):add(r);v=load(ROOT/r['path']);walk(v);return v
def rr(p):return ref(p)
ah=read(dict(path=str((W/'G5-FOUNDATIONS-A/round2/graceful-stop/partial-stop-handoff.json').relative_to(ROOT)),sha256='01f97e8b78adde5c352b6cfe2141674c5188a2fa5ec97cfca8a23d33a816946a'))
bh=read(dict(path=str((W/'G5-FOUNDATIONS-B/round2/partial-stop-handoff.json').relative_to(ROOT)),sha256='fe43d5bb00e406cc65095205a73248c4135bc1bac3f6957317c57679c9b66787'))
assert ah['unresolved_known_process_handles']==[] and bh['process_state']['unresolved_handles']==[]
assert ah['native_operations']['total']==17 and ah['native_operations']['all_known_terminal']
al=read(ah['native_operations']['ledger']);bs=read(bh['final_housekeeping']);bt=read(bh['actual_outer_terminals'])
assert al['all_native_known_terminal'] and al['unresolved_actual_tool_sessions']==[]
assert bs['all_known_native_operations_terminal'] and bs['unresolved_native_handles']==[] and bs['task_unchanged']
observations=[]
for row in al['known_native_operations']:
 observations.append((row['run'],row['native_observation']))
 assert row['terminal_chunk'] and type(row['actual_outer_exit_code']) is int
for row in bs['formal_operations']:
 observations.append((row['run'],row['observation']))
 term=next(x for x in bt['operations'] if x['tag']==row['tag']);assert term['terminal_chunk'] and type(term['exit_code']) is int
for row in bs['delivery_operations']:
 assert row['child_reaped']
 term=next(x for x in bt['operations'] if x['tag']==row['tag']);assert term['terminal_chunk'] and type(term['exit_code']) is int
 for run in row['run_observations']:observations.append((run['run'],run['observation']))
assert len(al['known_native_operations'])==17 and len(bs['formal_operations'])==20
for r,expected in observations:
 add(r);run=load(ROOT/r['path'])
 assert all(run[k]==v for k,v in expected.items())
 assert run['terminal_reaped'] and run['descendants_terminal'] and not run['descendant_inventory_unknown'] and not run['remaining_processes']
acp=read(ah['final_checkpoint']['summary']);assert acp['task_before']==acp['task_after']
for r in acp['calls']:
 e=read(r);assert e['returncode']==0 and not e['stderr'];v=json.loads(e['stdout']);assert v['remaining']==0 and v.get('items',v.get('requests'))==[]
for field,expected in [('final_digest_execution',bs['final_digest']),('pending_execution',bs['pending'])]:
 e=read(bs[field]);assert e['exit_code']==0 and e['child_reaped'];assert not (ROOT/e['stderr']['path']).read_bytes()
 assert json.loads((ROOT/e['stdout']['path']).read_bytes())==expected and expected['remaining']==0 and expected.get('items',expected.get('requests'))==[]
for r in ah['preservation']['manifest_refs']+bh['complete_preservation']['inventory_shards']:read(r)
read(ah['preservation']['summary']);read(bh['selected_input_integrity'])
pids=set(al['known_pids']+[ah['final_writer_pid'],bh['serializer_pid'],acp['serializer_pid'],bs['wrapper_pid']])
pids.update(int(x) for x in bs['known_process_observation']['argv'][2].split(','))
ps=subprocess.run(['ps','-p',','.join(map(str,sorted(pids))),'-o','pid=,ppid=,stat=,command='],capture_output=True,text=True)
assert ps.returncode==1 and not ps.stdout.strip() and not ps.stderr
assert (TASKDIR/'task.json').read_bytes()==raw
report=dict(status='passed_for_scoped_stopped_owner_reconciliation',task_revision=1205,task_sha256=hashlib.sha256(raw).hexdigest(),
 authority=ref(BASE/'export-ceiling-2000000000-human-authority.json'),A_handoff=rr(W/'G5-FOUNDATIONS-A/round2/graceful-stop/partial-stop-handoff.json'),B_handoff=rr(W/'G5-FOUNDATIONS-B/round2/partial-stop-handoff.json'),
 inspected_native_rows=len(observations),formal_rows={'A':17,'B':20},reference_count=len(refs),reference_bytes=byte_count,mismatches=[],
 checkpoint_outcomes='All four actual final digest/pending children exited0 and returned empty. Actual A3587→980475 and B93366→bfb28b outer exits0 are separately retained.',
 final_writer_observations={'A':{'pid':67813,'terminal_chunk':'d76e0d','exit_code':0},'B':{'pid':67850,'terminal_chunk':'22c178','exit_code':0}},
 native_status='Direct scoped collaboration.list_agents observed each exact original native completed; original final text reports stopped writes and the actual final writer exit. No omission-based terminal inference.',
 actual_outer_terminal_records=[ah['native_operations']['ledger'],bh['actual_outer_terminals']],
 known_pid_count=len(pids),pid_observation=dict(argv=ps.args,returncode=ps.returncode,stdout=ps.stdout,stderr=ps.stderr),
 source_reading='Administrative handoff fields, actual process/terminal/checkpoint records read. Opaque file inventories/hash preservation checked; candidate sources, scientific arguments, diagnostic strings, export bodies, claim dispositions and rendered pages were not displayed or semantically inspected. B14page draft remains unreviewed/unpromoted.',
 limits='Scoped stop for exact human-authorized decimal2000000000 ceiling. Full goal remains active; no candidate, original015, new profile, new ceiling installation or formal acceptance is complete. Preserve all successes/failures and same native identities for later current material inputs/new releases.')
p=BASE/'foundations-round2-cap-stop-inspection.json'
with p.open('x') as f:json.dump(report,f,indent=2);f.write('\n')
print(json.dumps(dict(inspection=ref(p),native_rows=len(observations),reference_count=len(refs),reference_bytes=byte_count,known_pid_count=len(pids))),flush=True)
