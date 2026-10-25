from team import *
import tomllib,datetime
s=state();assert s['revision']==970 and s['status']=='open' and s['orchestration']['stage']=='active'
a=s['orchestration']['assignments']['G5-PROJECTOR-RB'];assert a['state']=='completed' and a['native_id']=='/root/migration_manager_g5/projector_rb'
p=json.loads((BASE/'inputs-handoff-G5-PROJECTOR-RB-integrated-round6-pending.json').read_bytes())
def keep(n,v):
 out=BASE/n
 with out.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
 return ref(out)
cat=json.loads(subprocess.check_output([PYTHON,'-B','.agents/skills/manage-subagent-roles/scripts/role_catalog.py','--repo-root','.','list','--format','json'],text=True))
assert cat==json.loads((ROOT/p['role']['catalog']['path']).read_bytes())
for k,h in [('agents_path','agents_sha256'),('role_path','role_sha256')]:assert ref(p['role'][k])['sha256']==p['role'][h]
for r in p['context']+a['observations'][-1]['changes']:assert ref(r['path'])==r
config=pathlib.Path('/Users/alex.omegapy/.codex/config.toml');raw=config.read_bytes();cfg=tomllib.loads(raw.decode());digest=hashlib.sha256(raw).hexdigest();assert digest=='41cf5788071af12183fc63876b8c6e729567bd123655d0ecc593a93593b11d67';assert not cfg.get('agents');assert not (ROOT/'.codex/config.toml').exists()
obs=keep('projector-rb-integrated-r6-oct20-native-settings.json',{'task':ref(TASKDIR/'task.json'),'task_revision':970,'actual_global_roster':{'tool':'collaboration.list_agents','result':{'agents':[{'agent_name':'/root','agent_status':'running'},{'agent_name':'/root/migration_manager_g5','agent_status':'running'},{'agent_name':'/root/migration_manager_g5/projector_impl','agent_status':'completed'},{'agent_name':'/root/migration_manager_g5/projector_senior','agent_status':'completed'}]}},'roster_scope':'Actual global return before material send, completed status objects normalized. Same RB omitted; no current completion inferred. Latest exact retained canonical native observation remains separately bound and changed references rehashed.','retained_reviewer_observation':a['observations'][-1],'capacity':4,'observed_active':2,'available_slots':2,'role':p['role'],'role_reads':'Both full current role files read; fresh catalog identical to exact prepared catalog. Suitable for rigorous current integrated-source scientific and nonvacuity review; fixed own namespace, no owner substitution.','settings':a['settings'],'safe_config_sha256':digest,'agents_overrides':cfg.get('agents',{}),'project_override':False,'inheritance':'Same original native instance, canonical verified inheritance and configured parent gpt-6-astra/high; no overrides or replacement.','observed_at':datetime.datetime.now(datetime.timezone.utc).isoformat()})
argv=[PYTHON,'-B','.agents/skills/agent-task/scripts/task_state.py','--project-root',str(ROOT),'--format','json','curator-awareness','--scope',p['fit']['writes'][0]]
r=subprocess.run(argv,capture_output=True,text=True);ar=keep('projector-rb-integrated-r6-oct20-awareness.json',{'argv':argv,'returncode':r.returncode,'stdout':r.stdout,'stderr':r.stderr});assert r.returncode==0
print(json.dumps({'settings':obs,'awareness':ar,'awareness_state':json.loads(r.stdout)['curator_awareness'],'context_count':len(p['context'])}),flush=True)
