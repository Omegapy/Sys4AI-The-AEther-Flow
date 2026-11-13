"""Prepare original TASK-020 with the exact verified predecessor evidence."""

from copy import deepcopy
from datetime import datetime, timezone
from functools import partial
import json
import sys

from collect_dynamics_candidates import collect
from collect_consistency_candidates import inspect as inspect_pair
from collect_geometry_reviews import put, references
import dynamics_solver_admission as solver
from geometry_board import preserve
from geometry_assignment import TOOLS
from geometry_initial_stop import latest_roster
from geometry_manuscript_corrections import sent
from inspect_geometry_delivery_closure import pointed
from inspect_relativistic_inputs import inspect
from inspect_foundations_public_proof import log_rows
from prepare_consistency import define
from prepare_geometry import PLAN, deduplicate, load, rel
from record_geometry_plan_closure import owner as plan_owner
from task_operations import ACTOR, ASSIGNMENT, MANAGER, ROOT, TASK, TASK_DIR, artifact, read, ref, state, task_state


SID, UNIT, PREPARED = 'CLOSURE-NOTE', 'TASK-020', 'exact-closure-note-prepared.json'
DEPENDENCIES = ('DYNAMICS', 'CONSISTENCY', 'RELATIVISTIC')
PERSPECTIVES = {
    'A': 'Independently verify all reused mathematical statements and port the exact effective dynamics, variation and equivalence narrative.',
    'B': 'Independently verify all reused measurement, cosmological, observer and approximation claims and port the complete manuscript.',
    'RA': 'Independently assess A on exact source, adopted assumptions, dependent formal evidence and complete rendered exposition.',
    'RB': 'Independently assess B on exact source, adopted assumptions, dependent formal evidence and complete rendered exposition.',
    'SEN': 'Select one coherent current manuscript and all exact source and dependent formal dispositions after both mapped reviews.',
    'IMPL': 'Install the exact selected Typst source and verify the fresh qualified integrated draft and correspondence.',
}
SOLVER_PROCEDURE = {
    'handoff_fields': ['task', 'plan', 'binding', 'release', 'retained_admission', 'counts', 'selected_sources',
                       'claim_dispositions', 'formal_module_pairs', 'public_formal_acceptance', 'source_to_GR_recovery',
                       'current_draft', 'board_checkpoints', 'terminal'],
    'claim_aggregate_fields': ['claim_index', 'claim_shards', 'source_coverage', 'source_view_group_ids', 'dependency_reuse',
                               'original_equation_labels', 'original_citations'],
    'claim_row_fields': ['claim', 'frozen_claim', 'owner_unit', 'disposition', 'public_acceptance', 'source_to_GR_recovery',
                         'dependency_reuse', 'original_occurrences', 'current_native_locators', 'qualified_owner_evidence'],
    'native_locator_fields': ['kind', 'span', 'document_id', 'label', 'composition'],
    'source_coverage_fields': ['source', 'native_source', 'original_line_count', 'line_runs', 'native_abstract', 'views',
                               'source_requirements', 'contextual_claims_without_local_frozen_occurrence'],
    'coverage_line_run_fields': ['source', 'claims'],
    'coverage_view_fields': ['span', 'label'],
    'coverage_requirement_fields': ['frozen_requirement', 'group', 'claims', 'source_spans', 'native_view'],
    'source_coverage_shape': ('Use an object keyed by frozen group ID for views and by exact requirement ID for source_requirements. '
                              'native_abstract and each view contain a real label and exact extent span. Each line run uses the '
                              'four-field exact original span in source and the frozen claim IDs in claims.'),
    'selected_source_fields': ['source', 'preimage'],
    'selected_source_preimage': {'state': 'absent'},
    'formal_module_pairs': {},
    'draft_fields': ['record', 'manifest', 'composition', 'source', 'pdf', 'state', 'label_inventory', 'label_count',
                     'page_count', 'all_page_observation'],
    'page_observation_fields': ['record', 'inspected_previews', 'pages_inspected', 'unresolved_visual_findings'],
    'terminal_fields': ['task', 'plan', 'binding', 'all_native_runs_reaped', 'current_matching', 'native_runs'],
    'checkpoint_keys': ['before_start', 'before_shared_interface', 'before_candidate_revision', 'before_final_handoff'],
    'concrete_source_counts': {'original_lines': 154, 'original_occurrences': 78, 'source_line_runs': 35, 'source_requirements': 16},
    'requirement': ('Propose exactly the absent editable Typst entrypoint and its qualified research draft from your own granted work. '
                    'Independently map every exact frozen claim, each original occurrence, ten equation anchors, seven citation keys, '
                    '16 source views and all 57 reuse edges. Include precise exact owner evidence or a previously named retained obligation '
                    'with its argument. For C10, G30 and G47, preserve their explicitly frozen legacy obligations even though they have no '
                    'reuse-edge row. Attribute S02 to the future TASK-022 home and its available frozen source, keeping current evidence distinct. '
                    'Public status is attributed per claim and source-to-GR remains false. Keep formal_module_pairs empty '
                    'because this paper owns no new Lean module or proof duty. Do not run Lean or duplicate accepted source. Verify every '
                    'actual rendered page and preserve the exact qualified compile/query/PDF observations and terminal identities. '
                    'Keep your candidate sealed in your fitted work and use the supplied role_protocol and actual release.'),
}


