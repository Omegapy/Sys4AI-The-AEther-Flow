"""Reconcile one exact selected-origin LocalMeasurements proof-body continuation."""

from datetime import datetime, timezone
import json
import sys

from collect_consistency_candidates import inspect_sources, run_reference
from collect_consistency_synthesis import inspect as inspect_senior
from collect_dynamics_candidates import process_identities
from collect_dynamics_reviews import collect as collect_reviews, inspect as inspect_reviews
from collect_geometry_reviews import put
from collect_relativistic_synthesis import check_material
from consistency_mapped_corrections import bind, release
from dynamics_integration_admission import stage_senior
from dynamics_solver_admission import aid, contract
from geometry_board import preserve
from geometry_initial_stop import latest_roster
from geometry_integration_release import last_stop
from prepare_geometry import PLAN, deduplicate, load, rel
from prepare_relativistic import SID, UNIT
from relativistic_mapped_corrections import LOCAL_MODULE, materialize, same_native_pair
from relativistic_review_isolation import EDITION
from task_operations import ACTOR, MANAGER, ROOT, TASK, artifact, read, ref, state


SLOT = 'A'
ORIGIN = aid(SLOT, SID)
SENIOR = aid('SEN', SID)
V2_CANDIDATE = 'G6-CANDIDATE-RELATIVISTIC-A-R1-V2'
V2_REVIEW = 'G6-REVIEW-RELATIVISTIC-RA-R1-V2'
V3_CANDIDATE = 'G6-CANDIDATE-RELATIVISTIC-A-R1-V3'
V3_ARTIFACT = 'G6-RELATIVISTIC-A-R1-V3-CANDIDATE-LEAF'
DESTINATION = 'aether-flow-ontology/lean/AEtherFlow/GRBenchmark/LocalMeasurements.lean'
FIRST_SENIOR = 2101
PRELIMINARY_ARTIFACT = 'G6-RELATIVISTIC-SEN-R1-PRELIMINARY-SELECTION'
PROOF_NAME = LOCAL_MODULE + '.massive_clock_time'
LOCAL_EVIDENCE = 'relativistic-local-proof-recovery'
INSERT_BEFORE = '  have htimelike : spatialLength dx dy dz ^ 2 < (c * dt) ^ 2 := by\n'
INSERT_AFTER = '        rw [neg_add_rev, neg_neg]\n'
INSERTION = '        exact add_comm _ _\n'


def validate_selected_delta(original, attempted, selected):
    before, failed, final = map(read, (original, attempted, selected))
    anchor = (INSERT_AFTER + INSERT_BEFORE).encode()
    assert failed.count(anchor) == 1
    assert final == failed.replace(anchor, (INSERT_AFTER + INSERTION + INSERT_BEFORE).encode(), 1)
    declaration = b'theorem massive_clock_time'
    marker = b':= by\n'
    next_declaration = b'\ntheorem unit_null_increment'
    prefix = before.index(marker, before.index(declaration)) + len(marker)
    assert failed[:prefix] == before[:prefix] == final[:prefix]
    suffix = before.index(next_declaration, prefix)
    assert failed.endswith(before[suffix:]) and final.endswith(before[suffix:])


def preparation_name(fixed):
    return f'{LOCAL_EVIDENCE}-prepared-r{fixed}.json'


def reconcile_preliminary():
    task = state()
    assert FIRST_SENIOR <= task['revision'] <= FIRST_SENIOR + 2
    inspected_name = f'relativistic-preliminary-senior-inspection-r{FIRST_SENIOR}.json'
    path = MANAGER / inspected_name
    if not path.exists():
        inspection = inspect_senior(task, FIRST_SENIOR, scope=SID, unit=UNIT, material_check=check_material)
        inspection['senior_scope_disposition'] = ref(MANAGER / 'relativistic-senior-session-read-scope-disposition-r2101.json')
        preserve(inspected_name, inspection)
    inspection_ref = ref(path)
    observed = load(inspection_ref)
    assert observed['plan'] == ref(PLAN)
    handoff = load(observed['handoff'])
    assert observed['inspected_sources_and_coverage']['selected_candidate_id'] == V2_CANDIDATE
    recommendation = handoff['selected_local_repair_recommendation']
    assert recommendation['theorem'] == PROOF_NAME and recommendation['module'] == LOCAL_MODULE
    if task['orchestration']['assignments'][SENIOR]['state'] != 'completed':
        task = put(task, 'assignment.observe', {
            'assignment_id': SENIOR, 'receipt': observed['actual_roster']['receipt'],
            'changes': [observed['handoff'], observed['terminal'], inspection_ref],
        }, 'Reconciled the stopped Relativistic senior and provisional selection.',
            f'Exact independent selection, manager previews and terminal inspection SHA-256 {inspection_ref["sha256"]}.',
            'Carry the selected exact LocalMeasurements proof-body correction to its originating solver.')
    if PRELIMINARY_ARTIFACT not in task['orchestration']['artifacts']:
        task = put(task, 'artifact.register', {'artifact_id': PRELIMINARY_ARTIFACT, 'assignment_id': SENIOR,
                    'source_path': observed['handoff']['path']},
                   'Registered the exact preliminary Relativistic senior selection and proof recommendation.',
                   f'Exact senior stopped handoff SHA-256 {observed["handoff"]["sha256"]}.',
                   'Keep the provisional source selection separate from canonical synthesis and acceptance.')
    print(json.dumps({'task': ref(TASK), 'revision': task['revision'], 'preliminary': artifact(task, PRELIMINARY_ARTIFACT)}), flush=True)


