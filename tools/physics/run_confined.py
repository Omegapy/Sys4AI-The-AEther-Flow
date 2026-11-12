#!/usr/bin/env python3
"""Deny-default Darwin execution with sampled RSS and fixed, size-bounded outputs.

The trusted supervisor reports RSS overshoot; polling is no kernel hard RSS cap.
Forking is denied. Output slots cannot be created, renamed or removed by the child.
The production gate remains closed until the actual qualification report passes.
"""
from __future__ import annotations

import argparse
import ctypes
import hashlib
import json
import os
from pathlib import Path
import resource
import re
import selectors
import signal
import stat
import subprocess
import sys
import time
import traceback

# Isolated -I -S recorder startup omits the script directory. Admit only this
# version-pinned adjacent helper, never the working directory or PYTHONPATH.
_SOURCE_RECORDS = Path(__file__).resolve().with_name('source_records.py')
_SOURCE_RECORDS_SHA256 = 'd89722e132af19cd60dd78d1c8aa8bb83d5f664635a2d5cdeffedebd3704c538'
if hashlib.sha256(_SOURCE_RECORDS.read_bytes()).hexdigest() != _SOURCE_RECORDS_SHA256:
    raise RuntimeError('source_records_version_changed')
if 'source_records' in sys.modules and Path(sys.modules['source_records'].__file__).resolve() != _SOURCE_RECORDS:
    raise RuntimeError('source_records_origin_changed')
sys.path.insert(0, str(_SOURCE_RECORDS.parent))
from source_records import ROOT, local_path, admitted_scope, retained_scope, task_record

PROFILE = ROOT / 'control_records/physics/tool-profile.json'
# Requested ceilings for this corpus; production observations qualify sufficiency.
# Every child is additionally bounded by RLIMIT_FSIZE and a cumulative deadline.
MAXIMA = {'engine_passes': 6, 'bibliography_passes': 2, 'total_seconds': 180,
          'observed_rss_bytes': 2 << 30, 'staging_output_bytes': 256 << 20}
POLL_SECONDS = 0.005

class ConfinementError(ValueError):
    pass

def rss_bytes(pid):
    library = ctypes.CDLL('/usr/lib/libproc.dylib', use_errno=True)
    data = ctypes.create_string_buffer(96)
    count = library.proc_pidinfo(pid, 4, 0, data, len(data))
    return int.from_bytes(data.raw[8:16], sys.byteorder) if count == len(data) else None

def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()

def verify_tool_pin(row):
    """Check the selected alias itself, then the pinned binary's current bytes."""
    selected = Path(row['selected_path'])
    pinned = Path(row['resolved_path'])
    if selected.resolve(strict=True) != pinned or pinned.is_symlink():
        raise ConfinementError('selected_tool_resolution_changed')
    if digest(pinned) != row['sha256']:
        raise ConfinementError('tool_changed')

def verify_biber_cache(cache):
    """Validate a complete bounded local cache before a read-only subtree grant."""
    from source_records import safe_relative
    cp = local_path(cache['path'])
    if not cp.is_relative_to(ROOT / 'control_records/physics/biber-cache') or not 0 < len(cache['inventories']) <= 20:
        raise ConfinementError('cache_scope_or_inventory_bound')
    for name in ('source', 'binary', 'interpreter'):
        row = cache[name]
        path = Path(row['path']) if name == 'source' else local_path(row['path'], regular=True)
        if digest(path) != row['sha256']:
            raise ConfinementError('cache_runtime_changed')
    rows = []
    for ref in cache['inventories']:
        p = local_path(ROOT / safe_relative(ref['path']), regular=True)
        if not p.is_relative_to(cp.parent) or p.stat().st_size > 250000 or digest(p) != ref['sha256']:
            raise ConfinementError('cache_inventory_changed')
        rows.extend(json.loads(p.read_text()))
    if len(rows) != cache['file_count'] or len(rows) > 10000:
        raise ConfinementError('cache_inventory_count')
    declared = {}
    for row in rows:
        rel = row['path']
        if not isinstance(rel, str) or not re.fullmatch(r'[A-Za-z0-9_.;/\-]+', rel) or Path(rel).is_absolute() or any(x in ('', '.', '..') for x in rel.split('/')):
            raise ConfinementError('cache_path_syntax')
        path = local_path(cp / rel, regular=True)
        if rel in declared or path.stat().st_size != row['bytes'] or digest(path) != row['sha256']:
            raise ConfinementError('cache_file_changed')
        declared[rel] = row
    actual = {str(p.relative_to(cp)) for p in cp.rglob('*') if p.is_file() or p.is_symlink()}
    if actual != set(declared) or sum(r['bytes'] for r in rows) != cache['bytes'] or cache['bytes'] > 256 << 20:
        raise ConfinementError('cache_unlisted_file_or_size')
    return cp


def scratch_usage(path, *, entry_limit=128):
    """Bounded descriptor-relative no-follow inventory of live temporary files."""
    root = local_path(path)
    flags = os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW
    pending = [os.open(root, flags)]; entries = size = 0
    try:
        while pending:
            descriptor = pending.pop()
            try:
                with os.scandir(descriptor) as listing:
                    for item in listing:
                        try:
                            info = os.stat(item.name, dir_fd=descriptor, follow_symlinks=False)
                        except FileNotFoundError:
                            continue  # Biber may remove its own temporary file.
                        entries += 1
                        if entries > entry_limit:
                            raise ConfinementError('scratch_entry_limit')
                        if stat.S_ISLNK(info.st_mode):
                            raise ConfinementError('scratch_alias')
                        if stat.S_ISDIR(info.st_mode):
                            try:
                                pending.append(os.open(item.name, flags, dir_fd=descriptor))
                            except FileNotFoundError:
                                continue
                        elif stat.S_ISREG(info.st_mode) and info.st_nlink == 1:
                            size += info.st_size
                        else:
                            raise ConfinementError('scratch_nonregular_or_alias')
            finally:
                os.close(descriptor)
    finally:
        for descriptor in pending:
            os.close(descriptor)
    return {'entries': entries, 'bytes': size}


def clear_scratch(path):
    """Called only after the exact owned process has been reaped."""
    root = local_path(path)
    scratch_usage(root)
    def remove(directory):
        with os.scandir(directory) as listing:
            for item in listing:
                info = item.stat(follow_symlinks=False)
                if stat.S_ISDIR(info.st_mode):
                    remove(local_path(item.path))
                elif stat.S_ISREG(info.st_mode) and info.st_nlink == 1:
                    local_path(item.path, regular=True).unlink()
                else:
                    raise ConfinementError('scratch_cleanup_alias')
        directory.rmdir()
    remove(root)


def boundary_context(profile):
    selected = {'python', 'python_runtime_binary', 'sandbox'}
    value = {'tools': sorted((r for r in profile['tools'] if r['name'] in selected), key=lambda r: r['name']),
             'runtime_read_roots': profile['runtime_read_roots'], 'limits': profile['limits'],
             'tex_root': profile['tex_root'], 'poppler_root': profile['poppler_root']}
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(',', ':')).encode()).hexdigest()


