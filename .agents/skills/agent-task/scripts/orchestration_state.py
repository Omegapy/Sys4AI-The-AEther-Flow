"""Typed cooperative orchestration state. No native tools or external services.

Only task_state.py publishes this state, using its existing response transaction.
Receipts are evidence supplied by the coordinator, not OS authentication.
"""
from __future__ import annotations

import copy
from contextlib import contextmanager
from contextvars import ContextVar
from functools import wraps
import hashlib
import importlib.util
import json
import math
import os
from pathlib import Path
import re
import stat
import sys
import time


# Share one protected live-context module across independently loaded owners.
_native_path = Path(__file__).with_name('native_observations.py').resolve()
_native_name = 'sys4ai_native_observations_v1_' + hashlib.sha256(str(_native_path).encode()).hexdigest()
if _native_name in sys.modules:
    native = sys.modules[_native_name]
    if Path(native.__file__).resolve() != _native_path:
        raise ImportError('Native observation helper belongs to another installation.')
else:
    _native_spec = importlib.util.spec_from_file_location(_native_name, _native_path)
    native = importlib.util.module_from_spec(_native_spec)
    sys.modules[_native_name] = native
    _native_spec.loader.exec_module(native)
_native_version = ContextVar('orchestration_native_version', default=1)
_native_session = ContextVar('orchestration_native_session', default=None)
_native_origin = ContextVar('orchestration_controller_origin', default=None)
_native_protocol = ContextVar('orchestration_native_protocol', default=None)


_publication_spec = importlib.util.spec_from_file_location(
    'sys4ai_publication_evidence', Path(__file__).with_name('publication_evidence.py'))
_publication_evidence = importlib.util.module_from_spec(_publication_spec)
_publication_spec.loader.exec_module(_publication_evidence)


def versioned(function):
    @wraps(function)
    def wrapped(value, *args, **kwargs):
        o = value.get('orchestration', value)
        token = _native_version.set(o.get('version', 1))
        selected_protocol = _native_protocol.set(o.get('native_protocol'))
        session = _native_session.set(native.protocol_key(o.get('native_protocol')))
        origin = _native_origin.set(o.get('controller_origin'))
        try:
            return function(value, *args, **kwargs)
        except native.NativeError as exc:
            raise OrchestrationError('ORCH_NATIVE_PROTOCOL', str(exc)) from exc
        finally:
            _native_version.reset(token); _native_session.reset(session); _native_origin.reset(origin); _native_protocol.reset(selected_protocol)
    return wrapped


class OrchestrationError(ValueError):
    def __init__(self, code, message):
        self.code = code
        super().__init__(message)


def need(condition, code, message):
    if not condition:
        raise OrchestrationError(code, message)


def keys(value, required, optional=()):
    need(isinstance(value, dict), 'ORCH_OBJECT', 'Expected an object.')
    need(set(required) <= set(value) and set(value) <= set(required) | set(optional),
         'ORCH_FIELDS', 'Missing or unsupported orchestration fields: ' + ', '.join(sorted(set(value) ^ set(required))))


_TEXT_C0 = re.compile(r'[\x00-\x08\x0b-\x1f]')


def text(value, nullable=False):
    need((nullable and value is None) or (isinstance(value, str) and value.strip() and len(value) <= 20000 and (not _TEXT_C0.search(value) if type(value) is str else not any(ord(c) < 32 and c not in '\n\t' for c in value))), 'ORCH_TEXT', 'Expected bounded nonblank text.')


def ident(value):
    need(isinstance(value, str) and re.fullmatch(r'[A-Za-z][A-Za-z0-9_-]{0,95}', value), 'ORCH_ID', 'Invalid stable record ID.')


def digest(value):
    need(isinstance(value, str) and re.fullmatch(r'[0-9a-f]{64}', value), 'ORCH_DIGEST', 'Expected a SHA256 digest.')


def integer(value, minimum=0):
    need(type(value) is int and value >= minimum, 'ORCH_INTEGER', 'Expected an integer in range.')


def strings(value, nonempty=False):
    need(isinstance(value, list) and len(value) <= 500 and (not nonempty or value), 'ORCH_LIST', 'Expected a bounded text array.')
    for item in value:
        text(item)
    need(len(value) == len(set(value)), 'ORCH_DUPLICATE', 'Duplicate list item.')


def sha(data):
    return hashlib.sha256(data).hexdigest()


def hash_json(value):
    return sha(json.dumps(value, sort_keys=True, separators=(',', ':'), ensure_ascii=False).encode())


def task_digest(task):
    return hash_json({k: task[k] for k in ('description', 'definition_of_done')})


def confined(root, raw, *, must_exist=False):
    text(raw)
    p = Path(raw)
    need(not p.is_absolute() and '..' not in p.parts and p.parts and not any(ord(c) < 32 for c in raw), 'ORCH_PATH', 'Expected a confined relative path.')
    target = root / p
    cursor = root
    for part in p.parts:
        cursor /= part
        need(not cursor.is_symlink(), 'ORCH_SYMLINK', 'Symlink components are prohibited.')
    need(target.resolve().is_relative_to(root.resolve()), 'ORCH_PATH', 'Path escapes the owning root.')
    if must_exist:
        need(target.is_file() and target.stat().st_size <= 250000, 'ORCH_FILE', 'Evidence must be a bounded regular file.')
    return target


def evidence(value, root=None):
    keys(value, ('path', 'sha256'))
    text(value['path']); digest(value['sha256'])
    if root is not None:
        p = confined(root, _publication_evidence.evidence_path(value, root), must_exist=True)
        need(sha(p.read_bytes()) == value['sha256'], 'ORCH_EVIDENCE_CHANGED', 'Inspected evidence bytes changed: ' + value['path'])


def evidence_list(values, root=None, nonempty=False):
    need(isinstance(values, list) and len(values) <= 200 and (not nonempty or values), 'ORCH_EVIDENCE', 'Expected bounded evidence references.')
    for value in values:
        evidence(value, root)


_FAMILY_TASK_ID = 'TASK-20261010-66C3AADA'
_FAMILY_EXECUTION = 'EXEC-LEAN-TYPST-20261010'
_FAMILY_TASK_FOLDER = 'Task-full-lean-4-and-typst-migration-2026-10-10--66C3AADA'
_FAMILY_ASSIGNMENT = 'G6-FAMILY-DELIVERY-WORKER'
_FAMILY_SUBTASK = 'FAMILY-DELIVERY'
_FAMILY_FILE = 'Research/manuscript-family.json'
_FAMILY_WORK = f'Verification/aether-lean-typst-migration/{_FAMILY_TASK_ID}/work/{_FAMILY_ASSIGNMENT}/'
_FAMILY_PDF_LIMIT = 8 * 1024 * 1024
_FAMILY_PDFS = {
    'aether-flow-ontology': 'aether-flow-ontology/aether_flow_ontology.pdf',
    **{f'aether-flow-{name}': f'aether-flow-ontology/aether_flow_manuscript-sets/PDF/aether_flow_{name.replace("-", "_")}.pdf'
       for name in ('consistency', 'dynamics', 'exact-closure-flagship-article', 'exact-closure-note',
                    'exact-closure-sequence-overview', 'foundations', 'geometry', 'relativistic-recovery')},
}


@contextmanager
def _open_family_file(root, raw):
    path = Path(raw)
    need(not path.is_absolute() and path.parts and '..' not in path.parts and path.as_posix() == raw
         and '\\' not in raw and not any(ord(char) < 32 for char in raw),
         'ORCH_PATH', 'Expected a confined publication evidence path.')
    directory = os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW
    fd = os.open(root, directory)
    try:
        for part in path.parts[:-1]:
            need(part in os.listdir(fd), 'ORCH_PATH', 'Publication path casing differs from the current file.')
            child = os.open(part, directory, dir_fd=fd)
            os.close(fd)
            fd = child
        need(path.name in os.listdir(fd), 'ORCH_PATH', 'Publication path casing differs from the current file.')
        child = os.open(path.name, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK, dir_fd=fd)
        os.close(fd)
        fd = child
        yield fd
    finally:
        os.close(fd)


def _family_identity(info):
    return (info.st_dev, info.st_ino, info.st_size, info.st_nlink, info.st_mode,
            info.st_mtime_ns, info.st_ctime_ns)


def _read_family_file(root, raw, expected=None, *, pdf=False, mode=None):
    limit = _FAMILY_PDF_LIMIT if pdf else 250000
    content = bytearray()
    hashed = hashlib.sha256()
    size = 0
    try:
        with _open_family_file(root, raw) as fd:
            before = os.fstat(fd)
            need(stat.S_ISREG(before.st_mode) and before.st_nlink == 1 and before.st_size <= limit,
                 'ORCH_FILE', 'Publication evidence must be a bounded unaliased regular file.')
            if mode is not None:
                need(type(mode) is int and stat.S_IMODE(before.st_mode) == mode,
                     'ORCH_FAMILY_PUBLICATION', 'Current publication mode differs from exact preflight: ' + raw)
            while chunk := os.read(fd, min(65536, limit + 1 - size)):
                if pdf and size == 0:
                    need(chunk.startswith(b'%PDF-'), 'ORCH_FILE', 'Selected canonical PDF has an invalid header.')
                size += len(chunk)
                need(size <= limit, 'ORCH_FILE', 'Publication evidence exceeded its byte bound.')
                hashed.update(chunk)
                if not pdf:
                    content.extend(chunk)
            after = os.fstat(fd)
            with _open_family_file(root, raw) as current:
                need(size == before.st_size and _family_identity(before) == _family_identity(after)
                     == _family_identity(os.fstat(current)), 'ORCH_EVIDENCE_CHANGED',
                     'Publication evidence changed during current-file inspection: ' + raw)
    except OSError as exc:
        raise OrchestrationError('ORCH_FILE', 'Cannot open publication evidence: ' + raw) from exc
    if expected is not None:
        need(hashed.hexdigest() == expected, 'ORCH_EVIDENCE_CHANGED',
             'Inspected publication bytes changed: ' + raw)
    if pdf:
        need(size > 0, 'ORCH_FILE', 'Selected canonical PDF is empty.')
        return None

    def unique_pairs(pairs):
        result = {}
        for key, item in pairs:
            need(key not in result, 'ORCH_FAMILY_PUBLICATION', 'Duplicate publication JSON key.')
            result[key] = item
        return result

    def reject_nonfinite(_):
        raise OrchestrationError('ORCH_FAMILY_PUBLICATION', 'Invalid publication JSON number.')

    try:
        value = json.loads(content, object_pairs_hook=unique_pairs, parse_constant=reject_nonfinite)
    except (UnicodeError, json.JSONDecodeError, RecursionError) as exc:
        raise OrchestrationError('ORCH_FAMILY_PUBLICATION', 'Invalid publication JSON: ' + raw) from exc
    need(isinstance(value, dict), 'ORCH_FAMILY_PUBLICATION', 'Publication evidence must be one JSON object.')
    return value


def _selected_family_assignment(task, o, assignment, root, folder):
    return (task.get('task_id') == _FAMILY_TASK_ID and folder == root / 'Tasks' / _FAMILY_TASK_FOLDER
            and o.get('version') == 1 and o.get('execution_id') == _FAMILY_EXECUTION and o.get('generation') == 6
            and assignment.get('assignment_id') == _FAMILY_ASSIGNMENT and assignment.get('subtask_id') == _FAMILY_SUBTASK
            and assignment.get('generation') == o['generation']
            and assignment.get('function') in ('worker', 'implementer'))


def _family_project(root):
    project = _read_family_file(root, 'project.json')
    need(project.get('project_id') == 'sys4ai-the-aether-flow', 'ORCH_FAMILY_PUBLICATION',
         'Publication project identity differs from the selected Task.')


# This project-specific route selects one approved plan and the canonical Task.
# Ordinary Task evidence and the separate migration exception keep their limits.
_EDITION_PROJECT = 'sys4ai-the-aether-flow'
_EDITION_TASK = 'TASK-20261115-13533EC8'
_EDITION_TASK_FOLDER = 'Task-ther-flow-human-readable-research-workflow-plan-20261115-106-2026-11-15--13533EC8'
_EDITION_EXECUTION = 'EXEC-20261115-1065D00E-R2'
_EDITION_PLAN = _publication_evidence.APPROVED_PLAN
_EDITION_MANIFEST_SCHEMA = {
    'path': 'tools/physics/schema/artifact-manifest-v3.json',
    'sha256': '4a773768ec3bdf38b898b2f19747046832194cf9f955bb456a498a992807181b',
}
_EDITION_WORK = f'Verification/aether-human-readable-workflow/{_EDITION_TASK}/work'
_EDITION_PILOT = 'Research/Problems/observer-rest-projector/migration-v2'
_EDITION_PILOT_ID = 'observer-rest-projector-pilot'
_EDITION_PILOT_POINTER = _EDITION_PILOT + '/research-manifest-v3.json'
_EDITION_PILOT_PDF = _EDITION_PILOT + '/observer-rest-projector-pilot.pdf'
_EDITION_METADATA_BYTES = 250000
# Exact selected Task state bound for live and retained edition admission.
_EDITION_TASK_BYTES = 26_000_000
_EDITION_JOB_BYTES = 128 * 1024 * 1024
_EDITION_JOB_SECONDS = 300
_EDITION_WINDOW = 20
_EDITION_WINDOW_BYTES = 32768
_EDITION_NODE_ITEMS = 32
_EDITION_NODE_READS = 256
_EDITION_OPERATIONS = {
    'part_build': ('part_pdf',),
    'publication': ('installed_pdf', 'legacy_pdf'),
}
_edition_active_job = ContextVar('orchestration_edition_active_job', default=None)


@contextmanager
def _edition_job():
    current = _edition_active_job.get()
    if current is not None:
        yield
        return
    token = _edition_active_job.set({'remaining': _EDITION_JOB_BYTES,
                                     'deadline': time.monotonic() + _EDITION_JOB_SECONDS})
    try:
        yield
    finally:
        _edition_active_job.reset(token)


def _edition_selected(task, o, root, folder):
    return (task.get('task_id') == _EDITION_TASK and folder == root / 'Tasks' / _EDITION_TASK_FOLDER
            and o.get('version') == 1 and o.get('execution_id') == _EDITION_EXECUTION)


def edition_work_scope(task, o, assignment, root, folder, *, purpose='write'):
    scope = _edition_scope(task, o, assignment, root, folder, purpose=purpose)
    if scope:
        _edition_json(root, _publication_evidence.work_scope_plan(
            _EDITION_PLAN, task, o, assignment, root, folder, purpose, require=_edition_require))
    return scope


def edition_read_admissions(task, root, folder):
    selected = _edition_selected(task, task['orchestration'], root, folder)
    return _publication_evidence.read_admissions(task, root, folder, selected=selected)


def edition_role(value, root, task, purpose):
    archive = _publication_evidence.role_reader(task, root, purpose)
    role(value, root, roles_root=confined(root, archive) if archive else root)


def _edition_scope(task, o, assignment, root, folder, *, purpose):
    """Select the plan-bound physics workspace from the exact Task authority."""
    if not _edition_selected(task, o, root, folder):
        return None
    aid = assignment['assignment_id']
    ident(aid)
    scope = f'{_EDITION_WORK}/{aid}'
    if scope not in assignment['fit']['writes']:
        return None
    _edition_require(_edition_json(root, {'path': 'project.json'}).get('project_id') == _EDITION_PROJECT,
                     'The project identity differs from the selected plan.')
    stages = {'write': ('active',), 'result': ('active', 'finished'), 'observation': ('active', 'stopping', 'stopped')}
    states = {'write': ('active',), 'result': ('active', 'completed'),
              'observation': ('active', 'stop_requested', 'completed', 'stopped', 'failed')}
    sid = assignment['subtask_id']
    subtask = o['subtasks'].get(sid)
    manager = o['assignments'].get(o['manager_id'])
    _edition_require(o['stage'] in stages[purpose] and manager and manager['function'] == 'manager'
                     and manager['state'] == 'active' and manager['generation'] == o['generation']
                     and manager['native_id'] == o['writer'] and manager['native_receipt'] and manager['role_reads']
                     and receipt(manager['native_receipt'], launch=True) == manager['native_id'],
                     'The selected Task has no matching current manager and writer.')
    _edition_require(o['assignments'].get(aid) == assignment and assignment['function'] in ('worker', 'implementer')
                     and assignment['state'] in states[purpose] and assignment['generation'] == o['generation']
                     and assignment['native_receipt'] and assignment['role_reads']
                     and receipt(assignment['native_receipt'], launch=True) == assignment['native_id']
                     and subtask and assignment['baseline'] == subtask['digest'] and assignment['round'] == subtask['round'],
                     'The selected edition worker lacks matching native admission and current inputs.')
    role_reads(manager, manager['role_reads'])
    role_reads(assignment, assignment['role_reads'])
    _edition_require(all(_EDITION_PLAN in refs for refs in (o['source_refs'], assignment['context'],
                     subtask['baseline']['inputs']))
                     and any(re.match(r'PLAN-20261115-1065D00E r2 / TASK-(?:00[1-9]|01[0-9]|02[0-6])\b', item)
                             for item in subtask['baseline']['requirements']),
                     'The approved plan and work operation are absent from the exact Task input.')
    return scope


def _edition_require(ok, message):
    need(ok, 'ORCH_EDITION_ASSET', message)


def _edition_read(root, raw, *, limit, expected=None, size=None, mode=None, pdf=False, capture=False, deadline=None):
    """Read one confined descriptor and corroborate that its named file stayed current."""
    hashed = hashlib.sha256()
    data = bytearray() if capture else None
    count = 0
    job = _edition_active_job.get()
    if job is not None:
        limit = min(limit, job['remaining'])
        deadline = min(deadline, job['deadline']) if deadline is not None else job['deadline']
    try:
        with _open_family_file(root, raw) as fd:
            before = os.fstat(fd)
            _edition_require(stat.S_ISREG(before.st_mode) and before.st_nlink == 1 and before.st_size <= limit,
                             'Edition evidence exceeds its bounded regular-file grant: ' + raw)
            _edition_require((size is None or size == before.st_size)
                             and (mode is None or mode == stat.S_IMODE(before.st_mode)),
                             'Edition evidence differs from the exact size or mode: ' + raw)
            while True:
                _edition_require(deadline is None or time.monotonic() < deadline,
                                 'Edition evidence exceeded the current verification job time bound: ' + raw)
                chunk = os.read(fd, min(65536, limit + 1 - count))
                if not chunk:
                    break
                if pdf and count == 0:
                    _edition_require(chunk.startswith(b'%PDF-'), 'Edition PDF signature differs: ' + raw)
                count += len(chunk)
                _edition_require(count <= limit, 'Edition evidence exceeded its remaining byte envelope: ' + raw)
                hashed.update(chunk)
                if data is not None:
                    data.extend(chunk)
            identity = _family_identity(before)
            with _open_family_file(root, raw) as current:
                need(count == before.st_size and identity == _family_identity(os.fstat(fd))
                     == _family_identity(os.fstat(current)), 'ORCH_EVIDENCE_CHANGED',
                     'Edition evidence changed during current-file inspection: ' + raw)
    except OSError as exc:
        raise OrchestrationError('ORCH_FILE', 'Cannot reopen confined edition evidence: ' + raw) from exc
    actual = hashed.hexdigest()
    if job is not None:
        job['remaining'] -= count
    need(expected is None or actual == expected, 'ORCH_EVIDENCE_CHANGED',
         'Edition evidence bytes changed: ' + raw)
    return data, actual, identity


def _edition_decode(raw):
    def pairs(items):
        value = {}
        for key, item in items:
            _edition_require(key not in value, 'Duplicate edition evidence JSON field.')
            value[key] = item
        return value

    def nonfinite(_):
        raise OrchestrationError('ORCH_EDITION_ASSET', 'Nonfinite edition evidence JSON number.')

    def finite_float(raw):
        value = float(raw)
        return value if math.isfinite(value) else nonfinite(raw)

    try:
        value = json.loads(raw, object_pairs_hook=pairs, parse_constant=nonfinite, parse_float=finite_float)
    except (UnicodeError, ValueError, RecursionError) as exc:
        if isinstance(exc, OrchestrationError):
            raise
        raise OrchestrationError('ORCH_EDITION_ASSET', 'Malformed edition evidence JSON.') from exc
    _edition_require(isinstance(value, dict), 'Edition evidence must be one JSON object.')
    return value


def _edition_json(root, ref, *, limit=_EDITION_METADATA_BYTES):
    if set(ref) != {'path'}:
        evidence(ref)
    data, _, _ = _edition_read(root, ref['path'], limit=limit, expected=ref.get('sha256'), capture=True)
    return _edition_decode(data)


def _edition_relative(raw, scope):
    path = Path(raw)
    parent = Path(scope)
    return (path.as_posix() == raw and '..' not in path.parts and '\\' not in raw
            and path.is_relative_to(parent) and path != parent)


def _edition_kind(value, kind, fields, *, version=2):
    keys(value, ('schema_version', 'kind', *fields.split()))
    _edition_require(type(value['schema_version']) is int and value['schema_version'] == version
                     and value['kind'] == kind, 'Unexpected edition evidence kind or version: ' + kind)
    return value


def _edition_product_root(work_kind, work_id, edition):
    _edition_require(isinstance(edition, str) and re.fullmatch('[0-9a-f]{32}', edition),
                     'Invalid immutable edition identity.')
    if work_kind == 'manuscript':
        _edition_require(work_id in _FAMILY_PDFS, 'Unknown logical manuscript.')
        return f'aether-flow-ontology/editions/{work_id}/{edition}'
    _edition_require(work_kind == 'research_pilot' and work_id == _EDITION_PILOT_ID,
                     'Unknown research pilot.')
    return f'{_EDITION_PILOT}/editions/{work_id}/{edition}'


_EDITION_ROW_FIELDS = {
    'asset': 'position role path sha256 bytes mode',
    'coverage_interval': 'position first count receipt',
    'part': 'position part_id title composition inputs label_inventory prerequisites content_map destination',
    'part_result': 'position part_id candidate',
    'release': 'position work_id accepted_edition expected_installed_descriptor predecessor_edition',
    'installed_part': 'position part_id pdf bytes mode',
    'alias': 'position work_id path expected_sha256 mode candidate_pdf predecessor_pdf',
}


class _EditionTable:
    """Read one exact typed table through bounded position windows."""
    def __init__(self, reader, ref, kind, subject, check_current):
        evidence(ref)
        self.read, self.ref, self.kind, self.subject = reader, ref, kind, subject
        self.current = check_current
        self.table = self._header()
        self.count = self.table['count']

    def _header(self):
        root = _edition_kind(self.read(self.ref), 'ordered_table',
                             'row_kind subject count root_node')
        integer(root['count'])
        _edition_require(root['row_kind'] == self.kind and root['subject'] == self.subject
                         and (root['root_node'] is None) == (root['count'] == 0),
                         'Edition table root or subject differs from the expected input.')
        if root['root_node'] is not None:
            evidence(root['root_node'])
        return root

    def _node(self, ref, first, count, opened):
        evidence(ref)
        path = ref['path'].casefold()
        if path in opened:
            seen_ref, seen_first, seen_count, node = opened[path]
            _edition_require((ref, first, count) == (seen_ref, seen_first, seen_count),
                             'Edition table reuses a node with another identity or range.')
            return node
        _edition_require(len(opened) < _EDITION_NODE_READS, 'Edition table window exceeded its node reads.')
        node = self.read(ref)
        kind = node.get('kind')
        _edition_require(kind in ('branch', 'leaf'), 'Unsupported edition table node kind.')
        member = 'children' if kind == 'branch' else 'rows'
        keys(node, ('kind', 'first', 'count', member))
        integer(node['first'], 1)
        integer(node['count'], 1)
        entries = node[member]
        _edition_require((node['first'], node['count']) == (first, count) and isinstance(entries, list)
                         and 1 <= len(entries) <= _EDITION_NODE_ITEMS, 'Edition node range or size differs.')
        if kind == 'branch':
            end = first
            for row in entries:
                keys(row, ('first', 'count', 'node')); integer(row['first'], 1); integer(row['count'], 1)
                evidence(row['node'])
                _edition_require(row['first'] == end and row['count'] < count,
                                 'Edition table child ranges overlap or leave a gap.')
                end += row['count']
            _edition_require(end == first + count, 'Edition branch leaves an uncovered range.')
        else:
            _edition_require(len(entries) == count, 'Edition leaf leaves an uncovered row.')
            for position, row in enumerate(entries, first):
                keys(row, tuple(_EDITION_ROW_FIELDS[self.kind].split()))
                integer(row['position'], 1)
                _edition_require(row['position'] == position, 'Edition row position is duplicate or missing.')
        opened[path] = (ref, first, count, node)
        return node

    def _row(self, position, opened):
        ref, first, count = self.table['root_node'], 1, self.count
        while True:
            node = self._node(ref, first, count, opened)
            if node['kind'] == 'leaf':
                return node['rows'][position - first]
            child = next(row for row in node['children'] if row['first'] <= position < row['first'] + row['count'])
            ref, first, count = child['node'], child['first'], child['count']

    def window(self, first, count, *, exact=True):
        with _edition_job():
            return self._window(first, count, exact=exact)

    def _window(self, first, count, *, exact):
        integer(first, 1); integer(count, 1)
        _edition_require(count <= _EDITION_WINDOW and first + count - 1 <= self.count,
                         'Edition window falls outside the exact bounded table.')
        self.current()
        opened = {}
        rows = []
        size = 2
        for position in range(first, first + count):
            row = self._row(position, opened)
            size += len(json.dumps(row, ensure_ascii=False, separators=(',', ':')).encode()) + bool(rows)
            if size > _EDITION_WINDOW_BYTES:
                _edition_require(rows and not exact, 'Edition row or selected window exceeds its output bound.')
                break
            rows.append(row)
        for ref, _, _, _ in opened.values():
            self.read(ref)
        _edition_require(self._header() == self.table, 'Edition table changed during a window.')
        self.current()
        return rows

    def __iter__(self):
        first = 1
        while first <= self.count:
            rows = self.window(first, min(_EDITION_WINDOW, self.count - first + 1), exact=False)
            yield from rows
            first += len(rows)

    def at(self, position):
        return self.window(position, 1)[0]


def _edition_binding(assignment, o, task_path):
    return {'task_path': task_path, 'assignment': assignment['assignment_id'],
            'actor': assignment['native_id'], 'execution': o['execution_id'], 'generation': o['generation']}


def edition_admission_history(current, saved, assignment_id):
    _publication_evidence.admission_history(current, saved, assignment_id, require=_edition_require)


def _edition_policy_ref(o, assignment, root, folder):
    """Select a manager artifact already in both the baseline and native packet."""
    subtask = o['subtasks'].get(assignment['subtask_id'])
    if subtask is None:
        return None
    baseline = subtask['baseline']['inputs']
    candidate = []
    for artifact_id, row in o['artifacts'].items():
        if not artifact_id.startswith('edition-asset-policy-'):
            continue
        ref = {'path': (folder / row['path']).relative_to(root).as_posix(), 'sha256': row['sha256']}
        if ref not in baseline and ref not in assignment['context']:
            continue
        _edition_require(ref in baseline and ref in assignment['context']
                         and row['assignment_id'] == o['manager_id'] and row['generation'] == o['generation'],
                         'Edition asset policy must be registered by the current manager and bound in both inputs.')
        candidate.append(ref)
    _edition_require(len(candidate) <= 1, 'The assignment selects more than one edition asset policy.')
    return candidate[0] if candidate else None


class _EditionAssetEvidence:
    """Current Task, immutable producer records, and actual physical asset checks."""
    def __init__(self, task, o, assignment, root, folder, policy_ref, inspection):
        self.root, self.task, self.o, self.assignment = root, task, o, assignment
        self.folder = folder
        self.task_path = (folder / 'task.json').relative_to(root).as_posix()
        self.binding = _edition_binding(assignment, o, self.task_path)
        self.scope = edition_work_scope(task, o, assignment, root, folder, purpose=inspection)
        _edition_require(self.scope is not None, 'No exact current edition work grant.')
        plan_ref = _publication_evidence.work_scope_plan(
            _EDITION_PLAN, task, o, assignment, root, folder, inspection, require=_edition_require)
        self.anchors = (policy_ref, plan_ref)
        self.policy = _edition_kind(_edition_json(root, policy_ref), 'edition_asset_policy',
                                    'project plan task_path task_id execution generation manager_assignment '
                                    'manager_actor subtask operation allowed_roles', version=1)
        expected = {'project': _EDITION_PROJECT, 'plan': _EDITION_PLAN, 'task_path': self.task_path,
                    'task_id': _EDITION_TASK, 'execution': o['execution_id'], 'generation': o['generation'],
                    'manager_assignment': o['manager_id'], 'manager_actor': o['writer'],
                    'subtask': assignment['subtask_id']}
        strings(self.policy['allowed_roles'], nonempty=True)
        _edition_require(all(self.policy[k] == v for k, v in expected.items())
                         and type(self.policy['generation']) is int
                         and self.policy['operation'] in _EDITION_OPERATIONS
                         and assignment['role']['name'] in self.policy['allowed_roles'],
                         'The registered policy does not select this exact Task, manager, operation, and role.')
        edition_role(assignment['role'], root, task, inspection)
        edition_role(o['assignments'][o['manager_id']]['role'], root, task, inspection)
        self.source, (data, _, self.stamp) = _edition_task_read(root, task, self.task_path)
        current = _edition_decode(data)
        _edition_require(current == task, 'Edition result is detached from the exact canonical Task state.')

    def current(self):
        try:
            with _open_family_file(self.root, self.source) as fd:
                same = _family_identity(os.fstat(fd)) == self.stamp
        except OSError as exc:
            raise OrchestrationError('ORCH_EVIDENCE_CHANGED', 'The bound canonical Task became unavailable.') from exc
        need(same, 'ORCH_EVIDENCE_CHANGED', 'The bound canonical Task changed during edition evidence inspection.')
        for ref in self.anchors:
            _edition_read(self.root, ref['path'], limit=_EDITION_METADATA_BYTES, expected=ref['sha256'])

    def owned_json(self, ref, *, scope=None, limit=_EDITION_METADATA_BYTES):
        evidence(ref)
        scope = self.scope if scope is None else scope
        _edition_require(_edition_relative(ref['path'], scope), 'Edition evidence is outside its exact owner scope.')
        return _edition_json(self.root, ref, limit=limit)

    def _input_path(self, ref):
        evidence(ref)
        allowed = [self.scope, *self.assignment['fit']['reads']]
        _edition_require(any(ref['path'] == path or _edition_relative(ref['path'], path) for path in allowed),
                         'Edition input is outside its exact assignment reads.')
        return ref['path']

    def input_json(self, ref):
        self._input_path(ref)
        return _edition_json(self.root, ref)

    def input_evidence(self, ref):
        _edition_read(self.root, self._input_path(ref), limit=_EDITION_METADATA_BYTES, expected=ref['sha256'])

    def table(self, ref, row_kind, subject, *, owned=False):
        return _EditionTable(self.owned_json if owned else self.input_json, ref, row_kind, subject, self.current)

    def admission(self, ref, binding, *, current_worker, before_revision=None):
        keys(binding, ('task_path', 'assignment', 'actor', 'execution', 'generation'))
        _edition_require(binding['task_path'] == self.task_path and binding['execution'] == _EDITION_EXECUTION
                         and type(binding['generation']) is int, 'Edition admission selects a different Task.')
        ident(binding['assignment'])
        scope = f"{_EDITION_WORK}/{binding['assignment']}"
        saved = self.owned_json(ref, scope=scope, limit=_EDITION_TASK_BYTES)
        integer(saved.get('revision'), 1)
        _edition_require(saved['revision'] <= self.task['revision'] and saved.get('task_id') == _EDITION_TASK,
                         'Edition admission does not select a retained revision of this Task.')
        if before_revision is not None:
            _edition_require(saved['revision'] < before_revision,
                             'The publication approval must follow the admitted publisher revision.')
        o = saved.get('orchestration')
        _edition_require(isinstance(o, dict), 'Edition admission lacks orchestration provenance.')
        validate(o)
        a = o['assignments'].get(binding['assignment'])
        _edition_require(a is not None and _edition_binding(a, o, self.task_path) == binding
                         and _edition_scope(saved, o, a, self.root, self.folder, purpose='write') == scope,
                         'Edition record has no exact retained native admission.')
        edition_admission_history(self.task, saved, binding['assignment'])
        if current_worker:
            _edition_require(binding == self.binding and o['manager_id'] == self.o['manager_id']
                             and o['writer'] == self.o['writer']
                             and all(a[k] == self.assignment[k] for k in
                                     ('native_receipt', 'role_reads', 'baseline', 'round', 'role', 'fit', 'context')),
                             'Edition producer admission differs from the current owner or inputs.')
        return scope


