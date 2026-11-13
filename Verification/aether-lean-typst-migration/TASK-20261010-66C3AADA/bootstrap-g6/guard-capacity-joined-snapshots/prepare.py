"""Stage one guard scan for the shared canonical Task context and target."""

import difflib
from pathlib import Path
import sys


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "guard-capacity-forecast-r2044"))
from measure import ENGINE, GUARD_SHA, ROOT, encoded, ref, sha


def replace(source, old, new):
    assert source.count(old) == 1
    return source.replace(old, new)


def prepare():
    preimage = (ROOT / ENGINE).read_bytes()
    assert sha(preimage) == GUARD_SHA
    source = preimage.decode()
    source = replace(source, '''def _snapshot(root, paths, *, task_store=False, task_shapes=None):
    parent = _SnapshotParent()
    try:
        return _snapshot_read(root, paths, task_store=task_store, parent=parent,
                              task_shapes=task_shapes)
    finally:
        parent.close()


def _snapshot_read(root, paths, *, task_store=False, parent, task_shapes=None):''', '''def _snapshot(root, paths, *, task_store=False, task_shapes=None, task_inventory=None):
    parent = _SnapshotParent()
    try:
        return _snapshot_read(root, paths, task_store=task_store, parent=parent,
                              task_shapes=task_shapes, task_inventory=task_inventory)
    finally:
        parent.close()


def _snapshot_read(root, paths, *, task_store=False, parent, task_shapes=None, task_inventory=None):''')
    source = replace(source, '''    for relative in sorted(set(paths)):
        visit(checked_path(root, relative), discovery=task_store and relative == 'Tasks', top=True)
    return result''', '''    for relative in sorted(set(paths)):
        discover_task = task_store and relative == 'Tasks'
        visit(checked_path(root, relative), discovery=discover_task, top=True)
        if discover_task and task_inventory is not None:
            # Capture the canonical Task inventory before explicitly selected
            # producer inputs below Tasks are visited. The full context still
            # binds those extra inputs, and every recheck makes a fresh scan.
            task_inventory.update((name, value) for name, value in result.items()
                                  if name == 'Tasks' or name.startswith('Tasks/'))
    return result''')
    source = replace(source, '''def _context(root, selected, arguments, *, task_shapes=None):''', '''def _context(root, selected, arguments, *, task_shapes=None, task_inventory=None):''')
    source = replace(source, '''        **_snapshot(root, files, task_store=True, task_shapes=task_shapes),''', '''        **_snapshot(root, files, task_store=True, task_shapes=task_shapes,
                    task_inventory=task_inventory),''')
    source = replace(source, '''        contract, adapters, self.context = _context(root, self.selected, arguments, task_shapes=self._task_shapes)''', '''        task_inventory = {} if family == 'task' and self.targets == ('Tasks',) else None
        contract, adapters, self.context = _context(root, self.selected, arguments,
                                                    task_shapes=self._task_shapes,
                                                    task_inventory=task_inventory)''')
    source = replace(source, '''        self.pre = _snapshot(root, targets, task_store=family == "task", task_shapes=self._task_shapes)''', '''        self.pre = task_inventory or _snapshot(root, targets, task_store=family == "task",
                                               task_shapes=self._task_shapes)''')
    source = replace(source, '''        _, _, current = _context(self.root, self.selected, self.arguments, task_shapes=self._task_shapes)''', '''        task_inventory = {} if targets and self.family == 'task' and self.targets == ('Tasks',) else None
        _, _, current = _context(self.root, self.selected, self.arguments,
                                 task_shapes=self._task_shapes, task_inventory=task_inventory)''')
    source = replace(source, '''            fail(_snapshot(self.root, self.targets, task_store=self.family == "task",
                           task_shapes=self._task_shapes) == self.pre,''', '''            observed = task_inventory or _snapshot(self.root, self.targets, task_store=self.family == "task",
                                                   task_shapes=self._task_shapes)
            fail(observed == self.pre,''')
    raw = source.encode()
    compile(raw, ENGINE, "exec")
    candidate = HERE / "candidate" / ENGINE
    candidate.parent.mkdir(parents=True, exist_ok=True)
    with candidate.open("xb") as stream:
        stream.write(raw)
    with (HERE / "changes.diff").open("x", encoding="utf-8") as stream:
        stream.writelines(difflib.unified_diff(preimage.decode().splitlines(keepends=True),
                                               source.splitlines(keepends=True), f"a/{ENGINE}", f"b/{ENGINE}"))
    manifest = {"installed_preimage": ref(ENGINE), "candidate": ref(candidate), "patch": ref(HERE / "changes.diff")}
    with (HERE / "candidate-manifest.json").open("xb") as stream:
        stream.write(encoded(manifest))
    print(encoded(manifest).decode(), end="")


if __name__ == "__main__":
    prepare()
