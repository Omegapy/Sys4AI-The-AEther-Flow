"""Exercise the live runner with a virtual clock and fake owned process."""

from types import SimpleNamespace
from unittest.mock import patch


def run_case(runner, work, reap_after):
    now = 0
    first_signal = None
    waits = []

    class Stream:
        def __init__(self, fd):
            self.fd = fd

        def fileno(self):
            return self.fd

        def close(self):
            pass

    class Process:
        pid = 50141
        returncode = None
        stdout = Stream(10)
        stderr = Stream(11)

        def poll(self):
            if (first_signal is not None and reap_after is not None
                    and now - first_signal >= reap_after):
                self.returncode = -9
            return self.returncode

        def kill(self):
            record_signal(self.pid, 9)

        def wait(self, timeout):
            nonlocal now
            waits.append(timeout)
            if self.poll() is None:
                now += timeout
                if self.poll() is None:
                    raise runner.subprocess.TimeoutExpired("virtual process", timeout)

    class Selector:
        def __init__(self):
            self.streams = {}

        def register(self, fileobj, events, data):
            self.streams[fileobj] = SimpleNamespace(fileobj=fileobj, data=data)

        def unregister(self, fileobj):
            self.streams.pop(fileobj)

        def select(self, timeout):
            nonlocal now
            now += 1
            return [(item, 1) for item in self.streams.values()]

        def get_map(self):
            return self.streams

        def close(self):
            pass

    process = Process()

    def record_signal(pid, sig):
        nonlocal first_signal
        assert pid == process.pid and sig == 9
        if first_signal is None:
            first_signal = now

    def processes():
        if process.poll() is not None:
            return {}
        return {process.pid: {"pid": process.pid, "ppid": 1, "start": [7, 1],
                              "pgid": process.pid, "state": 1, "rss": 1}}

    simulated = {
        "time": SimpleNamespace(monotonic=lambda: now),
        "native_processes": processes,
        "scratch_usage": lambda *_args, **_kwargs: {"bytes": 0},
        "subprocess": SimpleNamespace(Popen=lambda *_args, **_kwargs: process,
                                     DEVNULL=-3, PIPE=-1,
                                     TimeoutExpired=runner.subprocess.TimeoutExpired),
        "os": SimpleNamespace(kill=record_signal, read=lambda *_: b"",
                              set_blocking=lambda *_: None),
        "selectors": SimpleNamespace(DefaultSelector=Selector, EVENT_READ=1),
    }
    with patch.multiple(runner, **simulated):
        result, launched = runner._supervise_native(
            ["virtual process"], {}, cwd=work, staging=work,
            limits=runner.NATIVE_DEFAULTS, timeout=60,
        )
    assert launched == 0 and len(waits) == 1
    if reap_after is None:
        assert result["errors"] == [{"operation": "wait", "code": "owned_process_blocked"}]
    return {"reported_state": result["status"], "reaped": result["terminal_reaped"],
            "first_signal_seconds": first_signal,
            "after_signal_seconds": now - first_signal,
            "final_wait_allowance_seconds": waits}
