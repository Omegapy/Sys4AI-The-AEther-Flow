"""Same stopped independent owner current-input handoff; no event or wake."""
from team import *
import datetime,sqlite3,tomllib
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'));import orchestration_state as owner
SID='FOUNDATIONS-TARGETS';AID='G5-FOUNDATIONS-TARGETS'
s=state();tr=ref(TASKDIR/'task.json');o=s['orchestration']
assert s['revision']==1587 and o['writer']=='/root/migration_manager_g5' and o['stage']=='active' and o['generation']==5
a=o['assignments'][AID];assert a['state']=='completed' and a['round']==1 and a['native_id']=='/root/migration_manager_g5/foundations_targets'
st=owner.current_subtask(o,SID,s,ROOT,TASKDIR);assert st['round']==2 and st['baseline']['category']=='generic'
for dep in st['baseline']['dependencies']:owner.verified_current(o,dep,s,ROOT,TASKDIR)
def load(p):return json.loads((ROOT/p).read_bytes())
def keep(n,v):
    p=BASE/n
    with p.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
    assert p.stat().st_size<=250000
    return ref(p)
roster_ref=ref(BASE/'foundations-target-reader-round2-input-native-roster.json');roster=load(roster_ref['path'])
age=(datetime.datetime.now(datetime.timezone.utc)-datetime.datetime.fromisoformat(roster['observed_at'])).total_seconds();assert 0<=age<=300
rows=roster['receipt']['result']['agents'];assert roster['receipt']['tool']=='collaboration.list_agents'
assert len({r['agent_name'] for r in rows})==len(rows)
for who in ['/root','/root/migration_manager_g5']:assert [r['agent_status'] for r in rows if r['agent_name']==who]==['running']
active=sum(r['agent_status']!='completed' for r in rows);assert active==roster['observed_active']==2 and roster['total_slots']==4
assert roster['available_slots']==4-active>0
prior_settings=load(BASE/'foundations-target-reader-round2-current-native-settings.json')
assert prior_settings['retained_actual_completion']==a['observations'][-1]
db=pathlib.Path('/Users/alex.omegapy/.codex/state_5.sqlite');con=sqlite3.connect(db.as_uri()+'?mode=ro',uri=True);con.row_factory=sqlite3.Row
ids=['01a12668-55c4-7ab3-a040-31cc870dd8b3','01a12735-fd3b-72c0-9878-0ae247bda68b','01a17a50-1065-7c03-89ac-3992c05ee49c']
actual=[dict(con.execute('SELECT id,source,model,reasoning_effort FROM threads WHERE id=?',(tid,)).fetchone()) for tid in ids];con.close()
assert all(r['model']=='gpt-6-astra' and r['reasoning_effort']=='xhigh' for r in actual)
for row,parent,path in [(actual[1],ids[0],o['writer']),(actual[2],ids[1],a['native_id'])]:
    spawn=json.loads(row['source'])['subagent']['thread_spawn'];assert spawn['parent_thread_id']==parent and spawn['agent_path']==path
