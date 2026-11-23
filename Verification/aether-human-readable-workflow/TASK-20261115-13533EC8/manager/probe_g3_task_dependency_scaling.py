"""Time the installed structural check on the current graph and its planned extension."""
import copy
from functools import lru_cache
from hashlib import sha256
import json
from pathlib import Path
import sys
from time import perf_counter


PROVIDER = Path('.agents/skills/agent-task/scripts/orchestration_state.py')
TASK = Path('Tasks/Task-ther-flow-human-readable-research-workflow-plan-20261115-106-2026-11-15--13533EC8/task.json')
PROVIDER_SHA = '732a4fd5dc48ee1956dc3808a3c72d0bded3bad98c5cee678c63106cc9ae5680'
PLANNED = (
    ('FAMILY-PRIVATE-PROMOTION', ['FAMILY-INDEPENDENT-REVIEW'], 'prepare_g3_family_promotion.py'),
    ('FAMILY-LOCAL-PUBLICATION', ['FAMILY-PRIVATE-PROMOTION'], 'prepare_g3_family_publication.py'),
    ('FAMILY-FOCUSED-REGRESSION', ['FAMILY-LOCAL-PUBLICATION'], 'prepare_g3_final_regression.py'),
    ('FAMILY-FINAL-PRESERVATION', ['FAMILY-FOCUSED-REGRESSION', 'FAMILY-LOCAL-PUBLICATION'],
     'prepare_g3_final_preservation.py'),
)


def ref(path):
    return {'path': str(path), 'sha256': sha256(path.read_bytes()).hexdigest()}


def counts(graph):
    @lru_cache(None)
    def visits(subtask):
        return 1 + sum(visits(parent) for parent in graph[subtask]['baseline']['dependencies'])

    return {'subtasks': len(graph), 'edges': sum(len(row['baseline']['dependencies']) for row in graph.values()),
            'recursive_visits': sum(visits(subtask) for subtask in graph)}


def time_graph(provider, graph):
    started = perf_counter()
    for subtask in graph['subtasks']:
        provider.dependency_cycle(graph, subtask, set())
    return round(perf_counter() - started, 5)


def main():
    source = ref(PROVIDER)
    assert source['sha256'] == PROVIDER_SHA
    sys.path.insert(0, str(PROVIDER.resolve().parent))
    import orchestration_state as provider

    raw = TASK.read_bytes()
    task = json.loads(raw)
    state = task['orchestration']
    assert (task['task_id'], state['execution_id'], state['generation'], state['writer']) == (
        'TASK-20261115-13533EC8', 'EXEC-20261115-1065D00E-R2', 3, '/root/human_readable_manager_g3')
    manager = Path(__file__).parent.relative_to(Path.cwd())
    result = {
        'runner': ref(manager / Path(__file__).name), 'provider': source,
        'subject': {'path': str(TASK), 'revision': task['revision'], 'sha256': sha256(raw).hexdigest()},
        'fixture_scope': 'Read one current Task, then time only in-memory dependency graphs.',
        'current': counts(state['subtasks']), 'projections': [],
    }
    result['current']['elapsed_seconds'] = time_graph(provider, state)
    graph = {'subtasks': copy.deepcopy(state['subtasks'])}
    for subtask, parents, name in PLANNED:
        assert subtask not in graph['subtasks'] and set(parents) <= set(graph['subtasks'])
        graph['subtasks'][subtask] = {'baseline': {'dependencies': parents}}
        result['projections'].append({'subtask': subtask, 'dependencies': parents,
                                      'basis': ref(manager / name), **counts(graph['subtasks'])})
    result['projections'][-1]['elapsed_seconds'] = time_graph(provider, graph)
    graph['subtasks'][PLANNED[-1][0]]['baseline']['dependencies'] = ['FAMILY-FOCUSED-REGRESSION']
    result['final_with_direct_regression_dependency'] = counts(graph['subtasks'])
    result['final_with_direct_regression_dependency']['elapsed_seconds'] = time_graph(provider, graph)
    assert ref(PROVIDER) == source
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
