"""Prepare a reservation request only after real current mapped passes. No Task writes or native launch."""
from team import *
import tomllib
sid='CORPUS-INVENTORY';aid='G5-CORPUS-SEN';slot='SEN'
s=state();o=s['orchestration'];assert s['status']=='open' and o['stage']=='active' and o['writer']=='/root/migration_manager_g5' and o['generation']==5 and aid not in o['assignments']
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'));import orchestration_state as owner
st=owner.current_subtask(o,sid,s,ROOT,TASKDIR);bl=st['baseline'];assert bl['category']=='extra-complex' and st['round']==1
assert {x['slot'] for x in bl['slots']}=={'A','B','RA','RB','SEN','IMPL'}
cids=owner.candidate_set(o,sid,s,ROOT,TASKDIR);rids=owner.review_set(o,sid,cids,ROOT,TASKDIR);assert len(cids)==len(rids)==2
observation_path=BASE/'corpus-native-observation-SEN.json';observation=json.loads(observation_path.read_bytes());assert observation['tool']=='collaboration.list_agents' and observation['available_slots']>0
roster=observation['result']['agents'];retained=[]
for prior in ('A','B','RA','RB'):
 a=o['assignments']['G5-CORPUS-'+prior];assert a['state']=='completed' and a['observations']
 rows=[x for x in roster if x['agent_name']==a['native_id']];assert len(rows)<=1
 if rows:status=rows[0]['agent_status']
 else:
  rr=observation['retained_terminal_observations'][a['assignment_id']];assert ref(rr['path'])==rr;receipt=json.loads((ROOT/rr['path']).read_bytes())['receipt'];assert receipt==a['observations'][-1]['receipt'] and receipt['tool']=='collaboration.list_agents'
  status=next(x['agent_status'] for x in receipt['result']['agents'] if x['agent_name']==a['native_id']);retained.append(rr)
 assert status=='completed' or isinstance(status,dict) and 'completed' in status
config=pathlib.Path('/Users/alex.omegapy/.codex/config.toml');raw=config.read_bytes();ag=tomllib.loads(raw.decode()).get('agents',{})
assert ag.get('default_subagent_model') is None and ag.get('default_subagent_reasoning_effort') is None
assert not any(isinstance(v,dict) and v.get('config_file') for v in ag.values()) and not (ROOT/'.codex/config.toml').exists()
def exclusive(name,value):
 p=BASE/name
 with p.open('x') as f:json.dump(value,f,indent=2);f.write('\n')
 return ref(str(p.relative_to(ROOT)))
run=subprocess.run([PYTHON,'-B','.agents/skills/manage-subagent-roles/scripts/role_catalog.py','--repo-root','.','list','--format','json'],capture_output=True,text=True);assert run.returncode==0,run.stderr
cat=json.loads(run.stdout);assert cat['index_status']=='current' and not cat['invalid_roles'];r=next(x for x in cat['valid_roles'] if x['name']=='physics-mathematics-philosophy-researcher')
pair_read=json.loads((BASE/'corpus-senior-role-read-observation.json').read_bytes())
for pk,hk in [('agents_file','agents_sha256'),('role_file','role_sha256')]:
 assert ref(r[pk])['sha256']==r[hk] and pair_read[pk]==r[pk] and pair_read[hk]==r[hk]
