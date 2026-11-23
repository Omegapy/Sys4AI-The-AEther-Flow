"""Read the selected large-state ingress, the adapter pins, and retained observations."""
import hashlib
import json
from pathlib import Path
import stat
import subprocess
import sys
import tempfile
from unittest.mock import patch

ROOT = Path.cwd()
WORK = Path(__file__).resolve().parent
AREA = WORK.parent.parent
TASK_ID = "TASK-20261115-13533EC8"
ASSIGNMENT = "part-adapter-successor-check"
BASELINE = "2bd0196c1d7af8c9bc59f3fbe3383f91c5c05c7392eb0c9c9c9f38635b140169"
TASK_FOLDER = ROOT / "Tasks/Task-ther-flow-human-readable-research-workflow-plan-20261115-106-2026-11-15--13533EC8"
BINDING = {
    "task_path": (TASK_FOLDER / "task.json").relative_to(ROOT).as_posix(),
    "assignment": ASSIGNMENT,
    "actor": "/root/human_readable_manager_g2/part_adapter_successor_check",
    "execution": "EXEC-20261115-1065D00E-R2",
    "generation": 2,
}
sys.path.insert(0, str(ROOT / "tools/physics"))

import edition_delivery
import native_delivery
import native_pdf
import run_confined
import source_records


def capture(path, expected=None):
    path = source_records.local_path(ROOT / path, regular=True)
    before = path.stat()
    raw = path.read_bytes()
    after = path.stat()
    fields = ("st_dev", "st_ino", "st_size", "st_mtime_ns", "st_ctime_ns", "st_mode", "st_nlink")
    assert all(getattr(before, key) == getattr(after, key) for key in fields), "scope_file_changed: " + str(path)
    assert len(raw) == before.st_size, "scope_file_short: " + str(path)
    ref = {"path": path.relative_to(ROOT).as_posix(), "sha256": hashlib.sha256(raw).hexdigest()}
    if expected is not None:
        assert ref == expected, "scope_reference_changed: " + ref["path"]
    return ref, raw, stat.S_IMODE(before.st_mode)


def exact(ref):
    return capture(ref["path"], ref)[1]


def record(ref):
    return json.loads(exact(ref))


