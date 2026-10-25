"""Conditional fresh mapped reviewer reservation after both canonical corpus candidates and actual solver stops. Not executed during initial solver work."""
from team import *
import tomllib,time
slot=sys.argv[1];assert slot in ('RA','RB');letter=slot[-1];aid='G5-CORPUS-'+slot;sid='CORPUS-INVENTORY'
def exclusive(name,value):
 p=BASE/name
 with p.open('x') as f:json.dump(value,f,indent=2);f.write('\n')
 return ref(str(p.relative_to(ROOT)))
s=state();o=s['orchestration'];st=o['subtasks'][sid];bl=st['baseline'];assert aid not in o['assignments']
assert s['status']=='open' and o['writer']=='/root/migration_manager_g5' and o['generation']==5 and o['stage']=='active'
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'));import orchestration_state as owner
cids=owner.candidate_set(o,sid,s,ROOT,TASKDIR);assert len(cids)==2
for solver in ('A','B'):
 a=o['assignments']['G5-CORPUS-'+solver];assert a['state']=='completed' and a['observations']
selected=next(o['candidates'][cid] for cid in cids if o['assignments'][o['candidates'][cid]['assignment_id']]['slot']==letter)
candidate=artifact_ref(selected['artifact_id'])
review_path=BASE/'corpus-review-instructions-preparation.md';review_ref=ref(str(review_path.relative_to(ROOT)));assert review_ref['sha256']=='c296159cc2b586d2d749e4a1e8f66c10faa483a786f94833dd6273da3b5e23f2'
review_instructions=review_path.read_text()
observation=json.loads((BASE/('corpus-native-observation-'+slot+'.json')).read_bytes());available=observation['available_slots'];assert available>0
roster=observation['result']['agents']
retained_terminal=None
for solver in ('A','B'):
 a=o['assignments']['G5-CORPUS-'+solver]
 rows=[x for x in roster if x['agent_name']==a['native_id']]
 assert len(rows)<=1
 if rows:
  actual=rows[0]['agent_status']
 else:
  # Native rosters can omit a previously completed handle. Absence proves
  # nothing: require the exact retained actual receipt still recorded as
  # this unchanged canonical assignment's latest terminal observation.
  retained_terminal=observation['retained_solver_terminal_observation']
  assert ref(retained_terminal['path'])==retained_terminal
  retained=json.loads((ROOT/retained_terminal['path']).read_bytes())['receipt']
  assert retained['tool']=='collaboration.list_agents'
  assert a['state']=='completed' and a['observations'][-1]['receipt']==retained
  actual=next(x['agent_status'] for x in retained['result']['agents'] if x['agent_name']==a['native_id'])
 assert actual=='completed' or isinstance(actual,dict) and 'completed' in actual
