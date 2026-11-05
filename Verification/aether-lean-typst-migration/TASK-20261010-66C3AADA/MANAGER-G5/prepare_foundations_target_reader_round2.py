"""Prepare exact same-owner target renewal from genuine current prerequisites.

No Task event, assignment wake, native operation or scientific acceptance.
Historical R3 specification is retained without calling it a current lease.
"""
from team import *
import datetime
sys.path.insert(0,str(ROOT/'.agents/skills/agent-task/scripts'))
import orchestration_state as owner

SID='FOUNDATIONS-TARGETS';AID='G5-FOUNDATIONS-TARGETS'
s=state();task_ref=ref(TASKDIR/'task.json');o=s['orchestration']
assert s['revision']==1586 and s['status']=='open' and o['stage']=='active'
assert o['writer']=='/root/migration_manager_g5' and o['generation']==5
old=o['subtasks'][SID];a=o['assignments'][AID]
assert old['round']==1 and old['baseline']['category']=='generic' and a['state']=='completed' and a['round']==1
assert a['native_id']=='/root/migration_manager_g5/foundations_targets'
old_baseline=baseline_ref(SID)
assert old_baseline['sha256']==old['digest'] and ref(old_baseline['path'])==old_baseline
assert json.loads((ROOT/old_baseline['path']).read_bytes())==old['baseline']
def load(p):return json.loads((ROOT/p).read_bytes())
def two(r):return {k:r[k] for k in ('path','sha256')}
def keep(name,value):
    p=BASE/name
    with p.open('x') as f:json.dump(value,f,indent=2);f.write('\n')
    assert p.stat().st_size<=250000,(name,p.stat().st_size)
    return ref(p)

old_packets=[r for r in old['baseline']['inputs'] if r['path'].endswith('/inputs-G5-FOUNDATIONS-TARGETS-round1.json')]
assert len(old_packets)==1 and ref(old_packets[0]['path'])==old_packets[0]
prior_packet=load(old_packets[0]['path']);assert len(prior_packet['selected_inputs'])==212
contracts=[r for r in a['context'] if r['path'].endswith('/contract-G5-FOUNDATIONS-TARGETS-round1.json')]
assert len(contracts)==1 and ref(contracts[0]['path'])==contracts[0]
prior_contract=load(contracts[0]['path'])
assert prior_contract['assignment_id']==AID and prior_contract['criteria']==old['baseline']['criteria']
settings_ref=ref(BASE/'foundations-target-reader-round2-current-native-settings.json')
settings=load(settings_ref['path']);assert settings['same_native']==a['native_id'] and settings['current_model']=='gpt-6-astra' and settings['current_effort']=='xhigh' and not settings['overrides']
assert settings['retained_actual_completion']==a['observations'][-1]
role_ref=ref(BASE/'foundations-target-reader-round2-role-read-observation.json');role=load(role_ref['path'])
assert role['agents']['sha256']==a['role']['agents_sha256'] and role['role']['sha256']==a['role']['role_sha256']
for key in ['agents','role','catalog']:assert ref(role[key]['path'])==role[key]

expected_results={'CORPUS-INVENTORY':'G5-RESULT-CORPUS-R5','PROJECTOR':'G5-RESULT-PROJECTOR-R9','PILOT-DELIVERY':'G5-RESULT-PILOT-DELIVERY-R6','NATIVE-TRUST':'G5-RESULT-NATIVE-R13','NATIVE-DELIVERY':'G5-RESULT-NATIVE-DELIVERY-R10','DELIVERY-CHECK':'G5-RESULT-DELIVERY-CHECK-R7','RUNTIME':'G5-RESULT-RUNTIME-R8'}
verified={sid:owner.verified_current(o,sid,s,ROOT,TASKDIR) for sid in dict.fromkeys([*old['baseline']['dependencies'],*expected_results])}
assert all(verified[sid]['result_id']==rid for sid,rid in expected_results.items())
plan_path=ROOT/'Implementation_Plans/Plan_aether-flow-full-lean-4-and-typst-migration_2026-10-10_626FC890/plan.json'
plan=load(plan_path);assert plan['revision']==476 and plan['status']=='in_progress'
units={v['task_id']:v for v in plan['tasks']};assert units['TASK-015']['status']=='in_progress' and units['TASK-014']['status']=='completed'
assert len(plan['requirements'])==33 and len(plan['tasks'])==34

