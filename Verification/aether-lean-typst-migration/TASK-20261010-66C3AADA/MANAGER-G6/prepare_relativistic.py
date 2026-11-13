"""Admit original TASK-019 through the existing Plan and Task owners."""

from copy import deepcopy
import json
import sys

from collect_geometry_reviews import references
from geometry_board import preserve
from inspect_relativistic_inputs import UNIT, inspect
from prepare_consistency import define
from prepare_geometry import PLAN, deduplicate, load, rel
from record_geometry_plan_closure import owner as plan_owner
from task_operations import ACTOR, ASSIGNMENT, MANAGER, ROOT, TASK, TASK_DIR, artifact, read, ref, state, task_state


SID = 'RELATIVISTIC'
PREPARED = 'relativistic-prepared.json'
PREREQUISITES = ('FOUNDATIONS', 'GEOMETRY', 'DYNAMICS', 'CORPUS-INVENTORY', 'NATIVE-PROOF-MEMORY', 'PDF-RUNNER-PIN-REFRESH')
PERSPECTIVES = {
    'A': 'Independently formalize and port local metric measurement, null propagation, observer clocks, and the complete original scientific source.',
    'B': 'Independently formalize and port redshift, cosmological and weak-field relations with the complete original claims and recovery boundaries.',
    'RA': 'Independently review the exact A candidate against the complete original formal, manuscript and ownership criteria.',
    'RB': 'Independently review the exact B candidate against the complete original formal, manuscript and ownership criteria.',
    'SEN': 'Synthesize both exact current reviewed proposals into one coherent complete source and formal disposition.',
    'IMPL': 'Install the exact accepted sources and verify their fresh qualified integrated research draft and correspondence.',
}
PROCEDURES = {
    'SEN': {
        'handoff_fields': ['status', 'task', 'plan', 'binding', 'release', 'retained_admission', 'current_candidates',
                           'passing_reviews', 'selected_candidate', 'selected_candidate_ref', 'selected_sources',
                           'claim_dispositions', 'formal_selection', 'material_dispositions', 'current_draft', 'dispositions',
                           'resolved_conflicts', 'board_checkpoints', 'terminal'],
        'status': 'coherent_proposal_complete_stopped',
        'formal_selection_fields': ['selected_candidate', 'selected_candidate_ref', 'originating_modules',
                                    'declaration_inventory', 'retained_individual_duties',
                                    'public_formal_acceptance', 'source_to_GR_recovery', 'export_dispositions'],
        'individual_duty_fields': ['id', 'claim', 'candidate_row', 'retained_argument', 'remaining'],
        'material_fields': ['task', 'plan', 'binding', 'board_material_dispositions', 'review_objections'],
        'disposition_fields': ['retained', 'omitted', 'differences', 'assumptions', 'interfaces', 'requirements', 'risks',
                               'verification', 'unresolved'],
        'difference_fields': ['complementary', 'terminology', 'scope', 'evidence', 'exclusive'],
        'terminal_fields': ['task', 'plan', 'binding', 'new_native_runs', 'current_matching'],
        'requirement': ('Select one exact coherent complete candidate with its source, manuscript, all rows and draft. Disposition all actual '
                        'material findings. Treat each precise retained proof, definition or model obligation as an original criterion result, '
                        'with its retained argument in formal_selection. Reserve unresolved for outstanding acceptance-critical commitments. '
                        'Do not generate or rerun native work. Inspect every current preview and preserve exact source and fit evidence.'),
    },
    'IMPL': {
        'handoff_fields': ['status', 'task', 'plan', 'binding', 'release', 'retained_task', 'acceptance', 'synthesis',
                           'installed_sources', 'source_install_result', 'protected_files_reopened', 'claim_dispositions',
                           'formal_selection', 'current_draft', 'source_correspondence', 'board_checkpoints', 'terminal'],
        'status': 'source_and_qualified_draft_complete_stopped',
        'install_fields': ['binding', 'task', 'plan', 'intent', 'installed_sources', 'protected_files_reopened'],
        'intent_fields': ['binding', 'task', 'plan', 'acceptance', 'destinations', 'protected_files'],
        'destination_fields': ['destination', 'preimage', 'accepted_source', 'exclusive_staged_file'],
        'correspondence_fields': ['canonical_source', 'accepted_claim_dispositions', 'accepted_formal_selection', 'counts',
                                  'source_to_GR_recovery', 'public_formal_acceptance', 'original_equation_labels',
                                  'citation_keys', 'retained_individual_duties', 'dependency_reuse', 'source_view_group_ids',
                                  'rebound_claims', 'rebound_native_spans', 'declaration_inventory',
                                  'rebound_formal_declarations', 'originating_qualified_module_pairs',
                                  'accepted_source_coverage_aggregate'],
        'terminal_fields': ['task', 'plan', 'binding', 'new_lean_runs', 'all_native_runs_reaped', 'current_matching', 'native_runs'],
        'draft_fields': ['record', 'manifest', 'composition', 'source', 'pdf', 'state', 'label_inventory', 'label_count',
                         'page_count', 'all_page_observation'],
        'page_observation_fields': ['record', 'inspected_previews', 'pages_inspected', 'unresolved_visual_findings'],
        'rebound_claim_fields': ['accepted_claim_row', 'original_occurrences', 'owner_unit', 'current_native_locators'],
        'rebound_declaration_fields': ['module', 'public_formal_acceptance', 'installed_source_span'],
        'originating_pair_fields': ['originating_source', 'installed_source', 'compile', 'replay', 'imports', 'observations',
                                    'public_formal_acceptance'],
        'concrete_source_counts': {'original_occurrences': 79, 'current_locators': 88, 'original_source_lines': 238,
                                   'source_line_runs': 42, 'source_requirements': 24, 'source_views': 22},
        'requirement': ('Apply only the three accepted exact absent-preimage source files using no-clobber installation. Keep both Lean '
                        'compile/replay pairs by exact installed byte equality. Generate one fresh qualified research draft from the installed '
                        'entrypoint and inspect every current page. Bind all exact locator, label, claim, source coverage and formal dispositions. '
                        'Preserve protected files and keep original family review and cutover gates.'),
    },
}


