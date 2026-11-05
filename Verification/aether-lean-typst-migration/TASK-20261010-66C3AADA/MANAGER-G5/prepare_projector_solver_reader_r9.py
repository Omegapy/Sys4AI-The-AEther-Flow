"""Prepare one same-origin solver material handoff without waking or mutation."""
from team import *
import datetime
import sqlite3
import tomllib

slot=sys.argv[1];assert slot in ('A','B')
task_before=ref(TASKDIR/'task.json')
aid='G5-PROJECTOR-'+slot;sid='PROJECTOR';s=state();o=s['orchestration'];st=o['subtasks'][sid];a=o['assignments'][aid]
assert o['writer']=='/root/migration_manager_g5' and o['stage']=='active' and o['generation']==5
assert st['round']==9 and a['state']=='completed' and a['native_id']=='/root/migration_manager_g5/projector_'+slot.lower()
assert st['baseline']['category']=='extra-complex' and len(st['baseline']['slots'])==6 and len(st['baseline']['criteria'])==3
def keep(n,v):
 p=BASE/n
 with p.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
 return ref(p)
prefix='projector-'+slot+'-reader-round9-'
roster_ref=ref(BASE/'projector-reader-round9-native-roster.json');roster=json.loads((ROOT/roster_ref['path']).read_bytes())
entries=roster['receipt']['result']['agents'];assert roster['receipt']['tool']=='collaboration.list_agents'
def completed(v):return v=='completed' or isinstance(v,dict) and set(v)=={'completed'}
assert len({x['agent_name'] for x in entries})==len(entries)
assert {'/root','/root/migration_manager_g5'} <= {x['agent_name'] for x in entries if not completed(x['agent_status'])}
active=sum(not completed(x['agent_status']) for x in entries)
assert roster['total_slots']==4 and roster['available_slots']==4-active==2
retained_ref=ref(BASE/'projector-reader-round9-retained-stops.json');retained_owner=json.loads((ROOT/retained_ref['path']).read_bytes())['actors'][aid];retained=retained_owner['native_receipt']
assert retained_owner['canonical_assignment_state']=='completed' and retained_owner['round']==8
assert a['observations'][-1]['receipt']==retained
assert completed(next(x for x in retained['result']['agents'] if x['agent_name']==a['native_id'])['agent_status'])
database=pathlib.Path('/Users/alex.omegapy/.codex/state_5.sqlite')
con=sqlite3.connect(database.as_uri()+'?mode=ro',uri=True);con.row_factory=sqlite3.Row
rows=[]
for native_id in ['01a12668-55c4-7ab3-a040-31cc870dd8b3','01a12735-fd3b-72c0-9878-0ae247bda68b']:
 rows.append(dict(con.execute('SELECT id,source,model,reasoning_effort FROM threads WHERE id=?',(native_id,)).fetchone()))
found=con.execute("SELECT id,source,model,reasoning_effort FROM threads WHERE json_valid(source) AND json_extract(source,'$.subagent.thread_spawn.agent_path')=?",(a['native_id'],)).fetchall()
assert len(found)==1;rows.append(dict(found[0]));con.close()
assert all(x['model']=='gpt-6-astra' and x['reasoning_effort']=='xhigh' for x in rows)
source=json.loads(rows[-1]['source'])['subagent']['thread_spawn']
assert source['parent_thread_id']==rows[1]['id'] and source['agent_path']==a['native_id'] and source['depth']==2
cfg=pathlib.Path('/Users/alex.omegapy/.codex/config.toml');raw=cfg.read_bytes();settings=tomllib.loads(raw.decode());ag=settings.get('agents',{})
assert ag.get('default_subagent_model') is None and ag.get('default_subagent_reasoning_effort') is None
assert not any(isinstance(v,dict) and v.get('config_file') for v in ag.values()) and not (ROOT/'.codex/config.toml').exists()
settings_ref=keep(prefix+'native-settings.json',dict(at=datetime.datetime.now(datetime.timezone.utc).isoformat(),rows=rows,
 effective_model='gpt-6-astra',effective_effort='xhigh',native_equality=True,config_sha256=hashlib.sha256(raw).hexdigest(),
 global_default=dict(model=settings.get('model'),effort=settings.get('model_reasoning_effort')),agent_overrides={},project_override=False,
 current_operational_state='Same original stopped predecessor exactly matches canonical observation; current absence supplies no new stop. Detailed roster/terminal evidence is held only in manager runtime evidence.',
 method='Exact registered native identity/settings metadata only; no rollout/candidate content. Same native followup with no settings override.',
 boundary='Current roster absence does not prove stop. Separately retained actual completed receipt equals this same assignment latest canonical observation. No new initial independence claim.'))
