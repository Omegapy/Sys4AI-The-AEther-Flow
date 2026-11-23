"""Reopen the revised Comprehensive build with separate actual observations."""

from hashlib import sha256
import json
import subprocess
import sys

from edition_delivery import _keep
from source_records import ROOT, local_path, reference, safe_relative


def current(task_ref):
    path = local_path(ROOT / safe_relative(task_ref['path']), regular=True)
    raw = path.read_bytes()
    assert sha256(raw).hexdigest() == task_ref['sha256']
    return json.loads(raw)


def run(release_ref, task_ref, binding):
    task = current(task_ref)
    state = task['orchestration']
    assignment = state['assignments'][binding['assignment']]
    assert (task['status'], state['stage']) == ('open', 'active')
    assert assignment['state'] == 'active' and assignment['role_reads']
    assert (binding['actor'], binding['execution'], binding['generation']) == (
        assignment['native_id'], state['execution_id'], state['generation'])
    assert binding['task_path'] == task_ref['path']
    reads = assignment['fit']['reads']
    release = json.loads(reference(release_ref, reads).read_bytes())
    assert (release['binding'], release['task'], release['revision']) == (binding, task_ref, task['revision'])
    assert (release['baseline'], release['round']) == (assignment['baseline'], assignment['round'])
    assert assignment['fit']['writes'] == [release['workspace']]
    scope = local_path(ROOT / safe_relative(release['workspace']))
    assert all(item in assignment['context'] for item in (release['board'], release['operator'], *release['inputs']))
    policy = release['board']
    reference(policy, reads)
    argv = [
        sys.executable, '-B', '.agents/skills/collaborate/scripts/collaborate.py',
        '--project-root', str(ROOT), '--task-path', binding['task_path'], '--assignment', binding['assignment'],
        '--actor', binding['actor'], '--execution', binding['execution'], '--generation', str(binding['generation']),
        '--policy-path', policy['path'], '--policy-sha256', policy['sha256'], 'digest', '--unread', '--items', '20',
    ]

    def board(phase):
        assert current(task_ref) == task
        readback = subprocess.run(argv, cwd=ROOT, capture_output=True, text=True, timeout=180)
        assert current(task_ref) == task
        value = json.loads(readback.stdout) if readback.stdout else None
        selected = _keep(scope / 'notation-r2' / f'board-{phase}.json', {
            'phase': phase, 'binding': binding, 'policy': policy, 'baseline': assignment['baseline'],
            'round': assignment['round'], 'task_revision': task['revision'], 'task_sha256': task_ref['sha256'],
            'task_readback_sha256': task_ref['sha256'], 'argv': argv, 'exit': readback.returncode,
            'stdout': readback.stdout, 'stderr': readback.stderr, 'board_output': value,
        })
        print(json.dumps({'board': selected, 'phase': phase, 'exit': readback.returncode}), flush=True)
        assert readback.returncode == 0 and value is not None and value['total'] == 0, selected
        return selected

    before = [board(phase) for phase in ('before-start', 'before-shared-interface', 'before-candidate')]
    operator = reference(release['operator'], reads)
    command = [sys.executable, '-B', str(operator), 'run', json.dumps(binding, separators=(',', ':')),
               *[json.dumps(item, separators=(',', ':')) for item in release['inputs']]]
    executed = subprocess.run(command, cwd=ROOT, capture_output=True, text=True)
    assert current(task_ref) == task
    try:
        outcomes = [json.loads(line) for line in executed.stdout.splitlines() if line.strip()]
    except json.JSONDecodeError:
        outcomes = []
    observed = _keep(scope / 'notation-r2/build-operator-result.json', {
        'binding': binding, 'baseline': assignment['baseline'], 'task_revision': task['revision'],
        'task_sha256': task_ref['sha256'], 'task_readback_sha256': task_ref['sha256'],
        'inputs': release['inputs'], 'command': command, 'exit': executed.returncode,
        'stdout': executed.stdout, 'stderr': executed.stderr, 'outcomes': outcomes,
    })
    if executed.returncode or not outcomes:
        return {'observed': observed, 'checkpoint_before_hold': before, 'outcomes': outcomes}, executed.returncode or 78
    final = board('before-final-handoff')
    return {'observed': observed, 'checkpoints': [*before, final], 'outcome': outcomes[-1]}, 0


if __name__ == '__main__':
    selected, task, binding = map(json.loads, sys.argv[1:])
    evidence, code = run(selected, task, binding)
    print(json.dumps(evidence), flush=True)
    raise SystemExit(code)