def mapped_review_protocol(task, solver, candidate_ref, release):
    candidate = load(candidate_ref)
    claims = load(candidate['claim_dispositions'])
    draft = candidate['current_draft']
    document, = load(draft['record'])['documents']
    detail = load(document['detail'])
    coverage = claims['source_coverage']
    recovery = load(release['packet'])
    prior_admission = load(recovery['prior_partial'])['retained_admission']
    evidence = [candidate_ref, candidate['claim_dispositions'], *claims['claim_shards'], coverage,
                *references(draft), document['detail'], *document['page_previews'],
                *(detail[key] for key in ('compile_run', 'query_run', 'pdf_run')),
                candidate['retained_admission'], prior_admission, candidate['terminal']]
    for row in candidate['formal_module_pairs'].values():
        for phase in ('compile', 'replay'):
            execution = load(row[phase])
            evidence.extend((row[phase], execution['observation'], execution['owner']['admission']))
    for export in candidate['formal_exports'].values():
        evidence.extend(export[key] for key in ('execution', 'observation', 'inspection', 'result') if key in export)
    export_bounds = ref(MANAGER / f'relativistic-{solver["slot"]}-manager-export-bound-evidence.json')
    assert load(export_bounds)['candidate'] == candidate_ref
    if task['orchestration']['subtasks'][SID]['round'] == 2:
        packet = load(solver['context'][-1])
        assert packet['kind'] == 'unchanged_Relativistic_Recovery_candidate_revalidation' and packet['candidate'] == candidate_ref
        revalidated = ref(packet['handoff'])
        receipt = load(revalidated)
        assert receipt['candidate'] == candidate_ref and receipt['packet'] == solver['context'][-1]
        evidence.extend((solver['context'][-1], revalidated, receipt['retained_admission']))
        if set(receipt['terminal']) == {'path', 'sha256'}:
            evidence.append(receipt['terminal'])
    exact = deduplicate(evidence)
    outside = [item for item in exact if item != candidate_ref and not any(
        item['path'] == path or item['path'].startswith(path + '/') for path in solver['fit']['reads'])]
    assert not outside, outside
    return {
        'exact_evidence': [*exact, export_bounds],
        'observed_export_bounds': export_bounds,
        'review_protocol': {
            'fixed_head': 'Use exact Task/Plan and mapped candidate from the substantive release, with the retained current admission from the reviewer checkpoint.',
            'first_assessment_fields': ['task', 'mapped_candidate', 'outcome', 'criteria_findings'],
            'handoff_fields': ['task', 'plan', 'binding', 'release', 'retained_admission', 'mapped_candidate',
                               'mapped_candidate_id', 'outcome', 'criteria_findings', 'first_assessment',
                               'board_checkpoints', 'terminal'],
            'criteria_findings': {'count': len(task['orchestration']['subtasks'][SID]['baseline']['criteria']),
                                  'row_fields': ['criterion', 'outcome', 'finding', 'evidence'],
                                  'mandatory_corrections': 'For a rejection, provide required_corrections with scope, exact original anchors, current source spans, and a concrete acceptance check for each.'},
            'outcomes': ['passed', 'rejected'],
            'terminal_fields': ['task', 'plan', 'binding', 'new_native_runs', 'current_matching'],
            'record_shape': 'first_assessment, terminal and four board_checkpoints are references with path and sha256 to separate immutable JSON records. Seal first_assessment before any final handoff.',
            'checkpoint_fields': ['before_start', 'before_shared_interface', 'before_candidate_revision', 'before_final_handoff'],
            'scientific_checks': [
                'R02: verify the positive locally measured null speed and keep it distinct from a coordinate speed.',
                'R07: check orientation of comoving endpoints, the exact null travel or frequency derivation, and the assumption scope of any scale-factor ratio.',
                'R08: preserve the positive proper-time branch and the adopted local observer split.',
                'Verify exact G05T limits, 51 claims, 44 reuse edges, 22 views, 27 equation anchors and five citation keys against the frozen paper.',
                'Compare scientific equations, limiting relations and relevant previews against the exact original. Keep successful compile/replay, structurally bounded export, current public formal acceptance and source-to-GR claims distinct.',
                'Assess whether the observed LocalMeasurements serialization row can be made smaller by a source-local proof-body refactor that preserves the exact public statement, trust and paper correspondence. Identify a concrete candidate edit or the exact remaining obligation. Preserve the existing bounds and conduct this review without new native runs.',
            ],
        },
    }


