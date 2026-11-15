"""Bind the remaining original manuscripts to their exact verified owners."""

from copy import deepcopy
from functools import partial
import hashlib
import json
from pathlib import Path
import re
import sys

from collect_geometry_reviews import references
from collect_consistency_candidates import inspect as inspect_pair
from collect_dynamics_candidates import collect
import dynamics_solver_admission as solver
from geometry_board import preserve
from inspect_geometry_delivery_closure import pointed
from inspect_relativistic_inputs import inspect
from paper_evidence import SOURCE_FIELDS, bounded_record, procedure as shard_procedure, shard_refs, source_coverage
from prepare_consistency import define
from prepare_exact_closure_note import SOLVER_PROCEDURE, mapped_review_protocol
from prepare_geometry import PLAN, deduplicate, load, rel
from record_geometry_plan_closure import owner as plan_owner
from task_operations import ACTOR, ASSIGNMENT, MANAGER, ROOT, TASK, TASK_DIR, artifact, read, ref, state, task_state


PAPERS = {
    'TASK-021': ('SEQUENCE-OVERVIEW', 'exact_closure_sequence_overview', 'O', (60, 1, 0, 58, 60, 11, 2)),
    'TASK-022': ('FLAGSHIP-ARTICLE', 'exact_closure_flagship_article', 'S', (58, 2, 0, 54, 58, 20, 3)),
    'TASK-023': ('COMPREHENSIVE-MANUSCRIPT', 'ontology', 'X', (133, 3, 0, 129, 133, 173, 1)),
}
PAPER_OWNERS = {'TASK-015': 'FOUNDATIONS', 'TASK-016': 'GEOMETRY', 'TASK-017': 'DYNAMICS',
                'TASK-018': 'CONSISTENCY', 'TASK-019': 'RELATIVISTIC', 'TASK-020': 'CLOSURE-NOTE',
                **{unit: spec[0] for unit, spec in PAPERS.items()}}
PERSPECTIVES = {
    'TASK-021': ('Trace each article contribution to the exact current owner, limits and feasible verification stages.',
                 'Reconstruct the complete original overview and verify the shared family map and conditional scientific links.'),
    'TASK-022': ('Trace the conceptual synthesis and literature comparisons to the exact sources and their proper scope.',
                 'Reconstruct the complete article and verify the original AI evaluation protocol and the limits of each result.'),
    'TASK-023': ('Independently reconstruct every chapter and cross-reference, auditing argument continuity and bibliography.',
                 'Independently reconstruct the full text and verify all methodological distinctions, mathematical domains and repeated claims.'),
}
FLAGSHIP_FIDELITY = (
    'Match the sourced effective action and stress formulas, with the matter arguments at baseline, one cosmological term, '
    'and the separate compact-support and finite-boundary conditions.',
    'Keep the fixed-position static support normalization, specified congruences in the rotation comparison, and the linear weak '
    'vacuum TT observer and local small-separation domains. Retain the matter assumptions of light and clock propagation.',
    'Use the fitted historical bibliography and current native bibliography for the modest related-work comparisons. '
    'Keep Deser’s original 1970 article, DOI and visible 2004 reprint qualifier. Preserve the three distinct cosmology references '
    'and the analogue-gravity review version without treating citation as independent support for source recovery.',
    'Keep the proposed evaluation protocol, unmeasured outcomes and source-exposure controls explicit. Preserve the hypothetical '
    'flat-only example and the stated justified finite exhaustive decision exception as scoped logical distinctions.',
)
COMPREHENSIVE_FIDELITY = (
    'Use the installed standalone editions as exact sources for shared terminology and proof status. Keep the fixed original chapter '
    'argument sequences and all 130 original equation anchors and 16 citation keys. Preserve duplicate occurrences as exact distinct '
    'locations rather than treating one occurrence as evidence for the rest.',
    'At every applicable rendering check metric signature, action units, baseline matter arguments and field-equation signs, the '
    'differential and perturbative indices, the weight of active gauge symmetrization, the ranges of validity of weak-field estimates, '
    'and the distinction between weak-amplitude and local-geodesic-deviation approximations.',
    'Keep D29 public state-equivalence transport at common data and probe separate from the general two-map range argument, two '
    'statement-only declarations and the physical-model correspondence duty. Keep G05 statement-only, present the two checked '
    'projector theorems exactly, and preserve the open Lorentzian tensor correspondence.',
    'Keep the original research outcome examples and their logical scopes, contextual owner links and unresolved source reconstruction. '
    'Preserve the revised preprint version and year for Gourgoulhon, the distinct Deser original year and reprint, and analogue review version.',
)


