"""Actual current finite installation and stopped-owner inspection; no replay."""
from team import *
W=ROOT/'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/work/G5-CORPUS-IMPL/round5'
def load(p):return json.loads(p.read_bytes())
def two(r):return {k:r[k] for k in ('path','sha256')}
def keep(name,v):
    p=BASE/name
    with p.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
    return ref(p)
s=state();task=ref(TASKDIR/'task.json');assert s['revision']==1582 and s['status']=='open'
a=s['orchestration']['assignments']['G5-CORPUS-IMPL'];assert a['state']=='active' and a['round']==5
hr=ref(W/'implementation-handoff-correction1.json');assert hr['sha256']=='a4e775cc4fbb0f3d831c4c07c19a384fcb879f492e003c9dce681ec61f695d7f'
h=load(ROOT/hr['path']);tr=ref(BASE/'corpus-IMPL-reader-round5-terminal-observation.json');t=load(ROOT/tr['path'])
assert t['source']==hr and t['writer_terminal']['exit_code']==0 and t['writer_terminal']['chunk_id']=='5a2c85' and t['writer_terminal']['pid']==13598
native=t['receipt']['result']['agents'][0]
assert native['agent_name']==a['native_id'] and set(native['agent_status'])=={'completed'}
assert str(ROOT/hr['path']) in native['agent_status']['completed'] and t['writes_stopped'] and not t['remaining_owned_handles']
assert t['manager_process_observation']['returncode']==1 and not t['manager_process_observation']['stdout'] and not t['manager_process_observation']['stderr']
assert h['assignment_id']==a['assignment_id'] and h['native_id']==a['native_id'] and h['round']==5 and h['generation']==5
assert h['acceptance_id']==a['acceptance_id']=='G5-ACCEPTANCE-CORPUS-R5'
assert two(h['current_task'])==task and t['revision']==1582
assert [r['criterion'] for r in h['criteria']]==s['orchestration']['subtasks']['CORPUS-INVENTORY']['baseline']['criteria']
assert all(r['status']=='passed_for_exact_accepted_finite_map_implementation' and r['observations'] and r['evidence'] for r in h['criteria'])
assert h['all_criteria_count']==3 and h['prohibited_writes_performed']==[]
post=load(ROOT/h['post_publication_validation']['path']);pre=load(ROOT/h['pre_publication_validation']['path']);pres=load(ROOT/h['final_preservation']['path'])
assert post['status']=='passed' and post['phase']=='post_publication' and pre['status']=='passed' and pre['phase']=='pre_publication'
assert h['validation_counts']==post['checks']
for k,n in [('canonical_claims',138),('source_requirements',220),('source_groups',190),('selected_data_leaves',42),('resolved_data_pointers',2965),('all_dependency_mirrors',452),('exact_reference_substitutions',27),('owner_packets',10),('unique_homes',64),('prior_own_files_preserved',118)]:assert post['checks'][k]==n,k
assert post['checks']['identity_checked_pointer_kinds']['owned_obligation_row']==106
assert len(post['checks']['additional_nonowner_consumer_routes'])==16
assert pres['all_prior_files_currently_exact'] and pres['all_selected_reference_bytes_reopened_exact']
assert pres['selected_reference_count']==h['exact_selected_reference_count']==len(post['reference_manifest'])==533
assert sum(r['bytes'] for r in post['reference_manifest'])==h['selected_reference_bytes']==pres['selected_reference_bytes']==31786770
assert pres['prior_file_count']==118 and pres['staged_map_exactly_equal'] and pres['manager_preimage_exactly_equal']
support=post['checks']['common_public_observation_current_applicability']
assert support==pres['support_identity_observation']
assert support['identity_count']==1796 and support['bytes_hashed']==4873118991 and support['historical_task_revision']==1543
assert support['public_validator_calls_here']==support['native_jobs_here']==0
assert h['native_export_boundary']['native_export_bytes']==2000000000 and h['native_export_boundary']['separate_PDF_document_bytes']==134217728
assert all(v==0 for v in h['native_design_reuse']['own_operations'].values())
assert h['native_design_reuse']['exact_reference_count']==len(pres['accepted_native_design_reference_checks'])==15
assert h['installed_map']['sha256']=='81cc703cdf8e162f13dc04c9b3d7bbb1266eb75636fcc85592d294f417588a7f'
assert (ROOT/h['installed_map']['path']).read_bytes()==(ROOT/h['staged_successor']['path']).read_bytes()
assert not (W/'map-publication.tmp').exists()
installed=load(BASE/'corpus-manager-IMPL-reader-round5-installed-map-check.json');staged=load(BASE/'corpus-manager-IMPL-reader-round5-staged-map-inspection.json')
assert installed['same_bytes'] and installed['live_map']==two(h['installed_map'])
assert staged['complete_expected_json_value_equal'] and staged['exact_diff_regenerated'] and staged['staged_map']['sha256']==h['installed_map']['sha256']
for record,report in [(h['stage_execution']['successful_correction'],pre),(h['publication']['execution'],post)]:
    run=load(ROOT/record['path']);assert run['exit_code']==0 and not run['stderr']
    rows=[json.loads(line) for line in run['stdout'].splitlines() if line]
    assert len(rows)==13 and rows[-1]['checks']==report['checks']
