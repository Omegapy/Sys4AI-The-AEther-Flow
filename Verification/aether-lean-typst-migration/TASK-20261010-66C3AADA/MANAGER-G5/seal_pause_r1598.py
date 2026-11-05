"""Seal actual stop settlement only; no implementation or Git follows here."""
from operate import *
import argparse
import datetime
import os

p=argparse.ArgumentParser();p.add_argument('--settlement-sha256',required=True);args=p.parse_args()
def load(r):
    assert ref(r['path'])==r,r
    return json.loads((ROOT/r['path']).read_bytes())
def own(n):return ref(BASE/n)
settlement_ref=own('pause-r1598-settlement-terminal.json');assert settlement_ref['sha256']==args.settlement_sha256
settlement=load(settlement_ref);assert settlement['actual_terminal']['exit_code']==0 and not settlement['unresolved_manager_handles']
s=state();o=s['orchestration'];taskref=ref(TASKDIR/'task.json')
assert s['revision']==1603 and s['status']=='paused' and o['stage']=='stopped'
assert o['writer']=='/root/migration_manager_g5' and o['execution_id']=='EXEC-LEAN-TYPST-20261010' and o['generation']==5
assert taskref==settlement['task']
assert all(a['state'] in ('completed','stopped','failed','revoked') for a in o['assignments'].values() if a['function']!='manager')
pp=ROOT/'Implementation_Plans/Plan_aether-flow-full-lean-4-and-typst-migration_2026-10-10_626FC890/plan.json';planref=ref(pp);plan=load(planref)
assert plan['revision']==478 and plan['status']=='paused' and planref==settlement['plan']
before=load(own('stop-preimage-plan-r476.json'))
for k in ('requirements','objective','scope','sources','coverage'):assert plan[k]==before[k]
assert len(plan['requirements'])==33 and len(plan['tasks'])==34
for x,y in zip(before['tasks'],plan['tasks']):
    for k in ('task_id','title','action','requirement_ids','dependencies','design_basis','acceptance_criteria','verification_steps','target_artifacts','phase_id','parallel_group','risks'):assert x[k]==y[k],(x['task_id'],k)
assert next(x for x in plan['tasks'] if x['task_id']=='TASK-015')['status']=='paused'
for source,n in [(TASKDIR/'task.json','paused-task-r1603.json'),(pp,'paused-plan-r478.json')]:
    if (BASE/n).exists():assert not (BASE/n).is_symlink() and (BASE/n).read_bytes()==source.read_bytes()
    else:
        with (BASE/n).open('xb') as f:f.write(source.read_bytes())
stopref=own('pause-r1598-terminal-observation.json');stop=load(stopref)
assert stop['all_children_terminal'] and not stop['unresolved_handles'] and not stop['manager_helpers']
priorref=own('PAUSED-HANDOFF-r1512.json');assert priorref['sha256']=='d94ed841bf9769402aa63112c6c98a24b02ac0304ba43a78a429603f25f02e90'
prior=load(priorref)
installed={k:ref(v['path']) for k,v in prior['installed_bindings'].items()}
capacity=ref('.agents/skills/agent-task/assets/task-capacity-TASK-20261010-66C3AADA.json');selected=load(capacity)['exceptions'][0]
assert selected['state_max_bytes']==8000000 and selected['intent_max_bytes']==9000000 and selected['admitted_revision']==268
installed['selected_task_capacity_policy']=capacity
def artifact(identity):
    v=o['artifacts'][identity];r={'path':str((TASKDIR/v['path']).relative_to(ROOT)),'sha256':v['sha256']};assert ref(r['path'])==r;return r
completed={}
for sid in ['RUNTIME','NATIVE-TRUST','PUBLICATION-INPUTS','NATIVE-DELIVERY','DELIVERY-CHECK','PROJECTOR-TARGETS','PROJECTOR','PILOT-DELIVERY','CORPUS-INVENTORY','FOUNDATIONS-TARGETS']:
    st=o['subtasks'][sid];assert len(st['verified'])==1
    v=st['verified'][0];completed[sid]={'round':st['round'],'baseline':st['digest'],'result_id':v['result_id'],'artifacts':[artifact(x) for x in v['artifacts']],
                                     'scope':'Genuinely verified before explicit pause; retained verification is not a new paused-owner lease or replay.'}
