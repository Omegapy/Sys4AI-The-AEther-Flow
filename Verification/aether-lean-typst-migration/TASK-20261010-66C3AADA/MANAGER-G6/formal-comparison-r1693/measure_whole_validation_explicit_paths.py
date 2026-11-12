"""Measure the staged whole validator on the genuine retained timeout input."""

import importlib.util
import json
from pathlib import Path
import resource
import signal
import sys
import threading
import time

from task_operations import MANAGER, ROOT, TASK, encoded, keep, read, ref


STAGE = Path(__file__).resolve().parent
LIVE = {"path": "tools/physics/formal_check.py",
        "sha256": "ce97f4c83ede6f427bb01f13e1c94817ef74efa27fc796787bef1fbde440ac17"}
CANDIDATE_SHA = "3dbe6d3710fae24ff936c04cd5bbafc38be2629f775ceb4d79723e9165c87844"
TASK_SHA = "0293c91c6d4f98169c1847ebed5319f446d5eb14a4e7e36df58bbf88c036bb81"
FAILED = {
    "path": "Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/work/G6-FOUNDATIONS-IMPL/public-proof-r1693/decomposition-theorems/failure.json",
    "sha256": "cfcd10f219911b39e39a8c8f7774724eb39b5ebaceabac0b65650dd3630f5459",
}
MEMORY_LIMIT = 4294967296
WALL_LIMIT = 300


def peak_rss():
    measured = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    return measured if sys.platform == "darwin" else 1024 * measured


def stop(signum, _frame):
    raise TimeoutError("300-second validation bound" if signum == signal.SIGALRM else "4 GiB memory bound")


def watch_memory(finished):
    import os
    while not finished.wait(0.05):
        if peak_rss() > MEMORY_LIMIT:
            os.kill(os.getpid(), signal.SIGUSR1)
            return


def load_module(name, path):
    specification = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(specification)
    specification.loader.exec_module(module)
    return module


def main():
    installed = load_module("actual_installed_formal_authenticator", ROOT / LIVE["path"])
    assert ref(installed.__file__) == LIVE
    assert ref(TASK)["sha256"] == TASK_SHA
    source = ref(STAGE / "formal_check.py")
    assert source["sha256"] == CANDIDATE_SHA
    candidate = load_module("staged_formal_comparison", ROOT / source["path"])
    # The benchmark reads the genuine R13 evidence with the actual installed
    # R13 environment authenticator. The staged implementation is not installed
    # and no changed adapter is passed off as the pinned environment.
    candidate._environment = installed._environment
    failure = json.loads(read(FAILED))
    assert failure["actual_public_return_before_failure"] is None
    original_attempt = failure["retained_unaccepted_attempt"]
    assert original_attempt["sha256"] == "15d0c8c8f327ba30ef21aa228f4fdb46cb2831f1d883e99ce637ee184548f8ce"
    original_bytes = read(original_attempt)
    payload = json.loads(original_bytes)
    assert len(payload["exports"]) == 4
    compare = candidate._compare_environment
    raw_export = candidate._raw_export
    comparison_times = []
    raw_calls = []

    def observed_comparison(*args):
        started = time.monotonic()
        outcome = compare(*args)
        comparison_times.append(time.monotonic() - started)
        return outcome

    def observed_raw_export(*args, **kwargs):
        started = time.monotonic()
        outcome = raw_export(*args, **kwargs)
        raw_calls.append({"reference": args[0], "elapsed": time.monotonic() - started})
        return outcome

    candidate._compare_environment = observed_comparison
    candidate._raw_export = observed_raw_export
    print(json.dumps({"status": "started_read_only_whole_acceptance_validation", "record": original_attempt}), flush=True)
    signal.signal(signal.SIGALRM, stop)
    signal.signal(signal.SIGUSR1, stop)
    finished = threading.Event()
    monitor = threading.Thread(target=watch_memory, args=(finished,), daemon=True)
    monitor.start()
    began = time.monotonic()
    signal.setitimer(signal.ITIMER_REAL, WALL_LIMIT)
    outcome = None
    error = None
    try:
        outcome = candidate.validate_record(original_attempt)
    except Exception as exc:
        import traceback
        error = {"type": type(exc).__name__, "detail": str(exc), "traceback": traceback.format_exc()}
    finally:
        elapsed = time.monotonic() - began
        signal.setitimer(signal.ITIMER_REAL, 0)
        finished.set()
        monitor.join()
    assert ref(TASK)["sha256"] == TASK_SHA and ref(installed.__file__) == LIVE
    assert read(original_attempt) == original_bytes
    for declaration in payload["exports"]:
        read(declaration)
    peak = peak_rss()
    passing = (error is None and outcome["status"] == "current" and outcome["record"] == original_attempt
               and elapsed < WALL_LIMIT and peak <= MEMORY_LIMIT
               and len(comparison_times) == 1 and len(raw_calls) == 10)
    observation = keep("formal-comparison-r1693/whole-decomposition-validation.json", encoded({
        "kind": "isolated_candidate_whole_acceptance_validation_benchmark",
        "status": "passed" if passing else "refused_or_incomplete",
        "installed_environment_authenticator": LIVE,
        "staged_validator": source,
        "actual_original_timeout": FAILED,
        "actual_retained_input": original_attempt,
        "task": ref(TASK),
        "elapsed_seconds": elapsed,
        "wall_bound_seconds": WALL_LIMIT,
        "peak_rss_bytes": peak,
        "memory_bound_bytes": MEMORY_LIMIT,
        "full_pair_comparison_seconds": comparison_times,
        "authenticated_raw_export_calls": raw_calls,
        "actual_validation_return": outcome,
        "error": error,
        "live_publication_performed": False,
        "evidence_scope": "Diagnostic staged comparison logic with actual installed R13 authentication. Current public acceptance still requires installed reviewed adapter, exact affected environment decisions and the assigned originating implementer's own genuine public call.",
    }))
    print(json.dumps({"status": "passed" if passing else "failed", "elapsed_seconds": elapsed,
                      "comparison_times": comparison_times, "raw_calls": len(raw_calls),
                      "peak_rss_bytes": peak, "benchmark": observation,
                      "error": error}), flush=True)
    return 0 if passing else 1


if __name__ == "__main__":
    sys.exit(main())