def stage_native_name_recovery():
    task, head, plan = state(), ref(TASK), ref(PLAN)
    assert task['revision'] == 2128
    current = task['orchestration']
    calls, refusal = {}, None
    for row, digest in log_rows('01a1cbbd-d550-7bb3-ba1d-9a705137b449'):
        value = row['payload']
        call = value.get('call_id')
        if (value.get('namespace'), value.get('name')) == ('collaboration', 'spawn_agent'):
            args = json.loads(value['arguments'])
            if args.get('task_name') == 'closure-note_a':
                calls[call] = digest
        if value.get('type') == 'function_call_output' and call in calls:
            error = value['output']
            assert error == 'agent_name must use only lowercase letters, digits, and underscores'
            refusal = {'native_call_sha256': calls[call], 'native_output_sha256': digest, 'diagnostic': error}
    assert refusal is not None
    actions = {}
    for slot in ('A', 'B'):
        assignment = solver.aid(slot, SID)
        owner = current['assignments'][assignment]
        assert owner['state'] == 'reserved' and owner['native_id'] is None
        original = ref(MANAGER / f'{assignment}-contract.json')
        details = load(original)
        native = solver.native_name(slot, SID)
        assert native == details['native_id'].replace('/closure-note_', '/closure_note_')
        new = rel(MANAGER / solver.contract_name(slot, SID))
        reads = [new if path == original['path'] else path for path in owner['fit']['reads']]
        revised = preserve(solver.contract_name(slot, SID), {**details, 'native_id': native, 'reads': reads})
        assert revised['path'] == new
        assert original in owner['context']
        context = [revised if item == original else item for item in owner['context']]
        actions[slot] = {'assignment': assignment, 'native': native, 'refused_contract': original,
                         'contract': revised, 'fit': {**owner['fit'], 'reads': reads}, 'context': context, 'role': owner['role']}
    evidence = preserve('exact-closure-note-native-name-recovery-r2128.json', {
        'task': head, 'plan': plan, 'at': datetime.now(timezone.utc).isoformat(), 'refusal': refusal, 'actions': actions,
        'authority': 'Correct only native launch names and exact contract self-reference. Preserve both existing reservations, immutable common baseline and every scope.',
    })
    print(json.dumps({'recovery': evidence, 'actions': {slot: {'native': row['native'], 'contract': row['contract'],
                     'context': [item['sha256'] for item in row['context']]} for slot, row in actions.items()}}), flush=True)


