"""Verify, integrate and close the remaining original manuscript units."""

from copy import deepcopy
from functools import partial
import json
import sys

from close_exact_closure_note import PROCEDURES, check_material, independent_visual
from collect_consistency_integration import inspect as inspect_integration
from collect_consistency_synthesis import inspect as inspect_synthesis
from collect_dynamics_integration import collect as integrate
from collect_dynamics_reviews import collect as reviews, inspect as inspect_reviews
from collect_dynamics_synthesis import collect as synthesize
from dynamics_integration_admission import admission, reserve
from geometry_board import preserve
from prepare_geometry import PLAN, load
from prepare_remaining_papers import PAPER_OWNERS, owner_support
from record_geometry_plan_closure import owner as plan_owner
from task_operations import MANAGER, TASK, ref, state


def selected_procedure(unit, slot):
    scope = PAPER_OWNERS[unit]
    common = load(load(ref(MANAGER / f'{scope.lower()}-prepared.json'))['common'])
    paper = load(common['paper_packet'])
    counts = common['counts']
    procedure = deepcopy(PROCEDURES[slot])
    if slot == 'SEN':
        procedure['requirement'] = (
            f'Select one exact current candidate and {counts["proposed_exclusive_writes"]} Typst source files after both mapped approvals. '
            f'Reopen all {counts["claims"]} exact claim and owner dispositions and all {counts["dependency_reuse"]} reuse edges. '
            'Use empty originating_modules, empty declaration_inventory modules/declarations, and empty retained_individual_duties. '
            'Set reused_owner_evidence to exact fitted shared_import_support. Each new interpretive home retains its exact destination, '
            'scoped native span and source evidence. Preserve inherited proof statuses and all individually remaining duties. '
            'In review_objections include each current and any fitted earlier rejected review, with exact review_id, review ref and disposition. '
            'Inspect every selected page. Do not start native runs.'
        )
    else:
        procedure['concrete_source_counts'] = common['original_coverage']['counts']
        procedure['native_span_correspondence'] = (
            'Rebind every accepted locator by replacing its exact original candidate source with its own byte-identical installed source '
            'and replacing its composition reference where present. Retain exact original occurrences and metadata. For each shared '
            'fragment, keep its distinct source identity and do not reassign its span to the main file. The uniqueness key for rebound '
            'native spans is source path, line range and SHA-256. Preserve the exact accepted_source_coverage_aggregate.'
        )
        procedure['requirement'] = (
            f'Install only the {len(paper["proposed_exclusive_writes"])} exact accepted absent-preimage Typst sources through no-clobber installation. '
            'Use the accepted composition, font, library, bibliography and evidence bytes and the correct per-source manifest bindings. '
            'Rebuild one fresh qualified research draft from the installed sources, inspect every page, and reconcile all native process '
            'identities. Keep original and protected files and inherited scientific status. Make no Lean runs or publication changes.'
        )
    return procedure


def verify_integration(task, release, *, unit):
    scope = PAPER_OWNERS[unit]
    checked = inspect_integration(task, release, scope=scope, unit=unit, scope_check=None)
    formal = load(checked['formal_selection'])
    assert not formal['originating_modules'] and not formal['retained_individual_duties']
    assert formal['reused_owner_evidence'] == owner_support(unit)
    assert checked['counts']['owned_obligations'] == 0
    counts = checked['counts']
    inspected_coverage = load(checked['draft']['source_coverage_inspection'])
    assert len(checked['installed_sources']) == counts['proposed_exclusive_writes']
    assert len(inspected_coverage['covered_claims']) == counts['claims']
    pages = checked['draft']['current']['page_count']
    checked['formal_result_limit'] = ('No newly owned Lean duty in this unit. Reused proof and interpretation retain their exact current '
                                      'or individually unresolved scope. Source-to-GR recovery remains open.')
    checked['criteria_observations'] = [
        f'Verified {counts["claims"]} exact owner rows and {counts["dependency_reuse"]} exact reuse edges with retained evidence and individual obligations.',
        f'Verified {inspected_coverage["original_lines"]} original lines, {len(inspected_coverage["frozen_source_requirements"])} '
        f'exact source requirements, the original equation and citation identifiers, and all {pages} fresh native draft pages.',
        f'Verified {counts["home_owner_claims"]} original interpretive homes in the exact accepted Typst sources with the two independent '
        'solvers and mapped reviewers, separate senior and implementer, and unchanged protected sources and PDFs.',
    ]
    return checked


