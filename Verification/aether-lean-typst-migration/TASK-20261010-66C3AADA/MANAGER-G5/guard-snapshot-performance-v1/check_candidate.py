"""Finite staged snapshot tests; no installed code, authority or Task writes."""
from pathlib import Path
import ast
import hashlib
import importlib.util
import json
import os
import shutil
import sys
import time
from unittest.mock import patch

ROOT = Path.cwd()
STAGE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / '.agents/skills/ontology/scripts'))
import ontology_core

def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module

old = load('guard_snapshot_preimage', STAGE / 'ontology_guards.preimage.py')
new = load('guard_snapshot_candidate', STAGE / 'ontology_guards.py')
installed = ROOT / '.agents/skills/ontology/scripts/ontology_guards.py'
assert installed.read_bytes() == (STAGE / 'ontology_guards.preimage.py').read_bytes()
assert new.ENGINE_SOURCE_SHA256 == '8788af189da2a0bad97f527ebc4b913b0dfcd1f45bf5f6be7df7273126bc7199'
FIXTURES = STAGE / 'fixtures'
FIXTURES.mkdir(exist_ok=False)
outcomes = []

def record(name, **details):
    outcomes.append({'name': name, 'status': 'passed', **details})

def fixture(name):
    p = FIXTURES / name
    p.mkdir()
    (p / 'a').mkdir()
    (p / 'a/one').write_bytes(b'one')
    (p / 'a/two').write_bytes(b'two')
    return p

def rejected(call):
    try:
        call()
    except (new.GuardError, OSError) as exc:
        return getattr(exc, 'code', type(exc).__name__)
    raise AssertionError('unsafe fixture was accepted')

def closed(fd):
    try:
        os.fstat(fd)
    except OSError:
        return True
    return False

# Every top-level decision/context/budget statement is structurally unchanged.
before = ast.parse(installed.read_text())
after = ast.parse((STAGE / 'ontology_guards.py').read_text())
def outside(tree):
    return [ast.dump(node) for node in tree.body
            if getattr(node, 'name', '') not in {'_snapshot', '_snapshot_read', '_SnapshotParent'}]
assert outside(before) == outside(after)
def snapshot_body(tree, name):
    node = next(node for node in tree.body if getattr(node, 'name', '') == name)
    return [ast.dump(item) for item in node.body if getattr(item, 'name', '') != 'read_file']
assert snapshot_body(before, '_snapshot') == snapshot_body(after, '_snapshot_read')
assert old.MAX_FILES == new.MAX_FILES == 10000
assert old.MAX_BYTES == new.MAX_BYTES == 128 * 1024 * 1024
record('unchanged_decision_context_budget_and_complete_traversal_body')

p = fixture('equivalence')
(p / '.hidden').write_bytes(b'hidden')
(p / '.sys4ai').mkdir()
(p / '.sys4ai/state').write_bytes(b'selected')
paths = ['a', 'a/one', '.sys4ai', 'absent', 'a']
assert old._snapshot(p, paths) == new._snapshot(p, paths)
record('complete_synthetic_key_value_equivalence', entries=len(new._snapshot(p, paths)))

p = fixture('reuse_cleanup')
(p / 'b').mkdir()
(p / 'b/three').write_bytes(b'three')
opened = []
real_directory_fd = ontology_core.directory_fd
def tracked(path, **kw):
    assert all(closed(fd) for fd in opened), 'prior parent was not closed before parent change'
    fd = real_directory_fd(path, **kw)
    opened.append(fd)
    return fd
with patch.object(ontology_core, 'directory_fd', tracked):
    value = new._snapshot(p, ['a', 'b'])
assert len(opened) == 2 and all(closed(fd) for fd in opened)
record('sibling_reuse_parent_change_and_success_cleanup', directory_opens=len(opened), files=3)

p = fixture('exception_cleanup')
opened.clear()
real_open = os.open
def denied(path, *args, **kw):
    if path == 'one' and kw.get('dir_fd') is not None:
        raise PermissionError('synthetic selected-file open refusal')
    return real_open(path, *args, **kw)
with patch.object(ontology_core, 'directory_fd', tracked), patch.object(os, 'open', denied):
    failure = rejected(lambda: new._snapshot(p, ['a']))
assert opened and all(closed(fd) for fd in opened)
record('selected_open_exception_closes_parent', failure=failure)

p = fixture('file_symlink')
(p / 'a/link').symlink_to('one')
record('selected_symlink_refusal', failure=rejected(lambda: new._snapshot(p, ['a'])))

p = fixture('ancestor_symlink')
(p / 'alias').symlink_to('a', target_is_directory=True)
record('ancestor_symlink_refusal', failure=rejected(lambda: new._snapshot(p / 'alias', ['one'])))