def bind_native_name_recovery():
    task, plan = state(), ref(PLAN)
    recovery = ref(MANAGER / 'exact-closure-note-native-name-recovery-r2128.json')
    prepared = load(recovery)
    assert 2130 <= task['revision'] <= 2132 and prepared['plan'] == plan
    roster = latest_roster()
    for slot, action in prepared['actions'].items():
        current = task['orchestration']['assignments'][action['assignment']]
        assert current['native_id'] == action['native'] and current['state'] == 'active' and not current['role_reads']
        if current['context'] == action['context']:
            continue
        notice = preserve(f'G6-CLOSURE-NOTE-{slot}-actual-native-name-handoff.json', {
            'actual_send': sent(action['native'], prepared['at']), 'exact_recovery': recovery,
            'contract': action['contract'], 'current_roster': roster,
        })
        data = {'assignment_id': action['assignment'], 'role': action['role'], 'fit': action['fit'], 'context': action['context'],
                'receipt': {'tool': 'collaboration.send_message', 'native_id': action['native'],
                            'artifact_sha256s': [r['sha256'] for r in action['context']],
                            'evidence': f'Actual exact normalized-native bootstrap input {notice["sha256"]}.'},
                'runtime': {'tools': TOOLS, 'depth': 2, 'available_slots': 2, 'evidence': [notice]},
                'reason': 'Normalize only the initial native launch name and bind its exact corrected role contract.'}
        task = put(task, 'assignment.inputs', data, f'Bound the exact corrected native-name contract for Closure Note {slot}.',
                   f'Actual bootstrap notice and preserved refusal SHA-256 {notice["sha256"]}.',
                   'Verify the actual isolated native context, selected settings and exact role reads before admission.')
    assert task['revision'] == 2132
    print(json.dumps({'task': ref(TASK), 'revision': task['revision'], 'recovery': recovery}), flush=True)


