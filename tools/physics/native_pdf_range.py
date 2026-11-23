"""Version 2 PDF range owner. The existing PDF facade selects its exact bytes."""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import re
import stat
import struct
import sys
import time

RENDER = {'dpi': 120, 'max_pages': 2048, 'max_page_pixels': 40_000_000, 'max_range_pages': 32}
VERSION = '1.28.2'
PROFILE_KEYS = ('schema_version kind selection runner adapter range_adapter sandbox host '
                'python package runtime system_reads limits render')
RESULT_KEYS = ('schema_version kind pdf pdf_sha256 pdf_bytes page_count first_page returned '
               'pages metadata pymupdf_version')
RUN_FIELDS = 'pdf_input_bytes final_usage result_status cleanup_seconds'
PNG = b'\x89PNG\r\n\x1a\n'


def _require(condition, code):
    if not condition:
        raise ValueError(code)


def _closed(value, keys, code):
    _require(isinstance(value, dict) and set(value) == set(keys.split()), code)


def _identity(info):
    return (info.st_dev, info.st_ino, info.st_size, info.st_nlink, info.st_mode,
            info.st_mtime_ns, info.st_ctime_ns)


def _asset(path, *, maximum, deadline, expected=None):
    """Stream one confined regular asset, comparing the opened and named inode."""
    h = hashlib.sha256()
    size = 0
    flags = os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK
    with os.fdopen(os.open(path, flags), 'rb') as stream:
        before = os.fstat(stream.fileno())
        _require(stat.S_ISREG(before.st_mode) and before.st_nlink == 1
                 and before.st_size <= maximum, 'pdf_range_asset_budget_or_type')
        header = b''
        while chunk := stream.read(65536):
            if size == 0:
                header = chunk[:24]
            size += len(chunk)
            _require(size <= maximum and time.monotonic() < deadline, 'pdf_range_asset_budget_or_time')
            h.update(chunk)
        digest = h.hexdigest()
        _require(_identity(before) == _identity(os.fstat(stream.fileno())) == _identity(path.lstat())
                 and size == before.st_size, 'pdf_range_asset_changed')
    _require(expected is None or digest == expected, 'pdf_range_asset_digest')
    return digest, size, header


def _environment():
    import native_pdf as base
    from source_records import reference, load_json, local_path

    selection = load_json(reference(base.SELECTION))
    selected = base.ROOT / selection['pdf']['interpreter']
    resolved = selected.resolve(strict=True)
    framework = resolved.parents[1]
    binary = framework / 'Resources/Python.app/Contents/MacOS/Python'
    package = local_path(base.ROOT / '.venv/lib/python3.12/site-packages/pymupdf')
    _require(selected == base.ROOT / '.venv/bin/python'
             and resolved == Path(sys.executable).resolve(strict=True)
             and binary.is_file() and package.is_dir() and package.resolve() == package
             and sys.version_info[:2] == (3, 12) and sys.platform == 'darwin', 'pdf_selected_python')
    host = os.uname()
    static = {'schema_version': 2, 'kind': 'native_pdf_profile',
              'selection': base.SELECTION, 'runner': base.RUNNER, 'adapter': base.ADAPTER,
              'range_adapter': base._ref(__file__),
              'sandbox': {'path': '/usr/bin/sandbox-exec', 'sha256': base._sha('/usr/bin/sandbox-exec')},
              'host': {'system': host.sysname, 'release': host.release, 'machine': host.machine},
              'python': {'selected': str(selected), 'resolved': str(resolved), 'sha256': base._sha(resolved),
                         'binary': str(binary), 'binary_sha256': base._sha(binary)},
              'package': str(package), 'system_reads': base.SYSTEM_READS,
              'limits': base.LIMITS, 'render': RENDER}
    return static, (framework, package)


