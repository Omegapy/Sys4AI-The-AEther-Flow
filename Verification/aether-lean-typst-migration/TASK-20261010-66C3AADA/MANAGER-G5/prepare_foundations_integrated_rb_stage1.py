"""Prepare the same original RB's bounded integrated review; no event or wake."""
from team import *
import sqlite3, datetime, tomllib
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'))
import orchestration_state as owner

def keep(name,value):
    p=BASE/name
    with p.open('x') as stream:json.dump(value,stream,indent=2);stream.write('\n')
    return ref(p)
def read(rr):
    assert ref(rr['path'])==rr
    return json.loads((ROOT/rr['path']).read_bytes())
def unique(refs):
    out={}
    for rr in refs:
        assert set(rr)=={'path','sha256'} and (rr['path'] not in out or out[rr['path']]==rr)
        out[rr['path']]=rr
    return list(out.values())

s=state();task_ref=ref(TASKDIR/'task.json');assert s['revision']==1427
snapshot=BASE/'foundations-RB-integrated-stage1-construction-task-r1427.json'
with snapshot.open('xb') as stream:stream.write((TASKDIR/'task.json').read_bytes())
assert ref(snapshot)['sha256']==task_ref['sha256']
construction_snapshot=ref(snapshot)
o=s['orchestration'];st=o['subtasks']['FOUNDATIONS'];a=o['assignments']['G5-FOUNDATIONS-RB']
assert o['writer']=='/root/migration_manager_g5' and o['stage']=='active' and o['generation']==5
assert a['state']=='completed' and a['native_id']=='/root/migration_manager_g5/foundations_rb'
assert a['function']=='reviewer' and a['slot']=='RB' and a['baseline']==st['digest'] and a['round']==st['round']==3
assert o['assignments']['G5-FOUNDATIONS-IMPL']['state']=='completed'
acceptance_id='G5-ACCEPTANCE-FOUNDATIONS-R3'
sy=owner.acceptance_current(o,acceptance_id,s,ROOT,TASKDIR)
assert sy['synthesis_id']=='G5-SYNTHESIS-FOUNDATIONS-R3'
registration_ref=ref(BASE/'foundations-impl-r3-stage1-registration.json')
assert registration_ref['sha256']=='d1b28dff84948a318af872cb535adcc217bcd7e5fcf696541a0672106785197b'
registration=read(registration_ref)
terminal_ref=ref(BASE/'foundations-impl-r3-stage1-registration-terminal.json')
terminal=read(terminal_ref)
assert terminal['registration']==registration_ref and terminal['actual_outer']['exit_code']==0
result_ref=artifact_ref('G5-FOUNDATIONS-IMPL-R3-STAGE1-RESULT')
assert result_ref==registration['canonical_result'] and result_ref['sha256']=='c1adf1d1e7654b5a688d7d9f7e984bebf4c402668f827365756629090e4242e9'
assert (ROOT/result_ref['path']).read_bytes()==(ROOT/registration['owned_result']['path']).read_bytes()
result=read(result_ref);inspection=read(registration['inspection'])
assert inspection['result']==registration['owned_result']
assert inspection['status']=='passed_finite_first_stage_handoff_with_explicit_decomposition_reader_gap'
assert inspection['final_writer_actual']['exit_code']==0
assert len(result['sources'])==2 and len(result['native_operations'])==6
assert read(result['logic_typed'])['full_environment_comparison']=='passed'
gap=read(result['decomposition_typed_refusal']);assert gap['phase']=='complete_frozen_parse' and not gap['complete_typed_acceptance']

catalog_ref=ref(BASE/'foundations-RB-integrated-stage1-catalog.json');catalog=read(catalog_ref)
assert catalog['index_status']=='current' and not catalog['invalid_roles']
role=copy.deepcopy(a['role']);role['catalog']=catalog_ref
chosen=next(x for x in catalog['valid_roles'] if x['name']==role['name'])
for key,hashkey,field in [('agents_path','agents_sha256','agents_file'),('role_path','role_sha256','role_file')]:
    assert role[key]==chosen[field] and ref(role[key])['sha256']==role[hashkey]==chosen[hashkey]
assert a['observations'][-1]['receipt']['tool']=='collaboration.list_agents'
old_receipt=a['observations'][-1]['receipt']
observed=[x for x in old_receipt['result']['agents'] if x['agent_name']==a['native_id']]
assert len(observed)==1
status=observed[0]['agent_status'];assert status=='completed' or isinstance(status,dict) and set(status)=={'completed'}
prior_contracts=[rr for rr in a['context'] if rr['path'].endswith('/contract-G5-FOUNDATIONS-RB-round3.json')]
assert len(prior_contracts)==1
old_contract=read(prior_contracts[0])

