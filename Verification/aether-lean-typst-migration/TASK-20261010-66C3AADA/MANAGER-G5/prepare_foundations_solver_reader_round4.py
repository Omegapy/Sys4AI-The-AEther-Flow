"""Conditional same-solver material preparation. No canonical mutation or wake."""
from team import *
import argparse
import datetime
import sqlite3
import tomllib

p = argparse.ArgumentParser()
p.add_argument('slot', choices=['A','B'])
p.add_argument('--roster', required=True)
p.add_argument('--role-read', required=True)
args = p.parse_args()
slot = args.slot; aid = 'G5-FOUNDATIONS-' + slot
s = state(); o = s['orchestration']; a = o['assignments'][aid]
assert s['status'] == 'open' and o['stage'] == 'active' and o['writer'] == '/root/migration_manager_g5' and o['generation'] == 5
assert a['state'] == 'completed' and a['round'] == 3 and a['slot'] == slot and a['function'] == 'solver'
assert a['native_id'] == '/root/migration_manager_g5/foundations_' + slot.lower()
sys.path.insert(0, str(ROOT / '.agents/skills/agent-task/scripts'))
import orchestration_state as owner
st = owner.current_subtask(o,'FOUNDATIONS',s,ROOT,TASKDIR); bl = st['baseline']
assert st['round'] == 4 and bl['category'] == 'extra-complex' and len(bl['criteria']) == 3
assert {r['slot'] for r in bl['slots']} == {'A','B','RA','RB','SEN','IMPL'}
assert owner.verified_current(o,'CORPUS-INVENTORY',s,ROOT,TASKDIR)['result_id'] == 'G5-RESULT-CORPUS-R5'
assert owner.verified_current(o,'FOUNDATIONS-TARGETS',s,ROOT,TASKDIR)['result_id'] == 'G5-RESULT-FOUNDATIONS-TARGETS-R2'
plan = json.loads((ROOT/'Implementation_Plans/Plan_aether-flow-full-lean-4-and-typst-migration_2026-10-10_626FC890/plan.json').read_bytes())
units = {r['task_id']:r for r in plan['tasks']}
assert units['TASK-014']['status'] == 'completed' and units['TASK-015']['status'] == 'in_progress'

def keep(name, value):
    path = BASE/name
    with path.open('x') as f:
        json.dump(value,f,indent=2); f.write('\n')
    return ref(path)

def completed(value):
    return value == 'completed' or isinstance(value,dict) and set(value) == {'completed'}

roster_ref = ref(args.roster); roster = json.loads((ROOT/roster_ref['path']).read_bytes())
assert roster['receipt']['tool'] == 'collaboration.list_agents'
entries = roster['receipt']['result']['agents']
assert len({r['agent_name'] for r in entries}) == len(entries)
for actor in ('/root', o['writer']):
    matching = [r for r in entries if r['agent_name'] == actor]
    assert len(matching) == 1 and matching[0]['agent_status'] == 'running', actor
active = sum(not completed(r['agent_status']) for r in entries)
assert active < 4
own_present = [r for r in entries if r['agent_name'] == a['native_id']]
assert len(own_present) <= 1 and all(completed(r['agent_status']) for r in own_present)
retained = a['observations'][-1]
assert retained['receipt']['tool'] == 'collaboration.list_agents'
assert completed(next(r['agent_status'] for r in retained['receipt']['result']['agents'] if r['agent_name'] == a['native_id']))
own_work = str((TASKDIR/'artifacts/orchestration/work'/aid).relative_to(ROOT))
prior_refs = retained['changes']
assert len(prior_refs) == 1
prior = prior_refs[0]
assert prior['path'].startswith(own_work+'/round3/') and prior['path'].endswith('candidate.json')
current_prior = o['candidates']['G5-CANDIDATE-FOUNDATIONS-'+slot+'-R3']
assert current_prior['assignment_id']==aid and current_prior['round']==3
canonical_prior = artifact_ref(current_prior['artifact_id'])
assert canonical_prior['sha256']==prior['sha256'] and (ROOT/canonical_prior['path']).read_bytes()==(ROOT/prior['path']).read_bytes()
assert ref(prior['path']) == prior
# Hash-only opaque binding: do not deserialize or display either partial candidate.

