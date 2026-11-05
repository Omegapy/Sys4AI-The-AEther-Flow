"""Finite accepted Logic handoff inspection; no duplicate formal consumption."""
from operate import *
import datetime
W=BASE.parent/'work/G5-FOUNDATIONS-IMPL';R=W/'stage1-acceptance';S=W/'stage1';checked={}
def check(r):
    r={k:r[k] for k in ('path','sha256')};key=(r['path'],r['sha256'])
    if key in checked:return ROOT/r['path']
    p=ROOT/r['path'];assert p.is_file() and not p.is_symlink(),p
    with p.open('rb') as f:h=hashlib.file_digest(f,'sha256').hexdigest()
    assert h==r['sha256'],(p,h,r['sha256']);checked[key]={'reference':r,'bytes':p.stat().st_size};return p

def read(r):return json.loads(check(r).read_bytes())
def refs(v):
    if isinstance(v,dict):
        if isinstance(v.get('path'),str) and isinstance(v.get('sha256'),str):yield {k:v[k] for k in ('path','sha256')}
        for child in v.values():yield from refs(child)
    elif isinstance(v,list):
        for child in v:yield from refs(child)

def main():
    s=state();taskref=ref(TASKDIR/'task.json');o=s['orchestration'];a=o['assignments']['G5-FOUNDATIONS-IMPL']
    assert s['revision']==1433 and s['status']=='open' and o['stage']=='active' and o['writer']=='/root/migration_manager_g5' and a['state']=='active'
    rr=ref(R/'result.json');assert rr['sha256']=='7134eaae6a051a1eb1e2eaaa9e4f4ce223e98139a00380744c6d8bd4be591091';v=read(rr)
    stopref=ref(BASE/'foundations-impl-stage1-acceptance-final-stop-observation.json');stop=read(stopref);terminal=read(stop['owner_terminal'])
    assert stop['result']==terminal['result']==rr and stop['actual_final_writer']['exit_code']==0 and stop['writes_stopped'] and stop['remaining_handles']==[]
    assert terminal['all_prior_handles_terminal'] and terminal['known_live_prior_handles']==[]
    receipt=stop['native_receipt'];assert receipt['tool']=='collaboration.list_agents';row=next(x for x in receipt['result']['agents'] if x['agent_name']==a['native_id']);assert set(row['agent_status'])=={'completed'}
    assert v['status']=='finite_logic_acceptance_completed_remaining_foundations_open' and v['current_task']==taskref
    assert [x['criterion'] for x in v['criteria']]==o['subtasks']['FOUNDATIONS']['baseline']['criteria']
    assert all(v[k]==0 for k in ['new_native_calls','source_writes','new_draft_renders','formal_negative_campaigns']) and v['decomposition_acceptance'] is False
    for r in [*refs(v),*refs(terminal),*refs(stop),*a['context']]:check(r)
    contract=read(v['contract']);assert a['fit']['writes']==contract['writes']==[str(W.relative_to(ROOT))]
    scope=read(contract['scope']);assert scope['writes']==a['fit']['writes'] and scope['protected_current_source_preimages']==v['sources']
    pub=read(v['actual_public_acceptance']);packet=read(pub['packet']);record=read(v['accepted_logic_record']);payload=read(packet['input']);ctx=read(ref(S/'logic-separate-review-context.json'))
    assert pub['status']=='public_publish_check_returned_after_full_validate_record' and pub['actual_return']==v['accepted_logic_record']
    assert pub['public_call_count']==v['public_acceptance_calls']==1 and pub['native_calls']==0 and pub['source_preserved']
    assert record==payload and packet['input']['sha256']==v['accepted_logic_record']['sha256']
    assert packet['driver']==ref(R/'public-acceptance-v1.py') and packet['driver']['sha256']=='581d0e6c6930b2c300b4e14375afe6ae415fea00c5ba7ed003dde5ccfead6efa'
    assert record['exports']==v['theorem_exports']==ctx['theorem_exports'] and len(record['exports'])==8
    assert record['target']==ctx['theorem_target'] and record['target']!=ctx['mixed_statement_target']
    assert record['input_closure']==ctx['input_closure'] and record['target_approval']==ctx['theorem_target_approval']
    for key in ['target_match','axiom_audit','kernel_recheck']:
        assert record[key]['state']=='passed' and record[key]['applicability']=='current' and record[key]['evidence']==[ctx['gate_leaves'][key]]
    rbref={'path':str((TASKDIR/'artifacts/orchestration/G5-FOUNDATIONS-RB-INTEGRATED-STAGE1-REVIEW.json').relative_to(ROOT)),'sha256':'cfaab6f79c7fcc83590cc3425f5b300efb9c902af9b6b416bb8b696986c804d0'};rb=read(rbref)
    assert record['scientific_review']==v['independent_scientific_review']==rb['independent_scientific_review'] and record['nonvacuity_review']==v['independent_nonvacuity_review']==rb['independent_nonvacuity_review']
    assert record['admission']['binding']==v['binding'] and record['admission']['baseline']==a['baseline'] and check(record['admission']['admission']).read_bytes()==(TASKDIR/'task.json').read_bytes()
    assert record['admission']==packet['owner'] and packet['release']==v['release'] and packet['independent_review']==rbref
    for r in [*refs(record),*refs(packet)]:check(r)
    assert pub['seconds']<=300 and pub['peak_rss_bytes']<=4294967296
    batch=read(v['definition_batch']);assert batch['status']=='four_public_statement_checks_returned' and batch['seconds']<=batch['aggregate_seconds_bound']==300
    assert len(v['definition_statements'])==len(batch['terminals'])==4
    assert [x['locator'] for x in v['definition_statements']]==ctx['definition_locators']
    for n,x in enumerate(v['definition_statements'],1):
        result=read(x['result']);term=read(x['terminal']);assert x['terminal']==batch['terminals'][n-1]
        assert result['operation']==term['operation']=='statement-'+str(n) and result['status']=='public_definition_statement_current_proof_unverified'
        assert result['actual_return']['status']=='current' and result['actual_return']['proof']=='unverified' and result['actual_return']['statement']==x['locator']
        assert x['locator']['declaration_kind']=='definition' and x['locator']['target']==ctx['mixed_statement_target']
        assert result['public_call_count']==1 and result['native_calls']==0 and result['source_preserved']
        assert result['seconds']==x['seconds']<=300 and result['peak_rss_bytes']==x['peak_rss_bytes']<=4294967296
        assert term['exit_code']==0 and term['child_joined'] and term['aggregate_deadline_expired'] is False
        stdout=check(term['stdout']).read_bytes();stderr=check(term['stderr']).read_bytes();assert not stderr and len(stdout)+len(stderr)==term['diagnostic_bytes']==631
        assert json.loads(stdout.splitlines()[-1])['result']==x['result'] and term['result']==x['result']
        sp=read(result['packet']);assert sp['driver']==packet['driver'] and sp['owner']==packet['owner'] and sp['release']==v['release']
        for r in [*refs(sp),*refs(term)]:check(r)
    preservation=read(v['preservation']);assert not preservation['mismatches'] and preservation['reference_count']==len(preservation['references'])==349
    assert sum(check(r).stat().st_size for r in preservation['references'])==preservation['reference_bytes']==640583696
    assert preservation['sources']==v['sources'] and len(preservation['other13homes_absent'])==13 and all(not (ROOT/p).exists() for p in preservation['other13homes_absent'])
    expected=set();prior_inventory=read(preservation['prior_owned_inventory']);prior_files=[];new_files=[]
    for stage,indexref,dest in [(S,preservation['prior_owned_inventory'],prior_files),(R,v['files'],new_files)]:
        inv=read(indexref);expected.add(indexref['path'])
        for shard in inv['shards']:
            expected.add(shard['path']);dest.extend(read(shard)['files'])
        assert inv['kind']==('actual_owned_file_inventory_before_result_and_terminal' if stage==S else 'actual_acceptance_phase_file_inventory')
        assert len(dest)==inv['count' if stage==S else 'files'] and sum(x['bytes'] for x in dest)==inv['bytes']
        for r in dest:assert check(r).stat().st_size==r['bytes'];expected.add(r['path'])
        for n in ['result.json','terminal-handoff.json']:
            tail=ref(stage/n);check(tail);expected.add(tail['path'])
    assert len(prior_files)==preservation['prior_owned_count']==197 and len(new_files)==62
    actual={str(p.relative_to(ROOT)) for p in W.rglob('*') if p.is_file()};assert actual==expected,{'extra':sorted(actual-expected),'missing':sorted(expected-actual)}
    assert v['retained_stage1']['delivery']==read(preservation['prior_result'])['delivery']
    operations=read(v['outer_terminals']);assert not operations['current_known_live_prior_handles'] and all(x['exit_code']==0 and x['state']=='terminal' for x in operations['operations'])
    assert any(x['session_id']==79890 and x['terminal_chunk']=='6842f9' for x in operations['operations']) and any(x['session_id']==7182 and x['terminal_chunk']=='246770' for x in operations['operations'])
    final=read(v['final_checkpoint']);assert final['task_sha256']==taskref['sha256'] and final['task_preserved']
    for phase in final['checkpoints']:
        for mode in ['list','digest']:
            for page in phase['views'][mode]:
                ex=read(page['execution']);assert ex['returncode']==0 and not ex['stderr'] and json.loads(ex['stdout'])==page['value'] and page['value']['items']==[] and page['value']['remaining']==0
        p=phase['views']['pending'];ex=read(p['execution']);assert ex['returncode']==0 and json.loads(ex['stdout'])==p['value'] and not p['value']['requests'] and p['value']['remaining']==0
    assert read(v['checkpoint_content_read'])['outer_terminal']['exit_code']==0
    assert ref(TASKDIR/'task.json')==taskref and state()==s
    snapshot=BASE/'foundations-impl-stage1-acceptance-final-task-r1433.json'
    with snapshot.open('xb') as f:f.write((TASKDIR/'task.json').read_bytes())
    out={'status':'passed_finite_logic_acceptance_handoff','task_revision':1433,'task_snapshot':ref(snapshot),'result':rr,'terminal':stopref,'owner_terminal':stop['owner_terminal'],'actual_final_writer':stop['actual_final_writer'],'accepted_logic_record':v['accepted_logic_record'],'actual_public_acceptance':v['actual_public_acceptance'],'definition_statements':v['definition_statements'],'criteria':v['criteria'],'review':rbref,'source_preimages':v['sources'],'preservation':v['preservation'],'owned_inventory':v['files'],'whole_own_file_set':len(actual),'prior_owned_files':197,'new_inventoried_files':62,'reference_count':len(checked),'reference_bytes':sum(x['bytes'] for x in checked.values()),'checked_references':[x['reference'] for x in checked.values()],'actual_manager_reads':['0dcb46 complete running public-call driver','ce4ab6 complete batch source and conditional reporting edge; actual flags independently verified','5c3aed full accepted public result/record/operation packet','9ba3b9 complete four statement result/terminal rows and batch summary','2a9652 full final result/terminal','110bcc resources/learning/checkpoint receipt and truncated raw preservation list; complete non-list preservation metadata recovered41bc76','41bc76 full final checkpoint and preservation metadata','354eee complete whole-own inventory set comparison; repeated with exact bytes here'],'decomposition_disposition':'Specific complete_frozen_parse4GiB refusal remains; no Decomposition formal acceptance, native rerun or general mathematical obstruction inferred.','limits':'Exact completed Logic consumer scope only, not original015 or full-plan completion. No duplicate public validator/native/render call. Historical stage draft and old native operations remain attributed.','source':ref(pathlib.Path(__file__)),'created_at':datetime.datetime.now(datetime.timezone.utc).isoformat()}
    p=BASE/'foundations-impl-stage1-acceptance-final-manager-inspection.json';raw=(json.dumps(out,indent=2)+'\n').encode();assert len(raw)<=250000
    with p.open('xb') as f:f.write(raw)
    print(json.dumps({'inspection':ref(p),'bytes':len(raw),'reference_count':len(checked),'owned_files':len(actual),'status':out['status']}),flush=True)
if __name__=='__main__':main()