def prepare(fixed):
    task, head, plan = state(), ref(TASK), ref(PLAN)
    assert task['revision'] == fixed == FIRST_SENIOR + 2
    o = task['orchestration']
    origin, details = o['assignments'][ORIGIN], load(contract(SLOT, SID))
    assert origin['state'] == 'completed' and origin['fit']['writes'] == [details['work']]
    assert o['assignments'][SENIOR]['state'] == 'completed'
    baseline = o['subtasks'][SID]
    original = artifact(task, o['candidates'][V2_CANDIDATE]['artifact_id'])
    previous = load(original)
    senior = load(artifact(task, PRELIMINARY_ARTIFACT))
    assert senior['selected_candidate_ref'] == original
    review = artifact(task, o['reviews'][V2_REVIEW]['findings'])
    verdict = load(review)
    assert verdict['mapped_candidate'] == original and verdict['outcome'] == 'passed'
    initial = materialize(previous['local_proof_attempt'])
    attempt = initial['runs']['compile']
    stopped_compile = load(attempt)
    observation = load(stopped_compile['observation'])
    assert stopped_compile['phase'] == 'compile' and stopped_compile['request']['module'] == LOCAL_MODULE
    assert observation['status'] == 'tool_failure' and observation['exit_code'] == 1 and observation['terminal_reaped']
    assert 'unsolved goals' in observation['stdout'] and '⊢ -(dx ^ 2 + dy ^ 2 + dz ^ 2)' in observation['stdout']
    attempted, = stopped_compile['sources']
    source = previous['selected_sources'][DESTINATION]['source']
    assert previous['formal_module_pairs'][LOCAL_MODULE]['source'] == source
    recommendation = senior['selected_local_repair_recommendation']
    assert (recommendation['failed_compile'], recommendation['failed_observation']) == (attempt, stopped_compile['observation'])
    assert (recommendation['attempted_source'], recommendation['selected_source']) == (attempted, source)
    original_export = previous['formal_exports'][LOCAL_MODULE]
    selected_names = load(original_export['execution'])['request']['selected']
    assert PROOF_NAME in selected_names and read(attempted).count((INSERT_AFTER + INSERT_BEFORE).encode()) == 1
    work = details['work']
    repair = f'{work}/round1/selected-local-proof-recovery'
    reads = [original, review, verdict['first_assessment'], attempt, stopped_compile['observation'], attempted,
             original_export['execution'], original_export['observation'], original_export['output']]
    packet = preserve(f'{details["release_directory"].removeprefix(rel(MANAGER) + "/")}/{LOCAL_EVIDENCE}-r{fixed}.json', {
        'kind': 'exact_Relativistic_selected_local_proof_body_recovery', 'task_before_binding': head, 'plan': plan,
        'assignment': ORIGIN, 'slot': SLOT, 'native': origin['native_id'],
        'baseline': artifact(task, 'baseline_' + baseline['digest']),
        'round': baseline['round'], 'policy': baseline['baseline']['inputs'][0], 'candidate': original, 'supersedes': V2_CANDIDATE,
        'mapped_review': review, 'first_assessment': verdict['first_assessment'],
        'module': LOCAL_MODULE, 'declaration': PROOF_NAME, 'previously_qualified_source': source,
        'failed_compile': attempt, 'failed_observation': stopped_compile['observation'], 'attempted_source': attempted,
        'retained_export': original_export, 'retained_draft': previous['current_draft'],
        'shared_source_obligations': load(previous['packet'])['shared_source_obligations'],
        'selected': selected_names, 'limits': {'total_seconds': 300, 'memory_bytes': 8 << 30,
                    'staging_output_bytes': 2_000_000_000, 'raw_line_bytes': 8 << 20, 'raw_declarations': 50_000},
        'source_scope': work, 'evidence_scope': repair, 'source_root': repair + '/lean',
        'handoff': repair + '/RELATIVISTIC-A-SELECTED-LOCAL-PROOF-HANDOFF.json',
        'candidate_handoff': repair + '/RELATIVISTIC-A-R1-V3-HANDOFF.json',
        'substantive': [
            'Start with the exact previously failed attempted source in a new immutable subtree. Add exactly one line, eight spaces then exact add_comm _ _, after rw [neg_add_rev, neg_neg] on the residual metric-algebra calculation.',
            'Prove the change from the original qualified source is solely within the named theorem body and the change from the failed source is that one line. Keep exact statement, imports, definitions, trust and all other body bytes.',
            'Use the existing admitted 300-second/8 GiB proof profile and qualification, one exact qualified compile, fresh replay and complete-module export through installed formal_check in that order. Keep the exact original selected names, imports and output limits. Stop at the first actual failure and retain all outputs.',
            'If export passes, run the installed _raw_export structural read under the existing 300 seconds/8 GiB Python supervisor. Preserve its real observation. Authenticate original bytes and compare exact elaborated types and universe names for every owned declaration separately; the old oversized row is diagnostic only. Keep public acceptance unverified.',
            'Preserve the exact native manuscript, six-page draft, redshift source/pair/export, correspondence and shared source dispositions. No redshift, Typst, PDF or public proof run. If structural validation/type checks do not pass, retain the v2 source and candidate exactly.',
            'Use the four installed collaboration checkpoints, record current immutable retained Task admission, and return terminal evidence with all actual native and Python run observations and no current process matches. Stay within the fixed own scope.',
        ],
        'python_validation': ('Use the installed run_confined._supervise_native process mechanics with a separate isolated .venv/bin/python -I -B '
                              'worker from your exact admitted scope. Copy the selected proof profile limits, use timeout=300 and the exact 8 GiB RSS '
                              'ceiling, and retain actual process metrics and stop state. The worker runs _raw_export on only the current complete '
                              'qualified export. Pass the exact current assignment reads to _raw_export. Separately authenticate the old raw file '
                              'by source_records.reference and use its parsed owned type and universe fields only as comparison evidence. Compare '
                              'every owned name/type/universe, retain each hash and report all_owned_types_equal.'),
        'result_fields': ['task', 'plan', 'binding', 'release', 'packet', 'retained_admission', 'previous_candidate', 'source', 'runs',
                          'structural', 'type_comparison', 'selected', 'successor', 'board_checkpoints', 'terminal'],
        'candidate_fields': sorted(previous),
        'candidate_rules': ('A success uses a separate V3 candidate with current task/plan/release, previous V2 originating_candidate, exact supersedes ID, '
                            'changed local source, updated local compile/replay/export and declaration source spans, current local attempt and terminal. '
                            'Keep the exact V2 manuscript, draft, source coverage and shared_source_checks. In the claim aggregate, retain prior shards '
                            'and exact locators except for shards containing R02 or R08. In those successor shards only these two rows may change. '
                            'Update their disposition, qualified_owner_scope and named_duty.specific_remaining_work/status to actual current local '
                            'evidence. Preserve each original argument, source coverage, claim text, assumptions, G05T distinction and public-unverified status. '
                            'Keep the exact predecessor claim aggregate via accepted_predecessor and rebind the affected claim_index leaf references.'),
        'terminal_fields': ['task', 'plan', 'binding', 'all_native_runs_reaped', 'current_matching', 'native_runs', 'python_validation'],
    })
    context = deduplicate([*origin['context'], original, review, packet])
    paths = list(dict.fromkeys([*origin['fit']['reads'], *[x['path'] for x in [*context, *reads]]]))
    fit = {**origin['fit'], 'reads': [p for p in paths if not any(p != q and p.startswith(q.rstrip('/') + '/') for q in paths)]}
    action = {'assignment': ORIGIN, 'native': origin['native_id'], 'packet': packet, 'context': context, 'role': origin['role'],
              'fit': fit, 'stop_identity': load(previous['release'])['native_identity']}
    value = preserve(preparation_name(fixed), {'task': head, 'plan': plan, 'at': datetime.now(timezone.utc).isoformat(),
                     'actions': {SLOT: action}})
    assert ref(TASK) == head and ref(PLAN) == plan
    print(json.dumps({'prepared': value, 'native': action['native'], 'packet': packet,
                      'context': [x['sha256'] for x in context]}), flush=True)


