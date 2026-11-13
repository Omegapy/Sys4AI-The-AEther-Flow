"""Stage a fresh shared Task inventory at the final target check."""

import difflib
import os
from pathlib import Path
import sys


HERE = Path(__file__).resolve().parent
EVIDENCE = Path(os.environ.get("AETHER_FINAL_GUARD_STAGE", str(HERE))).resolve()
assert EVIDENCE.parent == HERE.parent
sys.path.insert(0, str(HERE.parent / "guard-capacity-forecast-r2044"))
from measure import ENGINE, GUARD_SHA, ROOT, encoded, ref, sha


def replace(source, old, new):
    assert source.count(old) == 1, old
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


def _snapshot_read(root, paths, *, task_store=False, parent, task_shapes=None):''', '''def _snapshot(root, paths, *, task_store=False, task_shapes=None, final_task=None):
    parent = _SnapshotParent()
    try:
        return _snapshot_read(root, paths, task_store=task_store, parent=parent,
                              task_shapes=task_shapes, final_task=final_task)
    finally:
        parent.close()


def _snapshot_read(root, paths, *, task_store=False, parent, task_shapes=None, final_task=None):''')
    source = replace(source, '''    work_roots, authority = {}, {}

    def identity(st):''', '''    work_roots, authority = {}, {}
    task_inventory, before_task = final_task if final_task is not None else (None, None)
    explicit_sizes = {}

    def identity(st):''')
    source = replace(source, '''    if task_store and 'Tasks' in paths and (root / 'Tasks').exists():
        store = checked_path(root, 'Tasks')''', '''    def classify_tasks():
        nonlocal count
        if not task_store or 'Tasks' not in paths or not (root / 'Tasks').exists():
            return
        store = checked_path(root, 'Tasks')''')
    source = replace(source, '''            raw = read_file(canonical, MAX_BYTES - count)
            checksum = digest(raw)''', '''            relative = canonical.relative_to(root).as_posix()
            prior_size = explicit_sizes.get(relative, 0)
            raw = read_file(canonical, MAX_BYTES - count + prior_size)
            checksum = digest(raw)
            if relative in result:
                fail(result[relative] == checksum and prior_size == len(raw), 'guard_stale',
                     'An explicit Task source changed before canonical classification.')''')
    source = replace(source, '''            fail(digest(read_file(canonical, MAX_BYTES - count)) == checksum, 'guard_stale', 'Task authority changed during classification.')
            fail(state['task_id'] not in ids, 'guard_ambiguous', 'Duplicate canonical Task identity.')
            ids.add(state['task_id'])
            authority[canonical.relative_to(root).as_posix()] = (checksum, len(raw))
            count += len(raw)''', '''            fail(digest(read_file(canonical, MAX_BYTES - count + prior_size)) == checksum, 'guard_stale', 'Task authority changed during classification.')
            fail(state['task_id'] not in ids, 'guard_ambiguous', 'Duplicate canonical Task identity.')
            ids.add(state['task_id'])
            authority[relative] = (checksum, len(raw))
            count += len(raw) - prior_size''')
    source = replace(source, '''    def add(relative, value):
        if relative not in result:
            fail(len(result) < MAX_FILES, 'guard_resource_limit', 'Guard target inventory exceeds its supported bound.')
        result[relative] = value''', '''    def add(relative, value, discovery):
        if relative not in result:
            fail(len(result) < MAX_FILES, 'guard_resource_limit', 'Guard target inventory exceeds its supported bound.')
        if discovery and task_inventory is not None:
            fail(relative not in result or result[relative] == value, 'guard_stale',
                 'An explicit Task source changed before canonical traversal.')
            task_inventory[relative] = value
        result[relative] = value''')
    source = replace(source, '''            add(relative, None)
            return
        fail(not stat.S_ISLNK''', '''            add(relative, None, discovery)
            return
        fail(not stat.S_ISLNK''')
    source = replace(source, '''                add(relative, expected)
                if prune:
                    return
            elif top:
                add(relative, None)''', '''                add(relative, expected, discovery)
                if prune:
                    return
            elif top:
                add(relative, None, discovery)''')
    source = replace(source, '''            # A selected leaf is charged once even when also discovered above.
            if relative in result:
                return
            precharged = authority.get(relative)
            raw = read_file(path, MAX_BYTES - count + (precharged[1] if precharged else 0))
            checksum = digest(raw)
            fail(precharged is None or precharged == (checksum, len(raw)), 'guard_stale', 'Task authority changed after classification.')
            if precharged is None:
                count += len(raw)
            add(relative, checksum)

    for relative in sorted(set(paths)):
        visit(checked_path(root, relative), discovery=task_store and relative == 'Tasks', top=True)
    return result''', '''            # A selected leaf is charged once. At the final Task boundary it
            # is reopened even if earlier read as an explicit context source.
            if relative in result and (task_inventory is None or not discovery):
                return
            precharged = authority.get(relative)
            prior_size = explicit_sizes.get(relative, 0)
            raw = read_file(path, MAX_BYTES - count + (precharged[1] if precharged else prior_size))
            checksum = digest(raw)
            fail(precharged is None or precharged == (checksum, len(raw)), 'guard_stale', 'Task authority changed after classification.')
            if precharged is None:
                count += len(raw) - prior_size
            if task_inventory is not None and not discovery:
                explicit_sizes[relative] = len(raw)
            add(relative, checksum, discovery)

    selected_paths = sorted(set(paths))
    if task_inventory is None:
        classify_tasks()
        for relative in selected_paths:
            visit(checked_path(root, relative), discovery=task_store and relative == 'Tasks', top=True)
    else:
        # Explicit paths, including alternate spellings under Tasks, are
        # context only until independently reached by canonical discovery.
        for relative in selected_paths:
            if relative != 'Tasks':
                visit(checked_path(root, relative), top=True)
        before_task()
        if 'Tasks' in selected_paths:
            classify_tasks()
            visit(checked_path(root, 'Tasks'), discovery=True, top=True)
    return result''')
    source = replace(source, '''def _context(root, selected, arguments, *, task_shapes=None):''', '''def _context(root, selected, arguments, *, task_shapes=None, final_task=None):''')
    source = replace(source, '''    return contract, adapters, {
        **_snapshot(root, files, task_store=True, task_shapes=task_shapes),
        **_external_argument_context(root, arguments),
    }''', '''    external = {}
    if final_task is not None:
        task_inventory, before_task = final_task

        def finish_other_inputs():
            external.update(_external_argument_context(root, arguments))
            before_task(contract, adapters)

        snapshot = _snapshot(root, files, task_store=True, task_shapes=task_shapes,
                             final_task=(task_inventory, finish_other_inputs))
    else:
        snapshot = _snapshot(root, files, task_store=True, task_shapes=task_shapes)
        external = _external_argument_context(root, arguments)
    return contract, adapters, {**snapshot, **external}''')
    source = replace(source, '''        _, _, current = _context(self.root, self.selected, self.arguments, task_shapes=self._task_shapes)
        def retained(values):''', '''        def check_request(_contract=None, _adapters=None):
            current_arguments = normalize(self.live_arguments) if self.live_arguments is not None else self.arguments

            def request_fields(values):
                # Setup's record is its mutable owned transaction state, not a
                # new request; its original bytes stay in the snapshots.
                return {key: value for key, value in values.items() if not (
                    self.family == "setup" and self.lock_checked and key == "record")}

            fail(digest(request_fields(current_arguments)) == digest(request_fields(self.arguments)),
                 "guard_stale", "Action arguments changed before dispatch.", action_id=self.action_id)

        task_inventory = {} if targets and self.family == 'task' and self.targets == ('Tasks',) else None
        final_task = (task_inventory, check_request) if task_inventory is not None else None
        _, _, current = _context(self.root, self.selected, self.arguments, task_shapes=self._task_shapes,
                                 final_task=final_task)

        def retained(values):''')
    source = replace(source, '''        current_arguments = normalize(self.live_arguments) if self.live_arguments is not None else self.arguments
        def request_fields(values):
            # Setup's record is its mutable owned transaction state, not a new
            # request; its original bytes stay in the target/receipt snapshots.
            return {key: value for key, value in values.items() if not (
                self.family == "setup" and self.lock_checked and key == "record")}
        fail(digest(request_fields(current_arguments)) == digest(request_fields(self.arguments)), "guard_stale", "Action arguments changed before dispatch.", action_id=self.action_id)
        if targets:
            fail(_snapshot(self.root, self.targets, task_store=self.family == "task",
                           task_shapes=self._task_shapes) == self.pre,''', '''        if task_inventory is None:
            check_request()
        if targets:
            observed = task_inventory or _snapshot(self.root, self.targets, task_store=self.family == 'task',
                                                   task_shapes=self._task_shapes)
            fail(observed == self.pre,''')

    if EVIDENCE != HERE:
        source = replace(source, '''    def classify_tasks():
        nonlocal count
        if not task_store or 'Tasks' not in paths or not (root / 'Tasks').exists():''', '''    def classify_tasks(selected):
        nonlocal count
        if not selected or not (root / 'Tasks').exists():''')
        source = replace(source, '''            task_inventory[relative] = value
        result[relative] = value''', '''            task_inventory[relative] = value
            # A standalone target binds absence. Context omits a Task root
            # that did not exist when its path selection was assembled.
            if relative == 'Tasks' and relative not in paths:
                return
        result[relative] = value''')
        source = replace(source, '''        classify_tasks()
        for relative in selected_paths:''', '''        classify_tasks(task_store and 'Tasks' in paths)
        for relative in selected_paths:''')
        source = replace(source, '''        before_task()
        if 'Tasks' in selected_paths:
            classify_tasks()
            visit(checked_path(root, 'Tasks'), discovery=True, top=True)''', '''        before_task()
        task_root = checked_path(root, 'Tasks')
        missing_context = 'Tasks' not in selected_paths
        fail(not missing_context or not task_root.exists(), 'guard_stale',
             'Canonical Task root appeared during the final target check.')
        classify_tasks(True)
        visit(task_root, discovery=True, top=True)
        fail(not missing_context or len(task_inventory) == 1 and not task_root.exists(), 'guard_stale',
             'Canonical Task root appeared during the final target check.')''')
        start = source.index('        contract, adapters, self.context = _context(root, self.selected, arguments, task_shapes=self._task_shapes)')
        stop = source.index('        facts = observed if observed is not None', start)
        original = source[start:stop].splitlines(keepends=True)
        checks = ''.join('    ' + line for line in original[1:-1])
        source = source[:start] + '''        matches = []

        def check_action(contract, adapters):
            nonlocal matches
''' + checks + '''
        if family == 'task' and self.targets == ('Tasks',):
            task_inventory = {}
            contract, adapters, self.context = _context(root, self.selected, arguments, task_shapes=self._task_shapes,
                                                        final_task=(task_inventory, check_action))
        else:
            task_inventory = None
            contract, adapters, self.context = _context(root, self.selected, arguments, task_shapes=self._task_shapes)
            check_action(contract, adapters)
        self.pre = task_inventory or _snapshot(root, targets, task_store=family == 'task',
                                               task_shapes=self._task_shapes)
''' + source[stop:]

    raw = source.encode()
    compile(raw, ENGINE, "exec")
    candidate = EVIDENCE / "candidate" / ENGINE
    candidate.parent.mkdir(parents=True, exist_ok=True)
    with candidate.open("xb") as stream:
        stream.write(raw)
    with (EVIDENCE / "changes.diff").open("x", encoding="utf-8") as stream:
        stream.writelines(difflib.unified_diff(preimage.decode().splitlines(keepends=True),
                                               source.splitlines(keepends=True), f"a/{ENGINE}", f"b/{ENGINE}"))
    manifest = {"installed_preimage": ref(ENGINE), "candidate": ref(candidate), "patch": ref(EVIDENCE / "changes.diff")}
    with (EVIDENCE / "candidate-manifest.json").open("xb") as stream:
        stream.write(encoded(manifest))
    print(encoded(manifest).decode(), end="")


if __name__ == "__main__":
    prepare()
