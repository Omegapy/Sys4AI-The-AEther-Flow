"""Reopen the Closure Note synthesis and installed result before managed Plan closure."""

from copy import deepcopy
from functools import partial
import json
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
from task_operations import MANAGER, TASK, ref, state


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
    'lineage, with its exact review_id, review reference and disposition. Inspect every selected page. Use no new native runs.'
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
    assert load(formal['declaration_inventory']) == {'modules': {}, 'declarations': {}}
    assert not material['board_material_dispositions']
    current = handoff['passing_reviews']
    all_seen = dict(current)
    for review_ref in current.values():
        current_review = load(review_ref)
        release = load(current_review['release'])
        if 'packet' in release:
            packet = load(release['packet'])
            all_seen[packet['previous_review_id']] = packet['previous_review']
    assert {row['review_id'] for row in material['review_objections']} == set(all_seen)
    for row in material['review_objections']:
        review = all_seen[row['review_id']]
        outcome = 'passed' if row['review_id'] in current else 'rejected'
        assert row['review'] == review and row['disposition'] and load(review)['outcome'] == outcome
    return support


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


def verify_integration(task, release):
    checked = inspect_integration(task, release, scope=SID, unit=UNIT, scope_check=None)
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
    assert plan['status'] == 'in_progress' and plan['revision'] in (499, 500, 501)
    unit = next(row for row in plan['tasks'] if row['task_id'] == UNIT)
    locator = f'{verification["path"]} SHA-256 {verification["sha256"]}; {head["path"]} SHA-256 {head["sha256"]}'
    authority = 'The user resumed the full original migration. The confirmed generation 6 manager records original TASK-020 after exact current verification.'
    if plan['revision'] == 499:
        assert unit['status'] == 'in_progress'
        response, _ = owner('record-evidence', UNIT, receipt_label='exact-closure-note', payload={
            'evidence_type': 'inspection', 'result_status': 'passed', 'verification_level': 'runtime_observed',
            'observation_source': 'agent', 'authority_basis': authority,
            'summary': 'Verify the Exact Closure Note owner correspondence and integrated native draft.',
            'description': ' | '.join([*unit['acceptance_criteria'], *unit['verification_steps']]),
            'locator_or_command': locator, 'observed_result': ' '.join(criteria),
        })
        assert response['plan']['canonical_committed'] and response['plan']['revision'] == 500
        plan = load(ref(PLAN))
        unit = next(row for row in plan['tasks'] if row['task_id'] == UNIT)
    if plan['revision'] == 500:
        assert unit['status'] == 'in_progress' and locator == unit['evidence'][-1]['locator_or_command']
        response, _ = owner('update-task', UNIT, receipt_label='exact-closure-note', payload={
            'patch': {'status': 'completed'}, 'confirmed': True, 'authority_basis': authority,
            'summary': 'Complete original TASK-020 after verification of all source, proof-reuse and delivery criteria.',
        })
        assert response['plan']['canonical_committed'] and response['plan']['revision'] == 501
    shown, show_ref = owner('show', receipt_label='exact-closure-note')
    validated, validation_ref = owner('validate', receipt_label='exact-closure-note')
    actual = shown['data']['canonical']
    units = {row['task_id']: row for row in actual['tasks']}
    assert actual['revision'] == 501 and actual['status'] == 'in_progress' and validated['data']['status'] == 'pass'
    assert shown['plan']['projection_status'] == shown['plan']['index_status'] == 'current'
    assert len(actual['requirements']) == 33 and len(units) == 34
    assert units[UNIT]['status'] == 'completed' and units['TASK-021']['status'] == 'planned'
    assert sum(row['status'] == 'completed' for row in units.values()) == 20 and ref(TASK) == head
    result = preserve('exact-closure-note-managed-plan-closure-r501.json', {
        'task': head, 'task_revision': task['revision'], 'plan': ref(PLAN), 'plan_revision': 501,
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
        synthesize(partial(inspect_synthesis, fixed=fixed, scope=SID, unit=UNIT, material_check=check_material), scope=SID, fixed=fixed)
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
            reserve(slot, scope=SID, import_support=ref(MANAGER / SUPPORT_NAME), procedure=PROCEDURES[slot])
        else:
            admission(slot, release=action == 'release', scope_id=SID, unit_id=UNIT)
