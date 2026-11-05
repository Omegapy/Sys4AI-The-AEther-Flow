"""Finite actual successor inspection; no validator invocation or canonical write."""
from team import *
import datetime

T = TASKDIR / 'task.json'
W = TASKDIR / 'artifacts/orchestration/work/G5-CORPUS-A/round5'
C = W / 'correction1'
task_ref = ref(T)
s = state()
assert s['revision'] == 1566 and task_ref['sha256'] == 'b0c2733d200cf2b015af4636466cc3468398d0c3a06a3d6e7d2ffcf7f1479c93'
o = s['orchestration']; a = o['assignments']['G5-CORPUS-A']; st = o['subtasks']['CORPUS-INVENTORY']
assert s['status'] == 'open' and o['stage'] == 'active' and o['writer'] == '/root/migration_manager_g5'
assert o['generation'] == 5 and a['state'] == 'active' and st['round'] == 5
seen = {}
def check(v):
    if isinstance(v, dict):
        if isinstance(v.get('path'), str) and isinstance(v.get('sha256'), str):
            r = {k:v[k] for k in ('path','sha256')}
            assert ref(r['path']) == r, r
            seen[(r['path'],r['sha256'])] = r
        for x in v.values(): check(x)
    elif isinstance(v, list):
        for x in v: check(x)
def load(path):
    r=ref(path); seen[(r['path'],r['sha256'])]=r
    v=json.loads((ROOT/r['path']).read_bytes()); check(v); return v
candidate_ref=ref(C/'candidate.json')
assert candidate_ref['sha256']=='b7dce8cb235726085bf8e99bc9e5710b21cd1f86d95e672ed4dbf7b92878b2ba'
c=load(C/'candidate.json')
assert (C/'candidate.json').stat().st_size==33615 and c['assignment_id']=='G5-CORPUS-A'
assert c['round']==5 and c['correction']==1 and c['baseline']['sha256']==st['digest']
assert c['contract'] in a['context'] and c['original_candidate_id']=='G5-CANDIDATE-CORPUS-A-R5'
assert c['status']=='complete_current_corrected_proposal_pending_same_mapped_review'
assert len(c['criteria'])==3 and [x['criterion'] for x in c['criteria']]==st['baseline']['criteria']
assert [x['id'] for x in c['finding_dispositions']]==['RA-R5-01']
assert c['finding_dispositions'][0]['status']=='addressed_in_candidate_pending_same_RA_review'
source_ins=load(BASE/'corpus-A-reader-round5-correction1-source-inspection.json')
page_ins=load(BASE/'corpus-A-reader-round5-correction1-page-inspection.json')
assert source_ins['status']=='finite_source_metadata_comparison_passed_delivery_and_final_pending'
assert page_ins['status']=='all_six_current_pages_directly_inspected'
assert page_ins['source']==c['exposition'] and page_ins['pdf']==c['delivery']['pdf']
idx=load(c['inventory']['path']); sem=load(c['semantic_assessment']['path']); impl=load(c['implementation_contract']['path'])
validation=load(c['structural_validation']['path']); assert validation['status']=='passed_finite_data_and_source_correction'
assert c['inventory']==sem['index']==impl['current_index']==impl['selected_corpus_inventory']['index']==validation['current_index']
assert idx['version']==c['version']==impl['selected_corpus_inventory']['version']
assert c['inventory']==c['delivery']['exact_index_data'] and c['evidence_lineage']==c['delivery']['exact_lineage_data']
prior=load(W/'implementation-contract-current.json')
assert impl['document_updates']==prior['document_updates'] and len(impl['document_updates'])==9
assert len(impl['data_reference_replacements'])==13
for i,(old,new) in enumerate(zip(prior['data_reference_replacements'],impl['data_reference_replacements'])):
    assert old['from']==new['from']
    if i==12: assert new['to']==c['inventory']
    else: assert old==new
allowed={'version','index','current_semantic_assessment','current_reader_applicability','current_evidence_lineage','historical_round5_proposal_metadata'}
si=impl['selected_corpus_inventory']; pi=prior['selected_corpus_inventory']
assert all(si[k]==v for k,v in pi.items() if k not in allowed)
assert set(si)-set(pi)=={'historical_round5_proposal_metadata'}
for k in set(prior)|set(impl):
    if k not in {'current_index','data_reference_replacements','selected_corpus_inventory','preparation_predecessor','correction_lineage','correction_scope'}: assert impl.get(k)==prior.get(k),k
assert impl['preparation_predecessor']==ref(W/'implementation-contract-current.json')
assert impl['exact_preimage']==ref('Research/lean-migration-map.json')
for pr in c['preservation']: load(pr['path'])
term=load(c['actual_terminal_state']['path']); ex=load(c['execution_register']['path'])
assert term['remaining_handles']==[] and term['new_shared_or_canonical_writes']==term['new_scientific_or_qualification_jobs']==0
assert term['task_revision']==s['revision'] and term['task_observed_sha256']==task_ref['sha256']
assert term['final_writer_pid']==4628 and term['protected_and_prior_files_rechecked']==696
assert ex['new_correction_phase_failures']==[]
for k in ['new_common_v2_invocations','new_legacy_reader_invocations','new_proof_export_qualification_runs']: assert ex[k]==0
native=load(ex['native']['path']); preparation=load(ex['before_revision_and_preparation']['path'])
for key in ['build_terminal','page_writer_terminal','promotion_terminal','freshness_terminal']: assert native[key]['exit_code']==0
for val in preparation.values(): assert val['exit_code']==0
load(ex['final_checkpoints']['path'])
for cr in c['collaboration_checkpoints']:
    obs=load(cr['path']); assert obs.get('exit_code',obs.get('returncode'))==0 and obs['stderr']==''
    value=json.loads(obs['stdout']); assert value['remaining']==0
    if 'items' in value: assert value['items']==[] and value['total']==value['returned']==0
    else: assert value['requests']==[]