def frozen_inputs(unit, *, persist=False):
    _, slug, prefix, counts = PAPERS[unit]
    return inspect(persist=persist, unit_id=unit, slug=slug, view_prefix=prefix, expected_counts=counts)


def original_coverage(paper, inventory, line_coverage):
    original = read(paper['source']).decode('utf-8')
    labels = re.findall(r'\\label\{([^}]+)\}', original)
    citations = {key.strip() for group in re.findall(r'\\(?:textcite|parencite|autocite)\{([^}]+)\}', original)
                 for key in group.split(',')}
    views = set(paper['source_view_ids'])
    requirements = {}
    for leaf in inventory['source_requirements']:
        for index, row in enumerate(load(leaf)['source_requirements']):
            if row['source_group'] in views and any(span['source'] == paper['source'] for span in row['source_spans']):
                identifier = row['requirement_id']
                assert identifier not in requirements
                requirements[identifier] = {'leaf': leaf, 'json_pointer': f'/source_requirements/{index}'}
    claim_rows = {claim: pointed(item) for claim, item in paper['claim_leaf_bindings'].items()}
    occurrences = {claim: [loc for loc in row['occurrences'] if loc['source'] == paper['source']]
                   for claim, row in claim_rows.items()}
    assert line_coverage['source_line_count'] == len(original.splitlines())
    counts = {'original_source_lines': line_coverage['source_line_count'], 'source_line_runs': len(line_coverage['line_runs']),
              'original_occurrences': sum(map(len, occurrences.values())), 'source_requirements': len(requirements),
              'source_views': len(views), 'equation_anchors': len(labels), 'citation_keys': len(citations)}
    return {'counts': counts, 'requirements': requirements, 'equation_labels': labels, 'citation_keys': sorted(citations),
            'contextual_claims': sorted(claim for claim, rows in occurrences.items() if not rows)}


def current_owners(task, units):
    orchestration = task['orchestration']

    @task_state.orch.versioned
    def reopen(value):
        with task_state.orch.using_retained_verifications(task_state.retained_task_verifications(value, TASK_DIR)):
            return {scope: task_state.orch.verified_current(orchestration, scope, value, ROOT, TASK_DIR)
                    for scope in (*[PAPER_OWNERS[unit] for unit in units], 'PROJECTOR')}

    verified = reopen(task)
    owners = {}
    for unit in units:
        scope = PAPER_OWNERS[unit]
        result = verified[scope]
        check, = [item for item in result['inspection'] if f'/{scope.lower()}-final-manager-verification-' in item['path']]
        final = load(check)
        assert final['all_owned_processes_stopped'] and not final['material_threads']
        if unit == 'TASK-015':
            formal = artifact(task, 'G6-FOUNDATIONS-IMPL-R6-FINAL-DRAFT')
            evidence = load(formal)
            claims = evidence['correspondence_index']
            index = {row['claim_id']: {'leaf': leaf, 'json_pointer': f'/claims/{number}'}
                     for leaf in load(claims)['shards'] for number, row in enumerate(load(leaf)['claims'])}
            sources = {'current_public_records': evidence['current_proof_records']}
        elif unit == 'TASK-016':
            formal = final['formal_dispositions']
            delivery = load(final['exact_delivery_inspection'])
            claims = delivery['claim_dispositions']
            index = {row['claim_id']: {'leaf': leaf, 'json_pointer': f'/rows/{number}'}
                     for leaf in load(claims)['claim_shards'] for number, row in enumerate(load(leaf)['rows'])}
            sources = {'G05T_individual_public_boundary': final['public_inspection']}
        else:
            formal, claims = final['formal_dispositions'], final['claim_dispositions']
            index = load(claims)['claim_index']
            sources = {}
        owners[unit] = ({'result_id': result['result_id'], 'baseline': result['baseline'], 'verification': check,
                         'claim_aggregate': claims, 'formal_aggregate': formal, **sources}, index)
    pilot = artifact(task, 'G5-PROJECTOR-IMPL-R9-RESULT')
    final = load(load(pilot)['final_positive'])['result']
    assert final['status'] == 'current'
    owners['retained-pilot-read-only'] = ({'verification': verified['PROJECTOR']['inspection'][0], 'result': pilot,
                                          'formal_record': final['record']}, {})
    return owners


