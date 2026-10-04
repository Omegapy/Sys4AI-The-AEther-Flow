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
import selectors
import signal
import stat
import subprocess
import sys
import time
import traceback

ROOT = Path(__file__).resolve().parents[2]
WORK = ROOT / 'Verification/mathematics-initialization/TASK-20260928-721B2517/work/PDF_WORKER'
MAXIMA = {'engine_passes': 5, 'total_seconds': 60, 'observed_rss_bytes': 1 << 30,
          'staging_output_bytes': 128 << 20}
POLL_SECONDS = 0.005

class ConfinementError(ValueError):
    pass

def local_path(value, *, regular=False):
    if '..' in Path(value).parts:
        raise ConfinementError('traversal')
    path = Path(os.path.abspath(value))
    if not path.is_relative_to(ROOT):
        raise ConfinementError('outside_project')
    current = ROOT
    for part in path.relative_to(ROOT).parts:
        current /= part
        if current.is_symlink():
            raise ConfinementError('symlink')
    if regular and (not stat.S_ISREG(path.stat().st_mode) or path.stat().st_nlink != 1):
        raise ConfinementError('not_regular_or_alias')
    return path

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

def _scope_from_record(binding, task, *, writing):
    required = {'task_path', 'assignment', 'actor', 'execution', 'generation'}
    if not isinstance(binding, dict) or set(binding) != required:
        raise ConfinementError('scope_binding')
    orchestration = task['orchestration']
    assignment = orchestration['assignments'].get(binding['assignment'])
    if (not assignment or (writing and assignment['state'] != 'active')
            or assignment['native_id'] != binding['actor']
            or orchestration['execution_id'] != binding['execution']
            or orchestration['generation'] != binding['generation']
            or assignment['generation'] != binding['generation']):
        raise ConfinementError('scope_lease')
    # An exact namespace grant is required; broad parent grants do not imply it.
    candidates = [Path(binding['task_path']).parent / 'artifacts/orchestration/work' / binding['assignment'],
                  Path('Verification/mathematics-initialization') / task['task_id'] / 'work' / binding['assignment']]
    permitted = [p for p in candidates if str(p) in assignment['fit']['writes']]
    if len(permitted) != 1:
        raise ConfinementError('scope_write_grant')
    return local_path(ROOT / permitted[0])

def admitted_scope(binding):
    """Current cooperative-v1 write lease; not authenticated OS actor ownership."""
    task_path = local_path(ROOT / binding['task_path'], regular=True)
    if task_path.name != 'task.json' or not task_path.is_relative_to(ROOT / 'Tasks'):
        raise ConfinementError('scope_task')
    return _scope_from_record(binding, json.loads(task_path.read_text()), writing=True)

def retained_scope(binding, admission=None):
    """Read provenance after completion, including a captured historical generation."""
    current = local_path(ROOT / binding['task_path'], regular=True)
    if current.name != 'task.json' or not current.is_relative_to(ROOT / 'Tasks'):
        raise ConfinementError('scope_task')
    task = json.loads(current.read_text())
    if admission is None:
        return _scope_from_record(binding, task, writing=False)
    saved = local_path(ROOT / admission['path'], regular=True)
    if digest(saved) != admission['sha256']:
        raise ConfinementError('owner_admission_changed')
    historical = json.loads(saved.read_text())
    if historical['task_id'] != task['task_id']:
        raise ConfinementError('owner_admission_task')
    scope = _scope_from_record(binding, historical, writing=True)
    if not saved.is_relative_to(scope):
        raise ConfinementError('owner_admission_namespace')
    return scope