def _edition_part_id(position):
    integer(position, 1)
    return f'part-{position:04d}'


def _edition_manifest(check, ref):
    m = _edition_kind(check.input_json(ref), 'edition_manifest',
                      'schema owner work_kind work_id edition_id title reader_profile stage_root parts '
                      'logical_composition explanation guide companions predecessor_edition runtime_profile', version=3)
    _edition_require(m['schema'] == _EDITION_MANIFEST_SCHEMA, 'Edition manifest selected an unknown schema.')
    check.input_evidence(m['schema'])
    prefix = _edition_product_root(m['work_kind'], m['work_id'], m['edition_id'])
    return m, prefix


def _edition_pdf_asset(position, role, ref, size, mode):
    evidence(ref); integer(size, 1); integer(mode)
    _edition_require(mode <= 0o777 and ref['path'].endswith('.pdf'), 'Edition PDF has an invalid mode or name.')
    return {'position': position, 'role': role, **ref, 'bytes': size, 'mode': mode}


_EDITION_PART_FIELDS = (
    'owner owner_admission manifest position part_id declaration implementation runtime observed_inputs '
    'compile_run label_query_run pdf pdf_bytes page_count page_index accounting state failure'
)


def _edition_part(check, ref, manifest, m, position, declaration, *, staging, admission=None, available=True):
    part = _edition_kind(check.input_json(ref), 'part_candidate', _EDITION_PART_FIELDS)
    integer(part['position'], 1)
    if admission is not None:
        _edition_require(part['owner_admission'] == admission, 'Edition part uses another producer admission.')
    _edition_require(part['owner'] == m['owner'] and part['manifest'] == manifest
                     and part['runtime'] == m['runtime_profile'] and part['position'] == position
                     and part['part_id'] == declaration['part_id'] == _edition_part_id(position)
                     and check.input_json(part['declaration']) == declaration,
                     'Edition part does not bind the selected exact manifest declaration.')
    if available:
        _edition_require(part['state'] == 'pending_review' and part['failure'] is None,
                         'Edition part is unfinished or has a recorded failure.')
        for name in ('implementation', 'runtime', 'observed_inputs', 'compile_run', 'label_query_run', 'page_index', 'accounting'):
            check.input_evidence(part[name])
        integer(part['page_count'], 1)
        evidence(part['pdf'])
        _edition_require(_edition_relative(ref['path'], staging)
                         and Path(part['pdf']['path']).parent == Path(ref['path']).parent
                         and Path(part['pdf']['path']).name == part['part_id'] + '.pdf',
                         'Edition candidate PDF is not the exact staged part destination.')
    return part


def _edition_build_rows(check, asset_set, partial):
    _edition_require(asset_set['journal'] is None, 'A staged build has no publication journal.')
    manifest = asset_set['request']
    m, product = _edition_manifest(check, manifest)
    staging = m['stage_root']
    _edition_require(m['owner'] == check.binding and _edition_relative(manifest['path'], check.scope)
                     and _edition_relative(staging, check.scope), 'Edition build manifest exceeds its current scope.')
    declarations = check.table(m['parts'], 'part', m['logical_composition'], owned=True)
    _edition_require(declarations.count > 0, 'Edition build has no declared parts.')
    record = asset_set['owner_record']
    owner = check.owned_json(record)
    check.admission(owner.get('owner_admission'), check.binding, current_worker=True)
    if owner.get('kind') == 'part_candidate':
        integer(owner.get('position'), 1)
        position = owner['position']
        declaration = declarations.at(position)
        available = owner.get('state') == 'pending_review'
        part = _edition_part(check, record, manifest, m, position, declaration, staging=staging, available=available)
        _edition_require(declaration['destination'] == f"{product}/{part['part_id']}.pdf"
                         and (available or partial and part['state'] in ('failed', 'cancelled')),
                         'The selected part is unfinished or outside its derived destination.')
        if available:
            yield _edition_pdf_asset(1, 'part_pdf', part['pdf'], part['pdf_bytes'], 0o644)
        else:
            yield None
        return
    _edition_kind(owner, 'edition_candidate', 'owner owner_admission manifest work_id edition_id part_results accounting')
    _edition_require(owner['owner'] == check.binding and owner['manifest'] == manifest
                     and all(owner[k] == m[k] for k in ('work_id', 'edition_id')),
                     'Edition candidate differs from the selected owner, manifest, or edition.')
    check.input_evidence(owner['accounting'])
    results = check.table(owner['part_results'], 'part_result', manifest, owned=True)
    _edition_require(results.count <= declarations.count and (partial or results.count == declarations.count),
                     'Edition candidate does not cover the complete declared part set.')
    expected = iter(results)
    for position, declaration in enumerate(declarations, 1):
        part_id = _edition_part_id(position)
        _edition_require(declaration['part_id'] == part_id and declaration['destination'] == f'{product}/{part_id}.pdf',
                         'Edition part destination or ordinal differs from its approved derivation.')
        result = next(expected, None)
        if result is None:
            yield None
            continue
        _edition_require(result['position'] == position and result['part_id'] == part_id,
                         'Edition candidate part membership differs from the declaration.')
        part = _edition_part(check, result['candidate'], manifest, m, position, declaration,
                             staging=staging, admission=owner['owner_admission'])
        yield _edition_pdf_asset(position, 'part_pdf', part['pdf'], part['pdf_bytes'], 0o644)


def _edition_publication_request(check, asset_set, *, approval_revision=None):
    request = _edition_kind(check.owned_json(asset_set['request']), 'publication_request',
                            'publication_id owner owner_admission baseline round target expected_pointer '
                            'family_candidate release_set aliases internal_acceptance')
    identity = request['publication_id']
    _edition_require(isinstance(identity, str) and re.fullmatch('[0-9a-f]{32}', identity),
                     'Invalid edition publication identity.')
    _edition_require(request['owner'] == check.binding and request['baseline'] == check.assignment['baseline']
                     and type(request['round']) is int and request['round'] == check.assignment['round']
                     and request['target'] in (_FAMILY_FILE, _EDITION_PILOT_POINTER)
                     and request['target'] in check.assignment['fit']['writes']
                     and asset_set['owner_record'] == request['family_candidate'],
                     'Publication request differs from the exact worker, stage, target, or candidate.')
    check.admission(request['owner_admission'], check.binding, current_worker=True,
                    before_revision=approval_revision)
    check.input_json(request['internal_acceptance'])
    pointer = request['expected_pointer']
    if request['target'] == _EDITION_PILOT_POINTER and pointer == {'path': _EDITION_PILOT_POINTER, 'expected': 'absent'}:
        return request
    keys(pointer, ('path', 'sha256', 'mode')); digest(pointer['sha256']); integer(pointer['mode'])
    _edition_require(pointer['path'] == request['target'] and pointer['mode'] <= 0o777,
                     'Publication pointer preimage differs from the exact target.')
    return request


def _edition_published_parts(check, row, chain, kind):
    accepted_ref = row['accepted_edition']
    accepted = _edition_kind(check.input_json(accepted_ref), 'accepted_edition',
                             'owner owner_admission manifest work_id edition_id part_results reconstruction '
                             'fidelity layout internal_acceptance reading_guide companions')
    promoter_scope = check.admission(accepted['owner_admission'], accepted['owner'], current_worker=False)
    _edition_require(_edition_relative(accepted_ref['path'], promoter_scope),
                     'Accepted edition lies outside its own producer scope.')
    manifest = accepted['manifest']
    m, product = _edition_manifest(check, manifest)
    decision = _edition_kind(check.input_json(accepted['internal_acceptance']), 'internal_acceptance',
                             'manager manager_admission package candidate reconstruction fidelity layout criteria')
    _edition_require(all(decision[name] == accepted[name] for name in ('reconstruction', 'fidelity', 'layout')),
                     'Accepted edition changes the exact reviewed evidence.')
    candidate_ref = decision['candidate']
    candidate = _edition_kind(check.input_json(candidate_ref), 'edition_candidate',
                              'owner owner_admission manifest work_id edition_id part_results accounting')
    builder_scope = check.admission(candidate['owner_admission'], candidate['owner'], current_worker=False)
    _edition_require(candidate['owner'] == m['owner'] and candidate['manifest'] == manifest
                     and all(candidate[name] == accepted[name] for name in ('work_id', 'edition_id', 'part_results'))
                     and _edition_relative(candidate_ref['path'], builder_scope)
                     and _edition_relative(manifest['path'], builder_scope)
                     and _edition_relative(m['stage_root'], builder_scope),
                     'Accepted edition is detached from its exact retained build candidate and source owner.')
    _edition_require(m['work_kind'] == kind and m['work_id'] == row['work_id'] == accepted['work_id']
                     and m['edition_id'] == accepted['edition_id']
                     and m['predecessor_edition'] == row['predecessor_edition']
                     and product in check.assignment['fit']['writes'],
                     'Released edition lacks its exact retained producer or dedicated destination grant.')
    for name in ('reconstruction', 'fidelity', 'layout', 'internal_acceptance'):
        check.input_json(accepted[name])
    if row['predecessor_edition'] is not None:
        check.input_json(row['predecessor_edition'])
    ref = row['expected_installed_descriptor']
    descriptor = _edition_kind(check.input_json(ref), 'published_edition',
                               'owner accepted_edition work_id edition_id package_root installed_parts '
                               'reading_guide companions predecessor_edition')
    _edition_require(descriptor['owner'] == check.binding and descriptor['accepted_edition'] == accepted_ref
                     and descriptor['work_id'] == m['work_id'] and descriptor['edition_id'] == m['edition_id']
                     and descriptor['package_root'] == product
                     and descriptor['predecessor_edition'] == row['predecessor_edition']
                     and descriptor['reading_guide'] == accepted['reading_guide'] == m['guide']
                     and descriptor['companions'] == accepted['companions'] == m['companions'],
                     'Publication descriptor changes the accepted edition provenance or membership.')
    evidence(chain)
    _edition_require(chain['sha256'] == ref['sha256'] and Path(chain['path']).parent == Path(product),
                     'The selected pointer does not identify the exact expected installed descriptor.')
    declarations = check.table(m['parts'], 'part', m['logical_composition'])
    results = check.table(accepted['part_results'], 'part_result', manifest)
    installed = check.table(descriptor['installed_parts'], 'installed_part', accepted_ref)
    _edition_require(0 < declarations.count == results.count == installed.count,
                     'The installed edition does not cover exactly the accepted parts.')
    for declaration, result, item in zip(declarations, results, installed, strict=True):
        position = declaration['position']
        part_id = _edition_part_id(position)
        _edition_require(declaration['part_id'] == result['part_id'] == item['part_id'] == part_id,
                         'Installed part ordinal differs from its accepted declaration.')
        part = _edition_part(check, result['candidate'], manifest, m, position, declaration,
                             staging=m['stage_root'], admission=candidate['owner_admission'])
        asset = _edition_pdf_asset(position, 'installed_pdf', item['pdf'], item['bytes'], item['mode'])
        _edition_require(asset['path'] == declaration['destination'] == f'{product}/{part_id}.pdf'
                         and asset['sha256'] == part['pdf']['sha256'] and asset['bytes'] == part['pdf_bytes'],
                         'Installed part bytes or paths differ from the exact reviewed part.')
        yield asset, part['pdf']


def _edition_publication_rows(check, asset_set, request):
    family = request['target'] == _FAMILY_FILE
    kind = 'manuscript' if family else 'research_pilot'
    expected_ids = set(_FAMILY_PDFS) if family else {_EDITION_PILOT_ID}
    pointer = check.input_json(request['family_candidate'])
    _edition_require(type(pointer.get('schema_version')) is int and pointer['schema_version'] == 3
                     and pointer.get('kind') == ('family' if family else 'research_manifest')
                     and isinstance(pointer.get('documents'), list)
                     and (not family or pointer.get('publication_id') == request['publication_id'])
                     and (family or pointer.get('problem_id') == 'observer-rest-projector'),
                     'Publication candidate selects another logical pointer or request.')
    selected = {}
    for document in pointer['documents']:
        work_id = document.get('document_id')
        if work_id in expected_ids:
            field = 'current_edition' if family else 'edition'
            _edition_require(work_id not in selected and document.get(field) is not None,
                             'Publication candidate repeats or omits a selected edition.')
            selected[work_id] = document[field]
    _edition_require(selected.keys() == expected_ids and (not family or len(pointer['documents']) == len(expected_ids)),
                     'Publication candidate omits or replaces a required logical work.')
    subject = request['family_candidate']
    release = check.table(request['release_set'], 'release', subject, owned=True)
    aliases = check.table(request['aliases'], 'alias', subject, owned=True)
    alias_paths = _FAMILY_PDFS if family else {_EDITION_PILOT_ID: _EDITION_PILOT_PDF}
    _edition_require(release.count == len(expected_ids) and aliases.count == len(alias_paths),
                     'Publication release/alias coverage differs from its fixed roster.')
    first_parts = {}
    position = 0
    for row in release:
        work_id = row['work_id']
        _edition_require(work_id in expected_ids and work_id not in first_parts,
                         'Publication release contains a duplicate or unexpected logical work.')
        for asset, staged in _edition_published_parts(check, row, selected[work_id], kind):
            position += 1
            first_parts.setdefault(work_id, (asset, staged))
            yield dict(asset, position=position), None
    seen = set()
    for alias in aliases:
        work_id = alias['work_id']
        _edition_require(work_id in first_parts and work_id not in seen and alias['path'] == alias_paths[work_id]
                         and alias['path'] in check.assignment['fit']['writes'],
                         'Publication alias lacks its exact fixed legacy grant or repeats a work.')
        seen.add(work_id)
        asset, staged = first_parts[work_id]
        predecessor = alias['predecessor_pdf']
        evidence(predecessor)
        _edition_require(alias['candidate_pdf'] in (staged, {k: asset[k] for k in ('path', 'sha256')})
                         and predecessor['path'] != alias['path'] and predecessor['sha256'] == alias['expected_sha256']
                         and any(predecessor['path'] == path or _edition_relative(predecessor['path'], path)
                                 for path in check.assignment['fit']['reads']),
                         'Publication alias does not match the accepted first part or kept predecessor.')
        _edition_read(check.root, predecessor['path'], limit=_EDITION_JOB_BYTES,
                      expected=predecessor['sha256'], pdf=True, deadline=time.monotonic() + _EDITION_JOB_SECONDS)
        position += 1
        ref = {'path': alias['path'], 'sha256': asset['sha256']}
        preimage = {'path': alias['path'], 'sha256': alias['expected_sha256'], 'mode': alias['mode']}
        yield _edition_pdf_asset(position, 'legacy_pdf', ref, asset['bytes'], alias['mode']), preimage


def _edition_publication_checkpoints(check, asset_set, request):
    return _publication_evidence.checkpoints(
        check, asset_set, request, kind=_edition_kind, integer=integer, require=_edition_require,
        record=_edition_json, read=_edition_read, decode=_edition_decode, keys=keys, text=text,
        limit=_EDITION_METADATA_BYTES)


def _publication_references(values, task, o, sid, root, folder, result=None):
    return _publication_evidence.references(
        values, task, o, sid, root, folder, result, selected=_edition_selected,
        policy_ref=_edition_policy_ref, checker=_EditionAssetEvidence, evidence=evidence_current,
        record=_edition_json, read=_edition_read, publication_request=_edition_publication_request,
        journal=_edition_publication_checkpoints, kind=_edition_kind, require=_edition_require,
        plan=_EDITION_PLAN, successor=_native_cutover_task.get())


def _edition_publication_observed(check, asset_set, request, partial):
    expected = iter(_edition_publication_rows(check, asset_set, request))
    next_asset = next(expected, None)
    pointer_prepared = pointer_committed = False
    first = True
    for leaf in _edition_publication_checkpoints(check, asset_set, request):
        phase, operation = leaf['phase'], leaf['unit']['operation']
        _edition_require(phase in ('prepared', 'installing', 'pointer_prepared', 'pointer_committed',
                                   'synchronizing_aliases', 'published', 'partial_or_blocked'),
                         'Unknown current publication journal phase.')
        if first:
            _edition_require(phase == 'prepared' and operation == 'prepare', 'Publication journal has no exact preparation.')
            first = False
        if operation in ('install_part', 'sync_alias'):
            _edition_require(next_asset is not None, 'Publication journal has unexpected or duplicate changed assets.')
            item, preimage = next_asset
            alias = operation == 'sync_alias'
            _edition_require((item['role'] == 'legacy_pdf') == alias == pointer_committed
                             and phase == ('synchronizing_aliases' if alias else 'installing')
                             and leaf['unit']['position'] == item['position']
                             and leaf['postimage'] == {k: item[k] for k in ('path', 'sha256', 'mode')}
                             and leaf['preimage'] == (preimage if alias else {'path': item['path'], 'expected': 'absent'}),
                             'Publication file operation does not match the current requested pre/postimage.')
            yield item
            next_asset = next(expected, None)
        elif operation in ('prepare_pointer', 'commit_pointer'):
            prepared = operation == 'prepare_pointer'
            _edition_require((next_asset is None or next_asset[0]['role'] == 'legacy_pdf')
                             and not pointer_committed and pointer_prepared != prepared
                             and phase == ('pointer_prepared' if prepared else 'pointer_committed')
                             and leaf['unit']['position'] == 0 and leaf['preimage'] == request['expected_pointer'],
                             'Publication pointer operation precedes complete part installation or its required preparation.')
            post = leaf['postimage']
            keys(post, ('path', 'sha256', 'mode')); integer(post['mode'])
            _edition_require(post['path'] == request['target'] and post['sha256'] == request['family_candidate']['sha256']
                             and post['mode'] == request['expected_pointer'].get('mode', 0o644),
                             'Publication journal pointer postimage differs from the exact request.')
            pointer_prepared = True
            if not prepared:
                pointer_committed = True
                _edition_read(check.root, post['path'], limit=_EDITION_METADATA_BYTES,
                              expected=post['sha256'], mode=post['mode'])
    if not pointer_committed:
        prior = request['expected_pointer']
        if 'sha256' in prior:
            _edition_read(check.root, prior['path'], limit=_EDITION_METADATA_BYTES,
                          expected=prior['sha256'], mode=prior['mode'])
        else:
            _edition_require(not os.path.lexists(confined(check.root, prior['path'])),
                             'An unobserved edition pointer has appeared.')
    if partial:
        _edition_require(phase != 'published', 'Completed publication must use the complete result route.')
        while next_asset is not None:
            yield None
            next_asset = next(expected, None)
    else:
        _edition_require(phase == 'published' and operation == 'finish' and pointer_committed and next_asset is None,
                         'Publication journal does not establish the complete ordered installation and pointer.')
        pointer = check.input_json(request['family_candidate'])
        for document in pointer['documents']:
            installed = document.get('current_edition' if request['target'] == _FAMILY_FILE else 'edition')
            if installed is not None:
                check.input_json(installed)


def _edition_coverage(check, asset_set, *, partial, expected):
    operation = check.policy['operation']
    subject = asset_set['owner_record']
    binding = {'owner': check.binding, 'baseline': check.assignment['baseline'], 'round': check.assignment['round']}
    read_checkpoint = lambda ref: _edition_kind(
        check.owned_json(ref), 'coverage_checkpoint',
        'operation subject table owner baseline round next_position verified_intervals previous state')
    checkpoint = read_checkpoint(asset_set['coverage'])
    table = check.table(checkpoint['table'], 'asset', asset_set['request'], owned=True)
    expected_header = dict(binding, operation=operation, subject=subject, table=table.ref)
    integer(checkpoint['next_position'], 1); integer(checkpoint['round'], 1)
    boundary = checkpoint['next_position']
    _edition_require(all(checkpoint[k] == v for k, v in expected_header.items())
                     and checkpoint['state'] == ('pending' if partial else 'complete')
                     and boundary <= table.count + 1
                     and (partial or 0 < table.count == boundary - 1),
                     'Edition coverage checkpoint is stale or incomplete for this result.')
    prior_bound, prior_rows = 1, iter(())
    if checkpoint['previous'] is not None:
        previous = read_checkpoint(checkpoint['previous'])
        integer(previous['next_position'], 1); integer(previous['round'], 1)
        prior_bound = previous['next_position']
        _edition_require(all(previous[k] == v for k, v in expected_header.items())
                         and previous['state'] == 'pending' and prior_bound < boundary,
                         'Coverage continuation does not extend the exact prior checkpoint.')
        prior_rows = iter(check.table(previous['verified_intervals'], 'coverage_interval', table.ref, owned=True))
    intervals = check.table(checkpoint['verified_intervals'], 'coverage_interval', table.ref, owned=True)
    expected_rows = iter(expected)
    current = 1
    for interval in intervals:
        first, count = interval['first'], interval['count']
        integer(first, 1); integer(count, 1)
        _edition_require(first == current and count <= _EDITION_WINDOW and first + count <= boundary,
                         'Edition coverage duplicates, omits, or exceeds a checked range.')
        if first < prior_bound:
            _edition_require(first + count <= prior_bound and next(prior_rows, None) == interval,
                             'Edition coverage altered a previously credited interval.')
        receipt_value = _edition_kind(check.owned_json(interval['receipt']), 'physics_edition_asset_interval',
                                     'table subject request owner baseline round first count', version=1)
        for key in ('round', 'first', 'count'):
            integer(receipt_value[key], 1)
        expected_receipt = dict(binding, table=table.ref, subject=subject,
                                request=asset_set['request'], first=first, count=count)
        _edition_require(all(receipt_value[k] == v for k, v in expected_receipt.items()),
                         'Verified interval is detached from this exact request, producer, and table.')
        with _edition_job():
            for row in table.window(first, count):
                integer(row['bytes'], 1); integer(row['mode'])
                _edition_require(row == next(expected_rows, None)
                                 and row['role'] in _EDITION_OPERATIONS[operation],
                                 'Covered asset is missing, substituted, or outside the exact owner output.')
                _edition_read(check.root, row['path'], limit=_EDITION_JOB_BYTES, expected=row['sha256'],
                              size=row['bytes'], mode=row['mode'], pdf=True)
            check.current()
        current += count
    _edition_require(current == boundary and next(prior_rows, None) is None,
                     'Edition intervals do not establish the exact checkpoint prefix.')
    while current <= table.count:
        window = table.window(current, min(_EDITION_WINDOW, table.count - current + 1))
        for row in window:
            integer(row['bytes'], 1); integer(row['mode'])
            _edition_require(row == next(expected_rows, None), 'Pending asset table changes the expected membership.')
        current += len(window)
    sentinel = object()
    once = next(expected_rows, sentinel)
    if partial:
        _edition_require((once is None or once is sentinel) and all(row is None for row in expected_rows),
                         'Partial asset report omits an attributable known output.')
    else:
        _edition_require(once is sentinel, 'Edition result omits an expected live asset.')
    _edition_require(read_checkpoint(asset_set['coverage']) == checkpoint,
                     'Edition coverage checkpoint changed during current-byte inspection.')
    check.current()


def _edition_asset_references(values, task, o, assignment, root, folder, *,
                              inspection, require_receipt=False, approved_changes=None):
    if not assignment or not _edition_selected(task, o, root, folder):
        return False
    policy = _edition_policy_ref(o, assignment, root, folder)
    evidence_list(values)
    prefix = _EDITION_WORK + '/'
    markers = [ref for ref in values if ref['path'].startswith(prefix)
               and len(Path(ref['path']).parts) >= 7 and Path(ref['path']).parts[5] == 'asset-sets']
    if not markers:
        _edition_require(not (require_receipt and policy), 'Selected edition asset result requires its exact receipt.')
        return False
    _edition_require(policy is not None and len(markers) == 1,
                     'Edition asset evidence requires one exact registered manager policy and receipt.')
    marker = markers[0]
    if approved_changes is not None:
        _edition_require(marker in approved_changes, 'Verification references an unrecorded edition asset set.')
    check = _EditionAssetEvidence(task, o, assignment, root, folder, policy, inspection)
    _edition_require(Path(marker['path']).parent == Path(check.scope) / 'asset-sets'
                     and re.fullmatch(r'[A-Za-z0-9_-]+\.json', Path(marker['path']).name),
                     'Edition asset receipt is outside its exact producer namespace.')
    asset_set = _edition_kind(check.owned_json(marker), 'physics_edition_asset_set',
                              'policy binding purpose baseline round request owner_record journal coverage', version=1)
    check.owned_json(asset_set['request'])
    check.input_evidence(asset_set['owner_record'])
    check.anchors = (*check.anchors, asset_set['request'], asset_set['owner_record'])
    operation = check.policy['operation']
    partial = asset_set['purpose'] == 'partial_observation'
    integer(asset_set['round'], 1)
    _edition_require(asset_set['policy'] == policy and asset_set['binding'] == check.binding
                     and asset_set['baseline'] == assignment['baseline'] and asset_set['round'] == assignment['round']
                     and (asset_set['purpose'] == operation or partial and inspection == 'observation'),
                     'Edition asset receipt changes the exact owner, inputs or allowed operation.')
    if operation == 'part_build':
        rows = _edition_build_rows(check, asset_set, partial)
    else:
        rows = _edition_publication_observed(check, asset_set, _edition_publication_request(check, asset_set), partial)
    _edition_coverage(check, asset_set, partial=partial, expected=rows)
    _edition_require(check.owned_json(marker) == asset_set, 'Edition asset receipt changed during inspection.')
    check.current()
    for ref in values:
        if ref != marker:
            evidence(ref, root)
    return True



def observed_changes(values, task, o, assignment, root, folder):
    """Reopen known changed files during an actual stop, including a partial CAS."""
    if _edition_asset_references(values, task, o, assignment, root, folder, inspection='observation'):
        return
    if not _selected_family_assignment(task, o, assignment, root, folder):
        evidence_list(values, root)
        return
    evidence_list(values)
    _family_project(root)
    for value in values:
        raw = value['path']
        if raw in _FAMILY_PDFS.values() and raw in assignment['fit']['writes']:
            _read_family_file(root, raw, value['sha256'], pdf=True)
        else:
            evidence(value, root)