def fitted_owners(unit, paper, owners):
    index = {}
    for claim in paper['claims']:
        binding = paper['claim_leaf_bindings'][claim]
        frozen = pointed(binding)
        owner = frozen['responsible_later_unit']
        row = {'owner_unit': owner, 'frozen_claim': binding, 'original_status': frozen['disposition'],
               'home': frozen['proposed_home']}
        if owner == 'retained-pilot-read-only':
            assert claim in {'G05', 'G06', 'G07'} and frozen['evidence']
            row['exact_frozen_evidence'] = frozen['evidence']
        elif owner in owners:
            location = owners[owner][1][claim]
            evidence = pointed(location)
            assert (evidence.get('claim') or evidence.get('claim_id')) == claim
            row['owner_row'] = location
            if owner in ('TASK-021', 'TASK-022'):
                assert frozen['obligation'] is None and frozen['disposition'] == 'interpretive_or_methodological'
                installed = ref(frozen['proposed_home'])
                verified = load(owners[owner][0]['verification'])
                assert load(verified['exact_delivery_inspection'])['installed_sources'][installed['path']] == installed
                row['installed_home'] = installed
        else:
            assert frozen['obligation'] is None and frozen['disposition'] == 'interpretive_or_methodological'
            assert owner in PAPERS and owner >= unit
            if owner == unit:
                assert claim in paper['home_owner_claims'] and row['home'] in paper['proposed_exclusive_writes']
            row['frozen_source_requirements'] = [{'leaf': item['leaf'], 'json_pointer': item['json_pointer']}
                                                  for item in frozen['source_requirement_refs']]
        index[claim] = row
    sources = {name: owners[name][0] for name in sorted({row['owner_unit'] for row in index.values()} & owners.keys())}
    exact = deduplicate([*references(sources), *references(index)])
    for item in exact:
        read(item)
    return {'owners': sources, 'claim_index': index, 'exact_references': exact,
            'counts': {'claims': len(index), 'reuse_edges': len(paper['dependency_reuse']), 'exact_operating_refs': len(exact)},
            'read_boundary': ('Use the frozen and current owner entries in this index. Other nested prior run/Task paths remain historical citations. '
                              'Retain each exact proof, conditional, interpretive and individually open scope. The current native homes own no Lean duties.')}


def start(unit):
    task, head, plan_ref = state(), ref(TASK), ref(PLAN)
    plan = load(plan_ref)
    units = {row['task_id']: row for row in plan['tasks']}
    original = units[unit]
    assert plan['status'] == 'in_progress' and original['status'] == 'planned'
    assert all(units[dependency]['status'] == 'completed' for dependency in original['dependencies'])
    assert not task_state.orch.unresolved(task['orchestration'], manager=False)
    assert len(plan['requirements']) == 33 and len(units) == 34
    result, _ = plan_owner('update-task', unit, receipt_label=PAPER_OWNERS[unit].lower(), payload={
        'patch': {'status': 'in_progress'}, 'confirmed': True,
        'authority_basis': 'The user resumed the complete original migration. The confirmed generation 6 manager opens the next dependency-ready unit.',
        'summary': f'Start original {unit} after verification of its manuscript predecessors.',
    })
    assert result['plan']['canonical_committed'] and result['plan']['revision'] == plan['revision'] + 1
    assert ref(TASK) == head