p = fixture('parent_inode')
handle = new._SnapshotParent()
try:
    fd = handle.get(p / 'a')
    (p / 'a').rename(p / 'saved')
    (p / 'a').mkdir()
    os.link(p / 'saved/one', p / 'a/one')
    assert (p / 'saved/one').stat().st_ino == (p / 'a/one').stat().st_ino
    failure = rejected(lambda: handle.get(p / 'a'))
finally:
    handle.close()
assert closed(fd)
record('reused_parent_inode_replacement_refused_even_with_same_file_inode', failure=failure)

p = fixture('ancestor_inode')
(p / 'outer').mkdir()
(p / 'a').rename(p / 'outer/a')
handle = new._SnapshotParent()
try:
    fd = handle.get(p / 'outer/a')
    inode = (p / 'outer/a').stat().st_ino
    (p / 'outer').rename(p / 'saved')
    (p / 'outer').mkdir()
    (p / 'saved/a').rename(p / 'outer/a')
    assert (p / 'outer/a').stat().st_ino == inode
    failure = rejected(handle.check)
finally:
    handle.close()
assert closed(fd)
record('postread_ancestor_replacement_refused_with_same_parent_inode', failure=failure)

p = fixture('postread_symlink')
handle = new._SnapshotParent()
try:
    fd = handle.get(p / 'a')
    (p / 'a').rename(p / 'saved')
    (p / 'a').symlink_to('saved', target_is_directory=True)
    failure = rejected(handle.check)
finally:
    handle.close()
assert closed(fd)
record('postread_parent_symlink_refused', failure=failure)

# Exercise the actual read_file path: mutate after the read and before its stat checks.
p = fixture('file_drift')
real_fdopen = os.fdopen
class DriftStream:
    def __init__(self, stream): self.stream = stream
    def __enter__(self): self.stream.__enter__(); return self
    def __exit__(self, *args): return self.stream.__exit__(*args)
    def fileno(self): return self.stream.fileno()
    def read(self, size):
        value = self.stream.read(size)
        (p / 'a/one').write_bytes(b'changed-after-read')
        return value
with patch.object(os, 'fdopen', lambda fd, *a, **kw: DriftStream(real_fdopen(fd, *a, **kw))):
    failure = rejected(lambda: new._snapshot(p, ['a/one']))
record('file_drift_after_read_refused', failure=failure)

p = fixture('bytes_limit')
with (p / 'a/oversize').open('wb') as stream:
    stream.truncate(new.MAX_BYTES + 1)
record('actual_128mib_bound_refused_before_read', failure=rejected(lambda: new._snapshot(p, ['a/oversize'])))
p = fixture('entry_limit')
for index in range(9998): (p / 'a' / f'entry-{index:05}').touch()
record('actual_10000_entry_bound_refused', failure=rejected(lambda: new._snapshot(p, ['a'])))

# A single exact live pair observes complete coverage/current bytes, not guard dispatch.
task = ROOT / 'Tasks/Task-full-lean-4-and-typst-migration-2026-10-10--66C3AADA/task.json'
task_before = task.read_bytes()
assert hashlib.sha256(task_before).hexdigest() == '00328bcbef39f1d30f903ce0850153583f147e1b38ee856668f43c544f9e1634'
timings = {}
values = []
for name, module in [('installed', old), ('staged', new)]:
    start = time.monotonic()
    values.append(module._snapshot(ROOT, ['Tasks'], task_store=True))
    timings[name] = time.monotonic() - start
assert values[0] == values[1]
assert task.read_bytes() == task_before
assert installed.read_bytes() == (STAGE / 'ontology_guards.preimage.py').read_bytes()
record('complete_live_task_snapshot_equivalence', entries=len(values[0]),
       snapshot_digest=old.digest(values[0]), task_sha256=hashlib.sha256(task_before).hexdigest(),
       elapsed_seconds=timings, canonical_mutations=0, semantic_validation_invoked=False,
       guard_dispatch_invoked=False, limitation='One ordered pair; not a whole-guard timing or acceptance result.')
report = {'status': 'passed', 'candidate_sha256': new.ENGINE_SOURCE_SHA256,
          'installed_sha256': old.ENGINE_SOURCE_SHA256, 'outcomes': outcomes,
          'installed_unchanged': True, 'authority_claim': None, 'pid': os.getpid()}
with (STAGE / 'checks.json').open('x') as stream:
    json.dump(report, stream, indent=2); stream.write('\n')
print(json.dumps({'status': report['status'], 'checks': len(outcomes), 'timings': timings,
                  'report_sha256': hashlib.sha256((STAGE / 'checks.json').read_bytes()).hexdigest()}))
