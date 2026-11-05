"""Current exact finite installation/terminal inspection, with attributed reuse."""
from team import *
W=ROOT/'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/work/G5-CORPUS-IMPL/round4'
def load(p):return json.loads(p.read_bytes())
def two(r):return {k:r[k] for k in ('path','sha256')}
def keep(name,v):
    p=BASE/name
    with p.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
    return ref(p)
s=state();assert s['revision']==1370 and s['status']=='open'
a=s['orchestration']['assignments']['G5-CORPUS-IMPL'];assert a['state']=='active' and a['round']==4
hr=ref(W/'implementation-handoff.json');assert hr['sha256']=='ad2e2bc6aa094603982ca65bf3f67f4c44a38b866096eca0f548677c20392473'
h=load(ROOT/hr['path']);tr=ref(BASE/'corpus-IMPL-round4-terminal-observation.json');t=load(ROOT/tr['path'])
assert t['source']==hr and t['writer_terminal']=={'tool':'exec_command','chunk_id':'2a5146','exit_code':0,'pid':75856,'attribution':'Actual same-native owner completion message; manager did not consume the writer session.'}
native=t['receipt']['result']['agents'][0];assert native['agent_name']==a['native_id'] and set(native['agent_status'])=={'completed'}
assert hr['sha256'] in native['agent_status']['completed'] and t['writes_stopped']
assert t['manager_process_observation']['returncode']==1 and not t['manager_process_observation']['stdout'] and not t['manager_process_observation']['stderr']
assert h['assignment_id']==a['assignment_id'] and h['native_id']==a['native_id'] and h['round']==4 and h['generation']==5
assert h['acceptance_id']==a['acceptance_id']=='G5-ACCEPTANCE-CORPUS-R4'
assert h['current_task']['revision']==1370 and two(h['current_task']['live_identity_at_handoff'])==ref(TASKDIR/'task.json')
assert [r['criterion'] for r in h['criteria']]==s['orchestration']['subtasks']['CORPUS-INVENTORY']['baseline']['criteria']
assert all(r['disposition']=='satisfied_at_exact_finite_inventory_implementation_scope' and r['observation'] and r['evidence'] for r in h['criteria'])
assert h['all_criteria_count']==3 and h['prohibited_writes_performed'] is False
post=load(ROOT/h['post_publication_validation']['path']);pre=load(ROOT/h['pre_publication_validation']['path'])
pres=load(ROOT/h['final_preservation']['path'])
assert post['status']=='passed' and post['phase']=='post_publication' and pre['status']=='passed'
assert h['validation_counts']==post['checks']
for k,n in [('canonical_claims',138),('source_requirements',220),('source_groups',190),('selected_data_leaves',42),('resolved_data_pointers',2955),('all_dependency_mirrors',452),('exact_reference_substitutions',27),('owner_packets',10),('unique_homes',64),('prior_own_files_preserved',90)]:assert post['checks'][k]==n,k
assert post['checks']['identity_checked_pointer_kinds']['owned_obligation_row']==106
assert len(post['checks']['additional_nonowner_consumer_routes'])==16
assert pres['selected_reference_drift']==pres['prior_own_drift']==[]
assert pres['selected_references_rehashed']==h['exact_selected_reference_count']==len(post['reference_manifest'])==471
assert sum(r['bytes'] for r in post['reference_manifest'])==h['selected_reference_bytes']==pres['selected_reference_bytes_rehashed']==29353584
assert pres['prior_own_files_rehashed']==90 and pres['map_equals_staged_bytes']
support=post['checks']['common_public_observation_current_applicability']
assert support==h['support_identity_evidence']['actual_current_checks']==pres['support_identity_post_write']
assert support['identity_count']==1480 and support['bytes_hashed']==4820333403 and support['historical_task_revision']==1332
assert support['public_validator_calls_here']==support['native_jobs_here']==0
assert h['native_export_boundary']['bytes']==2000000000 and h['native_export_boundary']['separate_pdf_document_bytes']==134217728
assert h['native_design_reuse']['new_native_jobs']==0 and pres['native_jobs_started']==pres['public_research_validator_calls']==pres['proof_export_qualification_jobs']==0
assert h['installed_map']['sha256']=='4bf7ac62c126827aa91254dd2e0a1f28bf5794eda9f305527cdfeb8a4fb17e0e'
assert (ROOT/h['installed_map']['path']).read_bytes()==(ROOT/h['staged_successor']['path']).read_bytes()
installed=load(BASE/'corpus-manager-IMPL-round4-installed-map-check.json')
assert installed['same_bytes'] and installed['live_map']==two(h['installed_map'])
staged=load(BASE/'corpus-manager-IMPL-round4-staged-map-inspection.json')
assert staged['complete_expected_json_value_equal'] and staged['exact_diff_regenerated']
assert staged['staged_map']['sha256']==h['installed_map']['sha256']
assert all(x['exit_code']==0 for x in pres['actual_outer_terminals'] if x['phase']!='actual pre-call local assertion failure')
assert next(x for x in pres['actual_outer_terminals'] if x['phase']=='actual pre-call local assertion failure')['exit_code']==1
for record in [h['stage_execution'],h['publication']['execution']]:
    run=load(ROOT/record['path']);assert run['exit_code']==0 and not run['stderr']
    rows=[json.loads(line) for line in run['stdout'].splitlines() if line]
    assert len(rows)==11 and rows[-1]['checks']==(pre if record==h['stage_execution'] else post)['checks']