def _inspect_family_result(root, folder, o, assignment, result):
    """Bind the installed delivery owner's complete CAS output to exact current files."""
    changes = {row['path']: row for row in result['changes']}
    checks = {row['path']: row for row in result['checks']}
    fixed = all(path in changes and path in assignment['fit']['writes']
                for path in (_FAMILY_FILE, *_FAMILY_PDFS.values()))
    need(fixed and len(changes) == len(result['changes']) and len(checks) == len(result['checks'])
         and _FAMILY_WORK.rstrip('/') in assignment['fit']['writes'],
         'ORCH_FAMILY_PUBLICATION', 'Selected delivery requires all nine canonical PDFs, family and exact write grants.')
    _family_project(root)
    journals = [raw for raw in checks if raw.startswith(_FAMILY_WORK)
                and re.fullmatch(r'.+/publications/[0-9a-f]{64}/journal-[0-9]{4}\.json', raw)]
    need(len(journals) == 1, 'ORCH_FAMILY_PUBLICATION', 'Expected one immutable completed publication journal.')
    journal_path = journals[0]
    journal = _read_family_file(root, journal_path, checks[journal_path]['sha256'])
    keys(journal, ('schema_version', 'state', 'request', 'owner', 'record', 'steps', 'family',
                   'family_pending', 'family_mode', 'sequence', 'failure'))
    binding = {'task_path': (folder / 'task.json').relative_to(root).as_posix(),
               'assignment': assignment['assignment_id'], 'actor': assignment['native_id'],
               'execution': o['execution_id'], 'generation': o['generation']}
    transaction = Path(journal_path).parent
    request_ref = journal['request']
    accepted_ref = journal['record']
    for ref in (request_ref, accepted_ref):
        evidence(ref)
        need(ref['path'].startswith(_FAMILY_WORK), 'ORCH_FAMILY_PUBLICATION',
             'Publication request and accepted record must belong to the exact delivery assignment.')
    need(type(journal['schema_version']) is int and journal['schema_version'] == 1
         and journal['state'] == 'published' and journal['owner'] == binding and journal['failure'] is None
         and journal['family_pending'] is None and journal['family'] == changes[_FAMILY_FILE]
         and type(journal['family_mode']) is int
         and type(journal['sequence']) is int and journal['sequence'] > 0
         and transaction.name == request_ref['sha256']
         and Path(journal_path).name == f'journal-{journal["sequence"]:04}.json',
         'ORCH_FAMILY_PUBLICATION', 'Publication journal is incomplete or has a different owner, version or request.')
    request = _read_family_file(root, request_ref['path'], request_ref['sha256'])
    keys(request, ('schema_version', 'manifest', 'record', 'family_snapshot', 'family_path', 'family_sha256',
                   'family_candidate', 'family_review', 'destinations'))
    accepted = _read_family_file(root, accepted_ref['path'], accepted_ref['sha256'])
    manifest_ref = request['manifest']
    layout_ref = accepted.get('layout_review')
    family_review_ref = request['family_review']
    for ref in (manifest_ref, layout_ref, family_review_ref):
        evidence(ref)
        need(ref['path'].startswith(_FAMILY_WORK) and checks.get(ref['path']) == ref,
             'ORCH_FAMILY_PUBLICATION', 'Result checks must bind the exact manifest and both independent reviews.')
    pointer_path = (transaction.parent.parent / 'current.json').as_posix()
    need(pointer_path in checks, 'ORCH_FAMILY_PUBLICATION', 'Missing exact published delivery pointer.')
    pointer = _read_family_file(root, pointer_path, checks[pointer_path]['sha256'])
    need(type(request['schema_version']) is int and request['schema_version'] == 1
         and request['record'] == accepted_ref and request['family_path'] == _FAMILY_FILE
         and isinstance(request['family_candidate'], dict)
         and request['family_candidate'].get('sha256') == changes[_FAMILY_FILE]['sha256']
         and type(accepted.get('schema_version')) is int and accepted['schema_version'] == 1
         and accepted.get('kind') == 'native_delivery' and accepted.get('state') == 'accepted'
         and accepted.get('owner') == binding and accepted.get('manifest') == manifest_ref
         and pointer == {'state': 'current', 'record': accepted_ref, 'manifest': manifest_ref,
                         'publication': checks[journal_path], 'latest_failure': None},
         'ORCH_FAMILY_PUBLICATION', 'Request, reviewed delivery and final pointer differ from the exact published edition.')
    family = _read_family_file(root, _FAMILY_FILE, changes[_FAMILY_FILE]['sha256'], mode=journal['family_mode'])
    need(type(family.get('schema_version')) is int and family['schema_version'] == 2
         and family.get('root') == 'aether-flow-ontology', 'ORCH_FAMILY_PUBLICATION',
         'Expected the current v2 project family.')

    def indexed(rows, field, expected):
        need(isinstance(rows, list) and len(rows) == len(expected)
             and all(isinstance(row, dict) and isinstance(row.get(field), str) for row in rows),
             'ORCH_FAMILY_PUBLICATION', 'Invalid publication member inventory.')
        result = {row[field]: row for row in rows}
        need(set(result) == set(expected), 'ORCH_FAMILY_PUBLICATION', 'Incomplete canonical publication member coverage.')
        return result

    steps = indexed(journal['steps'], 'path', _FAMILY_PDFS.values())
    destinations = indexed(request['destinations'], 'document_id', _FAMILY_PDFS)
    published = indexed(family.get('documents'), 'document_id', _FAMILY_PDFS)
    accepted_documents = indexed(accepted.get('documents'), 'id', _FAMILY_PDFS)
    for document, raw in _FAMILY_PDFS.items():
        change = changes[raw]
        step, destination, member, reviewed = steps[raw], destinations[document], published[document], accepted_documents[document]
        outputs = reviewed.get('outputs')
        need(isinstance(outputs, list) and len(outputs) == 1, 'ORCH_FAMILY_PUBLICATION',
             'Expected one accepted PDF per canonical document.')
        output = outputs[0]
        backup = step.get('backup')
        evidence(output)
        evidence(backup)
        need(output['path'].startswith(_FAMILY_WORK) and output['path'].endswith('.pdf')
             and output['sha256'] == change['sha256'] and member.get('pdf_path') == destination.get('path') == raw
             and step.get('state') == 'published'
             and type(step.get('previous_mode')) is int
             and step.get('expected_sha256') == destination.get('expected_sha256') == backup['sha256']
             and backup == member.get('accepted_predecessor') and backup['path'].startswith(_FAMILY_WORK)
             and step.get('candidate_sha256') == destination.get('candidate_sha256') == change['sha256']
             and member.get('current_delivery') == {'record': accepted_ref, 'manifest': manifest_ref,
                                                     'document_id': document, 'pdf': output},
             'ORCH_FAMILY_PUBLICATION', 'Canonical PDF differs from the reviewed request and final family: ' + raw)
        _read_family_file(root, raw, change['sha256'], pdf=True, mode=step['previous_mode'])
    return set(_FAMILY_PDFS.values()) | {_FAMILY_FILE}


_NATIVE_CUTOVER_EXECUTION = 'EXEC-LEAN-TYPST-20261010'
_NATIVE_CUTOVER_OWNER = '/root/migration_manager_g6'
_NATIVE_CUTOVER_TECHNICAL = 'NATIVE-CUTOVER-QUALIFICATION'
_NATIVE_CUTOVER_ASSIGNMENT = 'G6-NATIVE-CUTOVER-QUALIFICATION-WORKER'
_NATIVE_CUTOVER_RESULT = 'G6-RESULT-NATIVE-CUTOVER-QUALIFICATION-R2'
_NATIVE_CUTOVER_ARTIFACT = 'G6-NATIVE-CUTOVER-FORMAL-TRANSITION-R2'
_NATIVE_CUTOVER_BASE = 'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/'
_NATIVE_CUTOVER_PRIOR = _NATIVE_CUTOVER_BASE + 'MANAGER-G6/retired-tex-source-qualification/'
_NATIVE_CUTOVER_RESULTS = {
    'G5-RESULT-NATIVE-R13': ('G5-NATIVE', 'NATIVE-TRUST', 5, 13, '209da72a440a11e5bb88bd2da14039bfdf469274fc4cf9327235014cf77b559f', {
        'tools/physics/formal_check.py': ('ce97f4c83ede6f427bb01f13e1c94817ef74efa27fc796787bef1fbde440ac17',
                                        _NATIVE_CUTOVER_PRIOR + 'formal_check.py.original-bytes'),
    }),
    'G6-RESULT-NATIVE-PROOF-MEMORY': ('G6-NATIVE-PROOF-MEMORY', 'NATIVE-PROOF-MEMORY', 6, 1, 'ff0155f7b4423b1f46befe73b66d8a7f6e4df33d2f0bc8857ce3d0a7ee1373a1', {
        'tools/physics/run_confined.py': ('d34c8670dda179182f788e5e7eb747dab363ed71e37850da03976939234b9e19',
                                       _NATIVE_CUTOVER_PRIOR + 'run_confined.py.original-bytes'),
        'tests/physics/test_native_formal_adapter.py': ('c85e4a4bbde14602e984998878224667298041eae888bb751ff40642a564f988',
                                                       _NATIVE_CUTOVER_PRIOR + 'test_native_formal_adapter.reader-r1.original-bytes'),
    }),
    'G6-RESULT-PDF-RUNNER-PIN': ('G6-PDF-RUNNER-PIN', 'PDF-RUNNER-PIN-REFRESH', 6, 1, 'ae34e6125ffeb3d2fa36ceea5d5ba16ecada420d2c21ca5f1e1be65df561485a', {
        'tools/physics/native_pdf.py': ('50389b404201c910c3b2acd3de13e20e899ca88da75d75c8278e941df121d24f',
                                      _NATIVE_CUTOVER_PRIOR + 'native_pdf.py.original-bytes'),
    }),
}
_native_cutover_task = ContextVar('orchestration_native_cutover_task', default=None)


def _native_cutover_changes(result, task, o, assignment, root, folder, nonempty):
    previous = _NATIVE_CUTOVER_RESULTS.get(result['result_id'])
    if (previous is None or task.get('task_id') != _FAMILY_TASK_ID or root/'Tasks'/_FAMILY_TASK_FOLDER != folder
            or o['execution_id'] != _NATIVE_CUTOVER_EXECUTION or o['version'] != 1 or o['generation'] not in (5, 6)):
        return False
    producer_id, subtask_id, generation, round_number, event_sha, changed = previous
    if (result != o['results'].get(result['result_id']) or result['assignment_id'] != producer_id
            or assignment['subtask_id'] != subtask_id or result['round'] != round_number
            or not any(row['kind'] == 'result.record' and row['generation'] == generation and
                       row['execution_id'] == _NATIVE_CUTOVER_EXECUTION and row['data'] == result and row['sha256'] == event_sha
                       for row in o['events'])):
        return False
    current = _native_cutover_task.get() if o['generation'] == 5 else task
    if current is None:
        return False
    authority = current['orchestration']
    qualified = authority['subtasks'].get(_NATIVE_CUTOVER_TECHNICAL)
    if qualified is None or not qualified['verified']:
        return False
    need(current.get('task_id') == _FAMILY_TASK_ID and authority['writer'] == _NATIVE_CUTOVER_OWNER and authority['generation'] == 6
         and authority['execution_id'] == _NATIVE_CUTOVER_EXECUTION and qualified['baseline']['dependencies'] == [],
         'ORCH_NATIVE_CUTOVER', 'Current independent native qualification has the wrong execution or dependencies.')
    verification = verified_current(authority, _NATIVE_CUTOVER_TECHNICAL, current, root, folder)
    need(verification['result_id'] == _NATIVE_CUTOVER_RESULT and _NATIVE_CUTOVER_ARTIFACT in verification['artifacts'],
         'ORCH_NATIVE_CUTOVER', 'Verified technical qualification does not bind the selected transition.')
    successor = authority['results'][_NATIVE_CUTOVER_RESULT]
    artifact = evidence_current(authority, _NATIVE_CUTOVER_ARTIFACT, folder)
    need(_NATIVE_CUTOVER_ARTIFACT in successor['artifact_ids'] and successor['assignment_id'] == _NATIVE_CUTOVER_ASSIGNMENT
         and artifact['assignment_id'] == _NATIVE_CUTOVER_ASSIGNMENT and artifact['generation'] == 6
         and artifact['path'] == 'artifacts/orchestration/'+_NATIVE_CUTOVER_ARTIFACT+'.json',
         'ORCH_NATIVE_CUTOVER', 'The transition artifact is not owned by the verified technical result.')
    exact = {value['path']: value for value in successor['changes']}
    need(len(exact) == len(successor['changes']), 'ORCH_NATIVE_CUTOVER', 'Technical result contains repeated change paths.')
    checked_paths = {
        'G6-RESULT-NATIVE-PROOF-MEMORY': 'tools/physics/run_confined.py',
        'G6-RESULT-PDF-RUNNER-PIN': 'tools/physics/native_pdf.py',
    }
    checked_path = checked_paths.get(result['result_id'])
    if checked_path is not None:
        for item in successor['checks']:
            if item['path'] == checked_path:
                need(checked_path not in exact, 'ORCH_NATIVE_CUTOVER', 'Technical result contains repeated runtime paths.')
                exact[checked_path] = item
    evidence_list(result['changes'], nonempty=nonempty)
    for value in result['changes']:
        entry = changed.get(value['path'])
        if entry is None or value['sha256'] != entry[0]:
            evidence(value, root)
            continue
        need(value['path'] in exact, 'ORCH_NATIVE_CUTOVER', 'The selected source has no verified live successor.')
        evidence({'path': entry[1], 'sha256': value['sha256']}, root)
        selected = _formal_mechanism_current(authority, current, root, folder) if value['path'] == 'tools/physics/formal_check.py' else None
        if selected is None:
            evidence(exact[value['path']], root)
        else:
            before, current_edition = selected
            need(exact[value['path']] == before, 'ORCH_MECHANISM_READER', 'R2 formal source differs from the current technical predecessor.')
            evidence(current_edition, root)
    return True


_PUBLICATION_SOURCE_SUBTASK = 'PUBLICATION-SOURCE-EDITION'
_PUBLICATION_SOURCE_ASSIGNMENT = 'G6-PUBLICATION-SOURCE-EDITION-WORKER'
_PUBLICATION_SOURCE_RESULT = 'G6-RESULT-PUBLICATION-SOURCE-EDITION-R1'
_PUBLICATION_SOURCE_ARTIFACT = 'G6-PUBLICATION-SOURCE-EDITION'
_PUBLICATION_SOURCE_EDITION = {'path': 'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/MANAGER-G6/final-family-source-edition/candidate-v2.json', 'sha256': '09f9398d7ab3b6654a9e83338b978fcb4d623795bd8a561abc61fb93214d6921'}
_PUBLICATION_SOURCE_RESULTS = frozenset((
    'G6-RESULT-CLOSURE-NOTE-INTEGRATED-R1',
    'G6-RESULT-COMPREHENSIVE-MANUSCRIPT-INTEGRATED-R1',
    'G6-RESULT-CONSISTENCY-INTEGRATED-R1',
    'G6-RESULT-DYNAMICS-INTEGRATED-R1',
    'G6-RESULT-FLAGSHIP-ARTICLE-INTEGRATED-R1',
    'G6-RESULT-FOUNDATIONS-INTEGRATED-R6',
    'G6-RESULT-GEOMETRY-INTEGRATED-R1',
    'G6-RESULT-RELATIVISTIC-INTEGRATED-R1',
    'G6-RESULT-SEQUENCE-OVERVIEW-INTEGRATED-R1',
))


_PUBLICATION_SCOPE_EDITION = {'path': 'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/MANAGER-G6/final-family-source-edition/scope-corrections-v5/candidate.json', 'sha256': 'ecf69518be438ac6a1024b2d26e57394121b43cab2d9dc0daef83b4d89bdee53'}
_PUBLICATION_SCOPE_PREDECESSOR_EVENT = '9d18051d4bb8aeeea4a14a478b1c991eda794ae6af9a1898aedeb1e7576658d8'
_PUBLICATION_SCOPE_SUBTASK = 'PUBLICATION-SCOPE-CORRECTION'
_PUBLICATION_SCOPE_ASSIGNMENT = 'G6-PUBLICATION-SCOPE-CORRECTION-WORKER'
_PUBLICATION_SCOPE_RESULT = 'G6-RESULT-PUBLICATION-SCOPE-CORRECTION-R1'
_PUBLICATION_SCOPE_ARTIFACT = 'G6-PUBLICATION-SCOPE-CORRECTION'


def _publication_scope_successors(task, o, root, folder):
    scope = o['subtasks'].get(_PUBLICATION_SCOPE_SUBTASK)
    if not scope or not scope['verified']:
        return {}
    need(task.get('task_id') == _FAMILY_TASK_ID and folder == root / 'Tasks' / _FAMILY_TASK_FOLDER
         and o.get('version') == 1 and o.get('execution_id') == _FAMILY_EXECUTION and o.get('generation') == 6
         and o['writer'] == _NATIVE_CUTOVER_OWNER and scope['round'] == 1 and not scope['baseline']['dependencies'],
         'ORCH_PUBLICATION_EDITION', 'The selected source-scope correction has the wrong execution or baseline.')
    verification = verified_current(o, _PUBLICATION_SCOPE_SUBTASK, task, root, folder)
    result = o['results'].get(_PUBLICATION_SCOPE_RESULT)
    need(result and verification['result_id'] == _PUBLICATION_SCOPE_RESULT and result['assignment_id'] == _PUBLICATION_SCOPE_ASSIGNMENT
         and _PUBLICATION_SCOPE_ARTIFACT in verification['artifacts'] and _PUBLICATION_SCOPE_ARTIFACT in result['artifact_ids'],
         'ORCH_PUBLICATION_EDITION', 'The current scope correction must bind its exact performed result.')
    producer = o['assignments'][_PUBLICATION_SCOPE_ASSIGNMENT]
    artifact = evidence_current(o, _PUBLICATION_SCOPE_ARTIFACT, folder)
    need(producer['subtask_id'] == _PUBLICATION_SCOPE_SUBTASK and producer['function'] == 'worker' and producer['state'] == 'completed'
         and artifact['assignment_id'] == _PUBLICATION_SCOPE_ASSIGNMENT and artifact['generation'] == 6
         and artifact['path'] == 'artifacts/orchestration/' + _PUBLICATION_SCOPE_ARTIFACT + '.json',
         'ORCH_PUBLICATION_EDITION', 'The source-scope artifact requires an exact completed owner.')
    record = _read_family_file(root, (folder / artifact['path']).relative_to(root).as_posix(), expected=artifact['sha256'])
    keys(record, ('schema_version', 'kind', 'source_edition', 'independent_review', 'review_findings', 'links'))
    need(type(record['schema_version']) is int and record['schema_version'] == 1 and
         record['kind'] == 'reviewed_publication_scope_correction' and record['source_edition'] == _PUBLICATION_SCOPE_EDITION and
         all(record[field] in result['checks'] for field in ('source_edition', 'independent_review', 'review_findings')),
         'ORCH_PUBLICATION_EDITION', 'The scope correction requires the exact selection and both attributed reviews.')
    edition = _read_family_file(root, _PUBLICATION_SCOPE_EDITION['path'], expected=_PUBLICATION_SCOPE_EDITION['sha256'])
    need(edition['previous_source_edition'] == _PUBLICATION_SOURCE_EDITION,
         'ORCH_PUBLICATION_EDITION', 'The scope correction follows a different prior publication edition.')
    prior = _read_family_file(root, _PUBLICATION_SOURCE_EDITION['path'], expected=_PUBLICATION_SOURCE_EDITION['sha256'])
    prior_choices = {row['path']: row['postimage'] for row in prior['changes']}
    selected = {row['path']: row for row in edition['changes']}
    mapped = {}
    need(len(selected) == len(edition['changes']) == len(record['links']) == 3,
         'ORCH_PUBLICATION_EDITION', 'The exact scope correction must identify each selected paper once.')
    for link in record['links']:
        keys(link, ('path', 'from', 'to', 'changed_lines'))
        path = link['path']
        row = selected.get(path)
        need(row and path not in mapped and link['from'] == row['preimage'] == prior_choices[path]
             and link['to'] == {'path': path, 'sha256': row['postimage']['sha256']}
             and link['changed_lines'] == row['changed_lines'] and result['changes'].count(link['to']) == 1,
             'ORCH_PUBLICATION_EDITION', 'The exact source-scope postimage, preimage and changed lines must match the performed result.')
        evidence(link['from'], root)
        evidence(link['to'], root)
        mapped[path] = link
    return mapped


def _publication_scope_predecessor(result, task, o, assignment, root, folder, nonempty):
    if (result['result_id'] != _PUBLICATION_SOURCE_RESULT or assignment['assignment_id'] != _PUBLICATION_SOURCE_ASSIGNMENT
            or assignment['subtask_id'] != _PUBLICATION_SOURCE_SUBTASK or result['round'] != 1
            or o['results'].get(_PUBLICATION_SOURCE_RESULT) != result
            or task.get('task_id') != _FAMILY_TASK_ID or folder != root / 'Tasks' / _FAMILY_TASK_FOLDER
            or o.get('version') != 1 or o.get('execution_id') != _FAMILY_EXECUTION or o.get('generation') != 6
            or o['writer'] != _NATIVE_CUTOVER_OWNER):
        return False
    if not any(row['kind'] == 'result.record' and row['generation'] == 6 and row['execution_id'] == _FAMILY_EXECUTION
               and row['data'] == result and row['sha256'] == _PUBLICATION_SCOPE_PREDECESSOR_EVENT for row in o['events']):
        return False
    current = _publication_scope_successors(task, o, root, folder)
    evidence_list(result['changes'], nonempty=nonempty)
    for item in result['changes']:
        link = current.get(item['path'])
        if link is not None and item['sha256'] == link['from']['sha256']:
            continue
        evidence(item, root)
    return True


def _publication_source_changes(result, task, o, assignment, root, folder, nonempty):
    if (result['result_id'] not in _PUBLICATION_SOURCE_RESULTS or task.get('task_id') != _FAMILY_TASK_ID
            or folder != root / 'Tasks' / _FAMILY_TASK_FOLDER
            or o.get('version') != 1 or o.get('execution_id') != _FAMILY_EXECUTION or o.get('generation') != 6):
        return False
    qualified = o['subtasks'].get(_PUBLICATION_SOURCE_SUBTASK)
    if not qualified or not qualified['verified']:
        return False
    edition = _read_family_file(root, _PUBLICATION_SOURCE_EDITION['path'], expected=_PUBLICATION_SOURCE_EDITION['sha256'])
    expected = {row['result']: row for row in edition['current_exact_owner_result_edges']
                if row['source']['path'].startswith('aether-flow-ontology/publication/')}
    need(set(expected) == _PUBLICATION_SOURCE_RESULTS, 'ORCH_PUBLICATION_EDITION', 'The exact source edition must contain all nine original results.')
    edge = expected[result['result_id']]
    selected = edge['source']
    if (o['results'].get(result['result_id']) != result or result['assignment_id'] != edge['assignment']
            or assignment['subtask_id'] != edge['subtask'] or result['round'] != edge['round']
            or result['baseline'] != edge['baseline'] or selected not in result['changes']):
        return False
    if not any(event['kind'] == 'result.record' and event['generation'] == 6
               and event['execution_id'] == _FAMILY_EXECUTION and event['data'] == result
               and event['sha256'] == edge['result_event_sha256']
               for event in o['events']):
        return False
    need(o['writer'] == _NATIVE_CUTOVER_OWNER and qualified['round'] == 1 and qualified['baseline']['dependencies'] == [],
         'ORCH_PUBLICATION_EDITION', 'The selected editorial successor must be independently performed on the exact execution.')
    verification = verified_current(o, _PUBLICATION_SOURCE_SUBTASK, task, root, folder)
    successor = o['results'].get(_PUBLICATION_SOURCE_RESULT)
    need(successor and successor['assignment_id'] == _PUBLICATION_SOURCE_ASSIGNMENT
         and verification['result_id'] == _PUBLICATION_SOURCE_RESULT
         and _PUBLICATION_SOURCE_ARTIFACT in successor['artifact_ids']
         and _PUBLICATION_SOURCE_ARTIFACT in verification['artifacts'],
         'ORCH_PUBLICATION_EDITION', 'The verified successor must bind its exact editorial transition.')
    owner = o['assignments'][_PUBLICATION_SOURCE_ASSIGNMENT]
    need(owner['function'] == 'worker' and owner['subtask_id'] == _PUBLICATION_SOURCE_SUBTASK and owner['state'] == 'completed',
         'ORCH_PUBLICATION_EDITION', 'The editorial successor requires the completed current source owner.')
    transition = evidence_current(o, _PUBLICATION_SOURCE_ARTIFACT, folder)
    need(transition['assignment_id'] == _PUBLICATION_SOURCE_ASSIGNMENT and transition['generation'] == 6
         and transition['path'] == 'artifacts/orchestration/' + _PUBLICATION_SOURCE_ARTIFACT + '.json',
         'ORCH_PUBLICATION_EDITION', 'The editorial transition artifact has the wrong provenance.')
    record_path = (folder / transition['path']).relative_to(root).as_posix()
    record = _read_family_file(root, record_path, expected=transition['sha256'])
    keys(record, ('schema_version', 'kind', 'source_edition', 'independent_review', 'links'))
    need(type(record['schema_version']) is int and record['schema_version'] == 1
         and record['kind'] == 'reviewed_publication_source_edition'
         and record['source_edition'] == _PUBLICATION_SOURCE_EDITION,
         'ORCH_PUBLICATION_EDITION', 'The editorial transition edition is not the selected reviewed source package.')
    review = record['independent_review']
    need(review in successor['checks'], 'ORCH_PUBLICATION_EDITION', 'The verified successor must record its exact independent review.')
    choices = {row['path']: row for row in edition['changes']}
    links = record['links']
    need(isinstance(links, list) and len(links) == len(expected),
         'ORCH_PUBLICATION_EDITION', 'The source-edition links must cover every selected paper once.')
    seen, selected_link = set(), None
    for link in links:
        keys(link, ('result', 'assignment', 'subtask', 'round', 'baseline', 'result_event_sha256',
                    'source', 'original', 'successor'))
        ident(link['result'])
        item = expected.get(link['result'])
        need(item and link['result'] not in seen and all(link[key] == value for key, value in item.items()),
             'ORCH_PUBLICATION_EDITION', 'The editorial transition duplicates or changes a selected previous result.')
        seen.add(link['result'])
        pathname = item['source']['path']
        choice = choices[pathname]
        installed = {'path': pathname, 'sha256': choice['postimage']['sha256']}
        need(link['original'] == choice['preimage'] and link['original']['sha256'] == item['source']['sha256']
             and link['successor'] == installed and successor['changes'].count(installed) == 1
             and sum(row['path'] == pathname for row in successor['changes']) == 1,
             'ORCH_PUBLICATION_EDITION', 'Every editorial link requires exact original bytes and one performed current postimage.')
        if item == edge:
            selected_link = link
    need(selected_link is not None, 'ORCH_PUBLICATION_EDITION', 'The exact previous source has no qualified editorial successor.')

    scoped = _publication_scope_successors(task, o, root, folder).get(selected['path'])
    live = selected_link['successor']
    if scoped is not None:
        need(scoped['from']['sha256'] == live['sha256'], 'ORCH_PUBLICATION_EDITION', 'Scope correction does not follow the selected editorial bytes.')
        live = scoped['to']
    evidence_list(result['changes'], nonempty=nonempty)
    for item in result['changes']:
        if item == selected:
            evidence(selected_link['original'], root)
            evidence(live, root)
        else:
            evidence(item, root)
    return True


_DELIVERY_READER_SELECTION = {'path': 'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/MANAGER-G6/native-delivery-reader-edition-v3/candidate.json', 'sha256': '305fb6d5e1b055a9501b1b784aa7f210c287f73d264615fa61cae66c237c6899'}
_DELIVERY_READER_UNDERLYING_REVIEW = {'path': 'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/bootstrap-g6/delivery-reader-edition-v3-director-source-review.json', 'sha256': 'ef63f306b8cbcdc19316c55feb43c9f9fe0823c0c78fe2c4974756e64fe3c760'}
_DELIVERY_READER_RUNTIME_OBSERVATION = {'path': 'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/MANAGER-G6/native-delivery-reader-edition-v3/exact-note-current-reader.json', 'sha256': 'fa7969c76563b4f6c6cfdfd31a36aab438f4cd41972c91e4756e229c9738ea97'}
_DELIVERY_READER_SUBTASK = 'DELIVERY-READER-EDITION'
_DELIVERY_READER_ASSIGNMENT = 'G6-DELIVERY-READER-EDITION-WORKER'
_DELIVERY_READER_RESULT = 'G6-RESULT-DELIVERY-READER-EDITION-R1'
_DELIVERY_READER_ARTIFACT = 'G6-DELIVERY-READER-EDITION'
_DELIVERY_READER_EDGES = {
    ('NATIVE-CUTOVER-QUALIFICATION', 'G6-RESULT-NATIVE-CUTOVER-QUALIFICATION-R2'): (
        6, 2, 'G6-NATIVE-CUTOVER-QUALIFICATION-WORKER',
        '323fb226327f5cc9a5495408ce5c7aaa3d97e7e4d06d2c54c1e5ad317eaa07e2',
        'd319dc338b1873d67afce55e2829cb29142b4eb156777c9d3a50252861de0eb2',
        {'tools/physics/native_delivery.py', 'tools/physics/validate_delivery.py'},
    ),
    ('RECORDS-ADMISSION', 'G5-RESULT-RECORDS-CAPACITY'): (
        5, 4, 'G5-RECORDS',
        'b9807460e85e2648b174ff42b89afc7686eb7a58b8731a7ec7df20019782d616',
        '6d7c2be2533f1c49ada9d591aec8314c8bc709c893bcea06749255e712cf5736',
        {'tools/physics/records_v2.py'},
    ),
}


