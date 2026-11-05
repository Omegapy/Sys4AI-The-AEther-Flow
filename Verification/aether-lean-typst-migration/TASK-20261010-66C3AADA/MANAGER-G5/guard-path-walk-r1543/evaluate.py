"""Finite isolated path-equivalence and read-only snapshot measurements."""
from pathlib import Path
import ast
import hashlib
import importlib.util
import json
import os
import re
import statistics
import sys
import tempfile
import time
from unittest.mock import patch

ROOT = Path.cwd()
OUT = Path(__file__).resolve().parent
TASK = ROOT / 'Tasks/Task-full-lean-4-and-typst-migration-2026-10-10--66C3AADA/task.json'
ENGINE = ROOT / '.agents/skills/ontology/scripts/ontology_guards.py'
sys.path.insert(0, str(ROOT / '.agents/skills/ontology/scripts'))
sys.path.insert(0, str(ROOT / '.agents/skills/agent-task/scripts'))


def reference(path):
    return {'path': str(path.relative_to(ROOT)), 'sha256': hashlib.sha256(path.read_bytes()).hexdigest()}


def keep(name, value):
    p = OUT / name
    with p.open('x') as stream:
        json.dump(value, stream, indent=2)
        stream.write('\n')
    return reference(p)


manifest = json.loads((OUT / 'candidate-manifest.json').read_bytes())
assert reference(ENGINE) == manifest['installed_preimage']
assert reference(OUT / 'ontology_guards.py') == manifest['staged']
assert reference(OUT / 'ontology_guards.preimage.py') == manifest['preserved_preimage']
task_before = reference(TASK)
assert task_before == manifest['task']
assert json.loads(TASK.read_bytes())['revision'] == 1543


def extract(path):
    tree = ast.parse(path.read_text())
    nodes = [n for n in tree.body if isinstance(n, (ast.FunctionDef, ast.ClassDef))
             and n.name in {'GuardError', 'fail', 'checked_path'}]
    assert {n.name for n in nodes} == {'GuardError', 'fail', 'checked_path'}
    namespace = {'Path': Path, 're': re}
    exec(compile(ast.Module(body=nodes, type_ignores=[]), str(path), 'exec'), namespace)
    return namespace['checked_path']


functions = {'old': extract(OUT / 'ontology_guards.preimage.py'),
             'candidate': extract(OUT / 'ontology_guards.py')}
fixtures = OUT / 'fixtures'
fixtures.mkdir(exist_ok=False)
original_is_symlink = Path.is_symlink


class PathInput:
    def __init__(self):
        self.fspath_calls = 0
        self.str_calls = 0

    def __fspath__(self):
        self.fspath_calls += 1
        return 'real/inner/file.txt'

    def __str__(self):
        self.str_calls += 1
        return 'custom-path-input'


def normalized(value, base):
    if isinstance(value, str):
        return value.replace('//' + str(base).lstrip('/'), '<double-root>').replace(
            str(base), '<fixture>').replace(str(base.relative_to(ROOT)), '<relative-fixture>')
    if isinstance(value, list):
        return [normalized(v, base) for v in value]
    if isinstance(value, tuple):
        return [normalized(v, base) for v in value]
    if isinstance(value, dict):
        return {k: normalized(v, base) for k, v in value.items()}
    return value


def fixture(base):
    (base / 'real/inner').mkdir(parents=True)
    (base / 'real/inner/file.txt').write_text('fixture\n')
    (base / 'file-root').write_text('file\n')
    (base / 'leaf-link').symlink_to(base / 'real/inner/file.txt')
    (base / 'dir-link').symlink_to(base / 'real', target_is_directory=True)
    (base / 'dangling').symlink_to(base / 'missing', target_is_directory=True)
    (base / 'root-link').symlink_to(base / 'real', target_is_directory=True)


CASES = [
    ('existing-file', 'real/inner/file.txt', 'absolute', None),
    ('existing-directory', 'real/inner', 'absolute', None),
    ('path-value', Path('real/inner/file.txt'), 'absolute', None),
    ('normalized-dots', 'real/./inner//file.txt', 'absolute', None),
    ('trailing-slash', 'real/inner/', 'absolute', None),
    ('missing-leaf', 'real/missing', 'absolute', None),
    ('missing-ancestor', 'missing/child/file', 'absolute', None),
    ('absolute-value', '/outside', 'absolute', None),
    ('parent-value', '..', 'absolute', None),
    ('embedded-parent', 'real/../file', 'absolute', None),
    ('empty-value', '', 'absolute', None),
    ('dot-value', '.', 'absolute', None),
    ('none-value', None, 'absolute', None),
    ('bytes-value', b'real', 'absolute', None),
    ('null-value', 'real/\x00/file', 'absolute', None),
    ('surrogate-value', 'real/\ud800/file', 'absolute', None),
    ('symlink-leaf', 'leaf-link', 'absolute', None),
    ('symlink-ancestor', 'dir-link/inner/file.txt', 'absolute', None),
    ('dangling-symlink', 'dangling/child', 'absolute', None),
    ('root-symlink-existing-boundary', 'inner/file.txt', 'root-link', None),
    ('relative-root', 'real/inner/file.txt', 'relative', None),
    ('root-with-parent-components', 'real/inner/file.txt', 'parent-components', None),
    ('double-leading-root', 'real/inner/file.txt', 'double-leading', None),
    ('missing-root', 'child/file', 'missing-root', None),
    ('file-as-root', 'child/file', 'file-root', None),
    ('long-missing-path', '/'.join(['part'] * 200), 'absolute', None),
    ('custom-fspath', 'CUSTOM', 'absolute', None),
    ('ancestor-replaced-before-check', 'real/inner/file.txt', 'absolute', 'ancestor-link'),
    ('leaf-replaced-after-first-check', 'real/inner/file.txt', 'absolute', 'leaf-link'),
    ('permission-error-at-second-check', 'real/inner/file.txt', 'absolute', 'permission'),
]


