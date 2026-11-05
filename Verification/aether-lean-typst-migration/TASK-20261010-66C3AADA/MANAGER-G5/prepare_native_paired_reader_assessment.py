"""Conditional same-native evidence staging; no Task event, installation or wake."""
from team import *
import argparse,datetime,sqlite3,tomllib
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'))
import orchestration_state as owner

def keep(name,value):
    p=BASE/name
    with p.open('x') as f:json.dump(value,f,indent=2);f.write('\n')
    return ref(p)
def read(r):
    assert set(r)=={'path','sha256'} and ref(r['path'])==r
    return json.loads((ROOT/r['path']).read_bytes())
def done(value):return value=='completed' or isinstance(value,dict) and set(value)=={'completed'}
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--consumer-boundary',required=True);ap.add_argument('--catalog',required=True);ap.add_argument('--roster',required=True);args=ap.parse_args()
    s=state();taskref=ref(TASKDIR/'task.json');o=s['orchestration'];a=o['assignments']['G5-NATIVE'];st=o['subtasks']['NATIVE-TRUST']
    assert s['status']=='open' and o['stage']=='active' and o['writer']=='/root/migration_manager_g5' and o['generation']==5
    assert a['state']=='completed' and a['native_id']=='/root/migration_manager_g5/native_trust' and a['function']=='worker'
    assert a['baseline']==st['digest']=='a450933cf188669b4d75ed40198cf1ebfb09283bd78762e626c6bd49e6c1e512' and a['round']==st['round']==12
    assert st['baseline']['category']=='generic' and len(st['baseline']['criteria'])==6
    owner.verified_current(o,'NATIVE-TRUST',s,ROOT,TASKDIR)
    boundaryref=ref(args.consumer_boundary);boundary=read(boundaryref)
    assert (ROOT/boundaryref['path']).is_relative_to(BASE)
    assert boundary['kind']=='foundations_stage1_acceptance_stopped_boundary' and boundary['task_revision']==s['revision'] and boundary['task']==taskref
    assert boundary['actual_consumer_states_reconciled'] is True and boundary['shared_adapter_unchanged'] is True
    for r in boundary['evidence']:assert ref(r['path'])==r
    for aid in ['G5-FOUNDATIONS-IMPL','G5-FOUNDATIONS-RB']:
        x=o['assignments'][aid];assert x['state']=='completed'
        receipt=x['observations'][-1]['receipt'];assert receipt['tool']=='collaboration.list_agents'
        row=[r for r in receipt['result']['agents'] if r['agent_name']==x['native_id']];assert len(row)==1 and done(row[0]['agent_status'])
    receipt=a['observations'][-1]['receipt'];assert receipt['tool']=='collaboration.list_agents'
    row=[r for r in receipt['result']['agents'] if r['agent_name']==a['native_id']];assert len(row)==1 and done(row[0]['agent_status'])
    rosterref=ref(args.roster);roster=read(rosterref);assert roster['receipt']['tool']=='collaboration.list_agents' and roster['total_slots']==4
    rows=roster['receipt']['result']['agents'];names=[x['agent_name'] for x in rows];assert len(names)==len(set(names))
    assert all(n in names for n in ['/root','/root/migration_manager_g5'])
    assert all(not done(next(x['agent_status'] for x in rows if x['agent_name']==n)) for n in ['/root','/root/migration_manager_g5'])
    assert {x['agent_name'] for x in rows if not done(x['agent_status'])}=={'/root','/root/migration_manager_g5'}
    age=(datetime.datetime.now(datetime.timezone.utc)-datetime.datetime.fromisoformat(roster['observed_at'])).total_seconds();assert 0<=age<=180
    catref=ref(args.catalog);cat=read(catref);assert cat['index_status']=='current' and not cat['invalid_roles'];role=copy.deepcopy(a['role']);role['catalog']=catref
    chosen=next(x for x in cat['valid_roles'] if x['name']==role['name'])
    for pk,hk,ck in [('agents_path','agents_sha256','agents_file'),('role_path','role_sha256','role_file')]:assert role[pk]==chosen[ck] and ref(role[pk])['sha256']==role[hk]==chosen[hk]
    con=sqlite3.connect('file:/Users/alex.omegapy/.codex/state_5.sqlite?mode=ro',uri=True);con.row_factory=sqlite3.Row
    native_rows=[dict(con.execute('SELECT id,source,model,reasoning_effort FROM threads WHERE id=?',(i,)).fetchone()) for i in ['01a12668-55c4-7ab3-a040-31cc870dd8b3','01a12735-fd3b-72c0-9878-0ae247bda68b']]
    found=con.execute("SELECT id,source,model,reasoning_effort FROM threads WHERE json_valid(source) AND json_extract(source,'$.subagent.thread_spawn.agent_path')=?",(a['native_id'],)).fetchall();assert len(found)==1;native_rows.append(dict(found[0]));con.close()
    assert all(x['model']=='gpt-6-astra' and x['reasoning_effort']=='xhigh' for x in native_rows)
    link=json.loads(native_rows[-1]['source'])['subagent']['thread_spawn'];assert link['parent_thread_id']==native_rows[1]['id'] and link['agent_path']==a['native_id'] and link['depth']==2
    cfg=pathlib.Path('/Users/alex.omegapy/.codex/config.toml').read_bytes();config=tomllib.loads(cfg.decode());ag=config.get('agents',{})
    assert ag.get('default_subagent_model') is None and ag.get('default_subagent_reasoning_effort') is None and not any(isinstance(v,dict) and v.get('config_file') for v in ag.values()) and not (ROOT/'.codex/config.toml').exists()
    snapshot=BASE/('native-paired-reader-assessment-task-r'+str(s['revision'])+'.json')
    with snapshot.open('xb') as f:f.write((TASKDIR/'task.json').read_bytes())
    settings=keep('native-paired-reader-assessment-settings.json',{'observed_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'rows':native_rows,'actual_model':'gpt-6-astra','actual_effort':'xhigh','config_sha256':hashlib.sha256(cfg).hexdigest(),'subagent_overrides':False,'global_default_context_only':{'model':config.get('model'),'effort':config.get('model_reasoning_effort')},'historical_actual_stop':{'assignment':'G5-NATIVE','native_id':a['native_id'],'state':'completed','construction_snapshot':ref(snapshot)},'continuation':'Retain the same actual native; no override or omission-based replacement. Verify current effective equality or inheritance after followup.'})
    source_paths=['tools/physics/formal_check.py','tests/physics/test_formal_reader_reuse.py','tests/physics/test_native_formal_adapter.py','tools/physics/schema/formal-runtime-v1.json','tools/physics/records_v2.py','tools/physics/source_records.py','tools/physics/native_delivery.py','tools/physics/native_pdf.py','tools/physics/run_confined.py','aether-flow-ontology/lean/Tools/Export.lean']
    sources=[ref(p) for p in source_paths];assert sources[0]['sha256']=='fe946b8a81d68751699b0c72cc59519c7b5aadb1d0272f22892704b8827bbbbe'
    prior=artifact_ref('G5-NATIVE-R12-RESULT');read(prior)
    stage=artifact_ref('G5-FOUNDATIONS-IMPL-R3-STAGE1-RESULT');positive=read(stage);assert stage['sha256']=='c1adf1d1e7654b5a688d7d9f7e984bebf4c402668f827365756629090e4242e9'
    failure=read(positive['decomposition_typed_refusal']);assert failure['phase']=='complete_frozen_parse' and failure['complete_typed_acceptance'] is False
    for r in positive['sources']:assert ref(r['path'])==r
    instructions=ref(BASE/'native-paired-reader-r13-conditional-assessment-instructions.md');assert instructions['sha256']=='1548ae325180009dd73a784445a84e33989b5f43bfc77608da593164fa644986'
    notes=[ref(BASE/p) for p in ['foundations-paired-reader-memory-assessment-preparation.md','foundations-paired-reader-selected-binding-incidence.json','foundations-paired-reader-incidence-classification-addendum.json','native-paired-reader-conditional-cost-notes.json']]
    extra=[settings,boundaryref,prior,stage,positive['logic_typed'],positive['decomposition_typed_refusal'],positive['logic_separate_review_context'],*positive['sources'],ref(BASE/'foundations-RB-integrated-stage1-final-manager-inspection.json'),ref(BASE/'foundations-target-r1-manager-adoption.json'),*sources,instructions,*notes]
    work='Verification/aether-lean-typst-migration/'+TASK+'/work/G5-NATIVE';assert work in a['fit']['writes']
    fit=copy.deepcopy(a['fit']);fit.update(objective='Stage one bounded lossless compact/lazy complete formal-reader candidate and measured paired-memory assessment under the unchanged current native baseline.',writes=[work],deliverable='Immutable staged source/diff, finite affected tests and bounded representative complete-pair measurements, exact consumer-specific impact/closed install proposal; no installed change.',stop='Stop after finite evidence return with all helpers/writers terminal; installed adoption requires later exact original-owner material grant/release.',rationale='Same original physics delivery engineer owns formal adapter systems engineering. Evidence-only staging preserves current R12 six criteria and all existing production gates.')
    old_pdf={'path':'tools/physics/native_pdf.py','sha256':'20cf078a1cd706fc97e0cd6ff223ab9fb3026b9b89da776096998e9d8c493d10'}
    assert a['context'].count(old_pdf)==1
    pdf_preimage=ref(BASE/'delivery-four-module-r9-preimages/native_pdf.py');assert pdf_preimage['sha256']==old_pdf['sha256']
    current_pdf=ref('tools/physics/native_pdf.py');assert current_pdf['sha256']=='27e221eb24ba51d00be2e1dc16863e79ec2001c8db969e5a3c931e7bd0fe6b1a'
    delivery_result=artifact_ref('G5-NATIVE-DELIVERY-R9-RESULT');read(delivery_result)
    disposition=keep('native-paired-reader-assessment-pdf-history.json',{'kind':'exact_predecessor_current_input_disposition','historical_reference':old_pdf,'immutable_same_byte_preimage':pdf_preimage,'current_reference':current_pdf,'original_current_owner_result':delivery_result,'meaning':'R12 native owner context preceded the already authorized R9 delivery adapter refresh. Preserve old bytes under their exact immutable preimage and bind the actual installed successor separately; no old-live-hash claim, dropped history or new PDF qualification.','source_inspection':'074a5e direct59context hash scan;3c1204 exact originating delivery context;042db4 exact preimage hash. Current identities rechecked in this future preparation.'})
    retained_context=[pdf_preimage if r==old_pdf else r for r in a['context']]
    extra.extend([disposition,delivery_result])
    current=[]
    for r in [*retained_context,*extra]:
        assert ref(r['path'])==r and (ROOT/r['path']).stat().st_size<=250000
        if r not in current:current.append(r)
    contract={'task_id':TASK,'execution_id':'EXEC-LEAN-TYPST-20261010','generation':5,'assignment_id':'G5-NATIVE','native_id':a['native_id'],'subtask':'NATIVE-TRUST','round':12,'stage':'paired-reader-memory-evidence-only','baseline':baseline_ref('NATIVE-TRUST'),'criteria':st['baseline']['criteria'],'role':role,'reads':fit['reads'],'writes':[work],'protected':list(dict.fromkeys(st['baseline']['protected']+['tools','tests','control_records/physics','aether-flow-ontology','Research','Tasks','Roles'])),'instructions':(ROOT/instructions['path']).read_text(),'instruction_source':instructions,'sources':sources,'additional_context':extra,'construction_snapshot':ref(snapshot),'construction_is_not_current_lease':True,'original_criteria_status':'All six current engineering criteria preserved. This stage returns affected/unaffected/pending dispositions and does not replace the R12 implementation result or claim new installed qualification.','future_round_label':'The preparation filename mentions13 for prospective installed adoption only. No round13 baseline or installed grant is created by this unchanged-round12 evidence stage.','scope':'Same native required reads, actual acknowledgement commitment/current public admission/checkpoints and NEW release before staging. Own-root writes only; no dependency/source/policy/cap changes, nested agents, Git or external distribution.'}
    cp=keep('contract-G5-NATIVE-paired-reader-assessment.json',contract);assert (ROOT/cp['path']).stat().st_size<=250000
    current.append(cp)
    prepared=keep('native-paired-reader-assessment-prepared.json',{'assignment_id':'G5-NATIVE','role':role,'fit':fit,'runtime':{'tools':['spawn_agent','list_agents','send_message','followup_task','interrupt_agent'],'depth':3,'available_slots':2,'evidence':[settings,rosterref,catref]},'context':current,'reason':'Existing original-owner evidence-only route with narrowed own-root write fit; current R12 baseline/criteria remain. Actual exact material message, committed assignment.inputs, same-native followup and read/admission/release gates remain. No source adoption or result replacement.'})
    assert ref(TASKDIR/'task.json')==taskref and state()==s
    print(json.dumps({'contract':cp,'prepared':prepared,'context_count':len(current),'canonical_mutations':0,'native_wakes':0}),flush=True)
if __name__=='__main__':main()
