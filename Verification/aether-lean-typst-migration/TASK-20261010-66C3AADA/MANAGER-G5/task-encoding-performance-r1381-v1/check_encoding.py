"""Finite pure-helper equivalence and timing; never imports a Task owner."""
from pathlib import Path
import ast
import gc
import hashlib
import json
import random
import statistics
import sys
import time
from typing import Any

STAGE = Path(__file__).resolve().parent
ROOT = STAGE.parents[4]

def ref(path):
    raw = path.read_bytes()
    return {'path': path.relative_to(ROOT).as_posix(), 'sha256': hashlib.sha256(raw).hexdigest(), 'bytes': len(raw)}

manifest = json.loads((STAGE / 'manifest.json').read_bytes())
for key in ('source', 'preimage_copy', 'candidate', 'diff', 'task', 'plan'):
    item = manifest[key]
    assert ref(ROOT / item['path']) == item, key

def load(path):
    tree = ast.parse(path.read_text())
    names = {'json_text', '_plain_encoding_tree', 'task_json_encoding'}
    nodes = [node for node in tree.body if isinstance(node, ast.FunctionDef) and node.name in names]
    module = ast.Module(body=nodes, type_ignores=[])
    namespace = {'json': json, 'sys': sys, 'Any': Any, 'TASK_ENCODING_CUTOVER_BYTES': 1_000_000}
    exec(compile(ast.fix_missing_locations(module), str(path), 'exec'), namespace)
    unchanged = [node for node in tree.body if not (isinstance(node, ast.FunctionDef) and node.name in {'_plain_encoding_tree', 'task_json_encoding'})]
    return namespace, ast.dump(ast.Module(body=unchanged, type_ignores=[]), include_attributes=False)

old, old_rest = load(STAGE / 'task_state.before.py')
new, new_rest = load(STAGE / 'task_state.candidate.py')
assert old_rest == new_rest
cutover = old['TASK_ENCODING_CUTOVER_BYTES']
results = []

def observe(namespace, value):
    try:
        output = namespace['task_json_encoding'](value)
        raw = output.encode('utf-8')
        return ('ok', output), {'outcome': 'ok', 'bytes': len(raw), 'sha256': hashlib.sha256(raw).hexdigest(), 'trailing_lf': output.endswith('\n')}
    except Exception as exc:
        return ('error', type(exc).__name__, str(exc)), {'outcome': 'error', 'error_type': type(exc).__name__, 'message': str(exc)}

def case(name, make, eligible=None):
    left, left_meta = observe(old, make())
    right, right_meta = observe(new, make())
    assert left == right, (name, left_meta, right_meta)
    actual = new['_plain_encoding_tree'](make())
    if eligible is not None:
        assert actual == eligible, name
    results.append({'case': name, 'equal': True, 'fast_path_eligible': actual, **left_meta})

case('empty_dict', dict, True)
case('empty_list', list, True)
case('scalar_values_unicode_controls', lambda: [None, True, False, 0, -7, 1.2, -0.0, float('nan'), float('inf'), 'æ😀\t\n\x00\x7f\x85'], True)
case('tuple_uses_original', lambda: (1, 'a'), False)
case('non_string_json_key_uses_original', lambda: {7: 'a', None: 0}, False)
case('unsupported_key_original_error', lambda: {(1,): 'a'}, False)
case('unsupported_value_original_error', lambda: {'a': {1}}, False)

class DictSubclass(dict):
    def items(self):
        return [('observed', 'subclass')]
class ListSubclass(list):
    def __iter__(self):
        return iter(['observed', 'subclass'])
class StrSubclass(str):
    pass
class IntSubclass(int):
    pass
for name, make in [('dict_subclass', lambda: DictSubclass(a='x')), ('list_subclass', lambda: ListSubclass([1])),
                   ('str_subclass', lambda: {'a': StrSubclass('x')}), ('int_subclass', lambda: {'a': IntSubclass(1)})]:
    case(name, make, False)

def alias():
    a = [1, 2]
    return {'a': a, 'b': a}
def cycle():
    a = []
    a.append(a)
    return a
def deep(count):
    a = {'large': 'x' * 1_000_000}
    for _ in range(count):
        a = [a]
    return a
case('alias_original_path', alias, False)
case('cycle_original_error', cycle, False)
case('deep_original_path', lambda: deep(40), False)
case('recursion_original_error', lambda: deep(1100), False)
case('lone_surrogate_original_utf8_error', lambda: {'x': '\ud800'}, True)
case('large_surrogate_original_error_position', lambda: {'x': 'z' * 1_000_000, 'bad': '\ud800'}, True)
case('large_integer_original_error', lambda: {'x': 10 ** 5000}, True)