def inspect_recovery(task, release_ref):
    sys.path.insert(0, str(ROOT / 'tools/physics'))
    from records_v2 import span
    from run_confined import native_processes
    from source_records import reference, retained_scope

    head, plan = ref(TASK), ref(PLAN)
    release_ = load(release_ref)
    packet = load(release_['packet'])
    receipt = ref(release_['handoff'])
    result = load(receipt)
    prior = load(packet['candidate'])
    scope = ROOT / release_['scope']
    assert head == result['task'] == release_['task'] and plan == result['plan'] == release_['plan']
    assert result['packet'] == release_['packet'] and result['release'] == release_ref
    assert result['previous_candidate'] == packet['candidate'] and result['binding'] == release_['binding']
    assert result['retained_admission']['sha256'] == head['sha256']
    assert retained_scope(result['binding'], result['retained_admission']) == scope
    assert reference(result['source']).is_relative_to(ROOT / packet['source_root'])
    validate_selected_delta(packet['previously_qualified_source'], packet['attempted_source'], result['source'])
    terminal = load(result['terminal'])
    assert terminal['task'] == head and terminal['plan'] == plan and terminal['binding'] == result['binding']
    assert terminal['all_native_runs_reaped'] and not terminal['current_matching']
    phases = set(result['runs'])
    assert phases in ({'compile'}, {'compile', 'replay'}, {'compile', 'replay', 'export'})
    previous_terminal = load(prior['terminal'])
    old_observations = [run_reference(item) for item in previous_terminal['native_runs']]
    observations = [run_reference(item) for item in terminal['native_runs']]
    current_observations = [load(item)['observation'] for item in result['runs'].values()]
    assert len({item['path'] for item in observations}) == len(observations)
    assert {item['path']: item['sha256'] for item in observations} == {
        item['path']: item['sha256'] for item in [*old_observations, *current_observations]}
    native = native_processes()
    common = load(load(contract(SLOT, SID))['common_packet'])
    identities = set(process_identities(terminal))
    for item in old_observations:
        old = load(item)
        assert old['terminal_reaped'] and old['descendants_terminal'] and not old['remaining_processes']
        identities.update(process_identities(old))
    for phase, item in result['runs'].items():
        execution = load(item)
        assert execution['phase'] == phase and execution['request']['module'] == LOCAL_MODULE
        if phase != 'compile':
            assert execution['compile'] == result['runs']['compile']
        assert execution['sources'] == [result['source']]
        assert execution['profile'] == common['native']['proof_profile'] and execution['qualification'] == common['native']['proof_boundary']
        assert execution['observation'] in observations
        run = load(execution['observation'])
        assert run['terminal_reaped'] and run['descendants_terminal'] and not run['remaining_processes']
        assert not run['descendant_inventory_unknown'] and run['elapsed_seconds'] <= 300 and run['peak_sampled_rss_bytes'] <= 8 << 30
        identities.update(process_identities(run))
    assert not [(pid, start) for pid, start in identities if pid in native and tuple(native[pid]['start']) == start]
    assert len(result['board_checkpoints']) == 4
    assert all(load(item)['remaining'] == 0 for item in result['board_checkpoints'].values())
    roster = latest_roster()
    status = {row['agent_name']: row['agent_status'] for row in roster['receipt']['result']['agents']}
    assert status['/root'] == status[ACTOR] == 'running' and set(status[packet['native']]) == {'completed'}
    stopped = last_stop(packet['native'], release_['native_identity'])
    successor = result['successor']
    python_run = terminal['python_validation']
    if python_run is not None:
        assert python_run == result['structural']
        bounded = load(python_run)
        assert bounded['terminal_reaped'] and bounded['descendants_terminal'] and not bounded['remaining_processes']
        assert not bounded['descendant_inventory_unknown'] and bounded['elapsed_seconds'] >= 0
        if bounded['status'] == 'passed':
            assert bounded['elapsed_seconds'] <= 300 and bounded['peak_sampled_rss_bytes'] <= 8 << 30
        else:
            assert bounded['elapsed_seconds'] <= 300 or bounded['stop_reason'] == 'timeout'
            assert bounded['peak_sampled_rss_bytes'] <= 8 << 30 or bounded['stop_reason'] == 'memory_limit'
        pids = set(process_identities(bounded))
        assert pids and not [(pid, start) for pid, start in pids if pid in native and tuple(native[pid]['start']) == start]
    if result['selected']:
        assert successor is not None and reference(successor).is_relative_to(ROOT / packet['evidence_scope'])
        revised = load(successor)
        assert revised['task'] == head and revised['plan'] == plan and revised['binding'] == result['binding']
        assert revised['release'] == release_ref and revised['packet'] == release_['packet']
        assert revised['originating_candidate'] == packet['candidate'] and revised['supersedes'] == V2_CANDIDATE
        for key in ('current_draft', 'shared_source_checks', 'public_formal_acceptance', 'source_to_GR_recovery'):
            assert revised[key] == prior[key]
        old_claims, current_claims = load(prior['claim_dispositions']), load(revised['claim_dispositions'])
        stable = ('source', 'source_coverage', 'source_view_group_ids', 'dependency_reuse', 'original_equation_labels', 'original_citations')
        assert all(old_claims[k] == current_claims[k] for k in stable)
        assert current_claims['accepted_predecessor'] == prior['claim_dispositions']
        assert set(current_claims['claim_index']) == set(old_claims['claim_index'])
        changed = set()
        for old_leaf, new_leaf in zip(old_claims['claim_shards'], current_claims['claim_shards'], strict=True):
            old_rows, new_rows = load(old_leaf)['rows'], load(new_leaf)['rows']
            affected_shard = False
            for previous_row, current_row in zip(old_rows, new_rows, strict=True):
                if previous_row == current_row:
                    continue
                affected_shard = True
                claim = previous_row['claim']
                changed.add(claim.rsplit(':', 1)[-1])
                assert changed <= {'R02', 'R08'}
                allowed = {'disposition', 'qualified_owner_scope', 'named_duty'}
                assert {k: v for k, v in previous_row.items() if k not in allowed} == {
                    k: v for k, v in current_row.items() if k not in allowed}
                allowed = {'specific_remaining_work', 'status'}
                assert {k: v for k, v in previous_row['named_duty'].items() if k not in allowed} == {
                    k: v for k, v in current_row['named_duty'].items() if k not in allowed}
                for phase in ('compile', 'replay'):
                    assert current_row['qualified_owner_scope'][phase] == result['runs'][phase]
            if not affected_shard:
                assert old_leaf == new_leaf
        assert changed == {'R02', 'R08'}
        assert revised['selected_sources'] == {**prior['selected_sources'], DESTINATION: {**prior['selected_sources'][DESTINATION], 'source': result['source']}}
        for module, row in prior['formal_module_pairs'].items():
            if module != LOCAL_MODULE:
                assert same_native_pair(revised['formal_module_pairs'][module], row)
                assert revised['formal_exports'][module] == prior['formal_exports'][module]
        for key in ('compile', 'replay'):
            assert revised['formal_module_pairs'][LOCAL_MODULE][key] == result['runs'][key]
        assert revised['formal_module_pairs'][LOCAL_MODULE]['source'] == result['source']
        original_declarations, current_declarations = prior['formal_declarations'], revised['formal_declarations']
        assert set(original_declarations) == set(current_declarations)
        for name, row in current_declarations.items():
            old = original_declarations[name]
            if row['module'] != LOCAL_MODULE:
                assert row == old
                continue
            assert row['source'] == result['source'] and row['span']['source'] == result['source']
            span(row['span'])
            assert row['public_acceptance'] == old['public_acceptance'] == 'unverified'
            assert {key: row[key] for key in ('declaration', 'kind', 'claim', 'module')} == {
                key: old[key] for key in ('declaration', 'kind', 'claim', 'module')}
            for phase in ('compile', 'replay'):
                assert row[phase] == result['runs'][phase]
        proof = materialize(revised['local_proof_attempt'])
        assert proof['selected'] and proof['same_statement_types'] and proof['structural_result'] == 'complete_bounded_structural_read'
        assert python_run is not None and load(result['structural'])['status'] == 'passed'
        comparison = load(result['type_comparison'])
        assert comparison['all_owned_types_equal'] is True
        assert bounded['type_comparison'] == result['type_comparison'] and bounded['timeout'] == 300
        assert bounded['limits'] == common['native']['proof_limits']
        assert comparison['module_header_non_inventory_fields_equal'] and comparison['all_source_declared_types_equal']
        assert comparison['structural_result'] == 'complete_bounded_structural_read'
        assert comparison['module'] == LOCAL_MODULE and comparison['source'] == result['source']
        assert comparison['previous_output'] == packet['retained_export']['output']
        assert comparison['raw_lines_including_header'] == comparison['rows'] + 1
        assert comparison['rows'] <= comparison['declaration_limit'] == packet['limits']['raw_declarations']
        assert comparison['maximum_line_bytes'] <= comparison['row_limit'] == packet['limits']['raw_line_bytes']
        source_names = {name for name, item in current_declarations.items() if item['module'] == LOCAL_MODULE}
        generated = {LOCAL_MODULE + '.metricSquare.eq_1'}
        assert set(comparison['surviving_generated_declarations']) == generated
        assert set(comparison['comparison']) == source_names | generated
        assert set(comparison['removed_internal_tactic_rows']) == {PROOF_NAME + f'._simp_1_{index}' for index in range(1, 8)}
        assert comparison['owned_declarations'] == 10 and comparison['previous_owned_declarations'] == 17
        assert comparison['dependency_inventories_checked'] == comparison['rows']
        assert not comparison['removed_tactic_names_current_dependencies']
        assert comparison['public_formal_acceptance'] == comparison['whole_environment_equivalence'] == 'unverified'
        for name, typed in comparison['comparison'].items():
            assert typed['equal']
            if name in source_names:
                assert typed['kind'] == current_declarations[name]['kind']
            for key in ('type', 'universe_names', 'universes'):
                assert typed[f'before_{key}_sha256'] == typed[f'after_{key}_sha256']
        export = load(result['runs']['export'])
        assert export['request']['selected'] == packet['selected'] and not export['request'].get('qualification_only', False)
        assert comparison['export'] == result['runs']['export'] and comparison['output'] == export['output']
        assert reference(export['output']).stat().st_size == comparison['raw_bytes']
        assert revised['formal_exports'][LOCAL_MODULE]['execution'] == result['runs']['export']
        assert revised['terminal'] == result['terminal'] and revised['retained_admission'] == result['retained_admission']
        prior_failed = ref(ROOT / packet['evidence_scope'] / 'python-structural-observation-r2104.json')
        assert comparison['previous_python_observation'] == prior_failed
        old_python = load(prior_failed)
        assert old_python['status'] == 'tool_failure' and old_python['exit_code'] == 1
        assert old_python['terminal_reaped'] and old_python['descendants_terminal'] and not old_python['remaining_processes']
        paper = load(common['paper_packet'])
        inspect_sources(revised, paper, common['native'], scope, unit=UNIT)
    else:
        prior_failed = None
        assert successor is None and (result['structural'] is None or load(result['structural'])['status'] != 'passed'
                                      or result['type_comparison'] is None or not load(result['type_comparison'])['all_owned_types_equal'])
    assert ref(TASK) == head and ref(PLAN) == plan
    return {'task': head, 'plan': plan, 'release': release_ref, 'proof_receipt': receipt, 'terminal': result['terminal'],
            'selected': result['selected'], 'candidate': successor, 'previous_candidate': packet['candidate'],
            'actual_roster': roster, 'native_stop': stopped, 'prior_python_comparison_refusal': prior_failed}