synref=artifact_ref('G5-FOUNDATIONS-SEN-R3-SYNTHESIS');syn=load(synref['path'])
prior_accept=o['acceptances']['G5-ACCEPTANCE-FOUNDATIONS-R3']
assert prior_accept['synthesis_id']=='G5-SYNTHESIS-FOUNDATIONS-R3'
assert o['syntheses']['G5-SYNTHESIS-FOUNDATIONS-R3']['artifact_id']=='G5-FOUNDATIONS-SEN-R3-SYNTHESIS'
current_map=ref('Research/lean-migration-map.json');assert current_map['sha256']=='81cc703cdf8e162f13dc04c9b3d7bbb1266eb75636fcc85592d294f417588a7f'
mapping=load(current_map['path']);index_ref=mapping['corpus_inventory']['index'];assert ref(index_ref['path'])==index_ref
index=load(index_ref['path']);paper_ref=next(r['packet'] for r in index['packets'] if r['unit']=='TASK-015');assert ref(paper_ref['path'])==paper_ref
paper=load(paper_ref['path']);assert (len(paper['claims']),len(paper['home_owner_claims']),len(paper['owned_obligations']))==(63,41,21)
assert paper['action']==units['TASK-015']['action']==o['subtasks']['FOUNDATIONS']['baseline']['objective']

changed_expected={
 'Research/lean-migration-map.json':('4bf7ac62c126827aa91254dd2e0a1f28bf5794eda9f305527cdfeb8a4fb17e0e','81cc703cdf8e162f13dc04c9b3d7bbb1266eb75636fcc85592d294f417588a7f'),
 'tools/physics/formal_check.py':('fe946b8a81d68751699b0c72cc59519c7b5aadb1d0272f22892704b8827bbbbe','ce97f4c83ede6f427bb01f13e1c94817ef74efa27fc796787bef1fbde440ac17'),
 'Research/Problems/observer-rest-projector/acceptance-context.json':('cacc619f0cc8485b6fbc46039581c00676368000f0cf20da92110d97927ec719','192d3bc5e46047fb2bb14e3c50fe26d16243deaa792f8f3d0d608f9dcd28bd99'),
 'Research/Problems/observer-rest-projector/correspondence.json':('534be8cfef16360c483f7837cbdfa6f544528cf5ac77e00f9433928c0d038d03','76bf4ecd94069389eeb163788ce022fb18bae10a7354a96be698739e1d8d291b'),
 'Research/Problems/observer-rest-projector/research-manifest.json':('e1fdb36f4afe47cf2a733d38230a1c58b95490cb02d7a5ebf84531a6de3da40a','6fc973f405f2a8fd797ad14fea2d4758f722f7299090eded81d2fff0aa8b9841'),
 'Research/Problems/observer-rest-projector/results.json':('d4e669602ed03a35c156c566b158684ded4a3890ca884fa1908d0a38c1ca6c2e','c7339c775842ad49ca584c843551083c4c082f75ebd3c1bcb764df9c74f9c8a8')}
selected=[];dispositions=[];changed=[]
for prior in prior_packet['selected_inputs']:
    now=ref(prior['path'])
    if now!=prior:
        assert changed_expected[prior['path']]==(prior['sha256'],now['sha256']);changed.append(prior['path'])
        reason='Exact independently verified current successor. Prior live-path identity is historical and must not be rehashed against the new bytes. All native/scientific consumer applicability remains separately assessed.'
    else:
        reason='Exact prior selected bytes retained. Source/specification/native provenance remains attributable; byte equality alone does not renew old adapter-dependent target, review, formal, publication or lease claims. Current upstream selection and explicit before-use dependency checks govern.'
    selected.append(now);dispositions.append({'prior':prior,'selected_current_bytes':now,'identity_changed':now!=prior,'reason':reason})