def prepare_profile(path, binding, *, range_adapter):
    import native_pdf as base
    from source_records import admitted_scope, local_path, task_record

    admitted_scope(binding)
    assignment = task_record(binding)['orchestration']['assignments'][binding['assignment']]
    path = local_path(path)
    rel = path.relative_to(base.ROOT).as_posix()
    _require(path.is_relative_to(base.ROOT / 'control_records/physics/native-delivery-profiles')
             and any(rel.startswith(w.rstrip('/') + '/') for w in assignment['fit']['writes']),
             'pdf_profile_write_grant')
    value, roots = _environment()
    _require(value['range_adapter'] == range_adapter, 'pdf_range_adapter_binding')
    groups = []
    for i, root in enumerate(roots):
        rows = base._inventory(root)
        shards = [base._save(path.parent / (path.stem + '-runtime') / f'{i}-{offset // 200:03}.json',
                             rows[offset:offset + 200]) for offset in range(0, len(rows), 200)]
        groups.append({'root': str(root), 'shards': shards, 'files': len(rows),
                       'bytes': sum(row['bytes'] for row in rows)})
    _require(admitted_scope(binding).is_dir(), 'pdf_range_profile_owner_scope')
    saved = base._save(path, {**value, 'runtime': groups})
    profile(saved)
    return saved


def profile(ref, *, inventory=True):
    import native_pdf as base
    from source_records import load_json, reference

    value = load_json(reference(ref))
    _closed(value, PROFILE_KEYS, 'pdf_range_profile_shape')
    static, roots = _environment()
    _require({k: v for k, v in value.items() if k != 'runtime'} == static
             and type(value['schema_version']) is int
             and all(type(n) is int for n in (*value['limits'].values(), *value['render'].values())),
             'pdf_range_profile_changed')
    _require(isinstance(value['runtime'], list) and len(value['runtime']) == len(roots),
             'pdf_runtime_roots')
    for expected, group in zip(roots, value['runtime']):
        _closed(group, 'root shards files bytes', 'pdf_inventory_shape')
        _require(group['root'] == str(expected) and isinstance(group['shards'], list)
                 and 0 < len(group['shards']) <= 50, 'pdf_inventory_shards')
        rows = []
        for shard in group['shards']:
            batch = load_json(reference(shard))
            _require(isinstance(batch, list) and 0 < len(batch) <= 200, 'pdf_inventory_batch')
            rows.extend(batch)
        _require(type(group['files']) is int and type(group['bytes']) is int and len(rows) == group['files']
                 and sum(r['bytes'] for r in rows) == group['bytes'], 'pdf_inventory_totals')
        if inventory:
            _require(rows == base._inventory(expected), 'pdf_runtime_changed')
    return value


def _range(request, render):
    _closed(request, 'operation pdf pdf_sha256 first_page page_count', 'pdf_range_request_shape')
    first, count = request['first_page'], request['page_count']
    _require(request['operation'] == 'inspect-range' and isinstance(request['pdf'], str)
             and isinstance(request['pdf_sha256'], str)
             and re.fullmatch('[0-9a-f]{64}', request['pdf_sha256'])
             and type(first) is int and type(count) is int and first >= 1
             and 1 <= count <= render['max_range_pages']
             and first + count - 1 <= render['max_pages'], 'pdf_range_request_bounds')
    return first, count


def _pdf_input(p, request, inputs, stage):
    from source_records import local_path, safe_relative

    _range(request, p['render'])
    _require(isinstance(inputs, list) and len(inputs) == 1, 'pdf_range_input_count')
    _closed(inputs[0], 'path sha256', 'pdf_range_input_shape')
    _require(inputs[0]['sha256'] == request['pdf_sha256'], 'pdf_range_input_digest')
    import native_pdf as base
    file = local_path(base.ROOT / safe_relative(inputs[0]['path']), regular=True)
    _require(str(file) == request['pdf'] and not file.is_relative_to(stage), 'pdf_range_input_scope')
    return file