def prepare(unit):
    task, head, plan_ref = state(), ref(TASK), ref(PLAN)
    orchestration = task['orchestration']
    plan = load(plan_ref)
    original = next(row for row in plan['tasks'] if row['task_id'] == unit)
    scope = PAPER_OWNERS[unit]
    name = scope.lower()
    assert original['status'] == plan['status'] == 'in_progress' and scope not in orchestration['subtasks']
    assert not task_state.orch.unresolved(orchestration, manager=False)
    frozen_ref = frozen_inputs(unit, persist=True)
    frozen = load(frozen_ref)
    paper, inventory = load(frozen['packet']), load(frozen['inventory'])
    coverage = original_coverage(paper, inventory, load(frozen['line_coverage']))
    owners = current_owners(task, original['dependencies'])
    support = fitted_owners(unit, paper, owners)
    earlier = original['dependencies'][-1]
    predecessor_scope = PAPER_OWNERS[earlier]
    predecessor = orchestration['subtasks'][predecessor_scope]['baseline']
    previous_policy, previous_common, _ = [load(item) for item in predecessor['inputs']]
    protected = [*predecessor['protected'], paper['source']['path'], paper['historical_original_pdf']['path'], paper['canonical_pdf']]
    previous = load(owners[earlier][0]['verification'])
    protected.extend(load(previous['exact_delivery_inspection'])['installed_sources'])
    protected = list(dict.fromkeys(protected))
    exact = deduplicate([frozen_ref, *frozen['exact_source_evidence'], *previous_common['source_and_formal_evidence'],
                         *support['exact_references'], *[ref(path) for path in protected if (ROOT / path).is_file()],
                         *[ref(row['home']) for row in paper['dependency_reuse'] if (ROOT / row['home']).is_file()]])
    for item in exact:
        read(item)
    mutable = {'status', 'evidence', 'completed_at', 'blocker_reason', 'pause_reason', 'skip_reason', 'skip_authority'}
    common = preserve(f'{name}-common-inputs-r{task["revision"]}.json', {
        'kind': 'frozen_original_manuscript_common_inputs', 'plan_boundary': plan_ref,
        'original_unit': {key: value for key, value in original.items() if key not in mutable},
        'requirements': [row for row in plan['requirements'] if row['requirement_id'] in original['requirement_ids']],
        'paper_packet': frozen['packet'], 'accepted_corpus_inventory': frozen['inventory'], 'counts': frozen['counts'],
        'current_prerequisites': {key: data[0] for key, data in owners.items()},
        'source_and_formal_evidence': exact, 'native': previous_common['native'],
        'proposed_exclusive_writes': frozen['proposed_exclusive_writes'], 'retained_G05T_disposition': frozen['retained_G05T_disposition'],
        'frozen_line_coverage': frozen['line_coverage'], 'original_coverage': coverage,
        'scientific_duties': [original['action'], *original['acceptance_criteria'],
                              'No new Lean work is assigned. Preserve the actual current results and their source or unresolved boundaries.',
                              'One exact Typst home per frozen interpretive claim. Preserve originals and the subsequent family review and cutover.'],
    })
    sys.path.insert(0, str(ROOT / '.agents/skills/memory/scripts'))
    import memory_packet

    memory = memory_packet.build_packet(ROOT, task_path=rel(TASK), execution_id=orchestration['execution_id'],
                                        generation=orchestration['generation'], actor=ACTOR, record_ids=[], max_records=0, subtask_id=scope)
    memory_ref = memory_packet.freeze_packet(ROOT, memory, rel(MANAGER / f'{name}-memory-r{task["revision"]}.json'), actor=ACTOR)
    implementation = MANAGER.parent / f'work/G6-{scope}-IMPL'
    slots = deepcopy(predecessor['slots'])
    participants = {ASSIGNMENT: {'namespace': rel(MANAGER / 'boards' / scope / 'collaboration'), 'subtask_id': None}}
    for slot in slots:
        key = slot['slot']
        if key in ('A', 'B'):
            slot['perspective'] = PERSPECTIVES[unit]['AB'.index(key)]
        else:
            slot['perspective'] = {
                'RA': 'Independently check only mapped A against all exact original source and owner scopes.',
                'RB': 'Independently check only mapped B against all exact original source and owner scopes.',
                'SEN': 'Select one coherent complete exact manuscript from the two current mapped candidates and reviews.',
                'IMPL': 'Install only the exact accepted sources and verify the fresh qualified installed-source draft.',
            }[key]
        assignment = f'G6-{scope}-{key}'
        work = implementation if key == 'IMPL' else TASK_DIR / 'artifacts/orchestration/work' / assignment
        participants[assignment] = {'namespace': rel(work / 'collaboration'), 'subtask_id': scope}
    policy = preserve(f'{name}-policy-r{task["revision"]}.json', {
        **previous_policy, 'participants': participants,
        'subtasks': {scope: {**previous_policy['subtasks'][predecessor_scope], 'audience': list(participants)}},
    })
    baseline = {**predecessor, 'objective': original['action'], 'requirements': original['requirement_ids'],
                'criteria': original['acceptance_criteria'], 'dependencies': [PAPER_OWNERS[key] for key in original['dependencies']],
                'slots': slots, 'rationale': 'Two independent complete source migrations with different original-content and evidence emphasis.',
                'reads': list(dict.fromkeys([*predecessor['reads'], *[item['path'] for item in exact]])),
                'writes': [*paper['proposed_exclusive_writes'], rel(implementation)], 'protected': protected,
                'inputs': [policy, common, memory_ref], 'authority': f'Original {unit} and its verified original Plan prerequisites.',
                'deliverable': 'Complete editable native manuscript and exact source, current formal and interpretive correspondence, with qualified draft.'}
    task_state.orch.baseline(baseline, ROOT)
    assert ref(TASK) == head and ref(PLAN) == plan_ref
    selected = preserve(f'{name}-prepared.json', {'task': head, 'plan': plan_ref, 'policy': policy, 'memory': memory_ref,
                                                  'common': common, 'baseline_template': baseline, 'support': support})
    print(json.dumps({'prepared': selected, 'scope': scope, 'counts': coverage['counts'], 'exact_references': len(exact)}), flush=True)


