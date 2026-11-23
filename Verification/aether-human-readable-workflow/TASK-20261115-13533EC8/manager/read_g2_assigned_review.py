"""Render the caller's exact review binding without other Task contents."""
import argparse
import hashlib
import json
from pathlib import Path


def reopen(record):
    path = Path(record['path'])
    if path.is_absolute() or '..' in path.parts or path.as_posix() != record['path']:
        raise ValueError('Review input path is not exact and project-relative')
    data = path.read_bytes()
    if hashlib.sha256(data).hexdigest() != record['sha256']:
        raise ValueError('Review input differs from the assigned digest')


parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('task_file')
parser.add_argument('assignment')
parser.add_argument('actor')
arguments = parser.parse_args()
path = Path(arguments.task_file)
assert path.parts[0] == 'Tasks' and path.name == 'task.json' and len(path.parts) == 3
task = json.loads(path.read_bytes())
orchestration = task['orchestration']
own = orchestration['assignments'][arguments.assignment]
assert own['function'] in ('solver', 'reviewer', 'worker')
assert own['native_id'] == arguments.actor
assert own['generation'] == orchestration['generation']
assert own['baseline'] == orchestration['subtasks'][own['subtask_id']]['digest']
assert orchestration['stage'] == 'active'
for item in own['context']:
    reopen(item)
role = own['role']
for file_key, hash_key in (('agents_path', 'agents_sha256'), ('role_path', 'role_sha256')):
    reopen({'path': role[file_key], 'sha256': role[hash_key]})
selection = ('assignment_id', 'native_id', 'function', 'subtask_id', 'round', 'baseline',
             'generation', 'state', 'role_reads', 'native_receipt', 'context', 'fit', 'role')
print(json.dumps({
    'task_id': task['task_id'], 'revision': task['revision'],
    'execution': orchestration['execution_id'], 'binding': {key: own[key] for key in selection},
}))