def path_case(function, case):
    name, value, root_kind, injection = case
    with tempfile.TemporaryDirectory(prefix=name + '-', dir=fixtures) as folder:
        base = Path(folder)
        fixture(base)
        roots = {'absolute': base, 'relative': base.relative_to(ROOT),
                 'parent-components': base / 'real/..',
                 'double-leading': '//' + str(base).lstrip('/'),
                 'missing-root': base / 'absent-root', 'file-root': base / 'file-root',
                 'root-link': base / 'root-link'}
        value = PathInput() if value == 'CUSTOM' else value
        checked = []

        def trace(path):
            checked.append(str(path))
            if injection == 'ancestor-link' and len(checked) == 1:
                (base / 'real').rename(base / 'real-held')
                (base / 'real').symlink_to(base / 'real-held', target_is_directory=True)
            if injection == 'permission' and len(checked) == 2:
                raise PermissionError(13, 'controlled permission refusal', str(path))
            result = original_is_symlink(path)
            if injection == 'leaf-link' and len(checked) == 1:
                (base / 'real/inner/file.txt').unlink()
                (base / 'real/inner/file.txt').symlink_to(base / 'file-root')
            return result

        with patch.object(Path, 'is_symlink', trace):
            try:
                result = function(roots[root_kind], value)
                outcome = {'kind': 'returned', 'type': type(result).__name__, 'value': str(result)}
            except Exception as exc:
                outcome = {'kind': 'error', 'type': type(exc).__name__, 'text': str(exc),
                           'code': getattr(exc, 'code', None), 'details': getattr(exc, 'details', None),
                           'errno': getattr(exc, 'errno', None), 'filename': getattr(exc, 'filename', None)}
        outcome['checked_prefixes'] = checked
        if isinstance(value, PathInput):
            outcome['input_calls'] = {'fspath': value.fspath_calls, 'str': value.str_calls}
        return normalized(outcome, base)


path_outcomes = []
for case in CASES:
    old = path_case(functions['old'], case)
    new = path_case(functions['candidate'], case)
    assert old == new, (case[0], old, new)
    path_outcomes.append({'case': case[0], 'equal': True, 'outcome': old})
path_ref = keep('path-outcomes.json', path_outcomes)
print(json.dumps({'stage': 'path_outcomes_passed', 'cases': len(path_outcomes), 'record': path_ref}), flush=True)


def load(name, source):
    spec = importlib.util.spec_from_file_location(name, source)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    assert module.MAX_FILES == 10000 and module.MAX_BYTES == 128 * 1024 * 1024
    return module


modules = {'old': load('_path_guard_old_r1543', OUT / 'ontology_guards.preimage.py'),
           'candidate': load('_path_guard_candidate_r1543', OUT / 'ontology_guards.py')}


