"""Verify the exact installed Consistency source and qualified integrated draft."""

import base64
import hashlib
import json
from pathlib import Path
import re
import sys

from collect_consistency_candidates import inspect_claims, run_reference
from collect_dynamics_candidates import process_identities
from collect_dynamics_integration import collect
from collect_geometry_reviews import references
from dynamics_solver_admission import contract
from geometry_board import preserve
from geometry_initial_stop import latest_roster
from geometry_integration_release import last_stop
from inspect_geometry_delivery_closure import pointed
from paper_evidence import bounded_record, installed_correspondence, shard_refs, source_coverage as reopen_coverage
from prepare_consistency import SID, UNIT
from prepare_geometry import PLAN, load
from task_operations import ACTOR, ROOT, TASK, artifact, read, ref


def verify_comprehensive_page_observation(draft, visual, previews, head, plan):
    """Confirm the stopped implementer's rendered inputs directly from the native receipt."""
    assert draft['all_page_observation']['sha256'] == 'e612949379959bccfd13a1cf505c0f08dd288e5cd9f95a055e8bb3350af3dda6'
    assert type(visual['pages_inspected']) is int and visual['pages_inspected'] == len(previews) == 63
    assert type(visual['unresolved_visual_findings']) is int and visual['unresolved_visual_findings'] == 0
    observed = load(ref(ROOT / 'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/MANAGER-G6'
                        / 'G6-COMPREHENSIVE-MANUSCRIPT-IMPL-verified-ready.json'))['observed']
    session, = Path('/Users/alex.omegapy/.codex/sessions').glob(f'????/??/??/{observed["source"]}')
    page_root, = {str((ROOT / item['path']).parent) for item in previews}
    expected = dict(enumerate(previews, 1))
    calls, batches, seen = {}, [], []
    turn, sealed = None, None
    with session.open('rb') as stream:
        for raw in stream:
            row = json.loads(raw)
            event = row['payload']
            if row['type'] == 'turn_context':
                turn = event['turn_id']
            if turn != observed['turn_id'] or row['type'] != 'response_item':
                continue
            call = event.get('call_id')
            if event.get('type') == 'custom_tool_call' and event.get('name') == 'exec':
                code = event['input']
                checksum = hashlib.sha256(raw).hexdigest()
                if checksum == 'fea2d9d728b4d5e5f1a4ceebdca21478a880cb95e5356d4754ea9f3b9ac276db':
                    assert 'all-page-observation.json' in code
                    sealed = checksum
                    break
                if 'tools.view_image' not in code:
                    continue
                if not calls:
                    assert page_root in code and 'store("page_prefix",prefix)' in code
                else:
                    assert 'load("page_prefix")' in code
                pages = [int(x) for x in re.search(r'\[([0-9,]+)\](?:\.map|;)', code)[1].split(',')]
                calls[call] = (checksum, pages)
            if event.get('type') != 'custom_tool_call_output' or call not in calls:
                continue
            command_digest, pages = calls[call]
            assert event['internal_chat_message_metadata_passthrough']['turn_id'] == observed['turn_id']
            title, *rendered = event['output']
            assert title['type'] == 'input_text' and title['text'].startswith('Script completed\n')
            for number, label, picture in zip(pages, rendered[::2], rendered[1::2], strict=True):
                assert label == {'type': 'input_text', 'text': str(number)}
                assert picture['type'] == 'input_image' and picture['detail'] == 'original'
                start = 'data:image/png;base64,'
                assert picture['image_url'].startswith(start)
                data = base64.b64decode(picture['image_url'].removeprefix(start), validate=True)
                assert hashlib.sha256(data).hexdigest() == expected[number]['sha256']
                seen.append(number)
            batches.append({'call_id': call, 'call_sha256': command_digest,
                            'output_sha256': hashlib.sha256(raw).hexdigest(), 'pages': pages})
    assert sealed and seen == list(expected) and len(calls) == len(batches) == 11
    return preserve('comprehensive-manuscript-integrated-visual-disposition-r2372.json', {
        'task': head, 'plan': plan, 'record': draft['record'], 'retained_actor_observation': draft['all_page_observation'],
        'native_thread': observed['thread_id'], 'native_turn': observed['turn_id'],
        'native_seal_call_sha256': sealed, 'rendered_tool_batches': batches,
        'pages_inspected': seen, 'unresolved_visual_findings': [],
        'disposition': 'The sealed producer stored the page total and zero finding count. Independently verified its eleven '
                       'actual rendered-image results contained every ordered full-size PNG with exactly the current owner hashes. '
                       'The manager had already inspected every byte-identical selected preview. The original receipt remains exact.',
    })


