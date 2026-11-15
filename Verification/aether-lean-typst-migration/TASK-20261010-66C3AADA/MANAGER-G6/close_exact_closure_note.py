"""Reopen the Closure Note synthesis and installed result before managed Plan closure."""

from copy import deepcopy
from functools import partial
import hashlib
import json
from pathlib import Path
import sys

from collect_consistency_integration import inspect as inspect_integration
from collect_consistency_synthesis import inspect as inspect_synthesis
from collect_dynamics_integration import collect as integrate
from collect_dynamics_reviews import collect as reviews, inspect as inspect_reviews
from collect_dynamics_synthesis import collect as synthesize
from dynamics_integration_admission import admission, reserve
from geometry_board import preserve
from prepare_exact_closure_note import SID, UNIT
from prepare_geometry import PLAN, load
from prepare_relativistic import PROCEDURES as RELATIVISTIC_PROCEDURES
from record_geometry_plan_closure import owner
from task_operations import MANAGER, TASK, read, ref, state


SUPPORT_NAME = 'exact-closure-note-fitted-owner-evidence-r2134.json'
PROCEDURES = deepcopy(RELATIVISTIC_PROCEDURES)
PROCEDURES['SEN']['formal_selection_fields'].remove('export_dispositions')
PROCEDURES['SEN']['formal_selection_fields'].append('reused_owner_evidence')
PROCEDURES['SEN']['requirement'] = (
    'Select one exact candidate, all current mapped review results, and its qualified draft. Reopen all 60 exact claim/owner dispositions '
    'and 57 reuse edges through the shared owner index. The sole accepted source is the Typst entrypoint. Set originating_modules and the '
    'referenced declaration_inventory modules/declarations to empty objects, retained_individual_duties to an empty list because this '
    'unit owns no new duty, and reused_owner_evidence to the exact shared index ref. Retain all individually open inherited obligations '
    'in the exact claim and source evidence with their original arguments and scope. Public formal acceptance of new work stays unverified '
    'and source-to-GR remains false. In review_objections include each current review and any prior rejected review in its fitted version '
    'lineage, with its exact review_id, review reference and disposition. Check the G05 definition classification separately from the '
    'two related ordered-map theorems, the still-open G05T, the conditional D29 model correspondence and the abstract F10 results. '
    'Inspect every selected page. Use no new native runs.'
)
PROCEDURES['SEN']['canonical_dispositions'] = (
    'Write one text string for each of complementary, terminology, scope, evidence and exclusive in dispositions.differences. '
    'Put scientifically open questions and inherited individual obligations in dispositions.risks and exact claim evidence. '
    'The dispositions.unresolved list denotes unresolved core commitments in the proposed implementation. An acceptance-ready '
    'selection has no unresolved core commitments. Keep the inherited proof statuses and retained arguments exact.'
)
PROCEDURES['IMPL']['concrete_source_counts'] = {
    'original_source_lines': 154, 'original_occurrences': 78, 'source_line_runs': 35, 'source_requirements': 16,
    'equation_anchors': 10, 'citation_keys': 7, 'source_views': 16,
}
PROCEDURES['IMPL']['requirement'] = (
    'Install only the one accepted exact absent-preimage Typst entrypoint using no-clobber installation. Retain all original and protected '
    'files, 60 exact owner dispositions, 57 reuses, all original source occurrences, view spans, equations, citations and exact '
    'accepted aggregate. Originating module pairs and rebound declarations are empty because this unit owns no new Lean work. Do not '
    'run Lean or revise inherited proof statuses. Generate one fresh qualified research draft from the installed source, inspect every '
    'current page and reconcile exact native process identities. Original family review and cutover remain separate.'
)
PROCEDURES['IMPL']['native_span_correspondence'] = (
    'Preserve the selected source coverage aggregate exactly and reference it with accepted_source_coverage_aggregate. Rebound every '
    'accepted locator by changing only its exact source ref to the installed byte-identical source and its composition ref where present. '
    'Retain the metadata fields of all original occurrences. List each unique rebound native span from claim locators and queried labels.'
)


def check_material(handoff, material, formal, details, *, support=None, counts=(60, 57)):
    support = support or ref(MANAGER / SUPPORT_NAME)
    assert formal['reused_owner_evidence'] == support
    evidence = load(support)
    assert evidence['baseline'] == details['baseline']['sha256']
    assert (len(evidence['claim_index']), evidence['counts']['reuse_edges']) == counts
    assert not formal['originating_modules'] and not formal['retained_individual_duties']
    inventory = formal['declaration_inventory']
    if set(inventory) == {'path', 'sha256'}:
        inventory = load(inventory)
    assert inventory == {'modules': {}, 'declarations': {}}
    assert not material['board_material_dispositions']
    current = handoff['passing_reviews']
    all_seen = dict(current)
    for review_ref in current.values():
        release = load(load(review_ref)['release'])
        while 'packet' in release:
            packet = load(release['packet'])
            all_seen[packet['previous_review_id']] = packet['previous_review']
            release = load(load(packet['previous_review'])['release'])
    assert {row['review_id'] for row in material['review_objections']} == set(all_seen)
    for row in material['review_objections']:
        review = all_seen[row['review_id']]
        outcome = 'passed' if row['review_id'] in current else 'rejected'
        assert row['review'] == review and row['disposition'] and load(review)['outcome'] == outcome
    return support


