"""Conditional exact current evidence inspection; no semantic/native replay.

Run only after the original final phase's actual successful terminal and exact
result-core hash are observed. Final aggregate/writer/native stop is separate.
"""
from team import *
from pathlib import Path
import time

started=time.monotonic();assert len(sys.argv)==2 and len(sys.argv[1])==64
raw=(TASKDIR/'task.json').read_bytes();s=json.loads(raw);assert s['revision']==1529 and s['orchestration']['writer']=='/root/migration_manager_g5'
w=ROOT/'Verification/aether-lean-typst-migration'/TASK/'work/G5-PROJECTOR-IMPL';d=w/'round9-final';seen={}
def exact(r):
    key=(r['path'],r['sha256'])
    if key not in seen:
        if Path(r['path']).is_absolute():assert r=={'path':'/usr/bin/sandbox-exec','sha256':'abc5bb136d6b5cce8fa85d789f78e3326c51ca60cae637b2064adfb67a1dcd9a'},r
        p=ROOT/r['path'];h=hashlib.sha256()
        with p.open('rb') as f:
            for chunk in iter(lambda:f.read(1024*1024),b''):h.update(chunk)
        assert h.hexdigest()==r['sha256'],r
        seen[key]={'reference':r,'bytes':p.stat().st_size}
def walk(v):
    if isinstance(v,dict):
        if isinstance(v.get('path'),str) and isinstance(v.get('sha256'),str):exact({'path':v['path'],'sha256':v['sha256']})
        for x in v.values():walk(x)
    elif isinstance(v,list):
        for x in v:walk(x)
def read(r):
    exact(r);v=json.loads((ROOT/r['path']).read_bytes());walk(v);return v
rr=ref(d/'result-core.json');assert rr['sha256']==sys.argv[1];r=read(rr)
assert r['task_revision']==1529 and r['round']==9 and r['acceptance']=='G5-ACCEPTANCE-PROJECTOR-R9'
assert r['binding']['actor']=='/root/migration_manager_g5/projector_impl' and (ROOT/r['owner']['admission']['path']).read_bytes()==raw
assert [x['criterion'] for x in r['criteria']]==s['orchestration']['subtasks']['PROJECTOR']['baseline']['criteria'] and all(x['status'].startswith('supported_') for x in r['criteria'])
assert r['new_native_runs']==r['scientific_records_authored']==0 and r['native_associations']==12
assert r['publish_check_calls']==3 and r['explicit_validate_record_calls']==1 and r['temporary_mutations_and_restorations']==4 and not r['native_and_process_entry_attempts']
contract=read(r['contract']);release=read(r['release']);route=contract['temporary_candidate_route'];assert route==release['temporary_candidate_route']
positive=read(r['positive_stage']);pub=read(r['positive_publication']);formal=read(r['positive_formal']);final=read(r['final_positive'])
assert pub['status']=='accepted_by_publish_check_and_its_real_validate_record' and pub['formal_check']==r['positive_formal']==final['result']['record'] and final['result']['status']=='current'
assert pub['payload']==formal and formal['admission']==r['owner'] and formal['exports']==positive['exports'] and formal['target']==positive['target']
assert formal['scientific_review']==[r['scientific_review']] and formal['nonvacuity_review']==[r['nonvacuity_review']]
assert final['result']['axioms']==['Classical.choice','Quot.sound','propext']
for k in ['scientific_review','nonvacuity_review']:
    leaf=read(r[k]);assert leaf['owner']['binding']['actor']=='/root/migration_manager_g5/projector_rb' and leaf['decision']=='approved' and not leaf['recovery_claim']
    assert all(leaf[x]==positive[x] for x in ['exports','target','source_model'])