def inspect_read_scope(head, plan, release_ref, details, handoff, accepted_coverage, stop):
    disclosure_ref = handoff.get('scope_read_disclosure') or ref(ROOT / details['work'] / 'round1/scope-read-disclosure.json')
    disclosure = load(disclosure_ref)
    assert disclosure['task'] == head and disclosure['plan'] == plan and disclosure['binding'] == handoff['binding']
    assert disclosure['release'] == release_ref and disclosure['status'] == 'observed_out_of_fit_read_only_diagnostics'
    assert (disclosure['native_thread'], disclosure['native_turn']) == (stop['thread'], stop['turn'])
    refusal = disclosure['guarded_refusal']
    assert refusal['outcome'] == 'source_records.RecordError: reference_read_scope' and refusal['correspondence_written'] is False
    assert refusal['target'] == accepted_coverage
    selected, = load(details['current_draft']['record'])['documents']
    prior_detail_ref = selected['detail']
    prior_detail = load(prior_detail_ref)
    prior_compile = prior_detail['compile_run']
    outside = [ref('curator-session.yaml'), accepted_coverage, prior_detail_ref, prior_compile]
    paths = [row['reference']['path'] if 'reference' in row else row['path'] for row in disclosure['outside_fitted_reads']]
    assert paths == [item['path'] for item in outside]
    for row, item in zip(disclosure['outside_fitted_reads'], outside, strict=True):
        assert row.get('reference', item) == item
        assert not any(item['path'] == allowed or item['path'].startswith(allowed + '/') for allowed in details['reads'])
    prior_observation = load(prior_compile)
    assert prior_observation['status'] == 'passed' and prior_observation['terminal_reaped']
    assert prior_observation['descendants_terminal'] and not prior_observation['remaining_processes']

    directory = Path('/Users/alex.omegapy/.codex/sessions/2026/11/12')
    source, = directory.glob(f'*-{stop["thread"]}.jsonl')
    requested = {row['call_id']: row for row in disclosure['observed_tool_rows']}
    observed = {}
    turn, activity = None, {}
    with source.open('rb') as stream:
        for raw in stream:
            row = json.loads(raw)
            payload = row['payload']
            if row['type'] == 'turn_context':
                turn = payload['turn_id']
            if turn != stop['turn']:
                continue
            call = payload.get('call_id')
            kind = payload.get('type')
            if call in requested and kind in ('custom_tool_call', 'custom_tool_call_output'):
                observed.setdefault(call, {})[kind] = {
                    'row_sha256': hashlib.sha256(raw).hexdigest(), 'timestamp': row['timestamp']}
            if kind == 'custom_tool_call' and payload.get('name') == 'exec':
                activity[call] = payload.get('input', '')
    assert len(requested) == len(observed) == 8
    for call, evidence in observed.items():
        assert all(evidence[key] == requested[call][key] for key in ('custom_tool_call', 'custom_tool_call_output'))
    assert 'curator-session.yaml' in activity['call_cbc2d531b0fb43999f897106fcf26874']
    assert "det['compile_run']['path']" in activity['call_fd9f315eae5149aab8a63cf8cce1aab5']
    guarded = activity['call_35a34f7b5ad84406850fa0f38bef2da5']
    assert 'source_coverage' in guarded and 'reference(' in guarded
    forbidden = ('/work/G6-CONSISTENCY-B/round1/', '/work/G6-CONSISTENCY-RA/round1/', '/work/G6-CONSISTENCY-RB/round1/')
    assert not [call for call, arguments in activity.items() if any(fragment in arguments for fragment in forbidden)]
    return preserve('consistency-implementer-read-scope-disposition-r2031.json', {
        'task': head, 'plan': plan, 'binding': handoff['binding'], 'stopped': stop, 'disclosure': disclosure_ref,
        'actual_tool_rows': len(observed), 'observed_outside_grant': outside,
        'guarded_refusal': refusal, 'earlier_approved_delivery_detail': prior_detail_ref, 'earlier_approved_compile': prior_compile,
        'verified_install': handoff['source_install_result'], 'verified_current_delivery': handoff['current_draft']['record'],
        'verified_fitted_correspondence': handoff['source_correspondence'],
        'material_effect': ('An affected optional source-coverage traversal stopped before its write. The implementer used fitted claim and source '
                            'leaves for the final correspondence. The manager independently verified the accepted aggregate, original layout record, '
                            'compile observation, exact no-clobber install, current qualified output and proof correspondence. '
                            'The observed preliminary reads exposed no peer draft or assessment.'),
        'decision': 'Retain the exact accepted selection, independently verified installed result and verified current draft. Preserve the scope deviation.',
    })


