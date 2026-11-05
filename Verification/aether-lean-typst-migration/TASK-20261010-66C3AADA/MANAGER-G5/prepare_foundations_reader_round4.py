"""Exact current common-input preparation; no Task mutation or native dispatch."""
from team import *
import datetime
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'))
import orchestration_state as owner

def exact(r):
    assert ref(r['path'])==r,r
    return ROOT/r['path']

def load(r):return json.loads(exact(r).read_bytes())

def keep(name,value):
    p=BASE/name
    with p.open('x') as f:json.dump(value,f,indent=2);f.write('\n')
    return ref(p)

s=state();tr=ref(TASKDIR/'task.json');assert s['revision']==1595 and s['status']=='open'
o=s['orchestration'];assert o['stage']=='active' and o['writer']=='/root/migration_manager_g5' and o['generation']==5
sid='FOUNDATIONS';oldsub=o['subtasks'][sid];assert oldsub['round']==3 and oldsub['baseline']['category']=='extra-complex'
priorbaseline=baseline_ref(sid);assert priorbaseline['sha256']==oldsub['digest'] and load(priorbaseline)==oldsub['baseline']
assert len(oldsub['baseline']['slots'])==6 and not owner.unresolved(o,manager=False)
for aid in ['G5-FOUNDATIONS-A','G5-FOUNDATIONS-B','G5-FOUNDATIONS-RA','G5-FOUNDATIONS-RB','G5-FOUNDATIONS-SEN','G5-FOUNDATIONS-IMPL']:
    a=o['assignments'][aid];assert a['state']=='completed' and a['round']==3 and a['observations']
expected={'CORPUS-INVENTORY':'G5-RESULT-CORPUS-R5','PROJECTOR':'G5-RESULT-PROJECTOR-R9','PILOT-DELIVERY':'G5-RESULT-PILOT-DELIVERY-R6','RUNTIME':'G5-RESULT-RUNTIME-R8','NATIVE-TRUST':'G5-RESULT-NATIVE-R13','NATIVE-DELIVERY':'G5-RESULT-NATIVE-DELIVERY-R10','DELIVERY-CHECK':'G5-RESULT-DELIVERY-CHECK-R7','PUBLICATION-INPUTS':'G5-RESULT-PUBLICATION-INPUTS-R7','FOUNDATIONS-TARGETS':'G5-RESULT-FOUNDATIONS-TARGETS-R2'}
verifications={key:owner.verified_current(o,key,s,ROOT,TASKDIR) for key in expected}
assert all(verifications[key]['result_id']==value for key,value in expected.items())
planpath=ROOT/'Implementation_Plans/Plan_aether-flow-full-lean-4-and-typst-migration_2026-10-10_626FC890/plan.json';planref=ref(planpath);plan=load(planref)
units={x['task_id']:x for x in plan['tasks']};unit=units['TASK-015']
assert plan['revision']==476 and plan['status']==unit['status']=='in_progress' and units['TASK-014']['status']=='completed'
assert len(plan['requirements'])==33 and len(plan['tasks'])==34
for u,b in [('action','objective'),('requirement_ids','requirements'),('acceptance_criteria','criteria')]:assert unit[u]==oldsub['baseline'][b]
oldpath=str((BASE/'inputs-G5-FOUNDATIONS-round3.json').relative_to(ROOT))
matches=[x for x in oldsub['baseline']['inputs'] if x['path']==oldpath];assert len(matches)==1
oldref=matches[0];old=load(oldref)
mapref=ref('Research/lean-migration-map.json');assert mapref['sha256']=='81cc703cdf8e162f13dc04c9b3d7bbb1266eb75636fcc85592d294f417588a7f'
mapping=load(mapref);indexref=mapping['corpus_inventory']['index'];index=load(indexref)
assert indexref['sha256']=='66eb7c8389010e9e81519781d21afa50943b599d77d1e5f915b041b13423be00'
oldindex=load(old['accepted_inventory'])
paperref=next(x['packet'] for x in index['packets'] if x['unit']=='TASK-015');paper=load(paperref)
assert (len(paper['claims']),len(paper['home_owner_claims']),len(paper['owned_obligations']))==(63,41,21)
assert oldsub['baseline']['writes']==paper['proposed_exclusive_writes']+['Verification/aether-lean-typst-migration/'+TASK+'/work/G5-FOUNDATIONS-IMPL']
corpusref=ref(BASE/'inputs-G5-CORPUS-reader-round5.json');corpus=load(corpusref)
corpus_canonical=o['subtasks']['CORPUS-INVENTORY']['baseline']['inputs'];assert corpusref in corpus_canonical
instructions=ref(BASE/'foundations-instructions-reader-round4.md');assert instructions['sha256']=='8659836af1b3b747fcb0933b34e71422ecb70181cd1fd71a45ea31b60bc81af0'
originating={}
for x in corpus['prior_input_dispositions']:
    if x.get('current') is not None:originating[(x['prior']['path'],x['prior']['sha256'])]=(x['current'],x['reason'])
