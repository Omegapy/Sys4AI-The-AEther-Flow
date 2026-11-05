from team import *
from datetime import datetime, timezone
w=TASKDIR/'artifacts/orchestration/work/G5-CORPUS-SEN/round4'
s=state();o=s['orchestration'];task=ref(TASKDIR/'task.json')
assert s['revision']==1364 and s['status']=='open' and o['stage']=='active'
assert o['writer']=='/root/migration_manager_g5' and o['generation']==5
source=ref(w/'synthesis.json');assert source['sha256']=='c2d5eff47c0b00b89e2d220d965bb1a14164d7bf70f31f1421b4d29566d5cb8e'
checked={}
def check(r):
 p=ROOT/r['path'];raw=p.read_bytes();got=hashlib.sha256(raw).hexdigest()
 assert got==r['sha256'],r['path'];assert 'bytes' not in r or len(raw)==r['bytes']
 prior=checked.setdefault(r['path'],{'path':r['path'],'sha256':got,'bytes':len(raw)})
 assert prior['sha256']==got;return raw
def read(r):return json.loads(check(r if isinstance(r,dict) else ref(r)))
def walk(x):
 if isinstance(x,dict):
  if isinstance(x.get('path'),str) and isinstance(x.get('sha256'),str):check(x)
  for v in x.values():walk(v)
 elif isinstance(x,list):
  for v in x:walk(v)
final=read(source);walk(final)
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'));import orchestration_state as owner
st=owner.current_subtask(o,'CORPUS-INVENTORY',s,ROOT,TASKDIR)
assert st['round']==4 and final['baseline']['sha256']==st['digest']
assert set(owner.candidate_set(o,'CORPUS-INVENTORY',s,ROOT,TASKDIR))==set(final['candidate_ids'])
assert set(owner.review_set(o,'CORPUS-INVENTORY',final['candidate_ids'],ROOT,TASKDIR))==set(final['review_ids'])
assert [c['criterion'] for c in final['criteria']]==st['baseline']['criteria']
assert all(c['disposition']=='satisfied_in_current_senior_synthesis_proposal' for c in final['criteria'])
tr=ref(BASE/'corpus-SEN-round4-terminal-observation.json');terminal=read(tr)
assert terminal['source']==terminal['owner_completion_message']['artifact']==source
assert terminal['writer_terminal']['exit_code']==0 and terminal['writer_terminal']['chunk_id']=='fc7884'
native=next(x for x in terminal['receipt']['result']['agents'] if x['agent_name']==final['native_id'])
assert set(native['agent_status'])=={'completed'} and str(ROOT/source['path']) in native['agent_status']['completed']
owned=read(final['terminal_observations']);walk(owned)
shells=read(owned['actual_shell_terminals'])
assert len(shells['actual_outer_terminals'])==5 and all(r['exit_code']==0 for r in shells['actual_outer_terminals'])
assert {r['chunk_id'] for r in shells['actual_outer_terminals']}=={'2620cd','f5c05e','47e866','674812','448a4a'}
for label,chain in shells['operations'].items():assert chain[-1]['exit_code']==0 and chain[-1] in shells['actual_outer_terminals']
for label in ['native_build','native_promotion']:
 r=read(owned[label]);assert r['exit_code']==0 and r['process_terminal'] is True and r['stderr']=='';assert json.loads(r['stdout'])==r['result']
assert owned['process_absence']['returncode']==1 and owned['process_absence']['stdout'].strip()=='PID  PPID ELAPSED STAT COMM' and owned['process_absence']['stderr']==''
assert len(owned['native_operations'])==3
for summary in owned['native_operations']:
 run=read(summary['record']);walk(run)
 for k in ['status','exit_code','terminal_reaped','descendants_terminal','descendant_inventory_unknown','remaining_processes']:assert run[k]==summary[k]
 assert run['status']=='passed' and run['exit_code']==0 and run['terminal_reaped'] and run['descendants_terminal']
 assert not run['descendant_inventory_unknown'] and run['remaining_processes']==[] and not run['errors'] and not run['killed']
assert final['stopped_write_return']['all_other_owned_processes_observed_absent'] and final['stopped_write_return']['native_descendants_terminal_and_reaped']
preservation=read(final['preservation']);assert len(preservation['checks'])==496
assert preservation['admitted_input_count']==188 and preservation['prior_own_count']==308 and preservation['reader_dependency_count']==1480 and preservation['selected_data_leaves']==42
for r in preservation['checks']:
 assert r['expected']==r['actual'];check({'path':r['path'],'sha256':r['expected']})