class Session:
    """One trusted document budget across engine, bibliography and renderer calls."""
    def __init__(self, *, qualification=False, limits=None, binding=None):
        self.profile = json.loads(local_path(PROFILE, regular=True).read_text())
        self.qualification = qualification
        self.binding = dict(binding) if binding is not None else None
        if self.binding is None:
            raise ConfinementError('current_binding_required')
        self.output_root = admitted_scope(self.binding)
        self.limits = dict(MAXIMA)
        for key, value in (limits or {}).items():
            if key not in MAXIMA or isinstance(value, bool) or not isinstance(value, (int, float)) or not 0 < value <= MAXIMA[key]:
                raise ConfinementError('limit_outside_approved_maximum')
            self.limits[key] = value
        self.started = time.monotonic()
        self.passes = 0
        self.bibliography_passes = 0
        self.job_cwd = None
        self.inputs = set()
        self.diagnostics_bytes = 0
        self.tools = {v['name']: v for v in self.profile['tools']}
        if not qualification and (self.profile['status'] != 'boundary_qualified' or not self.profile['dependencies_ready']):
            raise ConfinementError('PHYSICS_CONFINEMENT_OR_DEPENDENCIES_UNQUALIFIED')
        if not qualification and self.profile.get('qualified_runner_sha256') != digest(__file__):
            raise ConfinementError('qualified_runner_changed')
        if not qualification:
            proof = self.profile.get('boundary_evidence')
            if not proof or digest(local_path(ROOT / proof['path'], regular=True)) != proof['sha256']:
                raise ConfinementError('boundary_evidence_changed')
            evidence = json.loads((ROOT / proof['path']).read_text())
            if evidence.get('boundary_context_sha256') != boundary_context(self.profile):
                raise ConfinementError('boundary_context_changed')
        if sys.platform != 'darwin' or rss_bytes(os.getpid()) is None:
            raise ConfinementError('rss_or_darwin_unavailable')
        for row in self.profile['tools']:
            verify_tool_pin(row)
        for group in self.profile['packages_formats_and_trusted_config']:
            for row in group['files']:
                if digest(row['path']) != row['sha256']:
                    raise ConfinementError('runtime_config_or_package_changed')

    def run(self, tool, arguments, *, inputs, outputs, cwd, cancel=None):
        if tool not in {'python', 'tex_engine', 'biber', 'renderer_binary', 'pdfinfo', 'pdftotext'}:
            raise ConfinementError('tool_not_selected')
        if not all(isinstance(a, str) and '\0' not in a for a in arguments):
            raise ConfinementError('invalid_arguments')
        cwd = local_path(cwd)
        allowed = admitted_scope(self.binding) if self.binding is not None else self.output_root
        if not cwd.is_relative_to(allowed) or not cwd.is_dir():
            raise ConfinementError('output_root')
        verify_tool_pin(self.tools[tool])
        verify_tool_pin(self.tools['sandbox'])
        if tool == 'tex_engine':
            verify_tool_pin(self.tools['python'])
            verify_tool_pin(self.tools['python_runtime_binary'])
        if self.job_cwd is not None and self.job_cwd != cwd:
            raise ConfinementError('session_job_changed')
        self.job_cwd = cwd
        reads = [local_path(p, regular=True) for p in inputs]
        writes = [local_path(p, regular=True) for p in outputs]
        cache_probe = None
        scratch = None
        scratch_peak_bytes = scratch_peak_entries = 0
        scratch_reservation = 0
        if tool == 'biber':
            scratch = local_path(cwd / 'biber-scratch')
            scratch.mkdir(exist_ok=True)
            if any(scratch.iterdir()):
                raise ConfinementError('scratch_not_empty')
            scratch_reservation = min(16 << 20, int(self.limits['staging_output_bytes']) // 4)
        if not writes or len(set(writes)) != len(writes) or set(reads) & set(writes):
            raise ConfinementError('output_collision')
        if any(not p.is_relative_to(cwd) for p in writes):
            raise ConfinementError('output_alias')
        if any(a.startswith(('--shell-escape', '-shell-escape', '--cnf-line', '--lua=', '--fmt=', '-fmt=')) for a in arguments):
            raise ConfinementError('untrusted_configuration')
        if cancel is not None and cancel.is_set():
            return {'status': 'cancelled', 'executed': False}
        if time.monotonic() - self.started >= self.limits['total_seconds']:
            return {'status': 'timeout', 'executed': False}
        if tool == 'tex_engine':
            if self.passes >= self.limits['engine_passes']:
                return {'status': 'pass_limit', 'executed': False, 'engine_passes': self.passes}
            self.passes += 1
            arguments = ['--no-shell-escape', '--fmt=pdflatex',
                         '--interaction=nonstopmode', '--halt-on-error', '--file-line-error', '--recorder', *arguments]
        if tool == 'biber':
            if self.bibliography_passes >= self.limits['bibliography_passes']:
                return {'status': 'bibliography_pass_limit', 'executed': False}
            self.bibliography_passes += 1
            arguments = ['--noconf', *arguments]
        if tool == 'python':
            arguments = ['-I', '-S', '-B', *arguments]
        diagnostic_max = min(65536, int(self.limits['staging_output_bytes']) // 8)
        self.inputs.update(reads)
        input_bytes = sum(p.stat().st_size for p in self.inputs if not p.is_relative_to(cwd))
        staged = [local_path(p, regular=True) for p in cwd.rglob('*') if p.is_file() or p.is_symlink()]
        staging_bytes = sum(p.stat().st_size for p in staged)
        retained_unmodified_bytes = staging_bytes - sum(p.stat().st_size for p in writes)
        recorder = tool == 'tex_engine'
        per_file = (int(self.limits['staging_output_bytes']) - input_bytes - retained_unmodified_bytes
                    - self.diagnostics_bytes - 2 * diagnostic_max - scratch_reservation) // (len(writes) + int(recorder))
        if tool == 'biber':
            per_file = min(per_file, scratch_reservation)
        if per_file <= 0 or any(p.stat().st_size > per_file for p in writes):
            raise ConfinementError('staging_size')
        exe = self.tools[tool]['selected_path']
        if tool == 'renderer_binary':
            exe = self.tools[tool]['resolved_path']
        if tool == 'python':
            exe = self.tools['python_runtime_binary']['resolved_path']
        runtime_roots = [Path(p) for p in self.profile['runtime_read_roots']]
        policy = '(version 1)(deny default)(allow sysctl-read)(allow file-read-metadata)'
        policy += '(allow process-exec (literal ' + json.dumps(exe) + ')(literal ' + json.dumps(str(Path(exe).resolve())) + '))'
        if tool == 'python':
            policy += '(allow process-exec (literal ' + json.dumps(self.tools['python_runtime_binary']['resolved_path']) + '))'
        for path in runtime_roots:
            policy += '(allow file-read* (subpath ' + json.dumps(str(path)) + '))'
        for path in [cwd, *reads, *writes, Path('/'), Path('/dev/random'), Path('/dev/urandom'), Path('/dev/null')]:
            policy += '(allow file-read* (literal ' + json.dumps(str(path)) + '))'
        for path in writes:
            policy += '(allow file-write-data (literal ' + json.dumps(str(path)) + '))'
        policy += '(allow file-write-data (literal "/dev/null"))'
        empty = cwd / 'empty-config'
        empty.mkdir(exist_ok=True)
        local_path(empty)
        if any(empty.iterdir()):
            raise ConfinementError('configuration_not_empty')
        env = {'PATH': '/usr/bin:/bin', 'LANG': 'C' if tool == 'tex_engine' else 'en_US.UTF-8', 'PYTHONDONTWRITEBYTECODE': '1',
               'TMPDIR': str(empty), 'TEXMFHOME': str(empty), 'TEXMFCONFIG': str(empty),
               'TEXMFCNF': self.profile['tex_root'] + ':' + self.profile['tex_root'] + '/texmf-dist/web2c',
               'TEXMFVAR': self.profile['tex_root'] + '/texmf-var', 'openin_any': 'p', 'openout_any': 'p',
               'TEXMFOUTPUT': str(cwd),
               'shell_escape': 'f'}
        env['DYLD_FALLBACK_LIBRARY_PATH'] = self.profile['poppler_root'] + '/lib'
        if tool == 'biber':
            cache = self.profile.get('biber_cache')
            if not cache:
                raise ConfinementError('biber_cache_not_prepared')
            cp = verify_biber_cache(cache)
            env['PAR_GLOBAL_TEMP'] = env['PAR_TEMP'] = str(cp)
            env['LANG'] = 'C'
            env['TMPDIR'] = str(scratch)
            env['HOME'] = str(empty)
            policy += '(allow file-read* file-write* (subpath ' + json.dumps(str(scratch)) + '))'
            policy += '(allow file-read* (subpath ' + json.dumps(str(cp)) + '))'
            policy += '(allow file-read* (literal ' + json.dumps(cache['binary']['path']) + '))'
            policy += '(allow process-exec (literal ' + json.dumps(cache['interpreter']['path']) + '))'
        command = ['/usr/bin/sandbox-exec', '-p', policy, exe, *arguments]
        launch_command = command
        if recorder:
            finals = [p for p in writes if p.suffix == '.fls']
            # --version creates no recorder; a real engine invocation declares its final recorder.
            if '--version' not in arguments and len(finals) != 1:
                raise ConfinementError('recorder_output_required')
            request = {'command': command, 'cwd': str(cwd), 'environment': env,
                       'recorder_final': str(finals[0]) if finals else None}
            launch_command = [self.tools['python']['selected_path'], '-I', '-S', '-B', str(Path(__file__).resolve()),
                              '_recorder_launch', json.dumps(request)]
        def bounds():
            resource.setrlimit(resource.RLIMIT_FSIZE, (per_file, per_file))
            resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
        process = subprocess.Popen(launch_command, cwd=cwd, env=env, stdin=subprocess.DEVNULL,
                                   stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                   start_new_session=True, preexec_fn=bounds)
        launched = time.monotonic()
        try:
            launch_pgid, launch_pgid_error = os.getpgid(process.pid), None
        except OSError as exc:
            launch_pgid, launch_pgid_error = None, repr(exc)
        recorder_path = cwd / ('pdflatex' + str(process.pid) + '.fls') if recorder else None
        if recorder:
            for path in [recorder_path, *finals]:
                policy += '(allow file-read* (literal ' + json.dumps(str(path)) + '))'
                policy += '(allow file-write* (literal ' + json.dumps(str(path)) + '))'
            command[2] = policy
        if self.qualification:
            (self.output_root / ('process-launch-' + str(process.pid) + '-' + str(time.monotonic_ns()) + '.json')).write_text(json.dumps({
                'pid': process.pid, 'process_group': launch_pgid, 'process_group_error': launch_pgid_error,
                'parent_pid': os.getpid(), 'tool': tool, 'qualification': True,
                'command': command, 'launch_monotonic': launched}, indent=2) + '\n')
        selector = selectors.DefaultSelector()
        buffers = {'stdout': bytearray(), 'stderr': bytearray()}
        for stream, name in [(process.stdout, 'stdout'), (process.stderr, 'stderr')]:
            os.set_blocking(stream.fileno(), False)
            selector.register(stream, selectors.EVENT_READ, name)
        peak, kernel_peak, stopped, killed, first_rss = 0, 0, None, False, None
        last_rss, last_unavailable, rss_calls, rss_samples, rss_missing = None, None, 0, 0, 0
        reaped_at, stop_at, monitor_error, control_blocked = None, None, None, False
        stop_events, reap_errors, diagnostic_exceeded = [], [], False
        def reap():
            nonlocal kernel_peak, reaped_at, control_blocked
            if process.returncode is None:
                try:
                    pid, status, usage = os.wait4(process.pid, os.WNOHANG)
                except OSError as exc:
                    reap_errors.append({'operation': 'wait4(WNOHANG)', 'errno': exc.errno,
                                        'error': repr(exc), 'monotonic': time.monotonic()})
                    control_blocked = True
                    self.blocked_process = process
                    return False
                if pid:
                    process.returncode = os.waitstatus_to_exitcode(status)
                    kernel_peak = usage.ru_maxrss
                    reaped_at = time.monotonic()
            return process.returncode is not None
        def stop_owned(reason):
            """A failed signal is resolved only by wait4 for this exact child."""
            nonlocal killed, control_blocked
            event = {'reason': reason, 'monotonic': time.monotonic(), 'pid': process.pid,
                     'operation': 'killpg(SIGKILL)', 'attempted': False, 'error': None}
            if not reap():
                event['attempted'] = True
                try:
                    os.killpg(process.pid, signal.SIGKILL)
                    killed = True
                except OSError as exc:
                    event['error'] = {'type': type(exc).__name__, 'errno': exc.errno,
                                      'message': str(exc), 'traceback': traceback.format_exc()}
                # Reap before attributing any signal error to a terminal race.
                until = time.monotonic() + 0.025  # Bounded cleanup; overshoot cannot accept timed-out work.
                while not reap() and not control_blocked and time.monotonic() < until:
                    time.sleep(min(POLL_SECONDS, max(0, until - time.monotonic())))
                reap()
            event.update({'terminal_reaped': process.returncode is not None,
                          'exit_code': process.returncode, 'reaped_monotonic': reaped_at,
                          'resolved_by_exact_terminal_evidence': bool(event['error'] and reaped_at is not None),
                          'reconciliation_end_monotonic': time.monotonic()})
            stop_events.append(event)
            if process.returncode is None:
                control_blocked = True
                # Retain ownership/identity; this is not successful stop evidence.
                self.blocked_process = process
        try:
            while selector.get_map() or process.returncode is None:
                reap()
                if control_blocked:
                    break
                observed = None
                if process.returncode is None:
                    rss_calls += 1
                    observed = rss_bytes(process.pid)
                    if observed is None:
                        rss_missing += 1
                        last_unavailable = time.monotonic()
                        reap()
                    else:
                        rss_samples += 1
                        peak = max(peak, observed)
                        last_rss = time.monotonic()
                        if first_rss is None:
                            first_rss = last_rss
                if tool == 'biber':
                    try:
                        usage = scratch_usage(scratch)
                        scratch_peak_bytes = max(scratch_peak_bytes, usage['bytes'])
                        scratch_peak_entries = max(scratch_peak_entries, usage['entries'])
                        if usage['bytes'] > scratch_reservation:
                            stopped = stopped or 'scratch_byte_limit'
                    except ConfinementError as exc:
                        stopped = stopped or str(exc)
                if cancel is not None and cancel.is_set():
                    stopped = stopped or 'cancelled'
                elif time.monotonic() - self.started >= self.limits['total_seconds']:
                    stopped = stopped or 'timeout'
                elif peak > self.limits['observed_rss_bytes']:
                    stopped = stopped or 'memory_limit'
                elif observed is None and process.returncode is None and time.monotonic() - launched >= 0.1:
                    stopped = stopped or 'rss_unavailable'
                if stopped and not killed and process.returncode is None:
                    stop_at = stop_at or time.monotonic()
                    stop_owned(stopped)
                    if control_blocked:
                        break
                for key, _ in selector.select(POLL_SECONDS):
                    chunk = os.read(key.fileobj.fileno(), 65536)
                    if not chunk:
                        selector.unregister(key.fileobj)
                        continue
                    target = buffers[key.data]
                    remaining = max(0, diagnostic_max - len(target))
                    target.extend(chunk[:remaining])
                    if len(chunk) > remaining:
                        diagnostic_exceeded = True
                        stopped = stopped or 'diagnostic_limit'
        except BaseException as exc:
            monitor_error = {'type': type(exc).__name__, 'message': str(exc),
                             'traceback': traceback.format_exc(), 'monotonic': time.monotonic()}
            stopped = stopped or 'supervisor_error'
        finally:
            # Never let cleanup mask the first operation error or discard wait4 usage.
            if process.returncode is None and not control_blocked:
                stop_owned(stopped or 'supervisor_cleanup')
            selector.close()
            process.stdout.close()
            process.stderr.close()
        scratch_cleanup = None
        if tool == 'biber':
            if control_blocked or process.returncode is None:
                scratch_cleanup = 'retained_while_process_ownership_is_blocked'
            else:
                try:
                    usage = scratch_usage(scratch)
                    scratch_peak_bytes = max(scratch_peak_bytes, usage['bytes'])
                    scratch_peak_entries = max(scratch_peak_entries, usage['entries'])
                    if usage['bytes'] > scratch_reservation:
                        stopped = stopped or 'scratch_byte_limit'
                    clear_scratch(scratch)
                    scratch_cleanup = 'removed_after_terminal_reap'
                except (OSError, ConfinementError) as exc:
                    stopped = stopped or 'scratch_cleanup_failed'
                    scratch_cleanup = str(exc)
        retained_outputs = [*[p for p in writes if p != cache_probe or p.exists()], *([recorder_path] if recorder_path is not None and recorder_path.exists() else [])]
        for path in retained_outputs:
            local_path(path, regular=True)
        if tool == 'biber':
            verify_biber_cache(self.profile['biber_cache'])
        self.diagnostics_bytes += sum(len(v) for v in buffers.values())
        staged = [local_path(p, regular=True) for p in cwd.rglob('*') if p.is_file() or p.is_symlink()]
        total_bytes = input_bytes + sum(p.stat().st_size for p in staged) + self.diagnostics_bytes
        if total_bytes + scratch_peak_bytes > self.limits['staging_output_bytes']:
            stopped = stopped or 'staging_limit'
        peak = max(peak, kernel_peak)
        if peak > self.limits['observed_rss_bytes']:
            stopped = stopped or 'memory_limit'
        elapsed = time.monotonic() - self.started
        if elapsed >= self.limits['total_seconds']:
            stopped = stopped or 'timeout'
        terminal_race = (stopped == 'rss_unavailable' and first_rss is not None
                         and first_rss - launched <= 0.1 and reaped_at is not None
                         and not killed and not control_blocked and monitor_error is None
                         and not diagnostic_exceeded and (cancel is None or not cancel.is_set())
                         and peak <= self.limits['observed_rss_bytes']
                         and elapsed < self.limits['total_seconds']
                         and total_bytes <= self.limits['staging_output_bytes'])
        # Exit zero cannot waive a missing live sample beyond the startup grace.
        if first_rss is None and reaped_at is not None and reaped_at - launched >= 0.1:
            stopped = stopped or 'rss_unavailable'
        status = ('blocked_owned_process' if control_blocked else
                  (None if terminal_race else stopped) or
                  ('passed' if process.returncode == 0 else 'tool_failure'))
        return {'status': status,
                'source_runner_sha256': digest(__file__),
                'executed': True, 'command': command, 'environment': env, 'exit_code': process.returncode,
                'launch_command': launch_command,
                'pid': process.pid, 'process_group': process.pid, 'killed_process_group': killed,
                'observed_process_group_at_launch': launch_pgid, 'launch_process_group_error': launch_pgid_error,
                'launch_monotonic': launched, 'reaped_monotonic': reaped_at,
                'terminal_reaped_with_wait4': reaped_at is not None,
                'stop_reason': stopped, 'stop_requested_monotonic': stop_at,
                'stop_events': stop_events, 'terminal_rss_race_resolved': terminal_race,
                'reap_errors': reap_errors,
                'supervisor_error': monitor_error, 'owned_process_blocked': control_blocked,
                'rss_observation_calls': rss_calls, 'rss_valid_samples': rss_samples,
                'rss_unavailable_samples': rss_missing,
                'first_rss_monotonic': first_rss, 'last_rss_monotonic': last_rss,
                'last_rss_unavailable_monotonic': last_unavailable,
                'rss_sensor_detail': 'Actual libproc result calls; underlying byte count/errno are not exposed by rss_bytes.',
                'peak_rss_bytes': peak, 'rss_limit_bytes': self.limits['observed_rss_bytes'],
                'kernel_peak_rss_bytes': kernel_peak,
                'rss_startup_gap_seconds': None if first_rss is None else first_rss - launched,
                'rss_startup_grace_max_seconds': 0.1,
                'rss_overshoot_bytes': max(0, peak - self.limits['observed_rss_bytes']),
                'elapsed_seconds': round(time.monotonic() - self.started, 6), 'poll_seconds': POLL_SECONDS,
                'time_overshoot_seconds': max(0, time.monotonic() - self.started - self.limits['total_seconds']),
                'engine_passes': self.passes, 'bibliography_passes': self.bibliography_passes, 'per_output_file_bytes': per_file,
                'session_diagnostics_bytes': self.diagnostics_bytes,
                'session_job_cwd': str(self.job_cwd),
                'recorder_temporary_path': None if recorder_path is None else str(recorder_path),
                'recorder_slot_count': int(recorder),
                'staging_and_diagnostics_bytes': total_bytes,
                'scratch': None if tool != 'biber' else {'path': str(scratch), 'reserved_bytes': scratch_reservation,
                    'entry_limit': 128, 'peak_sampled_bytes': scratch_peak_bytes, 'peak_sampled_entries': scratch_peak_entries,
                    'cleanup': scratch_cleanup, 'retained_plus_peak_bytes': total_bytes + scratch_peak_bytes,
                    'enforcement': 'Kernel per-file RLIMIT_FSIZE; aggregate byte and entry sampling at the supervisor poll interval, with explicit stop/reap on observed excess. Aggregate sampling is not a filesystem quota.'},
                'sandbox_policy_sha256': hashlib.sha256(policy.encode()).hexdigest(),
                **{k: bytes(v[:diagnostic_max]).decode('utf-8', errors='replace') for k, v in buffers.items()}}

def recorder_launch(payload):
    """Trusted fixed-PID bootstrap for TeX's observed temporary recorder rename."""
    request = json.loads(payload)
    cwd = local_path(request['cwd'])
    temporary = cwd / ('pdflatex' + str(os.getpid()) + '.fls')
    with temporary.open('xb'):
        pass
    command = request['command']
    policy = command[2]
    for path in [temporary, *([local_path(request['recorder_final'], regular=True)] if request['recorder_final'] else [])]:
        policy += '(allow file-read* (literal ' + json.dumps(str(path)) + '))'
        policy += '(allow file-write* (literal ' + json.dumps(str(path)) + '))'
    command[2] = policy
    os.execve(command[0], command, request['environment'])


def _profile_write_scope(binding):
    scope = admitted_scope(binding)
    task = json.loads((ROOT / binding['task_path']).read_text())
    grants = task['orchestration']['assignments'][binding['assignment']]['fit']['writes']
    if 'control_records/physics' not in grants and 'control_records/physics/tool-profile.json' not in grants:
        raise ConfinementError('profile_write_grant')
    return scope


def prepare_profile(binding):
    """Inspect this host only; no installation, cache extraction or implicit execution."""
    scope = _profile_write_scope(binding)
    tex = Path('/Users/alex.omegapy/texlive/2026')
    poppler = Path('/Users/alex.omegapy/.cache/codex-runtimes/codex-primary-runtime/dependencies/native/poppler/poppler')
    selected = {'python': Path(sys.executable), 'python_runtime_binary': Path(sys.base_prefix).resolve() / 'Resources/Python.app/Contents/MacOS/Python',
                'sandbox': Path('/usr/bin/sandbox-exec'), 'tex_engine': tex / 'bin/universal-darwin/pdflatex',
                'biber': tex / 'bin/universal-darwin/biber', 'renderer_binary': poppler / 'bin/pdftoppm',
                'pdfinfo': poppler / 'bin/pdfinfo', 'pdftotext': poppler / 'bin/pdftotext'}
    cache = None
    if selected['biber'].is_file():
        metadata = ROOT / 'control_records/physics/biber-cache' / digest(selected['biber']) / 'cache.json'
        if metadata.exists():
            cache = json.loads(local_path(metadata, regular=True).read_text())
            verify_biber_cache(cache)
            selected['biber_original'] = selected['biber']
            selected['biber'] = Path(cache['binary']['path'])
            selected['biber_interpreter'] = Path(cache['interpreter']['path'])
    rows, missing = [], []
    for name, path in selected.items():
        if not path.is_file():
            missing.append(name); continue
        rows.append({'name': name, 'selected_path': str(path), 'resolved_path': str(path.resolve()),
                     'sha256': digest(path.resolve())})
    files = []
    kpse = tex / 'bin/universal-darwin/kpsewhich'
    for name in ('pdflatex.fmt', 'texmf.cnf', 'article.cls', 'report.cls', 'biblatex.sty', 'apa.bbx', 'apa.cbx',
                 'csquotes.sty', 'newtxtext.sty', 'newtxmath.sty', 'xurl.sty'):
        args = [str(kpse), '--engine=pdftex', '--format=fmt', name] if name.endswith('.fmt') else [str(kpse), name]
        result = subprocess.run(args, capture_output=True, text=True, timeout=5)
        p = Path(result.stdout.strip())
        if result.returncode or not p.is_file():
            missing.append(name); continue
        files.append({'path': str(p.resolve()), 'sha256': digest(p), 'bytes': p.stat().st_size})
    # Runtime libraries and configuration are trusted inputs; pin actual native libraries.
    for base in (poppler / 'lib',):
        for p in sorted(base.rglob('*')):
            if p.is_file() and not p.is_symlink():
                files.append({'path': str(p), 'sha256': digest(p), 'bytes': p.stat().st_size})
    old = json.loads(PROFILE.read_text()) if PROFILE.exists() else None
    if cache:
        for ref in cache['inventories']:
            path = ROOT / ref['path']
            files.append({'path': str(path), 'sha256': ref['sha256'], 'bytes': path.stat().st_size})
    if cache is None:
        missing.append('prepared_and_verified_biber_cache')
    profile = {'schema_version': 1, 'project': str(ROOT), 'status': 'unqualified', 'dependencies_ready': not missing,
               'missing': missing, 'tools': rows, 'tex_root': str(tex), 'poppler_root': str(poppler),
               'runtime_read_roots': [str(Path(sys.base_prefix).resolve()), str(tex), str(poppler),
                                      '/System/Library', '/usr/lib', '/usr/share/zoneinfo', '/private/var/db/timezone'],
               'packages_formats_and_trusted_config': [{'kind': 'selected_runtime', 'files': files}],
               'limits': MAXIMA, 'limits_status': 'Requested ceilings; actual corpus sufficiency pending production observations.',
               'limits_rationale': 'Six engine and two bibliography passes permit observed reference convergence; a 180 second cumulative per-document deadline, 2 GiB observed RSS threshold and 256 MiB complete staging ceiling bound this nine-document local job. These are chosen local ceilings, not inherited qualification evidence.',
               'biber_cache': cache, 'qualified_runner_sha256': None, 'boundary_evidence': None,
               'qualified_by': binding, 'external_state': 'Read-only detection; no package installation or external cache writes.'}
    if old and old.get('qualified_runner_sha256') == digest(__file__) and old.get('boundary_evidence'):
        evidence = local_path(ROOT / old['boundary_evidence']['path'], regular=True)
        if digest(evidence) == old['boundary_evidence']['sha256'] and json.loads(evidence.read_text()).get('boundary_context_sha256') == boundary_context(profile):
            profile.update(status='boundary_qualified', qualified_runner_sha256=digest(__file__), boundary_evidence=old['boundary_evidence'])
    PROFILE.parent.mkdir(parents=True, exist_ok=True)
    PROFILE.write_text(json.dumps(profile, indent=2) + '\n')
    return profile


def qualify_boundary(binding):
    """One harmless read/write/network check and one timeout on the actual host."""
    scope = _profile_write_scope(binding)
    folder = scope / ('boundary-' + str(time.monotonic_ns())); folder.mkdir(parents=True)
    secret = folder / 'ungranted-read.txt'; secret.write_text('qualification sentinel\n')
    forbidden = folder / 'ungranted-write.txt'; forbidden.write_text('preserve\n')
    slot = folder / 'allowed.txt'; slot.touch()
    script = folder / 'boundary.py'
    script.write_text('''import errno,json,socket,sys\nfrom pathlib import Path\na={}\nfor k,p,m in [('read',sys.argv[1],'r'),('write',sys.argv[2],'w')]:\n try:\n  with open(p,m) as f:\n   f.read() if m=='r' else f.write('unexpected')\n  a[k]=False\n except OSError as e:a[k]=e.errno in (errno.EPERM,errno.EACCES)\ns=socket.socket()\ntry:\n s.connect(('127.0.0.1',9));a['network']=False\nexcept OSError as e:a['network']=e.errno in (errno.EPERM,errno.EACCES)\nfinally:s.close()\nPath(sys.argv[3]).write_text('allowed')\nprint(json.dumps(a))\nsys.exit(0 if all(a.values()) else 2)\n''')
    session = Session(qualification=True, binding=binding)
    row = session.run('python', [str(script), str(secret), str(forbidden), str(slot)], inputs=[script], outputs=[slot], cwd=folder)
    timeout = Session(qualification=True, binding=binding, limits={'total_seconds': 0.5})
    stopped = timeout.run('python', ['-c', 'import time;time.sleep(30)'], inputs=[], outputs=[slot], cwd=folder)
    try:
        denied = json.loads(row.get('stdout', '').strip())
    except ValueError:
        denied = {}
    passed = (row.get('status') == 'passed' and denied == {'read': True, 'write': True, 'network': True}
              and forbidden.read_text() == 'preserve\n' and stopped.get('status') == 'timeout'
              and stopped.get('terminal_reaped_with_wait4') is True and stopped.get('killed_process_group') is True)
    result = {'status': 'passed' if passed else 'failed', 'runner_sha256': digest(__file__), 'owner': binding,
              'boundary_context_sha256': boundary_context(session.profile),
              'boundary': row, 'timeout': stopped, 'limits': MAXIMA,
              'coverage': 'Actual Darwin Python boundary and stop/reap only; Biber, engine, renderer and corpus remain unexercised.'}
    report = folder / 'result.json'; report.write_text(json.dumps(result, indent=2) + '\n')
    profile = json.loads(PROFILE.read_text())
    if passed:
        profile.update(status='boundary_qualified', qualified_runner_sha256=digest(__file__),
                       boundary_evidence={'path': str(report.relative_to(ROOT)), 'sha256': digest(report)})
        PROFILE.write_text(json.dumps(profile, indent=2) + '\n')
    return {'status': result['status'], 'report': str(report.relative_to(ROOT)), 'sha256': digest(report)}


# Native v1 is separate from the retained TeX profile and its historical receipts.
# Profile -> qualification -> run is acyclic. Calibration publishes new leaves.
NATIVE_SELECTION = {'path': 'control_records/physics/runtime-selection-four-module-r7.json',
                    'sha256': 'b0cfa830185c29ed8dc1d610b144b0793acde29faea17a556075d7966e5e4bd3'}
NATIVE_DEFAULTS = {'total_seconds': 300, 'observed_rss_bytes': 4 << 30,
                 'staging_output_bytes': 128 << 20, 'diagnostic_bytes': 65536,
                 'observed_processes': 16, 'staging_entries': 4096}
# Explicit profiles may select the authorized 8 GiB RSS and 2,000,000,000-byte
# staging ceilings. Default limits remain 4 GiB RSS and 128 MiB staging.
NATIVE_MAXIMA = dict(NATIVE_DEFAULTS, observed_rss_bytes=8 << 30,
                     staging_output_bytes=2_000_000_000)
NATIVE_SYSTEM_READS = ['/System/Library', '/usr/lib', '/dev/null', '/dev/random', '/dev/urandom']
NATIVE_RUN_KEYS = 'schema_version kind profile qualification tool argv requested_arguments module_paths environment inputs staging cwd policy policy_sha256 status exit_code elapsed_seconds terminal_reaped descendants_terminal descendant_inventory_unknown observed_processes remaining_processes killed peak_sampled_rss_bytes peak_sampled_processes peak_sampled_staging_bytes stop_reason errors limits stdout stderr'


def native_ref(path):
    from source_records import sha
    path = local_path(path, regular=True)
    return {'path': str(path.relative_to(ROOT)), 'sha256': sha(path)}


def _closed(value, keys, code):
    from source_records import require
    require(isinstance(value, dict) and set(value) == set(keys.split()), code)


def native_profile(reference):
    """Pure validation of a closed, versioned host profile and prepared closure."""
    from source_records import reference as reopen, load_json, require
    p = load_json(reopen(reference))
    _closed(p, 'schema_version kind purpose selection host runner source_records tools limits system_reads lean_paths runtime_inventory', 'native_profile_shape')
    require(type(p['schema_version']) is int and p['schema_version'] == 1 and
            p['kind'] == 'physics_native_profile' and p['purpose'] in ('initial_qualification', 'pilot_calibrated'), 'native_profile_version')
    require(p['selection'] == NATIVE_SELECTION, 'native_runtime_selection')
    selected = load_json(reopen(p['selection']))
    require(p['host'] == {'system': os.uname().sysname, 'release': os.uname().release,
                         'machine': os.uname().machine} and sys.platform == 'darwin', 'native_host_changed')
    require(p['runner'] == native_ref(__file__) and p['source_records'] == native_ref(_SOURCE_RECORDS), 'native_owner_changed')
    require(p['system_reads'] == NATIVE_SYSTEM_READS and p['runtime_inventory'] == selected['prepared_file_inventory'], 'native_runtime_roots')
    _closed(p['limits'], ' '.join(NATIVE_MAXIMA), 'native_limits_shape')
    require(all(type(v) is int and 0 < v <= NATIVE_MAXIMA[k] for k,v in p['limits'].items()), 'native_limit_ceiling')
    require(set(p['tools']) == {'lean','lake','leanchecker','typst','sandbox'}, 'native_tool_set')
    for name, ref in [('lean',selected['lean']['binary']),('lake',selected['lean']['lake']),
                      ('leanchecker',selected['lean']['rechecker']),('typst',selected['typst']['binary'])]:
        require(p['tools'][name] == ref, 'native_tool_selection'); reopen(ref)
    sandbox = p['tools']['sandbox']
    require(set(sandbox) == {'path','sha256'} and sandbox['path'] == '/usr/bin/sandbox-exec'
            and digest(sandbox['path']) == sandbox['sha256'], 'native_sandbox_changed')
    expected = sorted(str(x.relative_to(ROOT)) for x in
                      (ROOT/'aether-flow-ontology/lean/.lake/packages').glob('*/.lake/build/lib/lean') if x.is_dir())
    require(p['lean_paths'] == expected, 'native_package_paths_changed')
    return p


def native_inventory(profile):
    """Authenticate every prepared file/link and reject additions in read subtrees."""
    from source_records import reference, load_json, require, sha
    inventory = load_json(reference(profile['runtime_inventory']))
    require(set(inventory) == {'method','roots','seconds'} and len(inventory['roots']) == 4, 'native_inventory_shape')
    results = []
    for group in inventory['roots']:
        root = local_path(ROOT/group['root']); declared = {}; ordered = hashlib.sha256()
        for shard in group['shards']:
            data = reference({'path':shard['path'],'sha256':shard['sha256']}).read_bytes()
            require(len(data) == shard['bytes'] and len(data) <= 250000, 'native_inventory_shard')
            ordered.update(data)
            for line in data.decode().splitlines():
                # Exact prepared-inventory owner order; paths are project-relative.
                hexdigest, size, kind, raw = line.split('\t')
                name = str(Path(raw).relative_to(group['root']))
                require(name not in declared and not Path(name).is_absolute() and '..' not in Path(name).parts, 'native_inventory_alias')
                declared[name] = (hexdigest, int(size), kind)
        require(ordered.hexdigest() == group['ordered_inventory_sha256'] and len(declared) == group['file_count'], 'native_inventory_digest')
        actual = set(); total = 0
        for directory, dirs, files in os.walk(root, followlinks=False):
            dirs[:] = [d for d in dirs if d not in group['excludes']]
            for name in [*files, *[d for d in dirs if (Path(directory)/d).is_symlink()]]:
                path = Path(directory)/name; rel = str(path.relative_to(root)); actual.add(rel)
                require(rel in declared, 'native_runtime_addition')
                expected, size, kind = declared[rel]
                if path.is_symlink():
                    raw = os.readlink(path).encode(); observed = hashlib.sha256(raw).hexdigest()
                    require(kind == 'symlink' and path.resolve().is_relative_to(root), 'native_runtime_link_escape')
                    observed_size = len(raw)
                else:
                    require(kind == 'file' and path.stat().st_nlink == 1, 'native_runtime_alias')
                    observed = sha(path); observed_size = path.stat().st_size
                require(observed == expected and observed_size == size, 'native_runtime_changed')
                total += size
        require(actual == set(declared) and total == group['bytes'], 'native_runtime_closure')
        results.append({'root':group['root'],'files':len(actual),'bytes':total})
    return results


def create_native_profile(path, binding, *, purpose='initial_qualification', limits=None):
    """Explicit admitted preparation only. No dependency resolution or execution."""
    from source_records import load_json, reference, require
    admitted_scope(binding)
    task = task_record(binding)
    writes = task['orchestration']['assignments'][binding['assignment']]['fit']['writes']
    path = local_path(path)
    require(path.is_relative_to(ROOT/'control_records/physics/native-profiles') and
            any(str(path.relative_to(ROOT)).startswith(w.rstrip('/')+'/') for w in writes), 'native_profile_write_grant')
    selected = load_json(reference(NATIVE_SELECTION))
    tools = {'lean': selected['lean']['binary'], 'lake': selected['lean']['lake'],
             'leanchecker':selected['lean']['rechecker'], 'typst':selected['typst']['binary'],
             'sandbox':{'path':'/usr/bin/sandbox-exec','sha256':digest('/usr/bin/sandbox-exec')}}
    profile = {'schema_version':1, 'kind':'physics_native_profile', 'purpose':purpose,
               'selection':NATIVE_SELECTION,
               'host':{'system':os.uname().sysname,'release':os.uname().release,'machine':os.uname().machine},
               'runner':native_ref(__file__), 'source_records':native_ref(_SOURCE_RECORDS),
               'tools':tools, 'limits':dict(NATIVE_DEFAULTS, **(limits or {})),
               'system_reads':NATIVE_SYSTEM_READS,
               'lean_paths':sorted(str(p.relative_to(ROOT)) for p in (ROOT/'aether-flow-ontology/lean/.lake/packages').glob('*/.lake/build/lib/lean') if p.is_dir()),
               'runtime_inventory':selected['prepared_file_inventory']}
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('x') as stream:
        json.dump(profile, stream, sort_keys=True, indent=2); stream.write('\n')
    ref = native_ref(path); native_profile(ref)
    return ref


class _BSDInfo(ctypes.Structure):
    _fields_ = [(name,ctypes.c_uint32) for name in
                ('flags','status','xstatus','pid','ppid','uid','gid','ruid','rgid','svuid','svgid','reserved')]+[
                    ('comm',ctypes.c_char*16),('name',ctypes.c_char*32)]+[
                    (name,ctypes.c_uint32) for name in ('nfiles','pgid','pjobc','e_tdev','e_tpgid','nice')]+[
                    ('start_sec',ctypes.c_uint64),('start_usec',ctypes.c_uint64)]


def native_processes():
    """PID, parent/group, start identity, state and RSS only; no process arguments."""
    lib = ctypes.CDLL('/usr/lib/libproc.dylib', use_errno=True)
    count = lib.proc_listallpids(None,0)
    if count <= 0 or count > 100000:
        raise ConfinementError('process_inventory_unavailable')
    ids = (ctypes.c_int*(count+256))()
    count = lib.proc_listallpids(ids,ctypes.sizeof(ids))
    result = {}
    for pid in ids[:count]:
        info = _BSDInfo()
        if lib.proc_pidinfo(pid,3,0,ctypes.byref(info),ctypes.sizeof(info)) != ctypes.sizeof(info):
            continue
        result[pid] = {'pid':pid,'ppid':info.ppid,'pgid':info.pgid,'start':[info.start_sec,info.start_usec],
                       'state':info.status,'rss':rss_bytes(pid)}
    return result


def native_owned_snapshot(all_processes, known):
    """Only a currently matching PID/start identity can establish ancestry."""
    owned = {pid for pid,row in known.items()
             if pid in all_processes and all_processes[pid]['start'] == row['start']}
    changed = True
    while changed:
        changed = False
        for pid,row in all_processes.items():
            if row['ppid'] in owned and pid not in owned:
                # A reused formerly owned PID is never newly adopted as a child.
                if pid not in known or row['start'] == known[pid]['start']:
                    owned.add(pid); changed = True
    return {pid:all_processes[pid] for pid in owned}


def validate_native_qualification(qualification, profile_ref, *, consumer=None):
    """Retained owner provenance and exact observed cases, never a pass flag alone."""
    from source_records import reference, load_json, require
    from records_v2 import owner
    qpath=reference(qualification); q=load_json(qpath)
    _closed(q, 'schema_version kind profile runner status checks limits owner', 'native_qualification_shape')
    require(type(q['schema_version']) is int and q['schema_version']==1 and q['kind']=='native_boundary_qualification'
            and q['status']=='passed' and q['profile']==profile_ref and q['runner']==native_ref(__file__), 'native_boundary_unqualified')
    producer=owner(q['owner'],writer_paths=[qualification['path'],profile_ref['path']])
    scope=retained_scope(q['owner']['binding'],q['owner']['admission'])
    require(qpath.is_relative_to(scope) and 'control_records/physics/native-profiles' in producer['fit']['writes'], 'native_qualification_owner')
    expected={'lean_boundary','lean_cancel','lake_boundary','lake_cancel','typst_read','typst_offline_attempt','typst_cancel','typst_version'}
    require(isinstance(q['checks'],dict) and set(q['checks'])==expected, 'native_qualification_coverage')
    for case,ref in q['checks'].items():
        path=reference(ref); require(path.is_relative_to(scope), 'native_qualification_check_owner')
        row=load_json(path)
        _closed(row,NATIVE_RUN_KEYS,'native_qualification_run_shape')
        native_observation_context(row,profile_ref,scope=scope)
        require(row.get('kind')=='native_run' and type(row.get('schema_version')) is int and row['schema_version']==1
                and row.get('profile')==profile_ref and row.get('qualification') is None
                and row.get('terminal_reaped') is True and row.get('descendants_terminal') is True
                and not row.get('errors') and not row.get('descendant_inventory_unknown'), 'native_qualification_run')
        require(row.get('tool')==case.split('_')[0], 'native_qualification_tool')
        # The actual Lean socket EPERM observation qualifies this shared policy.
        # Typst's generic DNS/download failure is only an attempted offline route.
        policy_tokens=re.findall(r'"(?:\\.|[^"\\])*"|[()]|[^()\s]+',row.get('policy',''))
        bare=[t for t in policy_tokens if not t.startswith('"')]
        require('(deny default)' in row.get('policy','') and '(allow default)' not in row['policy']
                and not any(t.startswith('network') or t in ('import','define') for t in bare), 'native_network_policy')
        if case.endswith('_boundary'):
            require(row.get('status')=='passed' and row.get('exit_code')==0
                    and all(label+':' in row.get('stdout','') for label in ('read','write','network','hardlink'))
                    and 'UNEXPECTED_SUCCESS' not in row['stdout'], 'native_qualification_denial')
            require('network:operation not permitted (error code: 1)' in row['stdout'], 'native_socket_denial_missing')
        elif case.endswith('_cancel'):
            require(row.get('status')=='cancelled' and row.get('exit_code')!=0 and row.get('killed'), 'native_qualification_cancel')
            if case=='lake_cancel':
                require(row.get('peak_sampled_processes',0)>=2 and len(row.get('observed_processes',[]))>=2, 'native_lake_children_unobserved')
        elif case=='typst_version':
            require(row.get('status')=='passed' and row.get('exit_code')==0 and 'typst 0.15.1' in row.get('stdout',''), 'native_typst_version')
        else:
            require(row.get('status')=='tool_failure' and row.get('exit_code')!=0, 'native_typst_denial')
            if case=='typst_read':
                require(any(s in row.get('stderr','').lower() for s in ('permission denied','operation not permitted','access denied')), 'native_typst_read_denial')
            else:
                require('failed to download package' in row.get('stderr','').lower(), 'native_typst_offline_attempt_missing')
        for input_ref in row.get('inputs',[]): reference(input_ref)
    if consumer is not None:
        task=task_record(consumer)
        writes=task['orchestration']['assignments'][consumer['assignment']]['fit']['writes']
        protected=[qualification,profile_ref,q['runner'],q['owner']['admission'],*q['checks'].values()]
        require(not any(any(r['path']==w or r['path'].startswith(w.rstrip('/')+'/') for w in writes) for r in protected), 'native_candidate_qualification_write_overlap')
    return q


def native_context(profile,tool,arguments,files,staging,paths,cwd):
    """Pure deterministic command, policy and environment for a native request."""
    from source_records import reference, load_json, require
    arguments=list(arguments)
    require(not any(a.startswith(('--plugin','--load-dynlib','--dynlib','--server','--setup','--lake','--print-prefix')) for a in arguments),'native_untrusted_configuration')
    if tool=='lake':
        require(arguments[:2]==['env','lean'] and not any(x in arguments for x in ('update','build','script','exe','--run')),'native_lake_route')
        # Only the pinned one-command spawn/wait route, with inert configuration.
        # A Lean lakefile can execute hooks inside Lake's fork-capable process.
        import tomllib
        config=cwd/'lakefile.toml';manifest=cwd/'lake-manifest.json'
        require(config in files and manifest in files and not cwd.is_relative_to(staging)
                and not any(p==cwd/'lakefile.lean' for p in files),'native_lake_readonly_configuration')
        parsed=tomllib.loads(config.read_text())
        require(set(parsed)=={'name','version'} and isinstance(parsed['name'],str)
                and re.fullmatch(r'[A-Za-z][A-Za-z0-9_]*',parsed['name'])
                and isinstance(parsed['version'],str) and re.fullmatch(r'[0-9]+\.[0-9]+\.[0-9]+',parsed['version']),'native_lake_minimal_configuration')
        require(json.loads(manifest.read_text())=={'version':'1.2.0','name':parsed['name'],'lakeDir':'.lake',
                'packagesDir':'.lake/packages','packages':[]},'native_lake_empty_manifest')
    if tool=='leanchecker':
        require(len(arguments)==2 and arguments[0]=='--fresh' and re.fullmatch(r'[A-Za-z][A-Za-z0-9_.]*',arguments[1]),'native_recheck_route')
    exe=str(ROOT/profile['tools'][tool]['path'])
    module_dirs={parent for p in paths for f in files if f.is_relative_to(p)
                 for parent in f.parents if parent.is_relative_to(p)}
    runtime = load_json(reference(profile['selection']))
    runtime_roots = [ROOT/runtime['lean']['root'], ROOT/'aether-flow-ontology/lean/.lake/packages',
                     ROOT/runtime['typst']['font_root']]
    policy = '(version 1)(deny default)(deny file-link file-clone)(allow sysctl-read)'
    parents = {parent for p in [*runtime_roots,*files,staging,cwd,Path(exe)] for parent in p.parents}
    for parent in sorted(parents):
        policy += '(allow file-read-metadata (literal '+json.dumps(str(parent))+'))'
    if tool=='lake':
        lean = str(ROOT/profile['tools']['lean']['path'])
        policy += '(allow process-exec (require-all (literal '+json.dumps(exe)+') (process-path "/usr/bin/sandbox-exec")))'
        policy += '(allow process-fork (process-path '+json.dumps(exe)+'))'
        policy += '(allow process-exec (require-all (literal '+json.dumps(lean)+') (process-path '+json.dumps(exe)+')))'
    else:
        policy += '(allow process-exec (literal '+json.dumps(exe)+'))'
    for path in [*runtime_roots, *[Path(p) for p in profile['system_reads'] if Path(p).is_dir()]]:
        policy += '(allow file-read* (subpath '+json.dumps(str(path))+'))'
    for path in sorted((ROOT/'aether-flow-ontology/lean/.lake/packages').glob('*/.git')):
        policy += '(deny file-read* (subpath '+json.dumps(str(path))+'))'
    for path in [Path('/'), cwd, *sorted(module_dirs), *files, Path(exe), *[Path(p) for p in profile['system_reads'] if not Path(p).is_dir()]]:
        policy += '(allow file-read* (literal '+json.dumps(str(path))+'))'
    policy += '(allow file-read* file-write* (subpath '+json.dumps(str(staging))+'))'
    policy += '(allow file-write-data (literal "/dev/null"))'
    # No inherited HOME, search path, loader options, credentials or package cache.
    empty = staging/'empty'
    env = {'PATH':str(ROOT/runtime['lean']['root']/'bin'), 'HOME':str(empty), 'TMPDIR':str(empty),
           'LANG':'en_US.UTF-8', 'LEAN_SYSROOT':str(ROOT/runtime['lean']['root']),
           'LEAN_PATH':os.pathsep.join(str(p) for p in paths+[ROOT/p for p in profile['lean_paths']]),
           'XDG_CACHE_HOME':str(empty), 'XDG_DATA_HOME':str(empty)}
    if tool=='typst':
        require(arguments and arguments[0] in ('compile','eval','query','fonts','--version'), 'native_typst_route')
        if arguments[0]!='--version':
            arguments=[arguments[0],'--ignore-system-fonts','--ignore-embedded-fonts','--font-path',str(ROOT/runtime['typst']['font_root']),
                       '--package-path',str(empty),'--package-cache-path',str(empty),*arguments[1:]]
    command=['/usr/bin/sandbox-exec','-p',policy,exe,*arguments]
    return command,env,policy


def native_observation_context(row,profile_ref,*,reads=None,scope=None):
    """Recompute stored context; its self-reported policy digest is insufficient."""
    from source_records import reference,require
    _closed(row,NATIVE_RUN_KEYS,'native_observation_shape')
    profile=native_profile(profile_ref)
    require(row['profile']==profile_ref and row['tool'] in ('lean','lake','leanchecker','typst'),'native_observation_profile')
    require(row['limits']=='Seatbelt file/network/exec and inherited fork rules; per-file RLIMIT_FSIZE; sampled aggregate RSS/process/output bounds, no aggregate kernel quota.','native_observation_limits')
    require(isinstance(row['requested_arguments'],list) and len(row['requested_arguments'])<=64 and
            all(isinstance(a,str) and len(a)<8192 and '\0' not in a for a in row['requested_arguments']),'native_observation_arguments')
    staging=local_path(ROOT/row['staging']);cwd=local_path(ROOT/row['cwd'])
    files=[reference(r,reads) for r in row['inputs']]
    paths=[local_path(ROOT/p) for p in row['module_paths']]
    require(len(files)<=10000 and len(set(files))==len(files) and len(paths)<=32 and len(set(paths))==len(paths),'native_observation_path_bound')
    require(not any(f.is_relative_to(staging) for f in files),'native_observation_input_write_overlap')
    require(all(any(f.is_relative_to(p) for f in files) for p in paths) and
            not any(p.is_relative_to(staging) or staging.is_relative_to(p) for p in paths),'native_observation_module_roots')
    if scope is not None:
        require(staging.is_relative_to(scope) and staging!=scope and cwd.is_relative_to(scope),'native_observation_owner_scope')
    command,env,policy=native_context(profile,row['tool'],row['requested_arguments'],files,staging,paths,cwd)
    require(row['argv']==command[3:] and row['environment']==env and row['policy']==policy
            and row['policy_sha256']==hashlib.sha256(policy.encode()).hexdigest(),'native_observation_context_changed')
    return profile


def _supervise_native(command, environment, *, cwd, staging, limits, timeout,
                      cancel=None, expect_child=False):
    """Internal process mechanics; the caller supplies its admitted pinned context.

    This function grants no execution authority or qualification. NativeSession
    retains its complete owner, profile, input and command gates. Other trusted
    callers require their own exact admission and qualified context before use.
    The launch timestamp lets the caller retain post-input-check elapsed timing.
    """
    def bounds():
        resource.setrlimit(resource.RLIMIT_FSIZE,(limits['staging_output_bytes'],limits['staging_output_bytes']))
        resource.setrlimit(resource.RLIMIT_CORE,(0,0))
    process=subprocess.Popen(command,cwd=cwd,env=environment,stdin=subprocess.DEVNULL,stdout=subprocess.PIPE,stderr=subprocess.PIPE,
                             start_new_session=True,preexec_fn=bounds)
    launched=time.monotonic(); tracked={}; peak_rss=peak_count=peak_bytes=0; stop=None; errors=[]; killed=[]
    inventory_unknown=False
    selector=selectors.DefaultSelector(); buffers={'stdout':bytearray(),'stderr':bytearray()}; terminal=None
    for stream,name in ((process.stdout,'stdout'),(process.stderr,'stderr')):
        os.set_blocking(stream.fileno(),False); selector.register(stream,selectors.EVENT_READ,name)
    def observe():
        owned=native_owned_snapshot(native_processes(),tracked)
        tracked.update({pid:row for pid,row in owned.items() if pid not in tracked})
        return {pid:row for pid,row in owned.items() if row['state']!=5}
    def kill_child():
        # Popen owns the unreaped direct child. This route needs no inventory.
        # Popen checks its own returncode before signaling; never kill a
        # numeric PID after the original child has already been reaped.
        if process.returncode is None:
            try: process.kill()
            except ProcessLookupError: pass
            except OSError as exc: errors.append({'operation':'kill_direct_child','errno':exc.errno})
    def kill_owned(live):
        for pid,row in live.items():
            if pid==process.pid and process.returncode is not None: continue
            current=native_processes().get(pid)
            if current and current['start']==row['start']:
                try: os.kill(pid,signal.SIGKILL); killed.append({'pid':pid,'start':row['start']})
                except ProcessLookupError: pass
                except OSError as exc: errors.append({'operation':'kill_owned','errno':exc.errno})
    try:
        # Before the first wait/poll, the direct child's PID cannot be reused.
        initial_process=native_processes().get(process.pid)
        if initial_process is None:
            raise ConfinementError('original_process_identity_unavailable')
        tracked[process.pid]=initial_process
        while True:
            live=observe(); process.poll()
            peak_count=max(peak_count,len(live)); current_rss=sum(r['rss'] or 0 for r in live.values()); peak_rss=max(peak_rss,current_rss)
            usage=scratch_usage(staging,entry_limit=limits['staging_entries']); peak_bytes=max(peak_bytes,usage['bytes'])
            elapsed=time.monotonic()-launched
            if cancel is not None and cancel.is_set(): stop=stop or 'cancelled'
            if elapsed>=timeout: stop=stop or 'timeout'
            if peak_count>limits['observed_processes']: stop=stop or 'process_limit'
            if peak_rss>limits['observed_rss_bytes']: stop=stop or 'memory_limit'
            if peak_bytes>limits['staging_output_bytes']: stop=stop or 'staging_limit'
            if any(r['rss'] is None for r in live.values()) and elapsed>0.1: stop=stop or 'rss_unavailable'
            if process.returncode is not None and any(pid!=process.pid for pid in live): stop=stop or 'surviving_descendants'
            if stop:
                kill_owned(live)
                if terminal is None: terminal=time.monotonic()+2
            for key,_ in selector.select(0.01):
                chunk=os.read(key.fileobj.fileno(),65536)
                if not chunk: selector.unregister(key.fileobj); continue
                left=limits['diagnostic_bytes']-len(buffers[key.data]);buffers[key.data].extend(chunk[:max(0,left)])
                if len(chunk)>left: stop=stop or 'diagnostic_limit'
            if process.returncode is not None and not live and not selector.get_map(): break
            if terminal is not None and time.monotonic()>=terminal: break
    except BaseException as exc:
        stop=stop or 'supervisor_error';errors.append({'operation':'monitor','type':type(exc).__name__,'message':str(exc)[:500]})
        inventory_unknown=True
        kill_child()
        try: kill_owned(observe()); inventory_unknown=False
        except (OSError,ValueError) as cleanup:
            errors.append({'operation':'descendant_cleanup','type':type(cleanup).__name__,'message':str(cleanup)[:500]})
    finally:
        if process.returncode is None:
            kill_child()
        try: process.wait(timeout=2)
        except subprocess.TimeoutExpired: errors.append({'operation':'wait','code':'owned_process_blocked'})
        selector.close(); process.stdout.close(); process.stderr.close()
    try: remaining=observe()
    except (OSError,ValueError) as exc:
        inventory_unknown=True; remaining={}
        errors.append({'operation':'final_inventory','type':type(exc).__name__,'message':str(exc)[:500]})
    if expect_child and not any(pid!=process.pid for pid in tracked):
        # Sampling cannot certify a child which exited/reparented before
        # its first identity observation. Never infer emptiness from that.
        inventory_unknown=True
        errors.append({'operation':'lake_child_coverage','code':'child_identity_never_observed'})
    status='blocked_owned_process' if inventory_unknown or remaining or process.returncode is None else (stop or ('passed' if process.returncode==0 else 'tool_failure'))
    return {
        'status': status,
        'exit_code': process.returncode,
        'terminal_reaped': process.returncode is not None,
        'descendants_terminal': not remaining and (not inventory_unknown),
        'descendant_inventory_unknown': inventory_unknown,
        'observed_processes': list(tracked.values()),
        'remaining_processes': list(remaining.values()),
        'killed': killed,
        'peak_sampled_rss_bytes': peak_rss,
        'peak_sampled_processes': peak_count,
        'peak_sampled_staging_bytes': peak_bytes,
        'stop_reason': stop,
        'errors': errors,
        **{key: bytes(value).decode('utf-8', errors='replace') for key, value in buffers.items()}}, launched


class NativeSession:
    """Admitted native execution. RSS, count and aggregate bytes are sampled bounds.

    Seatbelt enforces file/network/exec restrictions and inherited fork policy.
    RLIMIT_FSIZE caps each output file. PID/start observations and group ownership
    bound cleanup; this does not claim a kernel process-tree or aggregate quota.
    """
    def __init__(self, profile, *, binding, qualification=None):
        from source_records import reference, load_json, require
        self.binding = dict(binding); self.scope = admitted_scope(binding)
        self.profile_ref = profile; self.profile = native_profile(profile)
        self.inventory = native_inventory(self.profile)
        self.qualification = qualification
        if qualification is None:
            task = task_record(binding)
            grants = task['orchestration']['assignments'][binding['assignment']]['fit']['writes']
            require('control_records/physics/native-profiles' in grants, 'native_qualification_authority')
        else:
            validate_native_qualification(qualification,profile,consumer=binding)
        self.started = time.monotonic()

    def run(self, tool, arguments, *, inputs, staging, module_paths=(), cwd=None, cancel=None, timeout=None):
        from source_records import reference, load_json, require, sha
        require(tool in {'lean','lake','leanchecker','typst'}, 'native_tool_not_selected')
        require(isinstance(arguments,list) and len(arguments)<=64 and all(isinstance(a,str) and len(a)<8192 and '\0' not in a for a in arguments), 'native_arguments')
        scope = admitted_scope(self.binding)
        require(scope == self.scope, 'native_owner_scope_changed')
        require(native_profile(self.profile_ref) == self.profile, 'native_profile_changed')
        staging = local_path(staging)
        require(staging.is_relative_to(scope) and staging.is_dir() and staging != scope, 'native_staging_scope')
        scratch_usage(staging,entry_limit=self.profile['limits']['staging_entries'])
        cwd = staging if cwd is None else local_path(cwd)
        require(cwd.is_relative_to(scope) and cwd.is_dir(), 'native_cwd_scope')
        task = task_record(self.binding)
        reads = task['orchestration']['assignments'][self.binding['assignment']]['fit']['reads']
        files = [reference(r,reads) for r in inputs]
        require(len(files)<=10000 and len(set(files))==len(files), 'native_input_count_or_alias')
        # Never include a mutable candidate subtree as an unbounded read/search grant.
        paths = [local_path(p) for p in module_paths]
        require(len(paths)<=32 and len(set(paths))==len(paths) and
                all(p.is_dir() and any(f.is_relative_to(p) for f in files) for p in paths), 'native_module_path')
        require(not any(p.is_relative_to(staging) or staging.is_relative_to(p) for p in paths), 'native_module_write_overlap')
        initial = {str(p):sha(p) for p in files}
        require(not any(p.is_relative_to(staging) for p in files), 'native_input_write_overlap')
        require(not any(a.startswith(('--plugin','--load-dynlib','--dynlib','--server','--setup','--lake','--print-prefix')) for a in arguments), 'native_untrusted_configuration')
        if tool == 'lake':
            require(arguments[:2]==['env','lean'] and not any(x in arguments for x in ('update','build','script','exe','--run')), 'native_lake_route')
        if tool == 'leanchecker':
            require(len(arguments)==2 and arguments[0]=='--fresh' and re.fullmatch(r'[A-Za-z][A-Za-z0-9_.]*',arguments[1]), 'native_recheck_route')
        profile = self.profile; limits = profile['limits']; exe = str(ROOT/profile['tools'][tool]['path'])
        for row in profile['tools'].values():
            require(sha(row['path'] if row['path'].startswith('/') else ROOT/row['path'])==row['sha256'], 'native_tool_changed')
        maximum = limits['total_seconds'] if timeout is None else timeout
        require(type(maximum) in (int,float) and 0 < maximum <= limits['total_seconds'], 'native_timeout')
        empty=staging/'empty';empty.mkdir(exist_ok=True)
        require(not any(empty.iterdir()),'native_empty_config')
        requested_arguments=list(arguments)
        command,env,policy=native_context(profile,tool,arguments,files,staging,paths,cwd)
        observation, launched = _supervise_native(
            command, env, cwd=cwd, staging=staging, limits=limits,
            timeout=maximum, cancel=cancel, expect_child=tool=='lake')
        post={str(p):sha(local_path(p,regular=True)) for p in files}
        require(initial==post, 'native_input_changed_during_run')
        return {
            'schema_version': 1,
            'kind': 'native_run',
            'profile': self.profile_ref,
            'qualification': self.qualification,
            'tool': tool,
            'argv': command[3:],
            'requested_arguments': requested_arguments,
            'module_paths': [str(p.relative_to(ROOT)) for p in paths],
            'environment': env,
            'inputs': inputs,
            'staging': str(staging.relative_to(ROOT)),
            'cwd': str(cwd.relative_to(ROOT)),
            'policy': policy,
            'policy_sha256': hashlib.sha256(policy.encode()).hexdigest(),
            'elapsed_seconds': time.monotonic() - launched,
            'limits': 'Seatbelt file/network/exec and inherited fork rules; per-file RLIMIT_FSIZE; sampled aggregate RSS/process/output bounds, no aggregate kernel quota.',
            **observation}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('operation', choices=('profile', 'qualify', 'check'))
    p.add_argument('--binding-json', required=True)
    args = p.parse_args(); binding = json.loads(args.binding_json)
    try:
        if args.operation == 'profile':
            profile = prepare_profile(binding)
            result = {'status': profile['status'], 'dependencies_ready': profile['dependencies_ready'], 'missing': profile['missing']}
        elif args.operation == 'qualify':
            result = qualify_boundary(binding)
        else:
            Session(binding=binding); result = {'status': 'boundary_qualified_and_dependencies_ready'}
    except (OSError, ValueError, KeyError, TypeError) as exc:
        result = {'status': 'blocked', 'code': str(exc)}
    print(json.dumps(result))
    return 78 if result['status'] in ('blocked', 'failed') else 0

if __name__ == '__main__':
    if len(sys.argv) == 3 and sys.argv[1] == '_recorder_launch':
        recorder_launch(sys.argv[2])
    else:
        raise SystemExit(main())