current_by_old_path={old['accepted_inventory']['path']:indexref,old['paper_packet']['path']:paperref,
                    str((BASE/'foundations-instructions-round3-preparation.md').relative_to(ROOT)):instructions,
                    mapref['path']:mapref}
for field in ['claims','source_requirements','crosswalk','coverage','sources']:
    assert len(oldindex[field])==len(index[field]),field
    for before,after in zip(oldindex[field],index[field]):current_by_old_path[before['path']]=after
for field in ['shared_homes','alternative_home_crosswalk']:current_by_old_path[oldindex[field]['path']]=index[field]
newpackets={x['unit']:x['packet'] for x in index['packets']}
assert set(newpackets)=={x['unit'] for x in oldindex['packets']}
for row in oldindex['packets']:current_by_old_path[row['packet']['path']]=newpackets[row['unit']]
artifact_successors={'G5-CORPUS-IMPL-R4-RESULT':'G5-CORPUS-IMPL-R5-RESULT','G5-CORPUS-SEN-R4-SYNTHESIS':'G5-CORPUS-SEN-R5-SYNTHESIS','G5-NATIVE-DELIVERY-R9-SNAPSHOT':'G5-NATIVE-DELIVERY-R10-SNAPSHOT','G5-DELIVERY-CHECK-R6-SNAPSHOT':'G5-DELIVERY-CHECK-R7-SNAPSHOT'}
for prior,current in artifact_successors.items():current_by_old_path[artifact_ref(prior)['path']]=artifact_ref(current)
delivery=load(artifact_ref('G5-NATIVE-DELIVERY-R10-RESULT'))
current_by_old_path[str((BASE.parent/'work/G5-NATIVE-DELIVERY/round9/guide.md').relative_to(ROOT))]=delivery['guide']
selected=[];dispositions=[]
for before in old['selected_inputs']:
    key=(before['path'],before['sha256'])
    if before['path'] in current_by_old_path:
        after=current_by_old_path[before['path']];reason='Exact current accepted corpus/owner/instruction counterpart; preserved predecessor remains historical.'
    elif key in originating:
        after,reason=originating[key];reason='Existing exact originating CorpusR5 disposition: '+reason
    else:
        exact(before);after=before;reason='Exact unchanged source/runtime qualification provenance retained; current prerequisite verification is separately bound and no old invocation is relabeled.'
    if after['path']==mapref['path']:after=mapref
    exact(after);selected.append(after)
    dispositions.append({'historical_reference':before,'current_reference':after,'disposition':'retained_exact' if before==after else 'superseded_current_input','reason':reason})
assert len(dispositions)==155
for v in verifications.values():selected.extend(artifact_ref(x) for x in v['artifacts'])
selected.extend([delivery['guide'],delivery['result'],ref(BASE/'foundations-instructions-reader-round4-lineage.json')])
target=load(artifact_ref('G5-FOUNDATIONS-TARGETS-R2-RESULT'));adoptionref=artifact_ref('G5-FOUNDATIONS-TARGETS-R2-ADOPTION');adoption=load(adoptionref)
assert adoption['status']=='three_exact_first_layer_targets_approved_not_integrated_proof_acceptance'
selected.extend([target['registry'],target['assembly'],target['assembly_validation'],target['canonical_logic_support'],target['operation_terminals'],target['current_corpus_duties'],target['signature_refusal'],target['signature_byte_metadata'],adoption['registry_applicability_addendum'],adoption['historical_selected_specification'],adoption['manager_inspection']])
for row in adoption['decisions']:
    selected.extend(row[k] for k in ['trust_review','axiom_policy','frozen_target','target_approval','environment','source_model','question','admissibility'])