assert preservation['task_before']==preservation['task_after']==task
reader=read(final['reader_applicability']);common=read(reader['source']);walk(reader)
operation=read(reader['operation'])
assert operation['operation']==common['operation']=='records_v2.validate'
assert operation['binding']==common['binding'] and operation['arguments']==common['arguments']
assert operation['observed_task_revision']==common['observed_task_revision']==1332
assert {k:reader['operation'][k] for k in ['path','sha256']} in [{k:r[k] for k in ['path','sha256']} for r in common['evidence']]
for a,b in [('actual_result','result'),('actual_terminal','terminal')]:assert {k:reader[a][k] for k in ['path','sha256']}=={k:common[b][k] for k in ['path','sha256']}
assert reader['unique_references']==1480 and reader['bytes']==4820333403 and not reader['mismatches'] and reader['current_register_projections_match']
assert reader['task_before']['sha256']==reader['task_after']['sha256']==task['sha256']
assert len(reader['identity_checks'])==len(common['full_identity_scope']['shards'])==10
identities=[]
for ownref,originalref in zip(reader['identity_checks'],common['full_identity_scope']['shards']):
 own=read(ownref);original=read(originalref);assert own['source']==originalref and not own['mismatches']
 assert len(own['references'])==len(original)
 for observed,prior in zip(own['references'],original):
  assert set(prior)=={'path','sha256'} and set(observed)=={'path','sha256','bytes'}
  assert {k:observed[k] for k in ['path','sha256']}==prior
  assert observed['bytes']==(ROOT/observed['path']).stat().st_size
 identities+=own['references']
assert len(identities)==len({(r['path'],r['sha256']) for r in identities})==1480 and sum(r['bytes'] for r in identities)==4820333403
support=read(owned['current_support_outer_metadata']);assert support['returns'][-1]['exit_code']==0 and support['returns'][-1]['chunk_id']=='f7ea6d'
check(ref(w/'check_support.py'))
for name in ['own_legacy_audit','own_legacy_family']:
 r=read(final[name]);assert r['exit_code']==0 and r['terminal'] and not r['stderr'] and r['task_before']==r['task_after'];json.loads(r['stdout'])
nd=final['native_delivery'];attempt=read(nd['candidate']);accepted=read(nd['accepted_research_draft']);skip={'state','candidate','layout_review'}
assert {k:v for k,v in attempt.items() if k not in skip}=={k:v for k,v in accepted.items() if k not in skip}
assert attempt['state']=='pending_review' and attempt['candidate'] is None and attempt['layout_review'] is None
assert accepted['state']=='accepted' and accepted['candidate']==nd['candidate'] and accepted['layout_review']==nd['all_page_review']
walk(attempt);fresh=read(nd['freshness']);assert fresh['result']['status']=='current' and fresh['result']['checkpoint']=='final_delivery' and fresh['result']['record']==nd['accepted_research_draft']
pointer=read(w/'delivery/current.json');assert pointer['state']=='current' and pointer['record']==nd['accepted_research_draft'] and pointer['latest_failure'] is None
assert pointer['manifest']==nd['manifest'] and pointer['publication'] is None
prior_inspections=[ref(BASE/n) for n in ['corpus-manager-SEN-round4-data-checkpoint.json','corpus-manager-SEN-round4-contract-inspection.json','corpus-manager-SEN-round4-page-observation.json']]
for r in prior_inspections:walk(read(r))
data,contract,page=[read(r) for r in prior_inspections]
assert data['source']==contract['selected_inventory']==final['selected_inventory'];assert contract['implementation_contract']==final['implementation_contract'];assert contract['material_dispositions']==final['material_dispositions']
assert page['all_selected_pages_inspected'] and page['page_count']==nd['pages']==11
for k,x in [('source','editable_source'),('candidate','candidate'),('pdf','pdf'),('layout_review','all_page_review')]:assert page[k]==nd[x]
assert [x['image'] for x in page['pages']]==attempt['documents'][0]['page_previews']
for r in final['collaboration_checkpoints']:
 v=read(r);assert v['returncode']==0 and v['stderr']=='' and v['task_before']==v['task_after'] and v['task_before']['sha256']==task['sha256'];out=json.loads(v['stdout'])
 assert out['remaining']==0
 assert out.get('items',[])==[] and out.get('requests',[])==[]
assert ref(TASKDIR/'task.json')==task