def collect(release_ref):
    task = state()
    fixed = load(release_ref)['revision']
    assert fixed <= task['revision'] <= fixed + 3
    name = f'{LOCAL_EVIDENCE}-inspection-r{fixed}.json'
    inspected = ref(MANAGER / name) if (MANAGER / name).exists() else preserve(name, inspect_recovery(task, release_ref))
    result = load(inspected)
    assert result['plan'] == ref(PLAN) and result['release'] == release_ref
    if task['orchestration']['assignments'][ORIGIN]['state'] != 'completed':
        task = put(task, 'assignment.observe', {'assignment_id': ORIGIN, 'receipt': result['actual_roster']['receipt'],
                   'changes': [result['proof_receipt'], result['terminal'], inspected]},
                   'Reconciled the stopped selected LocalMeasurements proof-body continuation.',
                   f'Exact stopped proof outcome and limits SHA-256 {inspected["sha256"]}.',
                   'Use the exact observed improvement for an affected recheck, or retain the preceding selected source.')
    if result['selected']:
        if V3_ARTIFACT not in task['orchestration']['artifacts']:
            task = put(task, 'artifact.register', {'artifact_id': V3_ARTIFACT, 'assignment_id': ORIGIN,
                       'source_path': result['candidate']['path']}, 'Registered the selected exact Relativistic local proof-body candidate.',
                       f'Exact qualified current successor SHA-256 {result["candidate"]["sha256"]}.',
                       'Record the same originating source and candidate supersession.')
        leaf = artifact(task, V3_ARTIFACT)
        assert leaf['sha256'] == result['candidate']['sha256']
        subtask = task['orchestration']['subtasks'][SID]
        if V3_CANDIDATE not in task['orchestration']['candidates']:
            task = put(task, 'candidate.record', {'candidate_id': V3_CANDIDATE, 'assignment_id': ORIGIN, 'artifact_id': V3_ARTIFACT,
                       'baseline': subtask['digest'], 'round': subtask['round'], 'supersedes': V2_CANDIDATE,
                       'findings': 'Selected local proof-body-only improvement after a distinct preliminary senior selection.',
                       'revalidation': 'Exact source-local continuation with qualified compile, replay and complete structural export, plus unchanged scientific manuscript, redshift and public status.'},
                       'Recorded the selected Relativistic proof-body candidate against its exact predecessor.',
                       f'Current exact candidate SHA-256 {leaf["sha256"]}.',
                       'Return only this affected candidate to its isolated current mapped reviewer.')
    print(json.dumps({'task': ref(TASK), 'revision': task['revision'], 'inspected': inspected,
                      'selected': result['selected']}), flush=True)