def context(p, request, inputs, stage, cwd):
    import native_pdf as base

    legacy = {**p, 'schema_version': 1}
    operation = request.get('operation') if isinstance(request, dict) else None
    if operation in ('boundary', 'sleep'):
        _require(inputs == [], 'pdf_range_qualification_input')
        return base.context(legacy, request, inputs, stage, cwd)
    file = _pdf_input(p, request, inputs, stage)
    legacy['adapter'] = p['range_adapter']
    # The v1 facade supplies the same process and runtime policy. A bounded
    # asset reader in this owner authenticates the PDF before it is granted.
    command, environment, policy = base.context(
        legacy, {'operation': 'sleep', 'pdf': '', 'protected_read': '', 'protected_write': ''},
        [], stage, cwd)
    for parent in reversed(file.parents):
        policy += '(allow file-read-metadata (literal ' + json.dumps(str(parent)) + '))'
    policy += '(allow file-read* (literal ' + json.dumps(str(file)) + '))'
    command[2] = policy
    command[-4] = json.dumps(request, sort_keys=True, separators=(',', ':'))
    command.append(str(base.ROOT))
    return command, environment, policy


def _terminal(row):
    return (row['terminal_reaped'] is True and row['descendants_terminal'] is True
            and row['descendant_inventory_unknown'] is False
            and not row['remaining_processes'] and not row['errors'])


def _job_limits(limits, input_size):
    remaining = limits['staging_output_bytes'] - input_size
    _require(remaining > 0, 'pdf_range_input_budget')
    return {**limits, 'staging_output_bytes': remaining}