def stage_owner_support():
    sys.path.insert(0, str(ROOT / 'tools/physics'))
    from source_records import reference

    task, head, plan = state(), ref(TASK), ref(PLAN)
    assert task['revision'] == 2134
    orchestration = task['orchestration']
    baseline = orchestration['subtasks'][SID]
    details = load(solver.contract('A', SID))
    common = load(details['common_packet'])
    paper = load(common['paper_packet'])

    @task_state.orch.versioned
    def verified(value):
        with task_state.orch.using_retained_verifications(task_state.retained_task_verifications(value, TASK_DIR)):
            return {name: task_state.orch.verified_current(orchestration, name, value, ROOT, TASK_DIR)
                    for name in ('FOUNDATIONS', 'GEOMETRY', 'DYNAMICS', 'CONSISTENCY', 'RELATIVISTIC', 'PROJECTOR')}

    current = verified(task)
    sources = {}
    foundations_result = artifact(task, 'G6-FOUNDATIONS-IMPL-R6-FINAL-DRAFT')
    foundations = load(foundations_result)
    foundations_map = foundations['correspondence_index']
    sources['TASK-015'] = {
        'verification': current['FOUNDATIONS']['inspection'][0], 'claims': foundations_map,
        'formal': foundations_result, 'current_public_records': foundations['current_proof_records'],
        'index': {entry['claim_id']: {'leaf': leaf, 'json_pointer': f'/claims/{i}'}
                  for leaf in load(foundations_map)['shards'] for i, entry in enumerate(load(leaf)['claims'])},
        'status_fields': ['current_evidence', 'individual_duty', 'retained_argument'],
    }
    geometry_verification, = [r for r in current['GEOMETRY']['inspection'] if r['path'].endswith('geometry-final-manager-verification-r1896.json')]
    geometry = load(geometry_verification)
    geometry_map = load(geometry['exact_delivery_inspection'])['claim_dispositions']
    sources['TASK-016'] = {
        'verification': geometry_verification, 'claims': geometry_map, 'formal': geometry['formal_dispositions'],
        'index': {entry['claim_id']: {'leaf': leaf, 'json_pointer': f'/rows/{i}'}
                  for leaf in load(geometry_map)['claim_shards'] for i, entry in enumerate(load(leaf)['rows'])},
        'status_fields': ['disposition_at_synthesis', 'individually_remaining_duty', 'retained_argument',
                          'existing_accepted_exact_scope', 'candidate_proof_or_definition'],
    }
    for unit, name in (('TASK-017', 'DYNAMICS'), ('TASK-018', 'CONSISTENCY'), ('TASK-019', 'RELATIVISTIC')):
        prior = common['current_prerequisites'][name]
        assert prior['verification'] in current[name]['inspection']
        sources[unit] = {
            'verification': prior['verification'], 'claims': prior['claims'], 'formal': prior['formal'],
            'index': load(prior['claims'])['claim_index'],
            'status_fields': ['disposition', 'public_acceptance', 'named_duty', 'retained_argument', 'specific_remaining_work'],
        }
    pilot = artifact(task, 'G5-PROJECTOR-IMPL-R9-RESULT')
    actual_pilot = load(pilot)
    final_pilot = load(actual_pilot['final_positive'])['result']
    assert final_pilot['status'] == 'current'
    index, exact = {}, []
    for claim in paper['claims']:
        frozen_ref = paper['claim_leaf_bindings'][claim]
        frozen = pointed(frozen_ref)
        unit = frozen['responsible_later_unit']
        row = {'owner_unit': unit, 'frozen_claim': frozen_ref, 'original_status': frozen['disposition'],
               'home': frozen['proposed_home']}
        if unit in sources:
            entry = sources[unit]
            owner_row = entry['index'][claim]
            assert (pointed(owner_row).get('claim') or pointed(owner_row).get('claim_id')) == claim
            row.update(owner_row=owner_row, owner_verification=entry['verification'],
                       owner_claim_index=entry['claims'], owner_formal_aggregate=entry['formal'],
                       status_fields=entry['status_fields'])
            if unit == 'TASK-015':
                row['current_public_records'] = entry['current_public_records']
            if claim == 'G05T':
                row['exact_remaining_geometry_gate'] = geometry['public_inspection']
        elif unit == 'retained-pilot-read-only':
            assert claim == 'G05' and frozen['evidence']
            row.update(owner_verification=current['PROJECTOR']['inspection'][0], retained_source=frozen['evidence'][0],
                       owner_result=pilot, formal_result=final_pilot['record'])
        else:
            assert (claim, unit) == ('S02', 'TASK-022')
            row.update(frozen_source_requirements=[{'leaf': x['leaf'], 'json_pointer': x['json_pointer']}
                                                   for x in frozen['source_requirement_refs']],
                       status_boundary='The exact original evidence supports contextual reuse. The original future TASK-022 home retains its independent work.')
        index[claim] = row
        exact.extend(references(row))
    exact = deduplicate(exact)
    for item in exact:
        reference(item)
    assert set(index) == set(paper['claims']) and len(index) == 60
    assert ref(TASK) == head and ref(PLAN) == plan
    support = preserve('exact-closure-note-fitted-owner-evidence-r2134.json', {
        'task': head, 'plan': plan, 'baseline': baseline['digest'], 'paper': common['paper_packet'],
        'counts': {'claims': 60, 'reuse_edges': 57, 'exact_operating_refs': len(exact)},
        'claim_index': index, 'exact_references': exact,
        'read_boundary': ('Use only the exact granted leaves and published owner aggregates in this index. Carry other nested raw export, '
                          'old Task and unrelated producer paths as historical citations. The current owner row and checked result support its '
                          'exact status. Do not rerun prior formal work or infer public acceptance from compile, replay or structure.'),
    })
    actions = {}
    for slot in ('A', 'B'):
        owner = orchestration['assignments'][solver.aid(slot, SID)]
        assert owner['state'] == 'active' and owner['role_reads']
        context = [*owner['context'], support]
        paths = list(dict.fromkeys([*owner['fit']['reads'], support['path'], *[item['path'] for item in exact]]))
        fit = {**owner['fit'], 'reads': [path for path in paths if not any(path != q and path.startswith(q.rstrip('/') + '/') for q in paths)]}
        actions[slot] = {'assignment': owner['assignment_id'], 'native': owner['native_id'], 'role': owner['role'],
                         'fit': fit, 'context': context}
    stage = preserve('exact-closure-note-owner-support-prepared-r2134.json', {
        'task': head, 'plan': plan, 'at': datetime.now(timezone.utc).isoformat(), 'support': support, 'actions': actions,
    })
    print(json.dumps({'prepared': stage, 'support': support, 'count': len(exact),
                      'context': {slot: [r['sha256'] for r in row['context']] for slot, row in actions.items()}}), flush=True)


