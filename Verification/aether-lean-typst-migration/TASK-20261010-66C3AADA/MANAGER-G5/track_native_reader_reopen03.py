"""Apply the finite dependency-ordered lifecycle correction through the owner."""
from operate import ROOT, BASE, state
from track_progress import CMD, PLAN, AUTH
import hashlib
import json
import subprocess
import time

def capture(name, args, payload=None):
    started = time.monotonic()
    run = subprocess.run(args, input=json.dumps(payload) if payload is not None else None,
                         capture_output=True, text=True)
    result = {'argv': args, 'payload': payload, 'returncode': run.returncode,
              'duration_seconds': time.monotonic() - started,
              'stdout': run.stdout, 'stderr': run.stderr}
    with (BASE / name).open('x') as handle:
        json.dump(result, handle, indent=2)
        handle.write('\n')
    parsed = json.loads(run.stdout)
    assert run.returncode == 0 and parsed['status'] == 'ok', result
    return parsed

assert state()['revision'] == 891
sequence = [('TASK-015', 'in_progress', 'blocked')]
for unit in ['TASK-014', 'TASK-013', 'TASK-012', 'TASK-009', 'TASK-011']:
    sequence.extend([(unit, 'completed', 'in_progress'), (unit, 'in_progress', 'blocked')])
sequence.append(('TASK-008', 'completed', 'in_progress'))
reasons = {
 'TASK-015': 'Foundations input freeze awaits the current formal adapter and genuine originating-owner refresh of accepted pilot and corpus references; no scientific worker is dispatched.',
 'TASK-014': 'The exact accepted G06/G07 inventory references require genuine current corpus-owner disposition after the affected pilot record successors; all inventory and review evidence is preserved.',
 'TASK-013': 'Current scientific delivery depends on genuinely refreshed pilot result, correspondence and adapter-bound formal evidence; retained native builds and pages remain exact historical evidence.',
 'TASK-012': 'Current pilot result and correspondence bindings await original PROJECTOR owner refresh after the reviewed adapter change; mathematical source and prior acceptance evidence are preserved.',
 'TASK-009': 'The adapter-bound environment, target, formal record and originating team evidence require genuine current-owner refresh after the bounded reader correction; both proved identities and actual negative evidence are preserved.',
 'TASK-011': 'The native delivery owner and distinct consumer require current dependency applicability after the Native engineering successor; unchanged native qualification and delivery evidence are retained subject to genuine readers.',
}
for number, (unit, before, after) in enumerate(sequence, 1):
    prefix = 'native-reader-r9-plan-ordered-%02d' % number
    shown = capture(prefix + '-before.json', CMD + ['show', PLAN])
    plan = shown['data']['canonical']
    assert plan['revision'] == 257 + number and plan['status'] == 'in_progress'
    task = next(row for row in plan['tasks'] if row['task_id'] == unit)
    assert task['status'] == before
    patch = {'status': after}
    if after == 'blocked':
        patch['blocker_reason'] = reasons[unit]
    summary = (reasons[unit] if after == 'blocked' else
               'Reopen the affected original unit for current-source acceptance within the authorized migration. Preserve every original criterion, dependency, passed evidence and complete history; this transition adds no implementation authority or native rerun.')
    payload = {'patch': patch, 'summary': summary, 'authority_basis': AUTH, 'confirmed': True}
    receipt = capture(prefix + '-execution.json', CMD + ['update-task', PLAN, unit,
        '--expect-revision', str(plan['revision']), '--expect-sha256', shown['plan']['sha256'],
        '--input', '-'], payload)
    current = capture(prefix + '-after.json', CMD + ['show', PLAN])
    capture(prefix + '-validation.json', CMD + ['validate', PLAN])
    assert current['plan']['revision'] == plan['revision'] + 1
    assert next(row for row in current['data']['canonical']['tasks'] if row['task_id'] == unit)['status'] == after
    print(json.dumps({'unit': unit, 'status': after, 'revision': current['plan']['revision'],
                      'sha256': current['plan']['sha256'], 'validation': current['plan']['validation_status']}), flush=True)
assert state()['revision'] == 891
