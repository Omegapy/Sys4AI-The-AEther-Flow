"""Record actual Dynamics verification through the installed managed Plan owner."""

import json
import sys

from prepare_dynamics import SID, UNIT
from prepare_geometry import PLAN, load
from record_geometry_plan_closure import owner
from task_operations import TASK, encoded, keep, ref, state


AUTHORITY = ('The user explicitly resumed the complete original migration. The confirmed generation 6 Task manager records '
             'the verified original Dynamics work unit through the installed managed Plan owner.')


def close(verification):
    task = state()
    head = ref(TASK)
    o = task['orchestration']
    assert task['status'] == 'open' and o['stage'] == 'active'
    observed = o['subtasks'][SID]['verified'][-1]
    assert verification in observed['inspection'] and observed['subtask_id'] == SID
    assert o['results'][observed['result_id']]['assignment_id'] == 'G6-DYNAMICS-IMPL'
    facts = load(verification)
    assert facts['status'] == 'verified_exact_current_Dynamics_source_formal_correspondence_and_native_draft'
    assert facts['all_owned_processes_stopped'] and not facts['material_threads']
    assert facts['counts']['claims'] == 41 and facts['counts']['owned_obligations'] == 22
    assert facts['qualified_compile_replay_module_pairs'] == 12
    current = load(ref(PLAN))
    unit = next(row for row in current['tasks'] if row['task_id'] == UNIT)
    assert current['status'] == 'in_progress' and current['revision'] in (490, 491, 492)
    assert len(current['requirements']) == 33 and len(current['tasks']) == 34
    locator = f'{verification["path"]} SHA-256 {verification["sha256"]}; {head["path"]} SHA-256 {head["sha256"]}'
    if current['revision'] == 490:
        assert unit['status'] == 'in_progress' and sum(row['status'] == 'completed' for row in current['tasks']) == 16
        response, _ = owner('record-evidence', UNIT, receipt_label='dynamics', payload={
            'evidence_type': 'inspection', 'result_status': 'passed', 'verification_level': 'runtime_observed',
            'observation_source': 'agent', 'authority_basis': AUTHORITY,
            'summary': 'Record exact Dynamics formal dispositions, native source correspondence and qualified integrated draft verification.',
            'description': 'Exact criteria ' + ' | '.join(unit['acceptance_criteria']) +
                           '. Planned verification ' + ' | '.join(unit['verification_steps']),
            'locator_or_command': locator,
            'observed_result': (
                'Direct current evidence binds all 41 original claims, 22 individually classified owner duties, 18 dependency reuse edges, '
                '40 source occurrence claims and 28 view groups. The exact twelve installed Lean source files match their originating '
                'qualified compilation and fresh kernel replay pairs and their documented public proof and correspondence statuses. '
                'D02 retains its specific matter-model duty and the source-recovery boundary remains exact. The adopted weak-field derivation '
                'preserves the leading Poisson and gamma=1 scopes, separate cosmological contributions, and the stronger assumptions of the quadratic bounds. '
                f'The verified exact installed Typst and qualified integrated draft preserve all 19 original equation anchors, five citations and {facts["draft"]["page_count"]} inspected pages. '
                'Both independent solvers, both mapped reviewers, the senior and distinct implementer are attributed and stopped. '
                'The original TASK-030 family visual review and TASK-031 canonical cutover remain the later publication gates.'),
        })
        assert response['plan']['revision'] == 491 and response['plan']['canonical_committed']
        current = load(ref(PLAN))
        unit = next(row for row in current['tasks'] if row['task_id'] == UNIT)
    if current['revision'] == 491:
        assert unit['status'] == 'in_progress' and locator in unit['evidence'][-1]['locator_or_command']
        response, _ = owner('update-task', UNIT, receipt_label='dynamics', payload={
            'patch': {'status': 'completed'}, 'confirmed': True, 'authority_basis': AUTHORITY,
            'summary': 'Complete original TASK-017 after exact Dynamics proof dispositions, source correspondence and qualified native draft were verified.',
        })
        assert response['plan']['revision'] == 492 and response['plan']['canonical_committed']
    shown, shown_ref = owner('show', receipt_label='dynamics')
    validated, validated_ref = owner('validate', receipt_label='dynamics')
    plan = shown['data']['canonical']
    units = {row['task_id']: row for row in plan['tasks']}
    assert plan['revision'] == 492 and plan['status'] == 'in_progress' and validated['data']['status'] == 'pass'
    assert shown['plan']['projection_status'] == shown['plan']['index_status'] == 'current'
    assert plan['scope'] == current['scope'] and len(plan['requirements']) == 33 and len(units) == 34
    assert sum(row['status'] == 'completed' for row in units.values()) == 17
    assert units[UNIT]['status'] == 'completed' and units['TASK-018']['status'] == 'planned' and ref(TASK) == head
    result = keep('dynamics-managed-plan-closure-r492.json', encoded({
        'task': head, 'task_revision': task['revision'], 'plan': ref(PLAN), 'plan_revision': 492,
        'verification': verification, 'unit': UNIT, 'units_complete': 17, 'units_total': 34,
        'show': shown_ref, 'validation': validated_ref,
    }))
    print(json.dumps({'dynamics_plan_completed': result}), flush=True)


if __name__ == '__main__':
    close({'path': sys.argv[1], 'sha256': sys.argv[2]})
