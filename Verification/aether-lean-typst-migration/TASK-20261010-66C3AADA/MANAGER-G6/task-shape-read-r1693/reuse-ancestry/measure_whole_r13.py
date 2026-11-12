"""Measure exact R13 validation with the staged selected Task reader."""

import argparse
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
READER_SHA = "961f68cb4e558d8d966572c137b588cdfd1e6b6a56dc2c8f8c513414328015da"
LIVE_READER = {"path": ".agents/skills/collaborate/scripts/collaboration_task.py",
               "sha256": "0c021fc85d272992e447f81d82c99f1b3ab9b9831bc7fe4234b81f39bc6e6f2f"}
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
    raise TimeoutError("Public 300-second bound after observed producer setup" if signum == signal.SIGALRM else "4 GiB memory bound")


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
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--task-sha256", required=True)
    parser.add_argument("--revision", required=True, type=int)
    options = parser.parse_args()
    head = ref(TASK)
    assert head["sha256"] == options.task_sha256 and json.loads(read(head))["revision"] == options.revision
    installed = load_module("actual_installed_formal_authenticator", ROOT / LIVE["path"])
    assert ref(installed.__file__) == LIVE
    source = ref(STAGE / "collaboration_task.py")
    assert source["sha256"] == READER_SHA and ref(LIVE_READER["path"]) == LIVE_READER
    reader = load_module("collaboration_task", ROOT / source["path"])
    # Only this isolated diagnostic interpreter uses the candidate reader.
    # The reader still loads the actual exact pinned Task owner. The formal
    # adapter and its exact R13 environment, proof and review pins are unchanged.
    sys.modules["collaboration_task"] = reader
    provider = reader.task_module(ROOT)
    assert provider._collaboration_profile == "current"
    candidate = installed
    failure = json.loads(read(FAILED))
    assert failure["actual_public_return_before_failure"] is None
    original_attempt = failure["retained_unaccepted_attempt"]
    assert original_attempt["sha256"] == "15d0c8c8f327ba30ef21aa228f4fdb46cb2831f1d883e99ce637ee184548f8ce"
    original_bytes = read(original_attempt)
    payload = json.loads(original_bytes)
    assert len(payload["exports"]) == 4
    operation = json.loads(read(failure["packet"]))
    timing_ref = ref(STAGE / "original-public-producer-timing.json")
    timing = json.loads(read(timing_ref))
    producer = timing["worst_total_driver_setup_through_write_seconds"]
    assert 0 < producer < 20
    validation_budget = WALL_LIMIT - producer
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
    signal.setitimer(signal.ITIMER_REAL, validation_budget)
    outcome = None
    error = None
    validation_elapsed = None
    post_elapsed = None
    try:
        outcome = candidate.validate_record(original_attempt)
        validation_elapsed = time.monotonic() - began
        from source_records import admitted_scope, reference
        checked_after = time.monotonic()
        for protected in [*operation["preimages"], head, LIVE, original_attempt]:
            reference(protected)
        binding = payload["admission"]["binding"]
        assert admitted_scope(binding) == ROOT / Path(original_attempt["path"]).parent.parent
        post_elapsed = time.monotonic() - checked_after
    except Exception as exc:
        import traceback
        error = {"type": type(exc).__name__, "detail": str(exc), "traceback": traceback.format_exc()}
    finally:
        elapsed = time.monotonic() - began
        signal.setitimer(signal.ITIMER_REAL, 0)
        finished.set()
        monitor.join()
    assert ref(TASK) == head and ref(installed.__file__) == LIVE and ref(LIVE_READER["path"]) == LIVE_READER
    assert read(original_attempt) == original_bytes
    for declaration in payload["exports"]:
        read(declaration)
    peak = peak_rss()
    passing = (error is None and outcome["status"] == "current" and outcome["record"] == original_attempt
               and elapsed + producer < WALL_LIMIT and peak <= MEMORY_LIMIT
               and len(comparison_times) == 5 and len(raw_calls) == 10)
    observation = keep(f"task-shape-read-r1693/reuse-ancestry/whole-r13-decomposition-r{options.revision}.json", encoded({
        "kind": "isolated_candidate_whole_acceptance_validation_benchmark",
        "status": "passed" if passing else "refused_or_incomplete",
        "installed_exact_formal_adapter": LIVE,
        "live_reader_preserved": LIVE_READER,
        "staged_reader": source,
        "successful_shape_identities_in_bounded_cache": len(provider._shape_successes),
        "actual_original_timeout": FAILED,
        "actual_retained_input": original_attempt,
        "task": ref(TASK),
        "elapsed_seconds": elapsed,
        "full_validator_elapsed_seconds": validation_elapsed,
        "actual_post_read_and_admission_elapsed_seconds": post_elapsed,
        "actual_prior_public_producer_timing": timing_ref,
        "actual_prior_producer_and_driver_setup_seconds": producer,
        "composed_whole_public_estimate_seconds": producer + elapsed,
        "diagnostic_validation_budget_after_actual_producer_seconds": validation_budget,
        "wall_bound_seconds": WALL_LIMIT,
        "peak_rss_bytes": peak,
        "memory_bound_bytes": MEMORY_LIMIT,
        "full_pair_comparison_seconds": comparison_times,
        "authenticated_raw_export_calls": raw_calls,
        "actual_validation_return": outcome,
        "error": error,
        "live_publication_performed": False,
        "evidence_scope": "Diagnostic whole validation with the actual unchanged R13 formal adapter and staged Task reader in one isolated interpreter. Current public acceptance still requires reviewed reader adoption and the assigned originating implementer's own genuine public call.",
    }))
    print(json.dumps({"status": "passed" if passing else "failed", "elapsed_seconds": elapsed,
                      "comparison_times": comparison_times, "raw_calls": len(raw_calls),
                      "peak_rss_bytes": peak, "benchmark": observation,
                      "producer_and_driver_setup_seconds": producer, "composed_public_seconds": producer + elapsed,
                      "error": error}), flush=True)
    return 0 if passing else 1


if __name__ == "__main__":
    sys.exit(main())