for record in h['collaboration']['checkpoints']:
    run=load(ROOT/record['path']);assert run['exit_code']==0 and not run['stderr']
    result=json.loads(run['stdout']);assert result['remaining']==0
    if 'pending' in run['phase']:assert result['requests']==[]
    else:assert result['returned']==result['total']==1 and result['items'][0]['message']['message_id']=='G5-CORPUS-IMPL.impl_d02_status_r1'
assert load(W/'checkpoint-final-handoff.json')['stdout']==load(W/'checkpoint-before-candidate.json')['stdout']
refs={}
def walk(v):
    if isinstance(v,dict):
        if isinstance(v.get('path'),str) and isinstance(v.get('sha256'),str):
            r=two(v);assert r['path'] not in refs or refs[r['path']]==r,r['path'];refs[r['path']]=r
        for child in v.values():walk(child)
    elif isinstance(v,list):
        for child in v:walk(child)
for v in [h,pres,post['reference_manifest'],load(W/'prior-files.json'),hr,tr,ref(BASE/'corpus-manager-IMPL-round4-installed-map-check.json'),ref(BASE/'corpus-manager-IMPL-round4-staged-map-inspection.json')]:walk(v)
size=0
for r in refs.values():assert ref(ROOT/r['path'])==r,r;size+=(ROOT/r['path']).stat().st_size
rf=keep('corpus-manager-IMPL-round4-reference-check.json',{'references':list(refs.values()),'count':len(refs),'bytes':size,'mismatches':[],'scope':'Exact selected final/preservation/own evidence references. The separate1480 runtime/support identities are actual owner post-write streaming checks whose unchanged source/results are bound here, not independently rehashed again by manager.'})
checks=[two(h['post_publication_validation']),two(h['publication']['execution']),two(h['publication']['reopen']),two(h['final_preservation']),two(h['checker_provenance']),two(h['actual_local_failures_and_limits'][0]['record']),ref(BASE/'corpus-manager-IMPL-round4-installed-map-check.json'),ref(BASE/'corpus-manager-IMPL-round4-staged-map-inspection.json'),rf]
assert all((ROOT/r['path']).stat().st_size<=250000 for r in checks)
criteria=[{'criterion':r['criterion'],'evidence':r['observation']+' Manager full final012926, complete executed source0c3f95/c24e17/79f676/4f6f57, actual terminal/checkpoint review7abdc5, full expected-map comparisonb8e767da and installed byte equality050707a4 independently support the finite installed scope.'} for r in h['criteria']]
assert state()['revision']==1370
ir=keep('corpus-manager-IMPL-round4-inspection.json',{'kind':'current_exact_inventory_implementation_inspection','status':'passed','task_revision':1370,'task':ref(TASKDIR/'task.json'),'handoff':hr,'terminal_observation':tr,'owned_processes_stopped':True,'installed_map':two(h['installed_map']),'preimage':two(h['exact_preimage']),'criteria':criteria,'reference_check':rf,'result_checks':checks,'postpublication_checks':post['checks'],'accepted_synthesis':h['accepted_synthesis'],'accepted_inventory':h['accepted_inventory'],'finite_contract':h['finite_contract'],'source_reading':['Full immutable handoff012926 and final preservation metadata/actual terminalsce4728/7abdc5; exact471reference manifest plus90priorfiles independently rehashed.','Complete executed source0c3f95/c24e17/79f676 and support4f6f57; exact source hashesca37f5.','Complete expected JSON-value/diff comparison5f8a35 and actual installed byte/source-return verificationf6012a; semantic/source and page review remains attributed to the accepted senior/reviewers.'],'limitations':[post['limits'],h['remaining'],'All three distinct exposure incidents and omitted-content/chronology limits remain; no pristine-context or new proof claim.','G5 common observation is reused at actual Task1332 with exact current owner support checks. No new public/native/proof/qualification invocation or reread of all historical manuscripts/pages by manager.','Raw Task projection is not a public producer return; genuine current collaboration calls are separately preserved. Actual local pre-call assertion, display IndexError and bounded truncation/recovery remain attributable.','Finite single-map replacement and separate evidence writes; no cross-file atomicity or new future-owner admission.'],'learning_disposition':{'source':h['learning_handoff'],'status':'retained_for_existing_manager_completion_deduplication','reason':'Concrete local assumptions corrected and evidence retained. No extra knowledge writer or global memory publication.'}})
print(json.dumps({'inspection':ir,'reference_check':rf,'refs':len(refs),'bytes':size}),flush=True)