def prepare_review(fixed, recovered):
    from collect_geometry_reviews import references

    task, head, plan = state(), ref(TASK), ref(PLAN)
    assert task['revision'] == fixed
    observed = load(recovered)
    assert observed['selected'] and observed['plan'] == plan
    o = task['orchestration']
    registered = artifact(task, V3_ARTIFACT)
    revised = load(registered)
    assert registered['sha256'] == observed['candidate']['sha256']
    review = artifact(task, o['reviews'][V2_REVIEW]['findings'])
    previous = load(review)
    assert previous['outcome'] == 'passed' and previous['mapped_candidate'] == observed['previous_candidate']
    actor = o['assignments'][aid('RA', SID, EDITION)]
    details = load(contract('RA', SID, EDITION))
    assert actor['state'] == 'completed' and actor['native_id'] == details['native_id']
    release_ = load(revised['release'])
    correction = load(revised['packet'])
    result = load(observed['proof_receipt'])
    draft = revised['current_draft']
    claims = load(revised['claim_dispositions'])
    exact = deduplicate([registered, revised['packet'], revised['release'], revised['retained_admission'], revised['terminal'],
                         revised['claim_dispositions'], *claims['claim_shards'], claims['source_coverage'],
                         observed['proof_receipt'], result['source'], result['structural'], result['type_comparison'],
                         *result['runs'].values(), *[load(run)['observation'] for run in result['runs'].values()],
                         *references(revised['formal_exports'][LOCAL_MODULE]), *references(draft), review, previous['first_assessment']])
    sys.path.insert(0, str(ROOT / 'tools/physics'))
    from source_records import reference

    for item in exact:
        reference(item)
    work = details['work']
    packet = preserve(f'{details["release_directory"].removeprefix(rel(MANAGER) + "/")}/relativistic-mapped-recheck-v3-r{fixed}.json', {
        'kind': 'exact_Relativistic_selected_proof_body_mapped_recheck', 'task_before_binding': head, 'plan': plan,
        'assignment': actor['assignment_id'], 'slot': 'RA', 'native': actor['native_id'], 'baseline': details['baseline'],
        'round': o['subtasks'][SID]['round'], 'policy': details['policy'],
        'mapped_candidate_id': V3_CANDIDATE, 'mapped_candidate': registered,
        'previous_candidate': observed['previous_candidate'], 'previous_review': review, 'first_assessment': previous['first_assessment'],
        'proof_receipt': observed['proof_receipt'], 'retained_selected_draft': draft, 'exact_evidence': exact,
        'shared_source_obligations': correction['shared_source_obligations'], 'scope': work,
        'handoff': work + '/round1/mapped-recheck-v3/RELATIVISTIC-RA-R1-V3-REVIEW-HANDOFF.json',
        'handoff_fields': [*details['review_protocol']['handoff_fields'], 'packet', 'previous_first_assessment', 'shared_source_checks'],
        'terminal_fields': details['review_protocol']['terminal_fields'],
        'verification': ('Independently verify only the exact changed LocalMeasurements proof body, current admitted source, qualified compile/fresh replay/'
                         'full export, bounded structural evidence and equal types of the nine source declarations and surviving generated equation. '
                         'Check the seven removed internal tactic rows and the updated evidence fields for R02/R08. Rebind the '
                         'unchanged V2 manuscript and rendered pages, other claim rows, dependencies, redshift, original shared checks and G05T disposition by exact equality. Retain the separate unresolved '
                         'public proof/scientific correspondence duties. Check all original criteria and seal your own current assessment. No new runs.'),
    })
    assert release_['binding'] == revised['binding']
    context = deduplicate([*actor['context'], registered, review, previous['first_assessment'], packet])
    paths = list(dict.fromkeys([*actor['fit']['reads'], *[r['path'] for r in [*context, *exact]]]))
    fit = {**actor['fit'], 'reads': [p for p in paths if not any(p != q and p.startswith(q.rstrip('/') + '/') for q in paths)]}
    action = {'assignment': actor['assignment_id'], 'native': actor['native_id'], 'packet': packet, 'context': context,
              'role': actor['role'], 'fit': fit, 'stop_identity': load(previous['release'])['native_identity']}
    staged = preserve(f'relativistic-mapped-rechecks-prepared-r{fixed}.json', {
        'task': head, 'plan': plan, 'at': datetime.now(timezone.utc).isoformat(), 'actions': {'RA': action},
    })
    assert ref(TASK) == head and ref(PLAN) == plan
    print(json.dumps({'prepared': staged, 'native': action['native'], 'packet': packet, 'context': [r['sha256'] for r in context]}), flush=True)