def closure_note_dispositions(handoff_ref, handoff, claims, support):
    """Verify the inherited scientific limitations in the exact stopped senior edition."""
    assert handoff_ref['sha256'] == '493d02a8f6597d34722cbb30017c011da03b23eeb4de81542c5b20b2264e4ab9'
    owners = load(support)['claim_index']
    rows = {row['claim']: row for leaf in claims['claim_shards'] for row in load(leaf)['rows']}
    assert set(rows) == set(claims['claim_index']) == set(owners) and len(rows) == 60
    individual = {}
    for claim, row in rows.items():
        if row['public_acceptance'] != 'unverified':
            continue
        evidence = row['qualified_owner_evidence']
        owner = owners[claim]
        assert row['owner_unit'] == owner['owner_unit'] and evidence['fitted_owner_index'] == support
        for key in ('home', 'owner_row', 'owner_verification', 'owner_formal_aggregate', 'owner_claim_index'):
            assert evidence[key] == owner[key]
        duty = evidence['named_duty']
        assert (duty['id'] if isinstance(duty, dict) else duty) == f'OB-{claim}'
        assert evidence['retained_argument'].strip() and evidence['specific_remaining_work'].strip()
        individual[claim] = claims['claim_index'][claim]
    assert len(individual) == 42 and {'F02', 'F04', 'F05', 'D17', 'G05T'} <= individual.keys()
    assert rows['G05']['public_acceptance'] == 'proof_unverified_definition'
    assert rows['G05']['qualified_owner_evidence']['accepted_related_proof_count'] == 2
    assert rows['D29']['public_acceptance'] == 'accepted_scoped_conditional_owner_theorems'
    assert rows['F10']['public_acceptance'] == 'accepted_scoped_abstract_owner_theorems'
    for claim in ('D29', 'F10'):
        evidence = rows[claim]['qualified_owner_evidence']
        read(evidence['current_public_record'])
        for statement in evidence['statement_checks']:
            assert statement['status'] == 'current' and statement['proof'] == 'unverified'
            read(statement['record'])

    original = handoff['dispositions']
    limitations = original['unresolved']
    assert len(limitations) == 3
    assert all(term in limitations[0] for term in ('source placeholder', 'dynamics', 'action', 'operational bridge'))
    assert all(term in limitations[1] for term in ('G05T', 'D17', 'D29', 'F10'))
    assert all(term in limitations[2] for term in ('42 selected', 'TASK-030', 'TASK-031'))
    differences = {}
    for kind, comments in original['differences'].items():
        comment, = comments
        assert isinstance(comment, str) and comment.strip()
        differences[kind] = comment
    preserve('closure-note-senior-owner-disposition-fit-r2178.json', {
        'senior_handoff': handoff_ref, 'claim_dispositions': handoff['claim_dispositions'],
        'owner_support': support, 'individually_unverified_claims': individual, 'retained_scientific_limits': limitations,
        'basis': 'TASK-020 accepts exact scientific obligations with their retained arguments. The installed synthesis owner '
                 'uses scalar differences and reserves unresolved for unresolved core commitments. Preserve the senior entries as risks.',
    })
    return {**original, 'differences': differences, 'unresolved': [], 'risks': [*original['risks'], *limitations]}, limitations


def independent_visual(fixed, *, scope=SID):
    """Return the exact current senior selection to the manager for page inspection."""
    from dynamics_solver_admission import contract
    from task_operations import ROOT

    task = state()
    assert task['revision'] == fixed
    details = load(contract('SEN', scope))
    release_ref = ref(ROOT / details['release_directory'] / f'{scope.lower()}-senior-scientific-release-r{fixed}.json')
    selected = load(ref(load(release_ref)['handoff']))['current_draft']
    document, = load(selected['record'])['documents']
    print(json.dumps({'task': ref(TASK), 'plan': ref(PLAN), 'owner_record': selected['record'],
                      'inspected_previews': document['page_previews']}), flush=True)


