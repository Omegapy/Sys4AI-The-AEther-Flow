"""Seal only the actual completed graceful pause; no implementation follows."""
from operate import *
import datetime

def load(path):
    return json.loads((ROOT / path).read_bytes())

settlement_ref = ref(BASE / 'pause-r1508-settlement-terminal.json')
settlement = load(settlement_ref['path'])
assert settlement['actual_terminal']['exit_code'] == 0 and not settlement['unresolved_manager_handles']
s = state(); o = s['orchestration']; task_ref = ref(TASKDIR / 'task.json')
assert s['revision'] == 1512 and s['status'] == 'paused' and o['stage'] == 'stopped'
assert o['writer'] == '/root/migration_manager_g5' and o['generation'] == 5
assert task_ref['sha256'] == 'f55ddf14289d23a8ae48d313e48dca2d7d131d908e44a0346d6cfb853bdd49c4'
assert all(a['state'] in ('completed', 'stopped', 'failed', 'revoked') for a in o['assignments'].values() if a['function'] != 'manager')
pp = ROOT / 'Implementation_Plans/Plan_aether-flow-full-lean-4-and-typst-migration_2026-10-10_626FC890/plan.json'
plan = load(pp); plan_ref = ref(pp); before = load(BASE / 'stop-preimage-plan-r468.json')
assert plan['revision'] == 470 and plan['status'] == 'paused'
assert plan_ref['sha256'] == 'c5dd57409c39e50e93af3b81afa110a4be6fc38acfa43cd867f4d7072825f1c8'
assert len(plan['requirements']) == 33 and len(plan['tasks']) == 34
for key in ('requirements', 'objective', 'scope', 'sources', 'coverage'):
    assert plan[key] == before[key]
for a, b in zip(before['tasks'], plan['tasks']):
    for key in ('task_id', 'title', 'action', 'requirement_ids', 'dependencies', 'design_basis', 'acceptance_criteria', 'verification_steps', 'target_artifacts', 'phase_id', 'parallel_group', 'risks'):
        assert a[key] == b[key], (a['task_id'], key)
unit = next(t for t in plan['tasks'] if t['task_id'] == 'TASK-015'); assert unit['status'] == 'paused'
for source, name in [(TASKDIR / 'task.json', 'paused-task-r1512.json'), (pp, 'paused-plan-r470.json')]:
    with (BASE / name).open('xb') as stream:
        stream.write(source.read_bytes())
stop_ref = ref(BASE / 'pause-r1508-terminal-observation.json'); stop = load(stop_ref['path'])
assert stop['all_children_terminal'] and not stop['unresolved_handles'] and not stop['manager_helpers']
sen = stop['owners'][0]; partial_ref = sen['changes'][0]; partial = load(partial_ref['path'])
assert partial_ref['sha256'] == '5faea7dc464d51056499288a3c604014643f8763733853492ee4ae0efb9273e1'
prior_ref = ref(BASE / 'PAUSED-HANDOFF-r1471.json'); prior = load(prior_ref['path'])
assert prior_ref['sha256'] == '7c32da7d0e3aeabd213888e2e08f6e5ebc8f6dac56072b42b7753d8d9eba39d3'
common_ref = ref(BASE / 'inputs-G5-PROJECTOR-round9.json'); common = load(common_ref['path'])
capacity_ref = ref(BASE / 'capacity-r1484-proposal/adoption-result.json'); capacity = load(capacity_ref['path'])
capacity_policy = ref('.agents/skills/agent-task/assets/task-capacity-TASK-20261010-66C3AADA.json')
selected = load(capacity_policy['path'])['exceptions'][0]
assert selected['state_max_bytes'] == 8000000 and selected['intent_max_bytes'] == 9000000
assert selected['admitted_revision'] == 268 and selected['encoding_cutover_bytes'] == 1000000
assert (TASKDIR / 'task.json').stat().st_size < selected['state_max_bytes']

def artifact(identity):
    row = o['artifacts'][identity]
    result = {'path': str((TASKDIR / row['path']).relative_to(ROOT)), 'sha256': row['sha256']}
    assert ref(result['path']) == result
    return result

logs = []
for path in sorted(BASE.glob('pause-r1508-*.json')):
    if any(part in path.name for part in ('execution', 'plan-before', 'plan-after', 'validation')):
        record = load(path)
        if 'returncode' in record:
            assert record['returncode'] == 0
            logs.append({'record': ref(path), 'returncode': 0, 'duration_seconds': record['duration_seconds']})
