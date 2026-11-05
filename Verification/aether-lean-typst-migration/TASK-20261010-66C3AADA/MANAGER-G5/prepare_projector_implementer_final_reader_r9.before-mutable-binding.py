"""Conditional same-IMPL final handoff. No Task event, wake or semantic/native call."""
from team import *
import argparse, datetime, sqlite3, tomllib
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'))
import orchestration_state as owner

def keep(name,value):
    p=BASE/name
    with p.open('x') as f:json.dump(value,f,indent=2);f.write('\n')
    return ref(p)

def read(r):
    assert ref(r['path'])==r,r
    return json.loads((ROOT/r['path']).read_bytes())

def references(v):
    if isinstance(v,dict):
        if set(v)=={'path','sha256'}:yield v
        else:
            for x in v.values():yield from references(x)
    elif isinstance(v,list):
        for x in v:yield from references(x)

def completed(value):
    return value=='completed' or isinstance(value,dict) and set(value)=={'completed'}

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--review-artifact',required=True);ap.add_argument('--inspection',required=True);ap.add_argument('--terminal-evidence',required=True);args=ap.parse_args()
    task_before=ref(TASKDIR/'task.json');s=state();o=s['orchestration'];st=o['subtasks']['PROJECTOR'];aid='G5-PROJECTOR-IMPL';a=o['assignments'][aid];rb=o['assignments']['G5-PROJECTOR-RB']
    assert s['status']=='open' and o['stage']=='active' and o['writer']=='/root/migration_manager_g5' and o['generation']==5
    assert st['round']==9 and st['baseline']['category']=='extra-complex' and len(st['baseline']['criteria'])==3 and len(st['baseline']['slots'])==6
    assert a['native_id']=='/root/migration_manager_g5/projector_impl' and a['function']=='implementer'
    assert rb['native_id']=='/root/migration_manager_g5/projector_rb' and rb['function']=='reviewer'
    acceptance='G5-ACCEPTANCE-PROJECTOR-R9';sy=owner.acceptance_current(o,acceptance,s,ROOT,TASKDIR)
    assert sy['round']==9 and sy['assignment_id']=='G5-PROJECTOR-SEN'
    registered=o['artifacts'][args.review_artifact];assert registered['assignment_id']=='G5-PROJECTOR-RB'
    rr=artifact_ref(args.review_artifact);review=read(rr)
    inspection=ref(args.inspection);iv=read(inspection);assert iv['status'].startswith('passed')
    inspected=[r for r in references(iv) if r['sha256']==rr['sha256']];assert inspected
    for r in inspected:
        assert ref(r['path'])==r and (ROOT/r['path']).read_bytes()==(ROOT/rr['path']).read_bytes()
    terminal_evidence=ref(args.terminal_evidence);read(terminal_evidence)
    assert terminal_evidence in list(references(iv))
    positive_terminal=artifact_ref('G5-PROJECTOR-IMPL-R9-POSITIVE');terminal=read(positive_terminal);pr=terminal['positive_handoff'];positive=read(pr)
    assert positive['acceptance']==acceptance and positive['synthesis']==artifact_ref(sy['artifact_id'])
    assert set(positive['runs'])=={'compile','export','trusted_lookup','replay'} and positive['qualification_reruns']==0
    assert positive['all_native_processes_terminal'] and not positive['remaining_native_processes']
    assert not positive['formal_acceptance_claimed'] and not positive['independent_reviews_authored']
    assert positive['owner']['baseline']==st['digest'] and positive['owner']['binding']['assignment']==aid
    assert positive['round']==9 and [x['criterion'] for x in positive['criteria']]==st['baseline']['criteria']
    assert positive['source']==ref('aether-flow-ontology/lean/AEtherFlow/GRBenchmark/RestSpace.lean')
    assert positive['source']['sha256']=='f4d497498c00c2e56772f1a985a9ffaaaab91e86010407d07cd21f6ba7f326da'
    reviews=[review['scientific_review'],review['nonvacuity_review']]
    for r in reviews:
        leaf=read(r)
        assert leaf['owner']['binding']['assignment']=='G5-PROJECTOR-RB' and leaf['owner']['binding']['actor']==rb['native_id']
        assert leaf['owner']['baseline']==st['digest'] and leaf['decision']=='approved' and not leaf['recovery_claim']
        assert leaf['target']==positive['target'] and leaf['source_model']==positive['source_model'] and leaf['exports']==positive['exports']
        assert ref(leaf['owner']['admission']['path'])==leaf['owner']['admission']
    prefix='projector-IMPL-final-reader-round9-';roster_ref=ref(BASE/(prefix+'native-roster.json'));roster=read(roster_ref)
    assert roster['receipt']['tool']=='collaboration.list_agents';entries=roster['receipt']['result']['agents']
    age=(datetime.datetime.now(datetime.timezone.utc)-datetime.datetime.fromisoformat(roster['observed_at'])).total_seconds();assert 0<=age<=180
    assert len({x['agent_name'] for x in entries})==len(entries)
    assert {'/root','/root/migration_manager_g5'} <= {x['agent_name'] for x in entries if not completed(x['agent_status'])}
    active=sum(not completed(x['agent_status']) for x in entries);assert roster['total_slots']==4 and roster['available_slots']==4-active>0
    retained=[]
    for check_id in ['G5-PROJECTOR-A','G5-PROJECTOR-B','G5-PROJECTOR-RA','G5-PROJECTOR-RB','G5-PROJECTOR-SEN',aid]:
        ca=o['assignments'][check_id];assert ca['state']=='completed' and ca['round']==9 and ca['baseline']==st['digest']
        receipt=ca['observations'][-1]['receipt'];assert receipt['tool']=='collaboration.list_agents'
        saved=[x for x in receipt['result']['agents'] if x['agent_name']==ca['native_id']];assert len(saved)==1 and completed(saved[0]['agent_status'])
        live=[x for x in entries if x['agent_name']==ca['native_id']];assert not live or len(live)==1 and completed(live[0]['agent_status'])
        retained.append({'assignment_id':check_id,'native_id':ca['native_id'],'receipt':copy.deepcopy(receipt)})
    changes=rb['observations'][-1]['changes'];matching=[r for r in changes if r['sha256']==rr['sha256']];assert matching
    for r in matching:assert ref(r['path'])==r and (ROOT/r['path']).read_bytes()==(ROOT/rr['path']).read_bytes()
    retained_ref=keep(prefix+'retained-terminal-receipts.json',retained)
    con=sqlite3.connect('file:/Users/alex.omegapy/.codex/state_5.sqlite?mode=ro',uri=True);con.row_factory=sqlite3.Row
    rows=[dict(con.execute('SELECT id,source,model,reasoning_effort FROM threads WHERE id=?',(i,)).fetchone()) for i in ['01a12668-55c4-7ab3-a040-31cc870dd8b3','01a12735-fd3b-72c0-9878-0ae247bda68b']]
    found=con.execute("SELECT id,source,model,reasoning_effort FROM threads WHERE json_valid(source) AND json_extract(source,'$.subagent.thread_spawn.agent_path')=?",(a['native_id'],)).fetchall();assert len(found)==1;rows.append(dict(found[0]));con.close()
    assert all(x['model']=='gpt-6-astra' and x['reasoning_effort']=='xhigh' for x in rows)
    native=json.loads(rows[-1]['source'])['subagent']['thread_spawn'];assert native['parent_thread_id']==rows[1]['id'] and native['agent_path']==a['native_id'] and native['depth']==2
    cfg=pathlib.Path('/Users/alex.omegapy/.codex/config.toml');raw=cfg.read_bytes();settings=tomllib.loads(raw.decode());agents=settings.get('agents',{})
    assert agents.get('default_subagent_model') is None and agents.get('default_subagent_reasoning_effort') is None and not any(isinstance(v,dict) and v.get('config_file') for v in agents.values()) and not (ROOT/'.codex/config.toml').exists()
    settings_ref=keep(prefix+'native-settings.json',{'at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'rows':rows,'model':'gpt-6-astra','effort':'xhigh','config_sha256':hashlib.sha256(raw).hexdigest(),'overrides':False,'global_default':{'model':settings.get('model'),'effort':settings.get('model_reasoning_effort')},'scope':'Current native settings equality and fresh capacity, with actual retained terminal receipts distinct from roster omission.'})
    run=subprocess.run([PYTHON,'-B','.agents/skills/manage-subagent-roles/scripts/role_catalog.py','--repo-root',str(ROOT),'list','--format','json'],capture_output=True,text=True);assert run.returncode==0 and not run.stderr
    cat=json.loads(run.stdout);assert cat['index_status']=='current' and not cat['invalid_roles'];cr=keep(prefix+'catalog.json',cat);role=copy.deepcopy(a['role']);role['catalog']=cr;chosen=next(x for x in cat['valid_roles'] if x['name']==role['name'])
    for pk,hk,fk in [('agents_path','agents_sha256','agents_file'),('role_path','role_sha256','role_file')]:assert chosen['valid'] and role[pk]==chosen[fk] and ref(role[pk])['sha256']==role[hk]==chosen[hk]
    work='Verification/aether-lean-typst-migration/'+TASK+'/work/'+aid;assert a['fit']['writes']==[work]
    policy=read(artifact_ref('G5-POLICY-PROJECTOR'));assert policy['participants'][aid]['namespace']==work+'/collaboration'
    prep=BASE/'projector-implementer-final-reader-round9-conditional-instructions.md';assert ref(prep)['sha256']=='cda0075215360074cf7cf12e50875321e7c2873ac1c9319049853b3cb164a994'
    paragraphs=prep.read_text().split('\n\n');assert paragraphs[1].startswith('This is conditional preparation only.')
    paragraphs[1]='The same distinct RB is actually stopped and its current integrated review is registered as '+args.review_artifact+' SHA256 '+rr['sha256']+'. Genuine scientific/nonvacuity leaves '+reviews[0]['sha256']+' and '+reviews[1]['sha256']+' bind the completed current R9 positive handoff '+pr['sha256']+'. G5-ACCEPTANCE-PROJECTOR-R9 remains current. This contract binds observed returned evidence. Exact material inputs, fresh required reading, current public admission/checkpoints and a NEW substantive release still precede final work. Preserve the six original functions and three criteria.'
    instructions='\n\n'.join(paragraphs);ip=BASE/'projector-implementer-final-reader-round9-instructions.md'
    with ip.open('x') as f:f.write(instructions)
    prior_contracts=[r for r in a['context'] if r['path']==str((BASE/'contract-G5-PROJECTOR-IMPL-positive-reader-round9.json').relative_to(ROOT))]
    assert len(prior_contracts)==1
    old=read(prior_contracts[0])
    history=[r for r in old['additional_context'] if r['path'] not in {str((BASE/'projector-IMPL-positive-reader-round9-native-settings.json').relative_to(ROOT)),str((BASE/'projector-implementer-positive-reader-round9-conditional-instructions.md').relative_to(ROOT)),str((BASE/'projector-implementer-positive-reader-round9-instructions.md').relative_to(ROOT))}]
    extras=[settings_ref,*history,artifact_ref(sy['artifact_id']),artifact_ref('G5-PROJECTOR-IMPL-R8-RESULT'),prior_contracts[0],positive_terminal,pr,*positive['typed'].values(),positive['resources'],rr,*reviews,inspection,terminal_evidence,ref(prep),ref(ip)]
    unique={}
    for r in extras:assert ref(r['path'])==r;unique[(r['path'],r['sha256'])]=r
    extras=list(unique.values())
    perspective='Same distinct implementer uses genuine current RB leaves for actual current positive acceptance, intended causal negative rejections, exact same-file restorations and final positive/resource judgment across all twelve native associations. Preserve exact retained native work and distinguish genuinely new native invocations; no automatic campaign.'
    assert old['baseline']==baseline_ref('PROJECTOR') and old['criteria']==st['baseline']['criteria']
    cp=copy.deepcopy(old);cp.update(role=role,baseline=baseline_ref('PROJECTOR'),inputs=st['baseline']['inputs'],additional_context=extras,instructions=instructions,perspective=perspective,criteria=st['baseline']['criteria'],deliverable='Immutable complete current original009 result with genuine positive formal acceptance, both intended current causal negatives, actual restorations, final positive reopening/resource judgment, all three criteria and actual stopped handoff.',stop='Complete the current final evidence or preserve a concrete actual defect; stop every process and write before manager verification.')
    cpr=keep('contract-G5-PROJECTOR-IMPL-final-reader-round9.json',cp);fit=copy.deepcopy(a['fit']);fit.update(rationale=perspective,deliverable=cp['deliverable'],stop=cp['stop']);assert fit['writes']==[work]
    prepared=keep(prefix+'handoff-prepared.json',{'assignment_id':aid,'role':role,'fit':fit,'runtime':{'tools':['spawn_agent','list_agents','send_message','followup_task','interrupt_agent'],'depth':3,'available_slots':roster['available_slots'],'evidence':[settings_ref,roster_ref,retained_ref,cr]},'context':[baseline_ref('PROJECTOR'),*st['baseline']['inputs'],*extras,cpr],'reason':'Genuine current stopped RB review and completed positive stage enable the same implementer final acceptance. Actual material message before input commit/followup and current read/admission/release gates remain. Fresh full role-pair reading remains manager duty.'})
    assert state()==s and ref(TASKDIR/'task.json')==task_before;print(json.dumps({'contract':cpr,'instructions':ref(ip),'prepared':prepared,'limits':'Preparation only; no event, wake, native or semantic validation.'}),flush=True)

if __name__=='__main__':main()