def start_plan():
    task = state()
    head, plan_ref = ref(TASK), ref(PLAN)
    prior = load(ref(MANAGER / 'consistency-managed-plan-closure-r495.json'))
    assert prior['task'] == head and prior['task_revision'] == task['revision'] and prior['plan'] == plan_ref
    assert prior['plan_revision'] == 495 and prior['units_complete'] == 18
    current, _ = plan_owner('update-task', UNIT, receipt_label='relativistic', payload={
        'patch': {'status': 'in_progress'}, 'confirmed': True,
        'authority_basis': ('The user explicitly resumed the full original migration. The confirmed generation 6 manager '
                            'starts the original dependency-ready Relativistic Recovery unit after verified Consistency completion.'),
        'summary': 'Start original TASK-019 Relativistic Recovery with its verified Foundations, Geometry and Dynamics prerequisites.',
    })
    assert current['plan']['canonical_committed'] and current['plan']['revision'] == 496
    plan = load(ref(PLAN))
    units = {item['task_id']: item for item in plan['tasks']}
    assert plan['status'] == units[UNIT]['status'] == 'in_progress'
    assert len(units) == 34 and len(plan['requirements']) == 33 and ref(TASK) == head
    print(json.dumps({'task': head, 'plan': ref(PLAN), 'unit': UNIT, 'units_complete': 18}), flush=True)


