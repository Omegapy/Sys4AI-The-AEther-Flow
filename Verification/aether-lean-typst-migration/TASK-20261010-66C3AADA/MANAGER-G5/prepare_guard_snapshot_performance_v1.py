"""Stage an exact guard-engine candidate; never modify the installed engine."""
from pathlib import Path
import ast
import difflib
import hashlib
import json

ROOT = Path.cwd()
BASE = ROOT / "Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/MANAGER-G5"
STAGE = BASE / "guard-snapshot-performance-v1"
SOURCE = ROOT / ".agents/skills/ontology/scripts/ontology_guards.py"
EXPECTED = "731697c160e42ed8ca597f4a491391ed801f721b99551c9dd534fda15abe7d6a"
raw = SOURCE.read_bytes()
assert hashlib.sha256(raw).hexdigest() == EXPECTED
text = raw.decode()
old = "def _snapshot(root, paths, *, task_store=False):\n"
new = '''class _SnapshotParent:
    """One last-parent descriptor, owned by exactly one snapshot traversal.

    Reuse never caches pathname validity: every absolute ancestor is checked
    before and after each file read, including ancestors above the project.
    """
    def __init__(self):
        self.path, self.fd, self.chain = None, None, ()

    @staticmethod
    def directory_identity(path):
        observed = path.lstat()
        fail(stat.S_ISDIR(observed.st_mode), 'guard_scope',
             'Selected guard parent chain must contain real directories.')
        return (observed.st_dev, observed.st_ino, observed.st_mode)

    def close(self):
        if self.fd is not None:
            fd = self.fd
            self.path, self.fd, self.chain = None, None, ()
            os.close(fd)

    def check(self):
        for path, expected in self.chain:
            fail(self.directory_identity(path) == expected, 'guard_stale',
                 'Selected guard ancestor changed during hashing.')
        opened = os.fstat(self.fd)
        fail((opened.st_dev, opened.st_ino, opened.st_mode) == self.chain[-1][1],
             'guard_stale', 'Selected guard parent changed during hashing.')

    def get(self, path):
        path = Path(path).absolute()
        if path != self.path:
            self.close()
            from ontology_core import directory_fd
            chain = tuple((ancestor, self.directory_identity(ancestor))
                          for ancestor in (*reversed(path.parents), path))
            self.fd = directory_fd(path)
            self.path, self.chain = path, chain
        self.check()
        return self.fd


def _snapshot(root, paths, *, task_store=False):
    parent = _SnapshotParent()
    try:
        return _snapshot_read(root, paths, task_store=task_store, parent=parent)
    finally:
        parent.close()


def _snapshot_read(root, paths, *, task_store=False, parent):
'''
assert text.count(old) == 1
text = text.replace(old, new)
start = text.index("    def read_file(path, remaining):\n")
end = text.index("    def marker(path, *, membership=False):\n", start)
original_read = text[start:end]
replacement_read = '''    def read_file(path, remaining):
        # Check length before allocation, and reject replacement during read.
        parent_fd = parent.get(path.parent)
        fd = os.open(path.name, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK, dir_fd=parent_fd)
        with os.fdopen(fd, 'rb') as stream:
            before = os.fstat(stream.fileno())
            fail(stat.S_ISREG(before.st_mode), 'guard_scope', 'A selected guard input is not a regular file.')
            fail(before.st_size <= remaining, 'guard_resource_limit', 'Guard target inventory exceeds its supported bound.')
            raw = stream.read(remaining + 1)
            after = os.fstat(stream.fileno())
        current = os.stat(path.name, dir_fd=parent_fd, follow_symlinks=False)
        checked_path(root, path.relative_to(root).as_posix())
        parent.check()
        opened, named = os.fstat(parent_fd), path.parent.stat()
        fail((opened.st_dev, opened.st_ino) == (named.st_dev, named.st_ino),
             'guard_stale', 'Selected guard parent changed during hashing.')
        fail(not stat.S_ISLNK(current.st_mode) and identity(before) == identity(after) == identity(current),
             'guard_stale', 'Selected guard input changed during hashing.')
        fail(len(raw) <= remaining, 'guard_resource_limit', 'Guard target inventory exceeds its supported bound.')
        return raw

'''
text = text[:start] + replacement_read + text[end:]
ast.parse(text)
STAGE.mkdir(exist_ok=False)
for name, data in {
    'ontology_guards.preimage.py': raw,
    'ontology_guards.py': text.encode(),
    'engine.diff': ''.join(difflib.unified_diff(raw.decode().splitlines(True), text.splitlines(True),
                      fromfile='installed/ontology_guards.py', tofile='staged/ontology_guards.py')).encode(),
}.items():
    with (STAGE / name).open('xb') as stream:
        stream.write(data)
assert SOURCE.read_bytes() == raw
print(json.dumps({'stage': str(STAGE.relative_to(ROOT)), 'installed_unchanged': True,
 'files': [{ 'path': str(p.relative_to(ROOT)), 'sha256': hashlib.sha256(p.read_bytes()).hexdigest(),
             'bytes': p.stat().st_size } for p in sorted(STAGE.iterdir())]}))
