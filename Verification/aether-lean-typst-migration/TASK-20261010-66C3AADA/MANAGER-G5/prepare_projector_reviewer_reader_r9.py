"""Conditional same-native mapped reviewer preparation; no Task mutation or wake."""
from team import *
import datetime
import sqlite3
import tomllib

letter=sys.argv[1];assert letter in ('A','B')
aid='G5-PROJECTOR-R'+letter;sid='PROJECTOR';s=state();task_before=ref(TASKDIR/'task.json');o=s['orchestration'];st=o['subtasks'][sid];a=o['assignments'][aid]
assert o['writer']=='/root/migration_manager_g5' and o['stage']=='active' and o['generation']==5
assert st['round']==9 and st['baseline']['category']=='extra-complex'
assert len(st['baseline']['slots'])==6 and len(st['baseline']['criteria'])==3
assert a['state']=='completed' and a['slot']=='REVIEWER-'+letter
assert a['native_id']=='/root/migration_manager_g5/projector_r'+letter.lower()
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'))
import orchestration_state as owner
assert set(owner.candidate_set(o,sid,s,ROOT,TASKDIR))=={'G5-CANDIDATE-PROJECTOR-A-R9','G5-CANDIDATE-PROJECTOR-B-R9'}

def keep(name,value):
 p=BASE/name
 with p.open('x') as f:json.dump(value,f,indent=2);f.write('\n')
 return ref(p)
def completed(value):return value=='completed' or isinstance(value,dict) and set(value)=={'completed'}

prefix='projector-R'+letter+'-reader-round9-'
roster_ref=ref(BASE/(prefix+'native-roster.json'));roster=json.loads((ROOT/roster_ref['path']).read_bytes())
assert roster['receipt']['tool']=='collaboration.list_agents'
entries=roster['receipt']['result']['agents']
age=(datetime.datetime.now(datetime.timezone.utc)-datetime.datetime.fromisoformat(roster['observed_at'])).total_seconds()
assert 0<=age<=180
assert len({x['agent_name'] for x in entries})==len(entries)
assert {'/root','/root/migration_manager_g5'} <= {x['agent_name'] for x in entries if not completed(x['agent_status'])}
active=sum(not completed(x['agent_status']) for x in entries)
assert roster['total_slots']==4 and roster['available_slots']==4-active>0
retained=[]
for check_id in ['G5-PROJECTOR-A','G5-PROJECTOR-B',aid]:
 assignment=o['assignments'][check_id];assert assignment['state']=='completed' and assignment['observations']
 receipt=assignment['observations'][-1]['receipt'];assert receipt['tool']=='collaboration.list_agents'
 rows=[x for x in receipt['result']['agents'] if x['agent_name']==assignment['native_id']]
 assert len(rows)==1 and completed(rows[0]['agent_status'])
 present=[x for x in entries if x['agent_name']==assignment['native_id']]
 assert not present or len(present)==1 and completed(present[0]['agent_status'])
 retained.append(dict(assignment_id=check_id,native_id=assignment['native_id'],receipt=copy.deepcopy(receipt)))
retained_ref=keep(prefix+'retained-actual-terminal-receipts.json',retained)

database=pathlib.Path('/Users/alex.omegapy/.codex/state_5.sqlite')
con=sqlite3.connect(database.as_uri()+'?mode=ro',uri=True);con.row_factory=sqlite3.Row
rows=[]
for thread_id in ['01a12668-55c4-7ab3-a040-31cc870dd8b3','01a12735-fd3b-72c0-9878-0ae247bda68b']:
 rows.append(dict(con.execute('SELECT id,source,model,reasoning_effort FROM threads WHERE id=?',(thread_id,)).fetchone()))