load(c['read_completion']['path'])
d=c['delivery']; manifest=load(d['manifest']['path']); layout=load(d['all_page_review']['path']); attempt=load(layout['candidate']['path']); accepted=load(d['accepted_record']['path']); pointer=load(d['current_pointer']['path'])
assert page_ins['candidate']==layout['candidate']==accepted['candidate']
assert accepted['layout_review']==d['all_page_review'] and accepted['state']=='accepted' and attempt['state']=='pending_review'
for key in attempt:
    if key not in {'candidate','layout_review','state'}: assert accepted[key]==attempt[key],key
assert accepted['manifest']==d['manifest'] and accepted['owner']==manifest['owner']
assert d['accepted_record'] in [v for v in pointer.values() if isinstance(v,dict)]
assert accepted['documents'][0]['page_previews']==page_ins['pages'] and accepted['documents'][0]['page_count']==6
native_rows=[]
for document in accepted['documents']:
    detail=load(document['detail']['path'])
    assert detail['document_contract']==manifest['documents'][0]
    for key in ['compile_run','query_run','pdf_run']:
        nr=load(detail[key]['path'])
        assert nr['status']=='passed' and nr['exit_code']==0 and nr['terminal_reaped'] and nr['descendants_terminal']
        assert not nr['remaining_processes'] and not nr['errors'] and not nr['descendant_inventory_unknown']
        native_rows.append({'kind':key,'record':detail[key],'elapsed_seconds':nr['elapsed_seconds'],'peak_sampled_rss_bytes':nr['peak_sampled_rss_bytes'],'limits':nr['limits']})
    load(detail['inspection']['path']); load(detail['dependencies']['path'])
for key in ['build_execution','promotion_execution']:
    value=load(d[key]['path']); assert value['exit_code']==0 and value['process_terminal'] and json.loads(value['stdout'])==value['result']
fresh=load(d['freshness']['path']); assert fresh['result']['status']=='current' and fresh['result']['checkpoint']=='final_delivery'
assert fresh['accepted_record']==fresh['result']['record']==d['accepted_record'] and fresh['new_native_operations']==0
pids=term['known_processes']+[4628]
ps=subprocess.run(['ps','-p',','.join(map(str,pids)),'-o','pid=,ppid=,stat=,args='],capture_output=True,text=True)
assert ps.returncode==1 and ps.stdout.strip()==''
terminal_ref=ref(BASE/'corpus-A-reader-round5-correction1-native-terminal-observation.json');nt=load(terminal_ref['path'])
assert nt['receipt']['result']['agents']==[{'agent_name':a['native_id'],'agent_status':'completed'}]
assert nt['reported_final_writer']=={'pid':4628,'chunk_id':'c3ce3f','exit_code':0,'session_id':None}
assert ref(T)==task_ref
refs=list(seen.values()); shards=[]
for i in range(0,len(refs),200):
    p=BASE/('corpus-A-reader-round5-correction1-final-evidence-'+str(i//200+1)+'.json')
    with p.open('x') as f:json.dump({'references':refs[i:i+200]},f,indent=2);f.write('\n')
    assert p.stat().st_size<=250000;shards.append(ref(p))
value={'status':'passed_for_current_successor_collection','task_observation':task_ref,'task_revision':s['revision'],'source':candidate_ref,'bytes':33615,'corrected_finding':'RA-R5-01','same_ra_review_required':True,'owned_writes_stopped':True,'remaining_handles':[],'final_writer':nt['reported_final_writer'],'native_terminal':terminal_ref,'source_inspection':ref(BASE/'corpus-A-reader-round5-correction1-source-inspection.json'),'page_inspection':ref(BASE/'corpus-A-reader-round5-correction1-page-inspection.json'),'reference_count':len(refs),'evidence_shards':shards,'native_operations':native_rows,'preserved_prior_protected_files':696,'process_observation':{'argv':ps.args,'exit_code':ps.returncode,'stdout':ps.stdout,'stderr':ps.stderr},'actual_criteria_scope':'Three original criteria represented; finite corrected metadata/source/implementation references and six current pages inspected. Original whole scientific assessment retained at exact unchanged42leaves/138rows. This permits current candidate identity collection, not a same-RA pass or senior acceptance.','read_scope':'Candidate operational/criteria bodies read0e6e15 and omitted preservation refs ba3d0a. Native/preservation/implementation initial overlong4164a7 recovered by complete leaf diff/terminal projection e156dd and actual checkpoint/native schema310ebd. Actual producer source of public delivery/freshness read; no new validator/native invocation.','next':'Three serial owner events only, then same RA exact successor material re-review; preserve unchanged B and all33requirements/34units/ninepapers.'}
p=BASE/'corpus-A-reader-round5-correction1-final-inspection.json'
with p.open('x') as f:json.dump(value,f,indent=2);f.write('\n')
assert p.stat().st_size<=250000
print(json.dumps({'inspection':ref(p),'references':len(refs),'bytes_checked':sum((ROOT/r['path']).stat().st_size for r in refs),'native_operations':len(native_rows),'all_known_pids_absent':True,'task_revision':s['revision']}),flush=True)