def collect_review(fixed):
    from functools import partial

    collect_reviews(recheck=True, scope=SID, inspection_name=f'relativistic-mapped-recheck-stop-inspection-r{fixed}.json',
                    inspect_reviews=partial(inspect_reviews, recheck=True, scope=SID, fixed=fixed,
                                            paper_protocol=True, assignment_edition=EDITION, slots=('RA',)),
                    version=3, assignment_edition=EDITION)


def prepare_senior_return(fixed, recovered):
    task, head, plan = state(), ref(TASK), ref(PLAN)
    assert task['revision'] == fixed
    o = task['orchestration']
    actor, details = o['assignments'][SENIOR], load(contract('SEN', SID))
    assert actor['state'] == 'completed' and actor['native_id'] == details['native_id']
    observed = load(recovered)
    assert observed['plan'] == plan
    preliminary = artifact(task, PRELIMINARY_ARTIFACT)
    evidence = ref(MANAGER / f'relativistic-preliminary-senior-inspection-r{FIRST_SENIOR}.json')
    original = load(evidence)
    assert preliminary['sha256'] == original['handoff']['sha256']
    mapped, extra, exact, context, _ = stage_senior(task, SID)
    selected_id = V3_CANDIDATE if observed['selected'] else V2_CANDIDATE
    selected = mapped['current_candidates'][selected_id]
    proof_outcome = load(observed['proof_receipt'])
    proof_refs = [observed['proof_receipt'], proof_outcome['terminal'], *proof_outcome['runs'].values(),
                  *[proof_outcome[key] for key in ('structural', 'type_comparison') if proof_outcome[key] is not None]]
    if observed['prior_python_comparison_refusal'] is not None:
        proof_refs.append(observed['prior_python_comparison_refusal'])
    assert len(mapped['current_candidates']) == len(mapped['passing_reviews']) == 2
    if observed['selected']:
        assert 'G6-REVIEW-RELATIVISTIC-RA-R1-V3' in mapped['passing_reviews']
        assert 'G6-REVIEW-RELATIVISTIC-RB-R1-V2' in mapped['passing_reviews']
    packet = preserve(f'{details["release_directory"].removeprefix(rel(MANAGER) + "/")}/relativistic-senior-current-set-r{fixed}.json', {
        'kind': 'exact_Relativistic_senior_current_return', 'task_before_binding': head, 'plan': plan,
        'assignment': SENIOR, 'native_id': actor['native_id'], 'baseline': details['baseline'], 'round': o['subtasks'][SID]['round'],
        'original_contract': contract('SEN', SID), 'preliminary_selection': preliminary, 'proof_outcome': observed['proof_receipt'],
        'exact_proof_evidence': proof_refs,
        'selection_id': selected_id, 'selection': selected, 'previous_stop': evidence, **mapped,
        'scope': details['work'], 'handoff': details['work'] + f'/round1/RELATIVISTIC-SEN-R1-FINAL-SYNTHESIS-HANDOFF-r{fixed+1}.json',
        'checkpoint_fields': ['task', 'plan', 'binding', 'scope', 'retained_admission', 'before_start', 'before_shared_interface'],
        'checkpoint': details['work'] + f'/round1/checkpoints/relativistic-senior-admission-r{fixed+1}.json',
        'procedure': details['procedure'],
        'verification': ('Use the exact current candidate pair and mapped review pair. Preserve the earlier scientific selection and directly reopen the '
                         'exact observed selected-origin proof outcome. A successful V3 carries only the reviewed proof-body change. A bounded failure '
                         'retains the exact V2 selected source and prior evidence, with the new refusal in its precise remaining duty. Rebind the unchanged '
                         'six-page current draft, source correspondence, redshift boundary and separate public-unverified status. No new native runs.'),
    })
    context = deduplicate([*actor['context'], *context, preliminary, packet])
    paths = list(dict.fromkeys([*actor['fit']['reads'], *extra, *[x['path'] for x in [*exact, *context, evidence, *proof_refs]]]))
    fit = {**actor['fit'], 'reads': [p for p in paths if not any(p != q and p.startswith(q.rstrip('/') + '/') for q in paths)]}
    first_release = load(load(original['handoff'])['release'])
    stop_identity = load(first_release['actual_verified_ready'])['observed']
    action = {'assignment': SENIOR, 'native': actor['native_id'], 'packet': packet, 'context': context, 'role': actor['role'],
              'fit': fit, 'stop_identity': stop_identity}
    prepared = preserve(f'relativistic-mapped-senior-return-prepared-r{fixed}.json', {
        'task': head, 'plan': plan, 'at': datetime.now(timezone.utc).isoformat(), 'actions': {'SEN': action},
    })
    print(json.dumps({'prepared': prepared, 'native': action['native'], 'packet': packet,
                      'context': [x['sha256'] for x in context]}), flush=True)


