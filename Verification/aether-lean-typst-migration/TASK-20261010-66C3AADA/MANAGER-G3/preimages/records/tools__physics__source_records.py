"""Project-local source and Task provenance checks, independent of a build runtime.

Adapted from Mathematics run_confined/validate_delivery. These are cooperative
path/owner checks, not OS confinement or scientific certification.
"""
from __future__ import annotations

import hashlib
import json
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
    if regular:
        info = path.stat()
        require(stat.S_ISREG(info.st_mode) and info.st_nlink == 1, 'not_regular_or_alias')
    return path


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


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


def _task(binding):
    require(isinstance(binding, dict) and set(binding) == {
        'task_path', 'assignment', 'actor', 'execution', 'generation'}, 'scope_binding')
    path = local_path(ROOT / safe_relative(binding['task_path']), regular=True)
    require(path.name == 'task.json' and path.is_relative_to(ROOT / 'Tasks'), 'scope_task')
    raw = path.read_text()
    task = json.loads(raw)
    owner = task_provider()
    require(not owner.validate_state_shape(task, path.parent, raw), 'scope_task_shape')
    return task, owner, path.parent


def _scope_from_record(binding, task, *, writing):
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
                  Path('Verification/aether-initialization') / task['task_id'] / 'work' / binding['assignment']]
    permitted = [p for p in candidates if str(p) in assignment['fit']['writes']]
    require(len(permitted) == 1, 'scope_write_grant')
    return local_path(ROOT / permitted[0])


def admitted_scope(binding):
    """Current exact native lease, with the installed owner's versioned gates."""
    task, owner, folder = _task(binding)
    scope = _scope_from_record(binding, task, writing=True)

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
    current, owner, folder = _task(binding)
    saved = reference(admission)
    raw = saved.read_text()
    historical = json.loads(raw)
    require(not owner.validate_state_shape(historical, folder, raw), 'owner_admission_shape')
    require(historical['task_id'] == current['task_id'], 'owner_admission_task')
    scope = _scope_from_record(binding, historical, writing=True)
    require(saved.is_relative_to(scope), 'owner_admission_namespace')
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
