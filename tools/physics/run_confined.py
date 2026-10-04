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
_SOURCE_RECORDS_SHA256 = 'dcbcc467719ac69506892c0c53aa949e99f2015e1bea3e81d67763c280c3a616'
if hashlib.sha256(_SOURCE_RECORDS.read_bytes()).hexdigest() != _SOURCE_RECORDS_SHA256:
    raise RuntimeError('source_records_version_changed')
if 'source_records' in sys.modules and Path(sys.modules['source_records'].__file__).resolve() != _SOURCE_RECORDS:
    raise RuntimeError('source_records_origin_changed')
sys.path.insert(0, str(_SOURCE_RECORDS.parent))
from source_records import ROOT, local_path, admitted_scope, retained_scope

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
