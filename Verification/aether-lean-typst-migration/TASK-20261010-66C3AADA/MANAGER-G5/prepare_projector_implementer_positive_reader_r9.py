"""Conditional exact accepted-synthesis handoff preparation; no event or dispatch."""
from team import *
import datetime,sqlite3,tomllib
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'))
import orchestration_state as owner

def keep(name,value):
 p=BASE/name
 with p.open('x') as f:json.dump(value,f,indent=2);f.write('\n')
 return ref(p)
def completed(value):return value=='completed' or isinstance(value,dict) and set(value)=={'completed'}

def main():
 task_before=ref(TASKDIR/'task.json');s=state();o=s['orchestration'];st=o['subtasks']['PROJECTOR'];aid='G5-PROJECTOR-IMPL';a=o['assignments'][aid]
 assert o['writer']=='/root/migration_manager_g5' and o['stage']=='active' and o['generation']==5
 assert st['round']==9 and st['baseline']['category']=='extra-complex' and len(st['baseline']['criteria'])==3 and len(st['baseline']['slots'])==6
 acceptance_id='G5-ACCEPTANCE-PROJECTOR-R9';sy=owner.acceptance_current(o,acceptance_id,s,ROOT,TASKDIR)
 assert sy['assignment_id']=='G5-PROJECTOR-SEN' and sy['round']==9
 assert set(sy['candidate_ids'])=={'G5-CANDIDATE-PROJECTOR-A-R9','G5-CANDIDATE-PROJECTOR-B-R9'}
 assert set(sy['review_ids'])=={'G5-REVIEW-PROJECTOR-A-R9','G5-REVIEW-PROJECTOR-B-R9'}
 assert a['state']=='completed' and a['native_id']=='/root/migration_manager_g5/projector_impl' and a['function']=='implementer'
 prefix='projector-IMPL-positive-reader-round9-';roster_ref=ref(BASE/(prefix+'native-roster.json'));roster=json.loads((ROOT/roster_ref['path']).read_bytes())
 assert roster['receipt']['tool']=='collaboration.list_agents';entries=roster['receipt']['result']['agents']
 age=(datetime.datetime.now(datetime.timezone.utc)-datetime.datetime.fromisoformat(roster['observed_at'])).total_seconds();assert 0<=age<=180
 assert len({x['agent_name'] for x in entries})==len(entries)
 assert {'/root','/root/migration_manager_g5'} <= {x['agent_name'] for x in entries if not completed(x['agent_status'])}
 active=sum(not completed(x['agent_status']) for x in entries);assert roster['total_slots']==4 and roster['available_slots']==4-active>0
 retained=[]
 for check_id in ['G5-PROJECTOR-A','G5-PROJECTOR-B','G5-PROJECTOR-RA','G5-PROJECTOR-RB','G5-PROJECTOR-SEN',aid]:
  ca=o['assignments'][check_id];assert ca['state']=='completed' and ca['observations'];receipt=ca['observations'][-1]['receipt'];assert receipt['tool']=='collaboration.list_agents'
  rr=[x for x in receipt['result']['agents'] if x['agent_name']==ca['native_id']];assert len(rr)==1 and completed(rr[0]['agent_status'])
  live=[x for x in entries if x['agent_name']==ca['native_id']];assert not live or len(live)==1 and completed(live[0]['agent_status'])
  if check_id!=aid:assert ca['round']==9 and ca['baseline']==st['digest']
  retained.append({'assignment_id':check_id,'native_id':ca['native_id'],'receipt':copy.deepcopy(receipt)})
 retained_ref=keep(prefix+'retained-terminal-receipts.json',retained)
 con=sqlite3.connect('file:/Users/alex.omegapy/.codex/state_5.sqlite?mode=ro',uri=True);con.row_factory=sqlite3.Row
 rows=[dict(con.execute('SELECT id,source,model,reasoning_effort FROM threads WHERE id=?',(i,)).fetchone()) for i in ['01a12668-55c4-7ab3-a040-31cc870dd8b3','01a12735-fd3b-72c0-9878-0ae247bda68b']]
 found=con.execute("SELECT id,source,model,reasoning_effort FROM threads WHERE json_valid(source) AND json_extract(source,'$.subagent.thread_spawn.agent_path')=?",(a['native_id'],)).fetchall();assert len(found)==1;rows.append(dict(found[0]));con.close()
 assert all(x['model']=='gpt-6-astra' and x['reasoning_effort']=='xhigh' for x in rows)
 native=json.loads(rows[-1]['source'])['subagent']['thread_spawn'];assert native['parent_thread_id']==rows[1]['id'] and native['agent_path']==a['native_id'] and native['depth']==2
 cfg=pathlib.Path('/Users/alex.omegapy/.codex/config.toml');raw=cfg.read_bytes();settings=tomllib.loads(raw.decode());agents=settings.get('agents',{})
 assert agents.get('default_subagent_model') is None and agents.get('default_subagent_reasoning_effort') is None and not any(isinstance(v,dict) and v.get('config_file') for v in agents.values()) and not (ROOT/'.codex/config.toml').exists()
 settings_ref=keep(prefix+'native-settings.json',{'at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'rows':rows,'model':'gpt-6-astra','effort':'xhigh','config_sha256':hashlib.sha256(raw).hexdigest(),'overrides':False,'global_default':{'model':settings.get('model'),'effort':settings.get('model_reasoning_effort')},'scope':'Actual current native registry equality and fresh capacity; absent handles use exact genuine retained canonical terminal receipts. No rollout payload recovery.'})
 run=subprocess.run([PYTHON,'-B','.agents/skills/manage-subagent-roles/scripts/role_catalog.py','--repo-root',str(ROOT),'list','--format','json'],capture_output=True,text=True);assert run.returncode==0 and not run.stderr
 cat=json.loads(run.stdout);assert cat['index_status']=='current' and not cat['invalid_roles'];cr=keep(prefix+'catalog.json',cat);role=copy.deepcopy(a['role']);role['catalog']=cr;chosen=next(x for x in cat['valid_roles'] if x['name']==role['name'])
 for pk,hk,fk in [('agents_path','agents_sha256','agents_file'),('role_path','role_sha256','role_file')]:assert chosen['valid'] and role[pk]==chosen[fk] and ref(role[pk])['sha256']==role[hk]==chosen[hk]
 work='Verification/aether-lean-typst-migration/'+TASK+'/work/'+aid;assert a['fit']['writes']==[work] and work in st['baseline']['writes']
 policy=json.loads((ROOT/artifact_ref('G5-POLICY-PROJECTOR')['path']).read_bytes());assert policy['participants'][aid]['namespace']==work+'/collaboration'
 sr=artifact_ref(sy['artifact_id']);sv=json.loads((ROOT/sr['path']).read_bytes());canonical=ref('aether-flow-ontology/lean/AEtherFlow/GRBenchmark/RestSpace.lean')
 assert canonical['sha256']=='f4d497498c00c2e56772f1a985a9ffaaaab91e86010407d07cd21f6ba7f326da'
 assert sv['selection']['canonical_source']==canonical and sv['selection']['source']['sha256']==canonical['sha256']
 inspection=ref(BASE/'projector-senior-reader-r9-final-inspection.json');iv=json.loads((ROOT/inspection['path']).read_bytes());assert iv['status']=='passed' and iv['synthesis']['sha256']==sr['sha256'] and ref(iv['synthesis']['path'])==iv['synthesis'] and (ROOT/iv['synthesis']['path']).read_bytes()==(ROOT/sr['path']).read_bytes()
 prep=BASE/'projector-implementer-positive-reader-round9-conditional-instructions.md';assert ref(prep)['sha256']=='603567656ee4f3fa9a4c9d9afc5e04faedfa291d52177fa76d7f1a5017a22ccb'
 paragraphs=prep.read_text().split('\n\n');assert paragraphs[1].startswith('This is conditional preparation, not an assignment or release.')
 paragraphs[1]='The manager has genuinely accepted '+acceptance_id+' from '+sy['synthesis_id']+'. The exact current accepted synthesis and manager inspection are supplied. Continue the same distinct G5-PROJECTOR-IMPL only through current material-input, read/admission/checkpoint and NEW substantive release gates. All six functions and three original criteria remain. This first stage ends at the genuine current integrated positive typed/public handoff with exact retained native applicability, with every helper/write stopped before final RB review and later formal acceptance.'
 instructions='\n\n'.join(paragraphs);ip=BASE/'projector-implementer-positive-reader-round9-instructions.md'
 with ip.open('x') as f:f.write(instructions)
 prior=artifact_ref('G5-PROJECTOR-IMPL-R8-RESULT');assert ref(prior['path'])==prior
 old=json.loads((ROOT/prior['path']).read_bytes())['result'];assert ref(old['path'])==old
 history=json.loads((ROOT/old['path']).read_bytes());assert history['round']==8
 extra=[settings_ref,sr,inspection,prior,old,artifact_ref('G5-PROJECTOR-IMPL-R8-POSITIVE'),history['positive_stage'],history['positive_formal'],history['resources'],*history['negatives'],history['final_temporary'],ref(prep),ref(ip)]
 for rr in [*st['baseline']['inputs'],*extra]:assert ref(rr['path'])==rr
 prior_contracts=[r for r in a['context'] if r['path']==str((BASE/'contract-G5-PROJECTOR-IMPL-final-four-module-round8.json').relative_to(ROOT))]
 assert len(prior_contracts)==1 and ref(prior_contracts[0]['path'])==prior_contracts[0]
 contract=json.loads((ROOT/prior_contracts[0]['path']).read_bytes())
 contract.update(role=role,baseline=baseline_ref('PROJECTOR'),inputs=st['baseline']['inputs'],additional_context=extra,round=9,objective=st['baseline']['objective'],criteria=st['baseline']['criteria'],writes=[work],protected=list(dict.fromkeys([*st['baseline']['protected'],canonical['path'],'Research/Problems/observer-rest-projector'])),instructions=instructions,perspective='Same distinct original implementer renews affected current R13 typed/public integrated positive evidence under approved Target R11, preserving exact accepted canonical B bytes and authenticating all four original R8 Native R12 associations. Retained runs keep original attribution; only genuinely affected native bindings require new runs. Stop for genuine same RB integrated review.',deliverable='Immutable current integrated positive typed/public handoff with four complete authenticated Native R12 associations and exact retained/new invocation attribution, exact accepted source/model/types, full closure and current resource observations, preserved history, three criterion limits and actual terminal stop.',stop='Current positive typed/public handoff and actual stop before genuine same RB integrated review or final formal publication; preserve any actual source/owner/interface/resource defect.')
 cp=keep('contract-G5-PROJECTOR-IMPL-positive-reader-round9.json',contract);fit=copy.deepcopy(a['fit']);fit.update(writes=[work],deliverable=contract['deliverable'],stop=contract['stop'],rationale=contract['perspective'])
 out=keep(prefix+'handoff-prepared.json',{'assignment_id':aid,'role':role,'fit':fit,'runtime':{'tools':['spawn_agent','list_agents','send_message','followup_task','interrupt_agent'],'depth':3,'available_slots':roster['available_slots'],'evidence':[settings_ref,roster_ref,retained_ref,cr]},'context':[baseline_ref('PROJECTOR'),*st['baseline']['inputs'],*extra,cp],'reason':'Actual accepted current R9 synthesis and same stopped implementer; material message before input commit and followup, exact source preserved, genuinely affected current typed/public evidence and later independent review required; unchanged native evidence is retained with exact applicability. Fresh full paired-role reads remain manager pre-event duty.'})
 assert state()==s and ref(TASKDIR/'task.json')==task_before;print(json.dumps({'contract':cp,'prepared':out,'instructions':ref(ip),'acceptance':acceptance_id,'writes':[work]}),flush=True)
if __name__=='__main__':main()
