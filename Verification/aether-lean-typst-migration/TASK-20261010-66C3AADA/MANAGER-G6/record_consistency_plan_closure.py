"""Record verified original Consistency completion through the managed Plan owner."""

import json
import sys

from prepare_consistency import SID, UNIT
from prepare_geometry import PLAN, load
from record_geometry_plan_closure import owner
from task_operations import TASK, encoded, keep, ref, state


AUTHORITY = ('The user resumed the complete migration. The confirmed generation 6 Task manager records '
             'the verified original Consistency unit through the installed managed Plan owner.')


def close(verification):
    task, head = state(), ref(TASK)
    o = task['orchestration']
    observed = o['subtasks'][SID]['verified'][-1]
    assert task['status'] == 'open' and o['stage'] == 'active'
    assert verification in observed['inspection'] and observed['result_id'] == 'G6-RESULT-CONSISTENCY-INTEGRATED-R1'
    assert o['results'][observed['result_id']]['assignment_id'] == 'G6-CONSISTENCY-IMPL'
    facts = load(verification)
    assert facts['status'] == 'verified_exact_current_Consistency_source_formal_correspondence_and_native_draft'
    assert facts['all_owned_processes_stopped'] and not facts['material_threads']
    assert facts['counts']['claims'] == 34 and facts['counts']['owned_obligations'] == 17
    assert facts['qualified_compile_replay_module_pairs'] == 8
    plan = load(ref(PLAN))
    unit = next(row for row in plan['tasks'] if row['task_id'] == UNIT)
    assert plan['status'] == 'in_progress' and plan['revision'] in (493, 494, 495)
    assert len(plan['requirements']) == 33 and len(plan['tasks']) == 34
    locator = f'{verification["path"]} SHA-256 {verification["sha256"]}; {head["path"]} SHA-256 {head["sha256"]}'
    if plan['revision'] == 493:
        assert unit['status'] == 'in_progress' and sum(row['status'] == 'completed' for row in plan['tasks']) == 17
        result, _ = owner('record-evidence', UNIT, receipt_label='consistency', payload={
            'evidence_type': 'inspection', 'result_status': 'passed', 'verification_level': 'runtime_observed',
            'observation_source': 'agent', 'authority_basis': AUTHORITY,
            'summary': 'Record exact Consistency formal dispositions, source correspondence and integrated native draft verification.',
            'description': 'Exact criteria ' + ' | '.join(unit['acceptance_criteria']) + '. Planned verification ' + ' | '.join(unit['verification_steps']),
            'locator_or_command': locator,
            'observed_result': (
                'Reopened all 34 exact claims, 17 home duties, 17 reused claims, 19 source views and the eight selected Lean source, '
                'qualified compilation and fresh replay pairs by exact installed bytes. The adopted admissible-background, linearization, '
                'gauge, regular first-class ADM counting, and flat radiative and local-evolution scopes retain their individual proof/model duties. '
                'The exact canonical Typst source and fresh qualified integrated research draft preserve all 17 original equation anchors and four citation keys. '
                f'All {facts["draft"]["page_count"]} current rendered pages were reopened against the accepted reviewed edition. '
                'Distinct solvers, mapped reviewers, senior and implementer are attributed and stopped. The original family review and cutover remain later gates.'),
        })
        assert result['plan']['revision'] == 494 and result['plan']['canonical_committed']
        plan = load(ref(PLAN))
        unit = next(row for row in plan['tasks'] if row['task_id'] == UNIT)
    if plan['revision'] == 494:
        assert unit['status'] == 'in_progress' and locator in unit['evidence'][-1]['locator_or_command']
        result, _ = owner('update-task', UNIT, receipt_label='consistency', payload={
            'patch': {'status': 'completed'}, 'confirmed': True, 'authority_basis': AUTHORITY,
            'summary': 'Complete original TASK-018 after exact Consistency formal, source and native draft verification.',
        })
        assert result['plan']['revision'] == 495 and result['plan']['canonical_committed']
    shown, show_ref = owner('show', receipt_label='consistency')
    validated, validation_ref = owner('validate', receipt_label='consistency')
    actual = shown['data']['canonical']
    units = {row['task_id']: row for row in actual['tasks']}
    assert actual['revision'] == 495 and actual['status'] == 'in_progress' and validated['data']['status'] == 'pass'
    assert shown['plan']['projection_status'] == shown['plan']['index_status'] == 'current'
    assert actual['scope'] == plan['scope'] and len(actual['requirements']) == 33 and len(units) == 34
    assert sum(row['status'] == 'completed' for row in units.values()) == 18
    assert units[UNIT]['status'] == 'completed' and units['TASK-019']['status'] == 'planned' and ref(TASK) == head
    result = keep('consistency-managed-plan-closure-r495.json', encoded({
        'task': head, 'task_revision': task['revision'], 'plan': ref(PLAN), 'plan_revision': 495,
        'verification': verification, 'unit': UNIT, 'units_complete': 18, 'units_total': 34,
        'show': show_ref, 'validation': validation_ref,
    }))
    print(json.dumps({'consistency_plan_completed': result}), flush=True)


if __name__ == '__main__':
    close({'path': sys.argv[1], 'sha256': sys.argv[2]})