assert r['source']==positive['source'] and r['source']['sha256']=='f4d497498c00c2e56772f1a985a9ffaaaab91e86010407d07cd21f6ba7f326da'
assert (ROOT/route['path']).read_bytes()==(ROOT/r['source']['path']).read_bytes()==(ROOT/route['immutable_positive_preimage']['path']).read_bytes()
errors=['formal_unapproved_axiom','formal_dependency_semantics_changed'];hashes=['12df86bd0d255fb6d1b691da9b166c3fba06ea11fb13778eef0b625ffb0b3a0a','0dbd82c95433d012989402f091ee4b457d0f33c129a596f6c663ab4d6f558366'];neg=[]
assert len(r['negatives'])==2
for nr,error,sha,gate in zip(r['negatives'],errors,hashes,['axiom_audit','target_match']):
    n=read(nr);neg.append(n);assert n['status']=='intended_current_negative_passed' and n['actual_error']==n['expected_error']==error
    assert n['new_native_runs']==0 and n['retained_native_associations']==4 and n['temporary_mutations_and_restorations']==2 and not n['native_and_process_entry_attempts']
    assert n['source']['sha256']==n['current_observed_snapshot']['sha256']==sha and (ROOT/n['source']['path']).read_bytes()==(ROOT/n['current_observed_snapshot']['path']).read_bytes()
    mutation=read(n['mutation']);restored=read(n['restoration']);reject=read(n['rejection']);attempt=read(reject['rejected_attempt']);semantic=read(n['semantic'])
    assert mutation['temporary_path']==restored['temporary_path']==route['path'] and mutation['observed_positive_before_sha256']==restored['restored_source']['sha256']==positive['source']['sha256']
    assert mutation['observed_variant_sha256']==restored['observed_before_sha256']==sha and mutation['source_byte_equality'] and restored['byte_comparison'] and restored['after_intended_error']==error
    assert mutation['immutable_current_snapshot']==restored['immutable_current_snapshot']==n['current_observed_snapshot'] and mutation['original_native_source']==restored['original_native_source']==n['source']
    assert reject['status']=='intended_semantic_rejection' and not reject['accepted'] and reject['observed_error']==reject['expected_error']==error
    assert attempt[gate]['state']=='failed' and attempt['exports']==n['exports'] and attempt['scientific_review']==formal['scientific_review'] and attempt['nonvacuity_review']==formal['nonvacuity_review']
    assert len(attempt['runs'])==4 and set(n['runs'])=={'compile','export','trusted_lookup','replay'} and {(x['path'],x['sha256']) for x in attempt['runs']}=={(x['path'],x['sha256']) for x in n['runs'].values()}
    assert semantic['candidate_export']==n['runs']['export'] and semantic['trusted_export']==n['runs']['trusted_lookup'] and semantic['all_canonical_keys_queried']
    if error==errors[0]:assert semantic['comparison_error'] is None and semantic['changed_target_types']==[] and 'sorryAx' in semantic['axioms'] and not semantic['axiom_policy_passed']
    else:assert semantic['comparison_error']==error and semantic['changed_target_types']==['AEtherFlow.GRBenchmark.restProjector_idempotent'] and semantic['axiom_policy_passed']
    for edge in n['lineage']:
        old=read(edge['predecessor']);new=read(edge['successor']);assert set(old)==set(new) and sorted(k for k in new if new[k]!=old[k])==edge['changed_fields']
    for x in [*n['typed'].values(),*n['exports']]:read(x)
restoration=read(r['restoration']);assert restoration['status']=='both_actual_current_same_file_restorations_verified' and restoration['route']==route and restoration['temporary_mutations_and_restorations']==4
assert restoration['mutations']==[x['mutation'] for x in neg] and restoration['restorations']==[x['restoration'] for x in neg] and restoration['final_temporary']==ref(route['path']) and restoration['canonical_positive']==positive['source']
preservation=read(r['preservation']);baseline=read(preservation['baseline']);assert preservation['mismatches']==[] and preservation['prior_own_file_count']==len(baseline['prior_own_files']) and preservation['protected_reference_count']==len(baseline['protected'])
resources=read(r['resources']);original=read(resources['original_resources']);profile=read(resources['profile'])
assert resources['status']=='current_for_exact_twelve_retained_native_associations' and resources['operation_count']==len(resources['associations'])==12 and resources['new_native_runs']==0 and not resources['new_native_measurements'] and not resources['pilot_calibrated']
assert profile['purpose']==resources['purpose']=='initial_qualification' and profile['limits']==resources['limits'] and profile['limits']['staging_output_bytes']==2000000000
assert resources['profile']['sha256']=='8984d585eaf3725d9da7b77a6faabba61f2ba5c363a3a4af81985e130ff96a01'
assert resources['limits']=={'diagnostic_bytes':65536,'observed_processes':16,'observed_rss_bytes':4294967296,'staging_entries':4096,'staging_output_bytes':2000000000,'total_seconds':300}
assert resources['profile']==original['profile'] and resources['qualification']==original['qualification'] and resources['headroom']==original['headroom']
groups={'positive':positive['runs'],'incomplete-local':neg[0]['runs'],'changed-target':neg[1]['runs']};pairs=set()
for row in resources['associations']:
    case,operation=row['case'],row['operation'];assert (case,operation) not in pairs;pairs.add((case,operation))
    measured=row['measurements'];execution=read(row['execution']);observation=read(row['observation'])
    assert row['execution']==groups[case][operation] and measured==original['operations'][case][operation] and row['original_owner']==execution['owner']
    assert row['observation']==execution['observation']==measured['observation'] and execution['profile']==resources['profile'] and execution['qualification']==resources['qualification']
    assert observation['status']=='passed' and observation['exit_code']==0 and observation['terminal_reaped'] and observation['descendants_terminal'] and not observation['descendant_inventory_unknown'] and observation['remaining_processes']==observation['errors']==[] and observation['stop_reason'] is None
    assert measured['native_seconds']==observation['elapsed_seconds']
    for k in ['peak_sampled_rss_bytes','peak_sampled_processes','peak_sampled_staging_bytes','terminal_reaped','descendants_terminal','remaining_processes','descendant_inventory_unknown']:assert measured[k]==observation[k]
    assert measured['diagnostics_bytes']=={k:len(observation[k].encode()) for k in ['stdout','stderr']}