found=con.execute("SELECT id,source,model,reasoning_effort FROM threads WHERE json_valid(source) AND json_extract(source,'$.subagent.thread_spawn.agent_path')=?",(a['native_id'],)).fetchall()
assert len(found)==1;rows.append(dict(found[0]));con.close()
assert all(x['model']=='gpt-6-astra' and x['reasoning_effort']=='xhigh' for x in rows)
native=json.loads(rows[-1]['source'])['subagent']['thread_spawn']
assert native['parent_thread_id']==rows[1]['id'] and native['agent_path']==a['native_id'] and native['depth']==2
cfg=pathlib.Path('/Users/alex.omegapy/.codex/config.toml');raw=cfg.read_bytes();settings=tomllib.loads(raw.decode());agents=settings.get('agents',{})
assert agents.get('default_subagent_model') is None and agents.get('default_subagent_reasoning_effort') is None
assert not any(isinstance(v,dict) and v.get('config_file') for v in agents.values()) and not (ROOT/'.codex/config.toml').exists()
settings_ref=keep(prefix+'native-settings.json',dict(at=datetime.datetime.now(datetime.timezone.utc).isoformat(),rows=rows,
 effective_model='gpt-6-astra',effective_effort='xhigh',native_equality=True,config_sha256=hashlib.sha256(raw).hexdigest(),
 global_default=dict(model=settings.get('model'),effort=settings.get('model_reasoning_effort')),agent_overrides={},project_override=False,
 current_operational_state='Same original reviewer and both solver stops independently match canonical actual observations. Detailed roster/terminal receipts remain in manager runtime evidence only; not worker context.',
 method='Exact registered native identity/settings metadata only. Same reviewer continuation without overrides; no candidate body or rollout recovered.',
 boundary='Current roster omission is not a terminal observation. Each retained genuine completed receipt is copied exactly from the same assignment latest canonical observation.'))
run=subprocess.run([PYTHON,'-B','.agents/skills/manage-subagent-roles/scripts/role_catalog.py','--repo-root',str(ROOT),'list','--format','json'],capture_output=True,text=True)
assert run.returncode==0 and not run.stderr
catalog=json.loads(run.stdout);assert catalog['index_status']=='current' and not catalog['invalid_roles']
catalog_ref=keep(prefix+'catalog.json',catalog);chosen=next(x for x in catalog['valid_roles'] if x['name']==a['role']['name'])
role=copy.deepcopy(a['role']);role['catalog']=catalog_ref
for pk,hk,fk in [('agents_path','agents_sha256','agents_file'),('role_path','role_sha256','role_file')]:
 assert chosen['valid'] and role[pk]==chosen[fk] and ref(role[pk])['sha256']==role[hk]==chosen[hk]
