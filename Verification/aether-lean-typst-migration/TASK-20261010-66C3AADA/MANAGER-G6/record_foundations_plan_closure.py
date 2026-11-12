"""Record the verified Foundations unit through the managed Plan owner."""

import json
import subprocess
import sys

from prepare_model_identity_public import FOLDER, exact, load
from task_operations import ROOT, TASK, encoded, keep, ref, state


PLAN = 'PLAN-20261010-626FC890'
UNIT = 'TASK-015'
HELPER = ROOT / '.agents/skills/to-implementation-plan/scripts/plan_state.py'


def invoke(arguments, label, payload=None):
    command = [str(ROOT / '.venv/bin/python'), '-B', str(HELPER), '--project-root', str(ROOT), *arguments]
    prefix = f'{FOLDER}/foundations-plan-{label}'
    raw = encoded(payload) if payload is not None else None
    if raw is not None:
        keep(prefix + '-request.json', raw)
    proc = subprocess.run(command, cwd=ROOT, input=raw, capture_output=True)
    receipt = keep(prefix + '-stdout.json', proc.stdout)
    keep(prefix + '-stderr', proc.stderr)
    response = load(receipt)
    assert proc.returncode == 0 and response['status'] == 'ok' and not response['errors'], (receipt, response.get('recovery_required'))
    return response, receipt


def record(inspection_ref):
    task = state()
    orchestration = task['orchestration']
    step = orchestration['events'][-1]
    verified = orchestration['subtasks']['FOUNDATIONS']['verified'][-1]
    assert step['kind'] == 'subtask.verify' and step['revision'] == task['revision'] and step['data'] == verified
    assert verified['subtask_id'] == 'FOUNDATIONS' and inspection_ref in verified['inspection']
    assert task['status'] == 'open' and orchestration['stage'] == 'active'
    inspected = load(inspection_ref)
    assert inspected['status'] == 'verified_exact_current_Foundations_source_formal_correspondence_and_native_draft'
    assert inspected['all_owned_processes_stopped'] and not inspected['material_threads']
    assert inspected['current_theorems'] == 23 and inspected['statement_only_declarations'] == 6
    assert inspected['claim_counts'] == {'selected': 63, 'owned': 41, 'duty_records': 21, 'local_occurrences': 83, 'labels': 33}
    head = ref(TASK)
    before, _ = invoke(['show', PLAN], 'r480-before')
    identity = before['plan']
    assert identity['revision'] == 480 and identity['sha256'] == '93e68bb6cdb72fd997bf85b2ef54f24470602c0761e50c6931c55ba68b757541'
    canonical = before['data']['canonical']
    unit, = [row for row in canonical['tasks'] if row['task_id'] == UNIT]
    assert unit['status'] == 'in_progress' and len(canonical['requirements']) == 33 and len(canonical['tasks']) == 34
    assert sum(row['status'] == 'completed' for row in canonical['tasks']) == 14
    authority = 'The user explicitly authorized and resumed the original full migration. The confirmed generation 6 manager records actual TASK-015 verification through the selected managed Plan owner.'
    report = {
        'evidence_type': 'inspection', 'result_status': 'passed', 'verification_level': 'runtime_observed',
        'observation_source': 'agent', 'authority_basis': authority,
        'summary': 'Record exact current Foundations formal, source correspondence and qualified native draft verification.',
        'description': 'Exact criteria: ' + ' | '.join(unit['acceptance_criteria']) +
                       ' Planned verification: ' + ' | '.join(unit['verification_steps']),
        'locator_or_command': f'{inspection_ref["path"]} SHA-256 {inspection_ref["sha256"]}; {head["path"]} SHA-256 {head["sha256"]}',
        'observed_result': (
            'The exact frozen paper packet and current sidecar preserve all 63 selected claim rows, 41 owned homes, 21 duty records, 83 local original occurrences and 33 stable current Typst labels. '
            'Actual installed public checks accepted eight Logic, nine conditional ModelIdentity, two ordered Projector and four scoped Decomposition theorems. Six separately checked declarations have statement correspondence. '
            'Current individual obligations retain exact arguments and observed bounds, including the four Arena and ProperTime resource dispositions, D29 physical correspondence, and separate Geometry tensor correspondence. '
            'The independently attributed scientific and nonvacuity reviews bind exact statements, models and premises. Current source and correspondence review preserves original scientific roles, assumptions, equations, fragments and bibliography. '
            f'The installed native draft build and its exact reopened source, label, citation and PDF evidence passed for {inspected["draft_page_count"]} pages. The final all-page family review remains assigned to TASK-030 by the original plan. '
            'The exact accepted solver/reviewer/senior chain and separate originating implementer preserve one canonical home per shared definition and add no source law.'
        ),
    }
    args = ['--expect-revision', str(identity['revision']), '--expect-sha256', identity['sha256'], '--input', '-']
    evidence, evidence_receipt = invoke(['record-evidence', PLAN, UNIT, *args], 'r481-evidence', report)
    assert evidence['plan']['revision'] == 481 and evidence['plan']['canonical_committed']
    identity = evidence['plan']
    args = ['--expect-revision', str(identity['revision']), '--expect-sha256', identity['sha256'], '--input', '-']
    after, completion_receipt = invoke(['update-task', PLAN, UNIT, *args], 'r482-completion', {
        'patch': {'status': 'completed'}, 'confirmed': True, 'authority_basis': authority,
        'summary': 'Complete original TASK-015 after exact current formal, correspondence, and qualified draft evidence and verification.'})
    assert after['plan']['revision'] == 482 and after['plan']['canonical_committed']
    shown, shown_ref = invoke(['show', PLAN], 'r482-show')
    validated, validated_ref = invoke(['validate', PLAN], 'r482-validate')
    plan = shown['data']['canonical']
    assert plan['revision'] == 482 and plan['status'] == 'in_progress' and validated['data']['status'] == 'pass'
    assert len(plan['requirements']) == 33 and len(plan['tasks']) == 34
    assert plan['scope'] == canonical['scope']
    assert sum(row['status'] == 'completed' for row in plan['tasks']) == 15
    statuses = {row['task_id']: row['status'] for row in plan['tasks']}
    assert statuses[UNIT] == 'completed' and statuses['TASK-016'] == 'planned'
    assert shown['plan']['projection_status'] == shown['plan']['index_status'] == 'current'
    print(json.dumps({'plan': shown['plan'], 'task': head, 'evidence': evidence_receipt,
                      'completion': completion_receipt, 'show': shown_ref, 'validate': validated_ref}), flush=True)

if __name__ == '__main__':
    record(exact(*sys.argv[1:]))