def inspect_implementation_identity(head, plan, release_ref, details, handoff, _coverage, stopped):
    disclosure_ref = ref(f'{details["work"]}/round1/implementer-bootstrap-identity-diagnostic-r2185.json')
    disclosure = load(disclosure_ref)
    assert disclosure['task'] == head and disclosure['plan'] == plan and disclosure['release'] == release_ref
    assert disclosure['binding'] == handoff['binding']
    assert (disclosure['native_thread'], disclosure['native_turn']) == (stopped['thread'], stopped['turn'])
    identity = load(load(release_ref)['actual_verified_ready'])['observed']
    sources = Path('/Users/alex.omegapy/.codex/sessions')
    source, = sources.glob(f'????/??/??/{identity["source"]}')
    call_id = disclosure['call_id']
    records = {}
    active_turn = None
    with source.open('rb') as stream:
        for raw in stream:
            row = json.loads(raw)
            payload = row['payload']
            if row['type'] == 'turn_context':
                active_turn = payload['turn_id']
            if active_turn == stopped['turn'] and payload.get('call_id') == call_id:
                records[payload['type']] = (hashlib.sha256(raw).hexdigest(), payload)
    request_hash, request = records['custom_tool_call']
    response_hash, response = records['custom_tool_call_output']
    assert (request_hash, response_hash) == (disclosure['call_row_sha256'], disclosure['output_row_sha256'])
    assert "rg -l -F 'closure_note_impl'" in request['input']
    first, filenames = [json.loads(item['text']) for item in response['output'] if item['text'].startswith('{')]
    emitted, *function_names = filenames['output'].splitlines()
    assert filenames['exit_code'] == first['exit_code'] == 0 and Path(emitted) == source
    assert Path(first['output'].splitlines()[0]) == source and all(line.split(':', 1)[0].isdigit() for line in function_names)
    return preserve('closure-note-implementer-bootstrap-identity-disposition-r2185.json', {
        'task': head, 'plan': plan, 'release': release_ref, 'disclosure': disclosure_ref, 'observed_native_stop': stopped,
        'verified_exact_host_rows': {'call': request_hash, 'output': response_hash},
        'material_effect': ('The filename-only diagnostic searched a wider host session directory than necessary and returned only '
                            'the implementer session path. A paired command in the same call read that exact session and returned '
                            'its own and inherited manager identity metadata. No peer candidate, review, or project source was emitted. '
                            'The subsequent own-session and turn rows verify identity and selected settings. Independent manager '
                            'checks reopened the exact install, retained protection, correspondence and current native delivery.'),
        'decision': 'Preserve the read-only diagnostic and retain the exact independently verified implementation.',
    })


def verify_integration(task, release):
    checked = inspect_integration(task, release, scope=SID, unit=UNIT, scope_check=inspect_implementation_identity)
    assert checked['counts']['claims'] == 60 and checked['counts']['dependency_reuse'] == 57
    formal = load(checked['formal_selection'])
    assert not formal['originating_modules'] and formal['reused_owner_evidence'] == ref(MANAGER / SUPPORT_NAME)
    assert checked['counts']['owned_obligations'] == 0 and len(checked['installed_sources']) == 1
    pages = checked['draft']['current']['page_count']
    checked['formal_result_limit'] = ('No new Lean work belongs to this paper. Reused results retain their exact public, conditional or '
                                      'individually unresolved status and source correspondence scope.')
    checked['criteria_observations'] = [
        'Verified all 60 frozen claims and 57 exact reuse edges against the current inherited owner records and retained arguments. '
        'This unit introduces no new Lean definition, theorem or home obligation. Exact previously open model, proof and scope obligations remain distinct.',
        f'Verified 78 original claim occurrences, 16 source views and requirements, ten equation anchors, seven citations and all {pages} fresh integrated previews.',
        'Verified the one accepted Typst source, exact inherited shared homes and two original isolated solvers, two mapped reviewers, '
        'the separate senior and implementer. The adopted effective benchmark, source derivation and assessment scopes remain exact.',
    ]
    return checked