# A JSON string has two quotes and one final LF. These exactly straddle the
# fixed byte boundary with ASCII and multibyte characters, without omitting LF.
for delta in (-1, 0, 1):
    target = cutover + delta
    case('ascii_exact_bytes_' + str(target), lambda n=target: 'x' * (n - 3), True)
    count, extra = divmod(target - 3, 2)
    case('utf8_exact_bytes_' + str(target), lambda n=count, e=extra: 'é' * n + 'x' * e, True)

pretty_overhead = len(json.dumps({'x': ''}, ensure_ascii=False, indent=2).encode()) + 1
for delta in (-1, 0, 1):
    target = cutover + delta
    value = {'x': 'a' * (target - pretty_overhead)}
    assert len((json.dumps(value, ensure_ascii=False, indent=2) + '\n').encode()) == target
    assert len((json.dumps(value, ensure_ascii=False, separators=(',', ':')) + '\n').encode()) < cutover
    case('pretty_boundary_compact_below_' + str(target), lambda v=value: dict(v), True)

rng = random.Random(1381)
def random_value(depth=0):
    if depth == 5 or rng.randrange(3) == 0:
        return rng.choice([None, True, False, rng.randrange(-10**10, 10**10), rng.random(), 'é😀\n\t' * rng.randrange(10)])
    if rng.randrange(2):
        return [random_value(depth + 1) for _ in range(rng.randrange(6))]
    return {str(i): random_value(depth + 1) for i in range(rng.randrange(6))}
for i in range(30):
    value = random_value()
    case('deterministic_tree_' + str(i), lambda v=value: v, True)

old_limit = sys.getrecursionlimit()
try:
    sys.setrecursionlimit(200)
    case('low_recursion_headroom_original_path', lambda: {'x': 'a' * 1_000_000}, False)
finally:
    sys.setrecursionlimit(old_limit)

# Stateful custom objects must not receive an extra serialization call.
class Counted(dict):
    def __init__(self):
        super().__init__(x='a' * 1_000_001)
        self.calls = 0
    def items(self):
        self.calls += 1
        return super().items()
left, right = Counted(), Counted()
assert observe(old, left)[0] == observe(new, right)[0]
assert left.calls == right.calls == 2
results.append({'case': 'stateful_subclass_serialization_count', 'equal': True, 'calls_each': left.calls})

current = json.loads((ROOT / manifest['task']['path']).read_bytes())
assert current['revision'] == 1381
case('current_task_opaque_bytes', lambda: current, True)
old_output = old['task_json_encoding'](current)
assert old_output.encode() == (ROOT / manifest['task']['path']).read_bytes()
samples = {'old': [], 'new': []}
for i in range(5):
    for name, namespace in ([('old', old), ('new', new)] if i % 2 == 0 else [('new', new), ('old', old)]):
        gc.collect()
        started = time.perf_counter()
        output = namespace['task_json_encoding'](current)
        elapsed = time.perf_counter() - started
        assert output == old_output
        samples[name].append(elapsed)

for key in ('source', 'preimage_copy', 'candidate', 'diff', 'task', 'plan'):
    assert ref(ROOT / manifest[key]['path']) == manifest[key], key
result = {
    'status': 'passed_pure_helper_only', 'test_count': len(results), 'tests': results,
    'manifest': ref(STAGE / 'manifest.json'), 'test_source': ref(Path(__file__)),
    'exact_unchanged_other_module_ast': True, 'current_task_bytes_exact': True,
    'timings_seconds': samples, 'median_seconds': {key: statistics.median(value) for key, value in samples.items()},
    'inputs_preserved': True,
    'limitations': ['Only extracted pure formatting functions executed; no installed-module monkeypatch/import.',
                    'No Task, guard, validation, semantic, producer or native invocation.',
                    'No installed/canonical source change and no scientific coverage claim.',
                    'Whole-guard timing and supported publication are separate pending work.']
}
with (STAGE / 'pure-helper-result.json').open('x') as stream:
    json.dump(result, stream, indent=2); stream.write('\n')
print(json.dumps({'status': result['status'], 'test_count': len(results), 'median_seconds': result['median_seconds'], 'result': ref(STAGE / 'pure-helper-result.json')}))