def bind_owner_support():
    task = state()
    staged = ref(MANAGER / 'exact-closure-note-owner-support-prepared-r2134.json')
    prepared = load(staged)
    assert 2134 <= task['revision'] <= 2136 and prepared['plan'] == ref(PLAN)
    roster = latest_roster()
    for slot, action in prepared['actions'].items():
        owner = task['orchestration']['assignments'][action['assignment']]
        assert owner['state'] == 'active' and owner['native_id'] == action['native'] and owner['role_reads']
        if owner['context'] == action['context']:
            continue
        notice = preserve(f'G6-CLOSURE-NOTE-{slot}-actual-owner-support-handoff.json', {
            'actual_send': sent(action['native'], prepared['at']), 'prepared': staged,
            'exact_support': prepared['support'], 'actual_roster': roster,
        })
        data = {'assignment_id': action['assignment'], 'role': action['role'], 'fit': action['fit'], 'context': action['context'],
                'receipt': {'tool': 'collaboration.send_message', 'native_id': action['native'],
                            'artifact_sha256s': [r['sha256'] for r in action['context']],
                            'evidence': f'Actual identical current evidence handoff {notice["sha256"]}.'},
                'runtime': {'tools': TOOLS, 'depth': 2, 'available_slots': 2, 'evidence': [notice]},
                'reason': 'Fit the identical already verified per-claim owner evidence needed before either solver is substantively released.'}
        task = put(task, 'assignment.inputs', data, f'Bound the identical exact Closure Note owner evidence for solver {slot}.',
                   f'No substantive owner work began before this read-fit correction. Exact notice SHA-256 {notice["sha256"]}.',
                   'Require each independently observed native to verify identical support and current owner admission.')
    assert task['revision'] == 2136
    print(json.dumps({'task': ref(TASK), 'revision': task['revision'], 'support': prepared['support']}), flush=True)


def start():
    task, head, plan_ref = state(), ref(TASK), ref(PLAN)
    prior = load(ref(MANAGER / 'relativistic-managed-plan-closure-r498.json'))
    assert prior['task'] == head and prior['plan'] == plan_ref and task['revision'] == prior['task_revision']
    assert prior['units_complete'] == 19 and prior['plan_revision'] == 498
    result, _ = plan_owner('update-task', UNIT, receipt_label='exact-closure-note', payload={
        'patch': {'status': 'in_progress'}, 'confirmed': True,
        'authority_basis': 'The user resumed the complete migration. The current Task manager opens the next original dependency-ready unit.',
        'summary': 'Start original TASK-020 after verified Dynamics, Consistency and Relativistic Recovery.',
    })
    assert result['plan']['revision'] == 499 and result['plan']['canonical_committed'] and ref(TASK) == head


