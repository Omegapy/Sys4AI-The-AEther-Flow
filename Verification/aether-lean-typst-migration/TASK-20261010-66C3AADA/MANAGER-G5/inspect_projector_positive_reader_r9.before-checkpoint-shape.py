"""Inspect actual stopped positive R9 evidence; no native/scientific replay."""
from team import *
w=ROOT/'Verification/aether-lean-typst-migration'/TASK/'work/G5-PROJECTOR-IMPL/round9-positive'
raw=(TASKDIR/'task.json').read_bytes();task=json.loads(raw);assert task['revision']==1521
sha=hashlib.sha256(raw).hexdigest();assert sha=='89e2b0dc453b72f6254a6acd8bb2637aa0284dfa6f11d447c27118ae0888bad0'
def load(r):
 assert ref(r['path'])==r,r
 return json.loads((ROOT/r['path']).read_bytes())
def keep(n,v):
 p=BASE/n
 with p.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
 return ref(p)
tref=ref(w/'terminal-handoff.json');assert tref['sha256']=='38ba5735d1849fc924d954cac87f31f84cc323a7b0a554e73d7539df6a003698';t=load(tref)
rref=t['result'];assert rref['sha256']=='f99d169c1aecf881f911ce2715a570e606e507890e249c1d99b5f9fa1d59375a';r=load(rref);core=load(r['positive_core'])
assert all(r[k]==v for k,v in core.items() if k!='status')
a=task['orchestration']['assignments']['G5-PROJECTOR-IMPL'];assert a['state']=='active' and a['round']==9 and a['acceptance_id']==r['acceptance']=='G5-ACCEPTANCE-PROJECTOR-R9'
assert r['round']==9 and r['task_revision']==1521 and r['owner']==t['owner'] and r['owner']['baseline']==a['baseline']
assert load(r['owner']['admission'])==task
assert r['synthesis']==artifact_ref('G5-PROJECTOR-SEN-R9-SYNTHESIS')
assert [x['criterion'] for x in r['criteria']]==task['orchestration']['subtasks']['PROJECTOR']['baseline']['criteria']
for k in ['source','runs','exports','typed','target','resources','history','contract','release','synthesis','acceptance']:assert t[k]==r[k]
assert r['source']==ref('aether-flow-ontology/lean/AEtherFlow/GRBenchmark/RestSpace.lean') and r['source']['sha256']=='f4d497498c00c2e56772f1a985a9ffaaaab91e86010407d07cd21f6ba7f326da'
assert (ROOT/r['source']['path']).read_bytes()==(ROOT/r['accepted_source']['path']).read_bytes()
assert r['new_native_runs']==r['native_operation_count']==r['qualification_reruns']==r['source_or_temporary_mutations']==r['current_negative_validation_calls']==r['full_formal_validation_calls']==r['scientific_or_nonvacuity_records_created']==0
assert not r['independent_reviews_authored'] and not r['formal_acceptance_claimed'] and r['public_statement_calls']==2
assert not r['native_and_process_attempts'] and r['all_native_processes_terminal'] and not r['remaining_native_processes'] and not r['remaining_helpers'] and not t['remaining_helpers']
nref=ref(BASE/'projector-positive-reader-r9-native-terminal-observation.json');n=load(nref);assert n['writes_stopped'] and not n['remaining_handles'];assert set(n['receipt']['result']['agents'][0]['agent_status'])=={'completed'}
writer=load(n['actual_final_writer']['record']);assert writer['exit_code']==0 and writer['chunk_id']=='5d9d42';written=json.loads(writer['output']);assert written['terminal_handoff']==tref and written['positive_handoff']==rref
extra=[r,t,core,n,writer];terminal_rows=[]
for row in r['operation_terminals']:
 returns=load(row['full_returns']);assert returns[-1]['exit_code']==row['exit_code']==0 and returns[-1]['chunk_id']==row['terminal_chunk'];extra.append(returns);terminal_rows.append(row)
assert r['actual_producer_terminal']=={'session_id':39319,'chunk_id':'649413','exit_code':0}
checkpoint_rows=[]
for cp in r['checkpoints']:
 cv=load(cp);extra.append(cv)
 assert all(z['remaining']==0 for z in cv['coverage'].values())
 for rr in cv['children']:
  ev=load(rr);extra.append(ev);assert ev['exit_code']==0 and not ev['stderr'];z=json.loads(ev['stdout']);assert z['remaining']==0
  if 'items' in z:assert z['total']==z['returned']==0 and z['items']==[]
  else:assert z['requests']==[] and not z['wake']
  checkpoint_rows.append(rr)
assert len(checkpoint_rows)==12 and not r['read_receipts_required'] and not r['shared_posts']
for row in r['actual_checkpoint_content']:
 ev=load(row['command_envelope']);assert json.loads(ev['stdout'])==row['decoded_actual_stdout']
comparison=load(r['comparison']);lower=load(r['lower_checks']);extra.extend([comparison,lower])
assert comparison['status']=='passed' and comparison['declarations']==6667 and comparison['trusted_declarations']==6658
assert len(comparison['owned_declarations'])==12 and len(comparison['new_authenticated_local_declarations'])==10
assert comparison['axioms']==['Classical.choice','Quot.sound','propext'] and not comparison['unsafe'] and not comparison['partial']
assert comparison['all_canonical_keys_queried'] and comparison['full_types_and_universes_equal'] and comparison['complete_dependency_environment_comparison']
assert lower['status']=='passed_lower_evidence_only' and not lower['formal_acceptance'] and not lower['scientific_approval']
preflight=load(r['preflight']);extra.append(preflight);assert preflight['status']=='passed' and preflight['actual_writes']==a['fit']['writes'] and preflight['trusted_reference_count']==244
adoption=load(ref(BASE/'projector-target-adoption-reader-r11.json'))
assert {(x['path'],x['sha256']) for x in preflight['trusted_references']}=={(x['path'],x['sha256']) for x in adoption['trusted_closure']}
for q in preflight['trusted_references']:
 for grant in a['fit']['writes']:assert not (ROOT/q['path']).resolve().is_relative_to((ROOT/grant).resolve())