def _delivery_reader_references(values, result, task, o, root, folder, *, field, nonempty=False):
    assignment = o['assignments'].get(result['assignment_id'])
    sid = assignment['subtask_id'] if assignment is not None else None
    edge = _DELIVERY_READER_EDGES.get((sid, result['result_id']))
    if (edge is None or task.get('task_id') != _FAMILY_TASK_ID or folder != root / 'Tasks' / _FAMILY_TASK_FOLDER
            or o['version'] != 1 or o['execution_id'] != _FAMILY_EXECUTION
            or field not in ({'checks', 'inspection'} if edge[0] == 6 else {'changes'})):
        evidence_list(values, root, nonempty)
        return
    generation, round_number, producer_id, result_sha, verification_sha, paths = edge
    current = _native_cutover_task.get() if generation == 5 else task
    if current is None or not current['orchestration']['subtasks'].get(_DELIVERY_READER_SUBTASK, {}).get('verified'):
        evidence_list(values, root, nonempty)
        return
    authority = current['orchestration']
    technical = authority['subtasks'][_DELIVERY_READER_SUBTASK]
    need(current.get('task_id') == _FAMILY_TASK_ID and authority['version'] == 1
         and authority['generation'] == 6 and authority['execution_id'] == _FAMILY_EXECUTION
         and authority['writer'] == _NATIVE_CUTOVER_OWNER and technical['round'] == 1
         and technical['baseline']['dependencies'] == [],
         'ORCH_DELIVERY_READER_EDITION', 'The selected verified delivery reader has the wrong owner or dependencies.')
    old_verification = o['subtasks'][sid]['verified'][-1]
    need(o['generation'] == generation and result['round'] == round_number
         and result['assignment_id'] == producer_id and o['results'].get(result['result_id']) == result
         and old_verification['result_id'] == result['result_id']
         and values == (old_verification['inspection'] if field == 'inspection' else result[field]),
         'ORCH_DELIVERY_READER_EDITION', 'Historical evidence differs from its frozen result or verification.')
    for kind, data, digest in (('result.record', result, result_sha),
                              ('subtask.verify', old_verification, verification_sha)):
        need(any(row['kind'] == kind and row['generation'] == generation and
                 row['execution_id'] == _FAMILY_EXECUTION and row['data'] == data and row['sha256'] == digest
                 for row in o['events']),
             'ORCH_DELIVERY_READER_EDITION', 'No exact selected predecessor event for this evidence.')
    verified = verified_current(authority, _DELIVERY_READER_SUBTASK, current, root, folder)
    successor = authority['results'].get(_DELIVERY_READER_RESULT)
    owned = authority['assignments'].get(_DELIVERY_READER_ASSIGNMENT)
    registered = evidence_current(authority, _DELIVERY_READER_ARTIFACT, folder)
    need(successor and owned and owned['state'] == 'completed'
         and verified['result_id'] == _DELIVERY_READER_RESULT and successor['assignment_id'] == _DELIVERY_READER_ASSIGNMENT
         and _DELIVERY_READER_ARTIFACT in successor['artifact_ids'] and _DELIVERY_READER_ARTIFACT in verified['artifacts']
         and registered['assignment_id'] == _DELIVERY_READER_ASSIGNMENT and registered['generation'] == 6
         and registered['path'] == 'artifacts/orchestration/' + _DELIVERY_READER_ARTIFACT + '.json',
         'ORCH_DELIVERY_READER_EDITION', 'No exact completed technical reader result.')
    record = _read_family_file(root, (folder / registered['path']).relative_to(root).as_posix(), registered['sha256'])
    keys(record, ('schema_version', 'kind', 'selection', 'review', 'staged_observation', 'installed'))
    need(type(record['schema_version']) is int and record['schema_version'] == 1
         and record['kind'] == 'verified_delivery_reader_edition' and record['selection'] == _DELIVERY_READER_SELECTION
         and record['review'] == _DELIVERY_READER_UNDERLYING_REVIEW
         and record['staged_observation'] == _DELIVERY_READER_RUNTIME_OBSERVATION
         and all(record[key] in successor['checks'] for key in ('selection', 'review', 'staged_observation')),
         'ORCH_DELIVERY_READER_EDITION', 'Technical result lacks exact selection, review or staged runtime observation.')
    selected = _read_family_file(root, _DELIVERY_READER_SELECTION['path'], _DELIVERY_READER_SELECTION['sha256'])
    expected = set().union(*(entry[5] for entry in _DELIVERY_READER_EDGES.values()))
    postimages = {row['path']: {'path': row['path'], 'sha256': row['postimage']['sha256']}
                  for row in selected['files']}
    need(len(postimages) == len(selected['files']) == len(expected) and set(postimages) == expected
         and sorted(record['installed'], key=lambda row: row['path']) == sorted(postimages.values(), key=lambda row: row['path'])
         and all(successor['changes'].count(row) == 1 for row in postimages.values()),
         'ORCH_DELIVERY_READER_EDITION', 'Exact performed reader postimages differ from the selected scope.')
    entries = {row['path']: row for row in selected['files']}
    evidence_list(values, nonempty=nonempty)
    observed = set()
    for old in values:
        path = old['path']
        row = entries.get(path)
        if path in paths and row and row['preimage']['sha256'] == old['sha256']:
            need(path not in observed, 'ORCH_DELIVERY_READER_EDITION', 'An exact prior reader operand occurs twice.')
            evidence(row['preimage'], root)
            evidence(row['postimage'], root)
            evidence(postimages[path], root)
            observed.add(path)
        else:
            evidence(old, root)
    need(observed == paths, 'ORCH_DELIVERY_READER_EDITION', 'Exact predecessor edition coverage is incomplete.')


_FORMAL_MECHANISM_SELECTION = {'path': 'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/MANAGER-G6/formal-mechanism-reader-v2/candidate.json', 'sha256': 'b38a29a9bb78042fe853774245f6cdbaa623c88a21f249b6b963e7d6675d7371'}
_FORMAL_MECHANISM_SOURCE_REVIEW = {'path': 'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/bootstrap-g6/formal-mechanism-reader-v2-independent-source-review.json', 'sha256': '64690a584a127902d6624c9a34858aec77fc109d89125df02341b6753e10ad5c'}
_FORMAL_MECHANISM_OBSERVATION = {'path': 'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/MANAGER-G6/formal-mechanism-reader-v2/scoped-four-proof-runtime.json', 'sha256': '3550f0c9347e74e6aadf56b55dc7231b446abe691bf03ad0ef4d4ec27ca32865'}
_FORMAL_MECHANISM_SUBTASK = 'FORMAL-MECHANISM-READER'
_FORMAL_MECHANISM_ASSIGNMENT = 'G6-FORMAL-MECHANISM-READER-WORKER'
_FORMAL_MECHANISM_RESULT = 'G6-RESULT-FORMAL-MECHANISM-READER-R1'
_FORMAL_MECHANISM_ARTIFACT = 'G6-FORMAL-MECHANISM-READER'


def _formal_mechanism_current(o, task, root, folder):
    subtask = o['subtasks'].get(_FORMAL_MECHANISM_SUBTASK)
    if not subtask or not subtask['verified']:
        return None
    need(task.get('task_id') == _FAMILY_TASK_ID and folder == root / 'Tasks' / _FAMILY_TASK_FOLDER
         and o['version'] == 1 and o['execution_id'] == _FAMILY_EXECUTION and o['generation'] == 6
         and o['writer'] == _NATIVE_CUTOVER_OWNER and subtask['round'] == 1 and not subtask['baseline']['dependencies'],
         'ORCH_MECHANISM_READER', 'The selected formal reader must have an independent current technical result.')
    verified = verified_current(o, _FORMAL_MECHANISM_SUBTASK, task, root, folder)
    result = o['results'].get(_FORMAL_MECHANISM_RESULT)
    artifact = evidence_current(o, _FORMAL_MECHANISM_ARTIFACT, folder)
    need(result and verified['result_id'] == _FORMAL_MECHANISM_RESULT
         and result['assignment_id'] == _FORMAL_MECHANISM_ASSIGNMENT
         and o['assignments'][_FORMAL_MECHANISM_ASSIGNMENT]['state'] == 'completed'
         and _FORMAL_MECHANISM_ARTIFACT in result['artifact_ids'] and _FORMAL_MECHANISM_ARTIFACT in verified['artifacts']
         and artifact['assignment_id'] == _FORMAL_MECHANISM_ASSIGNMENT and artifact['generation'] == 6
         and artifact['path'] == 'artifacts/orchestration/' + _FORMAL_MECHANISM_ARTIFACT + '.json'
         and all(item in result['checks'] for item in (_FORMAL_MECHANISM_SELECTION, _FORMAL_MECHANISM_SOURCE_REVIEW,
                                                      _FORMAL_MECHANISM_OBSERVATION)),
         'ORCH_MECHANISM_READER', 'No current exact technical result, review and bounded runtime observation.')
    selected = _read_family_file(root, _FORMAL_MECHANISM_SELECTION['path'], _FORMAL_MECHANISM_SELECTION['sha256'])
    path = selected['path']
    installed = {'path': path, 'sha256': selected['postimage']['sha256']}
    need(path == 'tools/physics/formal_check.py' and result['changes'].count(installed) == 1,
         'ORCH_MECHANISM_READER', 'Installed successor differs from the exact selected adapter.')
    record = _read_family_file(root, (folder / artifact['path']).relative_to(root).as_posix(), artifact['sha256'])
    before = {'path': path, 'sha256': selected['preimage']['sha256']}
    need(record == {'schema_version':1, 'kind':'retained_formal_mechanism_reader', 'previous_formal':before,
                    'archive':selected['preimage'], 'installed':installed,
                    'records_transition':selected['preceding_current_records_transition']}
         and type(record['schema_version']) is int and selected['preimage'] in result['checks'],
         'ORCH_MECHANISM_READER', 'Exact previously qualified formal source or current records edition differs.')
    for operand in (selected['preimage'], selected['postimage'], installed):
        evidence(operand, root)
    return before, installed


def _formal_mechanism_previous(result, task, o, assignment, root, folder, nonempty):
    if (result['result_id'] != _NATIVE_CUTOVER_RESULT or o['results'].get(_NATIVE_CUTOVER_RESULT) != result
            or result['assignment_id'] != _NATIVE_CUTOVER_ASSIGNMENT or assignment['subtask_id'] != _NATIVE_CUTOVER_TECHNICAL
            or result['round'] != 2 or o['generation'] != 6 or o['version'] != 1
            or task.get('task_id') != _FAMILY_TASK_ID or folder != root / 'Tasks' / _FAMILY_TASK_FOLDER
            or o['execution_id'] != _FAMILY_EXECUTION or o['writer'] != _NATIVE_CUTOVER_OWNER):
        return False
    verify = o['subtasks'][_NATIVE_CUTOVER_TECHNICAL]['verified']
    if not verify:
        return False
    expected = (('result.record', result, '323fb226327f5cc9a5495408ce5c7aaa3d97e7e4d06d2c54c1e5ad317eaa07e2'),
                ('subtask.verify', verify[-1], 'd319dc338b1873d67afce55e2829cb29142b4eb156777c9d3a50252861de0eb2'))
    need(all(any(row['kind'] == kind and row['data'] == data and row['sha256'] == digest
                 and row['generation'] == 6 and row['execution_id'] == _FAMILY_EXECUTION for row in o['events'])
             for kind, data, digest in expected), 'ORCH_MECHANISM_READER', 'No exact prior reader and verification events.')
    selected = _formal_mechanism_current(o, task, root, folder)
    if selected is None:
        return False
    before, _ = selected
    evidence_list(result['changes'], nonempty=nonempty)
    need(result['changes'].count(before) == 1, 'ORCH_MECHANISM_READER', 'Prior formal source is not unique.')
    for operand in result['changes']:
        if operand != before:
            evidence(operand, root)
    return True


_COMPANION_TASK_SELECTION = {'path': 'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/work/G6-COMPANION-DELIVERY-WORKER/active-record-replacements/REQUEST.json', 'sha256': 'bdf68b7ff616d51ad16e56ea1bf650112b61e0c30217f5413a5088b79c6dc42f'}
_COMPANION_TASK_REVIEW = {'path': 'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/bootstrap-g6/final-companion-replacements-independent.json', 'sha256': '3cc7a66d9b33991f007ab16ade3460ae55502c96619dc601d9002c15a48cf193'}
_COMPANION_TASK_PATHS = ['Research/Problems/observer-rest-projector/migration-v2/observer-rest-projector-pilot.pdf', 'Research/Problems/observer-rest-projector/migration-v2/research-manifest.json', 'Research/Problems/observer-rest-projector/migration-v2/results.json', 'Research/Problems/source-boundary-audit/migration-v2/research-manifest.json', 'Research/Problems/source-boundary-audit/migration-v2/results.json']
_COMPANION_TASK_PRIOR_EVENTS = [('result.record', 'c16d08b17520e5ca7fb369e2e8a6029340ea2da5eec9b9c092f0a68d2459fb19'), ('subtask.verify', '3adae4afe152095fb575ee3ffd763d838fc96ba48f6b2b00486f38899cf8fe29')]


def _companion_result_changes(result, task, o, assignment, root, folder, nonempty):
    if (result.get('result_id') != 'G6-RESULT-RESEARCH-RECORDS-R1'
            or result != o['results'].get('G6-RESULT-RESEARCH-RECORDS-R1')
            or assignment.get('assignment_id') != 'G6-RESEARCH-RECORDS-WORKER'
            or assignment.get('subtask_id') != 'RESEARCH-RECORDS' or result['round'] != 1
            or task.get('task_id') != _FAMILY_TASK_ID or folder != root / 'Tasks' / _FAMILY_TASK_FOLDER
            or o['execution_id'] != _FAMILY_EXECUTION or o['version'] != 1 or o['generation'] != 6
            or o['writer'] != _NATIVE_CUTOVER_OWNER):
        return False
    successor = o['subtasks'].get('COMPANION-DELIVERY')
    if not successor or not successor['verified']:
        return False
    need(successor['round'] == 4 and successor['baseline']['dependencies'] ==
         ['COMPANION-CORRESPONDENCE', 'FORMAL-MECHANISM-READER'],
         'ORCH_COMPANION_TRANSITION', 'The exact final companion owner and independent inputs are required.')
    verified = o['subtasks']['RESEARCH-RECORDS']['verified'][-1]
    need(all(any(e['kind'] == kind and e['data'] == value and e['sha256'] == digest
                 and e['generation'] == 6 and e['execution_id'] == _FAMILY_EXECUTION for e in o['events'])
             for (kind, digest), value in zip(_COMPANION_TASK_PRIOR_EVENTS, (result, verified), strict=True)),
         'ORCH_COMPANION_TRANSITION', 'The immutable source-checked companion predecessor is required.')
    verification = verified_current(o, 'COMPANION-DELIVERY', task, root, folder)
    current = o['results'].get('G6-RESULT-COMPANION-DELIVERY-R4')
    owner = o['assignments']['G6-COMPANION-DELIVERY-WORKER']
    identity = 'G6-FINAL-COMPANION-TRANSITION'
    art = evidence_current(o, identity, folder)
    need(current and verification['result_id'] == current['result_id']
         and owner['state'] == 'completed' and owner['subtask_id'] == 'COMPANION-DELIVERY'
         and current['assignment_id'] == 'G6-COMPANION-DELIVERY-WORKER'
         and art['assignment_id'] == current['assignment_id'] and art['generation'] == 6
         and art['path'] == 'artifacts/orchestration/' + identity + '.json'
         and identity in current['artifact_ids'] and identity in verification['artifacts']
         and _COMPANION_TASK_REVIEW in current['checks'],
         'ORCH_COMPANION_TRANSITION', 'No completed current exact final companion writer and independent review.')
    transition = _read_family_file(root, (folder / art['path']).relative_to(root).as_posix(), art['sha256'])
    planned = _read_family_file(root, _COMPANION_TASK_SELECTION['path'], _COMPANION_TASK_SELECTION['sha256'])
    replacement = _read_family_file(root, _COMPANION_TASK_REVIEW['path'], _COMPANION_TASK_REVIEW['sha256'])
    need(transition.get('kind') == 'performed_active_native_companions' and type(transition.get('schema_version')) is int
         and transition['schema_version'] == 1 and transition['request'] == _COMPANION_TASK_SELECTION
         and transition['replacement_review'] == _COMPANION_TASK_REVIEW
         and replacement['status'] == 'exact_final_companion_replacements_reviewed'
         and replacement['request'] == _COMPANION_TASK_SELECTION and replacement['accepted'] == transition['accepted_record']
         and transition['accepted_record'] == planned['accepted'] and transition['layout_review'] == planned['layout_review']
         and replacement['reviewed_layout'] == planned['layout_review']
         and transition['manifest'] == planned['manifest'], 'ORCH_COMPANION_TRANSITION', 'Incorrect selected companion operation or edition.')
    before, now = {}, {row['path']: row for row in current['changes']}
    need(set(now) == set(_COMPANION_TASK_PATHS) and len(current['changes']) == len(now)
         and transition['installed'] == current['changes'] and len(planned['rows']) == len(now),
         'ORCH_COMPANION_TRANSITION', 'Only the exact five accepted current companion files can be selected.')
    for row in planned['rows']:
        path = row['path']
        need(path in now and path not in before and path in owner['fit']['writes']
             and now[path] == {'path': path, 'sha256': row['candidate']['sha256']},
             'ORCH_COMPANION_TRANSITION', 'Incorrect current companion path or reviewed postimage.')
        evidence(row['candidate'], root)
        evidence(row['preimage'], root)
        need(type(row['mode']) is int and stat.S_IMODE(confined(root, path, must_exist=True).stat().st_mode) == row['mode'],
             'ORCH_COMPANION_TRANSITION', 'The exact current companion file mode differs from the reviewed version.')
        before[path] = {'path': path, 'sha256': row['preimage']['sha256']}
    need(transition['previous'] == [{'path': row['path'], 'archive': row['preimage']} for row in planned['rows']],
         'ORCH_COMPANION_TRANSITION', 'Missing exact retained former companion bytes.')
    evidence_list(result['changes'], nonempty=nonempty)
    need(all(result['changes'].count(ref) == 1 for ref in before.values()),
         'ORCH_COMPANION_TRANSITION', 'An exact former active companion file is missing or ambiguous.')
    for item in result['changes']:
        if item != before.get(item['path']):
            evidence(item, root)
    return True


_FINAL_SOURCE_EDGES = {'G5-RESULT-CORPUS-R5': {'assignment': 'G5-CORPUS-IMPL',
                         'events': ['7e58c20df510b677d9ca7c5abd85451fad1180d168accaa8438e6ea9d357783c',
                                    '6a4c38f00a8ae5dd6bb221d604498000ec6222ba6787ee2930725606ca581e9e'],
                         'fields': {'changes': ('Research/lean-migration-map.json',),
                                    'inspection': ('Research/lean-migration-map.json',)},
                         'generation': 5,
                         'round': 5,
                         'subtask': 'CORPUS-INVENTORY',
                         'successor': 'FINAL-MIGRATION-MAP'},
 'G5-RESULT-IF': {'assignment': 'G5-IF-IMPL',
                  'events': ['f31794ee054e4a420e0462514affbde5981cd98361106094f137ce91636b3c96',
                             'ffa2b6a875b4d8e1ffee9e59d57a1a57a5118f13ac9d180b2b14e388ca510e85'],
                  'fields': {'changes': ('docs/physics-builds-and-recovery.md',)},
                  'generation': 5,
                  'round': 5,
                  'subtask': 'INTERFACES',
                  'successor': 'FINAL-GUIDES'},
 'G6-RESULT-ACTIVE-FORMAT-GUIDANCE-R2': {'assignment': 'G6-ACTIVE-FORMAT-GUIDANCE-WORKER',
                                         'events': ['3874802014e164ae4da6b2d60e641ae705beb2dd437fbf7e16165a4b850a1baa',
                                                    '537dabc6d5a6d07919a39642d5e42f0ca7acf7632c8674d2d6cf6666d5e831bd'],
                                         'fields': {'checks': ('docs/physics-status-and-capabilities.md',
                                                               'docs/sys4ai-runtime.md'),
                                                    'inspection': ('docs/physics-status-and-capabilities.md',
                                                                   'docs/sys4ai-runtime.md')},
                                         'generation': 6,
                                         'round': 2,
                                         'subtask': 'ACTIVE-FORMAT-GUIDANCE',
                                         'successor': 'FINAL-GUIDES'},
 'G6-RESULT-MEMORY-FORMATS-R1': {'assignment': 'G6-MEMORY-FORMATS-WORKER',
                                 'events': ['5831c25249bde936c9c4d9f01ea4df6e3b5efa28c17ba46d9ddb67e23093f55e',
                                            'b08e8216b6c92135d33bb18547cdf463a93d075e3fb139e5b026f90ed4a18bf8'],
                                 'fields': {'changes': ('memory.yaml',)},
                                 'generation': 6,
                                 'round': 1,
                                 'subtask': 'MEMORY-FORMATS',
                                 'successor': 'KNOWLEDGE-INTEGRATION'},
 'G6-RESULT-ONTOLOGY-BINDINGS-R1': {'assignment': 'G6-ONTOLOGY-BINDINGS-WORKER',
                                    'events': ['27d8a5bbb2413e5ee46f7df6e67d860a1c7598539f9ed9bb20347c0e055e03da',
                                               '94c6c04af99f427f13b8b99bf6620b9ec69f7db1166bbd100234e36bc9528607'],
                                    'fields': {'changes': ('ontology.yaml',)},
                                    'generation': 6,
                                    'round': 1,
                                    'subtask': 'ONTOLOGY-BINDINGS',
                                    'successor': 'KNOWLEDGE-INTEGRATION'},
 'G6-RESULT-PROJECT-APP-R1': {'assignment': 'G6-PROJECT-APP-WORKER',
                              'events': ['31cc5e81a519dc7a3bbf208572376061202d25b6fbe548146c0238a9a81a6cde',
                                         'dca79306eec376b2a045e20dd23a7f7e4fc6f189e055bfd103fcdf8f755798c7'],
                              'fields': {'changes': ('.agents/skills/ontology/scripts/project_app_knowledge.py',)},
                              'generation': 6,
                              'round': 1,
                              'subtask': 'PROJECT-APP',
                              'successor': 'KNOWLEDGE-INTEGRATION'}}
_FINAL_SOURCE_SELECTIONS = {'FINAL-GUIDES': {'dependencies': ['FAMILY-DELIVERY', 'COMPANION-DELIVERY'],
                  'kind': 'performed_final_source_artifacts',
                  'review': {'path': 'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/bootstrap-g6/final-guides-independent-review.json',
                             'sha256': '51a194bfba54b564a6c88cc1d466d4ac88cfe6695a362e7e1a3b6046c7501cbe'},
                  'rows': {'docs/physics-builds-and-recovery.md': {'candidate': {'path': 'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/bootstrap-g6/final-handoff-guides/candidate/docs/physics-builds-and-recovery.md',
                                                                                 'sha256': '4056edf7d5d7c3e9d36dc64473843a0c3f34eac7e81e88cc812d89dca6d75ec3'},
                                                                   'preimage': {'path': 'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/bootstrap-g6/final-handoff-guides/original/docs/physics-builds-and-recovery.md',
                                                                                'sha256': '31135c7474d93a0791fea1c47b7ae59b4fcf938a4676d18c26b92d0747147beb'}},
                           'docs/physics-status-and-capabilities.md': {'candidate': {'path': 'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/bootstrap-g6/final-handoff-guides/candidate/docs/physics-status-and-capabilities.md',
                                                                                     'sha256': '1637d11ad1ba40abde7997a1b6e173dbc71abb2a84cf8202a8b9e11888792caf'},
                                                                       'preimage': {'path': 'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/bootstrap-g6/final-handoff-guides/original/docs/physics-status-and-capabilities.md',
                                                                                    'sha256': '33175c3604fa7b637fb2c23efe65232d6a9840f711e9baf758a69bba1e6bd2af'}},
                           'docs/sys4ai-runtime.md': {'candidate': {'path': 'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/bootstrap-g6/final-handoff-guides/candidate/docs/sys4ai-runtime.md',
                                                                    'sha256': '7e10e801ee0888e105af01e2262d21ef89c35d982e68e63a7fa62357c6653e19'},
                                                      'preimage': {'path': 'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/bootstrap-g6/final-handoff-guides/original/docs/sys4ai-runtime.md',
                                                                   'sha256': 'a9232ace7618d36e9e79be66a10a6b37ce19d3dea3847cbaa214225e589e3017'}}},
                  'selection': {'path': 'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/bootstrap-g6/final-handoff-guides/intake.json',
                                'sha256': 'ac8ba1de75f6e7cc9b360d06cf3573f747255a52d5880ae1ecc365b07332e990'}},
 'FINAL-MIGRATION-MAP': {'dependencies': ['KNOWLEDGE-INTEGRATION'],
                         'kind': 'performed_final_source_artifacts',
                         'review': {'path': 'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/bootstrap-g6/final-migration-map-review.json',
                                    'sha256': '4a892780541624debed20cd1805ce14bca26f98aaf318293ec218f1a5c691761'},
                         'rows': {'Research/lean-migration-map.json': {'candidate': {'path': 'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/bootstrap-g6/final-migration-map/lean-migration-map.json',
                                                                                     'sha256': '9b4ec7fb26f496ae6085d5e52c9bbefa81f51f7dd7150093af751deb95adde86'},
                                                                       'preimage': {'path': 'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/bootstrap-g6/final-migration-map/original-map.json',
                                                                                    'sha256': '81cc703cdf8e162f13dc04c9b3d7bbb1266eb75636fcc85592d294f417588a7f'}}},
                         'selection': {'path': 'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/bootstrap-g6/final-migration-map/intake.json',
                                       'sha256': '607c6666122f8acd7e775bde9c9604840863c0bda3d4aa4ee703e5ee3dac4730'}},
 'KNOWLEDGE-INTEGRATION': {'dependencies': ['FAMILY-DELIVERY', 'COMPANION-DELIVERY', 'FINAL-GUIDES'],
                           'kind': 'performed_final_knowledge_sources',
                           'review': {'path': 'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/bootstrap-g6/final-knowledge-independent-review.json',
                                      'sha256': '94fb89af1e419ceb2ff74e2b38640007f53c83d566dea42e21bea6f59f3a2cf2'},
                           'rows': {'.agents/skills/ontology/scripts/project_app_knowledge.py': {'candidate': {'path': 'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/bootstrap-g6/final-project-app-home/project_app_knowledge.py',
                                                                                                               'sha256': '969712628752f925c8ad6ecc21fda871dd7bda857b4a3d78d4ed41b0a49e44fe'},
                                                                                                 'preimage': {'path': 'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/MANAGER-G6/final-knowledge-integration/original/.agents/skills/ontology/scripts/project_app_knowledge.py',
                                                                                                              'sha256': '0c1ac9e96a9f6bb265340f72b682fbfd14cd6017ddae865db9a5fd55ec2514c6'}},
                                    'ONTOLOGY/bindings/bindings.jsonld': {'candidate': {'path': 'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/bootstrap-g6/final-ontology-sources/bindings.jsonld',
                                                                                        'sha256': '7971fda2c7e28b14819633ff6c31b408210fe81c14f7d4c48ac7553a140045ee'},
                                                                          'preimage': {'path': 'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/MANAGER-G6/final-knowledge-integration/original/ONTOLOGY/bindings/bindings.jsonld',
                                                                                       'sha256': '594d381d60e5cc85a062b850390dfa98e412e6b8c5a3c27257ec7c3dcc00c8f7'}},
                                    'ONTOLOGY/modules/project/project.jsonld': {'candidate': {'path': 'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/bootstrap-g6/final-ontology-sources/project.jsonld',
                                                                                              'sha256': '06b65900584ce4de0fe1990021d590693eb19d4a194f8d021747b990004ea64f'},
                                                                                'preimage': {'path': 'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/MANAGER-G6/final-knowledge-integration/original/ONTOLOGY/modules/project/project.jsonld',
                                                                                             'sha256': 'c9274bc831f97db2798d5e2566470658c1dc9b121cf4d974d5a48c1223fdf885'}},
                                    'memory.yaml': {'candidate': {'path': 'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/bootstrap-g6/final-project-app-home/memory.yaml',
                                                                  'sha256': '9730ebb172158e89d4bd4290d8de10bad979b688df30660bda740fead7b812ee'},
                                                    'preimage': {'path': 'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/MANAGER-G6/final-knowledge-integration/original/memory.yaml',
                                                                 'sha256': 'efab855f23a332a412fe976e158a675811954149bab6ed2919e7b80d2653c53a'}},
                                    'ontology.yaml': {'candidate': {'path': 'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/bootstrap-g6/final-ontology-sources/ontology.yaml',
                                                                    'sha256': 'fb93bb5ff375f206a5a7786e57f4bbe91cb50e83b96b1975d11754e85419892c'},
                                                      'preimage': {'path': 'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/MANAGER-G6/final-knowledge-integration/original/ontology.yaml',
                                                                   'sha256': 'c34b60bd8f2b6f3332640e2a00c58e835820f0a7cb9040246f9fc4cdd34ae561'}},
                                    'project-app.json': {'candidate': {'path': 'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/bootstrap-g6/final-project-app-home/project-app.json',
                                                                       'sha256': 'ef4bd8646160bcf0a147ffb36aff0e474d1fa2d4f4ae6a47a70df5e1715a1d6d'},
                                                         'preimage': {'path': 'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/MANAGER-G6/final-knowledge-integration/original/project-app.json',
                                                                      'sha256': 'df5151f7895d6650650660a592ab437e9115ed5eba673d2b8cfe2b945902f1ef'}}},
                           'selection': {'path': 'Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/MANAGER-G6/final-knowledge-integration/selected.json',
                                         'sha256': '891e72bf4054587ee02c56c32061b453e0d91b5ae2be3cd2aab8f0a830ae46e4'}}}


def _final_source_references(values, result, task, o, root, folder, *, field, nonempty=False):
    edge = _FINAL_SOURCE_EDGES.get(result['result_id'])
    if (edge is None or task.get('task_id') != _FAMILY_TASK_ID or folder != root / 'Tasks' / _FAMILY_TASK_FOLDER
            or o['version'] != 1 or o['execution_id'] != _FAMILY_EXECUTION or field not in edge['fields']):
        return False
    generation, sid, owner = (edge[key] for key in ('generation', 'subtask', 'assignment'))
    if o['generation'] != generation or result['assignment_id'] != owner:
        return False
    pre_owner = o['assignments'].get(owner)
    if not pre_owner or pre_owner['subtask_id'] != sid or result != o['results'].get(result['result_id']):
        return False
    verification = o['subtasks'][sid]['verified'][-1]
    need(verification['result_id'] == result['result_id'] and result['round'] == edge['round']
         and values == (verification['inspection'] if field == 'inspection' else result[field]),
         'ORCH_FINAL_SOURCE_LINEAGE', 'Historical evidence differs from its exact selected result.')
    for kind, data, digest in zip(('result.record', 'subtask.verify'), (result, verification), edge['events'], strict=True):
        need(any(event['kind'] == kind and event['data'] == data and event['sha256'] == digest
                 and event['generation'] == generation and event['execution_id'] == _FAMILY_EXECUTION
                 for event in o['events']), 'ORCH_FINAL_SOURCE_LINEAGE', 'Exact predecessor event is unavailable.')
    current = _native_cutover_task.get() if o['generation'] == 5 else task
    if current is None:
        return False
    authority = current['orchestration']
    successor = edge['successor']
    st = authority['subtasks'].get(successor)
    if not st or not st['verified']:
        return False
    scoped = _FINAL_SOURCE_SELECTIONS[successor]
    need(current.get('task_id') == _FAMILY_TASK_ID and authority['version'] == 1 and authority['generation'] == 6
         and authority['execution_id'] == _FAMILY_EXECUTION and authority['writer'] == _NATIVE_CUTOVER_OWNER
         and st['round'] == 1 and st['baseline']['dependencies'] == scoped['dependencies'],
         'ORCH_FINAL_SOURCE_LINEAGE', 'Final source owner has wrong Task, generation or dependencies.')
    checked = verified_current(authority, successor, current, root, folder)
    expected_result = 'G6-RESULT-' + successor + '-R1'
    expected_owner = 'G6-' + successor + '-WORKER'
    artifact_id = 'G6-' + successor + '-TRANSITION'
    performed = authority['results'].get(expected_result)
    producer = authority['assignments'].get(expected_owner)
    artifact = evidence_current(authority, artifact_id, folder)
    need(performed and producer and performed['assignment_id'] == expected_owner and checked['result_id'] == expected_result
         and producer['state'] == 'completed' and producer['function'] == 'worker' and producer['subtask_id'] == successor
         and artifact_id in checked['artifacts'] and artifact_id in performed['artifact_ids']
         and artifact['assignment_id'] == expected_owner and artifact['generation'] == 6
         and artifact['path'] == 'artifacts/orchestration/' + artifact_id + '.json',
         'ORCH_FINAL_SOURCE_LINEAGE', 'Final source successor is not a verified exact performed owner result.')
    evidence(scoped['selection'], root)
    evidence(scoped['review'], root)
    need(scoped['selection'] in performed['checks'] and scoped['review'] in performed['checks'],
         'ORCH_FINAL_SOURCE_LINEAGE', 'Final source result must retain exact selection and independent review.')
    transition = _read_family_file(root, (folder / artifact['path']).relative_to(root).as_posix(), artifact['sha256'])
    need(type(transition.get('schema_version')) is int and transition['schema_version'] == 1
         and transition['kind'] == scoped['kind'] and transition['selection'] == scoped['selection']
         and transition['independent_review'] == scoped['review']
         and transition.get('scope', successor) == successor,
         'ORCH_FINAL_SOURCE_LINEAGE', 'Wrong exact confirmed transition scope or review.')
    installed = {item['path']: item for item in transition['installed']}
    need(len(installed) == len(transition['installed']) and set(installed) == set(scoped['rows']),
         'ORCH_FINAL_SOURCE_LINEAGE', 'A confirmed transition must name its exact proposed source paths once.')
    evidence_list(values, nonempty=nonempty)
    path_scope = edge['fields'][field]
    seen = set()
    for operand in values:
        path = operand['path']
        if path not in path_scope:
            evidence(operand, root)
            continue
        row = scoped['rows'][path]
        live = installed[path]
        need(path not in seen and operand['sha256'] == row['preimage']['sha256']
             and live == {'path': path, 'sha256':row['candidate']['sha256']}
             and performed['changes'].count(live) == 1,
             'ORCH_FINAL_SOURCE_LINEAGE', 'Final source postimage has no exact original, selected and installed version.')
        for item in (row['preimage'], row['candidate'], live):
            evidence(item, root)
        seen.add(path)
    need(seen == set(path_scope), 'ORCH_FINAL_SOURCE_LINEAGE', 'Bound historical references are incomplete.')
    return True