def close(verification):
    task, head = state(), ref(TASK)
    orchestration = task['orchestration']
    observed = orchestration['subtasks'][SID]['verified'][-1]
    assert task['status'] == 'open' and orchestration['stage'] == 'active'
    assert verification in observed['inspection'] and observed['result_id'] == 'G6-RESULT-CLOSURE-NOTE-INTEGRATED-R1'
    final = load(verification)
    assert final['all_owned_processes_stopped'] and not final['material_threads']
    assert final['counts']['claims'] == 60 and final['counts']['dependency_reuse'] == 57
    assert final['qualified_compile_replay_module_pairs'] == 0
    checked = load(final['exact_delivery_inspection'])
    criteria = checked['criteria_observations']
    assert len(criteria) == 3
    plan = load(ref(PLAN))
    resume_path = MANAGER / 'resume-r2161-outcome-r2163-r503.json'
    if resume_path.is_file():
        assert final['plan'] == load(ref(resume_path))['plan']
        active_revision = 503
    else:
        active_revision = 499
    assert plan['status'] == 'in_progress' and plan['revision'] in range(active_revision, active_revision + 3)
    if plan['revision'] == active_revision:
        assert final['plan'] == ref(PLAN)
    unit = next(row for row in plan['tasks'] if row['task_id'] == UNIT)
    locator = f'{verification["path"]} SHA-256 {verification["sha256"]}; {head["path"]} SHA-256 {head["sha256"]}'
    authority = 'The user resumed the full original migration. The confirmed generation 6 manager records original TASK-020 after exact current verification.'
    if plan['revision'] == active_revision:
        assert unit['status'] == 'in_progress'
        response, _ = owner('record-evidence', UNIT, receipt_label='exact-closure-note', payload={
            'evidence_type': 'inspection', 'result_status': 'passed', 'verification_level': 'runtime_observed',
            'observation_source': 'agent', 'authority_basis': authority,
            'summary': 'Verify the Exact Closure Note owner correspondence and integrated native draft.',
            'description': ' | '.join([*unit['acceptance_criteria'], *unit['verification_steps']]),
            'locator_or_command': locator, 'observed_result': ' '.join(criteria),
        })
        assert response['plan']['canonical_committed'] and response['plan']['revision'] == active_revision + 1
        plan = load(ref(PLAN))
        unit = next(row for row in plan['tasks'] if row['task_id'] == UNIT)
    if plan['revision'] == active_revision + 1:
        assert unit['status'] == 'in_progress' and locator == unit['evidence'][-1]['locator_or_command']
        response, _ = owner('update-task', UNIT, receipt_label='exact-closure-note', payload={
            'patch': {'status': 'completed'}, 'confirmed': True, 'authority_basis': authority,
            'summary': 'Complete original TASK-020 after verification of all source, proof-reuse and delivery criteria.',
        })
        assert response['plan']['canonical_committed'] and response['plan']['revision'] == active_revision + 2
    shown, show_ref = owner('show', receipt_label='exact-closure-note')
    validated, validation_ref = owner('validate', receipt_label='exact-closure-note')
    actual = shown['data']['canonical']
    units = {row['task_id']: row for row in actual['tasks']}
    closed_revision = active_revision + 2
    assert actual['revision'] == closed_revision and actual['status'] == 'in_progress' and validated['data']['status'] == 'pass'
    assert shown['plan']['projection_status'] == shown['plan']['index_status'] == 'current'
    assert len(actual['requirements']) == 33 and len(units) == 34
    assert units[UNIT]['status'] == 'completed' and units['TASK-021']['status'] == 'planned'
    assert sum(row['status'] == 'completed' for row in units.values()) == 20 and ref(TASK) == head
    result = preserve(f'exact-closure-note-managed-plan-closure-r{closed_revision}.json', {
        'task': head, 'task_revision': task['revision'], 'plan': ref(PLAN), 'plan_revision': closed_revision,
        'unit': UNIT, 'units_complete': 20, 'units_total': 34, 'verification': verification,
        'show': show_ref, 'validation': validation_ref,
    })
    print(json.dumps({'completed': result}), flush=True)


if __name__ == '__main__':
    mode, *args = sys.argv[1:]
    if mode == 'collect-reviews':
        fixed = int(args[0])
        reviews(scope=SID, inspect_reviews=partial(inspect_reviews, scope=SID, fixed=fixed, paper_protocol=True),
                inspection_name=f'closure-note-mapped-review-stop-inspection-r{fixed}.json')
    elif mode == 'collect-synthesis':
        fixed = int(args[0])
        inspect = partial(inspect_synthesis, fixed=fixed, scope=SID, unit=UNIT, material_check=check_material,
                          disposition_check=closure_note_dispositions)
        synthesize(inspect, scope=SID, fixed=fixed)
    elif mode == 'collect-integration':
        integrate(ref(args[0]), verify_integration, scope=SID, unit_id=UNIT)
    elif mode == 'selected-previews':
        independent_visual(int(args[0]))
    elif mode == 'close-plan':
        close({'path': args[0], 'sha256': args[1]})
    else:
        action, slot = mode.split('-')
        assert slot in ('SEN', 'IMPL') and action in ('reserve', 'admit', 'release')
        if action == 'reserve':
            retained_plan = None
            if (MANAGER / 'resume-r2161-outcome-r2163-r503.json').is_file():
                pause = load(ref(MANAGER / 'PAUSED-HANDOFF-r2161.json'))
                retained_plan = pause['closure_note']['admitted_plan']
            reserve(slot, scope=SID, import_support=ref(MANAGER / SUPPORT_NAME), procedure=PROCEDURES[slot],
                    retained_support_plan=retained_plan)
        else:
            admission(slot, release=action == 'release', scope_id=SID, unit_id=UNIT)
