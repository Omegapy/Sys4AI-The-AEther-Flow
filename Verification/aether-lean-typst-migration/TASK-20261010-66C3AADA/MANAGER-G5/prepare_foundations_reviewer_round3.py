"""Conditional first mapped-reviewer reservation material; no mutation or wake."""
from team import *
import datetime,sqlite3,tomllib
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'))
import orchestration_state as owner

def main():
 assert len(sys.argv)==3,'Supply mapped A/B and currently assessed role name.'
 letter,role_name=sys.argv[1:];assert letter in ('A','B')
 aid='G5-FOUNDATIONS-R'+letter;sid='FOUNDATIONS';prefix='foundations-R'+letter+'-round3-'
 s=state();o=s['orchestration'];st=owner.current_subtask(o,sid,s,ROOT,TASKDIR)
 assert o['writer']=='/root/migration_manager_g5' and o['stage']=='active' and o['generation']==5
 assert st['round']==3 and st['baseline']['category']=='extra-complex' and len(st['baseline']['slots'])==6 and len(st['baseline']['criteria'])==3
 assert aid not in o['assignments'],'Existing native/assignment must use its supported continuation, never replacement.'
 slot=next(x for x in st['baseline']['slots'] if x['slot']=='R'+letter)
 assert slot['function']=='reviewer' and slot['solver_slot']==letter
 cids=owner.candidate_set(o,sid,s,ROOT,TASKDIR)
 assert set(cids)=={'G5-CANDIDATE-FOUNDATIONS-A-R3','G5-CANDIDATE-FOUNDATIONS-B-R3'}
 def keep(n,v):
  p=BASE/n
  with p.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
  return ref(p)
 def completed(x):return x=='completed' or isinstance(x,dict) and set(x)=={'completed'}
 roster_ref=ref(BASE/(prefix+'native-roster.json'));roster=json.loads((ROOT/roster_ref['path']).read_bytes())
 assert roster['receipt']['tool']=='collaboration.list_agents'
 age=(datetime.datetime.now(datetime.timezone.utc)-datetime.datetime.fromisoformat(roster['observed_at'])).total_seconds();assert 0<=age<=180
 entries=roster['receipt']['result']['agents']
 assert len({x['agent_name'] for x in entries})==len(entries)
 for required_actor in ('/root',o['writer']):
  present=[x for x in entries if x['agent_name']==required_actor]
  assert len(present)==1 and present[0]['agent_status']=='running',required_actor
 active=sum(not completed(x['agent_status']) for x in entries)
 assert roster['total_slots']==4 and roster['available_slots']==4-active>0
 retained=[]
 for solver_id in ['G5-FOUNDATIONS-A','G5-FOUNDATIONS-B']:
  a=o['assignments'][solver_id];assert a['state']=='completed' and a['round']==3 and a['baseline']==st['digest']
  receipt=a['observations'][-1]['receipt'];assert receipt['tool']=='collaboration.list_agents'
  matching=[x for x in receipt['result']['agents'] if x['agent_name']==a['native_id']]
  assert len(matching)==1 and completed(matching[0]['agent_status'])
  present=[x for x in entries if x['agent_name']==a['native_id']];assert not present or len(present)==1 and completed(present[0]['agent_status'])
  retained.append(dict(assignment_id=solver_id,native_id=a['native_id'],receipt=copy.deepcopy(receipt)))
 retained_ref=keep(prefix+'manager-retained-terminal-receipts.json',retained)
 database=pathlib.Path('/Users/alex.omegapy/.codex/state_5.sqlite')
 con=sqlite3.connect(database.as_uri()+'?mode=ro',uri=True);con.row_factory=sqlite3.Row
 rows=[dict(con.execute('SELECT id,source,model,reasoning_effort FROM threads WHERE id=?',(tid,)).fetchone()) for tid in ['01a12668-55c4-7ab3-a040-31cc870dd8b3','01a12735-fd3b-72c0-9878-0ae247bda68b']];con.close()
 assert all(x['model']=='gpt-6-astra' and x['reasoning_effort']=='xhigh' for x in rows)
 parent=json.loads(rows[1]['source'])['subagent']['thread_spawn'];assert parent['parent_thread_id']==rows[0]['id'] and parent['agent_path']=='/root/migration_manager_g5'
 config=pathlib.Path('/Users/alex.omegapy/.codex/config.toml');raw=config.read_bytes();cfg=tomllib.loads(raw.decode());agents=cfg.get('agents',{})
 assert agents.get('default_subagent_model') is None and agents.get('default_subagent_reasoning_effort') is None
 assert not any(isinstance(v,dict) and v.get('config_file') for v in agents.values()) and not (ROOT/'.codex/config.toml').exists()
 settings_ref=keep(prefix+'inheritance-settings.json',dict(observed_at=datetime.datetime.now(datetime.timezone.utc).isoformat(),rows=rows,effective_model='gpt-6-astra',effective_effort='xhigh',config_sha256=hashlib.sha256(raw).hexdigest(),agent_overrides={},project_override=False,
  inheritance='Actual native spawn_agent full-history mode inherits current parent model and effort and rejects overrides. Use fork_turns=all with no model/reasoning_effort arguments. This is prelaunch equality/inheritance evidence, not an invented child receipt.',
  context='Manager has kept current Foundations candidate bodies, arguments, diagnostics, exports, pages and private scientific conclusions sealed. Only assigned current canonical candidate is added to this review contract. Full roster/retained peer receipts stay manager-only runtime evidence. Existing historical project context is retained honestly; no pristine blank-context claim.'))
 rr=subprocess.run([PYTHON,'-B','.agents/skills/manage-subagent-roles/scripts/role_catalog.py','--repo-root',str(ROOT),'list','--format','json'],capture_output=True,text=True)
 assert rr.returncode==0 and not rr.stderr
 cat=json.loads(rr.stdout);assert cat['index_status']=='current' and not cat['invalid_roles']
 cat_ref=keep(prefix+'catalog.json',cat);chosen=next(x for x in cat['valid_roles'] if x['name']==role_name);assert chosen['valid']
 read_ref=ref(BASE/(prefix+'role-read-observation.json'));read=json.loads((ROOT/read_ref['path']).read_bytes())
 assert read['role_name']==role_name and read['full_agents_read'] is True and read['full_role_read'] is True and read['function']=='reviewer'
 assert read['agents_sha256']==chosen['agents_sha256'] and read['role_sha256']==chosen['role_sha256'] and read['fit_rationale'] and read['alternatives']
 role=dict(name=role_name,agents_path=chosen['agents_file'],role_path=chosen['role_file'],agents_sha256=chosen['agents_sha256'],role_sha256=chosen['role_sha256'],catalog=cat_ref)
 for p,h in [('agents_path','agents_sha256'),('role_path','role_sha256')]:assert ref(role[p])['sha256']==role[h]
 packet_ref=next(x for x in st['baseline']['inputs'] if x['path'].endswith('inputs-G5-FOUNDATIONS-round3.json'))
 assert packet_ref['sha256']=='872bc3a9e9779ee4242a1dab5128beb9b2cdfc3ec8338ba7fb7cf211fb216dbd'
 packet=json.loads((ROOT/packet_ref['path']).read_bytes())
 for r in packet['selected_inputs']:assert ref(r['path'])==r
 candidate=artifact_ref('G5-FOUNDATIONS-'+letter+'-R3-CANDIDATE');assert ref(candidate['path'])==candidate
 instruction_path=BASE/'foundations-reviewer-instructions-preparation.md';instructions=instruction_path.read_text();instruction_ref=ref(instruction_path)
 policy=json.loads((ROOT/artifact_ref('G5-POLICY-FOUNDATIONS')['path']).read_bytes())
 work=str((TASKDIR/'artifacts/orchestration/work'/aid).relative_to(ROOT));assert policy['participants'][aid]['namespace']==work+'/collaboration'
 bl=st['baseline'];raw_reads=bl['reads']+[str((TASKDIR/'task.json').relative_to(ROOT)),work,str(BASE.relative_to(ROOT))]+[x['path'] for x in [baseline_ref(sid),*bl['inputs'],settings_ref,candidate,instruction_ref]]
 reads=[p for p in dict.fromkeys(raw_reads) if not any(p!=q and p.startswith(q.rstrip('/')+'/') for q in raw_reads)]
 contract=dict(task_id=TASK,execution_id='EXEC-LEAN-TYPST-20261010',generation=5,assignment_id=aid,subtask=sid,slot='R'+letter,function='reviewer',round=3,role=role,baseline=baseline_ref(sid),inputs=bl['inputs'],additional_context=[settings_ref,candidate,instruction_ref],objective=bl['objective'],perspective=slot['perspective'],reads=reads,writes=[work],protected=bl['protected'],criteria=bl['criteria'],
  deliverable='Immutable mapped review leaf for the exact current complete proposal, all three original criteria, substantive immutable first assessment and genuine current native research_draft review with all-page inspection, freshness and actual stopped handoff.',
  stop='Current complete assigned review and actual terminal handoff or an exact mandatory finding. Optional cleanup does not prolong review.',
  required_reads=['SOUL.md','ROLE.md','SPECS.md',role['agents_path'],role['role_path'],'Policies/physics-research.md','Policies/physics-publication.md','.agents/skills/communication/SKILL.md','.agents/skills/communication-physics-writing/SKILL.md','.agents/skills/communication-physics-writing/references/lean-typst-publication.md','.agents/skills/collaborate/SKILL.md'],
  instructions=instructions+'\nExact mapping: G5-CANDIDATE-FOUNDATIONS-'+letter+'-R3 from original G5-FOUNDATIONS-'+letter+'. Assigned canonical artifact '+json.dumps(candidate)+'. Complete identical common scope, including retained own partial history and disclosures through that candidate, remains. No other current candidate/verdict or senior synthesis is supplied. Preserve your own immutable substantive first assessment before any comparative feedback.\n',
  admission='Required reads only after actual reservation/native receipt. Truthfully distinguish fresh full, retained exact and bounded/before-use reads. Committed reads, genuine current public admission/start-interface checkpoints and NEW substantive release precede active audit/native jobs.',
  scope='Original extra-complex mapped function and exclusive own namespace. All63 selected/41 home-owner/21 open-owner duties and all33 requirements/34 units/nine papers preserved. No peer candidate/verdict before first assessment; no canonical/shared/profile/knowledge/Git mutation, nested delegation or external publication. Use narrow own-assignment fields; preserve any actual accidental exposure and known/unknown bounds.')
 contract_ref=keep('contract-'+aid+'-round3.json',contract)
 fit=dict(objective='Complete current mapped Foundations '+letter+' review under the exact baseline.',capabilities=['Mathematical and physical source/domain review','Actual proof/model/library and evidence assessment','Native exposition and complete claim correspondence review'],reads=reads,writes=[work],deliverable=contract['deliverable'],tools=['exec_command','view_image'],skills=['communication','communication-physics-writing','collaborate'],authority='Authorized full plan within this current reviewer grant; no canonical owner authority.',risk='Hidden weakened premise, incomplete workload, stale evidence or reviewer exposure.',stop=contract['stop'],rationale=read['fit_rationale'])
 context=[baseline_ref(sid),*bl['inputs'],settings_ref,candidate,instruction_ref,contract_ref]
 for r in context:assert ref(r['path'])==r
 runtime=dict(tools=['spawn_agent','list_agents','send_message','followup_task','interrupt_agent'],depth=3,available_slots=roster['available_slots'],evidence=[settings_ref,roster_ref,retained_ref,cat_ref,read_ref])
 data=dict(assignment_id=aid,subtask_id=sid,slot='R'+letter,role=role,fit=fit,runtime=runtime,settings=o['settings'],context=context)
 owner.validate_event_data('assignment.reserve',data)
 prepared=keep(prefix+'reservation-prepared.json',dict(kind='assignment.reserve',data=data,contract=contract_ref,reason='Actual complete canonical candidate set and stopped original solvers permit the first distinct mapped reviewer. Reserve through sole owner, observe actual terminal, spawn exact inherited native once, record actual receipt, then required reads/current checkpoints/new release. Preparation grants no launch or substantive work.'))
 assert state()['revision']==s['revision']
 print(json.dumps(dict(contract=contract_ref,prepared=prepared,settings=settings_ref,task_revision=s['revision'],candidate_body_read=False)),flush=True)

if __name__=='__main__':main()
