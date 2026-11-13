"""Capture current Geometry material through the installed board owner."""

import json
import subprocess
import sys

from prepare_geometry import PLAN, SID, load
from task_operations import ACTOR, ASSIGNMENT, MANAGER, ROOT, TASK, artifact, encoded, keep, read, ref, state


def preserve(name, value):
    raw = encoded(value)
    path = MANAGER / name
    if path.exists():
        previous = ref(path)
        assert read(previous) == raw
        return previous
    return keep(name, raw)


def capture(phase, assessments=None, *, subtask=SID):
    current, task, plan = state(), ref(TASK), ref(PLAN)
    orchestration = current['orchestration']
    registered = [artifact(current, artifact_id) for artifact_id in orchestration['artifacts']
                  if artifact_id.startswith(f'G6-POLICY-{subtask}')]
    policy, = [item for item in orchestration['subtasks'][subtask]['baseline']['inputs'] if item in registered]
    command = [sys.executable, '-B', '.agents/skills/collaborate/scripts/collaborate.py', '--project-root', str(ROOT),
               '--task-path', task['path'], '--assignment', ASSIGNMENT, '--actor', ACTOR,
               '--execution', current['orchestration']['execution_id'], '--generation', '6',
               '--policy-path', policy['path'], '--policy-sha256', policy['sha256']]
    stem = f'{subtask.lower()}-{phase}-r{current["revision"]}'

    def run(arguments):
        result = subprocess.run(command + arguments, cwd=ROOT, capture_output=True, check=False)
        assert result.returncode == 0 and not result.stderr, (arguments, result.stdout[-3000:], result.stderr[-3000:])
        return json.loads(result.stdout)

    pages, items = [], []
    while True:
        page = run(['digest', '--subtask', subtask, '--items', '20', '--offset', str(len(items))])
        assert page['version'] == 1 and page['returned'] == len(page['items'])
        pages.append(page)
        items.extend(page['items'])
        if not page['remaining']:
            assert len(items) == page['total']
            break
        assert page['returned'] > 0
    assert len({x['checkpoint'] for x in pages}) == 1
    for item in items:
        read(item['source'])
    selected_ids = [item['message']['message_id'] for item in items]
    material = [item['source'] for item in items if item['message']['material']]
    result = None
    payload = {'operation_id': stem.replace('-', '_'), 'selected_ids': selected_ids}
    if assessments is not None:
        assessment_request = preserve(stem + '-assessment-request.json', {'subtask': subtask, 'assessments': assessments})
        result = run(['assess', '--payload-file', assessment_request['path']])
        assert result['subtask'] == subtask and result['assessments'] == assessments
        payload['assessments'] = assessments
    snapshot_request = preserve(stem + '-snapshot-request.json', payload)
    snapshot = run(['snapshot', '--payload-file', snapshot_request['path']])
    body = load(snapshot)['payload']
    assert (body['assignment'], body['policy_sha256'], body['included'], body['omitted_visible']) == (ASSIGNMENT, policy['sha256'], len(items), 0)
    assert [row['message_id'] for row in body['selected']] == selected_ids
    assert ref(TASK) == task and ref(PLAN) == plan
    return preserve(stem + '-board.json', {'task': task, 'plan': plan, 'policy': policy,
                'snapshot': snapshot, 'request': snapshot_request, 'digests': pages, 'material': material,
                'assessment': result, 'exact_message_sources': [row['source'] for row in items]})


if __name__ == '__main__':
    assessments = json.load(sys.stdin) if len(sys.argv) == 3 and sys.argv[2] == '--assess' else None
    print(json.dumps(capture(sys.argv[1], assessments)))