def owner_support(unit):
    task = state()
    scope = PAPER_OWNERS[unit]
    selected = task['orchestration']['subtasks'][scope]
    prepared = load(ref(MANAGER / f'{scope.lower()}-prepared.json'))
    assert selected['baseline']['inputs'][1] == prepared['common'] and prepared['plan'] == ref(PLAN)
    return preserve(f'{scope.lower()}-fitted-owner-evidence.json', {
        'task': prepared['task'], 'plan': prepared['plan'], 'baseline': selected['digest'],
        'paper': load(prepared['common'])['paper_packet'], **prepared['support'],
    })


def procedure(unit):
    scope = PAPER_OWNERS[unit]
    common = load(load(ref(MANAGER / f'{scope.lower()}-prepared.json'))['common'])
    paper = load(common['paper_packet'])
    selected = deepcopy(SOLVER_PROCEDURE)
    coverage = common['original_coverage']
    selected['concrete_source_counts'] = coverage['counts']
    selected['claim_row_fields'].extend(('home', 'named_duty'))
    selected['handoff_fields'].append('status')
    selected['handoff_status'] = 'sealed_and_stopped'
    selected['qualified_owner_evidence_fields'] = ['index', 'claim', 'owner_row', 'evidence_status', 'retained_argument', 'remaining']
    selected['qualified_owner_evidence'] = ('Bind index to exact shared_owner_evidence, claim to the ID and owner_row to the fitted exact row '
                                            'or null if unavailable. Include exact evidence status, retained argument and remaining obligation. '
                                            'Keep locally owned interpretation, later interpretive homes and source-scoped formal reuse distinct.')
    selected['coverage_requirement_scope'] = (
        'For each keyed requirement preserve its exact fitted frozen pointer, canonical claim IDs, exact original-source spans in their '
        'original order and the matching native view. Other manuscript spans remain cited through the unchanged frozen pointer. '
        'Do not append the companion manuscript spans to this local source_spans field.'
    )
    selected['fragment_delivery_scope'] = (
        'Compile using the declared logical paths of the real destination files. Each newly authored fragment is a distinct exact candidate '
        'source in composition includes and in the Typst dependencies. Write one direct all_page_observation reference with owner-ordered '
        'preview refs and one terminal reference with each exact compile, query and PDF observation. Preserve the logical paths needed to '
        'rebuild the same manuscript from the installed source files.'
    )
    selected['page_observation_values'] = (
        'Use the exact draft record reference, owner-ordered preview references, an ordered list of one-based page numbers in '
        'pages_inspected, and an empty unresolved_visual_findings list after all pages pass inspection.'
    )
    selected['terminal_current_matching'] = (
        'Set current_matching to the list of live matches from the exact native PID and start identities. '
        'Use an empty list after verifying no matching process remains. Preserve every actual qualified run reference.'
    )
    selected['original_occurrence_scope'] = (
        'Copy every complete original occurrence from the frozen claim row, including document_id and relation. '
        'Use its source, start_line, end_line and span_sha256 fields when calling the installed typed span validator.'
    )
    selected['inherited_projector_scope'] = (
        'Where G05 is present, keep the typed generic ordered-map definition as a statement-only classification. '
        'Attribute orthogonality and idempotence to their separately checked exact scoped statements. '
        'Keep the Lorentzian tensor correspondence distinct and individually open.'
    )
    if unit == 'TASK-022':
        selected['source_fidelity_checks'] = FLAGSHIP_FIDELITY
    elif unit == 'TASK-023':
        selected['source_fidelity_checks'] = COMPREHENSIVE_FIDELITY
    selected['requirement'] = (
        f'Write the exact full {paper["title"]} and its {len(paper["proposed_exclusive_writes"])} frozen editable Typst sources in your own fit. '
        'Independently verify every exact owner row, reuse edge, original source occurrence, equation, citation, view and requirement. '
        'Use the fitted owner index and exact native evidence; retain individual inherited gaps and their readable arguments. '
        'Set own interpretive or methodological homes to the exact frozen path, named_duty null and public_acceptance unverified. '
        'Use the actual fragment span for a claim or label living in a fragment. Set source_to_GR_recovery to false and '
        'public_formal_acceptance to the string unverified. Keep formal_module_pairs empty. '
        'Preserve complete original source correspondence, even for non-local contextual claims without an occurrence. No Lean runs. '
        'Use the installed qualified compile, query and PDF gates, open every page, preserve original records, and seal your complete handoff.'
    )
    if unit == 'TASK-023':
        selected['source_coverage_fields'] = [key for key in selected['source_coverage_fields'] if key not in SOURCE_FIELDS]
        selected['source_coverage_fields'].append('coverage_shards')
        selected['source_coverage_shards'] = shard_procedure('coverage_shards', SOURCE_FIELDS)
    return selected