class Session:
    """One trusted document budget across engine, bibliography and renderer calls."""
    def __init__(self, *, qualification=False, limits=None, binding=None):
        self.profile = json.loads(local_path(ROOT / 'control_records/mathematics/tool-profile.json', regular=True).read_text())
        self.qualification = qualification
        self.binding = dict(binding) if binding is not None else None
        self.output_root = admitted_scope(self.binding) if self.binding is not None else (WORK if qualification else ROOT / 'build/mathematics')
        self.limits = dict(MAXIMA)
        for key, value in (limits or {}).items():
            if key not in MAXIMA or not isinstance(value, (int, float)) or not 0 < value <= MAXIMA[key]:
                raise ConfinementError('limit_outside_approved_maximum')
            self.limits[key] = value
        self.started = time.monotonic()
        self.passes = 0
        self.job_cwd = None
        self.inputs = set()
        self.diagnostics_bytes = 0
        self.tools = {v['name']: v for v in self.profile['tools']}
        if not qualification and self.profile['status'] != 'qualified':
            raise ConfinementError('MATH_CONFINEMENT_UNQUALIFIED')
        if not qualification and self.profile.get('qualified_runner_sha256') != digest(__file__):
            raise ConfinementError('qualified_runner_changed')
        if sys.platform != 'darwin' or rss_bytes(os.getpid()) is None:
            raise ConfinementError('rss_or_darwin_unavailable')
        for row in self.profile['tools']:
            verify_tool_pin(row)
        for group in self.profile['packages_formats_and_trusted_config']:
            for row in group['files']:
                if digest(row['path']) != row['sha256']:
                    raise ConfinementError('runtime_config_or_package_changed')

    def run(self, tool, arguments, *, inputs, outputs, cwd, cancel=None):
        if tool not in {'python', 'tex_engine', 'bibtex', 'renderer_binary', 'pdfinfo', 'pdftotext'}:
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
        cache_root = cwd / 'tex-cache'
        if tool == 'tex_engine':
            for relative in ['', 'luatex-cache/generic', 'luatex-cache/generic/fonts/otf', 'luatex-cache/generic/fonts/tfm']:
                local_path(cache_root / relative).mkdir(parents=True, exist_ok=True)
            cache_probe = cache_root / 'm_t_x_t_e_s_t.tmp'
            cache_probe.touch(exist_ok=True)
            writes.append(local_path(cache_probe, regular=True))
            for path in cache_root.rglob('*'):
                if path.is_symlink() or (path.is_file() and path != cache_probe):
                    raise ConfinementError('undeclared_cache_content')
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
            arguments = ['--no-shell-escape', '--fmt=lualatex',
                         '--interaction=nonstopmode', '--halt-on-error', '--file-line-error', '--recorder', *arguments]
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
                    - self.diagnostics_bytes - 2 * diagnostic_max) // (len(writes) + int(recorder))
        if per_file <= 0 or any(p.stat().st_size > per_file for p in writes):
            raise ConfinementError('staging_size')
        exe = self.tools[tool]['selected_path']
        if tool == 'renderer_binary':
            exe = self.tools[tool]['resolved_path']
        runtime_roots = [Path(self.tools['python']['resolved_path']).parent.parent, ROOT / '.venv',
                         Path(self.tools['tex_engine']['resolved_path']).parents[2],
                         Path(self.tools['renderer_binary']['resolved_path']).parent.parent,
                         Path('/System/Library'), Path('/usr/lib'), Path('/usr/share/zoneinfo'),
                         Path('/private/var/db/timezone')]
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
        if cache_probe is not None:
            policy += '(allow file-write-data (literal ' + json.dumps(str(cache_root)) + '))'
            policy += '(allow file-write* (literal ' + json.dumps(str(cache_probe)) + '))'
            policy += '(allow file-read* (subpath ' + json.dumps(str(cache_root)) + '))'
        empty = cwd / 'empty-config'
        empty.mkdir(exist_ok=True)
        local_path(empty)
        if any(empty.iterdir()):
            raise ConfinementError('configuration_not_empty')
        env = {'PATH': '/usr/bin:/bin', 'LANG': 'C' if tool == 'tex_engine' else 'en_US.UTF-8', 'PYTHONDONTWRITEBYTECODE': '1',
               'TMPDIR': str(empty), 'TEXMFHOME': str(empty), 'TEXMFCONFIG': str(empty),
               'TEXMFCNF': str(runtime_roots[2]) + ':' + str(runtime_roots[2] / 'texmf-dist/web2c'),
               'TEXMFVAR': str(runtime_roots[2] / 'texmf-var'), 'openin_any': 'p', 'openout_any': 'p',
               'TEXMFOUTPUT': str(cwd),
               'shell_escape': 'f'}
        if cache_probe is not None:
            env['TEXMFCACHE'] = str(cache_root)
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
        recorder_path = cwd / ('lualatex' + str(process.pid) + '.fls') if recorder else None
        if recorder:
            for path in [recorder_path, *finals]:
                policy += '(allow file-read* (literal ' + json.dumps(str(path)) + '))'
                policy += '(allow file-write* (literal ' + json.dumps(str(path)) + '))'
            command[2] = policy
        if self.qualification:
            (WORK / ('process-launch-' + str(process.pid) + '-' + str(time.monotonic_ns()) + '.json')).write_text(json.dumps({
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
        retained_outputs = [*[p for p in writes if p != cache_probe or p.exists()], *([recorder_path] if recorder_path is not None and recorder_path.exists() else [])]
        for path in retained_outputs:
            local_path(path, regular=True)
        self.diagnostics_bytes += sum(len(v) for v in buffers.values())
        staged = [local_path(p, regular=True) for p in cwd.rglob('*') if p.is_file() or p.is_symlink()]
        total_bytes = input_bytes + sum(p.stat().st_size for p in staged) + self.diagnostics_bytes
        if total_bytes > self.limits['staging_output_bytes']:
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
                'engine_passes': self.passes, 'per_output_file_bytes': per_file,
                'session_diagnostics_bytes': self.diagnostics_bytes,
                'session_job_cwd': str(self.job_cwd),
                'recorder_temporary_path': None if recorder_path is None else str(recorder_path),
                'recorder_slot_count': int(recorder),
                'staging_and_diagnostics_bytes': total_bytes, 'sandbox_policy_sha256': hashlib.sha256(policy.encode()).hexdigest(),
                **{k: bytes(v[:diagnostic_max]).decode('utf-8', errors='replace') for k, v in buffers.items()}}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('operation', choices=('check', 'run'))
    parser.add_argument('--command-json')
    args = parser.parse_args()
    try:
        Session()
    except (ConfinementError, OSError, ValueError) as exc:
        print(json.dumps({'status': 'blocked', 'executed': False, 'code': str(exc)}))
        return 78
    print(json.dumps({'status': 'qualified' if args.operation == 'check' else 'blocked',
                      'executed': False, 'code': 'USE_DECLARED_DOCUMENT_DRIVER'}))
    return 0 if args.operation == 'check' else 78

def recorder_launch(payload):
    """Trusted fixed-PID bootstrap for TeX's observed temporary recorder rename."""
    request = json.loads(payload)
    cwd = local_path(request['cwd'])
    temporary = cwd / ('lualatex' + str(os.getpid()) + '.fls')
    with temporary.open('xb'):
        pass
    command = request['command']
    policy = command[2]
    for path in [temporary, *([local_path(request['recorder_final'], regular=True)] if request['recorder_final'] else [])]:
        policy += '(allow file-read* (literal ' + json.dumps(str(path)) + '))'
        policy += '(allow file-write* (literal ' + json.dumps(str(path)) + '))'
    command[2] = policy
    os.execve(command[0], command, request['environment'])

if __name__ == '__main__':
    if len(sys.argv) == 3 and sys.argv[1] == '_recorder_launch':
        recorder_launch(sys.argv[2])
    else:
        raise SystemExit(main())