raw=pathlib.Path('/Users/alex.omegapy/.codex/config.toml').read_bytes();cfg=tomllib.loads(raw.decode());agents=cfg.get('agents',{})
assert agents.get('default_subagent_model') is None and agents.get('default_subagent_reasoning_effort') is None
assert not any(isinstance(v,dict) and v.get('config_file') for v in agents.values()) and not (ROOT/'.codex/config.toml').exists()
manager_settings=keep('foundations-target-reader-round2-input-manager-settings.json',{'observed_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'task':tr,'task_revision':1587,'actual_native_rows':actual,'same_native':a['native_id'],'safe_config_sha256':hashlib.sha256(raw).hexdigest(),'global_defaults':{'model':cfg.get('model'),'effort':cfg.get('model_reasoning_effort')},'overrides':False,'retained_completion':a['observations'][-1],'roster':roster_ref,'capacity':4,'available_slots':4-active,'scope':'Manager native metadata only. Same existing original identities/effective settings; no raw worker requirement to expand full roster or embedded final text.'})
settings=keep('foundations-target-reader-round2-worker-settings.json',{'same_native':a['native_id'],'thread_id':ids[2],'parent_thread_id':ids[1],'actual_model':'gpt-6-astra','actual_effort':'xhigh','overrides':False,'global_defaults':{'model':cfg.get('model'),'effort':cfg.get('model_reasoning_effort')},'safe_config_sha256':hashlib.sha256(raw).hexdigest(),'actual_parent_model_effort_equal':True,'canonical_settings':a['settings'],'prior_actual_status':'completed','manager_evidence_sha256':manager_settings['sha256'],'scope':'Metadata-only projection of actual current registry and original retained terminal. Not a producer admission or live scientific source; global default is distinct from effective inherited settings.'})
run=subprocess.run([PYTHON,'-B','.agents/skills/manage-subagent-roles/scripts/role_catalog.py','--repo-root',str(ROOT),'list','--format','json'],capture_output=True,text=True)
assert run.returncode==0 and not run.stderr;cat=json.loads(run.stdout);assert cat['index_status']=='current' and not cat['invalid_roles']
chosen=next(r for r in cat['valid_roles'] if r['name']=='physics-mathematics-researcher');assert chosen['valid']
catalog=keep('foundations-target-reader-round2-input-catalog.json',cat)
rr=ref(BASE/'foundations-target-reader-round2-role-read-observation.json');read=load(rr['path'])
for key,rkey in [('agents_sha256','agents'),('role_sha256','role')]:assert read[rkey]['sha256']==chosen[key]==ref(read[rkey]['path'])['sha256']
role={'name':chosen['name'],'agents_path':chosen['agents_file'],'role_path':chosen['role_file'],'agents_sha256':chosen['agents_sha256'],'role_sha256':chosen['role_sha256'],'catalog':catalog}
previous=[r for r in a['context'] if r['path'].endswith('/contract-G5-FOUNDATIONS-TARGETS-round1.json')]
assert len(previous)==1 and ref(previous[0]['path'])==previous[0]
prior=load(previous[0]['path']);bl=st['baseline'];work=bl['writes'][0]
assert bl['writes']==prior['writes']==['Verification/aether-lean-typst-migration/'+TASK+'/work/'+AID]
assert bl['criteria']==prior['criteria'] and bl['protected']==prior['protected']
packet_ref=ref(BASE/'inputs-G5-FOUNDATIONS-TARGETS-reader-round2.json');packet=load(packet_ref['path'])
assert packet_ref in bl['inputs'] and len(packet['selected_inputs'])==255
for r in packet['selected_inputs']:assert ref(r['path'])==r
ir=ref(BASE/'foundations-target-reader-round2-instructions.md');assert ir['sha256']=='5b3800dcf65a3cb79bcdd93467fd4c266293d7e85bfbf33afbbb0b0546c64612'
context=[baseline_ref(SID),*bl['inputs'],settings,rr,previous[0],artifact_ref('G5-FOUNDATIONS-TARGETS-R1-RESULT'),artifact_ref('G5-FOUNDATIONS-TARGETS-R1-ADOPTION'),artifact_ref('G5-FOUNDATIONS-IMPL-R3-LOGIC-ACCEPTANCE'),artifact_ref('G5-FOUNDATIONS-RB-INTEGRATED-STAGE1-REVIEW')]
context=list({(r['path'],r['sha256']):r for r in context}.values())
reads=prior['reads']
assert all(any(r['path']==p or r['path'].startswith(p.rstrip('/')+'/') for p in reads) for r in context)
c=copy.deepcopy(prior)
c.update(round=2,role=role,baseline=baseline_ref(SID),inputs=bl['inputs'],additional_context=[settings,rr,previous[0],*context[-4:]],instructions=(ROOT/ir['path']).read_text(),first_release='Required reads only after actual same-owner assignment.inputs and followup. Preserve personal prior reads with exact identity/coverage; current acknowledgement commitment, actual public admission/checkpoints and NEW substantive release precede target/native work.',scope='Same original independent Foundations target function. Historical R3 scientific specification is retained, not current acceptance/lease; genuine upstream current prerequisites and new own admission govern. No original six-function replacement, canonical target approval or installed/Task/Plan/Git/shared-store writes.')
for key in ['task_id','execution_id','generation','assignment_id','subtask','slot','function','objective','reads','writes','protected','criteria','deliverable','stop','required_reads']:assert c[key]==prior[key]
cr=keep('contract-G5-FOUNDATIONS-TARGETS-reader-round2.json',c);context.append(cr)
fit=copy.deepcopy(a['fit']);assert fit['writes']==[work]
runtime={'tools':['list_agents','send_message','followup_task','interrupt_agent'],'depth':3,'available_slots':4-active,'evidence':[manager_settings,roster_ref,catalog,rr]}
data={'assignment_id':AID,'role':role,'fit':fit,'runtime':runtime,'context':context,'reason':'Same actual completed target owner current material continuation after original R2 definition. Exact historical accepted R3 specification/prior target/implementation/review retained with honest limits; current reader/upstream Corpus inputs and all original criteria bound. No new agent or setting override.'}
owner.validate_event_data('assignment.inputs',data)
out=keep('foundations-target-reader-round2-handoff-prepared.json',{'kind':'assignment.inputs','data':data,'contract':cr,'task':tr,'task_revision':1587,'same_native':a['native_id'],'previous_own_contract':previous[0],'worker_settings':settings,'manager_settings':manager_settings,'original_criteria_fields_preserved':True,'scope':'Preparation only. Exact non-waking material notice, committed inputs, same-original followup and current read/admission/new release remain.'})
assert ref(TASKDIR/'task.json')==tr
print(json.dumps({'prepared':out,'contract':cr,'context_refs':len(context),'revision':1587,'same_native':a['native_id']}),flush=True)