assert set(changed)==set(changed_expected)
instruction=ref(BASE/'foundations-target-reader-round2-instructions.md')
assert instruction['sha256']=='5b3800dcf65a3cb79bcdd93467fd4c266293d7e85bfbf33afbbb0b0546c64612'
selected += [instruction,ref(BASE/'foundations-target-reader-round2-instruction-lineage.json'),current_map,index_ref,paper_ref]
for value in verified.values():selected += [artifact_ref(aid) for aid in value['artifacts']]
for aid in ['G5-FOUNDATIONS-TARGETS-R1-RESULT','G5-FOUNDATIONS-TARGETS-R1-ADOPTION','G5-FOUNDATIONS-TARGETS-R1-SNAPSHOT','G5-FOUNDATIONS-IMPL-R3-STAGE1-RESULT','G5-FOUNDATIONS-IMPL-R3-LOGIC-ACCEPTANCE','G5-FOUNDATIONS-RB-INTEGRATED-STAGE1-REVIEW']:
    selected.append(artifact_ref(aid))
for name in ['corpus-manager-IMPL-reader-round5-inspection.json','corpus-IMPL-reader-round5-integration-terminal.json','corpus-reader-round5-plan-evidence.json','corpus-reader-round5-foundations-export-boundary.json','foundations-target-r1-final-manager-inspection-v2.json','foundations-target-r1-manager-adoption.json','foundations-target-r1-manager-adoption-terminal.json','foundations-impl-r3-stage1-final-manager-inspection.json','foundations-RB-integrated-stage1-final-manager-inspection.json','foundations-impl-stage1-acceptance-final-manager-inspection.json','foundations-signature-local-row-size-preparation.json','native-paired-reader-install-r13-current-assessment.json','corpus-reader-round5-common-reader/common-observation.json']:
    selected.append(ref(BASE/name))
selected += [ref('aether-flow-ontology/lean/AEtherFlow/Recovery/LogicalScope.lean'),ref('aether-flow-ontology/lean/AEtherFlow/GRBenchmark/RestSpaceDecomposition.lean')]
by_path={}
for r in selected:
    r=two(r);assert ref(r['path'])==r
    assert r['path'] not in by_path or by_path[r['path']]==r
    by_path[r['path']]=r