def snapshot_case(module, mode):
    with tempfile.TemporaryDirectory(prefix='snapshot-' + mode + '-', dir=fixtures) as folder:
        base = Path(folder)
        (base / 'tree/nested').mkdir(parents=True)
        (base / 'tree/nested/leaf.txt').write_text('before\n')
        (base / 'tree/.hidden').write_text('ignored\n')
        (base / 'tree/.sys4ai').mkdir()
        (base / 'tree/.sys4ai/visible').write_text('retained\n')
        if mode == 'leaf-symlink':
            (base / 'tree/link').symlink_to(base / 'tree/nested/leaf.txt')
        if mode == 'fifo':
            os.mkfifo(base / 'tree/fifo')
        original_parent = module._SnapshotParent
        original_open = os.open
        fired = False

        class ReplacingParent(original_parent):
            def get(self, path):
                nonlocal fired
                fd = super().get(path)
                if not fired and Path(path) == base / 'tree/nested':
                    fired = True
                    (base / 'tree/nested').rename(base / 'tree/held')
                    if mode == 'parent-symlink-after-open':
                        (base / 'tree/nested').symlink_to(base / 'tree/held', target_is_directory=True)
                    else:
                        (base / 'tree/nested').mkdir()
                        (base / 'tree/nested/leaf.txt').write_text('replacement\n')
                return fd

        def replacing_open(path, flags, *args, **kwargs):
            nonlocal fired
            fd = original_open(path, flags, *args, **kwargs)
            if not fired and path == 'leaf.txt' and kwargs.get('dir_fd') is not None:
                fired = True
                (base / 'tree/nested/leaf.txt').rename(base / 'tree/nested/held.txt')
                (base / 'tree/nested/leaf.txt').write_text('replacement\n')
            return fd

        try:
            if mode.startswith('parent-'):
                module._SnapshotParent = ReplacingParent
            with patch.object(os, 'open', replacing_open if mode == 'leaf-replaced-after-open' else original_open):
                try:
                    result = module._snapshot(base, ['missing'] if mode == 'missing-top' else ['tree'])
                    outcome = {'kind': 'returned', 'value': result}
                except Exception as exc:
                    outcome = {'kind': 'error', 'type': type(exc).__name__, 'code': getattr(exc, 'code', None),
                               'text': str(exc), 'details': getattr(exc, 'details', None)}
        finally:
            module._SnapshotParent = original_parent
        if mode in {'parent-symlink-after-open', 'parent-inode-after-open', 'leaf-replaced-after-open'}:
            assert fired and outcome['kind'] == 'error'
        return normalized(outcome, base)


snapshot_outcomes = []
for mode in ['regular-and-hidden', 'missing-top', 'leaf-symlink', 'fifo',
             'parent-symlink-after-open', 'parent-inode-after-open', 'leaf-replaced-after-open']:
    old = snapshot_case(modules['old'], mode)
    new = snapshot_case(modules['candidate'], mode)
    assert old == new, (mode, old, new)
    snapshot_outcomes.append({'case': mode, 'equal': True, 'outcome': old})
snapshot_ref = keep('snapshot-fixture-outcomes.json', snapshot_outcomes)
assert not list(fixtures.iterdir())
print(json.dumps({'stage': 'snapshot_fixtures_passed', 'cases': len(snapshot_outcomes), 'record': snapshot_ref}), flush=True)

# Four finite component measurements in balanced old/new/new/old order. These
# are NOT Decision invocations or four separate production deadline allowances.
inventory = None
measurements = []
for kind in ['old', 'candidate', 'candidate', 'old']:
    assert reference(TASK) == task_before
    started = time.monotonic()
    value = modules[kind]._snapshot(ROOT, ['Tasks'], task_store=True)
    elapsed = time.monotonic() - started
    if inventory is None:
        inventory = value
    assert value == inventory
    assert reference(TASK) == task_before and reference(ENGINE) == manifest['installed_preimage']
    measurements.append({'implementation': kind, 'seconds': elapsed, 'entries': len(value),
                         'digest': modules[kind].digest(value), 'full_key_value_equal': True})
inventory_ref = keep('snapshot-inventory.json', inventory)

path_timings = []
for kind in ['old', 'candidate', 'candidate', 'old']:
    started = time.monotonic()
    for relative in sorted(inventory):
        functions[kind](ROOT, relative)
    path_timings.append({'implementation': kind, 'seconds': time.monotonic() - started,
                         'calls': len(inventory)})
assert reference(TASK) == task_before and reference(ENGINE) == manifest['installed_preimage']
result = {'status': 'finite_evaluation_passed', 'candidate': reference(OUT / 'candidate-manifest.json'),
          'driver': reference(Path(__file__).resolve()), 'task': task_before,
          'path_outcomes': path_ref, 'snapshot_fixture_outcomes': snapshot_ref,
          'full_snapshot_inventory': inventory_ref, 'full_snapshot_measurements': measurements,
          'selected_path_measurements': path_timings,
          'snapshot_medians': {kind: statistics.median(x['seconds'] for x in measurements if x['implementation'] == kind)
                               for kind in modules},
          'path_medians': {kind: statistics.median(x['seconds'] for x in path_timings if x['implementation'] == kind)
                          for kind in modules},
          'canonical_writes': 0, 'guard_decisions': 0, 'native_operations': 0,
          'installed_engine_unchanged': True, 'fixtures_removed': True,
          'limits': 'Both implementations retain10000files/128MiB and every snapshot/authority/path/read check. '
                    'The real Decision has one shared5s budget. These finite component timings, including ordinary import/cache effects, '
                    'are not whole-guard qualification, a future timing guarantee or an installation authorization.'}
result_ref = keep('evaluation-result.json', result)
print(json.dumps({'result': result_ref, 'path_cases': len(path_outcomes), 'snapshot_cases': len(snapshot_outcomes),
                  'snapshot_medians': result['snapshot_medians'], 'path_medians': result['path_medians'],
                  'entries': len(inventory), 'task_unchanged': True}), flush=True)