run = subprocess.run([PYTHON,'-B','.agents/skills/manage-subagent-roles/scripts/role_catalog.py','--repo-root',str(ROOT),'list','--format','json'],capture_output=True,text=True)
assert run.returncode == 0 and not run.stderr
catalog = json.loads(run.stdout)
assert catalog['index_status'] == 'current' and not catalog['invalid_roles']
entry = next(r for r in catalog['valid_roles'] if r['name'] == a['role']['name'])
assert entry['valid']
role = copy.deepcopy(a['role'])
for pk,hk,ek in [('agents_path','agents_sha256','agents_file'),('role_path','role_sha256','role_file')]:
    assert role[pk] == entry[ek] and ref(role[pk])['sha256'] == role[hk] == entry[hk]
pair_ref = ref(args.role_read); pair = json.loads((ROOT/pair_ref['path']).read_bytes())
assert pair['assignment'] == aid and pair['full_pair_read'] is True and pair['actual_tool_chunks']
assert pair['agents'] == ref(role['agents_path']) and pair['role'] == ref(role['role_path'])
role['catalog'] = keep('foundations-'+slot+'-reader-round4-current-catalog.json',catalog)

config = pathlib.Path('/Users/alex.omegapy/.codex/config.toml'); raw = config.read_bytes(); cf = tomllib.loads(raw.decode())
agents = cf.get('agents',{})
assert agents.get('default_subagent_model') is None and agents.get('default_subagent_reasoning_effort') is None
assert not any(isinstance(v,dict) and v.get('config_file') for v in agents.values()) and not (ROOT/'.codex/config.toml').exists()
db = pathlib.Path('/Users/alex.omegapy/.codex/state_5.sqlite')
conn = sqlite3.connect(db.as_uri()+'?mode=ro',uri=True)
root_id='01a12668-55c4-7ab3-a040-31cc870dd8b3'; manager_id='01a12735-fd3b-72c0-9878-0ae247bda68b'
rows=conn.execute("SELECT id,source,model,reasoning_effort FROM threads WHERE id IN (?,?) OR CASE WHEN json_valid(source) THEN json_extract(source,'$.subagent.thread_spawn.agent_path') END = ?",(root_id,manager_id,a['native_id'])).fetchall();conn.close()
rows=[dict(zip(('id','source','model','reasoning_effort'),r)) for r in rows]
assert len(rows)==3 and len({r['id'] for r in rows})==3 and all(r['model']=='gpt-6-astra' and r['reasoning_effort']=='xhigh' for r in rows)
manager=next(r for r in rows if r['id']==manager_id);worker=next(r for r in rows if r['id'] not in (root_id,manager_id))
ms=json.loads(manager['source'])['subagent']['thread_spawn'];ws=json.loads(worker['source'])['subagent']['thread_spawn']
assert ms['parent_thread_id']==root_id and ms['agent_path']==o['writer']
assert ws['parent_thread_id']==manager_id and ws['agent_path']==a['native_id']
manager_settings = keep('foundations-'+slot+'-reader-round4-current-native-settings.json',{
    'observed_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'task_revision':s['revision'],'same_native_id':a['native_id'],
    'current_native_rows':rows,'current_model':'gpt-6-astra','current_effort':'xhigh','canonical_settings':o['settings'],
    'config_sha256':hashlib.sha256(raw).hexdigest(),'global_default_model':cf.get('model'),'global_default_effort':cf.get('model_reasoning_effort'),'overrides':False,
    'capacity':{'total':4,'observed_active':active,'available':4-active},
    'scope':'Manager-only actual current root/manager/own registry identity and inherited setting equality. Global defaults and old turns are separate. The worker receives the separate minimal projection; full roster/retained receipts are not worker context.'})