_EDITION_INSPECTION_MANAGER = 'HUMAN-READABLE-MANAGER-G2'
_EDITION_INSPECTION_WRITER = '/root/human_readable_manager_g2'
_EDITION_INSPECTION_TASK_PROVIDER = '.agents/skills/agent-task/scripts/task_state.py'
_EDITION_INSPECTION_ORCH_PROVIDER = '.agents/skills/agent-task/scripts/orchestration_state.py'
_EDITION_INSPECTION_APP_PINS = '.agents/skills/ontology/assets/project-app/owner-compatibility.json'
_EDITION_INSPECTION_OPERANDS = (
    _EDITION_INSPECTION_TASK_PROVIDER,
    _EDITION_INSPECTION_ORCH_PROVIDER,
    '.agents/skills/collaborate/scripts/collaboration_task.py',
    '.agents/skills/collaborate/scripts/collaboration_install.py',
    _EDITION_INSPECTION_APP_PINS,
    '.agents/skills/ontology/explorer/assets/manifest.json',
)
_EDITION_INSPECTION_ARCHIVE = str(Path(_EDITION_WORK).parent / 'director/capacity-analytical-cutover')
_EDITION_INSPECTION_CODE = 'ORCH_EDITION_INSPECTION_PROOF'


def _edition_inspection_provider(root):
    """Bind the installation or the App's reviewed private Task owner copy."""
    provider = Path(__file__).resolve()
    if root != root.resolve():
        return False
    if provider == root / _EDITION_INSPECTION_ORCH_PROVIDER:
        return True
    mirror = provider.parents[4]
    if (not mirror.name.startswith('sys4ai-app-owner-')
            or provider != mirror / _EDITION_INSPECTION_ORCH_PROVIDER
            or stat.S_IMODE(mirror.stat().st_mode) != 0o700
            or Path(sys.argv[0]) != mirror / _EDITION_INSPECTION_TASK_PROVIDER):
        return False
    manifest = _edition_json(root, {'path': _EDITION_INSPECTION_APP_PINS})
    row = manifest.get('owners', {}).get('task', {})
    if row.get('entry') != _EDITION_INSPECTION_TASK_PROVIDER:
        return False
    for path in (_EDITION_INSPECTION_TASK_PROVIDER, _EDITION_INSPECTION_ORCH_PROVIDER):
        pin = row.get('files', {}).get(path)
        digest(pin)
        _edition_read(root, path, limit=_EDITION_METADATA_BYTES, expected=pin)
        _edition_read(mirror, path, limit=_EDITION_METADATA_BYTES, expected=pin)
    return True


def _edition_inspection_event(o, kind, data, *, revision=None, exact_hash=None):
    matches = []
    for position, event in enumerate(o['events']):
        if (event['kind'] != kind or event['data'] != data
                or event['actor'] != _EDITION_INSPECTION_WRITER
                or event['execution_id'] != _EDITION_EXECUTION or event['generation'] != 2
                or revision is not None and event['revision'] != revision):
            continue
        payload = {key: value for key, value in event.items() if key not in ('sha256', 'revision')}
        if hash_json(payload) == event['sha256'] and (exact_hash is None or event['sha256'] == exact_hash):
            matches.append((position, event['revision']))
    need(len(matches) == 1, _EDITION_INSPECTION_CODE,
         'Missing or ambiguous exact inspection-lineage event: ' + kind)
    return matches[0]


def _edition_inspection_outcome(o, task, root, folder, original_assignments, proof):
    sid, aid, rid, artifact_id = proof
    scope = f'{_EDITION_WORK}/{aid}'
    source = scope + '/outcome.json'
    technical = o['subtasks'].get(sid)
    need(technical and technical['verified'], _EDITION_INSPECTION_CODE,
         'The selected replacements have no closed independent technical verification.')
    baseline = technical['baseline']
    need(baseline['category'] == 'generic' and technical['round'] == 1
         and baseline['implementation_required'] and not baseline['dependencies']
         and not technical['dependency_versions'] and baseline['writes'] == [scope],
         _EDITION_INSPECTION_CODE, 'The technical proof must have independent inputs and one exact work grant.')
    assigned = producer(o, aid, 'worker')
    need(assigned['subtask_id'] == sid and assigned['state'] == 'completed'
         and assigned['native_id'] != o['writer']
         and all(assigned['native_id'] != old['native_id'] for old in original_assignments)
         and assigned['fit']['writes'] == [scope]
         and assigned['role']['name'] == 'project-sub-agent'
         and receipt(assigned['native_receipt'], launch=True, parent=o['writer']) == assigned['native_id']
         and assigned['native_id'].startswith(o['writer'] + '/'),
         _EDITION_INSPECTION_CODE, 'The technical proof has no distinct completed native producer.')
    need(edition_work_scope(task, o, assigned, root, folder, purpose='result') == scope,
         _EDITION_INSPECTION_CODE, 'The technical proof lacks the selected edition worker grant.')
    for name, pin in (('agents_path', 'agents_sha256'), ('role_path', 'role_sha256')):
        evidence({'path': assigned['role'][name], 'sha256': assigned['role'][pin]}, root)
    evidence_list(assigned['context'], root, nonempty=True)
    require_input_packet(o, assigned, task, root, folder)

    closed = technical['verified'][-1]
    result = o['results'].get(rid)
    need(result and result['assignment_id'] == aid and closed['result_id'] == rid
         and closed['subtask_id'] == sid and closed['acceptance_id'] is None
         and result['acceptance_id'] is None
         and result['baseline'] == closed['baseline'] == technical['digest']
         and result['round'] == closed['round'] == technical['round']
         and result['artifact_ids'] == [artifact_id] and closed['artifacts'] == [artifact_id],
         _EDITION_INSPECTION_CODE, 'The current result and verification must name the same technical outcome.')
    latest = next((value for value in reversed(event_records(o, 'result.record', 'result_id', 'results'))
                   if o['assignments'][value['assignment_id']]['subtask_id'] == sid
                   and value['baseline'] == technical['digest'] and value['round'] == technical['round']), None)
    need(latest == result, _EDITION_INSPECTION_CODE, 'The technical verification has a newer unverified result.')
    criteria_cover(closed['criteria'], baseline['criteria'])
    registered = evidence_current(o, artifact_id, folder)
    immutable_path = 'artifacts/orchestration/' + artifact_id + '.json'
    need(registered['assignment_id'] == aid and registered['generation'] == 2
         and registered['path'] == immutable_path
         and result['changes'] == [{'path': source, 'sha256': registered['sha256']}],
         _EDITION_INSPECTION_CODE, 'The technical outcome is outside its exact registered source binding.')
    observed = assigned['observations'][-1] if assigned['observations'] else None
    need(observed and receipt(observed['receipt'], subject=assigned['native_id']) == 'completed'
         and observed['changes'] == result['changes'],
         _EDITION_INSPECTION_CODE, 'The technical result lacks an exact completed observation.')
    reserved = {key: assigned[key] for key in
                ('assignment_id', 'subtask_id', 'slot', 'role', 'fit', 'runtime', 'settings', 'context')}
    statements = (
        ('subtask.define', {'subtask_id': sid, 'baseline': baseline}),
        ('assignment.reserve', reserved),
        ('assignment.receipt', {'assignment_id': aid, 'receipt': assigned['native_receipt']}),
        ('assignment.reads', {'assignment_id': aid, 'role_reads': assigned['role_reads']}),
        ('assignment.observe', {'assignment_id': aid, **observed}),
        ('artifact.register', {'artifact_id': artifact_id, 'assignment_id': aid, 'source_path': source}),
        ('result.record', result),
        ('subtask.verify', closed),
    )
    # The two earlier technical proofs retain their originally observed event chains.
    previous, initial, pins = {
        _EDITION_ANALYTICAL_PROOF: (_EDITION_ADMISSION_RESULT, 491, _EDITION_ANALYTICAL_EVENTS),
        _EDITION_FAMILY_PROOF: (_EDITION_ANALYTICAL_RESULT, 765, _EDITION_FAMILY_EVENTS),
        _EDITION_FINAL_PROOF: (_EDITION_FAMILY_RESULT, 989, _EDITION_FINAL_EVENTS),
        _EDITION_CLOSEOUT_PROOF: (_EDITION_FINAL_RESULT, None, None),
    }[proof]
    original_sid, _, _, _, (revision, _, event_sha) = _EDITION_INSPECTION_RECORDS[previous]
    original_verification = o['subtasks'][original_sid]['verified'][-1]
    ordered = [_edition_inspection_event(o, 'subtask.verify', original_verification,
                                         revision=revision, exact_hash=event_sha)]
    for offset, (kind, body) in enumerate(statements):
        ordered.append(_edition_inspection_event(
            o, kind, body, revision=initial + offset if initial is not None else None,
            exact_hash=pins[offset] if pins is not None else None))
    need(all(left[0] < right[0] and left[1] < right[1] for left, right in zip(ordered, ordered[1:])),
         _EDITION_INSPECTION_CODE, 'Technical proof admission, completion, registration and verification are out of order.')
    evidence_list(result['changes'], root, nonempty=True)
    raw, _, _ = _edition_read(root, (folder / immutable_path).relative_to(root).as_posix(),
                              limit=_EDITION_METADATA_BYTES, size=registered['size'],
                              expected=registered['sha256'], capture=True)
    return _edition_decode(raw), result, closed, assigned



_EDITION_INSPECTION_RECORDS = {
    'edition-admission-worker-g2-result': (
        'EDITION-ADMISSION', 'edition-admission-worker', ('inspection',),
        (88, '283e3c26574e859402a75fe36d6e7f201ec1dc0bfc3544d7fbc1282b72cc04a2',
         '896c7dac5d0ed4777125b9b3180ce17bbdfcc0ee88f6d8edfc3a1bd7a8a734a7'),
        (242, '20cab9b07ef9ec869810868523d328bc7f99d14a8f8a32cffb28693c3f96c213',
         '01f7a09d3f3ce11b5449896845abd833967f2bac5d809c6283e215c80bd83d09'),
    ),
    'edition-analytical-capacity-check-g2-result': (
        'EDITION-CAPACITY-ANALYTICAL-READBACK', 'edition-analytical-capacity-check',
        ('checks', 'inspection'),
        (497, '10025a0cec7de97f5b89dcce960e77a69a645a0a822926479cd978479a85731a',
         '4f703fe4eea21520ef5a1510fbf0ce3920152a1c9171004740008511651eb4e2'),
        (498, '932fc38019c51efda69bc32edebb385a512a681f164342af20a88cdcef15c8c6',
         '22497f028ee12d4bf33a62cb31550841f87637c673f13ab276235971274ac9d9'),
    ),
    'edition-family-capacity-check-g2-result': (
        'EDITION-CAPACITY-FAMILY-READBACK', 'edition-family-capacity-check', ('checks', 'inspection'),
        (771, '3b6d5a4adeb1934aabe1496a604a6a97c22b9338c7fe6ad81569576d507298d5',
         '40a6934465f23a0d722c8eadca62d49055ce85d8e9a1398cf6b7f1571b6d7699'),
        (772, '40fef605227a04284392ff253897efda8847d5d76447ee685e50a11cd496cbba',
         '4380b535ee38f78aee6d902bc693f515d9d4eb5d84b44a17c50de9c8261c7cb1'),
    ),
    'edition-final-capacity-check-g2-result': (
        'EDITION-CAPACITY-FINAL-READBACK', 'edition-final-capacity-check', ('checks', 'inspection'),
        (995, 'fb3e237c3a4a83e211cc33281695021747e70bac299db625ddef0750488d9b23', '5cee46f437f9c47be60b8bbfa32fd0b44c7e215116293448308bc00de5a309a4'),
        (996, '347c1be5f09fe61caf3d29e9951d30ef85285378a0917ae2d0b71420523c5ea9', 'c4521bdf117158015b55fecfd5c1c8f6493e10ac6c84ffeb2a113944725327fa'),
    ),
}
_EDITION_ADMISSION_RESULT, _EDITION_ANALYTICAL_RESULT, _EDITION_FAMILY_RESULT, _EDITION_FINAL_RESULT = _EDITION_INSPECTION_RECORDS
_EDITION_ANALYTICAL_PROOF = (
    'EDITION-CAPACITY-ANALYTICAL-READBACK', 'edition-analytical-capacity-check',
    _EDITION_ANALYTICAL_RESULT, 'g2-analytical-capacity-provider-outcome',
)
_EDITION_FAMILY_PROOF = (
    'EDITION-CAPACITY-FAMILY-READBACK', 'edition-family-capacity-check',
    _EDITION_FAMILY_RESULT, 'g2-family-capacity-provider-outcome',
)
_EDITION_ANALYTICAL_EVENTS = (
    'dc00e26c31b212c4010ecdc6c0ea08f4053b3e48c7a519c2ca70d06af8ed6ad9',
    'ff05a66f844136e96c593375da79a1b7c81d124de69955adf2ed80b7d6913a8a',
    'b100af45aa81e5a81369a5ddb90aecd581f32defcf8df33fb9a0fbb2d2bbfd25',
    '6ed04c7fee47b8e959e858cc207e6fa67288cd5fece4d6ac816cb67dd0068f8d',
    '9885b30d20fd1bf919f074a8f533f06461e260610d51f5dd6a55984b1c2f1300',
    '7cf20750a0ab238e2f4e6650eae5d7677a7956bb0266b926130e0ff523ccfe0e',
    _EDITION_INSPECTION_RECORDS[_EDITION_ANALYTICAL_RESULT][3][2],
    _EDITION_INSPECTION_RECORDS[_EDITION_ANALYTICAL_RESULT][4][2],
)
_EDITION_FAMILY_ARCHIVE = str(Path(_EDITION_WORK).parent / 'director/capacity-family-cutover')
_EDITION_FINAL_PROOF = (
    'EDITION-CAPACITY-FINAL-READBACK', 'edition-final-capacity-check',
    'edition-final-capacity-check-g2-result', 'g2-final-capacity-provider-outcome',
)
_EDITION_CLOSEOUT_PROOF = (
    'EDITION-CAPACITY-CLOSEOUT-READBACK', 'edition-closeout-capacity-check',
    'edition-closeout-capacity-check-g2-result', 'g2-closeout-capacity-provider-outcome',
)
_EDITION_FINAL_EVENTS = (
    '701e7684d4d7471070b9820cfd47c5995ff3026e74bebd89e5ad6dc5baf6dc2a',
    'da79c84f2d9b59f6710195b616bf1aa75468269afea21ddd9ad7d66a3bc0610c',
    '54e3392184fdd0b5069d5417950fe9428b2abc69bd7940cca53f971b8284341e',
    '64f24e5a89fb39ab893baead6f9a31d7dc719a5ffaab5fa6375d1962de0a8438',
    '4e6cbd5e916e477294ab3f630bf49cbf8fb0cff940c7b763e0570a3827117d05',
    '8fa0a024f649bc47959cbe7ce6dc34620b92963a321194c44d563fccab24247a',
    _EDITION_INSPECTION_RECORDS[_EDITION_FINAL_RESULT][3][2],
    _EDITION_INSPECTION_RECORDS[_EDITION_FINAL_RESULT][4][2],
)
_EDITION_FAMILY_EVENTS = (
    'b43516be3160cfca2960974ffcc957ec99431764612eef3a721a429b3a1e1d91',
    'b064d1494edc37d347e765906df0307ebfd755234c2d38c97893fa0048ecbd94',
    '6dffdc0a025ac31eb8612b6c6c99ac0ec829dcd5fc1c6e499d362f020b59de9b',
    '359832a6708031d3c240dbfb01bbe77082b7c23d8aa5325a49a03ed5de0e4875',
    'b50552b37d72953ead3a0e228c4db907bd4b246b1886f80665714a014d6fba1a',
    '0f701ce694351f38c8b3e86dc584cfd2706881a676272d5f15c2d67136c5bb25',
    _EDITION_INSPECTION_RECORDS[_EDITION_FAMILY_RESULT][3][2],
    _EDITION_INSPECTION_RECORDS[_EDITION_FAMILY_RESULT][4][2],
)
_EDITION_FINAL_ARCHIVE = str(Path(_EDITION_WORK).parent / 'director/capacity-final-cutover')
_EDITION_CLOSEOUT_ARCHIVE = str(Path(_EDITION_WORK).parent / 'director/capacity-closeout-cutover')


def _edition_inspection_committed(o, committed):
    """Authenticate all proof operands before reading them from a trial view."""
    fixed = ('version', 'execution_id', 'generation', 'stage', 'bootstrap',
             'manager_id', 'writer', 'settings', 'context', 'source_refs',
             'authority', 'task_digest', 'events', 'history')
    if any(o[key] != committed[key] for key in fixed):
        return False
    original_artifacts = committed['results'].get(_EDITION_ADMISSION_RESULT, {}).get('artifact_ids', [])
    proofs = (_EDITION_ANALYTICAL_PROOF, _EDITION_FAMILY_PROOF, _EDITION_FINAL_PROOF, _EDITION_CLOSEOUT_PROOF)
    admission = _EDITION_INSPECTION_RECORDS[_EDITION_ADMISSION_RESULT]
    protected = {
        'assignments': (_EDITION_INSPECTION_MANAGER, admission[1], *(proof[1] for proof in proofs)),
        'subtasks': (admission[0], *(proof[0] for proof in proofs)),
        'results': (_EDITION_ADMISSION_RESULT, *(proof[2] for proof in proofs)),
        'artifacts': (*original_artifacts, *(proof[3] for proof in proofs)),
    }
    return all(o[section].get(key) == committed[section].get(key)
               for section, names in protected.items() for key in names)


def _edition_inspection_original(o, rid):
    sid, aid, _, result_pin, verification_pin = _EDITION_INSPECTION_RECORDS[rid]
    assignment = o['assignments'].get(aid)
    result = o['results'].get(rid)
    history = o['subtasks'].get(sid, {}).get('verified', [])
    verification = history[-1] if history else None
    need(assignment and assignment['subtask_id'] == sid
         and result and result['assignment_id'] == aid
         and verification and verification['result_id'] == rid,
         _EDITION_INSPECTION_CODE, 'The selected original delivery or verification is absent.')
    positions = []
    for kind, body, (revision, body_sha, event_sha) in (
            ('result.record', result, result_pin), ('subtask.verify', verification, verification_pin)):
        need(hash_json(body) == body_sha, _EDITION_INSPECTION_CODE,
             'The selected original result, verification or ordered evidence changed.')
        positions.append(_edition_inspection_event(o, kind, body, revision=revision, exact_hash=event_sha))
    need(positions[0][0] < positions[1][0], _EDITION_INSPECTION_CODE,
         'The original result and verification are out of order.')
    return result, verification, assignment


def _edition_inspection_operands(values, root, nonempty):
    evidence_list(values, nonempty=nonempty)
    selected = []
    for operand in values:
        if operand['path'] in _EDITION_INSPECTION_OPERANDS:
            selected.append(operand)
        else:
            evidence(operand, root)
    need(tuple(ref['path'] for ref in selected) == _EDITION_INSPECTION_OPERANDS,
         _EDITION_INSPECTION_CODE, 'The selected original inspection operands are incomplete.')
    return selected


def _edition_inspection_replacements(root, originals, rows, archive, granted, result, verification, *,
                                     installed_archive=None):
    need(isinstance(rows, list) and len(rows) == len(originals), _EDITION_INSPECTION_CODE,
         'The technical outcome must cover exactly the ordered original operands.')
    ordered = []
    for old, row in zip(originals, rows, strict=True):
        path = old['path']
        actual = path if installed_archive is None else f'{installed_archive}/preimages/{path}'
        _, checksum, info = _edition_read(root, actual, limit=_EDITION_METADATA_BYTES)
        installed = {'path': path, 'sha256': checksum}
        retained = {'path': f'{archive}/preimages/{path}', 'sha256': old['sha256']}
        reviewed = {'path': f'{archive}/postimages/{path}', 'sha256': installed['sha256']}
        need(checksum != old['sha256']
             and row == {'original': old, 'retained': retained, 'reviewed': reviewed, 'installed': installed},
             _EDITION_INSPECTION_CODE, 'The ordered old, retained, reviewed and installed operand bindings differ.')
        for operand in (retained, reviewed, installed):
            name = operand['path']
            need(any(name == grant or _edition_relative(name, grant) for grant in granted),
                 _EDITION_INSPECTION_CODE, 'An exact replacement operand lacks an independent read grant.')
            ordered.append(operand)
        mode = stat.S_IMODE(info[4])
        _edition_read(root, retained['path'], limit=_EDITION_METADATA_BYTES,
                      expected=retained['sha256'], mode=mode)
        _edition_read(root, reviewed['path'], limit=_EDITION_METADATA_BYTES,
                      expected=reviewed['sha256'], size=info[2], mode=mode)
    paths = {operand['path'] for operand in ordered}
    for inspected in (result['checks'], verification['inspection']):
        need([operand for operand in inspected if operand['path'] in paths] == ordered,
             _EDITION_INSPECTION_CODE, 'The independent inspection operands are missing, changed or out of order.')


def _edition_current_inspection(values, result, task, o, root, folder, field, nonempty):
    rid = result['result_id']
    retained = _edition_retained_source(task)
    if retained and rid == _EDITION_CLOSEOUT_PROOF[2] and field in ('checks', 'inspection'):
        proof = o['subtasks'][_EDITION_CLOSEOUT_PROOF[0]]['verified'][-1]
        need(result == o['results'][rid] and values == (result if field == 'checks' else proof)[field],
             _EDITION_INSPECTION_CODE, 'The retained closeout evidence field differs.')
        for operand in _edition_inspection_operands(values, root, nonempty):
            _edition_read(root, f"{retained['archive']}/preimages/{operand['path']}",
                          limit=_EDITION_METADATA_BYTES, expected=operand['sha256'])
        return True
    record = _EDITION_INSPECTION_RECORDS.get(rid)
    if not (record and field in record[2] and _edition_selected(task, o, root, folder)
            and o['generation'] == 2 and o['writer'] == _EDITION_INSPECTION_WRITER
            and o['manager_id'] == _EDITION_INSPECTION_MANAGER
            and _edition_inspection_provider(root)):
        return False
    committed = task['orchestration']
    need(task['folder_name'] == _EDITION_TASK_FOLDER and folder.resolve() == folder
         and _edition_json(root, {'path': 'project.json'}).get('project_id') == _EDITION_PROJECT,
         _EDITION_INSPECTION_CODE, 'The inspection reader has a detached Task or project.')
    task_path = (folder / 'task.json').relative_to(root).as_posix()
    _, (raw, _, _) = _edition_task_read(root, task, task_path)
    need(_edition_decode(raw) == task, _EDITION_INSPECTION_CODE,
         'The inspection reader did not receive the exact current Task.')
    need(committed is o or _edition_inspection_committed(o, committed), _EDITION_INSPECTION_CODE,
         'The trial view changes protected original or technical inspection records.')

    records = {key: _edition_inspection_original(o, key) for key in _EDITION_INSPECTION_RECORDS}
    expected_result, expected_verification, _ = records[rid]
    need(result == expected_result and values == (
        expected_result['checks'] if field == 'checks' else expected_verification['inspection']),
         _EDITION_INSPECTION_CODE, 'The supplied result or its ordered evidence is not the original field.')

    original_owners = [record[2] for record in records.values()]
    originals = [{'result': info[3][1], 'verification': info[4][1]}
                 for info in _EDITION_INSPECTION_RECORDS.values()]
    newer = (
        (_EDITION_CLOSEOUT_PROOF, _EDITION_CLOSEOUT_ARCHIVE,
         retained['archive'] if retained else None, 'edition_closeout_inspection_outcome'),
        (_EDITION_FINAL_PROOF, _EDITION_FINAL_ARCHIVE, _EDITION_CLOSEOUT_ARCHIVE, 'edition_final_inspection_outcome'),
        (_EDITION_FAMILY_PROOF, _EDITION_FAMILY_ARCHIVE, _EDITION_FINAL_ARCHIVE, 'edition_family_inspection_outcome'),
    )
    for count, (proof, archive, successor, kind) in zip((4, 3, 2), newer, strict=True):
        outcome, delivered, closed, assignment = _edition_inspection_outcome(
            o, task, root, folder, original_owners[:count], proof)
        _edition_kind(outcome, kind, 'originals replacements', version=1)
        need(outcome['originals'] == originals[:count], _EDITION_INSPECTION_CODE,
             'The technical outcome describes different original deliveries.')
        prior_result, prior_verification, _ = tuple(records.values())[count - 1]
        operands = _edition_inspection_operands(prior_verification['inspection'], root, True)
        need(_edition_inspection_operands(prior_result['checks'], root, True) == operands,
             _EDITION_INSPECTION_CODE, 'The selected earlier live operands differ across the two original fields.')
        _edition_inspection_replacements(root, operands, outcome['replacements'], archive,
                                         assignment['fit']['reads'], delivered, closed, installed_archive=successor)
        if successor is None:
            verified_current(o, proof[0], task, root, folder)

    analytical, analytical_verification, _ = records[_EDITION_ANALYTICAL_RESULT]
    analytical_outcome, _, _, analytical_owner = _edition_inspection_outcome(
        o, task, root, folder, original_owners[:1], _EDITION_ANALYTICAL_PROOF)
    _edition_kind(analytical_outcome, 'edition_inspection_outcome',
                  'original_result original_verification replacements', version=1)
    need(analytical_outcome['original_result'] == originals[0]['result']
         and analytical_outcome['original_verification'] == originals[0]['verification'],
         _EDITION_INSPECTION_CODE, 'The retained analytical outcome describes a different original delivery.')
    if rid == _EDITION_ADMISSION_RESULT:
        _edition_inspection_replacements(
            root, _edition_inspection_operands(values, root, nonempty), analytical_outcome['replacements'],
            _EDITION_INSPECTION_ARCHIVE, analytical_owner['fit']['reads'], analytical, analytical_verification,
            installed_archive=_EDITION_FAMILY_ARCHIVE)
    return True


def _current_result_references(values, result, task, o, root, folder, *, field, nonempty=False):
    if _edition_asset_references(values, task, o, o['assignments'].get(result['assignment_id']), root, folder,
                                 inspection='result', require_receipt=field == 'changes',
                                 approved_changes=result['changes']):
        return
    if _edition_current_inspection(values, result, task, o, root, folder, field, nonempty):
        return
    if not _final_source_references(values, result, task, o, root, folder, field=field, nonempty=nonempty):
        _delivery_reader_references(values, result, task, o, root, folder, field=field, nonempty=nonempty)


def result_changes(result, task, o, assignment, root, folder, nonempty, *, retained=False):
    if not retained and _edition_asset_references(result['changes'], task, o, assignment, root, folder,
                                                   inspection='result', require_receipt=True):
        return
    if not _selected_family_assignment(task, o, assignment, root, folder):
        if not retained or not (
                _companion_result_changes(result, task, o, assignment, root, folder, nonempty)
                or _formal_mechanism_previous(result, task, o, assignment, root, folder, nonempty)
                or _native_cutover_changes(result, task, o, assignment, root, folder, nonempty)
                or _publication_scope_predecessor(result, task, o, assignment, root, folder, nonempty)
                or _publication_source_changes(result, task, o, assignment, root, folder, nonempty)):
            if retained:
                _current_result_references(result['changes'], result, task, o, root, folder,
                                            field='changes', nonempty=nonempty)
            else:
                evidence_list(result['changes'], root, nonempty=nonempty)
        return
    evidence_list(result['changes'], nonempty=nonempty)
    evidence_list(result['checks'], nonempty=True)
    handled = _inspect_family_result(root, folder, o, assignment, result)
    for value in result['changes']:
        if value['path'] not in handled:
            evidence(value, root)


def native_id(value, version=None):
    if (version or _native_version.get()) == 2:
        native.identity(value)
        return
    text(value)
    need(re.fullmatch(r'/(?:[A-Za-z0-9_-]+/)*[A-Za-z0-9_-]+', value) and len(value) < 300, 'ORCH_NATIVE_ID', 'Expected an actual canonical native agent ID, not a role or logical ID.')


def fork_protocol():
    return _native_version.get() == 2 and (_native_protocol.get() or {}).get('schema_version') == 2