def prepare():
    task, head, plan_ref = state(), ref(TASK), ref(PLAN)
    o = task['orchestration']
    plan = load(plan_ref)
    units = {row['task_id']: row for row in plan['tasks']}
    unit = units[UNIT]
    assert unit['status'] == plan['status'] == 'in_progress' and plan['revision'] == 499
    assert unit['dependencies'] == ['TASK-017', 'TASK-018', 'TASK-019'] and len(units) == 34 and len(plan['requirements']) == 33
    assert not task_state.orch.unresolved(o, manager=False) and SID not in o['subtasks']
    frozen_ref = inspect(persist=True, unit_id=UNIT, slug='exact_closure_note', view_prefix='N', expected_counts=(60, 0, 0, 57, 60, 16, 1))
    frozen = load(frozen_ref)
    paper = load(frozen['packet'])
    predecessor = o['subtasks']['RELATIVISTIC']['baseline']
    previous_policy, previous_common, _ = (load(item) for item in predecessor['inputs'])

    @task_state.orch.versioned
    def verified(value):
        with task_state.orch.using_retained_verifications(task_state.retained_task_verifications(value, TASK_DIR)):
            return {sid: task_state.orch.verified_current(o, sid, value, ROOT, TASK_DIR) for sid in DEPENDENCIES}

    current = verified(task)
    exact_results, delivery_refs, protected = {}, [], list(predecessor['protected'])
    protected.extend(item['path'] for item in (paper['source'], paper['historical_original_pdf']))
    protected.append(paper['canonical_pdf'])
    for name, facts in current.items():
        evidence, = [item for item in facts['inspection'] if f'{name.lower()}-final-manager-verification-' in item['path']]
        checked = load(evidence)
        delivery = load(checked['exact_delivery_inspection'])
        assert checked['all_owned_processes_stopped'] and not checked['material_threads']
        exact_results[name] = {'result_id': facts['result_id'], 'baseline': facts['baseline'], 'verification': evidence,
                               'claims': checked['claim_dispositions'], 'formal': checked['formal_dispositions']}
        delivery_refs.extend((evidence, checked['exact_delivery_inspection'], checked['claim_dispositions'], checked['formal_dispositions']))
        protected.extend(delivery['installed_sources'])
    protected = list(dict.fromkeys(protected))
    exact = deduplicate([frozen_ref, *frozen['exact_source_evidence'], *previous_common['source_and_formal_evidence'],
                         *delivery_refs, *[ref(path) for path in protected if (ROOT / path).is_file()],
                         *[ref(row['home']) for row in paper['dependency_reuse'] if (ROOT / row['home']).is_file()]])
    for item in exact:
        read(item)
    mutable = {'status', 'evidence', 'completed_at', 'blocker_reason', 'pause_reason', 'skip_reason', 'skip_authority'}
    common = preserve(f'exact-closure-note-common-inputs-r{task["revision"]}.json', {
        'kind': 'frozen_original_exact_closure_note_common_inputs', 'plan_boundary': plan_ref,
        'original_unit': {key: value for key, value in unit.items() if key not in mutable},
        'requirements': [row for row in plan['requirements'] if row['requirement_id'] in unit['requirement_ids']],
        'paper_packet': frozen['packet'], 'accepted_corpus_inventory': frozen['inventory'], 'counts': frozen['counts'],
        'current_prerequisites': exact_results, 'source_and_formal_evidence': exact, 'native': previous_common['native'],
        'proposed_exclusive_writes': frozen['proposed_exclusive_writes'], 'retained_G05T_disposition': frozen['retained_G05T_disposition'],
        'scientific_duties': [
            'Retain all 60 claims, 57 reuse relationships, 16 source views, original equations, cites and source scope.',
            'Reopen the current owner record for each reused formal claim. Preserve each conditional or individually unresolved claim, its source argument and exact owning gate. The packet has no new home-owner duty.',
            'Preserve effective model and benchmark premises, finite local-clock/light and cosmological inference assumptions and limits, the G05T disposition and the open source-to-GR derivation.',
            'The one exclusive source is the editable Typst entrypoint. Produce a qualified pending-review research draft. Preserve earlier TeX and PDF and original family review/cutover gates.',
        ],
    })
    sys.path.insert(0, str(ROOT / '.agents/skills/memory/scripts'))
    import memory_packet
    memory = memory_packet.build_packet(ROOT, task_path=rel(TASK), execution_id=o['execution_id'], generation=o['generation'],
                                        actor=ACTOR, record_ids=[], max_records=0, subtask_id=SID)
    memory_ref = memory_packet.freeze_packet(ROOT, memory, rel(MANAGER / f'exact-closure-note-memory-r{task["revision"]}.json'), actor=ACTOR)
    implementation = MANAGER.parent / f'work/G6-{SID}-IMPL'
    slots = deepcopy(predecessor['slots'])
    participants = {ASSIGNMENT: {'namespace': rel(MANAGER / 'boards' / SID / 'collaboration'), 'subtask_id': None}}
    for slot in slots:
        slot['perspective'] = PERSPECTIVES[slot['slot']]
        aid = f'G6-{SID}-{slot["slot"]}'
        work = implementation if slot['slot'] == 'IMPL' else TASK_DIR / 'artifacts/orchestration/work' / aid
        participants[aid] = {'namespace': rel(work / 'collaboration'), 'subtask_id': SID}
    policy = preserve(f'exact-closure-note-policy-r{task["revision"]}.json', {
        **previous_policy, 'participants': participants,
        'subtasks': {SID: {**previous_policy['subtasks']['RELATIVISTIC'], 'audience': list(participants)}},
    })
    baseline = {**predecessor, 'objective': unit['action'], 'requirements': unit['requirement_ids'],
                'criteria': unit['acceptance_criteria'], 'dependencies': list(DEPENDENCIES), 'slots': slots,
                'rationale': 'Independent mathematical-dependency and manuscript reconstruction with separate mapped scientific review.',
                'reads': list(dict.fromkeys([*predecessor['reads'], *[item['path'] for item in exact]])),
                'writes': [*frozen['proposed_exclusive_writes'], rel(implementation)], 'protected': protected,
                'inputs': [policy, common, memory_ref], 'authority': 'Original TASK-020 with its three verified Plan prerequisites.',
                'deliverable': 'Complete original Exact Closure Note, exact reused proof boundaries and qualified editable Typst research draft.'}
    task_state.orch.baseline(baseline, ROOT)
    assert ref(TASK) == head and ref(PLAN) == plan_ref
    prepared = preserve(PREPARED, {'task': head, 'plan': plan_ref, 'policy': policy, 'memory': memory_ref,
                                  'common': common, 'baseline_template': baseline, 'exact_read_count': len(exact)})
    print(json.dumps({'prepared': prepared, 'paper': frozen['packet'], 'claims': 60}), flush=True)

