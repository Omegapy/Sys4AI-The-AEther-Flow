"""Run the two frozen compatibility probes under one admitted native worker."""

import json
import os
from pathlib import Path
from stat import S_IMODE
import subprocess
import sys

from coordinate_g3 import HERE, owner


def protected_stamp(path):
    candidate = Path(path)
    if not candidate.exists() and not candidate.is_symlink():
        return {'expected': 'absent'}
    assert candidate.is_file() and candidate.stat().st_nlink == 1
    assert not any(node.is_symlink() for node in (candidate, *candidate.parents))
    info = candidate.stat()
    return {**owner.ref(candidate), 'bytes': info.st_size, 'mode': S_IMODE(info.st_mode)}


def checkpoint(scope, binding, lease, phase):
    board = lease['board']
    args = [*owner.COLLABORATE, '--task-path', binding['task_path'], '--assignment', binding['assignment'],
            '--actor', binding['actor'], '--execution', binding['execution'], '--generation',
            str(binding['generation']), '--policy-path', board['path'], '--policy-sha256', board['sha256'],
            'digest', '--unread', '--items', '20']
    process = subprocess.run(args, capture_output=True, text=True, timeout=120)
    assert process.returncode == 0 and not process.stderr
    response = json.loads(process.stdout)
    assert not response['items'] and all(response[k] == 0 for k in ('returned', 'remaining', 'offset', 'total'))
    seen = owner.ref(binding['task_path'])
    assert seen == lease['task']
    return owner.write(scope / f'board-{phase}.json', {
        'phase': phase, 'binding': binding, 'policy': board, 'baseline': lease['baseline'], 'round': lease['round'],
        'task_revision': lease['revision'], 'task_sha256': seen['sha256'], 'argv': args, 'exit': process.returncode,
        'stdout': process.stdout, 'stderr': process.stderr, 'board_output': response,
        'task_readback_sha256': seen['sha256'],
    })


def run(release, sha):
    selection = owner.ref(release)
    assert selection['sha256'] == sha
    lease = owner.read(release)
    binding = lease['binding']
    task = owner.current()
    actor = task['orchestration']['assignments'][binding['assignment']]
    assert (task['revision'], owner.ref(owner.TASK_PATH)) == (lease['revision'], lease['task'])
    assert (actor['state'], actor['native_id']) == ('active', binding['actor'])
    assert actor['role_reads'] and (actor['baseline'], actor['round']) == (lease['baseline'], lease['round'])
    assert binding == {'task_path': str(owner.TASK_PATH), 'assignment': lease['assignment'], 'actor': actor['native_id'],
                       'execution': owner.EXECUTION, 'generation': owner.GENERATION}
    assert lease['board'] in actor['context'] and owner.ref(lease['board']['path']) == lease['board']
    contract = lease['contract']
    assert contract in actor['context'] and owner.ref(contract['path']) == contract
    expected = owner.read(contract['path'])
    assert all(owner.ref(item['path']) == item for item in expected['exact_reads'])
    scope = Path(lease['write_scope'])
    assert scope == owner.worker_area(binding['assignment'])
    scope.mkdir(exist_ok=True)
    scratch = scope / 'temporary'
    scratch.mkdir(mode=0o700)
    env = {**os.environ, 'PYTHONPATH': f'tools/physics:{HERE}', 'TMPDIR': str(scratch.resolve())}
    checks = [checkpoint(scope, binding, lease, phase) for phase in
              ('before-start', 'before-shared-interface', 'before-candidate')]
    before = {path: protected_stamp(path) for path in expected['protected_paths']}
    selected = owner.read(expected['candidate']['path'])
    prototype = Path(expected['candidate']['path']).parent / 'prototype'
    for path, image in selected['postimages'].items():
        assert owner.ref(image['path'])['sha256'] == image['sha256']
        assert Path(image['path']).stat().st_size == image['bytes']
        if path in selected['guarded_targets']:
            assert owner.ref(prototype / path)['sha256'] == image['sha256']
    for path, image in selected['provider_preimages'].items():
        live = before[path]
        if image.get('expected') == 'absent':
            assert live == {'expected': 'absent'}
        else:
            assert all(live[key] == image[key] for key in ('sha256', 'bytes', 'mode'))
    transition = subprocess.run(expected['transition_argv'], env=env, capture_output=True, text=True, timeout=180)
    log = scope / 'transition.jsonl'
    with log.open('x', encoding='utf-8') as result:
        result.write(transition.stdout)
    if transition.returncode:
        (scope / 'transition-stderr.txt').write_text(transition.stderr, encoding='utf-8')
        raise RuntimeError('The confined transition qualification refused.')
    assert not transition.stderr
    transition_ref = owner.ref(log)
    trials = owner.read(log)
    assert trials['passed'] == expected['transition_controls']
    assert owner.ref(owner.TASK_PATH) == lease['task']
    readers = subprocess.run([*expected['reader_argv'], str(scope)], env=env, capture_output=True, text=True, timeout=500)
    if readers.returncode:
        (scope / 'reader-launch-stderr.txt').write_text(readers.stderr, encoding='utf-8')
        raise RuntimeError('The confined Collaboration, Physics or Project App reader refused.')
    assert not readers.stderr
    records = scope / 'readers-publication-run.jsonl'
    readback = json.loads(records.read_text().splitlines()[-1])
    assert readback['result'] == 'passed' and readback['candidate'] == expected['candidate']['sha256']
    assert (readback['exact_reopened_retained_subtasks'], readback['archived_result_count'],
            readback['app_continue_revision'], readback['app_raw_show_refusal']) == (88, 112, 3249, 'owner_output_limit')
    readers_ref = owner.ref(records)
    after = {path: protected_stamp(path) for path in expected['protected_paths']}
    assert before == after and owner.ref(owner.TASK_PATH) == lease['task']
    checks.append(checkpoint(scope, binding, lease, 'before-final-handoff'))
    summary = owner.write(scope / 'verification.json', {
        'result': 'passed', 'task': lease['task'], 'revision': lease['revision'], 'candidate': expected['candidate'],
        'actor': binding['actor'], 'binding': binding, 'baseline': lease['baseline'], 'round': lease['round'],
        'transition': transition_ref, 'readers': readers_ref, 'checkpoints': checks,
        'protected_before': before, 'protected_after': after, 'operative_release': selection,
    })
    returned = owner.write(scope / 'result.json', {
        'task': owner.TASK, 'assignment': binding['assignment'], 'generation': binding['generation'],
        'baseline': lease['baseline'], 'round': lease['round'], 'changes': [transition_ref, readers_ref, summary],
        'checks': checks, 'limitations': [
            'The transition used a confined Task snapshot and an actual publisher journal emitter with isolated fixture outputs.',
            'The current local publication and any canonical Task transition require their own admitted owner under the approved plan.',
        ],
    })
    print(json.dumps({'result': returned, 'verification': summary}), flush=True)


if __name__ == '__main__':
    run(*sys.argv[1:])