# Accepted prior common specification is explicit history; own candidate bodies are not selected.
prior_sen_ref=artifact_ref('G5-FOUNDATIONS-SEN-R3-SYNTHESIS');prior_sen=load(prior_sen_ref)
selected.extend([prior_sen_ref,prior_sen['selected_proposal'],prior_sen['selected_implementer_contract'],prior_sen['target_premise_addendum'],prior_sen['contribution_and_disposition_index'],prior_sen['declaration_map'],prior_sen['material_dispositions']])
selected.extend([ref('aether-flow-ontology/lean/AEtherFlow/Recovery/LogicalScope.lean'),ref('aether-flow-ontology/lean/AEtherFlow/GRBenchmark/RestSpaceDecomposition.lean')])
commonref=corpus['common_public_research_observation'];common=load(commonref)
assert commonref['sha256']=='48de4fc3cdbf3f2d5644e7e8ae72e356a654735d6f5ed1a447fb8574f8fdff7c'
assert common['status']=='actual_common_public_research_observation_passed'
for rr in common['evidence']+[common['result'],common['terminal']]:exact(rr)
selected.extend([commonref,ref(BASE/'corpus-reader-round5-foundations-export-boundary.json')])
by_path={}
for rr in selected:
    exact(rr);assert rr['path'] not in by_path or by_path[rr['path']]==rr,rr
    by_path[rr['path']]=rr
selected=list(by_path.values())
assert not any('/work/G5-FOUNDATIONS-A/' in x['path'] or '/work/G5-FOUNDATIONS-B/' in x['path'] for x in selected)
plancontext=keep('foundations-plan-context-reader-round4.json',{'plan_id':plan['plan_id'],'revision':476,'unit':unit,'requirements':[x for x in plan['requirements'] if x['requirement_id'] in unit['requirement_ids']],'scope':'Original015 complete mathematics/native exposition and all later33/34/nine-paper scope; no stage status relabeling.'})
packet=keep('inputs-G5-FOUNDATIONS-reader-round4.json',{
    'kind':'frozen_foundations_common_input','original_unit':unit,'selected_inputs':selected,'accepted_inventory':indexref,'paper_packet':paperref,'plan_context':plancontext,
    'current_prerequisite_verifications':verifications,'workload_counts':{'selected_claims':63,'home_owner_claims':41,'open_owner_obligations':21},
    'instructions':exact(instructions).read_text(),'instruction_reference':instructions,'dispositions':index['disposition_vocabulary'],'historical_predecessor':oldref,'prior_baseline':priorbaseline,
    'prior_input_dispositions':dispositions,'originating_successor_packet':corpusref,'scientific_boundary':old['scientific_boundary'],
    'current_target_adoption':adoptionref,'target_registry_addendum':adoption['registry_applicability_addendum'],'historical_accepted_selection':prior_sen_ref,
    'common_public_research_observation':commonref,'common_reuse_scope':'Actual G5 round5 public v2 observation only; consumers check complete exact applicability and do own new science, relations, coverage and draft gates. No cache API or falsely current G5 lease.',
    'native_scope':'Both original representative COMPLETE exports are completed. Preserve actual prior success/refusal attribution. Current R13 public/structural reading and affected new sources retain real checks; unchanged native evidence is not replayed merely for ownership. Decimal2,000,000,000 initial_qualification and separate128MiB PDF bounds remain.',
    'independence':'Same original six functions. Identical current common packet and shared accepted R3 specification; each solver additionally receives only its own exact candidate/history. No pristine-context claim. Current R4 peer candidates/diagnostics/exports/pages/verdicts remain sealed through the complete-set and mapped first-assessment boundary.'})
baseline=copy.deepcopy(oldsub['baseline'])
baseline['inputs']=[artifact_ref('G5-POLICY-FOUNDATIONS'),packet,artifact_ref('G5-FOUNDATIONS-MEMORY'),plancontext,artifact_ref('G5-SEQUENCING-ADOPTION')]
assert baseline['dependencies']==['CORPUS-INVENTORY'];baseline['dependencies'].append('FOUNDATIONS-TARGETS')
assert {k:v for k,v in baseline.items() if k not in ['inputs','dependencies']}=={k:v for k,v in oldsub['baseline'].items() if k not in ['inputs','dependencies']}
prepared=keep('foundations-definition-prepared-reader-round4.json',{'subtask_id':sid,'baseline':baseline,'packet':packet,'prior_baseline':priorbaseline,'map':mapref,'selected_inventory':indexref,'construction_task':tr,'construction_plan':planref,
    'dependency_change':'Add the actually consumed current independent FOUNDATIONS-TARGETS verification; no cycle and no criterion/category/slot/scope change.',
    'scope':'Preparation only. Same native original owners require actual stopped/material input/read/admission/checkpoint/new-release sequence. No Task mutation, new native run or scientific credit.'})
assert ref(TASKDIR/'task.json')==tr and state()==s and ref(planpath)==planref
print(json.dumps({'prepared':prepared,'packet':packet,'selected_inputs':len(selected),'prior_input_dispositions':len(dispositions),'canonical_events':0,'native_dispatches':0}),flush=True)
