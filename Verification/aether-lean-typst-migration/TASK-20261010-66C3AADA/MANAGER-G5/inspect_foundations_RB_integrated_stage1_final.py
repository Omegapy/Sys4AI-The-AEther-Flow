"""Exact stopped integrated-review inspection; no producer or validator replay."""
from operate import *
import datetime
R=TASKDIR/'artifacts/orchestration/work/G5-FOUNDATIONS-RB/integrated-stage1'
I=BASE.parent/'work/G5-FOUNDATIONS-IMPL/stage1'
checked={};historical=[]
old_task_sha='f417caba813b84d8d340cad9c006409fab2a58dc9f3665468c783b73b2bff7e2'
def check(r):
    r={k:r[k] for k in ('path','sha256')};key=(r['path'],r['sha256'])
    if key in checked:return ROOT/checked[key]['resolved']
    p=ROOT/r['path']
    if r['path']==str((TASKDIR/'task.json').relative_to(ROOT)) and r['sha256']==old_task_sha:
        p=I/'admission-checkpoints/public-admission.json';historical.append({'original':r,'immutable':ref(p),'scope':'Historical producer1425, never current reviewer lease.'})
    assert p.is_file() and not p.is_symlink(),p
    with p.open('rb') as f:h=hashlib.file_digest(f,'sha256').hexdigest()
    assert h==r['sha256'],(p,h,r['sha256'])
    checked[key]={'reference':r,'bytes':p.stat().st_size,'resolved':str(p)}
    return p

def read(r):return json.loads(check(r).read_bytes())
def refs(x):
    if isinstance(x,dict):
        if isinstance(x.get('path'),str) and isinstance(x.get('sha256'),str):yield {k:x[k] for k in ('path','sha256')}
        for v in x.values():yield from refs(v)
    elif isinstance(x,list):
        for v in x:yield from refs(v)

