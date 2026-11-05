"""Conditional same-native current senior preparation; no Task mutation or wake."""
from team import *
import datetime
import sqlite3
import tomllib

aid='G5-PROJECTOR-SEN';sid='PROJECTOR';task_before=ref(TASKDIR/'task.json');s=state();o=s['orchestration'];st=o['subtasks'][sid];a=o['assignments'][aid]
assert o['writer']=='/root/migration_manager_g5' and o['stage']=='active' and o['generation']==5
assert st['round']==9 and st['baseline']['category']=='extra-complex'
assert len(st['baseline']['slots'])==6 and len(st['baseline']['criteria'])==3
assert a['state']=='completed' and a['slot']=='SENIOR'
assert a['native_id']=='/root/migration_manager_g5/projector_senior'
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'))
import orchestration_state as owner
candidates=owner.candidate_set(o,sid,s,ROOT,TASKDIR)
assert set(candidates)=={'G5-CANDIDATE-PROJECTOR-A-R9','G5-CANDIDATE-PROJECTOR-B-R9'}
reviews=owner.review_set(o,sid,candidates,ROOT,TASKDIR)
assert set(reviews)=={'G5-REVIEW-PROJECTOR-A-R9','G5-REVIEW-PROJECTOR-B-R9'}

def keep(name,value):
 p=BASE/name
 with p.open('x') as f:json.dump(value,f,indent=2);f.write('\n')
 return ref(p)
def completed(value):return value=='completed' or isinstance(value,dict) and set(value)=={'completed'}

prefix='projector-SEN-reader-round9-'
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
for check_id in ['G5-PROJECTOR-A','G5-PROJECTOR-B','G5-PROJECTOR-RA','G5-PROJECTOR-RB','G5-PROJECTOR-IMPL',aid]:
 assignment=o['assignments'][check_id];assert assignment['state']=='completed' and assignment['observations']
 if check_id in ['G5-PROJECTOR-A','G5-PROJECTOR-B','G5-PROJECTOR-RA','G5-PROJECTOR-RB']:
  assert assignment['round']==9 and assignment['baseline']==st['digest']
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
 current_operational_state='Same original senior and all required prior/current owner stops match actual canonical observations. Detailed terminal evidence remains manager-side; selected scientific and disclosure context is separately explicit.',
 method='Exact registered native identity/settings metadata only. Same senior continuation without overrides; no candidate body or rollout recovered.',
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
context_ref=ref(BASE/'projector-reader-r9-senior-material-context.json')
context=json.loads((ROOT/context_ref['path']).read_bytes())
assert context['kind']=='current_projector_senior_material_context' and context['round']==9 and context['baseline']==st['digest']
selected_candidates={x:artifact_ref('G5-PROJECTOR-'+x+'-R9-CANDIDATE') for x in 'AB'}
selected_reviews={x:artifact_ref('G5-PROJECTOR-R'+x+'-R9-REVIEW') for x in 'AB'}
assert context['candidates']==selected_candidates and context['reviews']==selected_reviews
barrier_ref=context['first_assessment_barrier'];assert ref(barrier_ref['path'])==barrier_ref
barrier=json.loads((ROOT/barrier_ref['path']).read_bytes())
assert barrier['status']=='both_current_immutable_first_assessments_preserved' and barrier['round']==9 and barrier['baseline']==st['digest']
assert context['material_refs']
for rr in context['material_refs']:assert ref(rr['path'])==rr
prior=artifact_ref('G5-PROJECTOR-SEN-R8-SYNTHESIS');integrated=artifact_ref('G5-PROJECTOR-IMPL-R8-RESULT')
instruction_path=BASE/'projector-senior-reader-round9-conditional-instructions.md'
instructions=instruction_path.read_text();instruction_ref=ref(instruction_path)
assert instruction_ref['sha256']=='0f4a5f082c63758b9b5d9b62bf9976c2e8883cb7275f219a3ac9d7d37664e400'
extra=[settings_ref,*selected_candidates.values(),*selected_reviews.values(),prior,integrated,instruction_ref,context_ref,barrier_ref]
for rr in extra:assert ref(rr['path'])==rr
policy=json.loads((ROOT/artifact_ref('G5-POLICY-PROJECTOR')['path']).read_bytes())
work=str((TASKDIR/'artifacts/orchestration/work'/aid).relative_to(ROOT))
assert a['fit']['writes']==[work] and policy['participants'][aid]['namespace']==work+'/collaboration'
prior_contract=next(r for r in a['context'] if r['path']==str((BASE/'contract-G5-PROJECTOR-SEN-four-module-round8.json').relative_to(ROOT)))
assert ref(prior_contract['path'])==prior_contract
contract=json.loads((ROOT/prior_contract['path']).read_bytes())
contract.update(role=role,baseline=baseline_ref(sid),inputs=st['baseline']['inputs'],additional_context=extra,round=9,
 objective=st['baseline']['objective'],criteria=st['baseline']['criteria'],protected=st['baseline']['protected'],writes=[work],
 deliverable='Immutable synthesis-round9.json for both complete current candidates and mapped passing reviews, all three original criteria and material dispositions, selected source and finite same IMPL typed handoff/stop then genuine RB reviews then same IMPL positive/intended negatives/restoration/current resource acceptance. Current context-sufficient research_draft with exact native applicability remains separate from scientific acceptance.',
 instructions=instructions+'\nCurrent exact candidates and mapped passes are supplied in additional_context and material context. Preserve all current and historical disclosures, failed checks/corrections and review limits. The actual current set is eligible through installed candidate_set/review_set; no old pass is relabeled.\n',
 admission='Required reads only first. Save truthful exact role/context/current candidate-review acknowledgement under own round9; wait for committed reads, current public admission/checkpoints and NEW substantive release. No pre-release synthesis/native work.',
 scope='Same distinct original senior, current complete review set and fixed own evidence namespace. No solver/manager/implementer impersonation or canonical Task/Plan/knowledge/Git mutation, protected runtime/tool/profile/source change, nested agent or external distribution. Current Foundations remains sealed.')
contract_ref=keep('contract-'+aid+'-reader-round9.json',contract)
all_context=[baseline_ref(sid),*st['baseline']['inputs'],*extra,contract_ref]
for rr in all_context:assert ref(rr['path'])==rr
fit=copy.deepcopy(a['fit']);fit.update(deliverable=contract['deliverable'],stop='Exact coherent current senior proposal/native draft and terminal handoff, or a concrete preserved mandatory defect; no optional expansion or repeated qualification campaign.')
prepared=keep(prefix+'handoff-prepared.json',dict(assignment_id=aid,role=role,fit=fit,
 runtime=dict(tools=['spawn_agent','list_agents','send_message','followup_task','interrupt_agent'],depth=3,available_slots=roster['available_slots'],evidence=[settings_ref,roster_ref,retained_ref,catalog_ref]),
 context=all_context,reason='Both genuine current candidate and mapped pass sets plus actual owner stops permit the same distinct senior. Exact material message before committed inputs, then same native followup for reads only. Fresh complete paired-role reading is still required before the event.'))
assert ref(TASKDIR/'task.json')==task_before and state()==s
print(json.dumps(dict(contract=contract_ref,prepared=prepared,settings=settings_ref,native=a['native_id'],context_sha256s=list(dict.fromkeys(rr['sha256'] for rr in all_context)),task_revision=s['revision'])),flush=True)
