"""Capture held family review admission and expose only the assigned operands."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys


TASK = 'TASK-20261115-13533EC8'
EXECUTION = 'EXEC-20261115-1065D00E-R2'
GENERATION = 3
TASK_PATH = 'Tasks/Task-ther-flow-human-readable-research-workflow-plan-20261115-106-2026-11-15--13533EC8/task.json'
SID = 'FAMILY-INDEPENDENT-REVIEW'
FAMILY_ROSTER_PREFIX = 'edition-family-review-roster-'
ASSIGNMENTS = {
    'family-reconstruct-math': 'reconstruction',
    'family-reconstruct-physics': 'reconstruction',
    'family-fidelity-math': 'fidelity',
    'family-fidelity-physics': 'fidelity',
}


def under(path, grant):
    return path == grant or path.startswith(grant.rstrip('/') + '/')


def confined(name):
    path = Path(name)
    assert path.as_posix() == name and not path.is_absolute() and '..' not in path.parts
    assert not any(part.is_symlink() for part in (path, *path.parents))
    return path


def read_source(source, grants):
    name = source['path']
    assert any(under(name, scope) for scope in grants)
    path = confined(name)
    assert path.is_file() and path.stat().st_nlink == 1
    data = path.read_bytes()
    assert hashlib.sha256(data).hexdigest() == source['sha256']
    return data


def capture(task_path, assignment, actor, dispatch_paths):
    assert task_path == TASK_PATH
    path = confined(task_path)
    function = ASSIGNMENTS[assignment]
    raw = path.read_bytes()
    task = json.loads(raw)
    state = task['orchestration']
    assert (task['task_id'], state['execution_id'], state['generation']) == (TASK, EXECUTION, GENERATION)
    own = state['assignments'][assignment]
    selected = state['subtasks'][SID]
    assert own['native_id'] == actor and own['subtask_id'] == SID
    assert (own['baseline'], own['round']) == (selected['digest'], selected['round'])
    assert own['state'] == state['stage'] == 'active' and own['role_reads']
    assert own['function'] == ('solver' if function == 'reconstruction' else 'reviewer')
    grants = own['fit']['reads']
    assert any(under(task_path, grant) for grant in grants)
    for source in own['context']:
        read_source(source, grants)

    bound_artifacts = {
        (path.parent / entry['path']).as_posix(): entry for identity, entry in state['artifacts'].items()
        if identity.startswith(FAMILY_ROSTER_PREFIX) and entry['assignment_id'] == state['manager_id']
        and entry['generation'] == GENERATION
    }
    roster, = [row for row in own['context'] if row['path'] in bound_artifacts]
    assert roster in selected['baseline']['inputs'] and roster['sha256'] == bound_artifacts[roster['path']]['sha256']
    value = json.loads(read_source(roster, grants))
    assert value['schema_version'] == 1 and value['kind'] == 'edition_family_package_roster'
    packages = [row['package'] for row in value['rows']]
    assert len(packages) == 9 == len({row['path'] for row in packages})
    assert [ref for ref in own['context'] if ref in packages] == packages
    assert len(dispatch_paths) == 9 == len(set(dispatch_paths))
    bound = {'task_path': task_path, 'assignment': assignment, 'actor': actor,
             'execution': EXECUTION, 'generation': GENERATION}

    saved_dispatches = []
    for name, package in zip(dispatch_paths, packages, strict=True):
        registered, = [event for event in state['events']
                       if event['kind'] == 'artifact.register' and event['generation'] == GENERATION
                       and event['data']['assignment_id'] == state['manager_id']
                       and event['data']['source_path'] == name]
        item = state['artifacts'][registered['data']['artifact_id']]
        source = {'path': name, 'sha256': item['sha256']}
        dispatch = json.loads(read_source(source, grants))
        assert (dispatch['schema_version'], dispatch['kind']) == (1, 'edition_review_dispatch')
        assert dispatch['package'] == package and dispatch['reviewer'] == bound
        assert dispatch['declared_context'] == json.loads(read_source(package, grants))['declared_context']
        assert dispatch['function'] == function and dispatch['inputs'] == own['context']
        assert all(dispatch[key] == own[key] for key in ('baseline', 'round', 'native_receipt'))
        if function == 'reconstruction':
            assert dispatch['context_mode'] == 'empty_native_start'
        roster_observation = json.loads(read_source(dispatch['roster'], grants))
        assert roster_observation['tool'] == 'collaboration.list_agents'
        assert any(row['agent_name'] == actor and row['agent_status'] == 'running'
                   for row in roster_observation['result']['agents'])
        observed = [event for event in state['events']
                    if event['kind'] == 'assignment.observe' and event['generation'] == GENERATION
                    and event['revision'] < registered['revision']
                    and event['data']['assignment_id'] == assignment
                    and event['data']['receipt'] == roster_observation]
        assert observed
        saved_dispatches.append(source)

    shown = subprocess.run([sys.executable, '-B', '.agents/skills/agent-task/scripts/task_state.py',
                            '--project-root', '.', 'show', TASK],
                           capture_output=True, check=True, timeout=120, text=True)
    receipt = json.loads(shown.stdout)
    assert receipt['status'] == 'ok' and receipt['task'] == task and path.read_bytes() == raw
    scope = path.parent / 'artifacts/orchestration/work' / assignment
    assert own['fit']['writes'] == [scope.as_posix()]
    destination = confined((scope / f"candidate-r{own['round']}" / 'admission.json').as_posix())
    destination.parent.mkdir(parents=True, exist_ok=True)
    if destination.exists():
        assert destination.read_bytes() == raw
    else:
        with destination.open('xb') as output:
            os.fchmod(output.fileno(), 0o600)
            output.write(raw)
    return {'binding': bound, 'revision': task['revision'], 'baseline': own['baseline'],
            'round': own['round'], 'role_reads': own['role_reads'], 'roster': roster,
            'packages': packages, 'dispatches': saved_dispatches,
            'admission': {'path': destination.as_posix(), 'sha256': hashlib.sha256(raw).hexdigest()}}


if __name__ == '__main__':
    task_path, assignment, actor, *dispatch_paths = sys.argv[1:]
    print(json.dumps(capture(task_path, assignment, actor, dispatch_paths)))