owners=[]
for entry in stop['owners']:
    a=o['assignments'][entry['assignment']];partial=load(entry['changes'][0]);slot=a['slot']
    read_events=[x['revision'] for x in o['events'] if x['kind']=='assignment.reads' and x['data']['assignment_id']==a['assignment_id']]
    assert read_events and not any(x>1596 for x in read_events)
    owners.append({'assignment':a['assignment_id'],'native_id':a['native_id'],'canonical_state':a['state'],'round':a['round'],'baseline':a['baseline'],
                   'context':a['context'],'partial_stop':entry['changes'][0],'additional_stop_evidence':entry['changes'][1:],'actual_final_writer':entry['actual_final_writer'],
                   'required_read_state':'A sealed ACK31a8091d, manager inspection incomplete, reads uncommitted' if slot=='A' else 'B required reads unstarted, no ACK, reads uncommitted',
                   'acknowledgement':partial['acknowledgement'] if slot=='A' else None,'preservation':partial['preservation'] if slot=='A' else None,
                   'current_role_reads_committed':False,'latest_historical_role_read_revision':read_events[-1],'historical_role_read_proof_retained':a['role_reads'] is not None,'current_admission_performed':False,'substantive_release_issued':False,
                   'remaining':'Same-owner unchanged-input resume; A finish pending manager read inspection/commit using exact ACK, B finish missing required reads/ACK; then real current admission/checkpoints and NEW release.'})
logs=[]
for pth in sorted(BASE.glob('pause-r1598-*.json')):
    if any(x in pth.name for x in ['execution','plan-before','plan-after','validation']):
        d=json.loads(pth.read_bytes())
        if 'returncode' in d:assert d['returncode']==0;logs.append({'record':ref(pth),'returncode':0,'duration_seconds':d['duration_seconds']})