prepared_names = ['register_projector_reviews_reader_r9.py', 'prepare_projector_senior_reader_r9.py',
                  'register_projector_senior_reader_r9.py', 'accept_projector_senior_reader_r9.py',
                  'prepare_projector_implementer_positive_reader_r9.py', 'prepare_projector_final_rb_reader_r9.py',
                  'projector-implementer-positive-reader-round9-conditional-instructions.md',
                  'projector-final-rb-reader-round9-conditional-instructions.md',
                  'projector-implementer-final-reader-round9-conditional-instructions.md']
installed = {key: ref(value['path']) for key, value in prior['installed_bindings'].items()}
installed['selected_task_capacity_policy'] = capacity_policy
value = {
    'kind': 'exact_paused_migration_handoff', 'created_at': datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'human_instruction': 'come to a graceful stop', 'canonical_pause_complete': True, 'full_plan_complete': False,
    'task': {'id': TASK, 'revision': 1512, 'status': s['status'], 'stage': o['stage'], 'current': task_ref,
             'preserved': ref(BASE / 'paused-task-r1512.json'), 'bytes': (TASKDIR / 'task.json').stat().st_size},
    'plan': {'id': plan['plan_id'], 'revision': 470, 'status': 'paused', 'current': plan_ref,
             'preserved': ref(BASE / 'paused-plan-r470.json'), 'selected_unit': 'TASK-015', 'selected_unit_status': 'paused',
             'requirements': 33, 'units': 34, 'papers': 9, 'all_definitions_preserved': True,
             'completed_units': [t['task_id'] for t in plan['tasks'] if t['status'] == 'completed'],
             'unit_status_counts': {k: sum(t['status'] == k for t in plan['tasks']) for k in sorted({t['status'] for t in plan['tasks']})}},
    'authority': {'manager_assignment': 'MANAGER-G5', 'native_id': '/root/migration_manager_g5',
                  'native_thread_id': '01a12735-fd3b-72c0-9878-0ae247bda68b', 'execution_id': o['execution_id'],
                  'generation': 5, 'writer': o['writer'], 'last_observed_model': 'gpt-6-astra', 'last_observed_effort': 'xhigh',
                  'settings': ref(BASE / 'projector-SEN-reader-round9-native-settings.json'), 'no_replacement': True},
    'prior_checkpoint': prior_ref, 'prior_checkpoint_scope': 'Immutable historical continuation evidence. Its old current-path hashes,6M/7M limits and uncommitted R11 boundary are history, superseded below; no old native result is relabeled.',
    'stop_observation': stop_ref, 'settlement_terminal': settlement_ref, 'canonical_helper_results': logs,
    'actual_work_quiescence': {'all_workers_reconciled': True, 'live_handles': [], 'manager_helpers': [],
                              'same_senior_actual_state': 'completed', 'same_senior_final_writer': sen['actual_final_writer'],
                              'other_owner_basis': 'Retained genuine canonical completed observations; missing roster rows are not new stop evidence.',
                              'implementation_after_human_stop': False},
    'selected_capacity_maintenance': {'status': 'installed_and_current_owner_compatibility_verified', 'adoption': capacity_ref,
                                    'actual_terminal': ref(BASE / 'capacity-r1484-proposal/adoption-terminal.json'),
                                    'milestone': ref(BASE / 'capacity-r1484-proposal/verified-maintenance-milestone.json'),
                                    'reviewed_bundle': ref(BASE / 'capacity-r1484-proposal/publication-bundle.json'),
                                    'postimages': capacity['postimages'], 'policy': capacity_policy,
                                    'state_max_bytes': 8000000, 'intent_max_bytes': 9000000,
                                    'state_headroom_bytes': 8000000 - (TASKDIR / 'task.json').stat().st_size,
                                    'boundary': 'Normal manager-owned reviewed local publication; exact r268 ancestry/event/history/writer preserved, strict final single pin restored, real provider/app coherence and ordinary guarded events observed. No guard/schema/history/default/physics limit change, human exception or consumed recovery reuse. This tranche does not guarantee capacity for every future event.'},
    'retained_engineering_before_r1471': prior['completed_since_prior_checkpoint'],
    'projector_target_R11': {'round': o['subtasks']['PROJECTOR-TARGETS']['round'],
                            'baseline': o['subtasks']['PROJECTOR-TARGETS']['digest'],
                            'verified_record_count': len(o['subtasks']['PROJECTOR-TARGETS']['verified']),
                            'result': artifact('G5-PROJECTOR-TARGETS-R11-RESULT'),
                            'adoption_artifact': artifact('G5-PROJECTOR-TARGETS-R11-ADOPTION'),
                            'snapshot_artifact': artifact('G5-PROJECTOR-TARGETS-R11-SNAPSHOT'),
                            'frozen_target': common['frozen_target'], 'approval': common['target_approval'], 'adoption': common['target_adoption'],
                            'scope': 'Actual current target verification completed before PROJECTOR R9. Mathematical question/model remain R10; current R11 environment/trust renew the reader binding. Complete restProjector-row equality is distinct from equality of all imported rows. No repeated native qualification.'},
    'projector_R9': {'baseline': o['subtasks']['PROJECTOR']['digest'], 'category': 'extra-complex', 'common_packet': common_ref,
                     'six_functions_preserved': True, 'criteria': o['subtasks']['PROJECTOR']['baseline']['criteria'],
                     'candidates': {x: artifact('G5-PROJECTOR-' + x + '-R9-CANDIDATE') for x in 'AB'},
                     'reviews': {x: artifact('G5-PROJECTOR-R' + x + '-R9-REVIEW') for x in 'AB'},
                     'first_assessment_barrier': ref(BASE / 'projector-reader-r9-first-assessment-barrier.json'),
                     'manager_candidate_inspection': ref(BASE / 'projector-reader-r9-private-candidate-inspection.json'),
                     'review_inspection_bundle': ref(BASE / 'projector-reader-r9-reviewer-final-inspection-bundle.json'),
                     'review_registration_terminal': ref(BASE / 'projector-reader-r9-review-registration-terminal.json'),
                     'material_context': ref(BASE / 'projector-reader-r9-senior-material-context.json'),
                     'scope': 'Both originating proposals and genuine current mapped passes are registered, actual owners stopped. Both current source/narratives and all6 candidate/8review pages inspected; exact native history retained with real current reader audits. Proposal passes do not complete integrated acceptance or original015.'},
    'same_senior_boundary': {'assignment_id': 'G5-PROJECTOR-SEN', 'native_id': '/root/migration_manager_g5/projector_senior',
                             'canonical_state': o['assignments']['G5-PROJECTOR-SEN']['state'], 'round': 9,
                             'contract': partial['contract'], 'partial_stop': partial_ref,
                             'read_commit_revision': 1508, 'read_acknowledgement': partial['preserved_current_read_and_admission'][0],
                             'read_inspection': ref(BASE / 'projector-SEN-reader-round9-read-inspection.json'),
                             'reads_terminal': ref(BASE / 'projector-SEN-reader-round9-reads-terminal.json'),
                             'admission_inspection': ref(BASE / 'projector-SEN-reader-round9-admission-inspection.json'),
                             'suspended_release': partial['suspended_release'], 'release_status': 'superseded_by_explicit_human_stop',
                             'work_after_release': partial['work_after_release'], 'remaining_work': partial['remaining_work'],
                             'new_synthesis_or_draft_started': False, 'new_native_or_public_scientific_calls': 0,
                             'discussion_boundary': partial['discussion_boundary'],
                             'scope': 'Required reads/admission/checkpoints complete; only bounded post-release source/evidence/page reads occurred.12 typed/gate/closure leaves were size-inventoried only. Existing page views lack post-view hash confirmation and new saved visual acceptance; preserve that limitation instead of rerunning to stop.'},
    'prepared_unexecuted_later_work': {'sources': [ref(BASE / name) for name in prepared_names],
                                      'lineages': [ref(BASE / name) for name in ['projector-senior-reader-r9-registrar-acceptance-lineage.json', 'prepare_projector_implementer_positive_reader_r9-lineage.json', 'prepare_projector_final_rb_reader_r9-lineage.json']],
                                      'scope': 'Review registrar and senior input preparer already executed as recorded. Senior registration/acceptance and positive IMPL/final RB preparers remain conditional and unexecuted; no IMPL/RB continuation or new senior synthesis exists. Final actual return schemas/selection/inspection govern before any later use.'},
    'retained_scientific_scope': prior['retained_scientific_scope'],
    'remaining_current_route': 'Finish same senior R9 synthesis and current native draft/final stop, then genuine manager inspection/registration/acceptance. Same distinct IMPL current positive typed/public handoff and stop precedes sameRB genuine integrated scientific/nonvacuity leaves, then sameIMPL actual positive/intended causal negatives/exact same-file restorations/final positive/current resource judgment. Continue affected Pilot/shared accepted edition/Research/corpus/Foundations renewals and every original remaining unit016–034/full audit/strictly later inspection. Both original Foundations representative COMPLETE exports already succeeded; no repeated native campaign for bookkeeping and no universal all-pass proof requirement.',
    'installed_bindings': installed,
    'protected_limits': {'native_output_bytes': 2000000000, 'native_profile_purpose': 'initial_qualification', 'memory_bytes': 4294967296, 'seconds': 300, 'processes': 16, 'diagnostic_bytes': 65536, 'staging_entries': 4096, 'raw_line_bytes': 8388608, 'pdf_output_bytes': 134217728, 'guard_shared_seconds': 5, 'guard_inventory_bytes': 134217728, 'guard_entries': 10000, 'guard_inventory_limit_is_not_rss': True},
    'preserved_failures_and_disclosures': {'current_manager_inspector_failure': ref(BASE / 'projector-reviewer-r9-final-inspection-caller-failure.json'),
                                         'current_RB_preparer_failure': ref(TASKDIR / 'artifacts/orchestration/work/G5-PROJECTOR-RB/round9/assembler-preparation-failure.json'),
                                         'scope': 'Preserve historical R4 timing, originating B administrative metadata, RA126-token engineering-memory line with separate display truncation, SEN296-token index output and all actual reading limitations. No pristine-context or current scientific reliance on global metadata. Current read-only manager display/schema failures were corrected within explicit scope; no native replay. Shutdown metadata projection890259 ended in a read-only list/AttributeError and truncated display;765fad recovered only the needed target fields, with no canonical mutation.'},
    'native_goal': 'Root directly observed already paused after human stop; G5 made no goal mutation. Native goal and canonical Task/Plan remain distinct.',
    'next_resume_action': [
        'Require explicit human resume. Reopen this exact handoff, immutable/live Task1512 and Plan470, same G5/execution/generation/native settings/current guidance/role and genuinely affected input identities.',
        'Use supported same-manager execution.resume, Task open, Plan and original TASK-015 resume. No replacement/new Task/generation/model override or replay of committed pause events.',
        'If exact senior inputs remain unchanged, assignment.resume the SAME projector_senior. Retain its committed1508 required reads and partial work; perform current admission/start/interface checkpoints and issue a NEW substantive release. Material changes use the normal stopped-owner/input-before-wake route.',
        'Finish only outstanding senior nested evidence reading, exact applicability of already viewed pages, coherent source/contribution/disclosure synthesis, current native draft/all-page/promotion/freshness and actual final writer/native stop. No completed solver/reviewer/native qualification rerun merely for pause.',
        'After actual manager inspection and current synthesis acceptance, use the same distinct IMPL positive stage, genuine sameRB integrated review, then sameIMPL final positive/intended causal negatives/restorations/resource judgment under exact current contracts. Prepared callers remain conditional on actual returned schemas.',
        'Continue all affected scientific/Pilot/shared-edition/Research/corpus/Foundations and original016–034 duties with all33requirements/34units/ninepapers, exact individual unresolved obligations and unchanged protections. No automatic capacity/limit increase or consumed exceptional recovery reuse.'
    ],
    'manager_write_boundary': 'Only this stop checkpoint serializer is active while writing. Its actual terminal is external; no implementation or optional cleanup follows the checkpoint.',
    'limitations': 'No full-plan completion, new theorem acceptance, R9 senior selection, integrated implementation, external distribution or Git action. Shared knowledge publication is not performed during shutdown; current findings remain in exact evidence and the later normal completion checkpoint remains due.'
}
# Earlier retained route names are historical; the current target and mapped stages above supersede them.
value['retained_scientific_scope'] = dict(value['retained_scientific_scope'])
value['retained_scientific_scope']['remaining_route'] = value['remaining_current_route']
seen = {}
def walk(v):
    if isinstance(v, dict):
        if isinstance(v.get('path'), str) and isinstance(v.get('sha256'), str):
            old = seen.setdefault(v['path'], v['sha256']); assert old == v['sha256'], v['path']
        for child in v.values(): walk(child)
    elif isinstance(v, list):
        for child in v: walk(child)
walk(value)
total = 0
for path, sha in seen.items():
    assert ref(path)['sha256'] == sha, path
    total += (ROOT / path).stat().st_size
assert ref(TASKDIR / 'task.json') == task_ref and ref(pp) == plan_ref
destination = BASE / 'PAUSED-HANDOFF-r1512.json'
with destination.open('x') as stream:
    json.dump(value, stream, indent=2); stream.write('\n')
print(json.dumps({'handoff': ref(destination), 'canonical_pause_complete': True, 'task_revision': 1512, 'task_sha256': task_ref['sha256'], 'plan_revision': 470, 'plan_sha256': plan_ref['sha256'], 'unit_status_counts': value['plan']['unit_status_counts'], 'direct_references_checked': len(seen), 'direct_reference_bytes': total, 'mismatches': [], 'live_handles': []}), flush=True)