def live_check():
    task_ref, task_bytes, _ = capture(BINDING["task_path"])
    task = source_records.task_record(BINDING)
    orch = task["orchestration"]
    assigned = orch["assignments"][ASSIGNMENT]
    assert task == json.loads(task_bytes) and task["task_id"] == TASK_ID, "current_task_identity"
    assert orch["writer"] == "/root/human_readable_manager_g2" and orch["stage"] == "active", "current_manager"
    assert assigned["native_id"] == BINDING["actor"] and assigned["state"] == "active", "current_worker"
    assert assigned["round"] == 3 and assigned["baseline"] == BASELINE, "current_baseline"
    assert assigned["subtask_id"] == "PART-DELIVERY-ADAPTER", "current_subtask"
    context = assigned["context"]
    for ref in context:
        exact(ref)
    baseline = record(context[0])
    assert context[0]["sha256"] == BASELINE and context[1:] == baseline["inputs"], "current_input_packet"
    scope = source_records.admitted_scope(BINDING)
    assert scope == WORK, "current_scope"
    provider = source_records.task_provider()
    successor_ref, successor_raw, _ = capture(AREA / "manager/g2-capacity-successor-live-adoption.json")
    assert successor_raw == exact(context[3]), "successor_binding"
    successor = json.loads(successor_raw)
    assert successor["task"] == TASK_ID and successor["generation"] == BINDING["generation"], "successor_identity"
    assert successor["execution"] == BINDING["execution"], "successor_execution"
    for ref in successor["installed_refs"]:
        exact(ref)
    provider_paths = [Path(provider.__file__), Path(provider.orch.__file__)]
    actual_provider = [capture(path)[0] for path in provider_paths]
    assert actual_provider == successor["installed_refs"][:2], "successor_provider_origin"
    policy = provider.capacity_policy(TASK_FOLDER)
    limits = {"state_bytes": provider.state_capacity(task, TASK_FOLDER), "intent_bytes": policy["intent_max_bytes"]}
    assert provider._collaboration_profile == "current", "successor_provider_profile"
    assert policy["state_max_bytes"] == limits["state_bytes"] == 2_600_000, "successor_state_bound"
    assert policy["intent_max_bytes"] == 2_750_000 and limits == successor["selected_limits"], "successor_intent_bound"
    assert provider.MAX_JSON_BYTES == provider.TASK_ENCODING_CUTOVER_BYTES == 1_000_000, "ordinary_capacity"
    assert 1_000_000 < len(task_bytes) <= limits["state_bytes"], "large_state_not_observed"
    with tempfile.TemporaryDirectory(dir=WORK, prefix="admission-check-") as scratch:
        snapshot_path = Path(scratch) / "owner-admission.json"
        snapshot = native_delivery.snapshot(BINDING, snapshot_path)
        assert snapshot["sha256"] == task_ref["sha256"] and exact(snapshot) == task_bytes, "snapshot_byte_identity"

    older, original = [record(ref) for ref in context[-2:]]
    adapter_pins = older["required_current"]
    assert len(adapter_pins) == 5 and adapter_pins == original["required_current"] == record(context[4])["changes"]
    for ref in adapter_pins:
        exact(ref)
    earlier_ref = next(ref for ref in older["reopened"] if ref["path"].endswith("/current-readback.json"))
    earlier = record(earlier_ref)
    native_keys = (
        "qualification_owner_observation",
        "combined_qualification",
        "controlled_build_owner_observation",
        "controlled_candidate",
        "actual_cancel_run",
        "task_asset_receipt",
        "earlier_historical_reads",
        "earlier_installed_tests",
    )
    retained = {key: earlier[key] for key in native_keys}
    for ref in retained.values():
        exact(ref)

    runtime = record(retained["combined_qualification"])
    qualification = record(retained["qualification_owner_observation"])
    assert qualification["runtime"] == retained["combined_qualification"], "retained_qualification_runtime"
    terminal_runs = {}
    for key in ("native_qualification", "pdf_qualification"):
        control = record(runtime[key])
        terminal_runs[key] = control["checks"]
        assert control["status"] == "passed", "retained_qualification_status"
        for ref in control["checks"].values():
            run = record(ref)
            assert run["terminal_reaped"] and run["descendants_terminal"], "retained_terminal"
            assert not run["descendant_inventory_unknown"], "retained_terminal_inventory"
    assert [len(rows) for rows in terminal_runs.values()] == [8, 4], "retained_control_count"
    pdf_profile = record(runtime["pdf_profile"])
    range_adapter = native_pdf._range_adapter(pdf_profile["range_adapter"])
    assert capture(Path(range_adapter.__file__))[0] == pdf_profile["range_adapter"], "pdf_range_adapter_origin"
    assert pdf_profile["range_adapter"] in adapter_pins, "pdf_range_adapter_pin"
    assert pdf_profile["limits"] == native_pdf.LIMITS, "pdf_job_limits"
    assert pdf_profile["render"] == range_adapter.RENDER, "pdf_render_limits"
    selected_range = qualification["selected_range"]
    assert (selected_range["first_page"], selected_range["returned"], selected_range["page_count"]) == (2, 1, 3)
    exact(selected_range["pdf"])
    for row in selected_range["pages"]:
        for key in ("text", "render"):
            exact(row[key]["source"])

    controlled = record(retained["controlled_build_owner_observation"])
    assert controlled["exact_cli_candidate"]["record"] == retained["controlled_candidate"]
    assert controlled["same_selected_position_2_reused"], "retained_position_2_reuse"
    controlled_pages = [row["page_count"] for row in controlled["checked_parts"]]
    assert controlled_pages == [3, 3], "retained_two_part_pages"
    cancelled = record(retained["actual_cancel_run"])
    assert cancelled["status"] == "cancelled" and cancelled["terminal_reaped"] and cancelled["descendants_terminal"]
    for build in successor["prior_actual_typed_builds_reopened"]:
        for key in ("admission", "asset_set", "candidate"):
            exact(build[key])
        assert record(build["admission"])["revision"] == build["captured_revision"]
    assert capture(BINDING["task_path"])[0] == task_ref, "current_task_changed_during_check"
    assert [capture(ref["path"])[0] for ref in adapter_pins] == adapter_pins, "current_adapter_changed_during_check"

    return {
        "task": TASK_ID,
        "revision": task["revision"],
        "binding": BINDING,
        "baseline": BASELINE,
        "ordered_context": context,
        "admitted_work_scope": scope.relative_to(ROOT).as_posix(),
        "canonical_task": task_ref,
        "canonical_bytes": len(task_bytes),
        "delivery_snapshot_exact_bytes": True,
        "successor_receipt": successor_ref,
        "current_adopted_provider": actual_provider,
        "current_adoption_inventory": successor["installed_refs"],
        "current_limits": limits,
        "ordinary_max_bytes": provider.MAX_JSON_BYTES,
        "encoding_cutover_bytes": provider.TASK_ENCODING_CUTOVER_BYTES,
        "exact_installed_adapter": adapter_pins,
        "retained_adapter_readback": earlier_ref,
        "pdf_range_envelope": {
            "profile": runtime["pdf_profile"],
            "job": pdf_profile["limits"],
            "render": pdf_profile["render"],
            "terminal_cleanup_seconds": run_confined.NATIVE_CLEANUP_SECONDS,
        },
        "edition_part_envelope": edition_delivery.PART_LIMITS,
        "retained_native_controls": retained,
        "retained_terminal_controls": terminal_runs,
        "retained_shifted_range": {"first": 2, "returned": 1, "total": 3},
        "retained_controlled_part_pages": controlled_pages,
        "retained_post_cutover_typed_builds": successor["prior_actual_typed_builds_reopened"],
        "new_native_processes": 0,
    }


if __name__ == "__main__":
    with patch.object(subprocess, "Popen", side_effect=AssertionError("This check rejects process launch.")) as launches:
        observed = live_check()
    assert launches.call_count == 0, "unexpected_native_process"
    print(json.dumps(observed, indent=2, sort_keys=True))