packet_ref=next(x for x in st['baseline']['inputs'] if x['path'].endswith('inputs-G5-PROJECTOR-round9.json'))
assert packet_ref['sha256']=='1a3ef1cb56f9f974945adfc0b7242c2c4206902f644abadd3ac558fa5b733132'
assert ref(packet_ref['path'])==packet_ref
packet=json.loads((ROOT/packet_ref['path']).read_bytes())
for rr in packet['selected_inputs']:assert ref(rr['path'])==rr
candidate=artifact_ref('G5-PROJECTOR-'+letter+'-R9-CANDIDATE');prior=artifact_ref(aid+'-R8-REVIEW')
assert ref(candidate['path'])==candidate and ref(prior['path'])==prior
instruction_path=BASE/'projector-reviewer-reader-round9-conditional-instructions.md'
instructions=instruction_path.read_text();instruction_ref=ref(instruction_path)
assert instruction_ref['sha256']=='3638eff8c06a9310888af86414a89d5ec427593644b63de6b130f7b1dcf0b9be'
policy=json.loads((ROOT/artifact_ref('G5-POLICY-PROJECTOR')['path']).read_bytes())
work=str((TASKDIR/'artifacts/orchestration/work'/aid).relative_to(ROOT))
assert a['fit']['writes']==[work] and policy['participants'][aid]['namespace']==work+'/collaboration'
prior_name='contract-'+aid+('-four-module-round8.json' if letter=='A' else '-integrated-four-module-round8.json')
prior_contract=next(r for r in a['context'] if r['path']==str((BASE/prior_name).relative_to(ROOT)))
assert ref(prior_contract['path'])==prior_contract
contract=json.loads((ROOT/prior_contract['path']).read_bytes())
contract.update(role=role,baseline=baseline_ref(sid),inputs=st['baseline']['inputs'],additional_context=[settings_ref,candidate,prior,instruction_ref],round=9,
 perspective='Same original mapped reviewer assesses the entire exact assigned current proposal and all three original criteria. Preserve prior exposure and genuine current first assessment; later integrated-source review is a separate assignment continuation.',
 stop='Return the exact current mapped review and required draft or concrete mandatory defect, with all owned processes and writes stopped; no integrated-source approval is implied by this proposal review.',
 objective=st['baseline']['objective'],criteria=st['baseline']['criteria'],protected=st['baseline']['protected'],writes=[work],
 deliverable='Immutable review-round9.json for the exact assigned complete current proposal, all three original criteria, substantive immutable first assessment, genuine current evidence audit and current context-sufficient research_draft with honest retained-native applicability; later integrated acceptance remains explicit.',
 instructions=instructions+'\nExact current mapping: G5-CANDIDATE-PROJECTOR-'+letter+'-R9, from G5-PROJECTOR-'+letter+'. Selected canonical artifact '+json.dumps(candidate)+'. Only own prior mapped review '+json.dumps(prior)+'. Preserve prior exposure and failure attribution, including any bounded disclosure in the assigned current proposal. This material handoff does not expose the other current proposal, current verdict or senior synthesis.\n',
 admission='Required reads only first: complete role, current contract/common packet, assigned current proposal and own prior mapped review. Read only explicit needed own assignment fields, excluding embedded receipt histories and peer runtime evidence. Save exact truthful reading provenance under own round9 and wait for committed reads, current public admission/checkpoints and NEW substantive release. No pre-release native work or candidate revision.',
 scope='Same original mapped reviewer and fixed own namespace. No current peer candidate/verdict access before immutable first assessment. Current Foundations remains sealed. No protected source/tool/runtime/profile/cap changes, canonical Task/Plan/knowledge/Git mutation, nested agent or external distribution.')
contract_ref=keep('contract-'+aid+'-reader-round9.json',contract)
context=[baseline_ref(sid),*st['baseline']['inputs'],settings_ref,candidate,prior,instruction_ref,contract_ref]
for rr in context:assert ref(rr['path'])==rr
fit=copy.deepcopy(a['fit']);fit.update(deliverable=contract['deliverable'],
 rationale='Same distinct original mapped mathematical-physics reviewer; current full assigned-proposal assessment with own first assessment and actual affected current public evidence and exact retained-native applicability. No automatic current pass or initial independence claim from retained history.',
 stop='Exact assigned current complete review/draft and terminal handoff or a concrete mandatory defect; all owned processes and writes stopped. Optional cleanup does not extend work.')
prepared=keep(prefix+'handoff-prepared.json',dict(assignment_id=aid,role=role,fit=fit,
 runtime=dict(tools=['spawn_agent','list_agents','send_message','followup_task','interrupt_agent'],depth=3,available_slots=roster['available_slots'],evidence=[settings_ref,roster_ref,retained_ref,catalog_ref]),
 context=context,prior_contract=prior_contract,reason='Genuine current complete canonical R9 candidate set and both solver stops now permit the same mapped reviewer continuation. Queue exact message without wake, commit assignment.inputs, then follow up for required reads only. Fresh complete paired-role reading remains a manager pre-event duty.'))
assert ref(TASKDIR/'task.json')==task_before and state()==s
print(json.dumps(dict(contract=contract_ref,prepared=prepared,settings=settings_ref,native=a['native_id'],context_sha256s=list(dict.fromkeys(rr['sha256'] for rr in context)),task_revision=s['revision'])),flush=True)