def inspect_candidates(task, fixed):
    import re

    sys.path.insert(0, str(ROOT / 'tools/physics'))
    from records_v2 import span

    observed = inspect_pair(task, fixed, scope_id=SID, unit=UNIT)
    owner_index = load(ref(MANAGER / 'exact-closure-note-fitted-owner-evidence-r2134.json'))['claim_index']
    for slot, row in observed['solvers'].items():
        details = load(solver.contract(slot, SID))
        common = load(details['common_packet'])
        paper = load(common['paper_packet'])
        handoff = load(row['handoff'])
        claims = load(handoff['claim_dispositions'])
        original = read(paper['source']).decode('utf-8')
        labels = re.findall(r'\\label\{([^}]+)\}', original)
        citations = {key.strip() for group in re.findall(r'\\(?:textcite|parencite|autocite)\{([^}]+)\}', original)
                     for key in group.split(',')}
        assert len(labels) == 10 and claims['original_equation_labels'] == labels
        assert len(citations) == 7 and set(claims['original_citations']) == citations
        assert handoff['public_formal_acceptance'] == 'unverified' and handoff['source_to_GR_recovery'] is False
        assert not handoff['formal_module_pairs']
        source = handoff['current_draft']['source']
        assert source == handoff['selected_sources'][paper['native_entrypoint']]['source']
        coverage = load(claims['source_coverage'])
        assert coverage['source'] == paper['source'] and coverage['native_source'] == source
        assert coverage['original_line_count'] == 154 == len(original.splitlines())
        assert len(coverage['line_runs']) == 35 and len(coverage['source_requirements']) == 16
        views = coverage['views']
        if isinstance(views, list):
            views = {view['source_group_id']: view for view in views}
        assert set(views) == set(paper['source_view_ids'])
        inventory = load(common['accepted_corpus_inventory'])
        original_coverage, = [leaf for leaf in inventory['A_line_coverage_sources'] if leaf['path'].endswith('/coverage-N.json')]
        for index, (observed_run, expected_run) in enumerate(zip(coverage['line_runs'], load(original_coverage)['line_runs'], strict=True)):
            assert all(observed_run[key] == value for key, value in expected_run.items())
            if 'frozen_run' in observed_run:
                assert observed_run['frozen_run'] == {'leaf': original_coverage, 'json_pointer': f'/line_runs/{index}'}
            if 'original_span' in observed_run:
                assert observed_run['original_span']['source'] == paper['source']
                span(observed_run['original_span'])
        requirement_refs = [item.get('frozen_requirement', item) for item in coverage['source_requirements']]
        assert all(item['leaf'] in inventory['source_requirements'] for item in requirement_refs)
        assert {pointed(item)['source_group'] for item in requirement_refs} == set(views)
        draft = handoff['current_draft']
        visual = draft['all_page_observation']
        visual = load(visual) if set(visual) == {'path', 'sha256'} else visual
        document, = load(draft['record'])['documents']
        assert visual['inspected_previews'] == document['page_previews']
        assert visual['pages_inspected'] == list(range(1, draft['page_count'] + 1)) and not visual['unresolved_visual_findings']
        if visual['record'] != draft['record']:
            inner = load(visual['record'])
            assert inner.get('candidate', inner.get('record')) == draft['record']
        row['page_observation'] = visual['record']
        occurrences = 0
        for shard in claims['claim_shards']:
            for entry in load(shard)['rows']:
                claim = entry['claim']
                owner = owner_index[claim]
                evidence = entry['qualified_owner_evidence']
                assert entry['owner_unit'] == owner['owner_unit']
                for key in ('owner_row', 'home', 'owner_verification', 'owner_claim_index', 'owner_formal_aggregate',
                            'frozen_source_requirements', 'retained_source'):
                    assert evidence.get(key) == owner.get(key)
                frozen_claim = pointed(paper['claim_leaf_bindings'][claim])
                assert entry['original_occurrences'] == [item for item in frozen_claim['occurrences'] if item['source'] == paper['source']]
                occurrences += len(entry['original_occurrences'])
                for location in entry['original_occurrences']:
                    span({key: location[key] for key in ('source', 'start_line', 'end_line', 'span_sha256')})
                for locator in entry['current_native_locators']:
                    assert locator['span']['source'] == source
                    span(locator['span'])
        assert occurrences == 78
        row['original_equation_count'], row['original_citation_count'] = len(labels), len(citations)
    return observed


