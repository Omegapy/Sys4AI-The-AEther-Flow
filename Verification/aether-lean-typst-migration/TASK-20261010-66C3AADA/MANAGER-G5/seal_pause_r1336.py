"""Seal actual graceful-stop state after the one settlement helper has terminated."""
from operate import *
import datetime

trref = ref(BASE / 'pause-r1336-settlement-terminal.json')
tr = json.loads((ROOT / trref['path']).read_bytes())
assert isinstance(tr['actual_terminal']['exit_code'], int) and 'session_id' not in tr['actual_terminal']
assert not tr['unresolved_manager_handles']
s = state(); o = s['orchestration']
assert o['writer'] == '/root/migration_manager_g5' and o['generation'] == 5
pp = ROOT / 'Implementation_Plans/Plan_aether-flow-full-lean-4-and-typst-migration_2026-10-10_626FC890/plan.json'
plan = json.loads(pp.read_bytes())
original_plan = json.loads((BASE / 'paused-stop-preimage-plan-r448.json').read_bytes())
assert len(plan['requirements']) == 33 and len(plan['tasks']) == 34
assert original_plan['requirements'] == plan['requirements']
for a, b in zip(original_plan['tasks'], plan['tasks']):
    for key in ('task_id', 'title', 'action', 'requirement_ids', 'dependencies', 'design_basis', 'acceptance_criteria', 'verification_steps', 'target_artifacts', 'phase_id', 'parallel_group', 'risks'):
        assert a[key] == b[key], (a['task_id'], key)
assert all(next(x for x in plan['tasks'] if x['task_id'] == tid)['status'] == 'completed' for tid in ['TASK-009', 'TASK-012', 'TASK-013'])
stopref = ref(BASE / 'pause-r1336-terminal-observation.json')
stop = json.loads((ROOT / stopref['path']).read_bytes())
assert stop['all_children_terminal'] and not stop['unresolved_handles'] and not stop['manager_helpers']
for rr in stop['bounded_preservation'] + [r for owner in stop['owners'] for r in owner['changes']]:
    assert ref(rr['path']) == rr
all_reconciled = all(a['state'] in ['completed', 'stopped', 'failed', 'revoked'] for a in o['assignments'].values() if a['function'] != 'manager')
paused = s['status'] == 'paused' and o['stage'] == 'stopped' and plan['status'] == 'paused' and next(t for t in plan['tasks'] if t['task_id'] == 'TASK-014')['status'] == 'paused' and all_reconciled
if tr['actual_terminal']['exit_code'] == 0:
    assert paused and s['revision'] == 1341 and plan['revision'] == 450
for source, name in [(TASKDIR / 'task.json', 'paused-task-r%d.json' % s['revision']), (pp, 'paused-plan-r%d.json' % plan['revision'])]:
    with (BASE / name).open('xb') as handle:
        handle.write(source.read_bytes())
logs = []
for path in sorted(BASE.glob('pause-r1336-*-execution.json')):
    data = json.loads(path.read_bytes())
    logs.append({'record': ref(path), 'returncode': data['returncode'], 'duration_seconds': data['duration_seconds']})
for name in ['pause-r1336-plan-before.json', 'pause-r1336-plan-after-unit.json', 'pause-r1336-plan-after.json', 'pause-r1336-plan-validation.json', 'pause-r1336-task-validation.json']:
    p = BASE / name
    if p.exists():
        data = json.loads(p.read_bytes()); logs.append({'record': ref(p), 'returncode': data['returncode'], 'duration_seconds': data['duration_seconds']})
cw = TASKDIR / 'artifacts/orchestration/work'
common = BASE / 'corpus-round4-common-reader'
common_value = json.loads((common / 'common-observation.json').read_bytes())
owners = []
for entry in stop['owners']:
    suffix = entry['assignment'][-1]
    owners.append({'assignment': entry['assignment'], 'native_id': entry['native_id'], 'canonical_state': o['assignments'][entry['assignment']]['state'], 'actual_native_state': 'completed', 'stop_handoff': entry['changes'][0], 'read_acknowledgement': entry['changes'][1], 'final_writer': entry['final_writer'], 'contract': ref(BASE / ('contract-G5-CORPUS-%s-round4.json' % suffix)), 'read_inspection': ref(BASE / ('corpus-%s-round4-read-inspection.json' % suffix)), 'read_commit': 'Committed at1336; do not replay.' if suffix == 'A' else 'Uncommitted after two actual pre-dispatch guard_timeout failures; no further retry during stop.', 'current_admission_checkpoints_substantive_release': 'Not performed; required after lawful explicit resume.'})