def release_senior_return(bound_ref, ack, *, substantive):
    from geometry_admission import inspect_identity
    sys.path.insert(0, str(ROOT / 'tools/physics'))
    from source_records import admitted_scope, retained_scope

    task, head, plan = state(), ref(TASK), ref(PLAN)
    fixed = task['revision']
    bound = load(bound_ref)
    assert bound['task'] == head and bound['plan'] == plan
    action = load(bound['prepared'])['actions']['SEN']
    packet = load(action['packet'])
    o = task['orchestration']
    actor = o['assignments'][SENIOR]
    assert actor['state'] == 'active' and actor['fit'] == action['fit'] and actor['context'] == action['context']
    assert ack['native_id'] == action['native'] and ack['thread_id'] == bound['stops']['SEN']['thread']
    assert ack['turn_id'] != bound['stops']['SEN']['turn'] and ack['non_waking_handoff_visible']
    assert ack['packet_sha256'] == action['packet']['sha256'] and ack['context_sha256s'] == [r['sha256'] for r in action['context']]
    assert (ack['agents_sha256'], ack['role_sha256']) == (action['role']['agents_sha256'], action['role']['role_sha256'])
    identity = inspect_identity(ack)
    roster = latest_roster()
    assert {row['agent_name'] for row in roster['receipt']['result']['agents'] if row['agent_status'] == 'running'} == {'/root', ACTOR, action['native']}
    binding = {'task_path': head['path'], 'assignment': SENIOR, 'actor': action['native'],
               'execution': o['execution_id'], 'generation': o['generation']}
    scope = admitted_scope(binding)
    assert rel(scope) == packet['scope']
    details = load(contract('SEN', SID))
    observed = {'task': head, 'plan': plan, 'revision': fixed, 'binding': binding, 'scope': rel(scope), 'baseline': details['baseline'],
                'policy': details['policy'], 'common_packet': details['common_packet'], 'contract': contract('SEN', SID), 'packet': action['packet'],
                'actual_verified_ready': ref(MANAGER / f'{SENIOR}-verified-ready.json'), 'native_identity': identity,
                'current_candidates': packet['current_candidates'], 'passing_reviews': packet['passing_reviews']}
    base = details['release_directory'].removeprefix(rel(MANAGER) + '/')
    name = f'{base}/relativistic-senior-owner-admission-r{fixed}.json'
    if substantive:
        admission = ref(MANAGER / name)
        assert load(admission) == observed
        checkpoint_ref = ref(packet['checkpoint'])
        checkpoint = load(checkpoint_ref)
        assert all(checkpoint[k] == observed[k] for k in ('task', 'plan', 'binding', 'scope'))
        assert checkpoint['retained_admission']['sha256'] == head['sha256']
        assert retained_scope(binding, checkpoint['retained_admission']) == scope
        for phase in ('before_start', 'before_shared_interface'):
            value = materialize(checkpoint[phase])
            assert value['version'] == 1 and value['remaining'] == 0 and value['checkpoint']
        name = f'{base}/relativistic-senior-scientific-release-r{fixed}.json'
        observed.update(status='exact_current_substantive_Relativistic_senior_release', owner_admission=admission,
                        checkpoint=checkpoint_ref, handoff=packet['handoff'])
    result = preserve(name, observed)
    assert ref(TASK) == head and ref(PLAN) == plan
    print(json.dumps({'task': head, 'revision': fixed, 'release' if substantive else 'admission': result}), flush=True)