config=pathlib.Path('/Users/alex.omegapy/.codex/config.toml');raw=config.read_bytes();agents=tomllib.loads(raw.decode()).get('agents',{})
assert agents.get('default_subagent_model') is None and agents.get('default_subagent_reasoning_effort') is None
assert not any(isinstance(v,dict) and v.get('config_file') for v in agents.values());assert not (ROOT/'.codex/config.toml').exists()
inheritance=exclusive('corpus-inheritance-'+slot+'.json',{'config_path':str(config),'config_sha256':hashlib.sha256(raw).hexdigest(),'default_subagent_model':None,'default_subagent_reasoning_effort':None,'custom_agent_config_file_entries':{},'project_config_exists':False,'native_observation':ref(str((BASE/('corpus-native-observation-'+slot+'.json')).relative_to(ROOT))),'settings':o['settings'],'guarantee':'Current collaboration.spawn_agent full-history forks inherit exact parent model and reasoning effort; model and reasoning_effort will be omitted.','independence':'No current CORPUS-INVENTORY candidate or reviewer body has entered the manager launch history before both mapped reviewer launches. The exact own assigned candidate is supplied by reference only; no peer candidate or comparative finding is supplied. Preserve actual own first assessment before peer findings.','capacity':{'total_slots':4,'available_slots':available},'delegation':'Existing generation5 nested manager authority; no worker nested delegation.'})
run=subprocess.run([PYTHON,'-B','.agents/skills/manage-subagent-roles/scripts/role_catalog.py','--repo-root','.','list','--format','json'],capture_output=True,text=True);assert run.returncode==0,run.stderr
cat=json.loads(run.stdout);assert cat['index_status']=='current' and not cat['invalid_roles'];cr=exclusive('catalog-'+aid+'.json',cat)
name='physics-mathematics-researcher' if letter=='A' else 'physics-mathematics-philosophy-researcher';r=next(x for x in cat['valid_roles'] if x['name']==name)
role=dict(name=name,agents_path=r['agents_file'],role_path=r['role_file'],agents_sha256=r['agents_sha256'],role_sha256=r['role_sha256'],catalog=cr)
work=str((TASKDIR/'artifacts/orchestration/work'/aid).relative_to(ROOT));perspective=next(x['perspective'] for x in bl['slots'] if x['slot']==slot)
rawreads=list(dict.fromkeys(bl['reads']+[work,str(BASE.relative_to(ROOT))]));reads=[p for p in rawreads if not any(p!=q and p.startswith(q.rstrip('/')+'/') for q in rawreads)]
packet=json.loads((ROOT/next(x['path'] for x in bl['inputs'] if x['path'].endswith('inputs-G5-CORPUS.json'))).read_bytes())
contract={'task_id':TASK,'execution_id':'EXEC-LEAN-TYPST-20261010','generation':5,'assignment_id':aid,'subtask':sid,'slot':slot,'function':'reviewer','role':role,'baseline':baseline_ref(sid),'inputs':bl['inputs'],'additional_context':[candidate,review_ref,inheritance],'assigned_candidate_id':selected['candidate_id'],'objective':bl['objective'],'perspective':perspective,'reads':reads,'writes':[work],'protected':bl['protected'],'criteria':bl['criteria'],'deliverable':bl['deliverable'],'stop':bl['stop'],'required_reads':['SOUL.md','ROLE.md','SPECS.md',role['agents_path'],role['role_path'],'Policies/physics-research.md','Policies/physics-publication.md','.agents/skills/communication/SKILL.md','.agents/skills/communication-physics-writing/SKILL.md','.agents/skills/communication-physics-writing/references/lean-typst-publication.md','.agents/skills/collaborate/SKILL.md'],'instructions':review_instructions+'\nCommon contract duties remain: '+packet['instructions'],'admission':'First perform only required source/role/input reads. Save an exact read acknowledgement in own work root and send its path/hash plus role digests to manager. Remain in native wait_agent for committed assignment.reads and collaboration checkpoint release; no substantive candidate drafting or native run before release. Do not end the turn merely while waiting for admission.','scope':'Only fixed own Task work namespace. No canonical Task, role, shared source, knowledge, Git or external writes. No nested agents or settings overrides. Other current corpus candidates and reviews remain sealed.'}
cp=exclusive('contract-'+aid+'.json',contract)
fit={'objective':bl['objective'],'capabilities':['Complete mapped review of the nine-paper source-faithful claim inventory','Mathematical dependencies, quantifiers, domains and nonvacuity','Physical assumptions, units, approximation regimes and claim status']+(['Ontological and methodological distinction from mathematical entailment'] if letter=='B' else []),'reads':reads,'writes':[work],'deliverable':bl['deliverable'],'tools':['exec_command','view_image'],'skills':['communication','communication-physics-writing','collaborate'],'authority':bl['authority'],'risk':'Omitted or overstated claims, hidden hypotheses, stale evidence, independence contamination or scope expansion.','stop':bl['stop'],'rationale':perspective+' The selected pair was fully read. Narrow mathematics role covers A; B requires the combined role because this whole corpus jointly contains physical, formal and ontological/methodological claims.'}
runtime={'tools':['spawn_agent','list_agents','send_message','followup_task','interrupt_agent'],'depth':3,'available_slots':available,'evidence':[inheritance,ref(str((BASE/('corpus-native-observation-'+slot+'.json')).relative_to(ROOT)))]+([retained_terminal] if retained_terminal else [])}
data={'assignment_id':aid,'subtask_id':sid,'slot':slot,'role':role,'fit':fit,'runtime':runtime,'settings':o['settings'],'context':[baseline_ref(sid),*bl['inputs'],candidate,review_ref,inheritance,cp]}
payload={'event':{'event_id':'G5-'+str(s['revision']+1),'actor':'/root/migration_manager_g5','execution_id':'EXEC-LEAN-TYPST-20261010','generation':5,'kind':'assignment.reserve','data':data},'response':{'work_completed':['Reserve '+aid+' for exact mapped original014 review under current baseline.'],'verification_evidence':['Fresh catalog, full paired roles, exact inherited settings, actual native capacity, identical common packet and own write grant checked.'],'user_response_summary':'Reserve original corpus mapped reviewer '+slot+'.','current_summary':'Full migration; original014 whole-corpus inventory team admission.','next_step':'Record actual native launch, required reads and collaboration checkpoints before exact mapped review release; preserve both launch and first-assessment barriers.','blockers':[],'open_questions':[],'relevant_files':[]}}
pr=exclusive('corpus-reserve-'+slot+'-payload.json',payload);argv=[PYTHON,'-B','.agents/skills/agent-task/scripts/task_state.py','--project-root',str(ROOT),'--format','json','orchestrate',TASK,'--expected-revision',str(s['revision']),'--payload-file',pr['path']]
t=time.monotonic();rr=subprocess.run(argv,capture_output=True,text=True);er=exclusive('corpus-reserve-'+slot+'-execution.json',{'argv':argv,'returncode':rr.returncode,'duration_seconds':time.monotonic()-t,'stdout':rr.stdout,'stderr':rr.stderr});print(json.dumps({k:json.loads(rr.stdout).get(k) for k in ['status','revision_after','errors','recovery_required']}),flush=True);assert rr.returncode==0
sys.path.insert(0,str(ROOT/'.agents/skills/memory/scripts'));import memory_packet
for mr in bl['inputs']:
 v=json.loads((ROOT/mr['path']).read_bytes())
 if isinstance(v,dict) and v.get('kind')=='sys4ai-memory-context':exclusive('memory-binding-'+aid+'.json',memory_packet.validate_assignment(ROOT,mr,task_path=str((TASKDIR/'task.json').relative_to(ROOT)),assignment_id=aid))
print(json.dumps({'contract':cp,'execution':er,'revision':state()['revision'],'baseline':st['digest'],'work':work}),flush=True)