dispositions={
 'retained':['Both exact current candidates/mapped passes and all138claims/220source qualifications; complete source-local duties,138-row crosswalk and42-leaf lineage.','All452mirrors,106open duties,16typed consumer routes,64homes/10packets and all9papers/full33requirements34units.','All3distinct exposure chains/unknowns, immutable first/final assessments, original/current checker failures/corrections and actual temporal/metadata limits.'],
 'omitted':['Duplicate organizational alternatives only; every underlying argument, qualification, duty and exact predecessor remains accounted for. No scientific obligation or failed outcome removed.'],
 'differences':{'complementary':'Corrected fine concept/home structure plus complete source-local group/refinement reasoning form one coherent inventory.','terminology':'All7dispositions retain meaning; G48support-only, D02requires_specification and G04M/G05Tseparate016duties retained.','scope':'Current original014 proposal only; all later actual mathematics/specification/manuscript/publication duties remain.','evidence':'G06/G07full current projections equal bothcandidates/live register including actual dependencies; current SEN producer/version and exact current A/B lineage with oldorigin preserved. Type changes onlyserializer, serializer onlytoolchain.','exclusive':'Exact3215d67cpreimage,27reference pointers/18logical references and declared current/historical metadata form one finite future map installation. No concurrent writer grant.'},
 'assumptions':['Original smooth source arena/untyped flow and independently adopted GR benchmark remain distinct; no source law or recovery invented.','Current ordered-bilinear two-theorem hypotheses and pointwise scope remain exact; proposed prerequisites/context are not accepted proof imports.'],
 'interfaces':['All9complete document rows and predecessor history preserved; real manager acceptance/current separate implementer and exact pre/post evidence precede map write.','Shared definition changes require observed stop/reconciliation and exact current inputs; all later owners receive complete workloads.'],
 'requirements':['All3exact original014criteria satisfied at current coherent proposal scope, not implementation or full-plan completion.'],
 'risks':['All3historical exposure limits remain; no pristine-context/independent-invention claim.','Senior acknowledgement writer exit metadata is unavailable, not fabricated; later actual checkpoint/native/final exits are explicit.','Original Foundations representative previously blocked COMPLETE export at authorized2b and every later unit remain.'],
 'verification':['Manager fully read final synthesis/semantic/material/current native exposition, full builder/validator and exact type/contract comparisons; all11native pages directly viewed.','All496preservation rows and exact current native/draft/terminal references checked. All10support shard path/hash identities exactly match original1480two-field rows; added observed byte sizes match current stat, backed by actual senior streaming-hash checker and return; no second manager4.8GBtraversal or public validation replay claimed.','Actual build/promotion/freshness/finalwriter/nativecompletion and all participant checkpoints retained separately. Local manager map-key correction and bounded display limits remain attributable.'],
 'unresolved':[]}
def keep(n,v):
 p=BASE/n
 with p.open('x') as f:json.dump(v,f,indent=2);f.write('\n')
 return ref(p)
refs=keep('corpus-manager-SEN-round4-final-reference-verification.json',{'status':'passed','reference_count':len(checked),'bytes':sum(r['bytes'] for r in checked.values()),'mismatches':[],'references':sorted(checked.values(),key=lambda r:r['path'])})
out=keep('corpus-manager-SEN-round4-inspection.json',{'observed_at':datetime.now(timezone.utc).isoformat(),'status':'passed_for_current_proposal_acceptance_only','handoff':source,'task_revision':s['revision'],'task':task,'terminal_observation':tr,'owned_processes_stopped':True,'all_selected_pages_inspected':True,'criteria':final['criteria'],'selected_inventory':final['selected_inventory'],'implementation_contract':final['implementation_contract'],'material_dispositions':final['material_dispositions'],'prior_substantive_inspections':prior_inspections,'reference_verification':refs,'checks':{'preservation_rows':496,'reader_identity_shards':10,'retained_reader_dependencies':1480,'selected_pages':11,'native_operations':3,'actual_native_and_final_checkpoint_outer_terminals':5,'actual_final_writer_terminal':True,'allowed_native_record_lifecycle':True,'current_pointer_and_final_freshness_exact':True},'canonical_dispositions':dispositions,'reading_provenance':['Current inspector b87d8c compared2field original identity rows with3field measured rows. Exact e32ff5 comparison found only added bytes in all1480; corrected explicit path/hash equality and current size checks, no source mismatch or validator replay.', 'Current inspector f0db6f failed before outputs on common operation string/reference shape; a7e79f reopened actual schema; exact corrected comparison binds operation evidence ref, public operation name/binding/arguments and historical1332. No source/native replay.', 'e26f7e full immutable final;543577semantic;5d0871material;01095ecomplete current exposition;4848b9builder/d1c902validator/63c333support checker.','5fdbe4 complete terminal-observations/substantive read coverage;ef4ca0actual shell metadata without repeatedstdout;595b4ecomplete native/build/promote/checkpoint outcomes and bounded read-limit recovery.','b54fcc large embedded original diagnostic display truncated; no full raw-output read claimed. Needed final-preservation/freshness/learning fields and corrected bounded limit595b4e retained.','Finite data304196/84b4d0/c3defe, contract2c41b7/6b6b60, all11page direct visual and8dcbaaidentity/metadata.'],'limits':'Exact proposal inspection only. No native/public-reader/proof replay, manager acceptance, shared map installation, original014verification or full-plan completion. Current final actual receipt shape is preserved without invented SHA text; source/writer binding is separately exact.'})
print(json.dumps({'inspection':out,'reference_count':len(checked),'bytes':sum(r['bytes'] for r in checked.values()),'task_revision':state()['revision']}),flush=True)