prepared_names = ['prepare_corpus_collection_round4.py', 'register_corpus_candidates_round4.py', 'prepare_corpus_reviewer_round4.py', 'register_corpus_reviews_round4.py', 'prepare_corpus_senior_round4.py', 'register_corpus_senior_round4.py', 'prepare_corpus_implementer_round4.py', 'integrate_corpus_impl_round4.py', 'track_corpus_round4.py']
value = {
    'kind': 'exact_paused_migration_handoff' if paused else 'exact_graceful_stop_handoff_canonical_pause_incomplete',
    'created_at': datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'reason': 'Human explicitly requested: Come to a graceful stop. No substantive work, retry, release or dispatch until explicit resume.',
    'canonical_pause_complete': paused,
    'task': {'id': TASK, 'revision': s['revision'], 'status': s['status'], 'stage': o['stage'], 'current': ref(TASKDIR / 'task.json'), 'preserved': ref(BASE / ('paused-task-r%d.json' % s['revision']))},
    'plan': {'id': plan['plan_id'], 'revision': plan['revision'], 'status': plan['status'], 'current': ref(pp), 'preserved': ref(BASE / ('paused-plan-r%d.json' % plan['revision'])), 'selected_unit': 'TASK-014', 'selected_unit_status': next(t for t in plan['tasks'] if t['task_id'] == 'TASK-014')['status'], 'requirements': 33, 'units': 34, 'papers': 9, 'all_definitions_preserved': True, 'completed_units': [x['task_id'] for x in plan['tasks'] if x['status'] == 'completed'], 'unit_status_counts': {k: sum(x['status'] == k for x in plan['tasks']) for k in sorted({x['status'] for x in plan['tasks']})}},
    'authority': {'manager_assignment': 'MANAGER-G5', 'native_id': '/root/migration_manager_g5', 'native_thread_id': '01a12735-fd3b-72c0-9878-0ae247bda68b', 'execution_id': 'EXEC-LEAN-TYPST-20261010', 'generation': 5, 'writer': o['writer'], 'last_observed_model': 'gpt-6-astra', 'last_observed_reasoning_effort': 'xhigh', 'actual_current_solver_followup_settings': ref(BASE / 'corpus-round4-original-solver-continuations.json'), 'no_replacement': True},
    'stop_observation': stopref,
    'settlement_terminal': trref,
    'canonical_helper_results': logs,
    'canonical_pause_limit': None if paused else 'Actual stop reconciliation is complete at native level, but canonical pause is incomplete at the exact saved state. Preserve any successful prefix and actual failure; no guard repair or retry was performed during stop. Explicit resume must reconcile this real boundary before execution.resume.',
    'corpus_round4': {'baseline': o['subtasks']['CORPUS-INVENTORY']['digest'] if 'CORPUS-INVENTORY' in o['subtasks'] else None, 'common_packet': ref(BASE / 'inputs-G5-CORPUS-round4.json'), 'definition_preparation': ref(BASE / 'corpus-round4-definition-prepared.json'), 'common_input_inspection': ref(BASE / 'corpus-round4-common-input-inspection.json'), 'instructions': ref(BASE / 'corpus-inventory-round4-conditional-instructions.md'), 'plan_context': ref(BASE / 'corpus-plan-context-round4.json'), 'map_preimage': ref(BASE / 'corpus-round4-map-preimage.json'), 'current_map': ref('Research/lean-migration-map.json'), 'owners': owners, 'candidate_status': 'No current R4 candidate authored, no current checkpoint/substantive release, no reviewer/senior/implementer continuation. Prior own candidates preserved. Current peer content remains sealed.', 'exposure_boundaries': 'All distinct R2 solver-B, R2 reviewer-RB and R3 reviewer-RA incidents/dispositions remain selected and attributable through exact current inputs. No new current-peer exposure reported. Raw embedded native receipts/private partials are provenance-only and not expanded as scientific reads.'},
    'B_uncommitted_reads': {'initial_execution': ref(BASE / 'native-reader-stage-corpus-B-r4-reads-execution.json'), 'initial_terminal': ref(BASE / 'corpus-B-round4-reads-initial-terminal.json'), 'retry_basis': ref(BASE / 'corpus-B-round4-reads-retry1-basis.json'), 'retry_execution': ref(BASE / 'native-reader-stage-corpus-B-r4-reads-retry1-execution.json'), 'retry_terminal': ref(BASE / 'corpus-B-round4-reads-retry1-terminal.json'), 'actual_outcomes': [{'session_id': 78443, 'terminal_chunk_id': '3130cd', 'exit_code': 2, 'guard_seconds': 5.0088}, {'session_id': 58952, 'terminal_chunk_id': 'd65a51', 'exit_code': 2, 'guard_seconds': 5.1147}], 'classification': 'Both pre-dispatch guard_timeout, recovery_required false; Task stayed1336. Installed explicit payload files are one-use and removed even on failure. Retry reconstructed exact original event, changing only wrapper log label. No further B attempt.', 'remaining_issue': 'Unresolved guarded-operation latency. Preserve5s/128MiB/10k/full coverage/lock/recheck protections and consumed recovery boundary. No diagnosis/repair during this stop.'},
    'common_public_Research_observation': {'owner': '/root/migration_manager_g5', 'observed_Task_revision': 1332, 'observation': ref(common / 'common-observation.json'), 'operation': ref(common / 'operation.json'), 'release': ref(common / 'release.json'), 'driver': ref(BASE / 'read_corpus_common_research_round4.py'), 'result': ref(common / 'result.json'), 'terminal': ref(common / 'terminal.json'), 'dependency_identity_shards': [ref(p) for p in sorted(common.glob('identities-*.json'))], 'actual_outcome': 'Original85400/PID61387 ended432df7 exit0, public validate result valid_source_linked_records. Actual2documents/2projectorresults/current graph. Public call5506.007640333148s, wrapper5510.587004999863s,1480refs/4820333403B unchanged pre/post.', 'reuse_boundary': 'Genuine G5 observation of the exact selected v2 Research manifest only. It is not a solver invocation or current solver lease. Reuse only unchanged covered checks as existing contracts permit; uncovered/materially affected/explicitly required new public calls remain due. No pause-only replay, no private bypass/cache parameter or weakened checks.', 'excluded': ['Legacy schema1 source-boundary-audit family', 'Nine-paper inventory semantics/relations/obligations and current owner checks', 'Own new native Typst/PDF draft applicability', 'Foundations complete export and later scientific acceptance']},
    'completed_current_work': {'pilot_integration_terminal': ref(BASE / 'pilot-stage013-integration-terminal-round5.json'), 'pilot_plan_terminal': ref(BASE / 'pilot-stage013-plan-transition-terminal-round5.json'), 'learning_checkpoint': ref(BASE / 'pilot-round5-learning-completion-checkpoint.json'), 'scope': 'Original009 projector and012 draft/013 scientific pilot are current completed units. Exact current verified entries and all criteria remain in preservedTask/Plan. No whole-plan completion.'},
    'prepared_unexecuted_after_current_reads': [ref(BASE / n) for n in prepared_names],
    'installed_state': {'runtime_inputs': ref('tools/runtime/runtime-inputs.json'), 'runtime_selection': ref('control_records/physics/runtime-selection-four-module-r7.json'), 'native_runner': ref('tools/physics/run_confined.py'), 'native_profile': ref('control_records/physics/native-profiles/human-authorized-four-module-v1-r12.json'), 'pdf_adapter': ref('tools/physics/native_pdf.py'), 'pdf_profile': ref('control_records/physics/native-delivery-profiles/pdf-delivery-r9.json'), 'combined_delivery_runtime': ref('control_records/physics/native-delivery-profiles/delivery-r9.json'), 'publication_pins': ref('aether-flow-ontology/publication/shared/pins.json'), 'native_output_ceiling_decimal_bytes': 2000000000, 'pdf_output_limit_bytes': 134217728, 'human_authority': ref(BASE / 'export-ceiling-2000000000-human-authority.json'), 'limits': 'Preserve all other existing protection limits and exact accepted records. No automatic cap increase or qualification-only substitute.'},
    'foundations': {'A_sealed_stop': ref(cw / 'G5-FOUNDATIONS-A/round2/graceful-stop/partial-stop-handoff.json'), 'B_sealed_stop': ref(cw / 'G5-FOUNDATIONS-B/round2/partial-stop-handoff.json'), 'scope': 'Both original partials remain sealed/stopped.63 selected claims/41 home-owner claims/21 individual open owner obligations, all six logical functions. Preserve actual successful/failed evidence and prior manager diagnostic exposure. Original solver still owes representative previously blocked COMPLETE export under lawful refreshed exact2b inputs; full declaration/dependency/proof/independent acceptance checks remain.', 'stop_inspection': 'Opaque identity only; no current candidate/source/diagnostic/export/page body opened.'},
    'remaining_scope': 'Original014 current corpus proposals, mapped first assessments/reviews, senior acceptance and separate exact map integration; original015 Foundations and016–034 complete remaining plan, final full audit and strictly later inspection. Preserve ninepapers/all452mirrors/G04M/G05T016/D02spec017/G48support-only and narrowG06/G07 credit. No invented law, weakened claim or universal proof requirement.',
    'all_worker_writes_stopped': True, 'live_handles': [],
    'manager_write_boundary': 'Only this final checkpoint serializer is active while writing. Its actual outer exit must be observed separately. No canonical or substantive work follows this checkpoint.',
    'next_resume_action': [
        'Require explicit human resume. Reopen this exact checkpoint, live Task/Plan, same manager native identity/execution/generation5, actual xhigh inheritance, required role/guidance and genuinely affected current inputs.',
        'If canonical_pause_complete is true, use supported same-manager execution.resume, Task open, Plan and TASK014 resume. If false, first reconcile the exact saved successful stop prefix/failure and real canonical state; never assume stopped or replay committed events.',
        'Both same corpus A/B are actually completed. Keep their exact R4 contracts/common packet/read acknowledgements. With unchanged current inputs use assignment.resume of the SAME owners; material changes require normal observed stop, exact nonwaking packet, committed inputs before followup. No replacement owner or unsolicited wake.',
        'A assignment.reads committed at1336 and must not be replayed. B assignment.reads is missing after two pre-dispatch guard timeouts. Resume bounded supported normal-owner diagnosis of that concrete issue before an eligible missing-only retry; retain existing limits/guards/full coverage and do not reuse consumed exceptional recovery.',
        'Reuse exact retained current read evidence and completed G5 common public Research coverage only where contract and dependency checks permit. New current public owner admission/collaboration checkpoints and NEW substantive releases remain required; no pause-bookkeeping replay of settled scientific/qualification/common-reader work.',
        'Then complete original R4 A/B proposals, genuine current complete canonical set, mapped independent first assessments before peer verdicts, actual current reviews/native all-page handoffs, same senior synthesis/acceptance and distinct implementer/current014 verification.',
        'Continue lawful Foundation refreshed packets/six functions/representative COMPLETE export at exactdecimal2000000000 and all later original units, full33requirements/34units/ninepapers. No additional Root approval gate; preserve all original scientific and resource boundaries.'
    ],
    'native_goal': 'Root owns native-goal pause observation/mutation; this manager performed no goal mutation. The human stop remains in force.',
    'limits': 'Graceful-stop checkpoint only. No current corpus completion, new scientific acceptance, global memory/ontology publication, Git mutation or external distribution. No guard repair or implementation after stop.'
}
assert value['corpus_round4']['baseline'] is not None
out = BASE / ('PAUSED-HANDOFF-r%d.json' % s['revision'])
with out.open('x') as handle:
    json.dump(value, handle, indent=2); handle.write('\n')
seen = {}
def walk(node):
    if isinstance(node, dict):
        if isinstance(node.get('path'), str) and isinstance(node.get('sha256'), str):
            old = seen.setdefault(node['path'], node['sha256']); assert old == node['sha256']
        for child in node.values(): walk(child)
    elif isinstance(node, list):
        for child in node: walk(child)
walk(value)
total = 0
for path, digest in seen.items():
    assert ref(path)['sha256'] == digest, path
    total += (ROOT / path).stat().st_size
print(json.dumps({'handoff': ref(out), 'canonical_pause_complete': paused, 'task_revision': s['revision'], 'task_sha256': value['task']['current']['sha256'], 'plan_revision': plan['revision'], 'plan_sha256': value['plan']['current']['sha256'], 'unit_status_counts': value['plan']['unit_status_counts'], 'direct_references_checked': len(seen), 'direct_reference_bytes': total, 'mismatches': [], 'live_handles': []}), flush=True)
