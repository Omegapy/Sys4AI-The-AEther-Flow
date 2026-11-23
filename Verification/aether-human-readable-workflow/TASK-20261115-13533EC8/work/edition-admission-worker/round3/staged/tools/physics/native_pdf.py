"""Pinned, admitted PDF inspection using the qualified shared process supervisor.

Import and retained evidence validation are pure. Only PDFSession.run launches
the fixed isolated child below. A profile does not qualify its own runtime.
"""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import stat
import sys
import time
from types import ModuleType

ROOT = Path(__file__).resolve().parents[2]
SELECTION = {'path': 'control_records/physics/runtime-selection-four-module-r7.json',
             'sha256': 'b0cfa830185c29ed8dc1d610b144b0793acde29faea17a556075d7966e5e4bd3'}
RUNNER = {'path': 'tools/physics/run_confined.py',
          'sha256': 'a236a0eb20df2e9d49c881368883affe1ff63ee3a7df88ea18f50baf99bb95e6'}
RANGE_ADAPTER = 'tools/physics/native_pdf_range.py'
LIMITS = {'total_seconds': 300, 'observed_rss_bytes': 4 << 30,
          'staging_output_bytes': 128 << 20, 'diagnostic_bytes': 65536,
          'observed_processes': 1, 'staging_entries': 4096}
SYSTEM_READS = ['/System/Library', '/usr/lib', '/dev/null', '/dev/random', '/dev/urandom']
OBSERVATIONS = ('status exit_code terminal_reaped descendants_terminal '
                'descendant_inventory_unknown observed_processes remaining_processes killed '
                'peak_sampled_rss_bytes peak_sampled_processes peak_sampled_staging_bytes '
                'stop_reason errors stdout stderr').split()
RUN_KEYS = ('schema_version kind profile qualification request inputs staging cwd argv '
            'environment policy policy_sha256 elapsed_seconds timeout owner_scope limits').split() + OBSERVATIONS


def _require(condition, code):
    if not condition:
        raise ValueError(code)


def _closed(value, keys, code):
    _require(isinstance(value, dict) and set(value) == set(keys.split()), code)


def _sha(path):
    h = hashlib.sha256()
    with Path(path).open('rb') as stream:
        for data in iter(lambda: stream.read(65536), b''):
            h.update(data)
    return h.hexdigest()


ADAPTER = {'path': 'tools/physics/native_pdf.py', 'sha256': _sha(__file__)}


def _ref(path):
    from source_records import local_path
    path = local_path(path, regular=True)
    return {'path': str(path.relative_to(ROOT)), 'sha256': _sha(path)}