def run(session, request, *, inputs, staging, cancel=None, timeout=None):
    """Execute one checked batch, retaining the actual supervisor outcome."""
    import native_pdf as base
    from run_confined import NATIVE_CLEANUP_SECONDS, _supervise_native, scratch_usage
    from source_records import admitted_scope, local_path, task_record

    q = session.qualification_ref
    # The installed facade has just checked the complete runtime inventory.
    # Reopen origin and exact profile shards here before the timed job.
    _require(admitted_scope(session.binding) == session.scope
             and profile(session.profile_ref, inventory=False) == session.profile, 'pdf_session_changed')
    started = time.monotonic()
    p = session.profile
    maximum = p['limits']['total_seconds'] if timeout is None else timeout
    _require(type(maximum) in (int, float) and 0 < maximum <= p['limits']['total_seconds'], 'pdf_timeout')
    deadline = started + maximum
    scope = session.scope
    stage = local_path(staging)
    _require(stage.is_relative_to(scope) and stage != scope and stage.is_dir()
             and not any(stage.iterdir()), 'pdf_range_staging_scope_or_nonempty')
    task = task_record(session.binding)
    fit = task['orchestration']['assignments'][session.binding['assignment']]['fit']
    operation = request.get('operation') if isinstance(request, dict) else None
    _require(operation == 'inspect-range' or q is None, 'pdf_production_operation')
    input_size = 0
    file = None
    if operation == 'inspect-range':
        file = _pdf_input(p, request, inputs, stage)
        rel = inputs[0]['path']
        _require(any(rel == r or rel.startswith(r.rstrip('/') + '/') for r in fit['reads']),
                 'pdf_range_input_read_grant')
        _, input_size, header = _asset(file, maximum=p['limits']['staging_output_bytes'], deadline=deadline,
                                       expected=request['pdf_sha256'])
        _require(header.startswith(b'%PDF-'), 'pdf_signature')
    effective = _job_limits(p['limits'], input_size)
    command, environment, policy = context(p, request, inputs, stage, stage)
    (stage / 'empty').mkdir()
    remaining = deadline - time.monotonic()
    _require(remaining > 0, 'pdf_range_prepare_timeout')
    metrics, _ = _supervise_native(command, environment, cwd=stage, staging=stage,
                                   limits=effective, timeout=remaining, cancel=cancel)
    usage = None
    result_status = 'terminal_cleanup_unproven'
    if _terminal(metrics):
        result_status = 'not_available'
        try:
            usage = scratch_usage(stage, entry_limit=effective['staging_entries'])
            if metrics['status'] == 'passed':
                _require(time.monotonic() < deadline, 'pdf_range_result_timeout')
                _require(usage['bytes'] <= effective['staging_output_bytes']
                         and sum(len(metrics[k].encode()) for k in ('stdout', 'stderr'))
                         <= effective['diagnostic_bytes'], 'pdf_range_result_budget')
                if file is not None:
                    _, reopened, _ = _asset(local_path(file, regular=True), maximum=input_size,
                                             deadline=deadline, expected=request['pdf_sha256'])
                    _require(reopened == input_size, 'pdf_range_input_changed_during_run')
                for path in stage.rglob('*'):
                    _require(time.monotonic() < deadline, 'pdf_range_result_timeout')
                    if path.is_file():
                        descriptor = os.open(local_path(path, regular=True), os.O_RDONLY | os.O_NOFOLLOW)
                        try:
                            os.fsync(descriptor)
                        finally:
                            os.close(descriptor)
                descriptor = os.open(stage, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
                try:
                    os.fsync(descriptor)
                finally:
                    os.close(descriptor)
                _require(admitted_scope(session.binding) == scope and time.monotonic() < deadline,
                         'pdf_range_result_scope_or_time')
                result_status = 'passed'
        except (OSError, ValueError) as exc:
            result_status = str(exc)[:120] if isinstance(exc, ValueError) else 'pdf_range_stage_io'
    return {'schema_version': 2, 'kind': 'native_pdf_run', 'profile': session.profile_ref,
            'qualification': q, 'request': request, 'inputs': inputs, 'staging': stage.relative_to(base.ROOT).as_posix(),
            'cwd': stage.relative_to(base.ROOT).as_posix(), 'argv': command[3:], 'environment': environment,
            'policy': policy, 'policy_sha256': hashlib.sha256(policy.encode()).hexdigest(),
            'elapsed_seconds': time.monotonic() - started, 'timeout': maximum,
            'owner_scope': scope.relative_to(base.ROOT).as_posix(), 'limits': effective,
            'pdf_input_bytes': input_size, 'final_usage': usage, 'result_status': result_status,
            'cleanup_seconds': NATIVE_CLEANUP_SECONDS, **metrics}


def observation(row, profile_ref, *, scope=None):
    import native_pdf as base
    from run_confined import NATIVE_CLEANUP_SECONDS, scratch_usage
    from source_records import local_path, safe_relative

    _closed(row, ' '.join(base.RUN_KEYS) + ' ' + RUN_FIELDS, 'pdf_range_run_shape')
    p = profile(profile_ref)
    _require(type(row['schema_version']) is int and row['schema_version'] == 2
             and row['kind'] == 'native_pdf_run' and row['profile'] == profile_ref
             and type(row['pdf_input_bytes']) is int and row['pdf_input_bytes'] >= 0
             and type(row['cleanup_seconds']) is int and row['cleanup_seconds'] == NATIVE_CLEANUP_SECONDS
             and row['limits'] == _job_limits(p['limits'], row['pdf_input_bytes']), 'pdf_range_run_identity')
    stage = local_path(base.ROOT / safe_relative(row['staging']))
    named_scope = local_path(base.ROOT / safe_relative(row['owner_scope']))
    _require(stage.is_relative_to(named_scope) and stage != named_scope
             and (scope is None or scope == named_scope) and row['cwd'] == row['staging'], 'pdf_range_run_scope')
    command, environment, policy = context(p, row['request'], row['inputs'], stage, stage)
    _require(row['argv'] == command[3:] and row['environment'] == environment and row['policy'] == policy
             and row['policy_sha256'] == hashlib.sha256(policy.encode()).hexdigest(), 'pdf_range_run_context')
    _require(type(row['timeout']) in (int, float) and 0 < row['timeout'] <= p['limits']['total_seconds']
             and type(row['elapsed_seconds']) in (int, float)
             and 0 <= row['elapsed_seconds'] < float('inf'), 'pdf_range_run_time')
    limits = row['limits']
    for key in ('peak_sampled_rss_bytes', 'peak_sampled_processes', 'peak_sampled_staging_bytes'):
        _require(type(row[key]) is int and row[key] >= 0, 'pdf_range_run_measurement')
    _require(all(isinstance(row[key], str)
                 and len(row[key].encode()) <= limits['diagnostic_bytes'] for key in ('stdout', 'stderr')),
             'pdf_range_diagnostic_budget')
    _require(row['elapsed_seconds'] <= row['timeout'] + row['cleanup_seconds'],
             'pdf_range_cleanup_time')
    if row['result_status'] == 'passed':
        _require(sum(len(row[k].encode()) for k in ('stdout', 'stderr')) <= limits['diagnostic_bytes'],
                 'pdf_range_diagnostic_budget')
        _require(row['status'] == 'passed' and type(row['exit_code']) is int and row['exit_code'] == 0
                 and _terminal(row) and row['stop_reason'] is None
                 and row['elapsed_seconds'] <= row['timeout']
                 and row['peak_sampled_rss_bytes'] <= limits['observed_rss_bytes']
                 and row['peak_sampled_processes'] <= limits['observed_processes']
                 and row['peak_sampled_staging_bytes'] <= limits['staging_output_bytes'], 'pdf_range_run_unsuccessful')
        _require(row['final_usage'] == scratch_usage(stage, entry_limit=limits['staging_entries'])
                 and row['final_usage']['bytes'] <= limits['staging_output_bytes'], 'pdf_range_staging_changed')
    return p


def qualification(ref, profile_ref, *, consumer=None):
    from records_v2 import owner
    from source_records import load_json, reference, retained_scope, task_record
    import native_pdf as base

    q = load_json(reference(ref))
    _closed(q, 'schema_version kind profile owner checks status', 'pdf_range_qualification_shape')
    _require(type(q['schema_version']) is int and q['schema_version'] == 2
             and q['kind'] == 'native_pdf_qualification' and q['profile'] == profile_ref
             and q['status'] == 'passed' and isinstance(q['checks'], dict)
             and set(q['checks']) == {'boundary', 'timeout', 'cancel', 'inspect_range'},
             'pdf_range_qualification_identity')
    admission = q['owner']
    writer = owner(admission, writer_paths=[ref['path'], profile_ref['path']])
    scope = retained_scope(admission['binding'], admission['admission'])
    _require(reference(ref).is_relative_to(scope)
             and 'control_records/physics/native-delivery-profiles' in writer['fit']['writes'], 'pdf_range_qualification_owner')
    for name, check in q['checks'].items():
        path = reference(check)
        _require(path.is_relative_to(scope), 'pdf_range_qualification_leaf_owner')
        row = load_json(path)
        observation(row, profile_ref, scope=scope)
        _require(row['qualification'] is None and _terminal(row), 'pdf_range_qualification_terminal')
        if name in ('timeout', 'cancel'):
            expected = 'timeout' if name == 'timeout' else 'cancelled'
            _require(row['request']['operation'] == 'sleep' and row['status'] == expected
                     and row['stop_reason'] == expected and row['killed'] and row['exit_code'] != 0
                     and row['elapsed_seconds'] <= row['timeout'] + row['cleanup_seconds'],
                     'pdf_range_qualification_stop')
        else:
            _require(row['result_status'] == 'passed' and not row['stderr'].strip(),
                     'pdf_range_qualification_unsuccessful')
            if name == 'boundary':
                expected = {'read': True, 'write': True, 'network': True, 'hardlink': True, 'allowed': True}
                _require(row['request']['operation'] == 'boundary' and json.loads(row['stdout']) == expected,
                         'pdf_range_qualification_boundary')
            else:
                result = inspect_result(base.ROOT / row['staging'], row)
                _require(result['first_page'] > 1 and result['returned'] < result['page_count'],
                         'pdf_range_qualification_window')
    if consumer is not None:
        task = task_record(consumer)
        writes = task['orchestration']['assignments'][consumer['assignment']]['fit']['writes']
        protected = [ref, profile_ref, admission['admission'], *q['checks'].values()]
        _require(not any(any(r['path'] == w or r['path'].startswith(w.rstrip('/') + '/') for w in writes)
                         for r in protected), 'pdf_consumer_qualification_overlap')
    return q


def _page_observation(stage, row, page, available, deadline):
    import native_pdf as base
    from source_records import local_path

    _closed(row, 'page text render', 'pdf_range_page_shape')
    _require(type(row['page']) is int and row['page'] == page, 'pdf_range_page_order')
    for key, suffix, fields in (('text', 'txt', 'kind source bytes'),
                                ('render', 'png', 'kind source bytes width height dpi')):
        obs = row[key]
        _closed(obs, fields, 'pdf_range_page_observation_shape')
        _closed(obs['source'], 'path sha256', 'pdf_range_page_reference')
        file = local_path(stage / f'page-{page:04d}.{suffix}', regular=True)
        _require(obs['kind'] == 'pdf_' + key and obs['source']['path'] == file.relative_to(base.ROOT).as_posix()
                 and type(obs['bytes']) is int and obs['bytes'] >= 0, 'pdf_range_page_reference')
        _, length, header = _asset(file, maximum=available, deadline=deadline, expected=obs['source']['sha256'])
        _require(length == obs['bytes'], 'pdf_range_page_bytes')
        available -= length
        if key == 'render':
            _require(len(header) == 24 and header[:8] == PNG and header[12:16] == b'IHDR'
                     and all(type(obs[k]) is int and obs[k] > 0 for k in ('width', 'height', 'dpi'))
                     and struct.unpack('>II', header[16:24]) == (obs['width'], obs['height'])
                     and obs['dpi'] == RENDER['dpi'] and obs['width'] * obs['height'] <= RENDER['max_page_pixels'],
                     'pdf_range_page_pixels')
    return available


def inspect_result(stage, run):
    """Reopen the selected page window and its exact typed text and bitmap leaves."""
    import native_pdf as base
    from source_records import local_path, load_json

    started = time.monotonic()
    observation(run, run['profile'])
    stage = local_path(stage)
    _require(stage == base.ROOT / run['staging'] and run['request']['operation'] == 'inspect-range'
             and run['result_status'] == 'passed' and not run['stderr'].strip(), 'pdf_range_result_unavailable')
    deadline = started + RENDER_JOB_SECONDS
    first, count = _range(run['request'], RENDER)
    file = local_path(run['request']['pdf'], regular=True)
    digest, size, header = _asset(file, maximum=run['pdf_input_bytes'], deadline=deadline,
                                   expected=run['request']['pdf_sha256'])
    _require(size == run['pdf_input_bytes'] and header.startswith(b'%PDF-'), 'pdf_range_result_pdf')
    result_path = local_path(stage / 'inspection.json', regular=True)
    result = load_json(result_path)
    _closed(result, RESULT_KEYS, 'pdf_range_result_shape')
    _require(type(result['schema_version']) is int and result['schema_version'] == 2
             and result['kind'] == 'native_pdf_range_result' and result['pdf'] == run['inputs'][0]
             and result['pdf_sha256'] == digest and type(result['pdf_bytes']) is int and result['pdf_bytes'] == size
             and type(result['page_count']) is int and first + count - 1 <= result['page_count'] <= RENDER['max_pages']
             and type(result['first_page']) is int and result['first_page'] == first
             and type(result['returned']) is int and result['returned'] == count
             and isinstance(result['pages'], list) and len(result['pages']) == count
             and isinstance(result['metadata'], dict) and result['pymupdf_version'] == VERSION, 'pdf_range_result_identity')
    expected = {'empty', 'inspection.json'}
    available = run['limits']['staging_output_bytes'] - result_path.stat().st_size
    for page, row in enumerate(result['pages'], first):
        expected.update((f'page-{page:04d}.txt', f'page-{page:04d}.png'))
        available = _page_observation(stage, row, page, available, deadline)
    _require({p.name for p in stage.iterdir()} == expected and not any((stage / 'empty').iterdir()),
             'pdf_range_result_membership')
    return result


RENDER_JOB_SECONDS = 300


def _child(request, module_parent, stage, render, project):
    """Trusted fixed child. The supervisor observes its actual resource usage."""
    first, count = _range(request, render)
    sys.path.insert(0, module_parent)
    import pymupdf

    _require(pymupdf.VersionBind == VERSION, 'pdf_module_version')
    deadline = time.monotonic() + RENDER_JOB_SECONDS
    pdf = Path(request['pdf'])
    digest, size, header = _asset(pdf, maximum=128 << 20, deadline=deadline,
                                   expected=request['pdf_sha256'])
    _require(header.startswith(b'%PDF-'), 'pdf_signature')
    available = (128 << 20) - size
    pdf_ref = {'path': pdf.relative_to(project).as_posix(), 'sha256': digest}
    rows = []
    with pymupdf.open(pdf) as doc:
        total = doc.page_count
        _require(not doc.is_encrypted and first + count - 1 <= total <= render['max_pages'], 'pdf_range_page_window')
        for number in range(first, first + count):
            page = doc[number - 1]
            bounds = (page.rect * pymupdf.Matrix(render['dpi'] / 72, render['dpi'] / 72)).irect
            _require(bounds.width > 0 and bounds.height > 0
                     and bounds.width * bounds.height <= render['max_page_pixels'], 'pdf_range_page_pixels')
            text = page.get_text()
            _require('\ufffd' not in text, 'pdf_replacement_glyph')
            raster = page.get_pixmap(dpi=render['dpi'], alpha=False)
            _require(raster.width * raster.height <= render['max_page_pixels'], 'pdf_range_page_pixels')
            row = {'page': number}
            for key, suffix, data in (('text', 'txt', text.encode()), ('render', 'png', raster.tobytes('png'))):
                available -= len(data)
                _require(available >= 0 and time.monotonic() < deadline, 'pdf_range_output_budget')
                path = stage / f'page-{number:04d}.{suffix}'
                with path.open('xb') as stream:
                    stream.write(data)
                row[key] = {'kind': 'pdf_' + key, 'source': {'path': path.relative_to(project).as_posix(),
                            'sha256': hashlib.sha256(data).hexdigest()}, 'bytes': len(data)}
            row['render'].update(width=raster.width, height=raster.height, dpi=render['dpi'])
            rows.append(row)
        result = {'schema_version': 2, 'kind': 'native_pdf_range_result', 'pdf': pdf_ref,
                  'pdf_sha256': digest, 'pdf_bytes': size, 'page_count': total, 'first_page': first,
                  'returned': count, 'pages': rows, 'metadata': doc.metadata, 'pymupdf_version': VERSION}
    data = (json.dumps(result, sort_keys=True, separators=(',', ':'), allow_nan=False) + '\n').encode()
    _require(len(data) <= min(250000, available), 'pdf_range_inspection_budget')
    with (stage / 'inspection.json').open('xb') as stream:
        stream.write(data)


if __name__ == '__main__':
    _require(len(sys.argv) == 7 and sys.argv[1] == '_child', 'pdf_range_child_entry')
    _child(json.loads(sys.argv[2]), sys.argv[3], Path(sys.argv[4]), json.loads(sys.argv[5]), Path(sys.argv[6]))
