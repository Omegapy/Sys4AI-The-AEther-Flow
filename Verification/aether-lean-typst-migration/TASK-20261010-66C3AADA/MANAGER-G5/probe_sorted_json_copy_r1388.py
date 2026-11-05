"""Isolated algorithm probe only; no installed source or owner invocation."""
from pathlib import Path
import gc
import hashlib
import json
import re
import statistics
import sys
import time

ROOT = Path.cwd()
BASE = ROOT / 'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/MANAGER-G5'
TASK = ROOT / 'Tasks/Task-full-lean-4-and-typst-migration-2026-10-10--66C3AADA/task.json'
EXPECTED = 'fb8cf614d8002b6fea8f10b6c9bbe2674f4c8b055afb25e7f78b5ba3d2002658'
assert hashlib.sha256(TASK.read_bytes()).hexdigest() == EXPECTED
state = json.loads(TASK.read_bytes())
UNKNOWN = object()
SURROGATE = re.compile('[\ud800-\udfff]')

def plain_sorted_copy(value):
    frame = sys._getframe()
    frames = 0
    while frame is not None:
        frames += 1
        frame = frame.f_back
    if sys.getrecursionlimit() - frames < 256:
        return UNKNOWN
    seen = set()
    def visit(item, depth):
        kind = type(item)
        if kind is str:
            return UNKNOWN if SURROGATE.search(item) else item
        if kind is int:
            return item if item.bit_length() <= 1024 else UNKNOWN
        if kind is float:
            return item if item == item and item not in (float('inf'), -float('inf')) else UNKNOWN
        if kind in (bool, type(None)):
            return item
        if kind not in (dict, list) or depth > 32 or id(item) in seen:
            return UNKNOWN
        seen.add(id(item))
        if kind is dict:
            if any(type(key) is not str or SURROGATE.search(key) for key in item):
                return UNKNOWN
            result = {}
            for key in sorted(item):
                child = visit(item[key], depth + 1)
                if child is UNKNOWN: return UNKNOWN
                result[key] = child
            return result
        result = []
        for value in item:
            child = visit(value, depth + 1)
            if child is UNKNOWN: return UNKNOWN
            result.append(child)
        return result
    return visit(value, 0)

def original(value): return json.loads(json.dumps(value, sort_keys=True))
def proposed(value):
    copied = plain_sorted_copy(value)
    return original(value) if copied is UNKNOWN else copied
def observe(function, value):
    try:
        result = function(value)
        raw = json.dumps(result, ensure_ascii=True, sort_keys=False, separators=(',', ':')).encode()
        return ('ok', raw)
    except Exception as exc:
        return ('error', type(exc).__name__, str(exc))

def aliased():
    a = [1]
    return {'z': a, 'a': a}
def cyclic():
    a = []; a.append(a); return a
def deep(n):
    a = {'value': 1}
    for _ in range(n): a = [a]
    return a
class D(dict):
    def items(self): return [('z', 2), ('a', 1)]
class S(str): pass
class I(int): pass
cases = [('sorted', lambda: {'z': [2, {'b': 1, 'a': 0}], 'a': False}),
         ('scalar', lambda: [None, True, False, -0.0, 1.25, -123456789, 'é😀\n']),
         ('surrogate_pair_value', lambda: {'x': '\ud83d\ude00'}),
         ('surrogate_pair_key', lambda: {'\ud83d\ude00': 1, 'a': 0}),
         ('unpaired_surrogate', lambda: {'x': '\ud800'}),
         ('nonstring_keys', lambda: {1: 'x', None: 0}), ('invalid_key', lambda: {(1,): 0}),
         ('tuple', lambda: {'x': (1, 2)}), ('alias', aliased), ('cycle', cyclic),
         ('deep_accepted_fallback', lambda: deep(40)), ('recursion_error', lambda: deep(1100)),
         ('int_digit_error', lambda: 10**5000), ('large_accepted_integer', lambda: 10**400),
         ('nan', lambda: float('nan')), ('inf', lambda: float('inf')),
         ('custom_dict', lambda: D(x=3)), ('custom_str', lambda: S('x')), ('custom_int', lambda: I(2)),
         ('unsupported_value', lambda: {1, 2}), ('current_opaque_orchestration', lambda: state['orchestration'])]
results = []
for name, make in cases:
    a = observe(original, make()); b = observe(proposed, make())
    assert a == b, (name, a[:1], b[:1])
    results.append({'case': name, 'equal': True, 'uses_fallback': plain_sorted_copy(make()) is UNKNOWN,
                    'outcome': a[0], 'sha256': hashlib.sha256(a[1]).hexdigest() if a[0]=='ok' else None,
                    'error': a[1:] if a[0]=='error' else None})
expected = observe(original, state['orchestration'])
times = {'original': [], 'proposed': []}
for i in range(5):
    for name, function in ([('original', original), ('proposed', proposed)] if i%2==0 else [('proposed', proposed), ('original', original)]):
        gc.collect(); start = time.perf_counter(); result = function(state['orchestration']); elapsed = time.perf_counter()-start
        assert ('ok',json.dumps(result,ensure_ascii=True,sort_keys=False,separators=(',',':')).encode())==expected
        times[name].append(elapsed)
assert hashlib.sha256(TASK.read_bytes()).hexdigest() == EXPECTED
path = BASE / 'sorted-json-copy-r1388-probe-result.json'
report = {'status': 'passed_algorithm_probe_only', 'tests': results, 'timings_seconds': times,
          'medians': {key: statistics.median(value) for key,value in times.items()},
          'source': {'path': str(Path(__file__).relative_to(ROOT)), 'sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest()},
          'task': {'path': str(TASK.relative_to(ROOT)), 'sha256': EXPECTED},
          'limitations': 'Isolated transformation algorithm only; no installed patch, full canonical_state execution, owner/guard call or private candidate body inspection. Shared state unchanged.'}
with path.open('x') as stream: json.dump(report,stream,indent=2);stream.write('\n')
print(json.dumps({'status': report['status'], 'test_count':len(results), 'medians':report['medians'],
                  'result':{'path':str(path.relative_to(ROOT)),'sha256':hashlib.sha256(path.read_bytes()).hexdigest()}}),flush=True)