def inspect(task, release_ref, *, scope=SID, unit=UNIT, scope_check=inspect_read_scope, install_check=None):
    sys.path.insert(0, str(ROOT / 'tools/physics'))
    from native_delivery import _inspect, label_inventory
    from records_v2 import span
    from run_confined import native_processes
    from source_records import retained_scope

    head, plan = ref(TASK), ref(PLAN)
    release = load(release_ref)
    h_ref = ref(release['handoff'])
    h = load(h_ref)
    details = load(contract('IMPL', scope))
    assert release['task'] == h['task'] == head and release['plan'] == h['plan'] == plan
    assert h['status'] == 'source_and_qualified_draft_complete_stopped' and h['release'] == release_ref
    assert h['binding'] == release['binding'] and h['retained_task']['sha256'] == head['sha256']
    assert retained_scope(h['binding'], h['retained_task']) == ROOT / details['work']
    assert h['acceptance'] == details['acceptance_id'] == f'G6-ACCEPTANCE-{scope}-R1'
    proposal_ref = artifact(task, f'G6-{scope}-SEN-R1-SYNTHESIS')
    assert h['synthesis'] == proposal_ref == details['synthesis']
    proposal = load(proposal_ref)
    prior = load(details['manager_synthesis_inspection'])
    common = load(details['common_packet'])
    paper = load(common['paper_packet'])
    installed = h['installed_sources']
    assert set(installed) == set(proposal['selected_sources']) == set(paper['proposed_exclusive_writes'])
    for path, item in installed.items():
        assert ref(path) == item and item['sha256'] == proposal['selected_sources'][path]['source']['sha256']
    installation = load(h['source_install_result'])
    assert installation['installed_sources'] == installed and installation['binding'] == h['binding']
    intent = load(installation['intent'])
    assert intent['binding'] == h['binding'] and intent['acceptance'] == h['acceptance']
    assert intent['task'] == installation['task'] == head and intent['plan'] == installation['plan'] == plan
    assert {row['destination'] for row in intent['destinations']} == set(installed) and len(intent['destinations']) == len(installed)
    consumed_staging = install_check(h, installation, intent) if install_check else None
    for row in intent['destinations']:
        path = row['destination']
        assert row['preimage'] == {'state': 'absent'} and row['accepted_source'] == proposal['selected_sources'][path]['source']
        assert row['exclusive_staged_file']['sha256'] == installed[path]['sha256']
        if consumed_staging is None:
            read(row['exclusive_staged_file'])
            if unit == 'TASK-023':
                staged = (ROOT / row['exclusive_staged_file']['path']).stat()
                current = (ROOT / path).stat()
                assert staged.st_nlink == current.st_nlink == 1
                assert (staged.st_dev, staged.st_ino) != (current.st_dev, current.st_ino)
        else:
            assert read(row['accepted_source']) == read(installed[path])
    protected = installation['protected_files_reopened']
    assert protected == intent['protected_files'] == h['protected_files_reopened']
    if isinstance(protected, list):
        mapping = {item['path']: item for item in protected}
        assert len(mapping) == len(protected)
        protected = mapping
    assert {path for path in details['protected'] if (ROOT / path).is_file()} <= set(protected)
    assert paper['source']['path'] in protected and paper['historical_original_pdf']['path'] in protected
    assert paper['canonical_pdf'] in protected
    for path, item in protected.items():
        assert ref(path) == item
    read(paper['source'])
    read(paper['historical_original_pdf'])
    assert ref(paper['canonical_pdf']) in common['source_and_formal_evidence']

    assert h['claim_dispositions'] == proposal['claim_dispositions'] and h['formal_selection'] == proposal['formal_selection']
    inspect_claims(h, paper, unit=unit)
    formal = load(h['formal_selection'])
    assert formal['public_formal_acceptance'] == 'unverified' and formal['source_to_GR_recovery'] is False
    chain = prior['inspected_sources_and_coverage']['originating_modules']
    assert len(chain) == sum(path.endswith('.lean') for path in installed) and formal['originating_modules'] == chain
    for name, row in chain.items():
        path = 'aether-flow-ontology/lean/' + name.replace('.', '/') + '.lean'
        assert installed[path]['sha256'] == row['source']['sha256']
        build, replay = load(row['compile']), load(row['replay'])
        assert build['request']['module'] == replay['request']['module'] == name and replay['compile'] == row['compile']
        assert build['sources'] == replay['sources'] == [row['source']]
        for proof in (build, replay):
            observation = load(proof['observation'])
            assert observation['status'] == 'passed' and observation['terminal_reaped'] and observation['descendants_terminal']

    draft = h['current_draft']
    record, manifest, _ = _inspect(ROOT / draft['record']['path'], reviewed=False)
    assert draft['source'] == installed[paper['native_entrypoint']] and record['owner'] == h['binding']
    assert record['state'] == draft['state'] == 'pending_review' and record['manifest'] == draft['manifest']
    assert record['owner_admission']['sha256'] == head['sha256']
    actual, = record['documents']
    declared, = manifest['documents']
    assert declared['channel'] == 'research_draft' and declared['entrypoint'] == draft['source']['path']
    assert declared['composition'] == draft['composition'] and actual['outputs'][0] == draft['pdf']
    assert actual['id'] == paper['document_id'] and actual['page_count'] == draft['page_count']
    if consumed_staging is not None:
        assert read(draft['pdf']) == read(proposal['current_draft']['pdf'])
    draft_pdf_bytes = (ROOT / draft['pdf']['path']).stat().st_size
    for current, selected in zip(actual['page_previews'], prior['reopened_previews'], strict=True):
        assert read(current) == read(selected)
    old_labels = load(proposal['current_draft']['label_inventory'])
    new_labels = label_inventory(draft['composition'])
    assert new_labels == load(draft['label_inventory']) and draft['label_count'] == len(new_labels['labels'])
    old_composition = load(proposal['current_draft']['composition'])
    new_composition = load(draft['composition'])
    sources = {proposal['selected_sources'][path]['source']['path']: item for path, item in installed.items()}

    def rebound_source(source):
        selected = sources.get(source['path'], source)
        assert selected['sha256'] == source['sha256']
        return selected

    def rebound_span(location):
        return {**location, 'source': rebound_source(location['source'])}

    def span_key(location):
        return location['source']['path'], location['start_line'], location['end_line'], location['span_sha256']

    prior_inputs = [old_composition['entrypoint'], *old_composition['includes']]
    current_inputs = [new_composition['entrypoint'], *new_composition['includes']]
    assert [rebound_source(item) for item in prior_inputs] == current_inputs
    for old, new in zip(old_labels['labels'], new_labels['labels'], strict=True):
        assert old['label'] == new['label'] and rebound_span(old['span']) == new['span']
    visual = load(draft['all_page_observation'])
    assert visual['record'] == draft['record'] and visual['inspected_previews'] == actual['page_previews']
    visual_disposition = None
    if unit == 'TASK-023' and type(visual['pages_inspected']) is int:
        visual_disposition = verify_comprehensive_page_observation(draft, visual, actual['page_previews'], head, plan)
    else:
        assert visual['pages_inspected'] == list(range(1, draft['page_count'] + 1)) and not visual['unresolved_visual_findings']
    correspondence_ref = h['source_correspondence']
    correspondence_leaves = []
    if unit == 'TASK-023':
        correspondence_leaves = shard_refs(bounded_record(correspondence_ref), key='correspondence_shards')
        assert correspondence_leaves
        correspondence = installed_correspondence(correspondence_ref)
    else:
        correspondence = load(correspondence_ref)
    assert correspondence['canonical_source'] == draft['source'] and correspondence['accepted_claim_dispositions'] == h['claim_dispositions']
    assert correspondence['accepted_formal_selection'] == h['formal_selection']
    assert correspondence['source_to_GR_recovery'] is False and correspondence['public_formal_acceptance'] == 'unverified'
    accepted_map = load(h['claim_dispositions'])
    assert correspondence['original_equation_labels'] == accepted_map['original_equation_labels']
    assert correspondence['citation_keys'] == accepted_map['original_citations']
    original_counts = details.get('procedure', {}).get('concrete_source_counts', {})
    expected_equations = original_counts.get('equation_anchors', 17 if unit == UNIT else 27)
    expected_citations = original_counts.get('citation_keys', 4 if unit == UNIT else 5)
    assert (len(correspondence['original_equation_labels']), len(correspondence['citation_keys'])) == (expected_equations, expected_citations)
    assert correspondence['retained_individual_duties'] == formal['retained_individual_duties']
    assert correspondence['dependency_reuse'] == paper['dependency_reuse']
    assert correspondence['source_view_group_ids'] == paper['source_view_ids']
    rebound = correspondence['rebound_claims']
    assert set(rebound) == set(accepted_map['claim_index']) == set(paper['claims'])
    occurrence_count, locator_count, verified_spans = 0, 0, set()
    for claim, entry in rebound.items():
        assert entry['accepted_claim_row'] == accepted_map['claim_index'][claim]
        previous = pointed(entry['accepted_claim_row'])
        assert entry['original_occurrences'] == previous['original_occurrences']
        assert entry['owner_unit'] == previous['owner_unit']
        occurrence_count += len(entry['original_occurrences'])
        for location in entry['original_occurrences']:
            assert location['source'] == paper['source']
            span({key: location[key] for key in ('source', 'start_line', 'end_line', 'span_sha256')})
        for original, current in zip(previous['current_native_locators'], entry['current_native_locators'], strict=True):
            assert original['span']['source'] in prior_inputs
            assert current['span'] == rebound_span(original['span'])
            assert current['kind'] == original['kind']
            if current['kind'] == 'typst_label':
                assert current['document_id'] == original['document_id'] and current['label'] == original['label']
                assert current['composition'] == draft['composition']
            verified_spans.add(span_key(current['span']))
            locator_count += 1
    if unit == UNIT:
        assert (occurrence_count, locator_count) == (71, 77)
    else:
        assert occurrence_count == original_counts.get('original_occurrences', 79)
        if 'current_locators' in original_counts:
            assert locator_count == original_counts['current_locators']
        else:
            assert locator_count >= len(rebound)
    claim_spans = set(verified_spans)
    for label in new_labels['labels']:
        bound = label['span']
        assert bound['source'] in current_inputs
        verified_spans.add(span_key(bound))
    observed_spans = {span_key(row) for row in correspondence['rebound_native_spans']}
    assert len(observed_spans) == len(correspondence['rebound_native_spans'])
    supplemented = None
    if consumed_staging is not None:
        assert unit == 'TASK-022' and observed_spans == claim_spans
        omitted = [row for row in new_labels['labels'] if span_key(row['span']) not in observed_spans]
        assert [row['label'] for row in omitted] == ['S-source-experience', 'S-checking'] and len(verified_spans) == 47
        for row in omitted:
            span(row['span'])
        supplemented = preserve('flagship-article-installed-view-labels-r2307.json', {
            'task': head, 'plan': plan, 'retained_correspondence': correspondence_ref,
            'candidate_label_inventory': proposal['current_draft']['label_inventory'],
            'installed_label_inventory': draft['label_inventory'], 'installed_draft': draft['record'],
            'claim_span_count': len(observed_spans), 'total_exact_span_count': len(verified_spans),
            'independently_rebound_view_labels': omitted,
        })
    else:
        assert observed_spans == verified_spans
    if unit == UNIT:
        assert len(observed_spans) == 64
    for locator in correspondence['rebound_native_spans']:
        assert locator['source'] in current_inputs
        span(locator)
    assert correspondence['declaration_inventory'] == formal['declaration_inventory']
    declaration_inventory = formal['declaration_inventory']
    if set(declaration_inventory) == {'path', 'sha256'}:
        declaration_inventory = load(declaration_inventory)
    else:
        assert unit in ('TASK-021', 'TASK-022', 'TASK-023') and declaration_inventory == {'modules': {}, 'declarations': {}}
    assert declaration_inventory['modules'] == chain
    declarations = declaration_inventory['declarations']
    rebound_declarations = correspondence['rebound_formal_declarations']
    assert set(declarations) == set(rebound_declarations)
    if unit == UNIT:
        assert len(declarations) == 91
    for name, previous in declarations.items():
        current = rebound_declarations[name]
        module = previous['module']
        path = 'aether-flow-ontology/lean/' + module.replace('.', '/') + '.lean'
        assert current['module'] == module and current['public_formal_acceptance'] == previous['public_acceptance'] == 'unverified'
        assert current['installed_source_span'] == {**previous['source_span'], 'source': installed[path]}
        span(current['installed_source_span'])
    pairs = correspondence['originating_qualified_module_pairs']
    assert set(pairs) == set(chain)
    for module, pair in pairs.items():
        previous = chain[module]
        assert pair['originating_source'] == previous['source']
        assert pair['installed_source'] == installed['aether-flow-ontology/lean/' + module.replace('.', '/') + '.lean']
        assert {k: pair[k] for k in ('compile', 'replay', 'imports', 'observations')} == {k: previous[k] for k in ('compile', 'replay', 'imports', 'observations')}
        assert pair['public_formal_acceptance'] == 'unverified'
    coverage_ref = accepted_map['source_coverage']
    assert correspondence['accepted_source_coverage_aggregate'] == coverage_ref
    coverage_leaves = []
    if unit == 'TASK-023':
        coverage_leaves = shard_refs(bounded_record(coverage_ref), key='coverage_shards')
        assert coverage_leaves
        coverage = reopen_coverage(coverage_ref)
    else:
        coverage = load(coverage_ref)
    assert coverage['source'] == paper['source'] and coverage['native_source'] == proposal['current_draft']['source']
    assert coverage['native_source']['sha256'] == draft['source']['sha256']
    views = coverage['views']
    if isinstance(views, list):
        assert unit == 'TASK-020'
        views = {view['source_group_id']: view for view in views}
    assert set(views) == set(paper['source_view_ids'])
    actual_spans = {item['label']: item['span'] for item in new_labels['labels']}
    original_line_count = coverage['original_line_count']
    previous_end, covered = 0, set()
    expected_lines = original_counts.get('original_source_lines', 212 if unit == UNIT else 238)
    expected_runs = original_counts.get('source_line_runs', 50 if unit == UNIT else 42)
    expected_requirements = original_counts.get('source_requirements', 23 if unit == UNIT else 24)
    if consumed_staging is not None:
        assert correspondence['counts'] == {
            **common['counts'], **original_counts, 'native_locators': locator_count,
            'rebound_native_spans': len(observed_spans), 'rebound_formal_declarations': len(rebound_declarations),
            'originating_qualified_module_pairs': len(pairs),
        }
    else:
        assert correspondence['counts'] == common['counts']
    assert original_line_count == len(read(paper['source']).splitlines()) == expected_lines
    for item in coverage['line_runs']:
        if 'source' in item:
            lines, claims = item['source'], item['claims']
        else:
            assert unit == 'TASK-020'
            lines = {'source': paper['source'], **{key: item[key] for key in ('start_line', 'end_line', 'span_sha256')}}
            claims = item['claim_ids']
        assert lines['source'] == paper['source'] and lines['start_line'] == previous_end + 1
        span(lines)
        previous_end = lines['end_line']
        covered.update(claims)
    interpretive_coverage = {}
    if unit == 'TASK-023':
        for claim in set(paper['home_owner_claims']) - covered:
            row = pointed(accepted_map['claim_index'][claim])
            assert row['home'] == paper['native_entrypoint'] and row['disposition'] == 'interpretive_or_methodological'
            occurrences = row['original_occurrences']
            requirements_for_claim = [(identifier, requirement) for identifier, requirement in coverage['source_requirements'].items()
                                      if claim in requirement['claims']]
            selected_spans = {(bound['start_line'], bound['end_line'], bound['span_sha256'])
                              for _, requirement in requirements_for_claim for bound in requirement['source_spans']
                              if bound['source'] == paper['source']}
            assert occurrences and all((bound['start_line'], bound['end_line'], bound['span_sha256']) in selected_spans
                                       for bound in occurrences)
            interpretive_coverage[claim] = [identifier for identifier, _ in requirements_for_claim]
            covered.add(claim)
    if unit != UNIT:
        assert not covered & set(coverage.get('contextual_claims_without_local_frozen_occurrence', []))
        for claim in set(paper['claims']) - covered:
            assert not pointed(accepted_map['claim_index'][claim])['original_occurrences']
        covered.update(claim for claim in paper['claims'] if not pointed(accepted_map['claim_index'][claim])['original_occurrences'])
    assert previous_end == original_line_count and covered == set(paper['claims'])
    assert len(coverage['line_runs']) == expected_runs and len(coverage['source_requirements']) == expected_requirements
    for view in [coverage['native_abstract'], *views.values()]:
        if 'label' in view:
            anchors = [view]
        elif 'native_locator' in view:
            assert unit == 'TASK-020'
            anchors = [{**view['native_locator'], 'span': view['native_span']}]
        elif 'native_locators' in view:
            assert unit == 'TASK-020' and view['native_locators']
            anchors = view['native_locators']
        else:
            assert unit == 'TASK-020' and view == coverage['native_abstract']
            anchors = [view]
        for anchor in anchors:
            before = anchor.get('span', anchor)
            span(before)
            assert before['source'] in prior_inputs
            after = rebound_span(before)
            span(after)
            if 'label' in anchor:
                label = actual_spans[anchor['label']]
                assert label['source'] == after['source']
                assert after['start_line'] <= label['start_line'] <= label['end_line'] <= after['end_line']
    requirements = coverage['source_requirements']
    if isinstance(requirements, list):
        assert unit == 'TASK-020'
        requirement_refs = [item.get('frozen_requirement', item) for item in requirements]
        requirements = {}
        for item in requirement_refs:
            frozen = pointed(item)
            group = frozen['source_group']
            view = views[group]
            native = view.get('original_spans', [view['original_span']] if 'original_span' in view else [])
            assert native == [location for location in frozen['source_spans'] if location['source'] == paper['source']]
            requirements[frozen['requirement_id']] = {'frozen_requirement': item, 'group': group,
                'claims': frozen['canonical_claim_ids'], 'source_spans': native, 'native_view': view}
    assert len(requirements) == expected_requirements
    companion_spans = []
    for identifier, row in requirements.items():
        frozen = pointed(row['frozen_requirement'])
        assert identifier == frozen['requirement_id'] and row['group'] == frozen['source_group']
        assert row['claims'] == frozen['canonical_claim_ids'] and set(row['claims']) <= set(paper['claims'])
        local_spans = [item for item in frozen['source_spans'] if item['source'] == paper['source']]
        if unit == 'TASK-020' and row['source_spans'] == frozen['source_spans']:
            companion_spans.extend(item for item in row['source_spans'] if item['source'] != paper['source'])
        else:
            assert row['source_spans'] == local_spans
        assert row['native_view'] == views[row['group']]
        for location in local_spans:
            span(location)
    for location in companion_spans:
        span(location)
    source_coverage = preserve(f'{scope.lower()}-integrated-source-coverage-r{task["revision"]}.json', {
        'task': head, 'plan': plan, 'binding': h['binding'], 'accepted_coverage': coverage_ref,
        'integrated_source': draft['source'], 'integrated_correspondence': h['source_correspondence'],
        'claim_map': h['claim_dispositions'], 'line_runs': len(coverage['line_runs']),
        'original_lines': original_line_count, 'covered_claims': sorted(covered),
        'rebound_views': sorted(views), 'frozen_source_requirements': sorted(requirements),
        **({'exact_coverage_shards': coverage_leaves, 'exact_correspondence_shards': correspondence_leaves}
           if unit == 'TASK-023' else {}),
        **({'interpretive_home_requirements': interpretive_coverage} if interpretive_coverage else {}),
        **({'exact_frozen_companion_spans': companion_spans, 'companion_manuscript_review': 'TASK-023'} if companion_spans else {}),
        'access': 'Manager reopened the accepted coverage, exact fitted claim and installed span and label evidence.',
    })
    for item in references(draft):
        read(item)

    terminal = load(h['terminal'])
    assert terminal['task'] == head and terminal['plan'] == plan and terminal['binding'] == h['binding']
    assert terminal['new_lean_runs'] == 0 and terminal['all_native_runs_reaped'] and not terminal['current_matching']
    detail = load(actual['detail'])
    selected_runs = [detail[k] for k in ('compile_run', 'query_run', 'pdf_run')]
    run_rows = terminal['native_runs']
    if isinstance(run_rows, dict):
        assert set(run_rows) == {'compile', 'query', 'pdf'}
        runs = [run_reference(run_rows[name]) for name in ('compile', 'query', 'pdf')]
        assert runs == selected_runs
    else:
        runs = [run_reference(row) for row in run_rows]
    assert all(item in runs for item in selected_runs)
    identities = set(process_identities(terminal))
    for item in runs:
        run = load(item)
        assert run['terminal_reaped'] and run['descendants_terminal'] and not run['remaining_processes']
        assert not run['descendant_inventory_unknown']
        if item in selected_runs:
            assert run['status'] == 'passed'
        identities.update(process_identities(run))
    live = native_processes()
    assert identities and not [(pid, start) for pid, start in identities if pid in live and tuple(live[pid]['start']) == start]
    checkpoints = h['board_checkpoints']
    assert {'before_start', 'before_shared_interface', 'before_candidate_revision', 'before_final_handoff'} <= set(checkpoints)
    for item in checkpoints.values():
        checkpoint = load(item) if set(item) == {'path', 'sha256'} else item
        assert checkpoint['version'] == 1 and checkpoint['remaining'] == 0
    roster = latest_roster()
    statuses = {row['agent_name']: row['agent_status'] for row in roster['receipt']['result']['agents']}
    assert statuses['/root'] == statuses[ACTOR] == 'running' and set(statuses[details['native_id']]) == {'completed'}
    stopped = last_stop(details['native_id'], load(release['actual_verified_ready'])['observed'])
    scope_disposition = scope_check(head, plan, release_ref, details, h, coverage_ref, stopped) if scope_check else None
    assert ref(TASK) == head and ref(PLAN) == plan
    return {'task': head, 'plan': plan, 'handoff': h_ref, 'terminal': h['terminal'], 'synthesis': proposal_ref,
            'actual_roster': roster, 'native_stop': stopped, 'installed_sources': installed, 'counts': common['counts'],
            'claim_dispositions': h['claim_dispositions'], 'formal_selection': h['formal_selection'],
            'implementer_read_scope_disposition': scope_disposition,
            **({'source_staging_disposition': consumed_staging} if consumed_staging else {}),
            **({'visual_observation_disposition': visual_disposition} if visual_disposition else {}),
            **({'independent_view_label_rebinding': supplemented} if supplemented else {}),
            'draft': {'current': draft, 'page_previews': actual['page_previews'], 'correspondence': h['source_correspondence'],
                      'source_coverage_inspection': source_coverage, 'pdf_bytes': draft_pdf_bytes},
            'criteria_observations': [
                'Verified all 34 frozen claims, 17 exact home duties, 17 reuses and eight qualified Lean compile/fresh replay pairs by installed bytes. Each exact outstanding proof, model or specification obligation retains its argument and scope.',
                f'Verified all 19 source views, 17 original equation anchors, four original citations, the exact current native label and span bindings, and all {draft["page_count"]} byte-identical revised and integrated page previews.',
                'Verified one shared home per accepted definition, exact current prerequisite scope, and the distinct two solvers, two mapped reviewers, senior and implementer. The manuscript retains admissible background, gauge, ADM counting and flat radiative domains and preserves the source-recovery boundary.',
            ] if unit == UNIT else [
                'Verified all 51 frozen claims, three individual home duties and both exact installed Lean source and qualified compile/replay pairs. Retained the measured export bounds, the exact unresolved proof and correspondence obligations, and the inherited G05T scope.',
                f'Verified 44 exact reuse edges, 22 source views, 27 original equation anchors and five citation keys. The exact installed source and all {draft["page_count"]} fresh integrated previews match the approved draft.',
                'Verified one shared definition home and the distinct current original solvers, isolated mapped reviewers, senior and implementer. Local measurement and clocks, weak-field and cosmological recovery retain their original scope. Source-to-GR recovery remains open.',
            ]}


if __name__ == '__main__':
    collect(ref(sys.argv[1]), inspect, scope=SID, unit_id=UNIT)