def typed_receipt(value, kind, *, subject=None, assignment_id=None):
    need(fork_protocol(), 'ORCH_NATIVE_PROTOCOL', 'Typed receipts require the explicit fork protocol.')
    native.validate_observation_v2(value, expected_kind=kind, subject=subject,
                                   broker_run_id=_native_session.get())
    if assignment_id is not None:
        need(value['reservation_id'] == assignment_id, 'ORCH_NATIVE_RESERVATION', 'Receipt belongs to another assignment reservation.')
    return value['facts']


def input_receipt(a, value, context):
    if fork_protocol():
        facts = typed_receipt(value, 'input_delivery', subject=a['native_id'], assignment_id=a['assignment_id'])
        need(set(facts['artifact_sha256s']) == {r['sha256'] for r in context},
             'ORCH_INPUT_RECEIPT', 'Actual input delivery differs from the exact rebound packet.')
        return
    keys(value, ('tool', 'native_id', 'artifact_sha256s', 'evidence'))
    need(value['tool'] in (('codex.turn/steer', 'codex.turn/start') if _native_version.get() == 2 else
                          ('collaboration.send_message', 'collaboration.followup_task'))
         and value['native_id'] == a['native_id'], 'ORCH_INPUT_RECEIPT', 'Input handoff must target the same actual native instance.')
    strings(value['artifact_sha256s']); text(value['evidence'])
    need(set(value['artifact_sha256s']) == {r['sha256'] for r in context},
         'ORCH_INPUT_RECEIPT', 'Input handoff must identify the exact packet digests.')


def conflict_receipt(o, conflict, slot, value, explanation_sha256, *, current=False):
    origins=[]
    for candidate_id in conflict['candidate_ids']:
        need(candidate_id in o['candidates'], 'ORCH_CONFLICT_DELIVERY', 'Missing originating candidate.')
        aid=o['candidates'][candidate_id]['assignment_id']
        need(aid in o['assignments'], 'ORCH_CONFLICT_DELIVERY', 'Missing originating assignment.')
        a=o['assignments'][aid]
        if a['slot']==slot and a not in origins:origins.append(a)
    need(len(origins)==1 and (not current or origins[0]['state']!='revoked'), 'ORCH_CONFLICT_DELIVERY', 'Conflict must return to the exact originating solver.')
    origin=origins[0]
    facts=typed_receipt(value, 'conflict_delivery', subject=origin['native_id'], assignment_id=origin['assignment_id'])
    need(facts['origin_assignment_id']==origin['assignment_id'] and facts['explanation_sha256']==explanation_sha256,
         'ORCH_CONFLICT_DELIVERY', 'Actual conflict delivery differs from the originating assignment or common explanation.')


def receipt(value, *, launch=False, subject=None, parent=None, version=None, session=None, native_protocol=None):
    if (version or _native_version.get()) == 2:
        selected = native_protocol if native_protocol is not None else _native_protocol.get()
        return native.observation(value, launch=launch, subject=subject, parent=parent,
                                  session=session or _native_session.get(),
                                  protocol_version=(selected or {}).get('schema_version',1))
    keys(value, ('tool', 'result'))
    if launch:
        need(value['tool'] == 'collaboration.spawn_agent', 'ORCH_NATIVE_RECEIPT', 'Launch identity requires a native spawn receipt.')
        keys(value['result'], ('task_name',))
        native_id(value['result']['task_name'])
        return value['result']['task_name']
    need(value['tool'] == 'collaboration.list_agents', 'ORCH_NATIVE_RECEIPT', 'Status requires a native list_agents receipt.')
    keys(value['result'], ('agents',))
    need(isinstance(value['result']['agents'], list), 'ORCH_NATIVE_RECEIPT', 'Invalid native roster.')
    seen = set(); found = None
    for item in value['result']['agents']:
        keys(item, ('agent_name', 'agent_status')); native_id(item['agent_name'])
        need(item['agent_name'] not in seen, 'ORCH_NATIVE_RECEIPT', 'Duplicate native roster ID.'); seen.add(item['agent_name'])
        status = item['agent_status']
        if isinstance(status, dict):
            keys(status, ('completed',)); text(status['completed']); status = 'completed'
        need(status in ('running', 'completed', 'interrupted', 'failed', 'idle'), 'ORCH_NATIVE_STATUS', 'Unsupported native state.')
        if item['agent_name'] == subject:
            found = status
    return found


def settings(value, root=None):
    keys(value, ('mode', 'model', 'effort', 'evidence'))
    need(value['mode'] in ('observed_equal', 'verified_inheritance'), 'ORCH_SETTINGS', 'Unverified settings prevent dispatch.')
    text(value['model'], nullable=True); text(value['effort'], nullable=True)
    if value['mode'] == 'observed_equal':
        need(value['model'] and value['effort'], 'ORCH_SETTINGS', 'Observed identity needs exact model and effort.')
    evidence_list(value['evidence'], root, nonempty=True)


def runtime(value, root=None):
    keys(value, ('tools', 'depth', 'available_slots', 'evidence'))
    strings(value['tools'], True); integer(value['depth'], 1); integer(value['available_slots'])
    required=({'thread/fork','thread/read','turn/start','turn/steer','turn/interrupt','thread/resume','owned-runtime-release'} if fork_protocol()
              else {'spawn_agent', 'list_agents', 'send_message', 'followup_task', 'interrupt_agent'})
    need(required <= set(value['tools']), 'ORCH_CAPABILITY', 'Selected native controls are unavailable.')
    evidence_list(value['evidence'], root, nonempty=True)


def role(value, root=None, *, roles_root=None, allow_catalog_additions=False):
    keys(value, ('name', 'agents_path', 'role_path', 'agents_sha256', 'role_sha256', 'catalog'))
    ident(value['name']); digest(value['agents_sha256']); digest(value['role_sha256']); evidence(value['catalog'], root)
    # Stored provenance keeps its original spelling. Only a fresh Roles pair
    # can authorize a new live reservation; validation never migrates history.
    layouts = ('Roles', 'roles') if root is None else ('Roles',)
    need(any(value['agents_path'] == f"{layout}/{value['name']}/AGENTS.md" and value['role_path'] == f"{layout}/{value['name']}/ROLE.md" for layout in layouts), 'ORCH_ROLE_PAIR', 'Role must be the exact current Roles pair; lowercase paths are historical provenance only.')
    if root is None:
        return
    roles_root = root if roles_root is None else roles_root
    need(sorted(p.name for p in roles_root.iterdir() if p.name.casefold() == 'roles') == ['Roles'], 'ORCH_ROLE_ROOT', 'The active directory must be spelled exactly Roles without a competing case variant.')
    for key, digest_key in (('agents_path', 'agents_sha256'), ('role_path', 'role_sha256')):
        p = confined(roles_root, value[key], must_exist=True)
        need(sha(p.read_bytes()) == value[digest_key], 'ORCH_ROLE_CHANGED', 'Role changed after selection.')
    helper = confined(root, '.agents/skills/manage-subagent-roles/scripts/role_catalog.py', must_exist=True)
    spec = importlib.util.spec_from_file_location('_sys4ai_live_role_catalog', helper)
    module = importlib.util.module_from_spec(spec); sys.modules[spec.name] = module; spec.loader.exec_module(module)
    try:
        catalog = module.build_catalog(roles_root)
        entry = module.find_valid_role(catalog, value['name'])
    except module.CatalogError as exc:
        raise OrchestrationError('ORCH_ROLE_INVALID', str(exc)) from exc
    need(entry.valid, 'ORCH_ROLE_INVALID', 'Selected bundle is invalid.')
    saved = json.loads(confined(root, value['catalog']['path'], must_exist=True).read_text())
    # The catalog fingerprint is generated by the role helper, not a role name assertion.
    current = catalog.as_dict() if hasattr(catalog, 'as_dict') else catalog.to_dict()
    need(current.get('role_root') == 'Roles' and entry.agents_file == value['agents_path'] and entry.role_file == value['role_path'], 'ORCH_ROLE_PAIR', 'The live catalog must identify the exact Roles pair.')
    need(current.get('index_status') == 'current', 'ORCH_ROLE_INDEX', 'Publish a current role index before assignment.')
    if allow_catalog_additions and isinstance(saved, dict) and saved.keys() == current.keys():
        prior_roles = saved['valid_roles']
        prior_names = {entry['name'] for entry in prior_roles}
        current_roles = current['valid_roles']
        metadata = saved.keys() - {'valid_roles', 'fingerprint'}
        if (value['name'] in prior_names and len(current_roles) > len(prior_roles)
                and all(saved[key] == current[key] for key in metadata)
                and [entry for entry in current_roles if entry['name'] in prior_names] == prior_roles):
            return
    need(saved == current, 'ORCH_CATALOG_STALE', 'Role selection requires a fresh matching filesystem catalog.')


def fit(value, root=None):
    keys(value, ('objective', 'capabilities', 'reads', 'writes', 'deliverable', 'tools', 'skills', 'authority', 'risk', 'stop', 'rationale'))
    for key in ('objective', 'deliverable', 'authority', 'risk', 'stop', 'rationale'):
        text(value[key])
    for key in ('capabilities', 'reads', 'writes', 'tools', 'skills'):
        strings(value[key], key == 'capabilities')
    if root:
        for p in value['reads'] + value['writes']:
            confined(root, p)


FIELDS = ('version execution_id generation stage bootstrap manager_id writer settings context source_refs authority task_digest subtasks assignments artifacts candidates reviews conflicts syntheses acceptances results verifications blockers events history').split()
COLLECTIONS = ('subtasks assignments artifacts candidates reviews conflicts syntheses acceptances results').split()
ASSIGN_FIELDS = ('assignment_id subtask_id slot function perspective role fit runtime settings context state native_id native_receipt role_reads observations generation acceptance_id baseline round input_receipt').split()
BASE_FIELDS = ('objective requirements inputs dependencies criteria category rationale reads writes protected authority implementation_required deliverable stop slots').split()
CAND_FIELDS = ('candidate_id assignment_id artifact_id baseline round supersedes findings revalidation').split()
REVIEW_FIELDS = ('review_id assignment_id candidate_id baseline round outcome findings').split()
SYNTH_FIELDS = ('synthesis_id assignment_id candidate_ids review_ids baseline round artifact_id dispositions resolved_conflicts').split()
ACCEPT_FIELDS = ('acceptance_id synthesis_id inspection').split()
RESULT_FIELDS = ('result_id assignment_id acceptance_id baseline round artifact_ids changes checks limitations').split()


def empty(version=1, controller_origin=None, native_protocol=None):
    o = {k: {} for k in COLLECTIONS}
    o.update(version=1, execution_id=None, generation=0, stage='unassigned', bootstrap=None, manager_id=None, writer=None, settings=None, context=[], source_refs=[], authority=None, task_digest=None, verifications=[], blockers=[], events=[], history=[])
    if version == 2:
        native.controller(controller_origin); native.protocol(native_protocol)
        o.update(version=2, controller_origin=copy.deepcopy(controller_origin), native_protocol=copy.deepcopy(native_protocol))
    else:
        need(type(version) is int and version == 1 and controller_origin is None and native_protocol is None, 'ORCH_VERSION', 'Unsupported orchestration selection.')
    return o


@versioned
def validate(o):
    version = o.get('version'); extra = ('controller_origin', 'native_protocol') if version == 2 else ()
    keys(o, (*FIELDS, *extra)); need(type(version) is int and version in (1, 2), 'ORCH_VERSION', 'Unsupported orchestration version.')
    if version == 2:
        native.controller(o['controller_origin']); native.protocol(o['native_protocol'])
    integer(o['generation'])
    need(o['stage'] in ('unassigned', 'reserved', 'receipt_recorded', 'active', 'stopping', 'stopped', 'blocked', 'finished'), 'ORCH_STAGE', 'Invalid execution stage.')
    if o['execution_id'] is not None:
        ident(o['execution_id']); digest(o['task_digest']); native_id(o['bootstrap']); native_id(o['writer']); settings(o['settings'])
    else:
        need(o == empty(version, o.get('controller_origin'), o.get('native_protocol')), 'ORCH_UNASSIGNED', 'Unassigned orchestration cannot invent execution state.')
    for k in COLLECTIONS:
        need(isinstance(o[k], dict), 'ORCH_COLLECTION', 'Expected record map.')
        for record_id in o[k]: ident(record_id)
    evidence_list(o['context']); evidence_list(o['source_refs']); strings(o['blockers'])
    for a in o['assignments'].values():
        keys(a, ASSIGN_FIELDS); ident(a['assignment_id']); role(a['role']); fit(a['fit']); runtime(a['runtime']); settings(a['settings']); evidence_list(a['context'])
        need(a['state'] in ('reserved', 'launch_uncertain', 'active', 'stop_requested', 'stopped', 'completed', 'failed', 'revoked'), 'ORCH_ASSIGNMENT_STATE', 'Invalid assignment state.')
        integer(a['generation'], 1); digest(a['baseline']); integer(a['round'])
        if version == 2 and a['role_reads'] is not None: role_reads(a, a['role_reads'])
        if fork_protocol() and a['input_receipt'] is not None: input_receipt(a, a['input_receipt'], a['context'])
        if a['native_id'] is not None: native_id(a['native_id']); need(receipt(a['native_receipt'], launch=True) == a['native_id'], 'ORCH_NATIVE_RECEIPT', 'Native ID disagrees with stored launch receipt.')
        need(isinstance(a['observations'], list), 'ORCH_OBSERVATION', 'Invalid observations.')
        for obs in a['observations']:
            keys(obs, ('receipt', 'changes'))
            if fork_protocol():native.validate_observation_v2(obs['receipt'],subject=a['native_id'],broker_run_id=_native_session.get())
            else:receipt(obs['receipt'], subject=a['native_id'])
            evidence_list(obs['changes'])
        if fork_protocol() and a['native_id'] is not None:native.loaded_actor(a)
    for s in o['subtasks'].values():
        keys(s, ('baseline', 'digest', 'task_digest', 'round', 'versions', 'verified', 'dependency_versions', 'active_conflicts'))
        baseline(s['baseline']); digest(s['digest']); digest(s['task_digest']); integer(s['round'], 1)
        need(hash_json(s['baseline']) == s['digest'], 'ORCH_BASELINE_HASH', 'Baseline digest does not match stored fields.')
        strings(s['active_conflicts'])
        need(all(cid in o['conflicts'] for cid in s['active_conflicts']), 'ORCH_REFERENCE', 'Active conflict reference is missing.')
        need(isinstance(s['dependency_versions'], dict), 'ORCH_DEPENDENCY', 'Invalid dependency version bindings.')
        for dep, value in s['dependency_versions'].items(): ident(dep); digest(value)
        need(isinstance(s['versions'], list) and isinstance(s['verified'], list), 'ORCH_HISTORY', 'Invalid subtask history.')
        for old in s['versions']:
            keys(old, ('baseline', 'digest', 'task_digest', 'round', 'dependency_versions', 'active_conflicts')); baseline(old['baseline']); digest(old['digest']); digest(old['task_digest']); integer(old['round'], 1)
    for v in o['artifacts'].values():
        keys(v, ('path', 'sha256', 'size', 'assignment_id', 'generation')); digest(v['sha256']); text(v['path']); integer(v['size']); integer(v['generation'], 1)
    for collection, fields in [('candidates', CAND_FIELDS), ('reviews', REVIEW_FIELDS), ('syntheses', SYNTH_FIELDS), ('acceptances', ACCEPT_FIELDS), ('results', RESULT_FIELDS)]:
        for v in o[collection].values():
            keys(v, fields)
            event_kind = {'candidates':'candidate.record', 'reviews':'review.record', 'syntheses':'synthesis.record', 'acceptances':'acceptance.record', 'results':'result.record'}[collection]
            validate_event_data(event_kind, v)
    for v in o['conflicts'].values():
        keys(v, ('conflict_id', 'assignment_id', 'candidate_ids', 'baseline', 'round', 'explanation', 'deliveries', 'progress'))
        if fork_protocol():
            need(type(v['deliveries']) is dict and v['explanation'] in o['artifacts'], 'ORCH_CONFLICT_DELIVERY', 'Missing typed conflict delivery map or explanation.')
            for slot, delivered in v['deliveries'].items():
                conflict_receipt(o, v, slot, delivered, o['artifacts'][v['explanation']]['sha256'])
    need(isinstance(o['events'], list) and isinstance(o['history'], list) and isinstance(o['verifications'], list), 'ORCH_HISTORY', 'Invalid event/history array.')
    seen = set()
    for event in o['events']:
        keys(event, ('event_id', 'actor', 'execution_id', 'generation', 'kind', 'data', 'sha256', 'revision'))
        ident(event['event_id']); native_id(event['actor']); ident(event['execution_id']); integer(event['generation'], 1); integer(event['revision'], 1); digest(event['sha256'])
        need(event['event_id'] not in seen, 'ORCH_DUPLICATE_EVENT', 'Duplicate stored event ID.'); seen.add(event['event_id'])
        validate_event_data(event['kind'], event['data'])
        original = {k: event[k] for k in ('event_id', 'actor', 'execution_id', 'generation', 'kind', 'data')}
        need(hash_json(original) == event['sha256'], 'ORCH_EVENT_HASH', 'Stored event payload digest differs.')
    for old in o['history']:
        keys(old, (set(FIELDS) | ({'controller_origin', 'native_protocol'} if old.get('version') == 2 else set())) - {'history', 'events'}); validate({**old, 'events': [], 'history': []})
    if o['manager_id']:
        need(o['manager_id'] in o['assignments'], 'ORCH_REFERENCE', 'Missing manager assignment.')
    for key, a in o['assignments'].items():
        need(key == a['assignment_id'], 'ORCH_REFERENCE', 'Assignment map identity differs.')
        need(a['subtask_id'] is None or a['subtask_id'] in o['subtasks'], 'ORCH_REFERENCE', 'Missing assignment subtask.')
    for collection in ('candidates', 'reviews', 'syntheses', 'results', 'conflicts'):
        for v in o[collection].values():
            need(v['assignment_id'] in o['assignments'], 'ORCH_REFERENCE', 'Missing producer assignment.')
    for v in o['reviews'].values(): need(v['candidate_id'] in o['candidates'], 'ORCH_REFERENCE', 'Missing reviewed candidate.')
    for v in o['acceptances'].values(): need(v['synthesis_id'] in o['syntheses'], 'ORCH_REFERENCE', 'Missing accepted synthesis.')
    for v in o['results'].values(): need(v['acceptance_id'] is None or v['acceptance_id'] in o['acceptances'], 'ORCH_REFERENCE', 'Missing implementation acceptance.')
    for collection, field in (('candidates','candidate_id'), ('reviews','review_id'), ('conflicts','conflict_id'), ('syntheses','synthesis_id'), ('acceptances','acceptance_id'), ('results','result_id')):
        for record_id, value in o[collection].items():
            need(value[field] == record_id, 'ORCH_REFERENCE', 'Record ID differs from its canonical map key.')
    for artifact in o['artifacts'].values():
        need(artifact['assignment_id'] in o['assignments'], 'ORCH_REFERENCE', 'Artifact producer assignment is missing.')
        need(artifact['path'].startswith('artifacts/orchestration/') and not Path(artifact['path']).is_absolute() and '..' not in Path(artifact['path']).parts, 'ORCH_PATH', 'Unsafe registered artifact path.')
    for collection in ('candidates', 'syntheses', 'results', 'reviews', 'conflicts'):
        for record in o[collection].values():
            artifact_ids = record.get('artifact_ids', []) + ([record['artifact_id']] if 'artifact_id' in record else []) + ([record['findings']] if collection == 'reviews' else []) + ([record['explanation']] if collection == 'conflicts' else [])
            for artifact_id in artifact_ids:
                need(artifact_id in o['artifacts'] and o['artifacts'][artifact_id]['assignment_id'] == record['assignment_id'], 'ORCH_REFERENCE', 'Result artifact is missing or attributed to another producer.')
            if 'candidate_ids' in record:
                need(all(cid in o['candidates'] for cid in record['candidate_ids']), 'ORCH_REFERENCE', 'Synthesis/conflict references a missing candidate.')
            if 'review_ids' in record:
                need(all(rid in o['reviews'] for rid in record['review_ids']), 'ORCH_REFERENCE', 'Synthesis references a missing review.')
    for cid, candidate in o['candidates'].items():
        seen = {cid}; previous = candidate['supersedes']; origin = o['assignments'][candidate['assignment_id']]
        while previous is not None:
            need(previous in o['candidates'] and previous not in seen, 'ORCH_REFERENCE', 'Candidate revision chain is missing or cyclic.')
            seen.add(previous); prior = o['candidates'][previous]; producer_assignment = o['assignments'][prior['assignment_id']]
            need((origin['subtask_id'], origin['slot']) == (producer_assignment['subtask_id'], producer_assignment['slot']), 'ORCH_REFERENCE', 'Candidate revision changed its originating solver slot.')
            previous = prior['supersedes']
    for a in o['assignments'].values():
        if a['acceptance_id'] is not None: need(a['acceptance_id'] in o['acceptances'], 'ORCH_REFERENCE', 'Implementation assignment has a missing acceptance target.')
    for st in o['subtasks'].values():
        for v in st['verified']:
            validate_event_data('subtask.verify', v)
            need(all(aid in o['artifacts'] for aid in v['artifacts']), 'ORCH_REFERENCE', 'Verification references a missing artifact.')
            need(v['result_id'] is None or v['result_id'] in o['results'], 'ORCH_REFERENCE', 'Verification result is missing.')
            need(v['acceptance_id'] is None or v['acceptance_id'] in o['acceptances'], 'ORCH_REFERENCE', 'Verification acceptance is missing.')
    checked = set()
    for sid in o['subtasks']: dependency_cycle(o, sid, set(), checked)


def baseline(v, root=None):
    keys(v, BASE_FIELDS)
    for k in ('objective', 'rationale', 'deliverable', 'stop', 'authority'): text(v[k])
    for k in ('requirements', 'dependencies', 'criteria', 'reads', 'writes', 'protected'): strings(v[k], k in ('requirements', 'criteria'))
    evidence_list(v['inputs'], root)
    need(v['category'] in ('generic', 'complex', 'extra-complex'), 'ORCH_CATEGORY', 'Invalid required category.')
    need(type(v['implementation_required']) is bool, 'ORCH_BOOLEAN', 'implementation_required must be boolean.')
    need(isinstance(v['slots'], list) and v['slots'], 'ORCH_TEAM', 'A frozen logical team is required.')
    ids = set(); solvers = []; reviewers = []; others = []
    for slot in v['slots']:
        keys(slot, ('slot', 'function', 'perspective', 'solver_slot')); ident(slot['slot']); text(slot['perspective'])
        need(slot['slot'] not in ids, 'ORCH_TEAM', 'Duplicate logical slot.'); ids.add(slot['slot'])
        need(slot['function'] in ('worker', 'solver', 'reviewer', 'senior', 'implementer'), 'ORCH_FUNCTION', 'Invalid worker function.')
        (solvers if slot['function'] == 'solver' else reviewers if slot['function'] == 'reviewer' else others).append(slot)
        need((slot['function'] == 'reviewer') == (slot['solver_slot'] is not None), 'ORCH_REVIEW_MAPPING', 'Only reviewers map to a solver slot.')
    functions = [s['function'] for s in v['slots']]
    if v['category'] == 'generic':
        need(functions == ['worker'], 'ORCH_TEAM', 'Generic work has exactly one worker and no other function.')
    else:
        need(len(solvers) >= 2 and len({s['perspective'].casefold() for s in solvers}) == len(solvers), 'ORCH_TEAM', 'Multi-solution work needs distinct solver perspectives.')
        need(functions.count('senior') == 1 and functions.count('worker') == 0 and functions.count('implementer') == int(v['implementation_required']), 'ORCH_TEAM', 'Multi-solution work requires one senior and the authorized implementation owner only when needed.')
        if v['category'] == 'extra-complex':
            need(len(reviewers) == len(solvers) and {s['solver_slot'] for s in reviewers} == {s['slot'] for s in solvers}, 'ORCH_REVIEW_MAPPING', 'Reviewer mapping must be one-to-one.')
        else:
            need(not reviewers, 'ORCH_TEAM', 'Complex work has no per-candidate reviewer stage.')
    if root:
        for raw in v['reads'] + v['writes'] + v['protected']: confined(root, raw)
        for raw in v['writes']:
            parts = Path(raw).parts
            role_control = parts[0].casefold() == 'roles' and (len(parts) == 1 or (len(parts) == 2 and parts[1].casefold() == 'index.md'))
            need(not raw.startswith('Tasks/') and raw not in ('Tasks', '.git') and not raw.startswith('.git/') and not role_control, 'ORCH_WRITE_SCOPE', 'Worker scope cannot include canonical Task state, the Roles root/index, or Git internals (including case aliases).')


def dependency_cycle(o, sid, seen, checked):
    need(sid not in seen, 'ORCH_DEPENDENCY_CYCLE', 'Cyclic subtask dependencies.')
    if sid in checked:
        return
    seen = seen | {sid}
    for dep in o['subtasks'][sid]['baseline']['dependencies']:
        need(dep in o['subtasks'], 'ORCH_DEPENDENCY', 'Missing dependency target.')
        dependency_cycle(o, dep, seen, checked)
    checked.add(sid)


def unresolved(o, *, manager=True):
    fork=o.get('version')==2 and o.get('native_protocol',{}).get('schema_version')==2
    return [a for a in o['assignments'].values() if (manager or a['function'] != 'manager') and
            (a['state'] in ('reserved', 'launch_uncertain', 'active', 'stop_requested') or
             (fork and a['native_id'] is not None and not native.loaded_actor(a)['released']))]


def writer_incarnation(o,actor):
    if not fork_protocol():return
    assigned=[a for a in o['assignments'].values() if a['native_id']==actor]
    if not assigned:return  # The original bootstrap is separately bound by its live controller context.
    need(len(assigned)==1,'ORCH_NATIVE_DISTINCT','Writer maps to multiple assignments.')
    lease=native.loaded_actor(assigned[0]);current=native._current.get()
    need(current is not None and not lease['released'] and lease['actor']==current.actor,
         'ORCH_LOAD_EPOCH','Canonical writer incarnation is not current; explicit native reconnect is required.')


@versioned
def auth(task, payload, *, recovery=False, allow_unassigned=False):
    if task.get('schema_version') != 2: return
    o = task['orchestration']; validate(o)
    if o['version'] == 2:
        current = native._current.get()
        need(current is not None, 'ORCH_CALLER', 'Curator mutation requires a protected live broker context.')
        native.require_current(o['native_protocol'], payload.get('actor'), current.binding())
        writer_incarnation(o,payload.get('actor'))
    for k in ('actor', 'execution_id', 'generation'): need(k in payload, 'ORCH_ACTOR_REQUIRED', 'Schema-2 writes require actor, execution_id and generation.')
    need(payload['execution_id'] == o['execution_id'] and payload['generation'] == o['generation'], 'ORCH_STALE_GENERATION', 'Execution/generation is stale.')
    if o['execution_id'] is None and allow_unassigned:
        integer(payload['generation']); native_id(payload['actor'])
        need(receipt(payload.get('bootstrap_receipt'), subject=payload['actor']) == 'running', 'ORCH_BOOTSTRAP_RECEIPT', 'Unassigned maintenance needs a current running bootstrap receipt.')
        return
    integer(payload['generation'])
    native_id(payload['actor'])
    allowed = {o['writer']}
    if recovery and payload.get('recovery_authorized') is True and not unresolved(o): allowed.add(o['bootstrap'])
    need(payload['actor'] in allowed and payload['actor'] is not None, 'ORCH_WRITER', 'Only the designated current writer can mutate canonical state.')


@versioned
def lifecycle(task, payload, command, target, root=None, folder=None):
    if task.get('schema_version') != 2: return
    if task['orchestration']['version'] == 2:
        current = native._current.get()
        need(current is not None, 'ORCH_CALLER', 'Curator lifecycle requires a live broker context.')
        native.require_current(task['orchestration']['native_protocol'], payload.get('actor'), current.binding())
    if command == 'reopen':
        o = copy.deepcopy(task['orchestration'])
        need(payload.get('actor') == o['bootstrap'] and payload.get('execution_id') == o['execution_id'] and payload.get('generation') == o['generation'] and payload.get('user_authorized') is True, 'ORCH_RECOVERY_OWNER', 'Explicit reopening requires the original bootstrap and current execution binding.')
        reconcile_observations(o, payload.get('reconciliation'), root, task=task, folder=folder)
        need(not unresolved(o), 'ORCH_STOP_REQUIRED', 'Reconcile every prior native owner before reopening.')
        for a in o['assignments'].values(): a['state'] = 'revoked'
        o.update(writer=o['bootstrap'], stage='finished')
        return o
    auth(task, payload)
    o = task['orchestration']
    if target == 'completed':
        need(o['stage'] == 'finished' and o['verifications'] and o['verifications'][-1]['outcome'] == 'delivered', 'ORCH_COMPLETION', 'Current delivered execution and main-Task verification are required.')
        if root is not None:
            evidence_list(o['verifications'][-1]['inspection'], root, True)
            for sid in o['subtasks']:
                verified_current(o, sid, task, root, folder)
    if target in ('paused', 'cancelled', 'close-old-task'):
        need(o['stage'] in ('stopped', 'finished') and not unresolved(o, manager=False), 'ORCH_STOP_REQUIRED', 'Reconcile every worker before a stopped lifecycle claim.')
    if command == 'reopen':
        need(not unresolved(o), 'ORCH_STOP_REQUIRED', 'Reopen requires reconciled prior execution ownership.')
    if payload.get('updates') and {'description', 'definition_of_done'} & payload['updates'].keys():
        need(not unresolved(o, manager=False), 'ORCH_BASELINE_OWNERS', 'Reconcile affected write owners before changing Task criteria.')


def age_guard(task):
    if task.get('schema_version') == 2:
        o = task['orchestration']
        need(not unresolved(o) and o['stage'] in ('unassigned', 'stopped', 'finished'), 'ORCH_AGE_OWNERS', 'Native ownership must be reconciled before age-based matching or closure: ' + task['task_id'])


def evidence_current(o, artifact_id, folder):
    need(artifact_id in o['artifacts'], 'ORCH_ARTIFACT', 'Missing registered artifact.')
    a = o['artifacts'][artifact_id]
    p = confined(folder, a['path'], must_exist=True)
    need(sha(p.read_bytes()) == a['sha256'], 'ORCH_ARTIFACT_CHANGED', 'Referenced immutable artifact bytes changed.')
    return a