failed=load(ROOT/h['stage_execution']['preserved_failure']['path']);assert failed['exit_code']==1 and failed['stderr']
for key in ['before_start','before_shared_interface','before_candidate','before_corrected_candidate','before_final_handoff','pending']:
    run=load(ROOT/h['collaboration'][key]['path']);assert run['exit_code']==0 and not run['stderr']
    result=json.loads(run['stdout']);assert result['remaining']==0
    if key=='pending':assert result['requests']==[]
    else:assert result['returned']==result['total']==1 and result['items'][0]['message']['message_id']=='G5-CORPUS-IMPL.impl_d02_status_r1'
assert load(W/'checkpoint-final-handoff.json')['stdout']==load(W/'checkpoint-before-candidate.json')['stdout']
old=load(ROOT/h['handoff_count_correction']['preserved_previous_handoff']['path']);expected=copy.deepcopy(old)
expected['native_design_reuse']['attribution']=expected['native_design_reuse']['attribution'].replace('All16 supplied','All15 supplied')
expected['native_design_reuse']['exact_reference_count']=15
expected['stopped_write_return']['final_serializer_pid']=13598
expected['handoff_count_correction']=h['handoff_count_correction'];assert expected==h
assert h['handoff_count_correction']['previous_actual_terminal']=={'chunk_id':'a37647','exit_code':0,'writer_pid':13560}
assert h['stopped_write_return']['owned_background_jobs']==[]
refs={}
def walk(v):
    if isinstance(v,dict):
        if isinstance(v.get('path'),str) and isinstance(v.get('sha256'),str):
            r=two(v);assert r['path'] not in refs or refs[r['path']]==r,r['path'];refs[r['path']]=r
        for child in v.values():walk(child)
    elif isinstance(v,list):
        for child in v:walk(child)
for v in [h,pres,post['reference_manifest'],load(W/'prior-files.json'),hr,tr,ref(BASE/'corpus-manager-IMPL-reader-round5-installed-map-check.json'),ref(BASE/'corpus-manager-IMPL-reader-round5-staged-map-inspection.json')]:walk(v)
size=0
for r in refs.values():assert ref(ROOT/r['path'])==r,r;size+=(ROOT/r['path']).stat().st_size
rf=keep('corpus-manager-IMPL-reader-round5-reference-check.json',{'references':list(refs.values()),'count':len(refs),'bytes':size,'mismatches':[],'scope':'Exact selected final/preservation/own evidence references. Separate1796 runtime/support identities remain attributable to actual owner post-write streaming checks and fully inspected source/results; not independently rehashed again by manager.'})
checks=[two(h['post_publication_validation']),two(h['publication']['execution']),two(h['publication']['reopen']),two(h['final_preservation']),two(h['checker_provenance']),two(h['checker_correction']),two(h['stage_execution']['preserved_failure']),two(h['handoff_count_correction']['preserved_previous_handoff']),ref(BASE/'corpus-manager-IMPL-reader-round5-installed-map-check.json'),ref(BASE/'corpus-manager-IMPL-reader-round5-staged-map-inspection.json'),rf]
assert all((ROOT/r['path']).stat().st_size<=250000 for r in checks)
criteria=[{'criterion':r['criterion'],'evidence':r['observations']+' Manager complete source/delta review, full expected map/diff reconstruction1ce6b93c and actual installed bytes766f1f92, all exact selected references, genuine native completed and actual writer/PID terminals independently support this finite installed scope. Prior scientific and twelve-page inspection remain attributable to current mapped reviews/accepted senior and G5.'} for r in h['criteria']]
assert ref(TASKDIR/'task.json')==task
ir=keep('corpus-manager-IMPL-reader-round5-inspection.json',{'kind':'current_exact_inventory_implementation_inspection','status':'passed','task_revision':1582,'task':task,'handoff':hr,'terminal_observation':tr,'owned_processes_stopped':True,'installed_map':two(h['installed_map']),'preimage':two(h['exact_preimage']),'criteria':criteria,'reference_check':rf,'result_checks':checks,'postpublication_checks':post['checks'],'accepted_synthesis':h['accepted_synthesis'],'accepted_inventory':two(h['accepted_inventory']),'finite_contract':two(h['finite_contract']),'source_reading':['aedfa7/db8cc1/43e55a/b68e02 complete original driver;3bd97b complete support helper; c1dac1 complete corrected delta, exact identities60e425.','d3a712/64a903/4b55cb complete final fields except combined-output truncation within repeated validation_counts;57a026 proves that entire block equals complete c8e574 post-check read.','57a026 complete final preservation control fields/correction;004984 exact complete final handoff correction diff. All reference arrays independently verified here.','a21894 independent complete expected JSON value/diff; c8e574 actual installed byte/reopen/publisher-return equality;1c43fe exact native/writer/23-PID stop observation.'],'limitations':[post['limits'],h['remaining'],'All three distinct incidents, original/current corrected reviews and access-not-existence chronology retained. No pristine context or new proof claim.','G5 common observation retains actual Task1543/public owner attribution with actual current1796 owner identity checks. No duplicate public/native/proof/qualification or historical manuscript/page reread by manager.','Raw Task projection is not a public producer return; actual current collaboration calls separately preserved. Failed staging, narrow exact-reference correction, both owner display failures, manager pending-payload failure and corrected narrative count remain.','Finite single-map replacement plus separate evidence writes; no cross-file atomicity or new future-owner admission.'],'learning_disposition':{'source':h['learning_handoff'],'status':'retained_for_manager_completion_deduplication','reason':'Concrete exact-consumer-schema lesson already applied to constructor and current aggregate/registrar checks; no child or global knowledge write.'}})
print(json.dumps({'inspection':ir,'reference_check':rf,'references':len(refs),'bytes':size}),flush=True)