lineage=load(r['typed_successors']);extra.append(lineage);assert lineage['exports']==r['exports'] and lineage['typed']==r['typed'] and lineage['current_owner']==r['owner'] and len(lineage['successors'])==r['new_typed_leaf_count']==6
for item in lineage['successors']:
 before=load(item['predecessor']);after=load(item['successor']);extra.extend([before,after]);assert set(after)==set(before)
 assert {k for k in after if after[k]!=before[k]}==set(item['changed_fields'])
for locator,rr in zip(r['locators'],r['statements']):
 sv=load(rr);iv=load(sv['invocation']);extra.extend([sv,iv]);assert sv['result']['status']=='current' and sv['result']['proof']=='unverified' and sv['result']['statement']==locator
 assert iv['function']=='formal_check.validate_statement' and iv['locator']==locator and iv['reads']==a['fit']['reads'] and not sv['native_and_process_attempts']
resources=load(r['resources']);original=load(resources['original']);extra.extend([resources,original])
assert resources['purpose']=='initial_qualification' and resources['limits']['staging_output_bytes']==2000000000 and resources['new_native_runs']==0 and not resources['pilot_calibrated']
assert set(resources['operations'])==set(r['runs'])=={'compile','export','trusted_lookup','replay'} and r['retained_positive_native_associations']==4
for k,x in resources['operations'].items():
 assert x['execution']==r['runs'][k] and x['measurements']==original['operations'][k]
 execution=load(x['execution']);obs=load(x['measurements']['observation']);extra.extend([execution,obs]);assert x['original_owner']==execution['owner'] and execution['observation']==x['measurements']['observation']
 assert obs['status']=='passed' and obs['exit_code']==0 and obs['terminal_reaped'] and obs['descendants_terminal'] and not obs['remaining_processes'] and not obs['errors'] and not obs['descendant_inventory_unknown']
preservation=load(r['preservation']);preserved=load(preservation['baseline']);extra.extend([preservation,preserved])
assert preservation['status']=='unchanged' and not preservation['mismatches'] and preservation['prior_own_file_count']==len(preserved['prior_own_files'])==681 and preservation['protected_reference_count']==len(preserved['protected'])==78
assert (ROOT/preserved['canonical_preimage']['path']).read_bytes()==(ROOT/r['source']['path']).read_bytes()
refs={}
def gather(x):
 if isinstance(x,dict):
  if isinstance(x.get('path'),str) and isinstance(x.get('sha256'),str):refs[(x['path'],x['sha256'])]={'path':x['path'],'sha256':x['sha256']}
  for y in x.values():gather(y)
 elif isinstance(x,list):
  for y in x:gather(y)
for x in [*extra,tref,rref,nref,ref(BASE/'projector-positive-reader-r9-driver-source-inspection.json')]:gather(x)
rows=[];total=0
for rr in refs.values():
 p=ROOT/rr['path'];h=hashlib.sha256();size=0
 with p.open('rb') as f:
  while chunk:=f.read(1048576):h.update(chunk);size+=len(chunk)
 assert h.hexdigest()==rr['sha256'],rr
 rows.append(dict(rr,bytes=size));total+=size
assert (TASKDIR/'task.json').read_bytes()==raw
inventory=keep('projector-positive-reader-r9-reference-inventory.json',dict(references=rows,count=len(rows),bytes=total,mismatches=[],scope='Exact final/current record refs and complete prior-owned preservation inventory; no recursive reinterpretation of historical record bodies or raw export parsing.'))
result=keep('projector-positive-reader-r9-manager-inspection.json',dict(status='passed_first_stage_handoff_only',task=ref(TASKDIR/'task.json'),task_snapshot=r['owner']['admission'],task_revision=1521,task_observation_scope='Actual live1521 inspection precondition; immutable owner snapshot preserves exact bytes after subsequent canonical events.',terminal_handoff=tref,positive_handoff=rref,actual_native_terminal=nref,criteria=r['criteria'],source=r['source'],target=r['target'],exports=r['exports'],typed=r['typed'],resources=r['resources'],comparison=r['comparison'],reference_inventory=inventory,reference_count=len(rows),reference_bytes=total,checkpoints=checkpoint_rows,actual_operation_terminals=terminal_rows,manager_complete_semantic_reads=['1ab6af full sealed driver','ccaebd full terminal/actual assembler return and complete shapes','57eb6f full positive semantic fields and comparison/lower/statement/preservation/memory outcomes','45bcc5 full current-positive resource attribution'],current_native_associations=4,new_native_runs=0,current_public_statements=2,final_formal_acceptance=False,mandatory_findings=[],remaining='Register actual stopped positive handoff, then genuine sameRB integrated scientific/nonvacuity leaves/current draft. SameIMPL later current positive/intended causal negatives/same-file restorations/finalpositive/twelve-association resource judgment and all remaining full33/34/ninepaper scope remain.'))
print(json.dumps(dict(inspection=result,refs=len(rows),bytes=total)),flush=True)