# Successful checks are scoped to this traversal or an exact completed read.
_subtask_traversal = ContextVar('orchestration_subtask_traversal', default=None)


def _within_subtask_traversal(function):
    @wraps(function)
    def wrapped(o, sid, task, root, folder, *, dependencies=True):
        scope = (id(o), id(task), root, folder)
        previous = _subtask_traversal.get()
        token = None
        if previous is None or previous[0] != scope:
            checks = _publication_evidence.subtask_checks(
                task, root, folder, exact=o is task.get('orchestration'),
                retained=_edition_retained_source(task) is not None)
            token = _subtask_traversal.set((scope, *checks))
        completed, active = _subtask_traversal.get()[1:]
        key = (sid, bool(dependencies))
        try:
            if key not in completed:
                need(key not in active, 'ORCH_DEPENDENCY_CYCLE',
                     'Cyclic subtask dependencies.')
                active.add(key)
                try:
                    value = function(o, sid, task, root, folder,
                                     dependencies=dependencies)
                finally:
                    active.remove(key)
                # Publish no entry until all original checks have succeeded.
                completed[key] = value
            return completed[key]
        finally:
            if token is not None:
                _subtask_traversal.reset(token)
    return wrapped


@_within_subtask_traversal
def current_subtask(o, sid, task, root, folder, *, dependencies=True):
    need(sid in o['subtasks'], 'ORCH_SUBTASK', 'Missing subtask.')
    s = o['subtasks'][sid]
    need(s['task_digest'] == task_digest(task), 'ORCH_TASK_BASELINE', 'Task objective or criteria changed; revise this subtask baseline.')
    evidence_list(_publication_references(s['baseline']['inputs'], task, o, sid, root, folder), root)
    if dependencies:
        for dep in s['baseline']['dependencies']:
            ds = current_subtask(o, dep, task, root, folder)
            need(ds['verified'], 'ORCH_DEPENDENCY_PENDING', 'Dependency is not currently verified.')
            verified_current(o, dep, task, root, folder)
            if s['dependency_versions']:
                need(s['dependency_versions'].get(dep) == hash_json(ds['verified'][-1]), 'ORCH_DEPENDENCY_CHANGED', 'Dependency delivery changed after this subtask input was bound.')
    return s


def producer(o, aid, function=None):
    need(aid in o['assignments'], 'ORCH_ASSIGNMENT', 'Unknown producer assignment.')
    a = o['assignments'][aid]
    need(a['generation'] == o['generation'] and a['state'] in ('active', 'completed') and a['native_id'] and a['role_reads'], 'ORCH_PRODUCER', 'Producer lacks current native/role-read provenance or ownership.')
    if fork_protocol():role_reads(a,a['role_reads'],current_input=True)
    if a['subtask_id'] is not None:
        st = o['subtasks'][a['subtask_id']]
        matching = [x for x in st['baseline']['slots'] if x['slot'] == a['slot'] and x['function'] == a['function']]
        need(matching and a['baseline'] == st['digest'] and a['round'] == st['round'], 'ORCH_ASSIGNMENT_BASELINE', 'Producer assignment is not bound to the current baseline, function slot and round; explicitly rebind or replace it.')
    if function: need(a['function'] == function, 'ORCH_FUNCTION', 'Wrong producing function.')
    return a


def candidate_current(o, cid, task, root, folder):
    need(cid in o['candidates'], 'ORCH_CANDIDATE', 'Missing candidate.')
    c = o['candidates'][cid]; a = producer(o, c['assignment_id'], 'solver'); s = current_subtask(o, a['subtask_id'], task, root, folder)
    need(c['baseline'] == s['digest'] and c['round'] == s['round'], 'ORCH_STALE_CANDIDATE', 'Candidate baseline/round is stale.')
    newer = [v for v in o['candidates'].values() if v['supersedes'] == cid]
    need(not newer, 'ORCH_STALE_CANDIDATE', 'Candidate has been superseded.')
    evidence_current(o, c['artifact_id'], folder)
    return c


def candidate_set(o, sid, task, root, folder):
    s = current_subtask(o, sid, task, root, folder); found = []
    for slot in [x['slot'] for x in s['baseline']['slots'] if x['function'] == 'solver']:
        values = [c for c in o['candidates'].values() if o['assignments'][c['assignment_id']]['subtask_id'] == sid and o['assignments'][c['assignment_id']]['slot'] == slot and c['baseline'] == s['digest'] and c['round'] == s['round'] and not any(n['supersedes'] == c['candidate_id'] for n in o['candidates'].values())]
        need(len(values) == 1, 'ORCH_REQUIRED_CANDIDATE', 'Every frozen solver slot needs exactly one current candidate.')
        candidate_current(o, values[0]['candidate_id'], task, root, folder); found.append(values[0]['candidate_id'])
    return found


def review_set(o, sid, cids, root=None, folder=None):
    s = o['subtasks'][sid]; selected = []
    if s['baseline']['category'] != 'extra-complex': return selected
    for cid in cids:
        c = o['candidates'][cid]; solver = o['assignments'][c['assignment_id']]['slot']
        valid = [v for v in o['reviews'].values() if v['candidate_id'] == cid and v['baseline'] == s['digest'] and v['round'] == s['round']]
        need(valid and valid[-1]['outcome'] == 'passed', 'ORCH_REVIEW_GATE', 'Every current candidate requires its assigned reviewer pass.')
        reviewer = producer(o, valid[-1]['assignment_id'], 'reviewer')
        if folder is not None: evidence_current(o, valid[-1]['findings'], folder)
        slots = [x for x in s['baseline']['slots'] if x['slot'] == reviewer['slot']]
        need(slots[0]['solver_slot'] == solver, 'ORCH_REVIEW_MAPPING', 'Reviewer is assigned to another solver.')
        selected.append(valid[-1]['review_id'])
    return selected


def synthesis_current(o, synthesis_id, task, root, folder):
    need(synthesis_id in o['syntheses'], 'ORCH_SYNTHESIS', 'Missing synthesis.')
    v = o['syntheses'][synthesis_id]; a = producer(o, v['assignment_id'], 'senior'); s = current_subtask(o, a['subtask_id'], task, root, folder)
    need(v['baseline'] == s['digest'] and v['round'] == s['round'] and set(v['candidate_ids']) == set(candidate_set(o, a['subtask_id'], task, root, folder)), 'ORCH_STALE_SYNTHESIS', 'Synthesis input set or baseline is stale.')
    need(set(v['review_ids']) == set(review_set(o, a['subtask_id'], v['candidate_ids'], root, folder)), 'ORCH_REVIEW_GATE', 'Synthesis review versions are stale.')
    evidence_current(o, v['artifact_id'], folder)
    return v


EVENT_KEYS = {
 'manager.reserve': ('assignment_id', 'role', 'fit', 'runtime', 'settings', 'context', 'source_refs', 'authority', 'bootstrap_receipt'),
 'manager.receipt': ('assignment_id', 'receipt'), 'manager.activate': ('assignment_id', 'role_reads'),
 'manager.reconnect': ('assignment_id', 'receipt'),
 'subtask.define': ('subtask_id', 'baseline'), 'subtask.revise': ('subtask_id', 'baseline', 'reason'),
 'assignment.reserve': ('assignment_id', 'subtask_id', 'slot', 'role', 'fit', 'runtime', 'settings', 'context'),
 'assignment.receipt': ('assignment_id', 'receipt'), 'assignment.reads': ('assignment_id', 'role_reads'),
 'assignment.inputs': ('assignment_id', 'role', 'fit', 'runtime', 'context', 'receipt', 'reason'),
 'assignment.observe': ('assignment_id', 'receipt', 'changes'), 'assignment.uncertain': ('assignment_id', 'reason'),
 'assignment.revoke': ('assignment_id', 'reason'), 'assignment.resume': ('assignment_id', 'runtime', 'reason'),
 'artifact.register': ('artifact_id', 'assignment_id', 'source_path'),
 'candidate.record': tuple(CAND_FIELDS), 'review.record': tuple(REVIEW_FIELDS),
 'conflict.record': ('conflict_id', 'assignment_id', 'candidate_ids', 'baseline', 'round', 'explanation', 'progress'),
 'conflict.deliver': ('conflict_id', 'solver_slot', 'receipt'),
 'synthesis.record': tuple(SYNTH_FIELDS), 'acceptance.record': tuple(ACCEPT_FIELDS),
 'result.record': tuple(RESULT_FIELDS),
 'subtask.verify': ('subtask_id', 'baseline', 'round', 'result_id', 'acceptance_id', 'artifacts', 'criteria', 'inspection'),
 'stop.request': ('reason', 'action'), 'stop.finish': ('reason',), 'execution.resume': ('settings', 'reason'),
 'manager.replace': ('reason', 'user_authorized', 'observations'),
 'execution.finish': ('outcome', 'criteria', 'inspection'), 'block': ('reason', 'next_step'),
}


def validate_event_data(kind, data):
    need(kind in EVENT_KEYS, 'ORCH_EVENT_KIND', 'Unknown typed event kind.')
    extra=()
    if fork_protocol():
        if kind=='assignment.resume':extra=('receipt',)
        elif kind=='manager.reconnect':extra=('release_receipt','role_reads')
    keys(data, (*EVENT_KEYS[kind],*extra))
    for field, value in data.items():
        if field.endswith('_id') or field in ('slot', 'solver_slot', 'artifact_id') or (field == 'findings' and kind == 'review.record'):
            if value is not None: ident(value)
        elif field in ('candidate_ids', 'review_ids', 'artifact_ids', 'artifacts', 'resolved_conflicts'):
            strings(value)
            for item in value: ident(item)
        elif field == 'baseline' and kind not in ('subtask.define', 'subtask.revise'): digest(value)
        elif field == 'round': integer(value, 1)
        elif field == 'role': role(value)
        elif field == 'fit': fit(value)
        elif field == 'runtime': runtime(value)
        elif field == 'settings': settings(value)
        elif field in ('context', 'source_refs', 'inspection', 'changes', 'checks'): evidence_list(value, nonempty=field in ('context', 'source_refs', 'inspection', 'checks'))
        elif field in ('reason', 'next_step', 'authority', 'progress', 'source_path'): text(value)
    if kind in ('subtask.define', 'subtask.revise'): baseline(data['baseline'])
    if kind == 'review.record': need(data['outcome'] in ('passed', 'rejected'), 'ORCH_REVIEW_GATE', 'Invalid review outcome.')
    if kind == 'candidate.record':
        for field in ('findings', 'revalidation'): text(data[field], True)
        if data['supersedes'] is not None: ident(data['supersedes'])
    if kind == 'result.record': strings(data['limitations'])
    if kind in ('subtask.verify', 'execution.finish'):
        need(isinstance(data['criteria'], list), 'ORCH_CRITERIA', 'Criterion evidence must be a list.')
        for item in data['criteria']: keys(item, ('criterion', 'evidence')); text(item['criterion']); text(item['evidence'])


def overlap(a, b):
    return a == b or a.startswith(b.rstrip('/') + '/') or b.startswith(a.rstrip('/') + '/')


def reserve(o, data, task, root, folder, *, manager=False, external_owners=(), rebinding=False):
    aid = data['assignment_id']; ident(aid)
    need((aid in o['assignments']) == rebinding, 'ORCH_DUPLICATE_ASSIGNMENT', 'Only an explicit input handoff can replace an existing assignment record.')
    previous = o['assignments'].get(aid) if rebinding else None
    role(data['role'], root); fit(data['fit'], root); runtime(data['runtime'], root); settings(data['settings'], root); evidence_list(data['context'], root, nonempty=True)
    need(data['settings'] == o['settings'], 'ORCH_SETTINGS', 'Assignment settings differ from the manager identity contract.')
    need(data['runtime']['available_slots'] > 0, 'ORCH_CAPACITY', 'No observed native capacity; retain the logical slot queued.')
    sid = None if manager else data['subtask_id']; function = 'manager'; perspective = 'Project Director'; slot_name = 'manager'; acceptance_id = None
    if not manager:
        need(data['runtime']['depth'] >= 2, 'ORCH_CAPABILITY', 'Nested worker dispatch requires observed depth two support.')
        s = current_subtask(o, sid, task, root, folder); slot_name = data['slot']
        if not s['dependency_versions']:
            s['dependency_versions'] = {dep: hash_json(o['subtasks'][dep]['verified'][-1]) for dep in s['baseline']['dependencies']}
        common_path = str(folder.relative_to(root) / 'artifacts/orchestration' / ('baseline_' + s['digest'] + '.json'))
        need({'path': common_path, 'sha256': s['digest']} in data['context'], 'ORCH_COMMON_PACKET', 'Every assigned worker receives the identical immutable complete baseline packet.')
        slots = [x for x in s['baseline']['slots'] if x['slot'] == slot_name]; need(len(slots) == 1, 'ORCH_SLOT', 'Assignment is not in the frozen required team.')
        function = slots[0]['function']; perspective = slots[0]['perspective']
        need(not any(a is not previous and a['subtask_id'] == sid and a['slot'] == slot_name and a['state'] != 'revoked' for a in o['assignments'].values()), 'ORCH_SLOT_OWNER', 'Revoke reconciled old ownership before replacing a logical slot.')
        if function in ('solver', 'reviewer', 'senior'):
            allowed = str(folder.relative_to(root) / 'artifacts' / 'orchestration' / 'work' / aid)
            need(data['fit']['writes'] and all(p == allowed or p.startswith(allowed + '/') for p in data['fit']['writes']), 'ORCH_CANDIDATE_SCOPE', 'Candidate functions own only their separate artifact workspace.')
        else:
            need(all(any(p == q or p.startswith(q.rstrip('/') + '/') for q in s['baseline']['writes']) for p in data['fit']['writes']), 'ORCH_WRITE_SCOPE', 'Assignment exceeds authorized baseline writes.')
        if function == 'senior': candidate_set(o, sid, task, root, folder); review_set(o, sid, candidate_set(o, sid, task, root, folder), root, folder)
        if function == 'implementer':
            accepts = [v for v in event_records(o, 'acceptance.record', 'acceptance_id', 'acceptances') if o['assignments'][o['syntheses'][v['synthesis_id']]['assignment_id']]['subtask_id'] == sid]
            need(accepts, 'ORCH_ACCEPTANCE', 'Implementation requires manager acceptance first.'); synthesis_current(o, accepts[-1]['synthesis_id'], task, root, folder); acceptance_id = accepts[-1]['acceptance_id']
    for a in [*unresolved(o), *external_owners]:
        if a is previous: continue
        need(not any(overlap(p, q) for p in data['fit']['writes'] for q in a['fit']['writes']), 'ORCH_WRITE_OVERLAP', 'Another unresolved assignment owns overlapping writes.')
    o['assignments'][aid] = dict(assignment_id=aid, subtask_id=sid, slot=slot_name, function=function, perspective=perspective, role=data['role'], fit=data['fit'], runtime=data['runtime'], settings=data['settings'], context=data['context'], state='reserved', native_id=None, native_receipt=None, role_reads=None, observations=[], generation=o['generation'], acceptance_id=acceptance_id, baseline=o['task_digest'] if manager else s['digest'], round=0 if manager else s['round'], input_receipt=None)
    if not manager: require_input_packet(o, o['assignments'][aid], task, root, folder)


def role_reads(a, value, *, current_input=False):
    if fork_protocol():
        facts = typed_receipt(value, 'role_acknowledgement', subject=a['native_id'], assignment_id=a['assignment_id'])
        if current_input and a.get('native_receipt') is not None:
            need(value['actor']==native.loaded_actor(a)['actor'],'ORCH_ROLE_READS','Role acknowledgement belongs to an earlier incarnation.')
        expected = {a['role']['agents_path']: a['role']['agents_sha256'],
                         a['role']['role_path']: a['role']['role_sha256'],
                         _native_origin.get()['charter']['path']: _native_origin.get()['charter']['sha256']}
        if current_input: expected.update({r['path']: r['sha256'] for r in a['context']})
        need(all(facts['reads'].get(path) == value for path, value in expected.items()),
             'ORCH_ROLE_READS', 'Authenticated role/charter/input acknowledgement differs from the exact assigned packet.')
        return
    keys(value, ('agents_sha256', 'role_sha256', 'evidence', *(('charter_sha256',) if _native_version.get() == 2 else ())))
    if _native_version.get() == 2:
        need(value['charter_sha256'] == _native_origin.get()['charter']['sha256'], 'ORCH_CHARTER_READS', 'Selected charter read is required.')
    need(value['agents_sha256'] == a['role']['agents_sha256'] and value['role_sha256'] == a['role']['role_sha256'], 'ORCH_ROLE_READS', 'Worker did not confirm the selected exact role pair.')
    text(value['evidence'])


