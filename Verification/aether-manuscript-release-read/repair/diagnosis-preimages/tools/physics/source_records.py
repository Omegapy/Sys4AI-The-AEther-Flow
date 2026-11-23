"""Project-local source and Task provenance checks, independent of a build runtime.

Adapted from Mathematics run_confined/validate_delivery. These are cooperative
path/owner checks, not OS confinement or scientific certification.
"""
from __future__ import annotations

import hashlib
import json
import math
import os
from pathlib import Path
import re
import stat
import sys

ROOT = Path(__file__).resolve().parents[2]


class RecordError(ValueError):
    pass


def require(condition, code):
    if not condition:
        raise RecordError(code)


def safe_relative(value):
    require(isinstance(value, str) and re.fullmatch(r'[A-Za-z0-9_.\-/]+', value), 'path_syntax')
    path = Path(value)
    require(not path.is_absolute() and all(x not in ('', '.', '..') for x in value.split('/')), 'path_escape')
    return path


def local_path(value, *, regular=False):
    require('..' not in Path(value).parts, 'traversal')
    path = Path(os.path.abspath(value))
    require(path.is_relative_to(ROOT), 'outside_project')
    current = ROOT
    for part in path.relative_to(ROOT).parts:
        current /= part
        require(not current.is_symlink(), 'symlink')
        if current.exists():
            require(part in os.listdir(current.parent), 'case_alias')
    if regular:
        info = path.stat()
        require(stat.S_ISREG(info.st_mode) and info.st_nlink == 1, 'not_regular_or_alias')
    return path


def sha(path):
    digest = hashlib.sha256()
    with Path(path).open('rb') as stream:
        for chunk in iter(lambda: stream.read(65536), b''):
            digest.update(chunk)
    return digest.hexdigest()


def _decode_json(raw):
    """Parse the same captured bytes after their size and digest gates."""
    def pairs(items):
        value = {}
        for key, item in items:
            require(key not in value, 'duplicate_json_key')
            value[key] = item
        return value
    def nonfinite(value):
        raise RecordError('nonfinite_json')
    def finite_float(value):
        parsed = float(value)
        require(math.isfinite(parsed), 'nonfinite_json')
        return parsed
    return json.loads(raw, object_pairs_hook=pairs, parse_constant=nonfinite,
                      parse_float=finite_float)


def load_json(path, *, maximum=250000):
    """Bounded JSON only; this is not a size cap on referenced source/PDF assets."""
    path = local_path(path, regular=True)
    require(path.stat().st_size <= maximum, 'bounded_json_size')
    return _decode_json(path.read_bytes())


def _task_bytes(path, limit):
    """Capture one stable regular file within its exact selected Task bound."""
    path = local_path(path, regular=True)
    fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
    with os.fdopen(fd, 'rb') as stream:
        before = os.fstat(stream.fileno())
        require(stat.S_ISREG(before.st_mode) and before.st_nlink == 1, 'not_regular_or_alias')
        require(before.st_size <= limit, 'bounded_task_size')
        raw = stream.read(limit + 1)
        after = os.fstat(stream.fileno())
    current = local_path(path, regular=True).stat()
    identity = lambda info: (info.st_dev, info.st_ino, info.st_size, info.st_mtime_ns, info.st_ctime_ns)
    require(len(raw) <= limit, 'bounded_task_size')
    require(identity(before) == identity(after) == identity(current), 'task_changed_during_read')
    return raw


def reference(ref, reads=None):
    require(isinstance(ref, dict) and set(ref) == {'path', 'sha256'}, 'reference_fields')
    require(isinstance(ref['sha256'], str) and re.fullmatch(r'[0-9a-f]{64}', ref['sha256']), 'reference_digest')
    raw = str(safe_relative(ref['path']))
    if reads is not None:
        require(any(raw == p or raw.startswith(p.rstrip('/') + '/') for p in reads), 'reference_read_scope')
    path = local_path(ROOT / raw, regular=True)
    require(sha(path) == ref['sha256'], 'changed_reference:' + raw)
    return path


def task_provider():
    # This installed adapter preflights the whole actual pinned provider before
    # loading it. A neighboring project or changed owner cannot substitute.
    scripts = str(ROOT / '.agents/skills/collaborate/scripts')
    if scripts not in sys.path:
        sys.path.insert(0, scripts)
    from collaboration_task import task_module
    return task_module(ROOT)


