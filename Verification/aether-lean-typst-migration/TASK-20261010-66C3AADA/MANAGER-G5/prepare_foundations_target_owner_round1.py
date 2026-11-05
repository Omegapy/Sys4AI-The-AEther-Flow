"""Prepare first independent target-owner reservation with fresh actual context."""
from team import *
import datetime, sqlite3, tomllib
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'));import orchestration_state as owner
s=state();o=s['orchestration'];sid,aid='FOUNDATIONS-TARGETS','G5-FOUNDATIONS-TARGETS'
assert s['revision']==1406 and o['writer']=='/root/migration_manager_g5' and o['stage']=='active' and o['generation']==5
assert aid not in o['assignments']
st=owner.current_subtask(o,sid,s,ROOT,TASKDIR);assert st['round']==1 and st['baseline']['category']=='generic'
owner.acceptance_current(o,'G5-ACCEPTANCE-FOUNDATIONS-R3',s,ROOT,TASKDIR)
def keep(n,v):
 p=BASE/n
 with p.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
 return ref(p)
roster_ref=ref(BASE/'foundations-target-r1-native-roster.json');roster=json.loads((ROOT/roster_ref['path']).read_bytes())
age=(datetime.datetime.now(datetime.timezone.utc)-datetime.datetime.fromisoformat(roster['observed_at'])).total_seconds();assert 0<=age<=300
entries=roster['receipt']['result']['agents'];assert roster['receipt']['tool']=='collaboration.list_agents'
assert len({x['agent_name'] for x in entries})==len(entries)
for actor in ('/root','/root/migration_manager_g5'):assert [x['agent_status'] for x in entries if x['agent_name']==actor]==['running']
active=sum(x['agent_status']!='completed' for x in entries);assert roster['total_slots']==4 and roster['available_slots']==4-active>0
assert o['assignments']['G5-FOUNDATIONS-SEN']['state']=='completed'
con=sqlite3.connect(pathlib.Path('/Users/alex.omegapy/.codex/state_5.sqlite').as_uri()+'?mode=ro',uri=True);con.row_factory=sqlite3.Row
rows=[dict(con.execute('SELECT id,source,model,reasoning_effort FROM threads WHERE id=?',(tid,)).fetchone()) for tid in ('01a12668-55c4-7ab3-a040-31cc870dd8b3','01a12735-fd3b-72c0-9878-0ae247bda68b')];con.close()
assert all(r['model']=='gpt-6-astra' and r['reasoning_effort']=='xhigh' for r in rows)
parent=json.loads(rows[1]['source'])['subagent']['thread_spawn'];assert parent['parent_thread_id']==rows[0]['id'] and parent['agent_path']=='/root/migration_manager_g5'
config=pathlib.Path('/Users/alex.omegapy/.codex/config.toml').read_bytes();cfg=tomllib.loads(config.decode());agents=cfg.get('agents',{})
assert agents.get('default_subagent_model') is None and agents.get('default_subagent_reasoning_effort') is None
assert not any(isinstance(v,dict) and v.get('config_file') for v in agents.values()) and not (ROOT/'.codex/config.toml').exists()
settings=keep('foundations-target-r1-inheritance-settings.json',{'observed_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'rows':rows,'effective_model':'gpt-6-astra','effective_effort':'xhigh','global_default':{'model':cfg.get('model'),'effort':cfg.get('model_reasoning_effort')},'config_sha256':hashlib.sha256(config).hexdigest(),'agent_overrides':{},'project_override':False,'inheritance':'Verified native full-history spawn inherits current parent model/effort with no override. Actual child equality will be checked after receipt before substantive work.','context':'Independent operative target ownership from accepted current specification; candidate-origin material is explicit provenance, not pristine-blind review or automatically trusted evidence.'})
run=subprocess.run([PYTHON,'-B','.agents/skills/manage-subagent-roles/scripts/role_catalog.py','--repo-root',str(ROOT),'list','--format','json'],capture_output=True,text=True)
assert run.returncode==0 and not run.stderr;cat=json.loads(run.stdout);assert cat['index_status']=='current' and not cat['invalid_roles']
chosen=next(r for r in cat['valid_roles'] if r['name']=='physics-mathematics-researcher');assert chosen['valid']
catalog=keep('foundations-target-r1-assignment-catalog.json',cat)
rr=ref(BASE/'foundations-target-r1-role-read-observation.json');read=json.loads((ROOT/rr['path']).read_bytes())
assert read['full_agents_read'] and read['full_role_read'] and read['function']=='worker'
for k,path in [('agents_sha256','agents_file'),('role_sha256','role_file')]:assert read[k]==chosen[k]==ref(chosen[path])['sha256']
role={'name':chosen['name'],'agents_path':chosen['agents_file'],'role_path':chosen['role_file'],'agents_sha256':chosen['agents_sha256'],'role_sha256':chosen['role_sha256'],'catalog':catalog}
bl=st['baseline'];work=bl['writes'][0];assert bl['writes']==['Verification/aether-lean-typst-migration/'+TASK+'/work/'+aid]
policy=artifact_ref('G5-POLICY-FOUNDATIONS-TARGETS');assert json.loads((ROOT/policy['path']).read_bytes())['participants'][aid]['namespace']==work+'/collaboration'
instruction_ref=ref(BASE/'foundations-target-r1-instructions.md');instructions=(ROOT/instruction_ref['path']).read_text()
assert instruction_ref['sha256']=='9cb56af37c2deeff0a601cbcb7f0438e3abc3a05a49cd2af3a254d0ce3bf6d69'
packet_ref=ref(BASE/'inputs-G5-FOUNDATIONS-TARGETS-round1.json');packet=json.loads((ROOT/packet_ref['path']).read_bytes())
for r in packet['selected_inputs']:assert ref(r['path'])==r,r
context=[baseline_ref(sid),*bl['inputs'],settings,rr,ref(BASE/'foundations-SEN-round3-registration-acceptance-terminal.json')]
context=list({(r['path'],r['sha256']):r for r in context}.values())
raw_reads=bl['reads']+[str(BASE.relative_to(ROOT)),work,str((TASKDIR/'task.json').relative_to(ROOT))]+[r['path'] for r in context]
reads=[p for p in dict.fromkeys(raw_reads) if not any(p!=q and p.startswith(q.rstrip('/')+'/') for q in raw_reads)]
contract={'task_id':TASK,'execution_id':'EXEC-LEAN-TYPST-20261010','generation':5,'assignment_id':aid,'subtask':sid,'slot':'WORKER','function':'worker','round':1,'role':role,'baseline':baseline_ref(sid),'inputs':bl['inputs'],'additional_context':[settings,rr],'objective':bl['objective'],'reads':reads,'writes':[work],'protected':bl['protected'],'criteria':bl['criteria'],'deliverable':bl['deliverable'],'stop':bl['stop'],
 'required_reads':['SOUL.md','ROLE.md','SPECS.md',role['agents_path'],role['role_path'],'Policies/physics-research.md','Policies/physics-publication.md','.agents/skills/communication/SKILL.md','.agents/skills/communication-physics-writing/SKILL.md','.agents/skills/communication-physics-writing/references/lean-typst-publication.md','.agents/skills/collaborate/SKILL.md'],
 'instructions':instructions,'first_release':'Required reads only after actual reservation/native receipt. Exact acknowledgement and read commitment, current public admission/checkpoints and NEW substantive release precede target authoring or native work.','scope':'First auxiliary independent Foundations target function; no replacement or expansion of original six logical roles, no canonical target approval or installed/Task/Plan/Git/shared-store writes.'}
cr=keep('contract-G5-FOUNDATIONS-TARGETS-round1.json',contract);context.append(cr)
fit={'objective':bl['objective'],'capabilities':['Exact independent mathematical target and source-to-formal correspondence','Explicit premise/domain/model-existence analysis','Actual qualified producer and typed closure evidence'],'reads':reads,'writes':[work],'deliverable':bl['deliverable'],'tools':['exec_command','view_image'],'skills':['communication','communication-physics-writing','collaborate'],'authority':bl['authority'],'risk':'Candidate-origin operative trust, lost dependent premises, unsupported proof credit or protected overlap.','stop':bl['stop'],'rationale':read['fit_rationale']}
runtime={'tools':['spawn_agent','list_agents','send_message','followup_task','interrupt_agent'],'depth':3,'available_slots':roster['available_slots'],'evidence':[settings,roster_ref,catalog,rr]}
data={'assignment_id':aid,'subtask_id':sid,'slot':'WORKER','role':role,'fit':fit,'runtime':runtime,'settings':o['settings'],'context':context}
owner.validate_event_data('assignment.reserve',data)
out=keep('foundations-target-r1-reservation-prepared.json',{'kind':'assignment.reserve','data':data,'contract':cr,'task':ref(TASKDIR/'task.json'),'reason':'First independent target function after genuine accepted current Foundations proposal; reservation/receipt/read/admission/newrelease remain required.'})
assert state()==s
print(json.dumps({'prepared':out,'contract':cr,'settings':settings,'role':role['name'],'revision':s['revision']}),flush=True)