def _save(path, value):
    from source_records import local_path
    path = local_path(path)
    data = (json.dumps(value, sort_keys=True, separators=(',', ':'), allow_nan=False) + '\n').encode()
    _require(len(data) <= 250000, 'pdf_record_size')
    path.parent.mkdir(parents=True, exist_ok=True)
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600)
    with os.fdopen(fd, 'wb') as out:
        out.write(data); out.flush(); os.fsync(out.fileno())
    fd = os.open(path.parent, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
    try: os.fsync(fd)
    finally: os.close(fd)
    return _ref(path)


def _inventory(root):
    """Read a bounded exact runtime tree without following directory symlinks."""
    rows = []
    for directory, dirs, files in os.walk(root, followlinks=False):
        dirs.sort()
        for name in sorted(files + [d for d in dirs if (Path(directory) / d).is_symlink()]):
            path = Path(directory) / name
            info = path.lstat()
            _require(len(rows) < 10000, 'pdf_runtime_entry_bound')
            if path.is_symlink():
                raw = os.readlink(path).encode()
                rows.append({'path': str(path), 'kind': 'symlink', 'bytes': len(raw),
                             'sha256': hashlib.sha256(raw).hexdigest()})
            else:
                _require(stat.S_ISREG(info.st_mode) and info.st_nlink == 1, 'pdf_runtime_file_alias')
                rows.append({'path': str(path), 'kind': 'file', 'bytes': info.st_size, 'sha256': _sha(path)})
    return rows


def _version_two(value):
    return (isinstance(value, dict) and type(value.get('schema_version')) is int
            and value['schema_version'] == 2)


def _range_adapter(adapter):
    """Load only captured bytes of the fixed, explicitly selected range owner."""
    from source_records import local_path, reference, _task_bytes

    _require(isinstance(adapter, dict) and set(adapter) == {'path', 'sha256'}
             and adapter['path'] == RANGE_ADAPTER and isinstance(adapter['sha256'], str),
             'pdf_range_adapter_binding')
    reference(SELECTION)
    reference(RUNNER)
    reference(ADAPTER)
    path = local_path(ROOT / RANGE_ADAPTER)
    _require(path.is_file(), 'pdf_range_unavailable')
    raw = _task_bytes(path, 250000)
    _require(hashlib.sha256(raw).hexdigest() == adapter['sha256'], 'pdf_range_adapter_changed')
    identity = hashlib.sha256(os.fsencode(path) + raw).hexdigest()
    name = '_sys4ai_native_pdf_range_' + identity
    loaded = sys.modules.get(name)
    if loaded is not None:
        _require(loaded.__file__ == str(path), 'pdf_range_adapter_origin')
        return loaded
    module = ModuleType(name)
    module.__file__ = str(path)
    sys.modules[name] = module
    try:
        exec(compile(raw, module.__file__, 'exec', dont_inherit=True), module.__dict__)
    except Exception:
        del sys.modules[name]
        raise
    return module


def _range_profile_owner(value):
    _require(_version_two(value) and value.get('kind') == 'native_pdf_profile'
             and value.get('selection') == SELECTION and value.get('runner') == RUNNER
             and value.get('adapter') == ADAPTER, 'pdf_range_profile_binding')
    return _range_adapter(value.get('range_adapter'))


def prepare_profile(path, binding, *, schema_version=1, range_adapter=None):
    """Read-only runtime discovery, then explicit immutable profile publication."""
    _require(type(schema_version) is int and schema_version in (1, 2), 'pdf_profile_version')
    if schema_version == 2:
        return _range_adapter(range_adapter).prepare_profile(path, binding, range_adapter=range_adapter)
    _require(range_adapter is None, 'pdf_profile_version')
    from source_records import admitted_scope, local_path, load_json, reference, task_record
    scope = admitted_scope(binding)
    task = task_record(binding)
    grants = task['orchestration']['assignments'][binding['assignment']]['fit']['writes']
    path = local_path(path)
    rel = str(path.relative_to(ROOT))
    _require(path.is_relative_to(ROOT / 'control_records/physics/native-delivery-profiles') and
             any(rel == p or rel.startswith(p.rstrip('/') + '/') for p in grants), 'pdf_profile_write_grant')
    selected = load_json(reference(SELECTION)); reference(RUNNER)
    interpreter = local_path(ROOT / selected['pdf']['interpreter']) if not (ROOT / selected['pdf']['interpreter']).is_symlink() else ROOT / selected['pdf']['interpreter']
    resolved = interpreter.resolve(strict=True)
    _require(Path(sys.executable).resolve() == resolved and sys.version_info[:2] == (3, 12), 'pdf_selected_python')
    base = Path(sys.base_prefix).resolve(strict=True)
    binary = base / 'Resources/Python.app/Contents/MacOS/Python'
    package = local_path(ROOT / '.venv/lib/python3.12/site-packages/pymupdf')
    _require(binary.is_file() and package.is_dir() and sys.platform == 'darwin', 'pdf_runtime_unavailable')
    roots = [base, package]
    groups = []
    for index, root in enumerate(roots):
        rows = _inventory(root); shards = []
        for offset in range(0, len(rows), 200):
            shards.append(_save(path.parent / (path.stem + '-runtime') / f'{index}-{offset // 200:03}.json', rows[offset:offset + 200]))
        groups.append({'root': str(root), 'shards': shards, 'files': len(rows), 'bytes': sum(r['bytes'] for r in rows)})
    value = {'schema_version': 1, 'kind': 'native_pdf_profile', 'selection': SELECTION,
             'runner': RUNNER, 'adapter': _ref(__file__),
             'sandbox': {'path': '/usr/bin/sandbox-exec', 'sha256': _sha('/usr/bin/sandbox-exec')},
             'host': {'system': os.uname().sysname, 'release': os.uname().release, 'machine': os.uname().machine},
             'python': {'selected': str(interpreter), 'resolved': str(resolved), 'sha256': _sha(resolved),
                        'binary': str(binary), 'binary_sha256': _sha(binary)},
             'package': str(package), 'runtime': groups, 'system_reads': SYSTEM_READS,
             'limits': LIMITS, 'render': {'dpi': 120, 'max_pages': 2048, 'max_page_pixels': 40000000}}
    reference = _save(path, value)
    profile(reference)
    return reference


def profile(ref, *, inventory=True):
    from source_records import load_json, reference
    value = load_json(reference(ref))
    if _version_two(value):
        return _range_profile_owner(value).profile(ref, inventory=inventory)
    _closed(value, 'schema_version kind selection runner adapter sandbox host python package runtime system_reads limits render', 'pdf_profile_shape')
    _require(type(value['schema_version']) is int and value['schema_version'] == 1 and
             value['kind'] == 'native_pdf_profile', 'pdf_profile_version')
    _require(value['selection'] == SELECTION and value['runner'] == RUNNER and
             value['adapter'] == _ref(__file__), 'pdf_profile_source_changed')
    reference(SELECTION); reference(RUNNER)
    _require(value['sandbox'] == {'path': '/usr/bin/sandbox-exec', 'sha256': _sha('/usr/bin/sandbox-exec')}, 'pdf_sandbox_changed')
    _require(value['host'] == {'system': os.uname().sysname, 'release': os.uname().release,
                              'machine': os.uname().machine} and sys.platform == 'darwin', 'pdf_host_changed')
    _require(value['limits'] == LIMITS and value['system_reads'] == SYSTEM_READS and
             value['render'] == {'dpi': 120, 'max_pages': 2048, 'max_page_pixels': 40000000}, 'pdf_profile_bounds')
    p = value['python']; _closed(p, 'selected resolved sha256 binary binary_sha256', 'pdf_python_shape')
    _require(p['selected'] == str(ROOT / '.venv/bin/python') and Path(p['selected']).resolve(strict=True) == Path(p['resolved']) and
             _sha(p['resolved']) == p['sha256'] and _sha(p['binary']) == p['binary_sha256'], 'pdf_interpreter_changed')
    base = Path(p['resolved']).parents[1]
    _require(Path(p['binary']) == base / 'Resources/Python.app/Contents/MacOS/Python', 'pdf_runtime_binary')
    package = ROOT / '.venv/lib/python3.12/site-packages/pymupdf'
    _require(package.resolve() == package and value['package'] == str(package) and
             [r['root'] for r in value['runtime']] == [str(base), str(package)], 'pdf_runtime_roots')
    for group in value['runtime']:
        _closed(group, 'root shards files bytes', 'pdf_inventory_shape')
        _require(0 < len(group['shards']) <= 50, 'pdf_inventory_shards')
        rows = []
        for r in group['shards']:
            batch = load_json(reference(r)); _require(isinstance(batch, list) and 0 < len(batch) <= 200, 'pdf_inventory_batch')
            rows.extend(batch)
        _require(len(rows) == group['files'] and sum(r['bytes'] for r in rows) == group['bytes'], 'pdf_inventory_totals')
        if inventory:
            _require(rows == _inventory(Path(group['root'])), 'pdf_runtime_changed')
    return value


def context(p, request, inputs, stage, cwd):
    """Exact fixed child route; requests are data, never evaluated source."""
    if _version_two(p):
        return _range_profile_owner(p).context(p, request, inputs, stage, cwd)
    from source_records import reference, local_path
    _closed(request, 'operation pdf protected_read protected_write', 'pdf_request_shape')
    _require(request['operation'] in ('inspect', 'boundary', 'sleep'), 'pdf_operation')
    _require(all(isinstance(request[k], str) for k in request), 'pdf_request_types')
    files = [reference(r) for r in inputs]
    _require(len(files) <= 200 and len(files) == len(set(files)) and not any(f.is_relative_to(stage) for f in files), 'pdf_input_scope')
    if request['operation'] == 'inspect':
        _require(local_path(request['pdf'], regular=True) in files and not request['protected_read'] and not request['protected_write'], 'pdf_request_input')
    elif request['operation'] == 'boundary':
        _require(not request['pdf'] and local_path(request['protected_read'], regular=True) not in files and
                 local_path(request['protected_write'], regular=True) not in files, 'pdf_boundary_input')
    else:
        _require(not any(request[k] for k in ('pdf', 'protected_read', 'protected_write')), 'pdf_sleep_input')
    binary = Path(p['python']['binary']); script = ROOT / p['adapter']['path']
    roots = [Path(g['root']) for g in p['runtime']]
    policy = '(version 1)(deny default)(deny file-link file-clone)(allow sysctl-read)'
    parents = {parent for path in [*roots, *files, stage, cwd, binary, script] for parent in path.parents}
    for path in sorted(parents): policy += '(allow file-read-metadata (literal ' + json.dumps(str(path)) + '))'
    policy += '(allow process-exec (require-all (literal ' + json.dumps(str(binary)) + ') (process-path "/usr/bin/sandbox-exec")))'
    for path in roots + [Path(r) for r in SYSTEM_READS if Path(r).is_dir()]:
        policy += '(allow file-read* (subpath ' + json.dumps(str(path)) + '))'
    # The framework's site-packages link resolves outside the pinned stdlib tree.
    site = roots[0] / 'lib/python3.12/site-packages'
    policy += '(deny file-read* (subpath ' + json.dumps(str(site.resolve())) + '))'
    # Python FileFinder must enumerate the explicit package parent. This literal
    # directory grant does not permit reads of unselected sibling contents.
    for path in [Path('/'), cwd, script, Path(p['package']).parent, *files,
                 *[Path(r) for r in SYSTEM_READS if not Path(r).is_dir()]]:
        policy += '(allow file-read* (literal ' + json.dumps(str(path)) + '))'
    policy += '(allow file-read* file-write* (subpath ' + json.dumps(str(stage)) + '))'
    policy += '(allow file-write-data (literal "/dev/null"))'
    empty = stage / 'empty'
    env = {'PATH': '/usr/bin:/bin', 'HOME': str(empty), 'TMPDIR': str(empty), 'LANG': 'en_US.UTF-8', 'PYTHONDONTWRITEBYTECODE': '1'}
    arguments = ['-I', '-S', '-B', str(script), '_child', json.dumps(request, sort_keys=True, separators=(',', ':')),
                 str(Path(p['package']).parent), str(stage), json.dumps(p['render'], sort_keys=True)]
    return ['/usr/bin/sandbox-exec', '-p', policy, str(binary), *arguments], env, policy


def observation(row, profile_ref, *, scope=None):
    from source_records import local_path
    if _version_two(row):
        p = profile(profile_ref)
        return _range_profile_owner(p).observation(row, profile_ref, scope=scope)
    _closed(row, ' '.join(RUN_KEYS), 'pdf_run_shape')
    p = profile(profile_ref)
    _require(type(row['schema_version']) is int and row['schema_version'] == 1 and
             p['schema_version'] == 1 and row['kind'] == 'native_pdf_run'
             and row['profile'] == profile_ref and row['limits'] == LIMITS, 'pdf_run_identity')
    stage = local_path(ROOT / row['staging']); cwd = local_path(ROOT / row['cwd'])
    _require(scope is None or stage.is_relative_to(scope) and stage != scope and cwd.is_relative_to(scope), 'pdf_run_owner_scope')
    _require(scope is None or row['owner_scope'] == str(scope.relative_to(ROOT)), 'pdf_run_owner_identity')
    command, env, policy = context(p, row['request'], row['inputs'], stage, cwd)
    _require(row['argv'] == command[3:] and row['environment'] == env and row['policy'] == policy and
             row['policy_sha256'] == hashlib.sha256(policy.encode()).hexdigest(), 'pdf_run_context_changed')
    _require(type(row['timeout']) in (int, float) and 0 < row['timeout'] <= LIMITS['total_seconds'], 'pdf_run_timeout')
    for key in ('elapsed_seconds', 'peak_sampled_rss_bytes', 'peak_sampled_processes', 'peak_sampled_staging_bytes'):
        _require(type(row[key]) in (int, float) and 0 <= row[key] < float('inf'), 'pdf_run_measurement')
    if row['status'] == 'passed':
        _require(row['elapsed_seconds'] <= row['timeout'] and row['peak_sampled_rss_bytes'] <= LIMITS['observed_rss_bytes'] and
                 row['peak_sampled_processes'] <= LIMITS['observed_processes'] and
                 row['peak_sampled_staging_bytes'] <= LIMITS['staging_output_bytes'] and row['exit_code'] == 0 and
                 row['terminal_reaped'] is True and row['descendants_terminal'] is True and
                 row['descendant_inventory_unknown'] is False and not row['errors'] and not row['remaining_processes'], 'pdf_run_not_successful')
    return p


def qualification(ref, profile_ref, *, consumer=None):
    from source_records import load_json, reference, retained_scope, task_record
    from records_v2 import owner
    q = load_json(reference(ref))
    if _version_two(q):
        p = profile(profile_ref)
        return _range_profile_owner(p).qualification(ref, profile_ref, consumer=consumer)
    _closed(q, 'schema_version kind profile owner checks status', 'pdf_qualification_shape')
    _require(type(q['schema_version']) is int and q['schema_version'] == 1 and q['kind'] == 'native_pdf_qualification' and
             q['profile'] == profile_ref and q['status'] == 'passed' and set(q['checks']) == {'boundary', 'timeout', 'cancel', 'inspect'}, 'pdf_qualification_identity')
    a = owner(q['owner'], writer_paths=[ref['path'], profile_ref['path']]); scope = retained_scope(q['owner']['binding'], q['owner']['admission'])
    _require(reference(ref).is_relative_to(scope) and 'control_records/physics/native-delivery-profiles' in a['fit']['writes'], 'pdf_qualification_owner')
    for name, r in q['checks'].items():
        path = reference(r); _require(path.is_relative_to(scope), 'pdf_qualification_leaf_owner')
        row = load_json(path); observation(row, profile_ref, scope=scope)
        _require(row['qualification'] is None and row['terminal_reaped'] is True and row['descendants_terminal'] is True and
                 row['descendant_inventory_unknown'] is False and not row['errors'], 'pdf_qualification_terminal')
        if name == 'boundary':
            _require(row['request']['operation'] == 'boundary' and row['status'] == 'passed' and row['exit_code'] == 0 and
                     json.loads(row['stdout']) == {'read': True, 'write': True, 'network': True, 'hardlink': True, 'allowed': True}, 'pdf_boundary_evidence')
        elif name in ('timeout', 'cancel'):
            _require(row['request']['operation'] == 'sleep' and row['status'] == ('cancelled' if name == 'cancel' else 'timeout') and
                     row['exit_code'] != 0 and row['killed'], 'pdf_stop_evidence')
        else:
            _require(row['request']['operation'] == 'inspect' and row['status'] == 'passed' and row['exit_code'] == 0, 'pdf_inspect_evidence')
            inspect_result(ROOT / row['staging'], row)
    if consumer is not None:
        task = task_record(consumer)
        writes = task['orchestration']['assignments'][consumer['assignment']]['fit']['writes']
        protected = [ref, profile_ref, q['owner']['admission'], *q['checks'].values()]
        _require(not any(any(r['path'] == w or r['path'].startswith(w.rstrip('/') + '/') for w in writes) for r in protected), 'pdf_consumer_qualification_overlap')
    return q


class PDFSession:
    def __init__(self, profile_ref, *, binding, qualification_ref=None):
        from source_records import admitted_scope, load_json, task_record
        self.binding = dict(binding); self.scope = admitted_scope(binding)
        self.profile_ref = profile_ref; self.profile = profile(profile_ref); self.qualification_ref = qualification_ref
        if qualification_ref is None:
            t = task_record(binding)
            _require('control_records/physics/native-delivery-profiles' in t['orchestration']['assignments'][binding['assignment']]['fit']['writes'], 'pdf_qualification_authority')
        else: qualification(qualification_ref, profile_ref, consumer=binding)

    def run(self, request, *, inputs, staging, cancel=None, timeout=None):
        from source_records import admitted_scope, reference, local_path, load_json, task_record
        from run_confined import _supervise_native, scratch_usage
        _require(admitted_scope(self.binding) == self.scope and profile(self.profile_ref) == self.profile, 'pdf_session_changed')
        if _version_two(self.profile):
            return _range_profile_owner(self.profile).run(
                self, request, inputs=inputs, staging=staging, cancel=cancel, timeout=timeout)
        task = task_record(self.binding)
        reads = task['orchestration']['assignments'][self.binding['assignment']]['fit']['reads']
        files = [reference(r, reads) for r in inputs]
        _require(self.qualification_ref is None or request['operation'] == 'inspect', 'pdf_production_operation')
        stage = local_path(staging); _require(stage.is_dir() and stage.is_relative_to(self.scope) and stage != self.scope, 'pdf_staging_scope')
        scratch_usage(stage, entry_limit=LIMITS['staging_entries'])
        initial = [_sha(p) for p in files]
        empty = stage / 'empty'; empty.mkdir(exist_ok=True); _require(not any(empty.iterdir()), 'pdf_empty_config')
        command, env, policy = context(self.profile, request, inputs, stage, stage)
        timeout = LIMITS['total_seconds'] if timeout is None else timeout
        _require(type(timeout) in (int, float) and 0 < timeout <= LIMITS['total_seconds'], 'pdf_timeout')
        metrics, launched = _supervise_native(command, env, cwd=stage, staging=stage, limits=LIMITS, timeout=timeout, cancel=cancel)
        _require(initial == [_sha(local_path(p, regular=True)) for p in files], 'pdf_input_changed_during_run')
        if metrics['terminal_reaped'] and metrics['descendants_terminal']:
            scratch_usage(stage, entry_limit=LIMITS['staging_entries'])
            for path in stage.rglob('*'):
                if path.is_file():
                    descriptor = os.open(local_path(path, regular=True), os.O_RDONLY | os.O_NOFOLLOW)
                    try: os.fsync(descriptor)
                    finally: os.close(descriptor)
        return {'schema_version': 1, 'kind': 'native_pdf_run', 'profile': self.profile_ref, 'qualification': self.qualification_ref,
                'request': request, 'inputs': inputs, 'staging': str(stage.relative_to(ROOT)), 'cwd': str(stage.relative_to(ROOT)),
                'argv': command[3:], 'environment': env, 'policy': policy, 'policy_sha256': hashlib.sha256(policy.encode()).hexdigest(),
                'elapsed_seconds': time.monotonic() - launched, 'timeout': timeout, 'owner_scope': str(self.scope.relative_to(ROOT)),
                'limits': LIMITS, **metrics}


def inspect_result(stage, run):
    from source_records import local_path, load_json
    if _version_two(run):
        p = profile(run['profile'])
        return _range_profile_owner(p).inspect_result(stage, run)
    result = load_json(local_path(stage / 'inspection.json', regular=True))
    _closed(result, 'schema_version pdf_sha256 pdf_bytes page_count pages text metadata pymupdf_version', 'pdf_inspection_shape')
    _require(type(result['schema_version']) is int and result['schema_version'] == 1 and
             result['pdf_sha256'] == _sha(run['request']['pdf']) and result['pdf_bytes'] == Path(run['request']['pdf']).stat().st_size and
             type(result['page_count']) is int and 1 <= result['page_count'] <= 2048 and
             len(result['pages']) == result['page_count'], 'pdf_inspection_identity')
    _require(result['pymupdf_version'] == '1.28.2', 'pdf_module_version')
    for number, row in enumerate(result['pages'], 1):
        _closed(row, 'page file sha256 bytes width height', 'pdf_page_shape')
        _require(all(type(row[k]) is int and row[k] > 0 for k in ('page', 'bytes', 'width', 'height')) and
                 row['page'] == number and row['file'] == f'page-{number:04}.png', 'pdf_page_order')
        path = local_path(stage / row['file'], regular=True)
        _require(_sha(path) == row['sha256'] and path.stat().st_size == row['bytes'] and path.read_bytes()[:8] == b'\x89PNG\r\n\x1a\n', 'pdf_page_changed')
    text = result['text']; _closed(text, 'file sha256 bytes', 'pdf_text_shape')
    _require(text['file'] == 'text.txt', 'pdf_text_path')
    p = local_path(stage / 'text.txt', regular=True)
    _require(_sha(p) == text['sha256'] and p.stat().st_size == text['bytes'], 'pdf_text_changed')
    return result


def _child(request, module_parent, destination, render):
    """Fixed trusted child. No source evaluation, subprocesses or package setup."""
    stage = Path(destination)
    if request['operation'] == 'sleep':
        time.sleep(30); return
    if request['operation'] == 'boundary':
        import errno
        import socket
        result = {}
        for name, path, mode in [('read', request['protected_read'], 'r'), ('write', request['protected_write'], 'w')]:
            try:
                with open(path, mode) as f: f.read() if mode == 'r' else f.write('UNEXPECTED')
                result[name] = False
            except OSError as e: result[name] = e.errno in (errno.EACCES, errno.EPERM)
        sock = socket.socket()
        try: sock.connect(('127.0.0.1', 9)); result['network'] = False
        except OSError as e: result['network'] = e.errno in (errno.EACCES, errno.EPERM)
        finally: sock.close()
        allowed = stage / 'allowed.txt'; allowed.write_text('allowed')
        result['allowed'] = allowed.read_text() == 'allowed'
        try: os.link(allowed, stage / 'alias.txt'); result['hardlink'] = False
        except OSError as e: result['hardlink'] = e.errno in (errno.EACCES, errno.EPERM)
        print(json.dumps(result, sort_keys=True)); sys.exit(0 if all(result.values()) else 2)
    _require(request['operation'] == 'inspect', 'pdf_child_operation')
    sys.path.insert(0, module_parent)
    import pymupdf
    pdf = Path(request['pdf']); _require(pdf.read_bytes()[:5] == b'%PDF-', 'pdf_signature')
    doc = pymupdf.open(pdf)
    _require(not doc.is_encrypted and 1 <= doc.page_count <= render['max_pages'], 'pdf_page_limit')
    pages = []; texts = []
    for index, page in enumerate(doc):
        scale = render['dpi'] / 72
        _require(page.rect.width * page.rect.height * scale * scale <= render['max_page_pixels'], 'pdf_page_pixel_limit')
        text = page.get_text(); _require('\ufffd' not in text, 'pdf_replacement_glyph'); texts.append(text)
        image = page.get_pixmap(dpi=render['dpi'], alpha=False)
        path = stage / f'page-{index + 1:04}.png'; image.save(path)
        pages.append({'page': index + 1, 'file': path.name, 'sha256': _sha(path), 'bytes': path.stat().st_size,
                      'width': image.width, 'height': image.height})
    textpath = stage / 'text.txt'; textpath.write_text('\n\f\n'.join(texts))
    _require(textpath.stat().st_size > 0, 'pdf_searchable_text')
    result = {'schema_version': 1, 'pdf_sha256': _sha(pdf), 'pdf_bytes': pdf.stat().st_size, 'page_count': doc.page_count,
              'pages': pages, 'text': {'file': 'text.txt', 'sha256': _sha(textpath), 'bytes': textpath.stat().st_size},
              'metadata': doc.metadata, 'pymupdf_version': pymupdf.VersionBind}
    data = (json.dumps(result, sort_keys=True, separators=(',', ':')) + '\n').encode()
    _require(len(data) <= 250000, 'pdf_inspection_size')
    (stage / 'inspection.json').write_bytes(data)


if __name__ == '__main__':
    _require(len(sys.argv) == 6 and sys.argv[1] == '_child', 'pdf_child_entry')
    _child(json.loads(sys.argv[2]), sys.argv[3], sys.argv[4], json.loads(sys.argv[5]))