def close(unit, verification):
    task, head = state(), ref(TASK)
    scope = PAPER_OWNERS[unit]
    orchestration = task['orchestration']
    observed = orchestration['subtasks'][scope]['verified'][-1]
    assert task['status'] == 'open' and orchestration['stage'] == 'active'
    assert verification in observed['inspection'] and observed['result_id'] == f'G6-RESULT-{scope}-INTEGRATED-R1'
    final = load(verification)
    assert final['all_owned_processes_stopped'] and not final['material_threads']
    assert final['qualified_compile_replay_module_pairs'] == 0
    checked = load(final['exact_delivery_inspection'])
    criteria = checked['criteria_observations']
    current = load(ref(PLAN))
    original = next(row for row in current['tasks'] if row['task_id'] == unit)
    locator = f'{verification["path"]} SHA-256 {verification["sha256"]}; {head["path"]} SHA-256 {head["sha256"]}'
    authority = f'The user resumed the full original migration. The confirmed generation 6 manager verifies original {unit}.'
    if original['status'] == 'in_progress':
        if not original['evidence'] or locator != original['evidence'][-1]['locator_or_command']:
            recorded, _ = plan_owner('record-evidence', unit, receipt_label=scope.lower(), payload={
                'evidence_type': 'inspection', 'result_status': 'passed', 'verification_level': 'runtime_observed',
                'observation_source': 'agent', 'authority_basis': authority,
                'summary': 'Verify exact manuscript correspondence, source homes and qualified integrated native delivery.',
                'description': ' | '.join([*original['acceptance_criteria'], *original['verification_steps']]),
                'locator_or_command': locator, 'observed_result': ' '.join(criteria),
            })
            assert recorded['plan']['canonical_committed'] and recorded['plan']['revision'] == current['revision'] + 1
        completed, _ = plan_owner('update-task', unit, receipt_label=scope.lower(), payload={
            'patch': {'status': 'completed'}, 'confirmed': True, 'authority_basis': authority,
            'summary': f'Complete original {unit} after verifying source, ownership, scoped result evidence and native delivery.',
        })
        assert completed['plan']['canonical_committed']
    shown, show_ref = plan_owner('show', receipt_label=scope.lower())
    validated, validation_ref = plan_owner('validate', receipt_label=scope.lower())
    plan = shown['data']['canonical']
    units = {row['task_id']: row for row in plan['tasks']}
    completed_count = sum(row['status'] == 'completed' for row in units.values())
    assert plan['status'] == 'in_progress' and len(units) == 34 and len(plan['requirements']) == 33
    assert units[unit]['status'] == 'completed' and completed_count == int(unit.removeprefix('TASK-'))
    assert validated['data']['status'] == 'pass' and shown['plan']['projection_status'] == shown['plan']['index_status'] == 'current'
    assert ref(TASK) == head
    result = preserve(f'{scope.lower()}-managed-plan-closure-r{plan["revision"]}.json', {
        'task': head, 'task_revision': task['revision'], 'plan': ref(PLAN), 'plan_revision': plan['revision'],
        'unit': unit, 'units_complete': completed_count, 'units_total': 34, 'verification': verification,
        'show': show_ref, 'validation': validation_ref,
    })
    print(json.dumps({'completed': result}), flush=True)


if __name__ == '__main__':
    unit, action, *arguments = sys.argv[1:]
    scope = PAPER_OWNERS[unit]
    if action == 'collect-reviews':
        fixed = int(arguments[0])
        reviews(scope=scope, inspect_reviews=partial(inspect_reviews, scope=scope, fixed=fixed, paper_protocol=True),
                inspection_name=f'{scope.lower()}-mapped-review-stop-inspection-r{fixed}.json')
    elif action == 'selected-previews':
        independent_visual(int(arguments[0]), scope=scope)
    elif action == 'collect-synthesis':
        fixed = int(arguments[0])
        support = owner_support(unit)
        counts = load(support)['counts']
        material = partial(check_material, support=support, counts=(counts['claims'], counts['reuse_edges']))
        synthesize(partial(inspect_synthesis, fixed=fixed, scope=scope, unit=unit, material_check=material), scope=scope, fixed=fixed)
    elif action == 'collect-integration':
        integrate(ref(arguments[0]), partial(verify_integration, unit=unit), scope=scope, unit_id=unit)
    elif action == 'close-plan':
        close(unit, {'path': arguments[0], 'sha256': arguments[1]})
    else:
        phase, slot = action.split('-')
        assert slot in ('SEN', 'IMPL') and phase in ('reserve', 'admit', 'release')
        if phase == 'reserve':
            reserve(slot, scope=scope, import_support=owner_support(unit), procedure=selected_procedure(unit, slot))
        else:
            admission(slot, release=phase == 'release', scope_id=scope, unit_id=unit)
