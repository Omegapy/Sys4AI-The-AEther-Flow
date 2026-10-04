"""Focused synthetic cross-Task reservation checks; no live receipts claimed."""
import copy
import json
import sys
from pathlib import Path
root = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(root / '.agents/skills/agent-task/tests'))
from test_orchestration_state import OrchestrationTests, task_state
f = OrchestrationTests()
f.setUp()
results = []
try:
    f.define()
    other = copy.deepcopy(f.state)
    other['task_id'] = 'TASK-20261002-AAAAAAAA'
    other['status'] = 'completed'
    other['orchestration']['stage'] = 'finished'
    other['orchestration']['assignments']['manager1']['fit']['writes'] = ['output']
    event = {'event_id': 'terminal-owner-regression', 'actor': f.actor,
             'execution_id': f.exec_id, 'generation': 1,
             'kind': 'assignment.reserve', 'data': f.assignment_data('worker1', 'worker')}
    def check(label, value, reject):
        try:
            task_state.orch.apply(f.state, event, f.root, f.folder, [value])
        except task_state.orch.OrchestrationError as exc:
            assert reject and exc.code == 'ORCH_WRITE_OVERLAP', (label, exc)
        else:
            assert not reject, label
        results.append({'check': label, 'passed': True})
    check('completed finished v1 historical manager does not retain write lease', other, False)
    modified = copy.deepcopy(other)
    modified['status'] = 'open'
    check('nonterminal manager still blocks overlap', modified, True)
    modified = copy.deepcopy(other)
    modified['orchestration']['stage'] = 'active'
    check('unfinished manager still blocks overlap', modified, True)
    modified = copy.deepcopy(other)
    modified['orchestration']['version'] = 2
    check('v2 runtime ownership is unchanged', modified, True)
    modified = copy.deepcopy(other)
    modified['orchestration']['assignments']['manager1']['function'] = 'worker'
    check('unresolved worker still blocks overlap', modified, True)
    try:
        task_state.choose_status('orchestrate', {}, other)
    except task_state.TaskError as exc:
        assert exc.code == 'EXPLICIT_REOPEN_REQUIRED'
    else:
        raise AssertionError('terminal write allowed')
    results.append({'check': 'completed Task cannot mutate without explicit reopen', 'passed': True})
finally:
    f.tearDown()
Path(__file__).with_suffix('.json').write_text(json.dumps(results, indent=2) + '\n')
print(json.dumps(results))