def inspect_sequence_terminal(slot, handoff, terminal_ref, terminal, identities):
    """Resolve the exact B terminal field against the actual tool and native runs."""
    assert slot == 'B' and handoff['sha256'] == '890eec41a3a1308e1ec333b307bb0d8621143c629462af1fdfb3eea289547c12'
    assert terminal_ref['sha256'] == 'ff667125695e001138abdef76c6ade731f0ce3a91c3560e0af633b1d6613d3b5'
    assert terminal['current_matching'] is True and len(terminal['native_runs']) == len(identities) == 6
    assert all(load(ref_)['status'] == 'passed' for ref_ in terminal['native_runs'])
    thread = '01a1d55e-8d68-7ef3-b4f4-34b4f2040cd8'
    source, = Path('/Users/alex.omegapy/.codex/sessions').glob(f'????/??/??/*-{thread}.jsonl')
    call_id = 'call_fba61199c98e46eaa94d15edfd14a647'
    captured = {}
    active_turn = None
    with source.open('rb') as stream:
        for raw in stream:
            event = json.loads(raw)
            row = event['payload']
            if event['type'] == 'turn_context':
                active_turn = row['turn_id']
            if active_turn == '01a1d55e-8d95-73e2-9422-c4b6aaf3f336' and row.get('call_id') == call_id:
                captured[row['type']] = (hashlib.sha256(raw).hexdigest(), row)
    call_hash, call = captured['custom_tool_call']
    output_hash, _ = captured['custom_tool_call_output']
    assert call_hash == '11727ec195498c9061547cbefc78791f79954a758d2234bda52cede1ff2ca3cc'
    assert output_hash == '7a2154ff1d0a9beacbb7df131b36ce59a2e1c5d0af2b316fae2a191479513c84'
    assert "'current_matching': True" in call['input']
    return preserve('sequence-overview-B-terminal-field-disposition-r2198.json', {
        'task': terminal['task'], 'plan': terminal['plan'], 'candidate': handoff, 'terminal': terminal_ref,
        'actual_call_row_sha256': call_hash, 'actual_output_row_sha256': output_hash,
        'reopened_qualified_runs': terminal['native_runs'],
        'manager_checked_process_identities': sorted(identities), 'manager_current_matching': [],
        'disposition': 'The producer wrote a boolean literal, not a process inventory. Each exact native run was reaped and '
                       'the manager independently observed zero matching identities. Preserve the immutable candidate and terminal.',
    })


