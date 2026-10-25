"""Bounded final evidence inspection; no native validation or canonical mutation."""
from team import *
import datetime

W = BASE.parent / 'work/G5-RUNTIME/dependency-runtime-v5'
def read(p): return json.loads(pathlib.Path(p).read_bytes())
def keep(name, value):
    p = BASE / name
    with p.open('x') as f: json.dump(value, f, indent=2); f.write('\n')
    return ref(p)

s = state()
assert s['revision'] == 1063 and s['orchestration']['writer'] == '/root/migration_manager_g5'
assert s['orchestration']['generation'] == 5 and s['orchestration']['stage'] == 'active'
assert ref(TASKDIR/'task.json')['sha256'] == '72a58ebfe67b894dec1e55a55764f45c065a62771b3ec5c2f89ca6374896d3e8'
r = read(W/'result.json'); terminal = read(W/'final-terminal-preservation-receipt.json')
assert ref(W/'result.json')['sha256'] == '6dca4e21d38702b608929e89fcc9a25adb3ca27cac2308173ba46b266322bb49'
assert ref(W/'final-terminal-preservation-receipt.json')['sha256'] == 'ea496fe1e5c79aaf297861bcc6b578e7f141df5e4c5e5842767815b2ca2fa5b9'
assert [x['criterion'] for x in r['criteria']] == s['orchestration']['subtasks']['RUNTIME']['baseline']['criteria']
assert all(x['status'] == 'satisfied_at_runtime_owner_boundary' for x in r['criteria'])
assert r['original_runtime_criteria_complete'] and not r['known_helper_pids_remaining']
refs = {}
def collect(v):
    if isinstance(v, dict):
        if isinstance(v.get('path'), str) and isinstance(v.get('sha256'), str):
            k = (v['path'], v['sha256']); refs[k] = v
        else:
            for x in v.values(): collect(x)
    elif isinstance(v, list):
        for x in v: collect(x)
for n in ['result.json','final-terminal-preservation-receipt.json','result-leaf.json','runtime-owner-handoff.json','installed-change-manifest.json','learning-proposals.json','final-runtime-applicability.json']:
    collect(read(W/n))
idx = read(W/'stage-index.json'); rows=[]
for shard in idx['shards']:
    collect(shard); rows.extend(read(ROOT/shard['path']))
assert len(rows) == idx['files'] == 174 and sum(x['bytes'] for x in rows) == idx['bytes'] == 56328296
collect(rows)
total=0
for (path, digest), item in refs.items():
    p=ROOT/path; b=p.read_bytes()
    assert hashlib.sha256(b).hexdigest() == digest, path
    if 'bytes' in item: assert len(b) == item['bytes'], path
    total += len(b)
assert (W/'current-admission-task1063.json').read_bytes() == (TASKDIR/'task.json').read_bytes()
adopt=read(W/'apply-attempt5/observation.json'); comp=read(W/'compatibility/observation.json')
assert adopt['passed'] and adopt['actual_exit']==0 and adopt['wait_joined'] and not adopt['final_process_group'] and not adopt['cleanup_errors']
assert adopt['coherent_publisher_commit'] and adopt['inputs_and_current_authority_preserved']
assert comp['passed_expected_operation'] and comp['exit_code']==0 and comp['wait_joined'] and comp['input_hashes_preserved']
assert not comp['remaining_after_cleanup'] and not comp['cleanup_and_integrity_errors']
for n in ['apply-attempt5-outer-terminal.json','compatibility-outer-terminal.json']:
    v=read(W/n); last=v['actual_tool_returns'][-1]
    assert last['exit_code']==0 and 'session_id' not in last
for key in ['actual_sealer_tool_returns','actual_final_applicability_tool_returns']:
    last=terminal[key][-1]; assert last['exit_code']==0 and 'session_id' not in last
assert all(x['actual_exit']==0 and x['joined'] for x in terminal['checkpoint_terminals'])
for name in ['before-result-revision-checkpoint.json','before-final-handoff-checkpoint.json','final-pending-checkpoint.json']:
    v=read(W/name); assert v['returncode']==0 and v['terminal_observed'] and v['communicate_joined']
    payload=json.loads(v['stdout']); assert payload['remaining']==0
    assert not payload.get('items',[]) and not payload.get('requests',[])
pids=terminal['actual_final_process_read']['known_prior_pids']+[9855]
ps=subprocess.run(['/bin/ps','-p',','.join(map(str,pids)),'-o','pid=,ppid=,command='],capture_output=True,text=True)
assert ps.returncode==1 and not ps.stdout.strip() and not ps.stderr
native=keep('runtime-dependency-round6-final-native-observation.json', {
    'kind':'manager_observed_actual_runtime_native_completion','observed_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'receipt':{'tool':'collaboration.list_agents','result':{'agents':[{'agent_name':'/root/migration_manager_g5/runtime_revalidation','agent_status':'completed'}]}},
    'actual_native_completed':True,'selected_actual_roster_observation':'Current direct collaboration.list_agents returned runtime_revalidation completed, including its exact final result and final receipt identities.',
    'owner_final_writer_observation':{'pid':9855,'actual_tool_chunk':'b32edf','exit_code':0,'attribution':'Actual owner final message independently exposed by completed native roster; not inferred from PID absence or the receipt writing itself.'},
    'result':ref(W/'result.json'),'final_receipt':ref(W/'final-terminal-preservation-receipt.json'),
    'known_pid_absence':{'argv':ps.args,'returncode':ps.returncode,'stdout':ps.stdout,'stderr':ps.stderr},
    'no_owner_wake_or_session_consumption':True})
inspection=keep('runtime-dependency-round6-final-manager-inspection.json',{
    'status':'passed_original_runtime_three_criteria','task_revision':1063,'baseline':s['orchestration']['subtasks']['RUNTIME']['digest'],'round':6,
    'result':ref(W/'result.json'),'leaf':ref(W/'result-leaf.json'),'native_terminal':native,'final_receipt':ref(W/'final-terminal-preservation-receipt.json'),
    'criteria':r['criteria'],'stage_index':ref(W/'stage-index.json'),'stage_files':len(rows),'stage_bytes':idx['bytes'],
    'unique_reference_checks':len(refs),'bytes_hashed':total,'mismatches':[],
    'adoption_inspection':ref(BASE/'runtime-dependency-round6-installed-adoption-inspection.json'),
    'compatibility_inspection':ref(BASE/'runtime-dependency-round6-compatibility-inspection.json'),
    'installed_changes':r['installed_changes'],'current_applicability':r['current_applicability'],
    'retained_admission':ref(W/'current-admission-task1063.json'),
    'historical_task_binding':'Result and final receipt observed exact Task1063 before reconciliation. Its retained capture is byte-identical; later ordinary manager events change current authority without changing historical producer provenance.',
    'validation_scope':'Exact bounded handoff, selected current references, stage inventory, actual terminal sets, current criteria and known PID absence. Publisher full inventory and compatibility selected-library hashing remain attributable genuine owner observations, not repeated manager validators.',
    'learning_disposition':'Three evidence-backed child proposals retained in the result for the manager completion checkpoint; no memory publication in this inspection.',
    'remaining':'Original007 native boundary/import qualification, original011 PDF/delivery and affected scientific/current-evidence owners remain mandatory; Foundations stays stopped/sealed. Full33 requirements/34units/ninepapers incomplete.'})
print(json.dumps({'inspection':inspection,'native':native,'references':len(refs),'bytes':total,'criteria':3,'canonical_writes':0}),flush=True)
