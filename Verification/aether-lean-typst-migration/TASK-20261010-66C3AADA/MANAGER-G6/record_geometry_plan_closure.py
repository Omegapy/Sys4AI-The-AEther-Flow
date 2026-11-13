"""Report verified Geometry results through the managed Plan owner."""

import json
import subprocess
import sys

from prepare_geometry import PLAN, SID, UNIT, load
from task_operations import MANAGER, ROOT, TASK, encoded, keep, ref, state


PLAN_ID = 'PLAN-20261010-626FC890'
OWNER = ROOT / '.agents/skills/to-implementation-plan/scripts/plan_state.py'
AUTHORITY = ('The user explicitly resumed the full original migration from the exact r1838 checkpoint. '
             'The confirmed generation 6 manager records verified TASK-016 through the installed managed Plan owner.')


def owner(operation, *arguments, payload=None, receipt_label='geometry'):
    current = load(ref(PLAN))
    revision = current['revision']
    argv = [sys.executable, '-B', str(OWNER), '--project-root', str(ROOT), operation, PLAN_ID, *arguments]
    if payload is not None:
        argv.extend(('--expect-revision', str(revision), '--expect-sha256', ref(PLAN)['sha256'], '--input', '-'))
    prefix = f'{receipt_label}-plan-{operation}-r{revision}'
    attempt = 1
    while (MANAGER / f'{prefix}-attempt{attempt}-request.json').exists():
        attempt += 1
    prefix = f'{prefix}-attempt{attempt}'
    request = keep(f'{prefix}-request.json', encoded({'argv': argv, 'payload': payload}))
    run = subprocess.run(argv, cwd=ROOT, input=None if payload is None else encoded(payload), capture_output=True)
    response = keep(f'{prefix}-stdout.json', run.stdout)
    stderr = keep(f'{prefix}-stderr', run.stderr)
    terminal = keep(f'{prefix}-terminal.json', encoded({'request': request, 'response': response, 'stderr': stderr, 'exit': run.returncode}))
    parsed = load(response)
    assert run.returncode == 0 and parsed['status'] == 'ok' and not parsed['errors'], (terminal, parsed.get('recovery_required'))
    print(json.dumps({'plan_operation': operation, 'plan': parsed['plan'], 'terminal': terminal}), flush=True)
    return parsed, terminal


def close(verification_ref):
    task = state()
    head = ref(TASK)
    o = task['orchestration']
    assert task['status'] == 'open' and o['stage'] == 'active'
    verified = o['subtasks'][SID]['verified'][-1]
    assert verification_ref in verified['inspection'] and verified['subtask_id'] == SID
    assert o['results'][verified['result_id']]['assignment_id'] == 'G6-GEOMETRY-IMPL'
    facts = load(verification_ref)
    assert facts['status'] == 'verified_exact_current_Geometry_source_formal_correspondence_and_native_draft'
    assert facts['all_owned_processes_stopped'] and not facts['material_threads']
    assert facts['current_new_theorems'] + facts['named_candidate_theorem_duties'] == 36
    obligation = facts['public_obligation']
    if obligation:
        assert facts['current_new_theorems'] == 0 and len(obligation['named_declarations']) == 7
        assert obligation['public_acceptance'] == 'unverified'
        formal_result = ('The exact G05T covariant, first-slot raising and mixed-projector declarations passed qualified compilation, '
                         'clean kernel replay, target comparison, axiom audit and independent scientific and nonvacuity review. '
                         'The originating public validation and the narrower comparison-reuse diagnostic reached 300 seconds. '
                         'The seven named declarations retain an individually unresolved public acceptance obligation and its exact supporting argument and receipts. ')
    else:
        assert facts['current_new_theorems'] == 7
        formal_result = ('The installed bounded public producer accepted the seven exact covariant, first-slot raising and mixed-projector theorems '
                         'for G05T after qualified compilation, clean kernel replay, target comparison, axiom audit and independent scientific and nonvacuity review. ')

    current = load(ref(PLAN))
    assert current['status'] == 'in_progress' and len(current['requirements']) == 33 and len(current['tasks']) == 34
    unit = next(u for u in current['tasks'] if u['task_id'] == UNIT)
    assert current['revision'] in (487, 488, 489)
    locator = f'{verification_ref["path"]} SHA-256 {verification_ref["sha256"]}; {head["path"]} SHA-256 {head["sha256"]}'
    if current['revision'] == 487:
        assert unit['status'] == 'in_progress'
        response, _ = owner('record-evidence', UNIT, payload={
            'evidence_type': 'inspection', 'result_status': 'passed', 'verification_level': 'runtime_observed',
            'observation_source': 'agent', 'authority_basis': AUTHORITY,
            'summary': 'Record exact current Geometry formal, source correspondence and qualified native draft verification.',
            'description': 'Exact criteria ' + ' | '.join(unit['acceptance_criteria']) +
                           '. Planned verification ' + ' | '.join(unit['verification_steps']),
            'locator_or_command': locator,
            'observed_result': (
                'Direct inspection covers all 70 frozen claims, 43 distinct home duties, 25 dependency reuse edges, 67 original source occurrence claims and 34 source view groups. '
                + formal_result + 'The selected other local candidates have their exact compile/replay evidence, typed semantic requirements and individual mathematical correspondence duties with retained arguments. Curvature.ordered is a definition. '
                'The installed eight-page native Geometry draft and all eight previews match the checked senior synthesis. Direct source review preserves the 77 native labels, 36 original equation labels, four citations, source-scope distinctions and applicable scientific conventions. '
                'The distinct current solvers, mapped reviewers, senior and implementer completed and were reconciled. Final all-page family review is TASK-030, with canonical cutover in TASK-031.'),
        })
        assert response['plan']['revision'] == 488 and response['plan']['canonical_committed']
        current = load(ref(PLAN))
        unit = next(u for u in current['tasks'] if u['task_id'] == UNIT)
    if current['revision'] == 488:
        assert unit['status'] == 'in_progress' and locator in unit['evidence'][-1]['locator_or_command']
        response, _ = owner('update-task', UNIT, payload={
            'patch': {'status': 'completed'}, 'confirmed': True, 'authority_basis': AUTHORITY,
            'summary': 'Complete original TASK-016 after the exact Geometry proof dispositions, source correspondence and qualified native draft were verified.',
        })
        assert response['plan']['revision'] == 489 and response['plan']['canonical_committed']
    shown, shown_ref = owner('show')
    validated, validated_ref = owner('validate')
    result = shown['data']['canonical']
    units = {u['task_id']: u for u in result['tasks']}
    assert result['revision'] == 489 and result['status'] == 'in_progress' and validated['data']['status'] == 'pass'
    assert shown['plan']['projection_status'] == shown['plan']['index_status'] == 'current'
    assert result['scope'] == current['scope'] and len(result['requirements']) == 33 and len(units) == 34
    assert sum(u['status'] == 'completed' for u in units.values()) == 16
    assert units[UNIT]['status'] == 'completed' and units['TASK-017']['status'] == 'planned'
    assert ref(TASK) == head
    outcome = keep('geometry-managed-plan-closure-r489.json', encoded({
        'plan': ref(PLAN), 'plan_revision': 489, 'task': head, 'task_revision': task['revision'], 'verification': verification_ref,
        'show': shown_ref, 'validation': validated_ref, 'unit': UNIT, 'units_complete': 16, 'units_total': 34,
    }))
    print(json.dumps({'geometry_plan_completed': outcome}), flush=True)


if __name__ == '__main__':
    close({'path': sys.argv[1], 'sha256': sys.argv[2]})