c=sqlite3.connect('file:/Users/alex.omegapy/.codex/state_5.sqlite?mode=ro',uri=True);c.row_factory=sqlite3.Row
rows=[dict(c.execute('SELECT id,source,model,reasoning_effort FROM threads WHERE id=?',(i,)).fetchone()) for i in ['01a12668-55c4-7ab3-a040-31cc870dd8b3','01a12735-fd3b-72c0-9878-0ae247bda68b']]
found=c.execute("SELECT id,source,model,reasoning_effort FROM threads WHERE json_valid(source) AND json_extract(source,'$.subagent.thread_spawn.agent_path')=?",(a['native_id'],)).fetchall();assert len(found)==1;rows.append(dict(found[0]));c.close()
assert all(x['model']=='gpt-6-astra' and x['reasoning_effort']=='xhigh' for x in rows)
native=json.loads(rows[-1]['source'])['subagent']['thread_spawn'];assert native['parent_thread_id']==rows[1]['id'] and native['agent_path']==a['native_id'] and native['depth']==2
cfg=pathlib.Path('/Users/alex.omegapy/.codex/config.toml').read_bytes();config=tomllib.loads(cfg.decode());agents=config.get('agents',{})
assert agents.get('default_subagent_model') is None and agents.get('default_subagent_reasoning_effort') is None
assert not any(isinstance(v,dict) and v.get('config_file') for v in agents.values()) and not (ROOT/'.codex/config.toml').exists()
settings_ref=keep('foundations-RB-integrated-stage1-settings.json',{'observed_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'rows':rows,'actual_model':'gpt-6-astra','actual_effort':'xhigh','config_sha256':hashlib.sha256(cfg).hexdigest(),'subagent_overrides':False,'global_default_context_only':{'model':config.get('model'),'effort':config.get('model_reasoning_effort')},'retained_stop':{'source_task':construction_snapshot,'assignment':a['assignment_id'],'receipt_tool':'collaboration.list_agents','native_id':a['native_id'],'status':'completed','meaning':'Exact original canonical completed observation, not an omission-based stop inference.'},'continuation':'Same original native via followup_task without model or effort override; verify actual post-followup metadata before substantive release.'})

work=str((TASKDIR/'artifacts/orchestration/work/G5-FOUNDATIONS-RB').relative_to(ROOT))
assert a['fit']['writes']==[work]
policy=read(artifact_ref('G5-POLICY-FOUNDATIONS'));assert policy['participants'][a['assignment_id']]['namespace']==work+'/collaboration'
conditional_ref=ref(BASE/'foundations-stage1-integrated-review-conditional-instructions.md')
assert conditional_ref['sha256']=='d1436d02b0c4a6bbb271280f3ad09b91dc34de05cbb9ff66760d5288e54ee1b7'
text=(ROOT/conditional_ref['path']).read_text();paras=text.split('\n\n')
assert paras[1].startswith('This is unexecuted preparation')
paras[1]='The original first-stage implementer is actually completed and its exact handoff is inspected and registered as G5-FOUNDATIONS-IMPL-R3-STAGE1-RESULT. This is the same original G5-FOUNDATIONS-RB integrated review, after the existing mapped R3 review and accepted synthesis. The manager must commit the exact material inputs before followup. Finish required reads and own acknowledgement, then genuine current admission/checkpoints and a NEW substantive release before review work. Preserve the original mapped first assessment/pass as historical evidence; this is a genuinely new integrated assessment, with no pristine initial-review claim.'
paras.insert(2,'Actual first-stage outcome takes precedence over any anticipated complete-positive shorthand: all six native operations passed; Logic complete typed/environment comparison passed; Decomposition paired comparison refused at the unchanged4GiB bound while loading frozen rows. Review all twelve theorem arguments and four definitions at the actual source/mathematical/correspondence scope, but issue formal-consumer scientific/nonvacuity approval leaves only for the genuinely eligible current Logic eight-theorem export subset. The four Logic definition locators remain separately bound to the mixed statement target. Decomposition has no fabricated current typed export leaves or complete formal approval; give its substantive source/mathematical review and precise unresolved engineering disposition. Do not repeat its unchanged failed pair read, native operations or infer a mathematical obstruction. Its later affected typed/review gates remain due after a supported repair or new applicable evidence. This is not removal of any original duty or an all-pass gate on independent Logic progress.')
paras.insert(3,'Current exact data, not a prepared field assumption, governs the handoff. Read logic-separate-review-context.json: theorem_exports/theorem_locators contain exactly eight entries and definition_locators exactly four. Preserve all sixteen declaration mappings and failed/corrected attempts. Use the installed Task-specific task_record provider for Task/admission bytes; generic leaf caps stay unchanged. Draft manifests declare only actual used render inputs and freshness uses the installed final_delivery checkpoint. Original producer Task1425 is historical provenance; the exact immutable admission snapshot resolves its old task_at_work reference, while your later current admission supplies your lease. No raw entire assignment/receipt/global-memory display is needed. Reuse exact prior reading honestly and perform every genuinely new source/review duty; do not reread unused whole-corpus material for bookkeeping.')
ip=BASE/'foundations-RB-integrated-stage1-instructions.md'
with ip.open('x') as stream:stream.write('\n\n'.join(paras))
instructions_ref=ref(ip)
sv=read(artifact_ref(sy['artifact_id']))
extra=[settings_ref,artifact_ref(sy['artifact_id']),sv['selected_proposal'],sv['selected_implementer_contract'],sv['target_premise_addendum'],sv['material_dispositions'],
       artifact_ref('G5-FOUNDATIONS-B-R3-CANDIDATE'),artifact_ref('G5-FOUNDATIONS-RB-R3-REVIEW'),prior_contracts[0],
       result_ref,registration['owned_result'],registration['inspection'],registration_ref,terminal_ref,inspection['terminal'],
       result['contract'],result['release'],result['declaration_mapping'],result['logic_typed'],result['logic_separate_review_context'],result['decomposition_typed_refusal'],
       *result['sources'],result['delivery']['manifest'],result['delivery']['accepted_draft'],result['delivery']['layout_review'],
       inspection['all_page_review'],
       ref(BASE/'foundations-target-r1-manager-adoption.json'),ref(BASE/'foundations-target-r1-mixed-statement-disposition.json'),
       conditional_ref,instructions_ref]
extra=unique(extra)
for rr in [*st['baseline']['inputs'],*extra]:
    assert ref(rr['path'])==rr and (ROOT/rr['path']).stat().st_size<=250000
contract=copy.deepcopy(old_contract)
contract.update(role=role,baseline=baseline_ref('FOUNDATIONS'),inputs=st['baseline']['inputs'],additional_context=extra,
    round=3,objective='Genuine distinct current integrated first-stage Foundations review with eligible Logic leaves and explicit Decomposition typed gap.',
    criteria=st['baseline']['criteria'],writes=[work],reads=st['baseline']['reads'],
    protected=list(dict.fromkeys([*st['baseline']['protected'],*st['baseline']['writes']])),
    instructions=instructions_ref,perspective='Retain the same original reviewer. Assess physical interpretation, formal mathematical argument and the distinction between abstract logical entailment and source/GR recovery. This genuinely three-field scope preserves the prior role and original independence attribution.',
    deliverable='Immutable integrated source/correspondence review; genuine current Logic scientific and nonvacuity leaves, distinct definition correspondence, explicit Decomposition engineering gap, actual all-page current review draft and stopped terminal handoff.',
    stop='Finite integrated review and actual stopped handoff, or concrete mandatory source/review finding; no source edit, invented Decomposition leaves, known-failing-reader replay, formal acceptance, shared repair or broader scope.')
contract['historical_producer_task']=inspection['producer_task_history']
contract['prior_mapped_review_preserved']=artifact_ref('G5-FOUNDATIONS-RB-R3-REVIEW')
contract_ref=keep('contract-G5-FOUNDATIONS-RB-integrated-stage1.json',contract)
fit=copy.deepcopy(a['fit'])
fit.update(objective=contract['objective'],reads=contract['reads'],writes=[work],deliverable=contract['deliverable'],stop=contract['stop'],rationale=contract['perspective'])
out=keep('foundations-RB-integrated-stage1-prepared.json',{'task_revision':1427,'assignment_id':a['assignment_id'],'native_id':a['native_id'],'role':role,'fit':fit,'context':unique([baseline_ref('FOUNDATIONS'),*st['baseline']['inputs'],*extra,contract_ref]),'settings':settings_ref,'contract':contract_ref,'instructions':instructions_ref,'reason':'Exact registered stopped first-stage implementation and unchanged accepted R3; genuine original reviewer continuation with precise eligible and unresolved scope. Fresh capacity plus actual nonwaking send receipt, committed assignment.inputs and followup are still required.','source':ref(__file__)})
assert ref(TASKDIR/'task.json')==task_ref and state()==s
print(json.dumps({'prepared':out,'contract':contract_ref,'instructions':instructions_ref,'native_id':a['native_id'],'writes':[work]}),flush=True)