def prepare():
    task = state()
    o = task['orchestration']
    head, plan_ref = ref(TASK), ref(PLAN)
    plan = load(plan_ref)
    units = {item['task_id']: item for item in plan['tasks']}
    unit = units[UNIT]
    assert (task['status'], o['stage'], plan['status'], unit['status']) == ('open', 'active', 'in_progress', 'in_progress')
    assert SID not in o['subtasks'] and not task_state.orch.unresolved(o, manager=False)
    assert len(units) == 34 and len(plan['requirements']) == 33 and units['TASK-018']['status'] == 'completed'
    frozen_ref = inspect(persist=True)
    frozen = load(frozen_ref)
    assert frozen['task'] == head and frozen['plan'] == plan_ref
    paper = load(frozen['packet'])

    @task_state.orch.versioned
    def verified(value):
        with task_state.orch.using_retained_verifications(task_state.retained_task_verifications(value, TASK_DIR)):
            return {sid: task_state.orch.verified_current(o, sid, value, ROOT, TASK_DIR) for sid in PREREQUISITES}

    prior = verified(task)
    artifacts = {sid: [artifact(task, aid) for aid in o['results'][result['result_id']]['artifact_ids']]
                 for sid, result in prior.items()}
    foundation = load(artifacts['FOUNDATIONS'][0])
    dynamics_ref, = [ref_ for ref_ in prior['DYNAMICS']['inspection'] if 'dynamics-final-manager-verification-' in ref_['path']]
    geometry_ref, = [ref_ for ref_ in prior['GEOMETRY']['inspection'] if 'geometry-final-manager-verification-' in ref_['path']]
    dynamics, geometry = load(dynamics_ref), load(geometry_ref)
    assert dynamics['all_owned_processes_stopped'] and geometry['all_owned_processes_stopped']
    assert not dynamics['material_threads'] and not geometry['material_threads']
    dynamics_delivery = load(dynamics['exact_delivery_inspection'])
    geometry_delivery = load(geometry['exact_delivery_inspection'])
    proof, pdf = load(artifacts['NATIVE-PROOF-MEMORY'][0]), load(artifacts['PDF-RUNNER-PIN-REFRESH'][0])
    assert proof['profile'] == pdf['native_profile']
    assert (proof['limits']['total_seconds'], proof['limits']['observed_rss_bytes']) == (300, 8 << 30)
    assert (pdf['delivery_limits']['total_milliseconds'], pdf['delivery_limits']['memory_bytes']) == (300_000, 4 << 30)
    native = {'proof_profile': proof['profile'], 'proof_boundary': proof['boundary'], 'import_qualification': proof['import_qualification'],
              'proof_limits': proof['limits'], 'delivery_profile': pdf['combined_runtime'], 'pdf_profile': pdf['profile'],
              'pdf_qualification': pdf['qualification'], 'pdf_profile_shards': pdf['profile_shards'],
              'delivery_limits': pdf['delivery_limits']}
    governance = ['SOUL.md', 'AGENTS.md', 'ROLE.md', 'SPECS.md', 'README.md', 'project.json', 'document-ownership.json',
                  'Policies/physics-research.md', 'Policies/physics-publication.md', '.agents/skills/communication/SKILL.md',
                  '.agents/skills/communication-physics-writing/SKILL.md',
                  '.agents/skills/communication-physics-writing/references/lean-typst-publication.md',
                  '.agents/skills/collaborate/SKILL.md']
    prior_baseline = o['subtasks']['CONSISTENCY']['baseline']
    consistency = load(ref(MANAGER / 'consistency-managed-plan-closure-r495.json'))
    current_consistency = load(consistency['verification'])
    current_consistency_delivery = load(current_consistency['exact_delivery_inspection'])
    protected = list(dict.fromkeys([*prior_baseline['protected'], *current_consistency_delivery['installed_sources']]))
    protected_files = [ref(path) for path in protected if (ROOT / path).is_file()]
    existing_homes = [ref(edge['home']) for edge in paper['dependency_reuse'] if (ROOT / edge['home']).is_file()]
    exact = deduplicate([
        frozen_ref, *frozen['exact_source_evidence'], *[leaf for group in artifacts.values() for leaf in group],
        foundation['current_manuscript'], foundation['correspondence_index'], *foundation['current_proof_records'].values(),
        dynamics_ref, geometry_ref, dynamics['exact_delivery_inspection'], geometry['exact_delivery_inspection'],
        dynamics['formal_dispositions'], dynamics_delivery['claim_dispositions'],
        geometry['formal_dispositions'], geometry_delivery['claim_dispositions'], *protected_files, *existing_homes,
        *[native[key] for key in ('proof_profile', 'proof_boundary', 'import_qualification', 'delivery_profile', 'pdf_profile', 'pdf_qualification')],
        *native['pdf_profile_shards'], *[ref(path) for path in governance],
    ])
    for item in exact:
        read(item)
    immutable = {key: value for key, value in unit.items()
                 if key not in ('status', 'evidence', 'completed_at', 'blocker_reason', 'pause_reason', 'skip_reason', 'skip_authority')}
    common = preserve(f'relativistic-common-inputs-r{task["revision"]}.json', {
        'kind': 'frozen_original_Relativistic_Recovery_common_inputs', 'plan_boundary': plan_ref, 'original_unit': immutable,
        'requirements': [row for row in plan['requirements'] if row['requirement_id'] in unit['requirement_ids']],
        'paper_packet': frozen['packet'], 'accepted_corpus_inventory': frozen['inventory'], 'counts': frozen['counts'],
        'current_prerequisites': {sid: {'result_id': row['result_id'], 'artifacts': artifacts[sid], 'baseline': row['baseline']}
                                  for sid, row in prior.items()},
        'source_and_formal_evidence': exact, 'native': native, 'proposed_exclusive_writes': frozen['proposed_exclusive_writes'],
        'scientific_boundaries': frozen['scientific_boundaries'], 'retained_G05T_disposition': frozen['retained_G05T_disposition'],
        'scientific_duties': [
            'Cover all 51 original claims, 22 source views and 44 explicit reuse relationships. Preserve every individual duty and its original argument.',
            'Use the adopted metric assumptions for measured null speed and massive clocks in a local inertial frame. Keep local measured and coordinate quantities distinct.',
            'For cosmological redshift preserve the comoving endpoints and exact null-integral or frequency-transport argument. A supplied scale-factor ratio alone cannot discharge the derivation.',
            'Preserve the distinct weak-field, static redshift, FLRW, dark-energy, observer and rest-space scopes without inventing a source law. Carry the exact existing G05T public-acceptance disposition.',
            'Attempt well-specified new mathematical duties under the installed formal owner. Document every unresolved proof, model or library duty separately. Keep native proof acceptance, exact scientific correspondence and source-to-GR recovery distinct.',
            'Port the complete original manuscript, citation and native draft scopes. Keep the later all-page family review and canonical cutover in the original TASK-030 and TASK-031.',
        ],
    })
    sys.path.insert(0, str(ROOT / '.agents/skills/memory/scripts'))
    import memory_packet
    captured = memory_packet.build_packet(ROOT, task_path=rel(TASK), execution_id=o['execution_id'], generation=o['generation'],
                                          actor=ACTOR, record_ids=[], max_records=0, subtask_id=SID)
    memory = memory_packet.freeze_packet(ROOT, captured, rel(MANAGER / f'relativistic-memory-r{task["revision"]}.json'), actor=ACTOR)
    slots = deepcopy(prior_baseline['slots'])
    implementation = MANAGER.parent / 'work/G6-RELATIVISTIC-IMPL'
    participants = {ASSIGNMENT: {'namespace': rel(MANAGER / 'boards/RELATIVISTIC/collaboration'), 'subtask_id': None}}
    for row in slots:
        slot = row['slot']
        row['perspective'] = PERSPECTIVES[slot]
        participant = f'G6-RELATIVISTIC-{slot}'
        work = implementation if slot == 'IMPL' else TASK_DIR / 'artifacts/orchestration/work' / participant
        participants[participant] = {'namespace': rel(work / 'collaboration'), 'subtask_id': SID}
    previous_policy = load(artifact(task, 'G6-POLICY-CONSISTENCY'))
    policy = preserve(f'relativistic-collaboration-policy-r{task["revision"]}.json', {
        **previous_policy, 'participants': participants,
        'subtasks': {SID: {**previous_policy['subtasks']['CONSISTENCY'], 'audience': list(participants)}},
    })
    baseline = {
        **prior_baseline, 'objective': unit['action'], 'requirements': unit['requirement_ids'], 'criteria': unit['acceptance_criteria'],
        'rationale': 'Independent local-metric and cosmological derivations and exact native review cover the complete Relativistic Recovery result.',
        'dependencies': ['FOUNDATIONS', 'GEOMETRY', 'DYNAMICS'], 'inputs': [policy, common, memory],
        'reads': list(dict.fromkeys([*governance, 'Roles', '.agents/skills', 'docs', 'tools/physics', 'tools/runtime', '.venv',
                                     'Research/Problems', 'control_records/physics', '.sys4ai/physics', 'aether-flow-ontology/lean',
                                     *[item['path'] for item in exact]])),
        'writes': [*frozen['proposed_exclusive_writes'], rel(implementation)], 'protected': protected,
        'authority': 'Original TASK-019 of the active approved migration with the three original verified scientific prerequisites.',
        'deliverable': 'Complete Relativistic Recovery claim correspondence and formal dispositions, editable Typst and qualified research draft.',
        'slots': slots,
    }
    task_state.orch.baseline(baseline, ROOT)
    assert ref(TASK) == head and ref(PLAN) == plan_ref
    result = preserve(PREPARED, {'task': head, 'plan': plan_ref, 'policy': policy, 'memory': memory,
                                 'common': common, 'baseline_template': baseline, 'exact_read_count': len(exact)})
    print(json.dumps(result), flush=True)