def _task_snapshot(binding, admission=None):
    """Provider-bounded current or exact retained bytes; no historical write lease."""
    require(isinstance(binding, dict) and set(binding) == {
        'task_path', 'assignment', 'actor', 'execution', 'generation'}, 'scope_binding')
    path = local_path(ROOT / safe_relative(binding['task_path']), regular=True)
    require(path.name == 'task.json' and path.parent.parent == ROOT / 'Tasks', 'scope_task')
    owner = task_provider()
    try:
        policy = owner.capacity_policy(path.parent) if owner._collaboration_profile == 'current' else None
        limit = policy['state_max_bytes'] if policy is not None else owner.MAX_JSON_BYTES
        raw = _task_bytes(path, limit)
        task = _decode_json(raw)
        require(isinstance(task, dict), 'scope_task_shape')
        if owner._collaboration_profile == 'current':
            owner.state_capacity(task, path.parent)
        require(not owner.validate_state_shape(task, path.parent, raw.decode('utf-8')), 'scope_task_shape')
    except owner.TaskError as exc:
        raise RecordError('scope_task_owner:' + exc.code) from exc
    if admission is None:
        return task, owner, path.parent, raw
    require(isinstance(admission, dict) and set(admission) == {'path', 'sha256'}, 'reference_fields')
    require(isinstance(admission['sha256'], str) and re.fullmatch(r'[0-9a-f]{64}', admission['sha256']), 'reference_digest')
    saved = local_path(ROOT / safe_relative(admission['path']), regular=True)
    captured = _task_bytes(saved, limit)
    require(hashlib.sha256(captured).hexdigest() == admission['sha256'], 'changed_reference:' + admission['path'])
    historical = _decode_json(captured)
    try:
        require(isinstance(historical, dict) and not owner.validate_state_shape(
            historical, path.parent, captured.decode('utf-8')), 'owner_admission_shape')
    except owner.TaskError as exc:
        raise RecordError('owner_admission_owner:' + exc.code) from exc
    require(historical['task_id'] == task['task_id'], 'owner_admission_task')
    o = historical['orchestration']; a = o['assignments'].get(binding['assignment'])
    if a is not None and a['function'] == 'manager':
        require(o['manager_id'] == binding['assignment'] and o['writer'] == binding['actor']
                and a['native_id'] == binding['actor'] and o['execution_id'] == binding['execution']
                and o['generation'] == binding['generation'] and a['generation'] == binding['generation']
                and o['stage'] == 'active' and a['state'] == 'active' and a['native_receipt']
                and a['role_reads'], 'manager_approval_authority')
        require(sum(saved.parent == ROOT / safe_relative(w) for w in a['fit']['writes']) == 1,
                'manager_admission_exact_grant')
    else:
        scope = _scope_from_record(binding, historical, writing=True, owner=owner)
        if scope.relative_to(ROOT).parts[:2] == ('Verification', 'aether-human-readable-workflow'):
            try:
                owner.orch.edition_admission_history(task, historical, binding['assignment'])
            except owner.orch.OrchestrationError as exc:
                raise RecordError('scope_edition_owner:' + exc.code) from exc
        require(saved.is_relative_to(scope), 'owner_admission_namespace')
    return historical, owner, path.parent, captured


def task_record(binding, admission=None):
    """Read an exact Task/admission through the complete pinned owner provider."""
    return _task_snapshot(binding, admission)[0]


def _task(binding):
    task, owner, folder, _ = _task_snapshot(binding)
    return task, owner, folder


def _scope_from_record(binding, task, *, writing, owner=None):
    orchestration = task['orchestration']
    assignment = orchestration['assignments'].get(binding['assignment'])
    require(assignment is not None and assignment['native_id'] == binding['actor']
            and orchestration['execution_id'] == binding['execution']
            and orchestration['generation'] == binding['generation']
            and assignment['generation'] == binding['generation'], 'scope_lease')
    if writing:
        require(assignment['state'] == 'active' and orchestration['stage'] == 'active'
                and assignment['native_receipt'] and assignment['role_reads'], 'scope_lease')
    candidates = [Path(binding['task_path']).parent / 'artifacts/orchestration/work' / binding['assignment'],
                  Path('Verification/aether-initialization') / task['task_id'] / 'work' / binding['assignment'],
                  Path('Verification/aether-lean-typst-migration') / task['task_id'] / 'work' / binding['assignment']]
    edition = Path('Verification/aether-human-readable-workflow') / task['task_id'] / 'work' / binding['assignment']
    if str(edition) in assignment['fit']['writes']:
        owner = task_provider() if owner is None else owner
        folder = ROOT / safe_relative(binding['task_path']).parent
        try:
            selected = owner.orch.edition_work_scope(task, orchestration, assignment, ROOT, folder)
        except owner.orch.OrchestrationError as exc:
            raise RecordError('scope_edition_owner:' + exc.code) from exc
        require(selected == edition.as_posix(), 'scope_write_grant')
        candidates.append(edition)
    permitted = [p for p in candidates if str(p) in assignment['fit']['writes']]
    require(len(permitted) == 1, 'scope_write_grant')
    return local_path(ROOT / permitted[0])


def admitted_scope(binding):
    """Current exact native lease, with the installed owner's versioned gates."""
    task, owner, folder = _task(binding)
    scope = _scope_from_record(binding, task, writing=True, owner=owner)

    def check(current):
        o = current['orchestration']
        a = owner.orch.producer(o, binding['assignment'])
        owner.orch.role(a['role'], ROOT)
        if owner._collaboration_profile == 'current':
            owner.orch.role_reads(a, a['role_reads'], current_input=True)
        else:
            owner.orch.role_reads(a, a['role_reads'])
        for ref in a['context']:
            reference(ref)
        if a['subtask_id'] is not None:
            owner.orch.current_subtask(o, a['subtask_id'], current, ROOT, folder)
            owner.orch.require_input_packet(o, a, current, ROOT, folder)

    (owner.orch.versioned(check) if owner._collaboration_profile == 'current' else check)(task)
    return scope


def retained_scope(binding, admission):
    """Exact historical admission proves provenance only, never a current lease."""
    historical, owner, _, _ = _task_snapshot(binding, admission)
    scope = _scope_from_record(binding, historical, writing=True, owner=owner)

    return scope


def freshness(*args, **kwargs):
    """Only the delivery owner may establish a current reviewed PDF."""
    try:
        from validate_delivery import freshness as delivery_freshness
    except ModuleNotFoundError as exc:
        if exc.name != 'validate_delivery':
            raise
        raise RecordError('physics_delivery_validator_unavailable') from exc
    return delivery_freshness(*args, **kwargs)
