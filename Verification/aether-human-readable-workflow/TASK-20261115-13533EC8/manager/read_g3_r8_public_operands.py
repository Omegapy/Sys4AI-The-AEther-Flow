"""Read the exact public operands using the round-eight reconstruction lease."""

from hashlib import sha256
import json
from pathlib import Path
import sys

from capture_g3_family_review_admission import EXECUTION, GENERATION, TASK, TASK_PATH, confined
from read_g3_r5_public_operands import public_metadata, read_package


def select(assignment, actor, capture_path, position):
    path = confined(TASK_PATH)
    raw = path.read_bytes()
    task = json.loads(raw)
    state = task['orchestration']
    own = state['assignments'][assignment]
    assert (task['task_id'], task['status'], state['execution_id'], state['generation']) == (TASK, 'open', EXECUTION, GENERATION)
    assert own['native_id'] == actor and own['state'] == state['stage'] == 'active'
    assert (own['function'], own['subtask_id'], own['round']) == ('solver', 'FAMILY-INDEPENDENT-REVIEW', 8)
    assert own['role_reads']
    fit = own['fit']
    scope, = fit['writes']
    assert Path(capture_path).parent == Path(scope) / 'candidate-r8'
    capture_file = confined(capture_path)
    assert capture_file.is_file() and capture_file.stat().st_nlink == 1
    capture = json.loads(capture_file.read_bytes())
    binding = {'task_path': TASK_PATH, 'assignment': assignment, 'actor': actor, 'execution': EXECUTION, 'generation': GENERATION}
    assert (capture['binding'], capture['revision'], capture['baseline'], capture['round']) == (
        binding, task['revision'], own['baseline'], own['round'])
    assert capture['read_grants'] == fit['reads'] and capture['write_grants'] == fit['writes']
    assert capture['admission']['sha256'] == sha256(raw).hexdigest()
    roster = capture['roster']
    assert roster in own['context']
    packages = public_metadata(roster, fit['reads'])['rows']
    assert len(packages) == 9 and [row['package'] for row in packages] == capture['packages']
    index = int(position)
    assert 1 <= index <= len(packages)
    work = packages[index - 1]
    assert work['package'] in own['context']
    selected = read_package(work['work_id'], work['package'], fit['reads'])
    assert raw == path.read_bytes()
    return {'position': index, 'work_id': work['work_id'], **selected}


if __name__ == '__main__':
    print(json.dumps(select(*sys.argv[1:])))
