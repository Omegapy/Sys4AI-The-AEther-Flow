"""Conditional R9 final inspection. Align actual returned fields/terminals before use; no producer replay."""
from operate import *
import time

def main():
    started=time.monotonic();s=state();initial_task=ref(TASKDIR/'task.json');assert s['status']=='open' and s['orchestration']['writer']=='/root/migration_manager_g5' and s['orchestration']['stage']=='active'
    w=TASKDIR/'artifacts/orchestration/work/G5-PROJECTOR-RB';d=w/'round9-integrated';refs={}
    def walk(v):
        if isinstance(v,dict):
            if set(v)=={'path','sha256'}:refs[(v['path'],v['sha256'])]=v
            else:
                for x in v.values():walk(x)
        elif isinstance(v,list):
            for x in v:walk(x)
    def read(r):
        assert ref(r['path'])==r,r
        walk(r);v=json.loads((ROOT/r['path']).read_bytes());walk(v);return v
    rr=ref(w/'integrated-review-round9.json');assert rr['sha256']==sys.argv[1], 'Exact actually returned final-review hash required'
    review=read(rr);a=s['orchestration']['assignments']['G5-PROJECTOR-RB']
    assert review['round']==9 and review['owner']['baseline']==a['baseline'] and review['native_identity']==a['native_id'] and review['mandatory_defects']==[]
    assert review['status']=='integrated_positive_review_complete' and review['acceptance']=='G5-ACCEPTANCE-PROJECTOR-R9'
    assert [x['criterion'] for x in review['criterion_findings']]==s['orchestration']['subtasks']['PROJECTOR']['baseline']['criteria']
    assert (ROOT/review['owner']['admission']['path']).read_bytes()==(TASKDIR/'task.json').read_bytes()
    terminal_ref=ref(BASE/'projector-final-RB-reader-round9-terminal-observation.json');terminal=read(terminal_ref)
    entry=next(x for x in terminal['native_receipt']['result']['agents'] if x['agent_name']==a['native_id'])
    assert set(entry['agent_status'])=={'completed'} and terminal['actual_final_writer']['chunk_id'] in entry['agent_status']['completed']
    assert terminal['actual_final_writer']['exit_code']==0
    assert terminal['all_owned_handles_stopped'] and terminal['writes_stopped'] and not terminal['remaining_handles']
    positive=read(review['positive_handoff']);assert review['source']==positive['source'] and review['exports']==positive['exports'] and review['target']==positive['target'] and review['source_model']==positive['source_model']
    assert review['typed_evidence']==positive['typed'] and review['retained_native_runs']==positive['runs']
    for key,kind,scopes in [('scientific_review','formal_scientific_review',['assumptions','definitions','instances','coercions','origin','domain','noncircularity']),('nonvacuity_review','formal_nonvacuity_review',['admissible_model','hypotheses_satisfied'])]:
        leaf=read(review[key]);assert leaf['kind']==kind and leaf['scope']==scopes and leaf['decision']=='approved' and not leaf['recovery_claim']
        assert leaf['owner']==review['owner'] and leaf['owner']['binding']!=positive['owner']['binding']
        for field in ['target','source_model','exports']:assert leaf[field]==positive[field]
    assessment=read(review['scientific_assessment']);assert all(assessment[k]==v for k,v in review['scientific_reasoning'].items())
    audit=read(review['performed_checks']['pure_audit']);checks=review['performed_checks']
    assert audit['status']=='passed' and len(audit['checks'])==15 and checks['checks']==audit['checks'] and all(x['status']=='passed' for x in audit['checks'])
    assert checks['public_statement_results']==audit['statements'] and all(x['status']=='current' and x['proof']=='unverified' for x in audit['statements'])
    assert audit['native_calls']==0 and audit['native_entry_attempts']==[] and not audit['formal_acceptance']
    final=read(checks['final_current_owner_leaf_and_freshness_check']);assert final['status']=='passed' and final['native_calls']==0 and final['native_entry_attempts']==[] and not final['formal_acceptance_claimed']
    assert final['review_leaves']=={k:review[k] for k in ['scientific_review','nonvacuity_review']}
    delivery=review['review_delivery'];accepted=read(delivery['accepted']);candidate=read(delivery['candidate_build']);pointer=read(delivery['current_pointer'])
    assert accepted['state']=='accepted' and accepted['candidate']==delivery['candidate_build'] and accepted['layout_review']==delivery['layout_review']
    assert {k for k in candidate if candidate[k]!=accepted[k]}=={'state','candidate','layout_review'} and set(candidate)==set(accepted)
    assert pointer['record']==delivery['accepted'] and pointer['state']=='current' and pointer['latest_failure'] is None
    assert final['own_review_handoff_freshness']==delivery['handoff_freshness'] and delivery['handoff_freshness']['status']=='current' and delivery['handoff_freshness']['record']==delivery['accepted']
    doc=accepted['documents'][0];detail=read(doc['detail']);assert doc['page_count']==len(delivery['pages']) and doc['page_count']>0 and doc['page_previews']==delivery['pages'] and doc['outputs']==[delivery['pdf']]
    assert doc['sources']==delivery['source_dependency_font_closure'] and detail['document_contract']['channel']=='research_draft'
    meta=read(detail['inspection']);assert meta['metadata']['author']==meta['metadata']['creationDate']==meta['metadata']['modDate']==''
    page_ref=ref(BASE/'projector-final-RB-reader-round9-page-inspection.json');pages=read(page_ref);assert pages['candidate']==delivery['candidate_build'] and pages['pages']==delivery['pages'] and pages['pdf']==delivery['pdf'] and pages['pages_inspected']==list(range(1,doc['page_count']+1))
    source_ref=ref(BASE/'projector-final-RB-reader-round9-source-inspection.json');source=read(source_ref);assert source['source']==delivery['typst'] and source['scientific_assessment']==review['scientific_assessment']
    for key in ['compile_run','query_run','pdf_run']:
        v=read(detail[key]);assert v['status']=='passed' and v['exit_code']==0 and v['terminal_reaped'] and v['descendants_terminal']
        assert v['remaining_processes']==v['errors']==[] and not v['descendant_inventory_unknown'] and v['stop_reason'] is None and v['stderr']==''
        assert hashlib.sha256(v['policy'].encode()).hexdigest()==v['policy_sha256']
    shell=read(review['handoff']['shell_receipts'])
    assert shell['all_children_terminal'] and shell['active_handles']==[]
    assert set(shell['actual_terminal_receipts'])==set(terminal['observed_operations'])
    for name,v in shell['actual_terminal_receipts'].items():
        actual=read(v['receipt'])['observations'];known=terminal['observed_operations'][name]
        assert actual[-1]['exit_code']==v['exit_code']==known['exit_code']==0
        assert actual[-1]['chunk_id']==v['final_chunk']==known['final_chunk'] and 'session_id' not in actual[-1]
        handles=sorted(set(x['session_id'] for x in actual if 'session_id' in x))
        assert handles==v['handles']==known['handles']
    for cp in review['collaboration']['four_checkpoints']:
        v=read(cp);assert v['children_all_waited'] and v['native_calls']==0 and len(v['results'])==3
        for row in v['results']:
            e=read(row['reference']);result=json.loads(e['stdout']);assert e['exit_code']==0 and e['stderr']=='' and result==row['result']
            assert not result['remaining'] and not result.get('items',[]) and not result.get('requests',[])
    preservation=read(review['preservation']['baseline']);assert isinstance(preservation,list) and preservation;prior_count=len(preservation)
    assert final['prior_namespace_preservation']=={'checked':prior_count,'mismatches':[]} and final['direct_and_selected_input_preservation']=={'checked':89,'mismatches':[]}
    assert len(a['context'])==25 and len(json.loads((ROOT/a['context'][2]['path']).read_bytes())['selected_inputs'])==52
    assert read(ref(BASE/'projector-final-RB-reader-round9-read-inspection.json'))['guidance_count']==12
    read(review['read_provenance']);walk(a['context']);packet=json.loads((ROOT/a['context'][2]['path']).read_bytes());walk(packet['selected_inputs'])
    walk(ref(BASE/'projector-final-RB-reader-round9-read-inspection.json'))
    # Required acknowledgement remains an immutable leaf here; its explicitly
    # historical producer and read-time Task refs were resolved in the exact prior read inspection.
    total=0
    for r in refs.values():
        p=ROOT/r['path'];h=hashlib.sha256()
        with p.open('rb') as f:
            for chunk in iter(lambda:f.read(1024*1024),b''):h.update(chunk)
        assert h.hexdigest()==r['sha256'],r;total+=p.stat().st_size
    assert review['handoff']['all_owned_handles_terminal'] and review['handoff']['active_handles']==[] and review['handoff']['original_TASK_009_lifecycle']=='Completed historical lifecycle; current affected acceptance and original015/full plan duties remain separate.' and not review['handoff']['whole_plan_complete']
    assert ref(TASKDIR/'task.json')==initial_task and initial_task['sha256']==review['owner']['admission']['sha256']
    inventory_path=BASE/'projector-final-RB-reader-round9-reference-inventory.json'
    with inventory_path.open('x') as f:json.dump({'references':list(refs.values()),'count':len(refs),'bytes':total,'scope':'Complete exact final inspection reference inventory; every listed file was hashed above.'},f,indent=2);f.write('\n')
    result={'status':'passed_current_integrated_review_only','task_revision':s['revision'],'task_snapshot':review['owner']['admission'],'review':rr,'actual_native_terminal':terminal_ref,'scientific_review':review['scientific_review'],'nonvacuity_review':review['nonvacuity_review'],'positive_handoff':review['positive_handoff'],'criteria':review['criterion_findings'],'source_inspection':source_ref,'page_inspection':page_ref,'accepted_draft':delivery['accepted'],'freshness':delivery['handoff_freshness'],'shell_terminals':review['handoff']['shell_receipts'],'read_scope':'Actual current scientific/source assessment and every-page manager inspections are mandatory bound records. Complete saved owner outcomes, actual terminal metadata and exact byte identity are inspected here; no public/native validator replay','reference_count':len(refs),'bytes_rehashed':total,'reference_inventory':ref(inventory_path),'mismatches':0,'prior_files':prior_count,'current_direct_and_selected_refs':final['direct_and_selected_input_preservation']['checked'],'manager_native_or_semantic_reruns':0,'mandatory_findings':[],'remaining':review['remaining_owner_duties'],'elapsed_seconds':time.monotonic()-started}
    p=BASE/'projector-final-RB-reader-round9-manager-inspection.json'
    with p.open('x') as f:json.dump(result,f,indent=2);f.write('\n')
    print(json.dumps({'inspection':ref(p),'references':len(refs),'bytes':total}),flush=True)

if __name__=='__main__':main()