run=subprocess.run([PYTHON,'-B','.agents/skills/manage-subagent-roles/scripts/role_catalog.py','--repo-root',str(ROOT),'list','--format','json'],capture_output=True,text=True)
assert run.returncode==0 and not run.stderr
catalog=json.loads(run.stdout);assert catalog['index_status']=='current' and not catalog['invalid_roles']
catalog_ref=keep(prefix+'catalog.json',catalog);chosen=next(x for x in catalog['valid_roles'] if x['name']==a['role']['name'])
role=copy.deepcopy(a['role']);role['catalog']=catalog_ref
for path_key,hash_key,file_key in [('agents_path','agents_sha256','agents_file'),('role_path','role_sha256','role_file')]:
 assert chosen['valid'] and role[path_key]==chosen[file_key] and ref(role[path_key])['sha256']==role[hash_key]==chosen[hash_key]
packet_ref=next(x for x in st['baseline']['inputs'] if x['path'].endswith('inputs-G5-PROJECTOR-round9.json'))
assert ref(packet_ref['path'])==packet_ref
packet=json.loads((ROOT/packet_ref['path']).read_bytes());assert packet_ref['sha256']=='1a3ef1cb56f9f974945adfc0b7242c2c4206902f644abadd3ac558fa5b733132'
for rr in packet['selected_inputs']:assert ref(rr['path'])==rr
prior=artifact_ref(aid+'-R8-CANDIDATE');assert ref(prior['path'])==prior
work=str((TASKDIR/'artifacts/orchestration/work'/aid).relative_to(ROOT));assert a['fit']['writes']==[work]
old_contract=next(x for x in a['context'] if x['path']==str((BASE/('contract-'+aid+'-four-module-round8.json')).relative_to(ROOT)))
assert ref(old_contract['path'])==old_contract
contract=json.loads((ROOT/old_contract['path']).read_bytes())
contract.update(role=role,baseline=baseline_ref(sid),inputs=st['baseline']['inputs'],additional_context=[settings_ref,prior],round=9,
 objective=st['baseline']['objective'],criteria=st['baseline']['criteria'],protected=st['baseline']['protected'],writes=[work],
 deliverable='Complete candidate-round9.json with preserved own mathematics/source, genuine affected current typed/public evidence and honestly applicable retained native evidence, current context-sufficient draft, all original criteria and later integrated owner gates explicit.',
 instructions=packet['instructions']+'\n\nSame originating solver '+slot+': your own prior proposal is '+prior['path']+' SHA256 '+prior['sha256']+'. Preserve every prior own file. Return only candidate path/hash/status until the complete current set is registered. Do not read the other current proposal, review or senior work. Complete the full original problem and assigned perspective; no split subproblem.\n',
 admission='First perform required reads only, including the complete role/contract/common packet and only own prior proposal. Follow complete communication parent, physics-writing specialization, format adapter, then evidence order before authoring. Save an exact provenance-aware reading acknowledgement under own round9. Read only the explicit needed own assignment fields; do not display embedded native receipt histories or peer runtime evidence. Wait for actual committed reads, current public admission/checkpoints and a NEW substantive release. No native/candidate work before release.',
 scope='Same original solver and fixed own Task work root. Full original three criteria and six-function pipeline retained. Complete current public reader/typed/scientific checks remain genuine; unchanged native observations may be retained only with exact applicability; no tool/profile/runtime/cap/protected source changes. No current Foundations content, peer candidate access, canonical Task/Plan/knowledge/Git mutations, nested agents or external distribution. Same inherited model/effort, no override.')
contract_ref=keep('contract-'+aid+'-reader-round9.json',contract)
context=[baseline_ref(sid),*st['baseline']['inputs'],settings_ref,prior,contract_ref]
for rr in context:assert ref(rr['path'])==rr
fit=copy.deepcopy(a['fit']);fit.update(deliverable=contract['deliverable'],stop='Exact complete current own candidate/evidence/draft and terminal handoff, or preserved concrete affected gate. No optional redesign or unchanged qualification campaign.',
 rationale=a['fit']['rationale']+' Same originating identity; freshly valid paired role and exact current metadata retain gpt-6-astra/xhigh. Actual renewed reader/context/typed evidence with exact unchanged native applicability and source preservation are within this mathematical-physics function.')
prepared=keep(prefix+'handoff-prepared.json',dict(assignment_id=aid,role=role,fit=fit,
 runtime=dict(tools=['spawn_agent','list_agents','send_message','followup_task','interrupt_agent'],depth=3,available_slots=roster['available_slots'],evidence=[settings_ref,roster_ref,retained_ref,catalog_ref]),
 context=context,prior_contract=old_contract,reason='Current reader/target and affected public acceptance require genuine same-originator renewal; no automatic native replay. Exact previous stop is retained; queue material packet without wake, commit assignment.inputs, then follow up for reads only.'))
assert ref(TASKDIR/'task.json')==task_before and state()==s
print(json.dumps(dict(contract=contract_ref,prepared=prepared,settings=settings_ref,native=a['native_id'],context_sha256s=list(dict.fromkeys(rr['sha256'] for rr in context)),task_revision=s['revision'])),flush=True)
