"""Prepare exact material inputs for the same stopped runtime worker."""
from operate import *
from resume_from_r958 import keep
import copy,datetime,tomllib

s=state();o=s['orchestration'];a=o['assignments']['G5-RUNTIME'];st=o['subtasks']['RUNTIME']
assert s['revision']==1044 and st['round']==5 and a['state']=='completed'
assert a['native_id']=='/root/migration_manager_g5/runtime_revalidation'
assert o['writer']=='/root/migration_manager_g5' and o['generation']==5 and o['stage']=='active'
prepared=json.loads((BASE/'runtime-dependency-round5-prepared.json').read_bytes())
cp=prepared['contract'];assert ref(cp['path'])==cp
definition=json.loads((ROOT/prepared['definition']['path']).read_bytes())
assert st['baseline']==definition['baseline']
plan=json.loads((BASE/'runtime-dependency-plan-reopened.json').read_bytes());assert plan['plan_revision']==331
assert ref(plan['current']['path'])==plan['current']
cat=json.loads((BASE/'catalog-runtime-dependency-r5-commit.json').read_bytes())
assert cat['index_status']=='current' and not cat['invalid_roles']
r=next(x for x in cat['valid_roles'] if x['name']==a['role']['name'])
assert all(r[k]==a['role'][k] for k in ['agents_sha256','role_sha256'])
role={**a['role'],'catalog':ref(BASE/'catalog-runtime-dependency-r5-commit.json')}
roster=json.loads((BASE/'runtime-dependency-r5-current-roster.json').read_bytes())
entries=roster['result']['agents'];active=sum(isinstance(x['agent_status'],str) and x['agent_status']=='running' for x in entries)
assert active==2 and any(x['agent_name']=='/root/migration_manager_g5' and x['agent_status']=='running' for x in entries)
present=next((x for x in entries if x['agent_name']==a['native_id']),None)
if present is not None:assert isinstance(present['agent_status'],dict) and 'completed' in present['agent_status']
retained=a['observations'][-1];assert any(x['agent_name']==a['native_id'] and x['agent_status']=='completed' for x in retained['receipt']['result']['agents'])
cfg=pathlib.Path('/Users/alex.omegapy/.codex/config.toml');c=tomllib.loads(cfg.read_text());ag=c.get('agents',{})
assert c.get('model')=='gpt-6-astra' and c.get('model_reasoning_effort')=='high'
assert ag.get('default_subagent_model') is None and ag.get('default_subagent_reasoning_effort') is None
assert not any(isinstance(v,dict) and v.get('config_file') for v in ag.values()) and not (ROOT/'.codex/config.toml').exists()
obs=keep('runtime-dependency-r5-commit-observation.json',{'at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'task':ref(TASKDIR/'task.json'),'revision':1044,'round':5,'baseline':st['digest'],'native_id':a['native_id'],'roster':ref(BASE/'runtime-dependency-r5-current-roster.json'),'retained_completed_receipt':retained,'roster_omission_is_not_a_new_terminal':True,'available_slots':4-active,'config_sha256':hashlib.sha256(cfg.read_bytes()).hexdigest(),'settings':o['settings'],'effective_model':'gpt-6-astra','effective_effort':'high','no_overrides':True,'catalog':role['catalog'],'pair_full_read':'8931a3','plan_reopen':ref(BASE/'runtime-dependency-plan-reopened.json'),'plan_helper_terminal':ref(BASE/'runtime-dependency-plan-terminal.json')})
bl=ref(TASKDIR/('artifacts/orchestration/baseline_'+st['digest']+'.json'))
context=list({(x['path'],x['sha256']):x for x in [bl,*prepared['sources'],obs]}.values())
for x in context:assert ref(x['path'])==x
fit=copy.deepcopy(a['fit']);fit.update(objective=st['baseline']['objective'],deliverable=st['baseline']['deliverable'],authority=st['baseline']['authority'],rationale='Same original runtime preparation owner; exact pinned tool/cache and extraction engineering fits the general project worker. Formal adapter, native qualification and scientific decisions retain their distinct originating owners.',stop=st['baseline']['stop'],writes=st['baseline']['writes'],reads=st['baseline']['reads'],risk='Unintended extraction writes, unauthenticated cache provenance, invalid current pins or overclaiming a staged runtime.')
result=keep('runtime-dependency-round5-material-inputs.json',{'assignment_id':a['assignment_id'],'native_id':a['native_id'],'role':role,'fit':fit,'runtime':{'tools':a['runtime']['tools'],'depth':a['runtime']['depth'],'available_slots':4-active,'evidence':[obs]},'context':context,'contract':cp,'baseline':bl,'reason':'Same originating runtime owner receives the actual RUNTIME round5 preparation baseline, exact two-root engineering direction and own-root-only command/extraction design scope. No fetch or installed mutation before a later exact release.','material_input_before_wake':True})
print(json.dumps({'prepared':result,'contract':cp,'baseline':bl,'context_refs':len(context),'canonical_mutations':0,'wakes':0}),flush=True)
