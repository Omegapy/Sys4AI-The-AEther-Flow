"""Current unchanged-context pilot continuation, before native wake."""
import ast,importlib.util,tomllib
from operate import *
s=state();assert s['revision']==816 and s['status']=='open' and s['orchestration']['stage']=='active'
a=s['orchestration']['assignments']['G5-PILOT-DELIVERY'];assert a['state']=='completed' and a['round']==2
catalog=ref(str((BASE/'catalog-pilot-oct17-resume.json').relative_to(ROOT)));assert catalog['sha256']==a['role']['catalog']['sha256']
for key,sha in [('agents_path','agents_sha256'),('role_path','role_sha256')]:assert ref(a['role'][key])['sha256']==a['role'][sha]
for r in a['context']:assert ref(r['path'])==r
config=pathlib.Path('/Users/alex.omegapy/.codex/config.toml');raw=config.read_bytes();cfg=tomllib.loads(raw.decode());agents=cfg.get('agents',{})
assert hashlib.sha256(raw).hexdigest()=='41cf5788071af12183fc63876b8c6e729567bd123655d0ecc593a93593b11d67'
assert agents.get('default_subagent_model') is None and agents.get('default_subagent_reasoning_effort') is None
assert not any(isinstance(v,dict) and v.get('config_file') for v in agents.values());assert not (ROOT/'.codex/config.toml').exists()
path=ROOT/'.agents/skills/agent-task/scripts/task_state.py';sys.path.insert(0,str(path.parent));spec=importlib.util.spec_from_file_location('pilot_resume_owner',path);owner=importlib.util.module_from_spec(spec);sys.modules[spec.name]=owner;spec.loader.exec_module(owner)
actual,errors,_=owner.validate_task_folder(TASKDIR);assert not errors and actual==s
owner.orch.role(a['role'],ROOT);owner.orch.current_subtask(s['orchestration'],'PILOT-DELIVERY',s,ROOT,TASKDIR)
runtime={**a['runtime'],'available_slots':2}
evidence=ref(save('native-pilot-oct17-resume.json',{'task_revision':816,'task':ref(str((TASKDIR/'task.json').relative_to(ROOT))),'native_observation':{'tool':'collaboration.list_agents','result':{'agents':[{'agent_name':'/root','agent_status':'running'},{'agent_name':'/root/migration_manager_g5','agent_status':'running'}]}},'capacity':'Four total slots; root and same manager observed running, two available. Omitted historical pilot handle is not inferred live or freshly stopped; actual canonical stop remains retained. Restore only that same handle after assignment.resume.','settings':a['settings'],'safe_config':{'path':str(config),'sha256':hashlib.sha256(raw).hexdigest(),'default_subagent_model':None,'default_subagent_reasoning_effort':None,'custom_config_files':[],'project_config_present':False},'catalog':catalog,'role':a['role'],'context':a['context'],'current_subtask':'passed through installed provider; no native proof/PDF call','recovery_receipt':ref('control_records/ontology/guard-bootstrap/ONTGUARD-AETHER-SNAPSHOT-R814-G5-recovery-receipt.json')}))
runtime['evidence']=[evidence]
source=BASE/'resume_from_r814.py'
for n in ast.parse(source.read_text()).body:
 if isinstance(n,ast.FunctionDef) and n.name=='task_call':exec(compile(ast.Module(body=[n],type_ignores=[]),str(source),'exec'))
response={'work_completed':['Current exact pilot role/context, original dependencies, same settings and actual native capacity revalidated.'],'verification_evidence':[evidence['path']+' SHA256 '+evidence['sha256']],'user_response_summary':'Restore the same pilot assignment for unchanged authorized work.','current_summary':'Original unit013 remains pending public promotion/freshness; preserve all successful build/page/proof evidence.','next_step':'Restore same native handle, commit fresh required-read acknowledgement and collaboration checkpoint before substantive release.','blockers':[],'open_questions':[],'relevant_files':[]}
task_call('pilot-oct17-assignment-resume',['orchestrate',TASK,'--expected-revision','816'],{'event':{'event_id':'G5-817','actor':'/root/migration_manager_g5','execution_id':'EXEC-LEAN-TYPST-20261010','generation':5,'kind':'assignment.resume','data':{'assignment_id':'G5-PILOT-DELIVERY','runtime':runtime,'reason':'Human explicitly resumed and approved exact guard recovery. Same assignment, native identity, round2 baseline, six current context refs, role pair, two write roots and inherited settings are unchanged. Fresh reads and admitted checkpoints precede work.'}},'response':response})