if __name__ == '__main__':
    operation, *args = sys.argv[1:]
    if operation == 'reconcile-preliminary':
        reconcile_preliminary()
    elif operation == 'prepare':
        prepare(int(args[0]))
    elif operation == 'bind':
        fixed = int(args[0])
        bind(fixed, scope=SID, version=3, prepared_name=preparation_name(fixed))
    elif operation == 'release':
        release(ref(args[0]), json.load(sys.stdin), scope_id=SID)
    elif operation == 'prepare-review':
        prepare_review(int(args[0]), ref(args[1]))
    elif operation == 'bind-review':
        bind(int(args[0]), phase='rechecks', scope=SID, version=3)
    elif operation == 'release-review':
        release(ref(args[0]), json.load(sys.stdin), phase='rechecks', scope_id=SID)
    elif operation == 'collect-review':
        collect_review(int(args[0]))
    elif operation == 'prepare-senior-return':
        prepare_senior_return(int(args[0]), ref(args[1]))
    elif operation == 'bind-senior-return':
        bind(int(args[0]), phase='senior-return', scope=SID, version=3)
    elif operation in ('admit-senior-return', 'release-senior-return'):
        release_senior_return(ref(args[0]), json.load(sys.stdin), substantive=operation.startswith('release'))
    else:
        assert operation == 'collect'
        collect(ref(args[0]))