def inspect_paper_content(handoff, common, support_ref, *, allow_initial_omission=False):
    sys.path.insert(0, str(ROOT / 'tools/physics'))
    from native_delivery import _inspect, label_inventory
    from records_v2 import span

    paper = load(common['paper_packet'])
    original = common['original_coverage']
    owner_index = load(support_ref)['claim_index']
    claims = load(handoff['claim_dispositions'])
    assert claims['original_equation_labels'] == original['equation_labels']
    assert set(claims['original_citations']) == set(original['citation_keys'])
    assert handoff['public_formal_acceptance'] == 'unverified' and handoff['source_to_GR_recovery'] is False
    assert handoff['formal_module_pairs'] == {}
    draft = handoff['current_draft']
    record, manifest, _ = _inspect(ROOT / draft['record']['path'], reviewed=False)
    document, = record['documents']
    declaration, = manifest['documents']
    assert declaration['channel'] == 'research_draft' and declaration['composition'] == draft['composition']
    composition = load(draft['composition'])
    assert draft['source'] == composition['entrypoint'] == handoff['selected_sources'][paper['native_entrypoint']]['source']
    included = [composition['entrypoint'], *composition['includes']]
    assert all(item['source'] in included for item in handoff['selected_sources'].values())
    labels = {item['label']: item['span'] for item in label_inventory(draft['composition'])['labels']}

    def native_span(location):
        extent = location['span']
        assert extent['source'] in included
        span(extent)
        if 'label' in location:
            if 'composition' in location:
                assert location['composition'] == draft['composition'] and location['document_id'] == paper['document_id']
            anchor = labels[location['label']]
            assert anchor['source'] == extent['source']
            assert extent['start_line'] <= anchor['start_line'] <= anchor['end_line'] <= extent['end_line']

    visual = load(draft['all_page_observation'])
    assert visual['record'] == draft['record'] and visual['inspected_previews'] == document['page_previews']
    assert visual['pages_inspected'] == list(range(1, draft['page_count'] + 1)) and not visual['unresolved_visual_findings']
    if paper['unit'] == 'TASK-023':
        assert shard_refs(bounded_record(claims['source_coverage']), key='coverage_shards')
    coverage = source_coverage(claims['source_coverage'])
    assert coverage['source'] == paper['source'] and coverage['native_source'] == draft['source']
    assert coverage['original_line_count'] == original['counts']['original_source_lines']
    assert set(coverage['views']) == set(paper['source_view_ids'])
    assert sorted(coverage['contextual_claims_without_local_frozen_occurrence']) == original['contextual_claims']
    for run, expected in zip(coverage['line_runs'], load(common['frozen_line_coverage'])['line_runs'], strict=True):
        assert run['source'] == {'source': paper['source'], **{key: expected[key] for key in ('start_line', 'end_line', 'span_sha256')}}
        assert run['claims'] == expected['claim_ids']
        span(run['source'])
    for view in [coverage['native_abstract'], *coverage['views'].values()]:
        native_span(view)
    assert {name: value['frozen_requirement'] for name, value in coverage['source_requirements'].items()} == original['requirements']
    for value in coverage['source_requirements'].values():
        frozen = pointed(value['frozen_requirement'])
        assert value['group'] == frozen['source_group'] and value['claims'] == frozen['canonical_claim_ids']
        assert value['source_spans'] == [item for item in frozen['source_spans'] if item['source'] == paper['source']]
        assert value['native_view'] == coverage['views'][value['group']]
    occurrence_metadata_gaps = []
    assert set(claims['claim_index']) == set(owner_index)
    for claim, location in claims['claim_index'].items():
        entry = pointed(location)
        owner = owner_index[claim]
        frozen = pointed(owner['frozen_claim'])
        assert entry['owner_unit'] == owner['owner_unit'] and entry['home'] == owner['home']
        evidence = entry['qualified_owner_evidence']
        assert evidence['index'] == support_ref and evidence['claim'] == claim
        assert evidence.get('owner_row') == owner.get('owner_row')
        exact_occurrences = [item for item in frozen['occurrences'] if item['source'] == paper['source']]
        span_fields = ('source', 'start_line', 'end_line', 'span_sha256')
        exact_spans = [{key: item[key] for key in span_fields} for item in exact_occurrences]
        if entry['original_occurrences'] != exact_occurrences:
            assert allow_initial_omission and entry['original_occurrences'] == exact_spans, claim
            occurrence_metadata_gaps.append({'claim': claim, 'candidate_row': location, 'frozen': owner['frozen_claim']})
        for occurrence in exact_spans:
            span(occurrence)
        for locator in entry['current_native_locators']:
            native_span(locator)
        if claim in paper['home_owner_claims']:
            assert handoff['selected_sources'][owner['home']]['source'] in [loc['span']['source'] for loc in entry['current_native_locators']]
    return original['counts'], occurrence_metadata_gaps


