"""Copy the previously reviewed fixture utilities into this worker's scope."""

import ast
from hashlib import sha256
from pathlib import Path


WORK = Path(__file__).resolve().parent
PREVIOUS = WORK.parent / 'edition-family-capacity-stager'
PREFLIGHT_SHA = 'f107a85e2a49cff6821c2bea1ad6c9ad84601fc26cb3f99ebeb53837bfe713fc'
OWNER_SHA = '029d587fadca5217347b03e87440a4f894ea51d870df110c969cf5721716cdaf'


def selected(file, expected, names):
    raw = (PREVIOUS / file).read_bytes()
    if sha256(raw).hexdigest() != expected:
        raise ValueError('The exact prior fixture utility changed: ' + file)
    source = raw.decode()
    tree = ast.parse(source)
    found = {}
    for node in tree.body:
        if getattr(node, 'name', None) in names:
            decorators = [f'@{ast.get_source_segment(source, expr)}\n' for expr in node.decorator_list]
            found[node.name] = ''.join(decorators) + ast.get_source_segment(source, node)
    return [found[name] for name in names]


def main():
    intro = """# Selected functions from the admitted prior owner fixture.
from contextlib import contextmanager
from copy import deepcopy
from hashlib import sha256
import importlib.util
import json
import os
from pathlib import Path
import sys


WORK = Path(__file__).resolve().parent
PROJECT = WORK.parents[4]
EVIDENCE = WORK.parents[1].relative_to(PROJECT).as_posix()
TASK_PATH = ('Tasks/Task-ther-flow-human-readable-research-workflow-plan-20261115-106-2026-11-15--13533EC8/'
             'task.json')
TASK_ID = 'TASK-20261115-13533EC8'
EXECUTION = 'EXEC-20261115-1065D00E-R2'
WRITER = '/root/human_readable_manager_g2'
PLAN = {'path': 'Implementation_Plans/Plan_aether-flow-human-readable-research-workflow_2026-11-15_1065D00E/plan.json',
        'sha256': '7819dc02118576c85e5737911baaadfb045c4535fba425ed6af3a9e70c4cc4ac'}
SCRIPTS = '.agents/skills/agent-task/scripts'
R128 = f'{EVIDENCE}/manager/g2-capacity-stage-inputs/task-r128.json'
PROOF_SUBTASK = 'EDITION-CAPACITY-FINAL-READBACK'
PROOF_ASSIGNMENT = 'edition-final-capacity-check'
PROOF_RESULT = 'edition-final-capacity-check-g2-result'
PROOF_ARTIFACT = 'g2-final-capacity-provider-outcome'
PROOF_SCOPE = f'{EVIDENCE}/work/{PROOF_ASSIGNMENT}'
PROOF_NATIVE = f'{WRITER}/fixture_final_capacity_readback'
ARCHIVE = f'{EVIDENCE}/director/capacity-final-cutover'
CATALOG = f'{EVIDENCE}/manager/edition-family-capacity-stager-catalog-r730.json'
AUTH = {'actor': WRITER, 'execution_id': EXECUTION, 'generation': 2}
"""
    pref = selected('check_fixture.py', PREFLIGHT_SHA, ('require', 'digest', 'ref', 'encode', 'load_provider', 'refused'))
    bodies = selected('owner_fixture.py', OWNER_SHA, (
        'save', 'state_here', 'event', 'response', 'seed_responses', 'Driver', 'baseline', 'reservation',
        'install_fixture_proof', 'swapped_file', 'padded_state', 'near_bound_recovery'))
    source = '\n\n\n'.join([intro.rstrip(), *pref, *bodies]) + '\n'
    for old, new in (
        ("'fixture-family-' + label", "'fixture-final-capacity-' + label"),
        ("current['results'][orch._EDITION_ANALYTICAL_RESULT]", "current['results'][orch._EDITION_FAMILY_RESULT]"),
        ("'edition_family_inspection_outcome'", "'edition_final_inspection_outcome'"),
        ('6_750_000', '8_050_000'), ('6_746_000', '8_046_000'), ('6_740_000', '8_040_000'),
        ('7_100_000', '8_400_000'), ('7_080_000', '8_380_000'), ('333836', '341642'),
    ):
        # A source anchor is deliberately exact, including the current result.
        if old not in source:
            raise ValueError('Unmatched reviewed prior fixture anchor: ' + old)
        source = source.replace(old, new)
    ast.parse(source)
    with (WORK / 'fixture_tools.py').open('x', encoding='utf-8') as f:
        f.write(source)


if __name__ == '__main__':
    main()