if __name__ == '__main__':
    mode, *args = sys.argv[1:]
    if mode == 'start-plan':
        start_plan()
    elif mode == 'prepare':
        prepare()
    elif mode == 'define':
        define(scope=SID, prepared_name=PREPARED)
    elif mode.endswith(('-senior', '-implementer')):
        import dynamics_integration_admission as integration

        phase, function = mode.split('-')
        slot = 'SEN' if function == 'senior' else 'IMPL'
        if phase == 'reserve':
            integration.reserve(slot, scope=SID, procedure=PROCEDURES[slot])
        else:
            assert phase in ('admit', 'release')
            integration.admission(slot, release=phase == 'release', scope_id=SID, unit_id=UNIT)
    else:
        import dynamics_solver_admission as solver
        from relativistic_review_isolation import EDITION

        if mode in ('reserve', 'reserve-review'):
            reviews = mode.endswith('-review')
            solver.reserve(reviews=reviews, scope=SID, review_protocol=mapped_review_protocol, edition=EDITION if reviews else None)
        elif mode == 'spawn':
            solver.observe_spawn(args[0], scope=SID, edition=EDITION if args[0] in ('RA', 'RB') else None)
        elif mode == 'ready':
            solver.observe_ready(args[0], json.load(sys.stdin), scope=SID, edition=EDITION if args[0] in ('RA', 'RB') else None)
        else:
            assert mode in ('admit', 'release', 'admit-review', 'release-review')
            reviews = mode.endswith('-review')
            solver.admission(release=mode.startswith('release'), reviews=reviews, scope_id=SID, unit_id=UNIT,
                             edition=EDITION if reviews else None)