assert pair_read['full_pair_read'] is True
instructions_path=BASE/'corpus-senior-instructions-preparation.md';instructions_ref=ref(str(instructions_path.relative_to(ROOT)));assert instructions_ref['sha256']=='f244f39aa7552e0a6bb07a5a0f6cf961e25daa5e48d2ad4f1fa19ef1e71b3caa'
context_path=BASE/'corpus-current-senior-context-r1.json';context=json.loads(context_path.read_bytes());assert set(context['candidate_ids'])==set(cids) and set(context['review_ids'])==set(rids) and context['baseline']==st['digest']
for rr in context['evidence']:assert ref(rr['path'])==rr
cr=exclusive('catalog-'+aid+'.json',cat);role={'name':r['name'],'agents_path':r['agents_file'],'role_path':r['role_file'],'agents_sha256':r['agents_sha256'],'role_sha256':r['role_sha256'],'catalog':cr}
inheritance=exclusive('corpus-inheritance-SEN.json',{'config_path':str(config),'config_sha256':hashlib.sha256(raw).hexdigest(),'default_subagent_model':None,'default_subagent_reasoning_effort':None,'custom_agent_config_file_entries':{},'project_config_exists':False,'native_observation':ref(str(observation_path.relative_to(ROOT))),'paired_read_observation':ref(str((BASE/'corpus-senior-role-read-observation.json').relative_to(ROOT))),'settings':o['settings'],'guarantee':'Full-history native fork inherits exact parent model/effort; omit overrides. Senior intentionally receives all current proposals/reviews/material findings, with no independent-solver claim.','capacity':{'total_slots':4,'available_slots':observation['available_slots']},'delegation':'Existing generation 5 manager delegation; no nested senior delegation.'})
extra=[artifact_ref(o['candidates'][cid]['artifact_id']) for cid in cids]+[artifact_ref(o['reviews'][rid]['findings']) for rid in rids]+[instructions_ref,ref(str(context_path.relative_to(ROOT))),inheritance]
for rr in extra+bl['inputs']:assert ref(rr['path'])==rr
work=str((TASKDIR/'artifacts/orchestration/work'/aid).relative_to(ROOT));rawreads=list(dict.fromkeys(bl['reads']+[work,str(BASE.relative_to(ROOT))]));reads=[p for p in rawreads if not any(p!=q and p.startswith(q.rstrip('/')+'/') for q in rawreads)]
perspective=next(x['perspective'] for x in bl['slots'] if x['slot']==slot);packet=json.loads((ROOT/next(x['path'] for x in bl['inputs'] if x['path'].endswith('inputs-G5-CORPUS.json'))).read_bytes())
contract={'task_id':TASK,'execution_id':'EXEC-LEAN-TYPST-20261010','generation':5,'assignment_id':aid,'subtask':sid,'slot':slot,'function':'senior','role':role,'baseline':baseline_ref(sid),'inputs':bl['inputs'],'additional_context':extra,'candidate_ids':cids,'review_ids':rids,'objective':bl['objective'],'perspective':perspective,'reads':reads,'writes':[work],'protected':bl['protected'],'criteria':bl['criteria'],'deliverable':'One coherent exact whole-corpus inventory/shared-home/packet synthesis with full two-candidate crosswalk, material dispositions, finite separate-implementer instructions and current native research_draft/all-page delivery.','stop':'Return complete attributable synthesis and all three criteria with actual terminal processes and stopped writes, or exact unresolved conflict/gate. No canonical map write.','required_reads':['SOUL.md','ROLE.md','SPECS.md',role['agents_path'],role['role_path'],'Policies/physics-research.md','Policies/physics-publication.md','.agents/skills/communication/SKILL.md','.agents/skills/communication-physics-writing/SKILL.md','.agents/skills/communication-physics-writing/references/lean-typst-publication.md','.agents/skills/collaborate/SKILL.md'],'instructions':instructions_path.read_text()+'\n\nCommon duties:\n'+packet['instructions'],'admission':'Required reads only after actual native receipt. Save/send accurate acknowledgement and remain in wait_agent for committed reads and admitted collaboration checkpoints before substantive work.','scope':'Only own fixed senior work root; preserve all sources and prior evidence. No canonical Task/map/role/knowledge/shared source/Git/external writes, no nested agent or model/effort override.'}
cp=exclusive('contract-'+aid+'.json',contract)
fit={'objective':bl['objective'],'capabilities':['Coherent full nine-paper mathematical/physical/ontological inventory synthesis','Exact semantic/source coverage, individual obligations and accountable shared homes','Versioned multi-candidate contribution/conflict disposition and bounded implementation specification'],'reads':reads,'writes':[work],'deliverable':contract['deliverable'],'tools':['exec_command','view_image'],'skills':['communication','communication-physics-writing','collaborate'],'authority':bl['authority'],'risk':'Omitted coverage, hidden discarded commitment, false proof credit, unowned obligation or stale evidence.','stop':contract['stop'],'rationale':perspective+' Combined role covers the inseparable mathematical, physical and interpretive decisions across all current candidates. Full current pair read; no role/title implies acceptance.'}
data={'assignment_id':aid,'subtask_id':sid,'slot':slot,'role':role,'fit':fit,'runtime':{'tools':['spawn_agent','list_agents','send_message','followup_task','interrupt_agent'],'depth':3,'available_slots':observation['available_slots'],'evidence':[inheritance,ref(str(observation_path.relative_to(ROOT))),*retained]},'settings':o['settings'],'context':[baseline_ref(sid),*bl['inputs'],*extra,cp]}
request=exclusive('corpus-reserve-SEN-request.json',{'label':'reserve-SEN','kind':'assignment.reserve','data':data,'summary':'Reserve distinct senior for the exact complete current corpus proposals and genuine mapped passes.','evidence':['Current installed candidate_set/review_set validate all required current versions. Actual prior owners reconciled; fresh catalog/full role pair/settings/capacity and exact inputs preserved.'],'next_step':'Actual native launch/receipt, required reads and current collaboration checkpoints precede senior synthesis; separate implementation remains later.'})
print(json.dumps({'contract':cp,'request':request,'candidate_ids':cids,'review_ids':rids,'task_revision':s['revision'],'canonical_mutations':0,'native_dispatches':0}),flush=True)
