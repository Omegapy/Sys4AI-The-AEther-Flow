"""Conditional same-IMPL acceptance packet. No Task event, wake or native call."""
from team import *
import argparse, datetime, sqlite3, tomllib
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'))
import orchestration_state as owner

def keep(name,value):
    p=BASE/name
    with p.open('x') as stream:json.dump(value,stream,indent=2);stream.write('\n')
    return ref(p)
def read(rr):
    assert set(rr)=={'path','sha256'} and ref(rr['path'])==rr,rr
    return json.loads((ROOT/rr['path']).read_bytes())
def refs(value):
    if isinstance(value,dict):
        if isinstance(value.get('path'),str) and isinstance(value.get('sha256'),str):
            yield {k:value[k] for k in ('path','sha256')}
        for child in value.values():yield from refs(child)
    elif isinstance(value,list):
        for child in value:yield from refs(child)
def completed(value):
    return value=='completed' or isinstance(value,dict) and set(value)=={'completed'}
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--review-artifact',required=True);ap.add_argument('--inspection',required=True);ap.add_argument('--terminal',required=True);ap.add_argument('--roster',required=True);ap.add_argument('--catalog',required=True);args=ap.parse_args()
    s=state();taskref=ref(TASKDIR/'task.json');o=s['orchestration'];st=o['subtasks']['FOUNDATIONS'];aid='G5-FOUNDATIONS-IMPL';a=o['assignments'][aid];rb=o['assignments']['G5-FOUNDATIONS-RB']
    assert s['status']=='open' and o['stage']=='active' and o['writer']=='/root/migration_manager_g5' and o['generation']==5
    assert st['round']==3 and st['baseline']['category']=='extra-complex' and len(st['baseline']['criteria'])==3 and len(st['baseline']['slots'])==6
    assert a['native_id']=='/root/migration_manager_g5/foundations_impl' and a['function']=='implementer'
    assert rb['native_id']=='/root/migration_manager_g5/foundations_rb' and rb['function']=='reviewer'
    for x in (a,rb):
        assert x['state']=='completed' and x['baseline']==st['digest'] and x['round']==3
        rc=x['observations'][-1]['receipt'];assert rc['tool']=='collaboration.list_agents'
        entries=[e for e in rc['result']['agents'] if e['agent_name']==x['native_id']]
        assert len(entries)==1 and completed(entries[0]['agent_status'])
    sy=owner.acceptance_current(o,'G5-ACCEPTANCE-FOUNDATIONS-R3',s,ROOT,TASKDIR);assert sy['synthesis_id']=='G5-SYNTHESIS-FOUNDATIONS-R3'
    rr=artifact_ref(args.review_artifact);review=read(rr);assert o['artifacts'][args.review_artifact]['assignment_id']==rb['assignment_id']
    ir=ref(args.inspection);iv=read(ir);assert iv['status']=='passed_current_integrated_review_only'
    tr=ref(args.terminal);terminal=read(tr);assert tr in list(refs(iv))
    matches=[r for r in refs(iv) if r['sha256']==rr['sha256']];assert matches
    for r in matches:assert ref(r['path'])==r and (ROOT/r['path']).read_bytes()==(ROOT/rr['path']).read_bytes()
    changes=rb['observations'][-1]['changes'];assert any(r['sha256']==rr['sha256'] for r in changes)
    assert terminal['actual_final_writer']['exit_code']==0 and terminal['writes_stopped'] and terminal['remaining_handles']==[]
    native=terminal['native_receipt'];assert native['tool']=='collaboration.list_agents'
    entries=[e for e in native['result']['agents'] if e['agent_name']==rb['native_id']];assert len(entries)==1 and completed(entries[0]['agent_status'])
    wr=ROOT/'Tasks/Task-full-lean-4-and-typst-migration-2026-10-10--66C3AADA/artifacts/orchestration/work/G5-FOUNDATIONS-RB/integrated-stage1'
    jr=ref(wr/'judgment-summary.json');assert jr['sha256']=='c79ffc2a89d31cc93825dada2fed7f44119bffb0463c9d8940d5198aa87077a0';j=read(jr)
    assert jr in list(refs(iv)) and j['mandatory_source_findings']==[] and j['decomposition_formal_leaves']==[]
    pr=artifact_ref('G5-FOUNDATIONS-IMPL-R3-STAGE1-RESULT');p=read(pr);assert pr['sha256']=='c1adf1d1e7654b5a688d7d9f7e984bebf4c402668f827365756629090e4242e9'
    ctx=read(p['logic_separate_review_context']);typed=read(p['logic_typed']);assert typed['full_environment_comparison']=='passed'
    assert len(ctx['theorem_exports'])==len(ctx['theorem_locators'])==8 and len(ctx['definition_locators'])==4
    leaves=list(j['leaves'].values());assert set(j['leaves'])=={'scientific_review','nonvacuity_review'}
    for r in leaves:
        v=read(r);assert v['owner']['binding']['assignment']==rb['assignment_id'] and v['owner']['binding']['actor']==rb['native_id']
        assert v['owner']['baseline']==st['digest'] and v['decision']=='approved' and v['recovery_claim'] is False
        assert v['target']==typed['target'] and v['exports']==ctx['theorem_exports']
        assert v['source_model']==read(typed['target'])['source_model']
        assert ref(v['owner']['admission']['path'])==v['owner']['admission']
    assert read(j['definition_correspondence'])['definition_locators']==ctx['definition_locators']
    assert len(p['sources'])==2 and len(p['native_operations'])==6
    for r in p['sources']:assert ref(r['path'])==r
    rosterref=ref(args.roster);roster=read(rosterref);assert roster['receipt']['tool']=='collaboration.list_agents'
    entries=roster['receipt']['result']['agents'];names=[e['agent_name'] for e in entries];assert len(set(names))==len(names)
    assert all(name in names for name in ['/root','/root/migration_manager_g5'])
    assert all(not completed(next(e['agent_status'] for e in entries if e['agent_name']==name)) for name in ['/root','/root/migration_manager_g5'])
    age=(datetime.datetime.now(datetime.timezone.utc)-datetime.datetime.fromisoformat(roster['observed_at'])).total_seconds();assert 0<=age<=180 and roster['total_slots']==4
    active=sum(not completed(e['agent_status']) for e in entries);available=4-active;assert available>0
    for native_id in (a['native_id'],rb['native_id']):
        current=[e for e in entries if e['agent_name']==native_id];assert not current or completed(current[0]['agent_status'])
    cr=ref(args.catalog);cat=read(cr);assert cat['index_status']=='current' and not cat['invalid_roles']
    role=copy.deepcopy(a['role']);role['catalog']=cr;chosen=next(x for x in cat['valid_roles'] if x['name']==role['name'])
    for pk,hk,ck in [('agents_path','agents_sha256','agents_file'),('role_path','role_sha256','role_file')]:
        assert role[pk]==chosen[ck] and ref(role[pk])['sha256']==role[hk]==chosen[hk]
    con=sqlite3.connect('file:/Users/alex.omegapy/.codex/state_5.sqlite?mode=ro',uri=True);con.row_factory=sqlite3.Row
    rows=[dict(con.execute('SELECT id,source,model,reasoning_effort FROM threads WHERE id=?',(i,)).fetchone()) for i in ['01a12668-55c4-7ab3-a040-31cc870dd8b3','01a12735-fd3b-72c0-9878-0ae247bda68b']]
    found=con.execute("SELECT id,source,model,reasoning_effort FROM threads WHERE json_valid(source) AND json_extract(source,'$.subagent.thread_spawn.agent_path')=?",(a['native_id'],)).fetchall();assert len(found)==1;rows.append(dict(found[0]));con.close()
    assert all(r['model']=='gpt-6-astra' and r['reasoning_effort']=='xhigh' for r in rows)
    link=json.loads(rows[-1]['source'])['subagent']['thread_spawn'];assert link['parent_thread_id']==rows[1]['id'] and link['agent_path']==a['native_id'] and link['depth']==2
    cfg=pathlib.Path('/Users/alex.omegapy/.codex/config.toml').read_bytes();config=tomllib.loads(cfg.decode());agents=config.get('agents',{})
    assert agents.get('default_subagent_model') is None and agents.get('default_subagent_reasoning_effort') is None and not any(isinstance(v,dict) and v.get('config_file') for v in agents.values()) and not (ROOT/'.codex/config.toml').exists()
    settings=keep('foundations-impl-stage1-acceptance-settings.json',{'observed_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'rows':rows,'actual_model':'gpt-6-astra','actual_effort':'xhigh','config_sha256':hashlib.sha256(cfg).hexdigest(),'subagent_overrides':False,'global_default_context_only':{'model':config.get('model'),'effort':config.get('model_reasoning_effort')},'continuation':'Same original native without override; fresh direct equality or verified runtime inheritance before substantive work.'})
    oldrefs=[r for r in a['context'] if r['path'].endswith('/contract-G5-FOUNDATIONS-IMPL-round3-stage1.json')];assert len(oldrefs)==1;old=read(oldrefs[0])
    assert old['criteria']==st['baseline']['criteria'] and old['baseline']==baseline_ref('FOUNDATIONS')
    prep=ref(BASE/'foundations-impl-stage1-acceptance-conditional-instructions.md');assert prep['sha256']=='441226029d012309eb17e9b66900e2c668e94c4ec0a4cf5fb222b360b41c40d1'
    text=(ROOT/prep['path']).read_text();parts=text.split('\n\n');assert parts[1].startswith('This is preparation only.')
    parts[1]='The same distinct G5-FOUNDATIONS-RB is actually stopped and its reviewed current integrated packet is registered as '+args.review_artifact+' SHA256 '+rr['sha256']+'. Exact independent Logic judgment '+jr['sha256']+' and its two real leaves have passed manager final inspection. Decomposition retains its precise typed-reader gap. Same G5-FOUNDATIONS-IMPL continues only after exact input commitment, required reads, current admission/checkpoints and a NEW substantive release. No favorable future public acceptance is inferred.'
    ip=BASE/'foundations-impl-stage1-acceptance-instructions.md'
    with ip.open('x') as stream:stream.write('\n\n'.join(parts))
    syref=artifact_ref(sy['artifact_id']);syn=read(syref)
    extras=[settings,syref,syn['selected_proposal'],syn['selected_implementer_contract'],syn['target_premise_addendum'],syn['material_dispositions'],oldrefs[0],pr,p['logic_typed'],p['logic_separate_review_context'],p['decomposition_typed_refusal'],*p['sources'],p['declaration_mapping'],rr,ir,tr,jr,*leaves,j['definition_correspondence'],j['scientific_source_review'],prep,ref(ip),ref(BASE/'foundations-target-r1-manager-adoption.json')]
    unique={}
    for r in extras:
        assert ref(r['path'])==r and (ROOT/r['path']).stat().st_size<=250000
        assert r['path'] not in unique or unique[r['path']]==r;unique[r['path']]=r
    work='Verification/aether-lean-typst-migration/'+TASK+'/work/'+aid
    assert a['fit']['writes']==old['writes'] and work in old['writes']
    c=copy.deepcopy(old);c.update(role=role,baseline=baseline_ref('FOUNDATIONS'),inputs=st['baseline']['inputs'],additional_context=list(unique.values()),writes=[work],protected=list(dict.fromkeys(old['protected']+[r['path'] for r in p['sources']])),instructions='\n\n'.join(parts),perspective='Same original implementer assembles eligible Logic public acceptance using actual distinct RB leaves, with canonical sources protected and all individual later duties preserved.',deliverable='Immutable finite Logic acceptance and four-definition statement correspondence, exact current preservation/resource/terminal evidence and precise remaining component obligations.',stop='Stop after finite current acceptance/preservation handoff or concrete refusal; no canonical source or shared tooling change and no invented Decomposition acceptance.')
    cp=keep('contract-G5-FOUNDATIONS-IMPL-stage1-acceptance.json',c);fit=copy.deepcopy(a['fit']);fit.update(writes=[work],rationale=c['perspective'],deliverable=c['deliverable'],stop=c['stop'])
    prepared=keep('foundations-impl-stage1-acceptance-prepared.json',{'assignment_id':aid,'role':role,'fit':fit,'runtime':{'tools':['spawn_agent','list_agents','send_message','followup_task','interrupt_agent'],'depth':3,'available_slots':available,'evidence':[settings,rosterref,cr]},'context':[baseline_ref('FOUNDATIONS'),*st['baseline']['inputs'],*unique.values(),cp],'reason':'Actual stopped independent review enables eligible same-implementer public acceptance; exact message before material input commitment/followup and fresh reads/admission/release remain.'})
    assert ref(TASKDIR/'task.json')==taskref and state()==s
    print(json.dumps({'contract':cp,'instructions':ref(ip),'prepared':prepared,'status':'preparation_only'}),flush=True)
if __name__=='__main__':main()