selected=list(by_path.values())
historical=keep('foundations-target-reader-round2-retained-specification.json',{'kind':'exact_historical_accepted_specification_and_completed_target_context','construction_task':task_ref,'construction_revision':1586,'historical_acceptance_id':'G5-ACCEPTANCE-FOUNDATIONS-R3','historical_acceptance':prior_accept,'synthesis':synref,'selected_proposal':two(syn['selected_proposal']),'selected_implementer_contract':two(syn['selected_implementer_contract']),'target_premise_addendum':two(syn['target_premise_addendum']),'previous_target_baseline':old_baseline,'previous_packet':old_packets[0],'previous_own_contract':contracts[0],'previous_own_result':artifact_ref('G5-FOUNDATIONS-TARGETS-R1-RESULT'),'previous_manager_adoption':artifact_ref('G5-FOUNDATIONS-TARGETS-R1-ADOPTION'),'source_meaning':'Exact previously accepted R3 definitions/statements/premises and original incomplete obligations remain the scientific specification. This record is not acceptance_current, a fresh public proof result, target adoption or worker lease. Original six-function current-round review and all later implementation/public acceptance duties remain.','direct_input_dispositions':dispositions,'changed_direct_paths':changed,'retained_direct_count':206,'limit':'This finite direct-reference inventory is not a complete operative dependency exemption. Existing target/environment/policy/native/final consumer paths govern affected renewal.'})
plan_context=keep('foundations-target-reader-round2-plan-context.json',{'plan':ref(plan_path),'plan_id':plan['plan_id'],'revision':476,'original_unit':units['TASK-015'],'relevant_requirements':[r for r in plan['requirements'] if r['requirement_id'] in old['baseline']['requirements']],'original_target_criteria':old['baseline']['criteria'],'requirements_total':33,'units_total':34,'scope':'Current015 remains soleactive. Auxiliary target work renews actual affected support; no new original plan unit or lowered claim criterion.'})
packet=keep('inputs-G5-FOUNDATIONS-TARGETS-reader-round2.json',{'kind':'same_owner_foundations_target_current_reader_packet','original_unit':'TASK-015','round':2,'instructions':instruction,'retained_specification':historical,'current_plan_context':plan_context,'selected_inputs':selected,'current_prerequisite_verifications':verified,'current_corpus_map':current_map,'current_corpus_inventory':index_ref,'current_foundations_packet':paper_ref,'historical_foundations_acceptance_id':'G5-ACCEPTANCE-FOUNDATIONS-R3','explicit_applicability':'R13 whole-adapter identity makes prior first-layer environment/target/public acceptance bindings historical until renewed. Exact native runs and accepted mathematical source meanings are retained; no automatic native or long public Research replay. Current shared accepted-edition/Research and Corpus duties are already verified by their original owners.','first_layer_before_next_layer':'Renew exact eligible independent Logic/Decomposition environment, type/model/trust proposals under current reader, with the mixed statement target distinct from theorem proof targets. No claim of current canonical theorem support from old public acceptance. Next-layer dependence waits only for its own genuinely required current accepted support; unaffected target work proceeds.','scope':'All eleven components,63 selected claims,41 home-owner claims,21 individual open-owner obligations, original three target criteria and full six Foundations functions/33requirements/34units/ninepapers remain. Original target own-only write grant and all limits unchanged.','read_display':'Read actual needed scientific definitions/targets and current/retained instructions. Do not expand full native rosters, raw embedded receipts or unrelated private history for administrative metadata. Exact retained personal reads may be used honestly; current before-use dependencies remain mandatory.','common_reuse':'Use exact originating G5 public common observation only for its unchanged established coverage with current dependency checks and honest owner/time attribution. It supplies neither a current lease nor a new solver invocation.','exposures':prior_packet['exposures']})
baseline=copy.deepcopy(old['baseline'])
baseline['inputs']=[r for r in old['baseline']['inputs'] if r!=old_packets[0] and not r['path'].endswith('/foundations-target-r1-instructions.md')]
baseline['inputs'] += [packet,instruction,plan_context,historical]
baseline['dependencies']=list(dict.fromkeys(old['baseline']['dependencies']+['CORPUS-INVENTORY']))
assert {k:v for k,v in baseline.items() if k not in ['inputs','dependencies']}=={k:v for k,v in old['baseline'].items() if k not in ['inputs','dependencies']}
assert baseline['writes']==['Verification/aether-lean-typst-migration/'+TASK+'/work/G5-FOUNDATIONS-TARGETS']
out=keep('foundations-target-reader-round2-definition-prepared.json',{'kind':'conditional_same_owner_material_definition_preparation','task':task_ref,'task_revision':1586,'prior_baseline':old_baseline,'prior_contract':contracts[0],'baseline':baseline,'packet':packet,'instructions':instruction,'retained_specification':historical,'plan_context':plan_context,'same_native':a['native_id'],'role_read':role_ref,'settings':settings_ref,'dependency_change':'Add genuine current CORPUS-INVENTORY prerequisite because this successor explicitly consumes current R5 map/paper packets. Other original target dependencies and every scientific/authority/criteria/slot/write field remain exact.','no_Task_mutation':True,'no_worker_wake':True})
assert ref(TASKDIR/'task.json')==task_ref
print(json.dumps({'prepared':out,'packet':packet,'historical_specification':historical,'selected_inputs':len(selected),'changed_direct_paths':len(changed),'task_revision':1586}),flush=True)
