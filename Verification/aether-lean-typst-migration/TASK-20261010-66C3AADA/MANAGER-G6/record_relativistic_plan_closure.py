"""Record verified original Relativistic Recovery completion through the Plan owner."""

import json
import sys

from geometry_board import preserve
from prepare_geometry import PLAN, load
from prepare_relativistic import SID, UNIT
from record_geometry_plan_closure import owner
from task_operations import TASK, ref, state


AUTHORITY = ('The user resumed the full original migration. The confirmed generation 6 Task manager '
             'records verified TASK-019 through the installed managed Plan owner.')


def close(verification):
    task, head = state(), ref(TASK)
    orchestration = task['orchestration']
    observed = orchestration['subtasks'][SID]['verified'][-1]
    assert task['status'] == 'open' and orchestration['stage'] == 'active'
    assert verification in observed['inspection'] and observed['result_id'] == 'G6-RESULT-RELATIVISTIC-INTEGRATED-R1'
    assert orchestration['results'][observed['result_id']]['assignment_id'] == 'G6-RELATIVISTIC-IMPL'
    facts = load(verification)
    assert facts['status'] == 'verified_exact_current_Relativistic_source_formal_correspondence_and_native_draft'
    assert facts['all_owned_processes_stopped'] and not facts['material_threads']
    assert facts['counts']['claims'] == 51 and facts['counts']['owned_obligations'] == 3
    assert facts['qualified_compile_replay_module_pairs'] == 2
    final = load(facts['exact_delivery_inspection'])
    assert len(final['criteria_observations']) == 3
    current = load(ref(PLAN))
    assert current['status'] == 'in_progress' and current['revision'] in (496, 497, 498)
    assert len(current['requirements']) == 33 and len(current['tasks']) == 34
    unit = next(row for row in current['tasks'] if row['task_id'] == UNIT)
    locator = f'{verification["path"]} SHA-256 {verification["sha256"]}; {head["path"]} SHA-256 {head["sha256"]}'
    if current['revision'] == 496:
        assert unit['status'] == 'in_progress' and sum(row['status'] == 'completed' for row in current['tasks']) == 18
        result, _ = owner('record-evidence', UNIT, receipt_label='relativistic', payload={
            'evidence_type': 'inspection', 'result_status': 'passed', 'verification_level': 'runtime_observed',
            'observation_source': 'agent', 'authority_basis': AUTHORITY,
            'summary': 'Record exact Relativistic Recovery formal dispositions, source correspondence and integrated native draft verification.',
            'description': ' | '.join([*unit['acceptance_criteria'], *unit['verification_steps']]),
            'locator_or_command': locator, 'observed_result': ' '.join(final['criteria_observations']),
        })
        assert result['plan']['revision'] == 497 and result['plan']['canonical_committed']
        current = load(ref(PLAN))
        unit = next(row for row in current['tasks'] if row['task_id'] == UNIT)
    if current['revision'] == 497:
        assert unit['status'] == 'in_progress' and locator in unit['evidence'][-1]['locator_or_command']
        result, _ = owner('update-task', UNIT, receipt_label='relativistic', payload={
            'patch': {'status': 'completed'}, 'confirmed': True, 'authority_basis': AUTHORITY,
            'summary': 'Complete original TASK-019 after exact Relativistic Recovery formal, source and native draft verification.',
        })
        assert result['plan']['revision'] == 498 and result['plan']['canonical_committed']
    shown, show_ref = owner('show', receipt_label='relativistic')
    validated, validation_ref = owner('validate', receipt_label='relativistic')
    actual = shown['data']['canonical']
    units = {row['task_id']: row for row in actual['tasks']}
    assert actual['revision'] == 498 and actual['status'] == 'in_progress' and validated['data']['status'] == 'pass'
    assert shown['plan']['projection_status'] == shown['plan']['index_status'] == 'current'
    assert actual['scope'] == current['scope'] and len(actual['requirements']) == 33 and len(units) == 34
    assert sum(row['status'] == 'completed' for row in units.values()) == 19
    assert units[UNIT]['status'] == 'completed' and units['TASK-020']['status'] == 'planned' and ref(TASK) == head
    closure = preserve('relativistic-managed-plan-closure-r498.json', {
        'task': head, 'task_revision': task['revision'], 'plan': ref(PLAN), 'plan_revision': 498,
        'verification': verification, 'unit': UNIT, 'units_complete': 19, 'units_total': 34,
        'show': show_ref, 'validation': validation_ref,
    })
    print(json.dumps({'relativistic_plan_completed': closure}), flush=True)


if __name__ == '__main__':
    close({'path': sys.argv[1], 'sha256': sys.argv[2]})
