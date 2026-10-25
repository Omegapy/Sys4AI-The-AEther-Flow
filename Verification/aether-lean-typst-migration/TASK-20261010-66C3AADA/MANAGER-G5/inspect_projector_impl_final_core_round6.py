from team import *
s=state();assert s['revision']==976
w=ROOT/'Verification/aether-lean-typst-migration'/TASK/'work/G5-PROJECTOR-IMPL';dpath=w/'round6-final';rr=ref(dpath/'result.json');assert rr['sha256']=='412f987f3a8023cb4e3e1a12d0f36cccd4d6220d208189f9069e83333090c7ab'
d=json.loads((ROOT/rr['path']).read_bytes());assert d['acceptance']=='G5-ACCEPTANCE-PROJECTOR-R6' and d['round']==6 and d['task_revision']==976
assert [x['criterion'] for x in d['criteria']]==s['orchestration']['subtasks']['PROJECTOR']['baseline']['criteria']
assert not d['native_and_process_attempts'] and d['new_native_runs']==d['source_or_temporary_mutations']==d['scientific_reviews_created']==0
assert (d['publish_check_calls'],d['explicit_validate_record_calls'],d['positive_validation_count'],d['negative_validation_count'])==(3,1,2,2)
seen={}
def walk(v):
 if isinstance(v,dict):
  if set(v)=={'path','sha256'}:
   key=(v['path'],v['sha256'])
   if key not in seen:assert ref(v['path'])==v,v;seen[key]=v
  else:
   for x in v.values():walk(x)
 elif isinstance(v,list):
  for x in v:walk(x)
def load(r):
 walk(r);v=json.loads((ROOT/r['path']).read_bytes());walk(v);return v
walk(rr);walk(d)
pub=load(d['positive_publication']);formal=load(d['positive_formal']);final=load(d['final_positive']);reviews=load(d['genuine_review_checks'])
assert pub['formal_check']==d['positive_formal']==final['result']['record'] and final['result']['status']=='current' and final['status']=='passed'
assert formal['scientific_review']==[d['scientific_review']] and formal['nonvacuity_review']==[d['nonvacuity_review']]
assert formal['admission']==d['actual_formal_checker_admission'] and formal['admission']['binding']==d['binding']
assert final['result']['axioms']==['Classical.choice','Quot.sound','propext']
for r,error,failed in zip(d['negative_results'],['formal_unapproved_axiom','formal_dependency_semantics_changed'],['axiom_audit','target_match']):
 v=load(r);assert v['actual_error']==v['expected_error']==error and not v['accepted'] and v['status']=='expected_semantic_rejection' and not v['native_and_process_attempts']
 assert v['gate_states'][failed]=='failed';attempt=load(v['rejected_attempt']);prior=load(v['prior_attempt']);payload=load(v['payload']);assert attempt==payload and attempt['runs']==prior['runs']
 for gate in ['target_match','axiom_audit','kernel_recheck']:assert {k:x for k,x in attempt[gate].items() if k!='evidence'}=={k:x for k,x in prior[gate].items() if k!='evidence'}
 assert attempt['scientific_review']==formal['scientific_review'] and attempt['nonvacuity_review']==formal['nonvacuity_review']
rest=load(d['restorations']);assert (ROOT/rest['canonical']['path']).read_bytes()==(ROOT/rest['temporary']['path']).read_bytes();assert rest['canonical']==d['source']
resources=load(d['resources']);original=load(resources['original_resources']);assert resources['headroom']==original['headroom'] and resources['limits']==original['limits'] and len(resources['operations'])==12
for row in resources['operations']:
 old=original['operations'][row['case']][row['operation']];assert row['execution']==old['execution'] and row['observation']==old['observation'];execution=load(row['execution']);assert execution['owner']==row['original_owner'];observed=load(row['observation']);assert observed['status']=='passed' and observed['exit_code']==0 and observed['terminal_reaped'] and observed['descendants_terminal'] and not observed['descendant_inventory_unknown'] and not observed['errors'] and not observed['remaining_processes']
 for k in ['peak_sampled_rss_bytes','peak_sampled_processes','peak_sampled_staging_bytes','terminal_reaped','descendants_terminal','remaining_processes','descendant_inventory_unknown']:assert old[k]==observed[k]
 assert old['native_seconds']==observed['elapsed_seconds']
lineage=load(d['record_lineage'])
for row in lineage['final_stage_lineage']:
 old=load(row['predecessor']);new=load(row['successor']);assert set(old)==set(new) and sorted(k for k in old if old[k]!=new[k])==row['changed_fields']
assert not lineage['retained_run_refs_changed'] and not lineage['review_owner_records_changed'] and not lineage['source_bytes_changed']
preserved=load(d['preservation']['baseline']);assert len(preserved['protected'])==89 and len(preserved['prior_own_files'])==203
assert ref(dpath/'finish-current.py')['sha256']=='61129b7361c2220147c081fdd1ce484b6d3ca5600946891e7d6a1fb803d1caf7'
out={'status':'passed_current_core_evidence_pending_final_owner_terminal','result':rr,'driver':ref(dpath/'finish-current.py'),'actual_owner_reported_driver_terminal':{'session_id':2733,'exit_code':0,'chunk_id':'b6b3d2'},'criteria':d['criteria'],'reads':'All400driverlines, complete result/positiveformal/publication/genuinereviewchecks/bothrejectionerrorsandtracebacks/restoration/finalpositive read. Resource metadata/headroom/all12identities read; all12observed summary fields compared exactly. Fullrawproofexports not deserialized and no semantic/native call repeated by manager.','lineage':'Every final successor compared with exact predecessor; only recorded field differences. Negative actualfailed gate states and originalruns preserved; positive reviews never approve variants.','source_restoration':'Currentcanonical and originalsame temporary bytes equal exactselectedB; actual preservedrestoration lineage remains historical, no newmutation.','resource_scope':'Original12measurements/current public readers and exact saved observations support sameworkloads only; finite unchangedlimits, no futuregrowth or newmeasurement claim.','reference_check':{'distinct_refs':len(seen),'bytes':sum((ROOT/r['path']).stat().st_size for r in seen.values()),'mismatches':[]},'checked_refs':list(seen.values()),'remaining':'Finalparticipant checkpoint and actual stopped aggregate/native observation; then manager canonical verification. All laterfullscope remains.'}
p=BASE/'projector-impl-final-core-inspection-round6.json'
with p.open('x') as f:json.dump(out,f,indent=2);f.write('\n')
print(json.dumps({'inspection':ref(p),'refs':len(seen)}),flush=True)