settings = keep('foundations-'+slot+'-reader-round4-worker-settings.json', {
    'observed_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'assignment':aid,'native_id':a['native_id'],'native_thread_id':worker['id'],
    'parent_native_id':o['writer'],'parent_thread_id':manager_id,'root_thread_id':root_id,
    'model':worker['model'],'reasoning_effort':worker['reasoning_effort'],
    'actual_root_manager_worker_equality':True,'same_native_continuation':True,'overrides':False,
    'global_default_effort_separate':cf.get('model_reasoning_effort'),
    'scope':'Minimal current identity/effective setting projection only. No roster, private candidate or peer receipt content.'})
retained_ref = keep('foundations-'+slot+'-reader-round4-retained-stop-reconciliation.json',{'assignment_id':aid,'native_id':a['native_id'],'exact_canonical_observation':retained,'current_roster':roster_ref,'limit':'Manager-only operational reconciliation; current omission is not a new terminal. Prior candidate contents were not parsed by preparation. Do not supply peer receipt bodies as solver scientific input.'})
instructions_path=BASE/'foundations-instructions-reader-round4.md'
assert ref(instructions_path)['sha256']=='8659836af1b3b747fcb0933b34e71422ecb70181cd1fd71a45ea31b60bc81af0'
prior_contract_path=str((BASE/('contract-'+aid+'-round3.json')).relative_to(ROOT))
recorded_contracts=[r for r in a['context'] if r['path']==prior_contract_path]
assert len(recorded_contracts)==1
prior_contract=recorded_contracts[0]
assert ref(prior_contract_path)==prior_contract
contract=json.loads((ROOT/prior_contract['path']).read_bytes())
assert contract['criteria']==bl['criteria'] and contract['objective']==bl['objective']
contract.update(role=role,baseline=baseline_ref('FOUNDATIONS'),inputs=bl['inputs'],round=4,additional_context=[prior,settings],
    reads=bl['reads'],writes=[own_work],protected=bl['protected'],criteria=bl['criteria'],instructions=instructions_path.read_text(),native_settings=settings,
    admission='Required reads only after exact stopped-owner material message and committed assignment.inputs. Retain the same native actor and own prior candidate history; acknowledge fresh full, retained exact, integrity-only and before-use reads honestly. Committed current reads, fresh genuine public producer admission/start/interface checkpoints and NEW release precede mathematical revision or any native job.',
    scope='Full original Foundations workload in own fixed candidate namespace only. Same immutable common packet as peer, including explicitly released historical accepted R3 selection, plus only own exact prior candidate and own administrative settings. No current or otherwise unreleased peer candidate/diagnostic/export/page or verdict reads, broad memory/history recovery, canonical source/map/Task/Plan/profile/framework/knowledge/Git/external write, new source law or nested delegation.')
assert a['fit']['writes']==[own_work]
cp=keep('contract-'+aid+'-reader-round4.json',contract)
fit=copy.deepcopy(a['fit']);fit.update(reads=bl['reads'],writes=[own_work],objective=bl['objective'],rationale='Same originating full-scope solver and valid fully read role; current identical common packet plus only own prior candidate history. Preserved missing-object and output-ceiling failures are engineering history, not a mathematical obstruction; both original representative COMPLETE exports are complete while all remaining individual scientific/current-reader duties remain. Actual current proof attempts and source-preserving native content remain required.')
context=[baseline_ref('FOUNDATIONS'),*bl['inputs'],prior,settings,cp]
for r in context:assert ref(r['path'])==r
prepared=keep('foundations-'+slot+'-reader-round4-handoff-prepared.json',{'assignment_id':aid,'role':role,'fit':fit,
    'runtime':{'tools':['spawn_agent','list_agents','send_message','followup_task','interrupt_agent'],'depth':3,'available_slots':4-active,'evidence':[manager_settings,roster_ref,pair_ref,retained_ref]},
    'context':context,'reason':'Same stopped originating solver receives actual current material inputs before wake. Complete original scientific scope and seals remain; own prior candidate work is opaque to preparation and peer material is excluded.'})
assert state()==s
print(json.dumps({'contract':cp,'prepared':prepared,'settings':settings,'own_prior_stop':prior,'available_slots':4-active,'canonical_events':0,'native_wakes':0,'partial_bodies_read':False}),flush=True)
