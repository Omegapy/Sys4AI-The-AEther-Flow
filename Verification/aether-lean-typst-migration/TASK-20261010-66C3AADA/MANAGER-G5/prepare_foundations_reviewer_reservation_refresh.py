"""Refresh only actual capacity/role/settings metadata after zero reservation commits."""
from team import *
import datetime
import sqlite3
import tomllib

assert state()['revision'] == 1385
assert ref(TASKDIR/'task.json')['sha256'] == '511a9dd57d1c72185345f8599f47296502c95168880c5a415e23fe17c3ead52f'
roster_path = BASE/'foundations-reviewers-round3-refreshed-native-roster.json'
roster = json.loads(roster_path.read_bytes())
assert roster['receipt']['tool']=='collaboration.list_agents'
entries=roster['receipt']['result']['agents']
assert len({row['agent_name'] for row in entries})==len(entries)
assert all(next(row for row in entries if row['agent_name']==name)['agent_status']=='running' for name in ('/root','/root/migration_manager_g5'))
assert roster['total_slots']==4 and sum(row['agent_status']=='running' for row in entries)==2 and roster['available_slots']==2
assert 0 <= (datetime.datetime.now(datetime.timezone.utc)-datetime.datetime.fromisoformat(roster['observed_at'])).total_seconds() <= 180
failure_path=BASE/'native-reader-stage-foundations-RA-round3-reserve-execution.json'
assert ref(failure_path)['sha256']=='b1f31d8527baa1fdda245da841d44adbabab4ec779f89f754ede2a979d11d415'
failure=json.loads(failure_path.read_bytes());out=json.loads(failure['stdout'])
assert failure['returncode']==2 and out['mutated'] is False and out['recovery_required'] is False
assert [row['code'] for row in out['errors']]==['guard_timeout']
database=pathlib.Path('/Users/alex.omegapy/.codex/state_5.sqlite')
con=sqlite3.connect(database.as_uri()+'?mode=ro',uri=True);con.row_factory=sqlite3.Row
rows=[dict(con.execute('SELECT id,source,model,reasoning_effort FROM threads WHERE id=?',(tid,)).fetchone()) for tid in ('01a12668-55c4-7ab3-a040-31cc870dd8b3','01a12735-fd3b-72c0-9878-0ae247bda68b')];con.close()
assert all(row['model']=='gpt-6-astra' and row['reasoning_effort']=='xhigh' for row in rows)
assert json.loads(rows[1]['source'])['subagent']['thread_spawn']['parent_thread_id']==rows[0]['id']
cfgpath=pathlib.Path('/Users/alex.omegapy/.codex/config.toml');cfg=tomllib.loads(cfgpath.read_text());agents=cfg.get('agents',{})
assert agents.get('default_subagent_model') is None and agents.get('default_subagent_reasoning_effort') is None
assert not any(isinstance(value,dict) and value.get('config_file') for value in agents.values()) and not (ROOT/'.codex/config.toml').exists()
def keep(name,value):
 p=BASE/name
 with p.open('x') as f:json.dump(value,f,indent=2);f.write('\n')
 return ref(p)
refresh=keep('foundations-reviewers-round3-fresh-settings-observation.json',{'rows':rows,'config_sha256':hashlib.sha256(cfgpath.read_bytes()).hexdigest(),'agent_overrides':{},'inheritance':'Actual root/G5 equality and unchanged full-history native inheritance; no override.','at':datetime.datetime.now(datetime.timezone.utc).isoformat()})
prepared_refs=[]
for letter in ('A','B'):
 aid='G5-FOUNDATIONS-R'+letter
 assert aid not in state()['orchestration']['assignments']
 oldpath=BASE/('foundations-R'+letter+'-round3-reservation-prepared.json');old=json.loads(oldpath.read_bytes());new=copy.deepcopy(old)
 run=subprocess.run([PYTHON,'-B','.agents/skills/manage-subagent-roles/scripts/role_catalog.py','--repo-root',str(ROOT),'list','--format','json'],capture_output=True,text=True)
 assert run.returncode==0 and not run.stderr
 cat=json.loads(run.stdout);assert cat['index_status']=='current' and not cat['invalid_roles']
 selected=next(row for row in cat['valid_roles'] if row['name']==new['data']['role']['name'])
 for key in ('agents_sha256','role_sha256'):assert selected[key]==new['data']['role'][key]
 oldcatalog=ROOT/new['data']['role']['catalog']['path'];assert json.loads(oldcatalog.read_bytes())==cat
 role_observation=keep('foundations-R'+letter+'-round3-refreshed-role-catalog-observation.json',{'actual_exit_code':run.returncode,'at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'exact_catalog_equal_to':ref(oldcatalog),'selected_role':new['data']['role'],'retained_pair_reads':'Exact complete prior paired reads remain current; no changed bytes.'})
 oldroster=ref(BASE/('foundations-R'+letter+'-round3-native-roster.json'))
 assert oldroster in new['data']['runtime']['evidence']
 new['data']['runtime']['evidence']=[ref(roster_path) if item==oldroster else item for item in new['data']['runtime']['evidence']]+[refresh,role_observation]
 new['lineage']={'original':ref(oldpath),'zero_commit_failure':ref(failure_path),'input_comparison':ref(BASE/'guard-r1385-reservation-input-comparison.json'),'changes':'Only refreshed exact current capacity/settings/role observation references in manager runtime evidence. Contract, role, fit, baseline, assigned candidate and worker context are byte-unchanged.'}
 for key in old['data']:
  if key!='runtime':assert new['data'][key]==old['data'][key]
 for item in new['data']['context']+new['data']['runtime']['evidence']:assert ref(item['path'])==item
 prepared_refs.append(keep('foundations-R'+letter+'-round3-reservation-prepared-refresh.json',new))
print(json.dumps({'status':'fresh_unchanged_contract_reservation_material_only','prepared':prepared_refs,'task_revision':state()['revision']}),flush=True)