prepared=['collect_foundations_candidates_reader_round4.py','collect_foundations_candidates_reader_round4.diff','foundations-reviewer-reader-round4-conditional-instructions.md','foundations-senior-reader-round4-conditional-instructions.md']
value={
 'kind':'exact_paused_migration_handoff','created_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),
 'human_instruction':'come to a graceful stop, and then git add, commit, push','canonical_pause_complete':True,'full_plan_complete':False,
 'task':{'id':TASK,'revision':1603,'status':'paused','stage':'stopped','current':taskref,'preserved':own('paused-task-r1603.json'),'bytes':(TASKDIR/'task.json').stat().st_size},
 'plan':{'id':plan['plan_id'],'revision':478,'status':'paused','current':planref,'preserved':own('paused-plan-r478.json'),'selected_unit':'TASK-015','selected_unit_status':'paused','requirements':33,'units':34,'papers':9,'all_definitions_preserved':True,'completed_units':[x['task_id'] for x in plan['tasks'] if x['status']=='completed'],'unit_status_counts':{k:sum(x['status']==k for x in plan['tasks']) for k in sorted({x['status'] for x in plan['tasks']})}},
 'authority':{'manager_assignment':'MANAGER-G5','native_id':'/root/migration_manager_g5','native_thread_id':'01a12735-fd3b-72c0-9878-0ae247bda68b','execution_id':o['execution_id'],'generation':5,'writer':o['writer'],'last_actual_effective_model':'gpt-6-astra','last_actual_effective_effort':'xhigh','actual_settings_and_native_launches':own('foundations-reader-round4-actual-read-launches.json'),'no_replacement_or_override':True},
 'prior_checkpoint':priorref,'prior_checkpoint_scope':'Immutable history only. Its formerly current paths/statuses are superseded by the actual current records below; no old admission or native result is relabeled.',
 'active_continuation_chain':[own('ACTIVE-CONTINUATION-r1586-corpus-R5-complete.json'),own('ACTIVE-CONTINUATION-r1595-foundations-target-R2-verified.json'),own('ACTIVE-CONTINUATION-r1598-foundations-R4-required-reads.json')],
 'stop_observation':stopref,'settlement_terminal':settlement_ref,'canonical_helper_results':logs,
 'actual_work_quiescence':{'all_workers_reconciled':True,'live_handles':[],'manager_helpers':[],'worker_native_states':{'foundations_a':'completed','foundations_b':'completed'},'worker_pid_observation':stop['actual_pid_observation'],'other_owner_basis':'Genuine retained canonical completed observations; omitted roster rows are not new terminal evidence.','implementation_after_human_stop':False},
 'completed_prerequisites':completed,
 'current_corpus':{'installed_map':ref('Research/lean-migration-map.json'),'acceptance_id':'G5-ACCEPTANCE-CORPUS-R5','selected_synthesis':artifact('G5-CORPUS-SEN-R5-SYNTHESIS'),'current_result':artifact('G5-CORPUS-IMPL-R5-RESULT'),'manager_final_inspection':own('corpus-manager-IMPL-reader-round5-inspection.json'),'completion_checkpoint':own('ACTIVE-CONTINUATION-r1586-corpus-R5-complete.json'),'scope':'Current full inventory/map integration, not whole-corpus mathematical or publication completion.'},
 'foundations_targets_R2':{'result':artifact('G5-FOUNDATIONS-TARGETS-R2-RESULT'),'adoption':artifact('G5-FOUNDATIONS-TARGETS-R2-ADOPTION'),'inspection':own('foundations-target-reader-round2-final-manager-inspection.json'),'integration':own('foundations-target-reader-r2-canonical-integration.json'),'integration_terminal':own('foundations-target-reader-r2-canonical-integration-terminal.json'),'registry_addendum':own('foundations-target-reader-round2-registry-applicability-addendum.json'),
                          'scope':'Two current independent environments; Logic eight-theorem proof and twelve-entry mixed statement targets, Decomposition four-theorem target. Genuine statement/trust/model-scope approval only, no integrated proof credit. Independent canonical Logic support prepared; originating current acceptance and actual write exclusions remain before ModelIdentity use. Signature revised COMPLETE output passed but strict raw-line reading refused; Arena memory refusal and all other individual duties retained.'},
 'foundations_R4':{'baseline':o['subtasks']['FOUNDATIONS']['digest'],'baseline_reference':ref(TASKDIR/'artifacts/orchestration'/('baseline_'+o['subtasks']['FOUNDATIONS']['digest']+'.json')),'category':'extra-complex','same_six_functions':True,'common_packet':own('inputs-G5-FOUNDATIONS-reader-round4.json'),'instructions':own('foundations-instructions-reader-round4.md'),'instruction_lineage':own('foundations-instructions-reader-round4-lineage.json'),'definition_prepared':own('foundations-definition-prepared-reader-round4.json'),'definition_inspection':own('foundations-reader-round4-preparation-inspection.json'),'actual_definition_execution':own('native-reader-stage-foundations-revise-reader-round4-execution.json'),'current_input_terminals':[own('foundations-A-reader-round4-input-terminal.json'),own('foundations-B-reader-round4-input-terminal.json')],'owners':owners,'current_candidate_set':[],'current_reviews_synthesis_acceptance_implementation':'Not started. R3 accepted common selection and old candidate history are preserved; no current R4 argument or verdict was shared.','manager_A_read_review':'Only initial administrative ACK display329555 was attempted and truncated. No complete manager read inspection or read commitment is claimed; finish bounded needed recovery on resume. B has no ACK.'},
 'historical_foundations_science':{'accepted_R3_synthesis':artifact('G5-FOUNDATIONS-SEN-R3-SYNTHESIS'),'scope':'Exact retained source/argument/22-page draft/selection and prior integration provenance, not current R4 acceptance or operative support from placeholder templates.','canonical_Logic':ref('aether-flow-ontology/lean/AEtherFlow/Recovery/LogicalScope.lean'),'canonical_Decomposition':ref('aether-flow-ontology/lean/AEtherFlow/GRBenchmark/RestSpaceDecomposition.lean'),'representative_exports':own('corpus-reader-round5-foundations-export-boundary.json'),'representative_export_status':'Both originating representative previously blocked COMPLETE exports already succeeded; no bookkeeping replay.'},
 'common_public_research_observation':own('corpus-reader-round5-common-reader/common-observation.json'),
 'common_reuse_scope':'Actual recorded G5 public v2 observation and exact retained support only; no current worker lease, cache API or uncovered new science/draft credit. Changed or explicitly required checks remain due on actual continuation.',
 'prepared_future_work':{'sources':[own(n) for n in prepared],'scope':'Conditional and unexecuted. The collector source includes corrections after its initial diff; do not assume that initial diff represents every current line. Future actual return schemas, native stops and complete-set gates still govern. No future preparation occurred after the human stop.'},
 'executed_preparation_sources':[own('prepare_foundations_reader_round4.py'),own('prepare_foundations_solver_reader_round4.py')],
 'installed_bindings':installed,'selected_capacity':{'policy':capacity,'state_max_bytes':8000000,'intent_max_bytes':9000000,'admitted_revision':268,'state_headroom_bytes':8000000-(TASKDIR/'task.json').stat().st_size,'adoption_history':own('capacity-r1484-proposal/adoption-result.json'),'scope':'Normal reviewed maintenance, retained full event/history/ancestry; no new capacity, format, schema or guard change at this stop.'},
 'protected_limits':{'native_output_bytes':2000000000,'native_profile_purpose':'initial_qualification','memory_bytes':4294967296,'seconds':300,'processes':16,'diagnostic_bytes':65536,'staging_entries':4096,'raw_line_bytes':8388608,'pdf_output_bytes':134217728,'guard_shared_seconds':5,'guard_inventory_bytes':134217728,'guard_entries':10000,'guard_inventory_limit_is_not_rss':True},
 'preserved_current_caller_failures':[own('foundations-target-reader-round2-final-inspection-caller-failure.json'),own('foundations-A-reader-round4-input-caller-field-alignment.json'),own('pause-r1598-sealer-caller-alignment.json')],
 'remaining_scope':'Original015 full 63 selected claims,41 home-owner claims,21 individual open-owner duties and original three criteria. Same A/B current candidates, mapped current independent reviews/first assessments, senior selection, genuine manager acceptance, separate original implementation, actual integrated scientific/nonvacuity/public acceptance and native exposition. Then all original016-034 units, all nine papers, final publication/whole audit and strictly later inspection. Evidence-or-specific-individually-supported unresolved duty remains; no blanket deferral or invented universal all-pass gate.',
 'next_resume_action':[
    'Require explicit human implementation resume. Reopen this exact checkpoint, live/immutable Task1603 and Plan478, same G5 execution/generation/role/settings and genuinely affected inputs. Git publication alone is not implementation resume.',
    'Use supported same-manager execution.resume, Task open and Plan/TASK015 resume. No new Task, manager, generation, model override or replay of committed stop events.',
    'If exact R4 inputs remain unchanged, assignment.resume SAME original A/B. A already sealed required-read ACK31a8091d: retain it, finish bounded manager inspection and actual reads commit. B has not started required reads and has no ACK: complete that missing work. Material changes use exact stop/message/input-before-wake route.',
    'Both must then obtain actual current admission/start/interface/pending checkpoints and NEW substantive releases. Preserve current candidate seals and own-history/common historical-selection boundaries. No old read or producer observation is silently relabeled current.',
    'Complete the original six-function R4 review/synthesis/acceptance/separate implementation sequence and all remaining full-plan duties. Reuse exact unchanged successful native evidence where its actual contract permits; retain individual refusals and all original mathematical/source obligations.'
 ],
 'git_publication_boundary':'Explicit human Git request is assigned to Root after verified safe stop, using its reviewed source/durable-record scope and generated-artifact exclusions. G5 performed no Git command and asserts no commit/push outcome. Root records actual Git provenance separately without relabeling prior proof evidence.',
 'native_goal_boundary':'Root owns native goal observation/status separately. G5 made no goal mutation and does not infer it from canonical Task/Plan.',
 'manager_write_boundary':'Only this stop-checkpoint serializer is active while writing. Actual outer terminal is external. No implementation, optional cleanup or Git follows in this manager turn.',
 'checkpoint_writer_pid':os.getpid(),'checkpoint_writer_terminal':'Actual external tool result required.',
 'limitations':'Full plan incomplete. Current R4 read inspection/commit/admission/release, current candidates/reviews/synthesis and integrated science remain pending. No new shared memory/ontology publication or scientific validator was run during shutdown.'}
seen={}
def walk(v):
    if isinstance(v,dict):
        if isinstance(v.get('path'),str) and isinstance(v.get('sha256'),str):
            old=seen.setdefault(v['path'],v['sha256']);assert old==v['sha256'],v['path']
        for x in v.values():walk(x)
    elif isinstance(v,list):
        for x in v:walk(x)
walk(value);total=0
for path,digest in seen.items():assert ref(path)['sha256']==digest,path;total+=(ROOT/path).stat().st_size
assert ref(TASKDIR/'task.json')==taskref and ref(pp)==planref
destination=BASE/'PAUSED-HANDOFF-r1603.json'
with destination.open('x') as f:json.dump(value,f,indent=2);f.write('\n')
print(json.dumps({'handoff':ref(destination),'task_revision':1603,'task':taskref,'plan_revision':478,'plan':planref,'direct_references_checked':len(seen),'direct_reference_bytes':total,'mismatches':[],'live_handles':[],'writer_pid':os.getpid()}),flush=True)