def mapped_review_protocol(task, origin, candidate_ref, release, *, support=None, scientific_checks=None):
    h = load(candidate_ref)
    claim = load(h['claim_dispositions'])
    draft = h['current_draft']
    document, = load(draft['record'])['documents']
    native = load(document['detail'])
    support = support or ref(MANAGER / 'exact-closure-note-fitted-owner-evidence-r2134.json')
    assert release['shared_owner_evidence'] == support
    exact = deduplicate([h['retained_admission'], h['terminal'], h['claim_dispositions'],
                         *claim['claim_shards'], claim['source_coverage'], *references(draft),
                         document['detail'], *document['page_previews'],
                         *(native[key] for key in ('compile_run', 'query_run', 'pdf_run')),
                         support, *load(support)['exact_references']])
    assert all(any(item['path'] == allowed or item['path'].startswith(allowed.rstrip('/') + '/')
                   for allowed in origin['fit']['reads']) for item in exact)
    return {'exact_evidence': exact, 'review_protocol': {
        'checkpoint_fields': SOLVER_PROCEDURE['checkpoint_keys'],
        'first_assessment_fields': ['task', 'mapped_candidate', 'outcome', 'criteria_findings'],
        'handoff_fields': ['task', 'plan', 'binding', 'release', 'retained_admission', 'mapped_candidate',
                           'mapped_candidate_id', 'outcome', 'criteria_findings', 'first_assessment', 'board_checkpoints', 'terminal'],
        'terminal_fields': ['task', 'plan', 'binding', 'new_native_runs', 'current_matching'],
        'criterion_row_fields': ['criterion', 'outcome', 'finding', 'evidence'],
        'scientific_checks': scientific_checks or [
            'Bind every reuse and open obligation to the actual frozen owner evidence.',
            'Reopen all original equation anchors, citations, source views and every current rendered page.',
            'Verify the effective-model assumptions, distinct causal/clock/light and observer scopes, current G05T, and open source-to-GR derivation.',
        ],
        'requirement': ('Seal your own first assessment of your one exact mapped version before reading any other verdict. '
                        'Use one passed or rejected finding per original criterion. If rejected, include exact original/current spans, '
                        'scope and a concrete acceptance check in required_corrections. Record all four board checkpoints and zero new runs.'),
    }}


if __name__ == '__main__':
    command = sys.argv[1]
    if command == 'define':
        define(scope=SID, prepared_name=PREPARED)
    elif command == 'stage-native-name':
        stage_native_name_recovery()
    elif command == 'bind-native-name':
        bind_native_name_recovery()
    elif command == 'stage-owner-support':
        stage_owner_support()
    elif command == 'bind-owner-support':
        bind_owner_support()
    elif command in ('reserve', 'reserve-review'):
        reviews = command == 'reserve-review'
        solver.reserve(reviews=reviews, scope=SID, review_protocol=mapped_review_protocol if reviews else None,
                       isolated=True, procedure=None if reviews else SOLVER_PROCEDURE)
    elif command == 'spawn':
        solver.observe_spawn(sys.argv[2], scope=SID)
    elif command == 'ready':
        solver.observe_ready(sys.argv[2], json.load(sys.stdin), scope=SID)
    elif command in ('admit', 'release', 'admit-review', 'release-review'):
        solver.admission(release=command.startswith('release'), reviews=command.endswith('-review'), scope_id=SID, unit_id=UNIT)
    elif command == 'collect':
        fixed = int(sys.argv[2])
        collect(partial(inspect_candidates, fixed=fixed), scope=SID, inspection_name=f'exact-closure-note-solver-stop-inspection-r{fixed}.json')
    else:
        {'start': start, 'prepare': prepare}[command]()