def inspect():
    s=state();tr=ref(TASKDIR/'task.json');assert s['revision']==1429 and s['status']=='open'
    o=s['orchestration'];assert o['writer']=='/root/migration_manager_g5' and o['stage']=='active' and o['generation']==5
    a=o['assignments']['G5-FOUNDATIONS-RB'];assert a['state']=='active' and a['baseline']==o['subtasks']['FOUNDATIONS']['digest'] and a['native_id']=='/root/migration_manager_g5/foundations_rb'
    rr=ref(R/'review-integrated-stage1.json');assert rr['sha256']=='cfaab6f79c7fcc83590cc3425f5b300efb9c902af9b6b416bb8b696986c804d0';v=read(rr)
    terminal=ref(BASE/'foundations-RB-integrated-stage1-final-stop-observation.json');nt=read(terminal);ot=read(nt['owner_terminal'])
    assert nt['review']==ot['result']==rr and nt['actual_final_writer']['exit_code']==0 and nt['actual_receipt_writer']['exit_code']==0
    assert nt['remaining_handles']==[] and nt['writes_stopped'] and ot['known_live_handles']==[] and ot['native_reaping_verified']
    nr=nt['native_receipt'];assert nr['tool']=='collaboration.list_agents';row=next(x for x in nr['result']['agents'] if x['agent_name']==a['native_id']);assert set(row['agent_status'])=={'completed'}
    assert v['status']=='completed_review_with_explicit_decomposition_typed_gap' and v['decision']=='pass_with_stated_scope' and v['formal_acceptance'] is False
    assert v['source_theorems_reviewed']==12 and v['definitions_reviewed']==4 and v['mandatory_source_findings']==[]
    assert [x['criterion'] for x in v['criteria']]==o['subtasks']['FOUNDATIONS']['baseline']['criteria']
    assert all(x['status']=='passed_at_integrated_stage1_review_scope' for x in v['criteria'])
    for r in [*refs(v),*refs(ot),*refs(nt),*a['context']]:check(r)
    assert check(v['current_review_admission']).read_bytes()==(TASKDIR/'task.json').read_bytes()
    ctx=read(ref(I/'logic-separate-review-context.json'));typed=read(ref(I/'typed-positive-v2-logic/result.json'));target=read(v['logic_theorem_target'])
    assert v['logic_theorem_exports']==ctx['theorem_exports'] and len(ctx['theorem_exports'])==8 and v['logic_theorem_target']==typed['target']
    for name,kind,scope in [('independent_scientific_review','formal_scientific_review',{'assumptions','definitions','instances','coercions','origin','domain','noncircularity'}),('independent_nonvacuity_review','formal_nonvacuity_review',{'admissible_model','hypotheses_satisfied'})]:
        assert len(v[name])==1;leaf=read(v[name][0]);assert leaf['kind']==kind and leaf['decision']=='approved' and not leaf['recovery_claim']
        assert leaf['target']==v['logic_theorem_target'] and leaf['source_model']==target['source_model'] and leaf['exports']==v['logic_theorem_exports'] and scope<=set(leaf['scope'])
        assert leaf['owner']['binding']==v['binding'] and leaf['owner']['admission']==v['current_review_admission'] and leaf['owner']['baseline']==a['baseline']
        for r in refs(leaf):check(r)
    dc=read(v['definition_correspondence']);assert dc['definition_locators']==ctx['definition_locators'] and dc['proof_record'] is False and dc['exact_definition_bodies_equal']
    gap=v['decomposition_disposition'];assert gap['formal_acceptance'] is False and gap['formal_consumer_review_leaves']==[] and gap['failure']['sha256']=='c8db7717d287808db2fa30b8415208d9cdc46db5ef8b5fa320a2de2bc9d3c0d8'
    judgment=read(ref(BASE/'foundations-RB-integrated-stage1-judgment-manager-inspection.json'));assert judgment['judgment_summary']==v['judgment_summary'] and not judgment['semantic_findings']
    for r in refs(judgment):check(r)
    preservation=read(v['preservation']);app=read(v['retained_evidence_applicability']);assert preservation['count']==app['reference_count']==562 and not preservation['mismatches']
    inputs=[]
    for shard in preservation['original_shards']:inputs.extend(read(shard)['references'])
    assert len(inputs)==562 and sum(x['bytes'] for x in inputs)==preservation['bytes']==967805653
    for r in inputs:
        p=check(r);assert p.stat().st_size==r['bytes']
        assert pathlib.Path(r['resolved_path'])==pathlib.Path(str(p.relative_to(ROOT)) if p.is_relative_to(ROOT) else str(p))
    assert preservation['direct_context_refs']==len(a['context'])==38
    for r in preservation['sources']:check(r)
    inventory=read(v['file_inventory']);files=[]
    for r in inventory['shards']:files.extend(read(r)['files'])
    assert len(files)==inventory['files']==99 and sum(x['bytes'] for x in files)==inventory['bytes']==12733285
    for r in files:assert check(r).stat().st_size==r['bytes']
    tail=[v['file_inventory'],*inventory['shards'],rr,nt['owner_terminal']]
    expected={x['path'] for x in files+tail};actual={str(p.relative_to(ROOT)) for p in R.rglob('*') if p.is_file()}
    assert actual==expected,{'unlisted':sorted(actual-expected),'missing':sorted(expected-actual)}
    for r in tail:check(r)
    resources=read(v['resource_and_terminal_summary']);assert not resources['known_live_handles'] and resources['scientific_formal_native_replays']==0
    for item in resources['own_native_operations']:
        run=read(item['record'])
        for k in ['status','exit_code','terminal_reaped','descendants_terminal','descendant_inventory_unknown','remaining_processes','errors','elapsed_seconds','peak_sampled_rss_bytes','peak_sampled_staging_bytes','peak_sampled_processes']:assert run[k]==item[k]
        assert run['status']=='passed' and run['exit_code']==0 and run['terminal_reaped'] and run['descendants_terminal'] and not run['descendant_inventory_unknown'] and not run['remaining_processes'] and not run['errors']
        assert run['elapsed_seconds']<=300 and run['peak_sampled_rss_bytes']<=4294967296 and run['peak_sampled_processes']<=16
        assert run['peak_sampled_staging_bytes']<=134217728
    delivery=v['native_review_delivery'];build=read(delivery['build']);promote=read(delivery['promotion']);fresh=read(delivery['freshness']);ptr=read(delivery['current_pointer']);accepted=read(delivery['accepted_draft']);candidate=read(build['result']['record']);layout=read(delivery['all_page_review']);pages=read(ref(BASE/'foundations-RB-integrated-stage1-manager-pages.json'))
    assert promote['result']['status']=='accepted' and fresh['result']['status']=='current' and fresh['result']['checkpoint']=='final_delivery'
    assert promote['result']['record']==fresh['result']['record']==ptr['record']==delivery['accepted_draft'] and ptr['state']=='current' and ptr['publication'] is None and ptr['latest_failure'] is None
    assert accepted['candidate']==build['result']['record'] and accepted['layout_review']==delivery['all_page_review'] and accepted['state']=='accepted' and candidate['state']=='pending_review'
    assert all(accepted[k]==candidate[k] for k in candidate if k not in ('state','candidate','layout_review'))
    assert len(candidate['documents'])==1 and candidate['documents'][0]['page_count']==delivery['page_count']==pages['page_count']==4
    assert candidate['documents'][0]['page_previews']==pages['pages']==layout['documents'][0]['pages'] and candidate['documents'][0]['outputs']==[delivery['pdf']]
    assert pages['pages_actually_viewed']==[1,2,3,4] and pages['findings']==[] and pages['candidate']==build['result']['record']
    for mode in ['build','promote','freshness']:
        term=read(ref(R/'review-delivery'/(mode+'-terminal.json')));assert term['actual_outer']['exit_code']==0
        for r in refs(term):check(r)
    checkpoint=read(v['final_checkpoint']);assert checkpoint['pending']['requests']==[] and checkpoint['pending']['remaining']==0
    for name in ['list','digest']:
        assert checkpoint['checkpoint'][name]['items']==[] and checkpoint['checkpoint'][name]['complete_permitted_coverage']
        for page in checkpoint['checkpoint'][name]['pages']:
            data=read(page['result']);ex=read(page['execution']);assert data['total']==data['remaining']==0 and data['items']==[] and ex['exit_code']==0 and ex['process_joined']
    pending=read(checkpoint['pending']['execution']);assert pending['exit_code']==0 and pending['process_joined']
    assert read(v['final_checkpoint_terminal'])['actual_outer']['exit_code']==0
    assert ref(TASKDIR/'task.json')==tr and state()==s
    snapshot=BASE/'foundations-RB-integrated-stage1-final-task-r1429.json'
    with snapshot.open('xb') as f:f.write((TASKDIR/'task.json').read_bytes())
    out={'status':'passed_current_integrated_review_only','task_revision':1429,'task_snapshot':ref(snapshot),'review':rr,'terminal':terminal,'owner_terminal':nt['owner_terminal'],'actual_final_writer':nt['actual_final_writer'],'actual_receipt_writer':nt['actual_receipt_writer'],'judgment_summary':v['judgment_summary'],'judgment_inspection':ref(BASE/'foundations-RB-integrated-stage1-judgment-manager-inspection.json'),'current_pages':ref(BASE/'foundations-RB-integrated-stage1-manager-pages.json'),'criteria':v['criteria'],'review_leaves':{'scientific_review':v['independent_scientific_review'],'nonvacuity_review':v['independent_nonvacuity_review']},'definition_correspondence':v['definition_correspondence'],'decomposition_disposition':gap,'input_preservation':v['preservation'],'owned_inventory':v['file_inventory'],'owned_complete_file_set':len(actual),'reference_count':len(checked),'reference_bytes':sum(x['bytes'] for x in checked.values()),'checked_references':[x['reference'] for x in checked.values()],'historical_task_resolution':historical,'actual_manager_reads':['fcd8f4/0bf981 admission and checkpoint contents','4db68a/329607/9624d2/ bcc316 saved judgments and applicability source/metadata; exact combined-display truncation recovered','adfa45 full native draft source/composition, direct4page visual review','2b2f90 actual promotion/freshness result/terminal','500677 complete final checkpoint contents','9b65dc full final result','909e52 full resources/preservation/inventory metadata/learning/caller failure/correction','99427e full terminal handoff','ce4e88 actual native terminal scalar fields'],'limitations':'Exact reference/terminal/criterion review with retained successful observations. No native producer, public formal validator or unrelated whole-runtime rerun. Original015/full plan not complete.','source':ref(pathlib.Path(__file__)),'created_at':datetime.datetime.now(datetime.timezone.utc).isoformat()}
    p=BASE/'foundations-RB-integrated-stage1-final-manager-inspection.json'
    raw=(json.dumps(out,indent=2)+'\n').encode();assert len(raw)<=250000
    with p.open('xb') as f:f.write(raw)
    print(json.dumps({'inspection':ref(p),'bytes':len(raw),'refs':len(checked),'owned_files':len(actual),'status':out['status']}),flush=True)
if __name__=='__main__':inspect()