expected_bounds={'native_seconds':300,'sampled_rss_bytes':4294967296,'sampled_processes':16,'selected_output_bytes':2000000000,'raw_line_bytes':8388608,'declarations':50000,'query_bytes':250000,'copied_object_bytes':134217728,'diagnostic_bytes_per_stream':65536,'retained_staging_entries':4096}
for group in resources['headroom'].values():
    assert {k:v['bound'] for k,v in group.items()}==expected_bounds
    for x in group.values():assert x['observed']<x['bound'] and x['unused']==x['bound']-x['observed'] and x['unused_fraction']==x['unused']/x['bound']
lineage=read(r['lineage']);assert lineage['current_review_refs']=={k:r[k] for k in ['scientific_review','nonvacuity_review']} and lineage['actual_selected_temporary_changes']==4
assert not lineage['retained_native_run_refs_changed'] and not lineage['review_owner_records_changed'] and not lineage['canonical_source_changed']
calls=lineage['current_public_calls'];assert len(calls)==4 and calls==[pub['pure_call'],* [x['current_public_calls'][0] for x in neg],final['pure_call']]
metrics=[]
for index,cr in enumerate(calls):
    call=read(cr);inv=read(call['invocation']);assert call['native_and_process_entry_attempts']==[] and call['elapsed_seconds']>0
    assert 0<call['process_peak_rss_before_bytes']<=call['process_peak_rss_after_bytes'] and 'not independent per-call peaks' in call['rss_scope']
    assert inv['function']=='formal_check.'+('validate_record' if index==3 else 'publish_check')
    if index in [0,3]:assert call['error'] is None
    else:assert call['error']['type']=='RecordError' and call['error']['message']==errors[index-1] and '_validate_record' in call['error']['traceback']
    metrics.append({'call':cr,'seconds':call['elapsed_seconds'],'process_peak_rss_before_bytes':call['process_peak_rss_before_bytes'],'process_peak_rss_after_bytes':call['process_peak_rss_after_bytes'],'scope':call['rss_scope']})
assert final['after_negatives']==r['negatives'] and final['after_restoration']==r['restoration'] and final['after_resource_judgment']==r['resources'] and final['new_native_runs']==0
assert (TASKDIR/'task.json').read_bytes()==raw
inventory=BASE/'projector-final-reader-r9-core-reference-inventory.json'
with inventory.open('x') as f:json.dump({'references':list(seen.values()),'count':len(seen),'bytes':sum(x['bytes'] for x in seen.values())},f,indent=2);f.write('\n')
out={'status':'passed_core_evidence_pending_separate_final_owner_terminal','task_revision':1529,'task_snapshot':r['owner']['admission'],'result_core':rr,'criteria':r['criteria'],'positive_formal':r['positive_formal'],'final_positive':r['final_positive'],'negative_results':r['negatives'],'restoration':r['restoration'],'resources':r['resources'],'lineage':r['lineage'],'native_association_count':12,'new_native_operations':0,'qualification_reruns':0,'native_applicability_complete':True,'current_pure_acceptance_observed':True,'actual_same_file_mutation_restoration_observed':True,'resource_association_count':12,'resource_limits_preserved':True,'measured_workload_resource_judgment':'sufficient','current_public_measurements':metrics,'prior_files':len(baseline['prior_own_files']),'protected_refs':len(baseline['protected']),'reference_inventory':ref(inventory),'reference_count':len(seen),'reference_bytes':sum(x['bytes'] for x in seen.values()),'manager_native_or_semantic_reruns':0,'elapsed_seconds':time.monotonic()-started,'limitations':'Finite exact current workload only. Native observations retain original R8 attribution; current four public-call times/process high-water are separate. No new pilot_calibrated profile or future guarantee. Actual final driver/aggregate/writer/native stop remains required.'}
p=BASE/'projector-final-reader-r9-core-inspection.json'
with p.open('x') as f:json.dump(out,f,indent=2);f.write('\n')
print(json.dumps({'inspection':ref(p),'references':len(seen),'bytes':out['reference_bytes']}),flush=True)