def inspect_candidates(task, unit, fixed):
    scope = PAPER_OWNERS[unit]
    terminal_check = inspect_sequence_terminal if (unit, fixed) == ('TASK-021', 2198) else None
    inspected = inspect_pair(task, fixed, scope_id=scope, unit=unit, terminal_check=terminal_check)
    support_ref = owner_support(unit)
    for slot, row in inspected['solvers'].items():
        common = load(load(solver.contract(slot, scope))['common_packet'])
        allow_initial_omission = ((unit, fixed, slot) == ('TASK-021', 2198, 'B') and
                                  row['handoff']['sha256'] == '890eec41a3a1308e1ec333b307bb0d8621143c629462af1fdfb3eea289547c12')
        counts, occurrence_metadata_gaps = inspect_paper_content(load(row['handoff']), common, support_ref,
                                                                  allow_initial_omission=allow_initial_omission)
        row['original_coverage'] = counts
        if occurrence_metadata_gaps:
            assert len(occurrence_metadata_gaps) == 59
            row['occurrence_metadata_review'] = preserve('sequence-overview-B-occurrence-metadata-review-r2198.json', {
                'task': inspected['task'], 'plan': inspected['plan'], 'candidate': row['handoff'],
                'claims_missing_explicit_occurrence_metadata': occurrence_metadata_gaps,
                'exact_original_spans_reopened': counts['original_occurrences'],
                'disposition': 'Register the exact sealed candidate for its independent mapped review. Review the omitted document_id '
                               'and relation against exact frozen rows and require full occurrence metadata in any accepted edition.',
            })
    return inspected


def remaining_review_protocol(task, origin, candidate_ref, release, *, unit, support):
    checks = [
        'Check exact current or individually unresolved owner status, all reuse and all locally assigned interpretive homes.',
        'Reopen every original equation, citation, source occurrence and view and every rendered page.',
        'Verify that each original occurrence retains its complete frozen document_id and relation alongside its exact span.',
        'Check the G05 typed ordered-map definition, separately proved scoped ordered-map results, and any distinct open tensor correspondence.',
        *PERSPECTIVES[unit],
    ]
    if unit == 'TASK-022':
        checks.extend(FLAGSHIP_FIDELITY)
    elif unit == 'TASK-023':
        checks.extend(COMPREHENSIVE_FIDELITY)
    fitted = mapped_review_protocol(task, origin, candidate_ref, release, support=support, scientific_checks=checks)
    if unit == 'TASK-023':
        fitted['review_protocol']['source_coverage_shards'] = shard_procedure('coverage_shards', SOURCE_FIELDS)
        coverage = load(candidate_ref)['claim_dispositions']
        leaves = shard_refs(bounded_record(bounded_record(coverage)['source_coverage']), key='coverage_shards')
        assert leaves and all((ROOT / item['path']).is_relative_to(ROOT / origin['fit']['writes'][0]) for item in leaves)
        fitted['exact_evidence'] = deduplicate([*fitted['exact_evidence'], *leaves])
    fitted['review_protocol']['mandatory_corrections'] = (
        'For each rejected criterion, return a required_corrections array either at top level or on that criterion. '
        'Each entry must include an exact frozen and current pointer or span, the concrete defect, and a test for the next mapped review. '
        'Separate source or metadata corrections from layout or substantive scientific changes.'
    )
    return fitted


if __name__ == '__main__':
    unit, action, *arguments = sys.argv[1:]
    scope = PAPER_OWNERS[unit]
    if action == 'define':
        define(scope=scope, prepared_name=f'{scope.lower()}-prepared.json')
    elif action == 'reserve':
        solver.reserve(scope=scope, import_support=owner_support(unit), isolated=True, procedure=procedure(unit))
    elif action == 'reserve-review':
        support = owner_support(unit)
        reviewer = partial(remaining_review_protocol, unit=unit, support=support)
        solver.reserve(reviews=True, scope=scope, import_support=support,
                       review_protocol=reviewer, isolated=True)
    elif action in ('spawn', 'ready'):
        slot, = arguments
        if action == 'spawn':
            solver.observe_spawn(slot, scope=scope)
        else:
            solver.observe_ready(slot, json.load(sys.stdin), scope=scope)
    elif action in ('admit', 'release', 'admit-review', 'release-review'):
        solver.admission(release=action.startswith('release'), reviews=action.endswith('-review'), scope_id=scope, unit_id=unit)
    elif action == 'collect':
        fixed = int(arguments[0])
        collect(partial(inspect_candidates, unit=unit, fixed=fixed), scope=scope,
                inspection_name=f'{scope.lower()}-solver-stop-inspection-r{fixed}.json')
    else:
        {'start': start, 'prepare': prepare}[action](unit)