@versioned
def apply(task, event, root, folder, other_tasks=()):
    keys(event, ('event_id', 'actor', 'execution_id', 'generation', 'kind', 'data'))
    ident(event['event_id']); native_id(event['actor']); integer(event['generation'])
    kind = event['kind']; data = copy.deepcopy(event['data']); validate_event_data(kind, data)
    if task['orchestration']['version'] == 2:
        current = native._current.get()
        need(current is not None, 'ORCH_CALLER', 'Curator event requires a protected live broker context.')
        native.require_current(task['orchestration']['native_protocol'], event['actor'], current.binding())
        if kind not in ('manager.reconnect','manager.replace'):writer_incarnation(task['orchestration'],event['actor'])
    # The owning Task transaction carries the exact semantic decision. This
    # pure state transform does not create a second writer or acquire a lock.
    import sys
    guard = sys.modules.get('ontology_guards')
    if guard is not None:
        guard.checkpoint(targets=False)
    o = copy.deepcopy(task['orchestration']); validate(o); writes = []
    # A completed v1 execution retains its manager identity as history, while
    # the Task owner forbids further writes without explicit reopen. Do not
    # treat that historical manager grant as a live cross-Task write lease.
    # Retain unresolved workers and v2's separate runtime-release requirement.
    external_owners = [a for other in other_tasks
                      if other.get('schema_version') == 2 and other['task_id'] != task['task_id']
                      for a in unresolved(other['orchestration'])
                      if not (other['status'] == 'completed'
                              and other['orchestration']['stage'] == 'finished'
                              and other['orchestration']['version'] == 1
                              and a['function'] == 'manager')]
    need(not any(e['event_id'] == event['event_id'] for e in o['events']), 'ORCH_DUPLICATE_EVENT', 'Event was already accepted; inspect state, do not replay.')
    starting = kind == 'manager.reserve' and o['stage'] in ('unassigned', 'finished')
    recovering = kind == 'manager.replace'
    if o['version'] == 2:
        evidence(o['controller_origin']['charter'], root); evidence(o['controller_origin']['policy'], root)
        need(o['controller_origin']['coordination_root'] == str(root.resolve()), 'ORCH_PROJECT_ROOT', 'Curator coordination root differs.')
    if starting:
        need(event['execution_id'] is not None, 'ORCH_EXECUTION_ID', 'Supply a new stable execution ID for reservation.'); ident(event['execution_id'])
        need(event['generation'] == 1 and event['execution_id'] != o['execution_id'] and not any(h['execution_id'] == event['execution_id'] for h in o['history']), 'ORCH_EXECUTION_ID', 'New execution needs unique identity and generation 1.')
        need(task['status'] == 'open' and not unresolved(o), 'ORCH_LIFECYCLE', 'Start only open work after previous ownership is reconciled.')
        history = o['history']; events = o['events']
        if o['execution_id']:
            history.append({k: v for k, v in o.items() if k not in ('history', 'events')})
        o = empty(o['version'], o.get('controller_origin'), o.get('native_protocol')); o.update(execution_id=event['execution_id'], generation=1, bootstrap=event['actor'], writer=event['actor'], stage='reserved', task_digest=task_digest(task), history=history, events=events)
        need(receipt(data['bootstrap_receipt'], subject=event['actor']) == 'running', 'ORCH_BOOTSTRAP_RECEIPT', 'Bootstrap must be observed running in the native roster.')
        settings(data['settings'], root); evidence_list(data['context'], root, True); evidence_list(data['source_refs'], root, True); text(data['authority'])
        o.update(settings=data['settings'], context=data['context'], source_refs=data['source_refs'], authority=data['authority'])
        reserve(o, data, task, root, folder, manager=True, external_owners=external_owners); o['manager_id'] = data['assignment_id']
    else:
        need(event['execution_id'] == o['execution_id'] and event['generation'] == o['generation'], 'ORCH_STALE_GENERATION', 'Stale execution/generation.')
        if recovering:
            need(event['actor'] == o['bootstrap'] and data['user_authorized'] is True, 'ORCH_RECOVERY_OWNER', 'Recovery requires explicit original-bootstrap authority.')
            reconcile_observations(o, data['observations'], root, task=task, folder=folder)
            need(not unresolved(o), 'ORCH_RECOVERY_OWNER', 'Unconfirmed owners prevent atomic writer replacement.')
        else:
            need(event['actor'] == o['writer'] and event['actor'] is not None, 'ORCH_WRITER', 'Actor is not the sole canonical writer.')
        controls = ('assignment.observe', 'assignment.uncertain', 'assignment.revoke', 'stop.request', 'stop.finish', 'execution.resume', 'manager.replace', 'block', 'manager.receipt', 'manager.activate', 'manager.reconnect', 'manager.reserve', 'assignment.receipt')
        need(o['stage'] == 'active' or kind in controls, 'ORCH_DISPATCH_STOPPED', 'Execution is not active; only controlling reconciliation is permitted.')
        if kind in ('manager.receipt', 'assignment.receipt'):
            aid = data['assignment_id']; need(aid in o['assignments'], 'ORCH_ASSIGNMENT', 'Unknown reservation.'); a = o['assignments'][aid]
            need(a['state'] in ('reserved', 'launch_uncertain') and a['native_id'] is None, 'ORCH_DUPLICATE_RECEIPT', 'The original reservation already has a receipt.')
            parent = o['bootstrap'] if a['function'] == 'manager' else o['writer']
            if fork_protocol():typed_receipt(data['receipt'],'creation',assignment_id=aid)
            nid = receipt(data['receipt'], launch=True, parent=parent)
            need(nid != parent and (o['version'] == 2 or nid.startswith(parent.rstrip('/') + '/')) and not any(x['native_id'] == nid for x in [*o['assignments'].values(), *external_owners]), 'ORCH_NATIVE_DISTINCT', 'Native instance must be a new distinct child of the designated coordinator.')
            a.update(native_id=nid, native_receipt=data['receipt'], state='active')
            if a['function'] == 'manager': o['stage'] = 'receipt_recorded'
        elif kind in ('assignment.reads', 'manager.activate'):
            aid = data['assignment_id']; need(aid in o['assignments'], 'ORCH_ASSIGNMENT', 'Unknown assignment.'); a = o['assignments'][aid]
            need(a['native_id'] and a['state'] == 'active', 'ORCH_RECEIPT_REQUIRED', 'A confirmed native receipt is required first.'); role_reads(a, data['role_reads'], current_input=True); a['role_reads'] = data['role_reads']
            if kind == 'manager.activate':
                need(aid == o['manager_id'] and o['stage'] == 'receipt_recorded', 'ORCH_HANDOFF', 'Invalid manager activation.'); o.update(writer=a['native_id'], stage='active')
        elif kind == 'manager.reconnect':
            need(data['assignment_id'] == o['manager_id'], 'ORCH_MANAGER', 'Reconnect only the designated manager.')
            manager = o['assignments'][o['manager_id']]
            need(o['stage'] == 'active' and manager['native_id'] is not None and o['writer'] == manager['native_id'] and manager['role_reads'], 'ORCH_MANAGER_NOT_LIVE', 'Reconnection requires an activated confirmed manager, not a running bootstrap host.')
            if fork_protocol() and data['receipt'].get('kind')=='resume':
                if data['release_receipt'] is not None:
                    facts=typed_receipt(data['release_receipt'],'runtime_release',subject=manager['native_id'],assignment_id=manager['assignment_id'])
                    need(facts['lease_released'],'ORCH_RESUME','Old manager incarnation is not confirmed released.')
                    manager['observations'].append({'receipt':data['release_receipt'],'changes':[]})
                typed_receipt(data['receipt'],'resume',subject=manager['native_id'],assignment_id=manager['assignment_id'])
                manager['observations'].append({'receipt':data['receipt'],'changes':[]})
                native.loaded_actor(manager);role_reads(manager,data['role_reads'],current_input=True);manager.update(role_reads=data['role_reads'],state='active')
            else:
                if fork_protocol():need(data['release_receipt'] is None and data['role_reads'] is None,'ORCH_RECONNECT','A status reconnect cannot smuggle release or role changes.')
                need(receipt(data['receipt'], subject=manager['native_id']) == 'running', 'ORCH_MANAGER_NOT_LIVE', 'Reconnect requires current native live evidence.')
            writer_incarnation(o,event['actor'])
        elif kind in ('subtask.define', 'subtask.revise'):
            sid = data['subtask_id']; ident(sid); baseline(data['baseline'], root)
            if kind == 'subtask.define': need(sid not in o['subtasks'], 'ORCH_DUPLICATE_SUBTASK', 'Subtask exists.')
            else:
                need(sid in o['subtasks'], 'ORCH_SUBTASK', 'Missing subtask.'); text(data['reason'])
                affected = {sid}
                while True:
                    expanded = affected | {key for key, sub in o['subtasks'].items() if set(sub['baseline']['dependencies']) & affected}
                    if expanded == affected: break
                    affected = expanded
                need(not any(a['subtask_id'] in affected for a in unresolved(o)), 'ORCH_BASELINE_OWNERS', 'Reconcile/revoke affected workers before changing baseline.')
                old = o['subtasks'][sid]
                has_candidates = any(o['assignments'][x['assignment_id']]['subtask_id'] == sid for x in o['candidates'].values())
                resolved = False
                if old['verified']:
                    try:
                        verified_current(o, sid, task, root, folder); resolved = True
                    except OrchestrationError:
                        pass
                if old['active_conflicts'] or (has_candidates and not resolved):
                    need(data['baseline']['category'] == old['baseline']['category'] and data['baseline']['slots'] == old['baseline']['slots'], 'ORCH_RECLASSIFICATION', 'Frozen originating solver/reviewer slots cannot change while their cycle is unresolved.')
            prior = o['subtasks'].get(sid); versions = [] if prior is None else prior['versions'] + [{k: prior[k] for k in ('baseline', 'digest', 'task_digest', 'round', 'dependency_versions', 'active_conflicts')}]
            o['subtasks'][sid] = dict(baseline=data['baseline'], digest=hash_json(data['baseline']), task_digest=task_digest(task), round=1 if prior is None else prior['round'] + 1, versions=versions, verified=[], dependency_versions={}, active_conflicts=[] if prior is None else list(prior['active_conflicts']))
            dependency_cycle(o, sid, set(), set())
            artifact_id = 'baseline_' + o['subtasks'][sid]['digest']
            if artifact_id not in o['artifacts']:
                raw = json.dumps(data['baseline'], sort_keys=True, separators=(',', ':'), ensure_ascii=False).encode()
                rel = 'artifacts/orchestration/' + artifact_id + '.json'
                need(not confined(folder, rel).exists(), 'ORCH_ARTIFACT_COLLISION', 'Baseline version path already exists.')
                o['artifacts'][artifact_id] = dict(path=rel, sha256=sha(raw), size=len(raw), assignment_id=o['manager_id'], generation=o['generation'])
                writes.append({'path': rel, 'content': raw})
        elif kind == 'assignment.reserve': reserve(o, data, task, root, folder, external_owners=external_owners)
        elif kind == 'assignment.inputs':
            aid = data['assignment_id']; need(aid in o['assignments'], 'ORCH_ASSIGNMENT', 'Unknown input-handoff assignment.')
            previous = o['assignments'][aid]
            need(previous['generation'] == o['generation'] and previous['state'] in ('active', 'completed', 'stopped') and previous['function'] != 'manager', 'ORCH_ASSIGNMENT_BASELINE', 'Only an existing non-revoked worker can receive a context rebind.')
            need(all(data['role'][key] == previous['role'][key] for key in ('name', 'agents_path', 'role_path', 'agents_sha256', 'role_sha256')), 'ORCH_ROLE_CHANGED', 'A context rebind cannot silently change the loaded role pair.')
            current_slot = [x for x in o['subtasks'][previous['subtask_id']]['baseline']['slots'] if x['slot'] == previous['slot'] and x['function'] == previous['function']]
            need(current_slot, 'ORCH_ASSIGNMENT_BASELINE', 'Incompatible category/function change requires revocation and a suitable replacement.')
            text(data['reason']); input_receipt(previous, data['receipt'], data['context'])
            # Dependencies and historical candidates still resolve through this
            # record while reservation checks run. Exclude only its own lease.
            reserve(o, {'assignment_id':aid, 'subtask_id':previous['subtask_id'], 'slot':previous['slot'], 'role':data['role'], 'fit':data['fit'], 'runtime':data['runtime'], 'settings':previous['settings'], 'context':data['context']}, task, root, folder, external_owners=external_owners, rebinding=True)
            rebound = o['assignments'][aid]
            for key in ('native_id', 'native_receipt', 'role_reads', 'observations'): rebound[key] = previous[key]
            rebound.update(state='active', input_receipt=data['receipt'])
        elif kind in ('assignment.observe', 'assignment.uncertain', 'assignment.revoke', 'assignment.resume'):
            aid = data['assignment_id']; need(aid in o['assignments'], 'ORCH_ASSIGNMENT', 'Unknown assignment.'); a = o['assignments'][aid]
            need(a['generation'] == o['generation'], 'ORCH_STALE_GENERATION', 'Old generation assignment.')
            need(a['state'] != 'revoked', 'ORCH_REVOKED', 'Revoked ownership cannot be restored by observation or uncertainty; reconcile unexpected native activity as a blocker.')
            if kind == 'assignment.observe':
                if fork_protocol():need(data['receipt']['kind'] in ('status','interrupt','runtime_release'),'ORCH_NATIVE_PROTOCOL','Wrong observation family.')
                observed = receipt(data['receipt'], subject=a['native_id'])
                observed_changes(data['changes'], task, o, a, root, folder)
                need(observed is not None, 'ORCH_NATIVE_UNCONFIRMED', 'Absence from a roster does not prove stopping.')
                need(observed not in ('running', 'idle') or a['state'] not in ('completed', 'stopped', 'failed'), 'ORCH_RESUME_REQUIRED', 'Returning activity requires explicit assignment.resume with current capacity and scope checks.')
                a['observations'].append({'receipt': data['receipt'], 'changes': data['changes']})
                if not (a['state'] == 'stop_requested' and observed in ('running', 'idle')):
                    a['state'] = {'running': 'active', 'completed': 'completed', 'interrupted': 'stopped', 'failed': 'failed', 'idle': 'active'}[observed]
            elif kind == 'assignment.uncertain':
                text(data['reason']); a['state'] = 'launch_uncertain'
            elif kind == 'assignment.revoke':
                text(data['reason']); need(a['state'] in ('stopped', 'completed', 'failed') and a['observations'], 'ORCH_REVOKE_UNCONFIRMED', 'Revoke only an observed stopped/completed assignment.')
                if fork_protocol():
                    need(native.loaded_actor(a)['released'], 'ORCH_REVOKE_UNCONFIRMED', 'Revocation requires confirmed local runtime release; a completed turn retains its lease.')
                a['state'] = 'revoked'
            else:
                text(data['reason']); runtime(data['runtime'], root); need(data['runtime']['available_slots'] > 0 and a['state'] in ('completed', 'stopped') and a['observations'], 'ORCH_RESUME', 'Reconnection requires observed state and capacity.')
                if fork_protocol():
                    need(a['function']!='manager','ORCH_RESUME','A manager incarnation requires the dedicated reconnect event.')
                    typed_receipt(data['receipt'],'resume',subject=a['native_id'],assignment_id=aid)
                    a['observations'].append({'receipt':data['receipt'],'changes':[]});native.loaded_actor(a);a['role_reads']=None
                need(not any(overlap(p, q) for other in [*unresolved(o), *external_owners] if other is not a for p in a['fit']['writes'] for q in other['fit']['writes']), 'ORCH_WRITE_OVERLAP', 'Scope is now owned by another assignment.'); a['state'] = 'active'
        elif kind == 'artifact.register':
            ident(data['artifact_id']); need(data['artifact_id'] not in o['artifacts'], 'ORCH_ARTIFACT_COLLISION', 'Artifact version already exists.'); a = producer(o, data['assignment_id'])
            if a['function'] == 'solver':
                st = o['subtasks'][a['subtask_id']]
                planned_slots = {x['slot'] for x in st['baseline']['slots'] if x['function'] == 'solver'}
                dispatched_slots = {x['slot'] for x in o['assignments'].values() if x['subtask_id'] == a['subtask_id'] and x['function'] == 'solver' and x['native_id'] and x['generation'] == o['generation'] and x['baseline'] == st['digest'] and x['round'] == st['round'] and x['state'] != 'revoked'}
                need(planned_slots <= dispatched_slots, 'ORCH_INDEPENDENT_DISPATCH', 'Dispatch every initial queued solver before importing candidate bytes.')
            source = confined(root, data['source_path'], must_exist=True)
            need(any(data['source_path'] == p or data['source_path'].startswith(p.rstrip('/') + '/') for p in a['fit']['writes']), 'ORCH_ARTIFACT_OWNER', 'Producer does not own the source artifact path.')
            content = source.read_bytes(); suffix = source.suffix if re.fullmatch(r'\.[A-Za-z0-9]{1,10}', source.suffix) else '.bin'
            rel = 'artifacts/orchestration/' + data['artifact_id'] + suffix
            target = confined(folder, rel); need(not target.exists(), 'ORCH_ARTIFACT_COLLISION', 'Immutable version path already exists.')
            o['artifacts'][data['artifact_id']] = dict(path=rel, sha256=sha(content), size=len(content), assignment_id=data['assignment_id'], generation=o['generation'])
            writes.append({'path': rel, 'content': content})
        elif kind == 'candidate.record':
            a = producer(o, data['assignment_id'], 'solver'); s = current_subtask(o, a['subtask_id'], task, root, folder)
            need(data['baseline'] == s['digest'] and data['round'] == s['round'], 'ORCH_STALE_CANDIDATE', 'Candidate must use the current complete baseline and round.')
            ident(data['candidate_id']); need(data['candidate_id'] not in o['candidates'], 'ORCH_DUPLICATE_CANDIDATE', 'Candidate ID exists.')
            art = evidence_current(o, data['artifact_id'], folder); need(art['assignment_id'] == a['assignment_id'], 'ORCH_ARTIFACT_OWNER', 'Candidate producer does not own artifact.')
            same = [v for v in o['candidates'].values() if o['assignments'][v['assignment_id']]['slot'] == a['slot'] and o['assignments'][v['assignment_id']]['subtask_id'] == a['subtask_id']]
            leaves = [v for v in same if not any(n['supersedes'] == v['candidate_id'] for n in same)]
            need((not same and data['supersedes'] is None) or (len(leaves) == 1 and data['supersedes'] == leaves[0]['candidate_id']), 'ORCH_CANDIDATE_CHAIN', 'Revisions must preserve originating solver and prior candidate.')
            if same:
                need(data['findings'] or data['revalidation'], 'ORCH_PROGRESS', 'A revision needs findings response or versioned revalidation.'); text(data['findings'], True); text(data['revalidation'], True)
                old_art = o['artifacts'][leaves[0]['artifact_id']]
                need(art['sha256'] != old_art['sha256'] or data['revalidation'], 'ORCH_PROGRESS', 'Unchanged candidate needs evidence-backed revalidation.')
            for conflict_id in s['active_conflicts']:
                conflict = o['conflicts'][conflict_id]
                required = {o['assignments'][o['candidates'][cid]['assignment_id']]['slot'] for cid in conflict['candidate_ids']}
                need(set(conflict['deliveries']) == required, 'ORCH_CONFLICT_DELIVERY', 'Deliver identical conflict to every originating solver before revisions, including after baseline changes.')
            o['candidates'][data['candidate_id']] = data
        elif kind == 'review.record':
            a = producer(o, data['assignment_id'], 'reviewer'); require_input_packet(o, a, task, root, folder); c = candidate_current(o, data['candidate_id'], task, root, folder); ca = o['assignments'][c['assignment_id']]; s = o['subtasks'][a['subtask_id']]
            slot = next(x for x in s['baseline']['slots'] if x['slot'] == a['slot'])
            need(a['subtask_id'] == ca['subtask_id'] and slot['solver_slot'] == ca['slot'] and a['native_id'] != ca['native_id'], 'ORCH_REVIEW_MAPPING', 'Reviewer does not independently own this solver mapping.')
            need(data['baseline'] == c['baseline'] and data['round'] == c['round'] and data['outcome'] in ('passed', 'rejected'), 'ORCH_REVIEW_GATE', 'Review must attest exact current version and permitted outcome.')
            need(evidence_current(o, data['findings'], folder)['assignment_id'] == a['assignment_id'], 'ORCH_ARTIFACT_OWNER', 'Reviewer must produce its own findings.')
            need(not any(v['candidate_id'] == data['candidate_id'] for v in o['reviews'].values()), 'ORCH_REVIEW_REPLAY', 'A rejection requires a new/revalidated candidate, not a manager override.')
            ident(data['review_id']); need(data['review_id'] not in o['reviews'], 'ORCH_DUPLICATE_REVIEW', 'Review ID exists.'); o['reviews'][data['review_id']] = data
        elif kind in ('synthesis.record', 'conflict.record'):
            a = producer(o, data['assignment_id'], 'senior'); require_input_packet(o, a, task, root, folder); s = current_subtask(o, a['subtask_id'], task, root, folder); expected = candidate_set(o, a['subtask_id'], task, root, folder)
            need(set(data['candidate_ids']) == set(expected) and len(data['candidate_ids']) == len(expected) and data['baseline'] == s['digest'] and data['round'] == s['round'], 'ORCH_SYNTHESIS_INPUTS', 'Use every required exact current candidate.')
            passed = review_set(o, a['subtask_id'], expected, root, folder)
            if kind == 'synthesis.record':
                strings(data['resolved_conflicts'])
                need(set(data['resolved_conflicts']) == set(s['active_conflicts']), 'ORCH_CONFLICT_RESOLUTION', 'Synthesis must explicitly resolve every active shared conflict.')
                need(set(data['review_ids']) == set(passed), 'ORCH_REVIEW_GATE', 'Synthesis must name exact current review passes.'); need(evidence_current(o, data['artifact_id'], folder)['assignment_id'] == a['assignment_id'], 'ORCH_ARTIFACT_OWNER', 'Senior must produce the synthesis artifact.')
                keys(data['dispositions'], ('retained', 'omitted', 'differences', 'assumptions', 'interfaces', 'requirements', 'risks', 'verification', 'unresolved'))
                strings(data['dispositions']['unresolved']); need(not data['dispositions']['unresolved'], 'ORCH_CONTRADICTION', 'Unresolved core commitments cannot be accepted.')
                for k in ('retained', 'assumptions', 'interfaces', 'requirements', 'verification'): strings(data['dispositions'][k], True)
                for k in ('omitted', 'risks'): strings(data['dispositions'][k])
                need(set(data['dispositions']['differences']) == {'complementary', 'terminology', 'scope', 'evidence', 'exclusive'}, 'ORCH_DISPOSITIONS', 'Classify every required difference type.')
                for v in data['dispositions']['differences'].values(): text(v)
                ident(data['synthesis_id']); need(data['synthesis_id'] not in o['syntheses'], 'ORCH_DUPLICATE_SYNTHESIS', 'Synthesis ID exists.'); o['syntheses'][data['synthesis_id']] = data
            else:
                text(data['progress']); art = evidence_current(o, data['explanation'], folder); need(art['assignment_id'] == a['assignment_id'], 'ORCH_ARTIFACT_OWNER', 'Senior must produce conflict explanation.')
                ident(data['conflict_id']); need(data['conflict_id'] not in o['conflicts'], 'ORCH_DUPLICATE_CONFLICT', 'Conflict ID exists.')
                o['conflicts'][data['conflict_id']] = {**data, 'deliveries': {}}; s['active_conflicts'].append(data['conflict_id']); s['round'] += 1
        elif kind == 'conflict.deliver':
            need(data['conflict_id'] in o['conflicts'], 'ORCH_CONFLICT', 'Missing conflict.'); c = o['conflicts'][data['conflict_id']]; sid = o['assignments'][c['assignment_id']]['subtask_id']; slots = {o['assignments'][o['candidates'][cid]['assignment_id']]['slot'] for cid in c['candidate_ids']}
            need(data['solver_slot'] in slots and data['solver_slot'] not in c['deliveries'], 'ORCH_CONFLICT_DELIVERY', 'Invalid or repeated conflict recipient.')
            if fork_protocol():
                conflict_receipt(o, c, data['solver_slot'], data['receipt'], evidence_current(o, c['explanation'], folder)['sha256'], current=True)
            else:
                keys(data['receipt'], ('native_id', 'explanation_sha256', 'evidence')); native_id(data['receipt']['native_id']); text(data['receipt']['evidence'])
                need(any(a['slot'] == data['solver_slot'] and a['subtask_id'] == sid and a['native_id'] == data['receipt']['native_id'] and a['state'] != 'revoked' for a in o['assignments'].values()), 'ORCH_CONFLICT_DELIVERY', 'Delivery recipient is not the originating current solver.')
                need(data['receipt']['explanation_sha256'] == evidence_current(o, c['explanation'], folder)['sha256'], 'ORCH_CONFLICT_DELIVERY', 'All solvers must receive identical conflict bytes.')
            c['deliveries'][data['solver_slot']] = data['receipt']
        elif kind == 'acceptance.record':
            syn = synthesis_current(o, data['synthesis_id'], task, root, folder)
            sid = o['assignments'][syn['assignment_id']]['subtask_id']
            need(not any(a['subtask_id'] == sid and a['function'] == 'implementer' for a in unresolved(o)), 'ORCH_IMPLEMENTATION_OWNER', 'Reconcile the current implementer before replacing acceptance.')
            evidence_list(data['inspection'], root, True); ident(data['acceptance_id']); need(data['acceptance_id'] not in o['acceptances'], 'ORCH_DUPLICATE_ACCEPTANCE', 'Acceptance ID exists.'); o['acceptances'][data['acceptance_id']] = data
            o['subtasks'][sid]['active_conflicts'] = []
        elif kind == 'result.record':
            a = producer(o, data['assignment_id']); require_input_packet(o, a, task, root, folder); need(a['function'] in ('worker', 'implementer'), 'ORCH_FUNCTION', 'Only dedicated execution owner supplies results.'); s = current_subtask(o, a['subtask_id'], task, root, folder)
            need(data['baseline'] == s['digest'] and data['round'] == s['round'], 'ORCH_RESULT_BASELINE', 'Result must bind to current baseline and round.')
            if a['function'] == 'implementer':
                need(data['acceptance_id'] == a['acceptance_id'], 'ORCH_IMPLEMENTATION_TARGET', 'Result must target the exact acceptance bound at implementation assignment.'); syn = acceptance_current(o, data['acceptance_id'], task, root, folder)
                need(o['assignments'][syn['assignment_id']]['subtask_id'] == a['subtask_id'], 'ORCH_IMPLEMENTATION_TARGET', 'Implementation targets another subtask.')
            else: need(data['acceptance_id'] is None, 'ORCH_GENERIC', 'Generic work has no synthesis acceptance.')
            strings(data['artifact_ids'], True)
            for aid in data['artifact_ids']: need(evidence_current(o, aid, folder)['assignment_id'] == a['assignment_id'], 'ORCH_ARTIFACT_OWNER', 'Deliverable owner differs.')
            result_changes(data, task, o, a, root, folder, s['baseline']['implementation_required'])
            evidence_list(data['checks'], root, True); strings(data['limitations'])
            ident(data['result_id']); need(data['result_id'] not in o['results'], 'ORCH_DUPLICATE_RESULT', 'Result ID exists.'); o['results'][data['result_id']] = data
        elif kind == 'subtask.verify':
            s = current_subtask(o, data['subtask_id'], task, root, folder)
            need(data['baseline'] == s['digest'] and data['round'] == s['round'], 'ORCH_VERIFICATION_STALE', 'Verification uses a stale baseline/round.')
            need(not any(a['subtask_id'] == data['subtask_id'] for a in unresolved(o)), 'ORCH_VERIFY_OWNERS', 'Observe every child stopped/completed before final subtask verification.')
            criteria_cover(data['criteria'], s['baseline']['criteria']); evidence_list(data['inspection'], root, True)
            for aid in data['artifacts']: evidence_current(o, aid, folder)
            need(data['artifacts'], 'ORCH_DELIVERY', 'Direct inspected artifacts are required.')
            if s['baseline']['category'] == 'generic' or s['baseline']['implementation_required']:
                need(data['result_id'] in o['results'], 'ORCH_DELIVERY', 'Performed work result is required.')
                rr = o['results'][data['result_id']]; result_current(o, rr, task, root, folder); need(rr['baseline'] == s['digest'] and rr['round'] == s['round'], 'ORCH_RESULT_BASELINE', 'Performed result is stale.'); producer(o, rr['assignment_id']); need(o['assignments'][rr['assignment_id']]['subtask_id'] == data['subtask_id'] and set(rr['artifact_ids']) <= set(data['artifacts']), 'ORCH_DELIVERY', 'Verify the actual assigned deliverables.')
                if rr['acceptance_id']: acceptance_current(o, rr['acceptance_id'], task, root, folder)
            else:
                need(data['acceptance_id'] in o['acceptances'], 'ORCH_ACCEPTANCE', 'Analysis requires accepted current synthesis.'); syn = acceptance_current(o, data['acceptance_id'], task, root, folder)
                need(o['assignments'][syn['assignment_id']]['subtask_id'] == data['subtask_id'] and syn['artifact_id'] in data['artifacts'], 'ORCH_DELIVERY', 'Inspect the accepted analysis artifact.')
            s['verified'].append(data)
        elif kind == 'stop.request':
            text(data['reason']); need(data['action'] in ('pause', 'cancel', 'replace', 'settings', 'failure'), 'ORCH_STOP', 'Unknown controlling stop action.'); o['stage'] = 'stopping'
            for a in unresolved(o, manager=False):
                if a['native_id']: a['state'] = 'stop_requested'
        elif kind == 'stop.finish':
            text(data['reason']); need(not unresolved(o, manager=False), 'ORCH_STOP_UNCONFIRMED', 'Worker ownership is unresolved.'); o['stage'] = 'stopped'
        elif kind == 'execution.resume':
            text(data['reason']); need(o['stage'] == 'stopped' and not unresolved(o, manager=False), 'ORCH_STOP_UNCONFIRMED', 'Reconcile team before resuming or changing settings.'); settings(data['settings'], root)
            need(data['settings'] == o['settings'], 'ORCH_SETTINGS_REPLACEMENT', 'A setting change requires reconciled manager replacement and a new generation.'); o['stage'] = 'active'
        elif kind == 'manager.replace':
            text(data['reason'])
            for a in o['assignments'].values(): a['state'] = 'revoked'
            o.update(generation=o['generation'] + 1, writer=o['bootstrap'], manager_id=None, stage='stopped')
            # A new reservation is required through the explicit replacement reservation event.
        elif kind == 'execution.finish':
            need(data['outcome'] in ('delivered', 'stopped', 'cancelled'), 'ORCH_OUTCOME', 'Invalid finish outcome.'); need(not unresolved(o, manager=False), 'ORCH_STOP_UNCONFIRMED', 'All workers require native reconciliation.'); evidence_list(data['inspection'], root, True)
            if data['outcome'] == 'delivered':
                criteria_cover(data['criteria'], task['definition_of_done']); need(o['subtasks'], 'ORCH_COMPLETION', 'At least one bounded subtask is required.')
                for sid in o['subtasks']:
                    verified_current(o, sid, task, root, folder)
            o['verifications'].append(data); o['stage'] = 'finished' if data['outcome'] == 'delivered' else 'stopped'
        elif kind == 'block':
            text(data['reason']); text(data['next_step']); o['blockers'].append(data['reason']); o['stage'] = 'blocked'
        elif kind == 'manager.reserve':
            need(o['stage'] == 'stopped' and o['manager_id'] is None and event['actor'] == o['bootstrap'], 'ORCH_DUPLICATE_MANAGER', 'An execution already has its designated manager.')
            settings(data['settings'], root); evidence_list(data['context'], root, True); evidence_list(data['source_refs'], root, True); text(data['authority']); o.update(settings=data['settings'], context=data['context'], source_refs=data['source_refs'], authority=data['authority']); reserve(o, data, task, root, folder, manager=True, external_owners=external_owners); o['manager_id'] = data['assignment_id']; o['stage'] = 'reserved'
    o['events'].append({**copy.deepcopy(event), 'execution_id': o['execution_id'], 'generation': event['generation'], 'sha256': hash_json(event), 'revision': task['revision'] + 1})
    validate(o)
    return o, writes



@versioned
def reconcile_observations(o, observations, root, *, task=None, folder=None):
    if fork_protocol():
        current=native._current.get()
        facts=typed_receipt(observations,'reconciliation',subject=current.thread_id if current is not None else None)
        evidence_list(facts['owner_state'],root)
        observations=[{'assignment_id':item['assignment_id'],'receipt':item['observation'],'changes':facts['owner_state']} for item in facts['assignments']]
    need(isinstance(observations, list), 'ORCH_RECOVERY_OWNER', 'Recovery needs exact native observations.')
    observed_ids = set()
    for item in observations:
        keys(item, ('assignment_id', 'receipt', 'changes'))
        aid = item['assignment_id']; need(aid in o['assignments'] and aid not in observed_ids, 'ORCH_RECOVERY_OWNER', 'Invalid recovery observation mapping.'); observed_ids.add(aid)
        a = o['assignments'][aid]; state = receipt(item['receipt'], subject=a['native_id'])
        if task is None:
            evidence_list(item['changes'], root)
        else:
            observed_changes(item['changes'], task, o, a, root, folder)
        need(state in ('completed', 'interrupted', 'failed'), 'ORCH_RECOVERY_OWNER', 'Every native owner must be confirmed stopped, completed or failed.')
        if not fork_protocol() or not any(old['receipt']==item['receipt'] for old in a['observations']):
            a['observations'].append({'receipt': item['receipt'], 'changes': item['changes']})
        if fork_protocol():need(native.loaded_actor(a)['released'],'ORCH_RECOVERY_OWNER','Local actor ownership is not confirmed released.')
        a['state'] = {'completed':'completed', 'interrupted':'stopped', 'failed':'failed'}[state]




def require_input_packet(o, a, task, root, folder):
    sid = a['subtask_id']; st = current_subtask(o, sid, task, root, folder)
    required = [{'path':str(folder.relative_to(root) / 'artifacts/orchestration' / ('baseline_' + st['digest'] + '.json')), 'sha256':st['digest']}]
    artifact_ids = []
    if a['function'] == 'reviewer':
        solver = next(x['solver_slot'] for x in st['baseline']['slots'] if x['slot'] == a['slot'])
        candidates = [c for c in o['candidates'].values() if o['assignments'][c['assignment_id']]['subtask_id'] == sid and o['assignments'][c['assignment_id']]['slot'] == solver and c['baseline'] == st['digest'] and c['round'] == st['round'] and not any(n['supersedes'] == c['candidate_id'] for n in o['candidates'].values())]
        need(len(candidates) == 1, 'ORCH_REVIEW_INPUT', 'Reviewer dispatch requires its own solver current candidate.')
        artifact_ids = [candidate_current(o, candidates[0]['candidate_id'], task, root, folder)['artifact_id']]
    elif a['function'] == 'senior':
        cids = candidate_set(o, sid, task, root, folder)
        artifact_ids = [o['candidates'][cid]['artifact_id'] for cid in cids]
        artifact_ids += [o['reviews'][rid]['findings'] for rid in review_set(o, sid, cids, root, folder)]
    elif a['function'] == 'implementer':
        syn = acceptance_current(o, a['acceptance_id'], task, root, folder)
        artifact_ids = [syn['artifact_id']]
    artifact_ids += [o['conflicts'][cid]['explanation'] for cid in st['active_conflicts']]
    for aid in artifact_ids:
        artifact = evidence_current(o, aid, folder)
        required.append({'path':str(folder.relative_to(root) / artifact['path']), 'sha256':artifact['sha256']})
    need(all(ref in a['context'] for ref in required), 'ORCH_INPUT_PACKET', 'Dispatch/input handoff is missing an exact current candidate, review, conflict or implementation artifact.')



def result_current(o, result, task, root, folder):
    a = o['assignments'][result['assignment_id']]
    st = current_subtask(o, a['subtask_id'], task, root, folder)
    need(result['baseline'] == st['digest'] and result['round'] == st['round'], 'ORCH_RESULT_BASELINE', 'Performed result is stale.')
    producer(o, result['assignment_id'])
    result_changes(result, task, o, a, root, folder, st['baseline']['implementation_required'], retained=True)
    _current_result_references(result['checks'], result, task, o, root, folder, field='checks', nonempty=True)
    for aid in result['artifact_ids']: evidence_current(o, aid, folder)
    if result['acceptance_id']:
        need(result['acceptance_id'] == a['acceptance_id'], 'ORCH_IMPLEMENTATION_TARGET', 'Result target differs from the assigned accepted proposal.')
        acceptance_current(o, result['acceptance_id'], task, root, folder)
    return result


def event_records(o, kind, key, collection):
    return [o[collection][e['data'][key]] for e in o['events'] if e['kind'] == kind and e['execution_id'] == o['execution_id'] and e['generation'] == o['generation'] and e['data'][key] in o[collection]]


def acceptance_current(o, aid, task, root, folder):
    need(aid in o['acceptances'], 'ORCH_ACCEPTANCE', 'Missing acceptance.')
    accepted = o['acceptances'][aid]
    evidence_list(accepted['inspection'], root, True)
    syn = synthesis_current(o, accepted['synthesis_id'], task, root, folder)
    sid = o['assignments'][syn['assignment_id']]['subtask_id']
    current = [a for a in event_records(o, 'acceptance.record', 'acceptance_id', 'acceptances') if o['assignments'][o['syntheses'][a['synthesis_id']]['assignment_id']]['subtask_id'] == sid]
    need(current and current[-1]['acceptance_id'] == aid, 'ORCH_STALE_ACCEPTANCE', 'A newer manager acceptance supersedes this implementation target.')
    return syn


_retained_verifications = ContextVar('orchestration_retained_verifications', default=None)


@contextmanager
def using_retained_verifications(source):
    """Use an owner-selected immutable predecessor within one operation."""
    token = _retained_verifications.set(None if source is None else (source, {}))
    try:
        yield
    finally:
        _retained_verifications.reset(token)


def _edition_retained_source(task):
    context = _retained_verifications.get()
    if context and len(context[0]) == 3 and context[0][0] is task:
        return context[0][2]


def _edition_task_read(root, task, path):
    retained = _edition_retained_source(task)
    source = retained['task'] if retained else {'path': path}
    return source['path'], _edition_read(root, source['path'], limit=_EDITION_TASK_BYTES,
                                          expected=source.get('sha256'), capture=True)


def _cache_retained_edition(function):
    @wraps(function)
    def verify(o, sid, task, root, folder):
        if _edition_retained_source(task) and task['orchestration'] is o:
            cache = _retained_verifications.get()[1]
            key = ('edition-evidence', sid, root, folder)
            if key not in cache:
                cache[key] = function(o, sid, task, root, folder)
            return cache[key]
        return function(o, sid, task, root, folder)
    return verify


def _retained_verification(o, sid, task, root, folder, subtask):
    context = _retained_verifications.get()
    if context is None:
        return None
    source, checked = context
    predecessor, permitted = source[:2]
    prior = predecessor['orchestration']
    if (sid not in permitted
            or task['task_id'] != predecessor['task_id']
            or o['version'] != 1
            or prior['version'] != 1
            or o['generation'] != prior['generation'] + 1
            or o['execution_id'] != prior['execution_id']
            or subtask != prior['subtasks'].get(sid)):
        return None
    for event in o['events'][len(prior['events']):]:
        if event['generation'] != o['generation']:
            continue
        if event['kind'] == 'result.record':
            assignment = o['results'][event['data']['result_id']]['assignment_id']
        elif event['kind'] == 'acceptance.record':
            accepted = o['acceptances'][event['data']['acceptance_id']]
            assignment = o['syntheses'][accepted['synthesis_id']]['assignment_id']
        else:
            continue
        if o['assignments'][assignment]['subtask_id'] == sid:
            return None
    key = (sid, root, folder)
    if key not in checked:
        token = _native_cutover_task.set(task)
        try:
            checked[key] = verified_current(prior, sid, predecessor, root, folder)
        finally:
            _native_cutover_task.reset(token)
    return checked[key]


@_cache_retained_edition
def verified_current(o, sid, task, root, folder):
    st = current_subtask(o, sid, task, root, folder)
    need(st['verified'] and st['verified'][-1]['baseline'] == st['digest'] and st['verified'][-1]['round'] == st['round'], 'ORCH_COMPLETION', 'Subtask verification is stale or absent.')
    verification = st['verified'][-1]
    observed_result = o['results'].get(verification['result_id'])
    context = _retained_verifications.get()
    if (context and len(context[0]) == 3 or
        (observed_result is not None and o['generation'] == 6 and o['version'] == 1
            and task.get('task_id') == _FAMILY_TASK_ID and folder == root / 'Tasks' / _FAMILY_TASK_FOLDER
            and o['execution_id'] == _FAMILY_EXECUTION and o['writer'] == _NATIVE_CUTOVER_OWNER
            and _FINAL_SOURCE_EDGES.get(observed_result['result_id'], {}).get('generation') == 5)):
        # The selected retained owner performs its full original inspection
        # under the exact current successor context. Ordinary fallback remains
        # strict if that historical verification is no longer eligible.
        retained = _retained_verification(o, sid, task, root, folder, st)
        if retained is not None:
            for aid in verification['artifacts']: evidence_current(o, aid, folder)
            return retained
    if observed_result is not None:
        inspection = _publication_references(verification['inspection'], task, o, sid, root, folder,
                                              verification['result_id'])
        _current_result_references(inspection, observed_result, task, o, root, folder,
                                    field='inspection', nonempty=True)
    else:
        evidence_list(verification['inspection'], root, True)
    for aid in verification['artifacts']: evidence_current(o, aid, folder)
    retained = _retained_verification(o, sid, task, root, folder, st)
    if retained is not None:
        return retained
    if verification['result_id'] is not None:
        current = [v for v in event_records(o, 'result.record', 'result_id', 'results') if o['assignments'][v['assignment_id']]['subtask_id'] == sid and v['baseline'] == st['digest'] and v['round'] == st['round']]
        need(current and current[-1]['result_id'] == verification['result_id'], 'ORCH_VERIFICATION_STALE', 'The current delivered result has not been directly verified.')
        result_current(o, current[-1], task, root, folder)
        if current[-1]['acceptance_id']: acceptance_current(o, current[-1]['acceptance_id'], task, root, folder)
    elif verification['acceptance_id']:
        acceptance_current(o, verification['acceptance_id'], task, root, folder)
    return verification


def criteria_cover(items, expected):
    need(isinstance(items, list), 'ORCH_CRITERIA', 'Criterion evidence must be a list.')
    for item in items: keys(item, ('criterion', 'evidence')); text(item['criterion']); text(item['evidence'])
    need(len(items) == len(expected) and {x['criterion'] for x in items} == set(expected), 'ORCH_CRITERIA', 'Evidence must cover every current criterion exactly once.')


def summary(o):
    if o['execution_id'] is None: return '\n## Orchestration\n\nEnabled; no execution or native identity assigned.\n'
    lines = ['\n## Orchestration\n', f"Execution: {o['execution_id']}; generation: {o['generation']}; stage: {o['stage']}.", f"Writer: {o['writer']}; manager assignment: {o['manager_id']}.", f"Subtasks: {len(o['subtasks'])}; artifacts: {len(o['artifacts'])}; accepted solutions: {len(o['acceptances'])}."]
    for aid, a in o['assignments'].items(): lines.append(f"- {aid}: {a['function']}, {a['state']}, native {a['native_id'] or 'unassigned'}.")
    if o['blockers']: lines.append('Blockers: ' + '; '.join(o['blockers']))
    return '\n'.join(lines) + '\n'
