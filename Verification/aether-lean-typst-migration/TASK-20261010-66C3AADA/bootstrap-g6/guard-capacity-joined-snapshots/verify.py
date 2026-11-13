"""Compare complete enabled decisions and freshness in disposable mirrors."""

from datetime import datetime, timezone
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
import json
import os
import py_compile
import shutil
import subprocess
import sys
import time


HERE = Path(__file__).resolve().parent
EVIDENCE = Path(os.environ.get("AETHER_GUARD_COMPARISON_STAGE", str(HERE))).resolve()
assert EVIDENCE.parent == HERE.parent
sys.path.insert(0, str(HERE.parent / "guard-capacity-forecast-r2044"))
from measure import (APP, CONFIG, ENGINE, GUARD_SHA, HELPER, POLICY, REQUEST,
                     ROOT, TASK, TASK_FOLDER, checks, config_bytes, encoded, exact,
                     larger_with_responses, load, put, ref, sha, update_fixture_pins)


PREFIX = ".guard-capacity-forecast-fixture-"
ARTIFACTS = "artifacts/orchestration/isolated-forecast"
CASES = ((None, 0, 0), (20_000_000, 540, 300), (22_000_000, 620, 400), (24_000_000, 700, 500))
CAPTURED_REVISION = int(os.environ.get("AETHER_GUARD_CAPTURED_REVISION", "0"))


def request(root, marker, revision):
    payload = json.loads(REQUEST.read_bytes())
    payload["event"]["event_id"] = f"G6-ISOLATED-CAPACITY-{marker}"
    return {"command": "orchestrate", "project_root": root, "tasks_root": root / "Tasks",
            "selector": checks.SELECTOR, "expected_revision": revision, "raw_payload": payload}


def prepare_ledger(root, size, events, artifacts, captured_sha):
    assert root.parent == ROOT and root.name.startswith(PREFIX)
    raw = (root / TASK).read_bytes()
    original = json.loads(raw)
    assert sha(raw) == captured_sha
    assert not CAPTURED_REVISION or original["revision"] == CAPTURED_REVISION
    pins = update_fixture_pins(root, size) if size else None
    owner = load(root / HELPER, "isolated_forecast_task_owner")
    if events:
        raw, padding = larger_with_responses(root, owner, original, size, events)
    else:
        padding = 0
    for index in range(artifacts):
        put(root, TASK_FOLDER / ARTIFACTS / f"artifact-{index:05}.json", encoded({"fixture_only": "x" * 700}))
    for path in (HELPER, str(Path(HELPER).with_name("orchestration_state.py")),
                 str(Path(HELPER).with_name("native_observations.py")),
                 ".agents/skills/manage-subagent-roles/scripts/role_catalog.py"):
        py_compile.compile(str(root / path), doraise=True)
    return {"state_sha256": sha(raw), "state_bytes": len(raw), "added_events_and_responses": events,
            "added_artifacts": artifacts, "added_size_rounding_thread_rows": padding, "fixture_pins": pins}


def check_stale(guard, operation, code="guard_stale"):
    try:
        operation()
    except guard.GuardError as error:
        assert error.code == code, (error.code, code)
    else:
        raise AssertionError(f"Expected {code}")


def controls(root, guard, owner, revision):
    from unittest.mock import patch

    assignment = "G6-RELATIVISTIC-A"
    work = TASK_FOLDER / "artifacts/orchestration/work" / assignment / "forecast-private"
    selected = work / "selected.json"
    unselected = work / "unselected.json"
    put(root, selected, b"Explicitly selected fixture bytes.\n")
    put(root, unselected, b"Unselected producer fixture bytes.\n")
    argument = request(root, "STALE-CONTROL", revision)
    argument["raw_payload"]["response"]["relevant_files"] = [{"path": selected.as_posix(), "note": "Fixture only"}]
    facts = guard.schema_check(vars(owner), "task", "response_transaction", root, argument)
    assert facts["input_valid"] and facts["transition_valid"]
    # Time measurements use the actual backend. This separate unit control
    # isolates filesystem rechecks from the backend's computation and timings.
    with patch("ontology_standards.validate", return_value={"status": "conformant", "complete": True}):
        decision = guard.begin_action(root, "task", "response_transaction", argument, ["Tasks"], _observed=facts)
    canonical = guard._snapshot(root, ["Tasks"], task_store=True)
    assert decision.pre == canonical
    assert str(selected) in decision.context and str(selected) not in decision.pre
    assert str(unselected) not in decision.context and str(unselected) not in decision.pre
    put(root, unselected, b"Different unselected producer fixture bytes.\n")
    decision.recheck()
    put(root, selected, b"Different selected fixture bytes.\n")
    check_stale(guard, lambda: decision.recheck(targets=False))
    put(root, selected, b"Explicitly selected fixture bytes.\n")

    target = TASK_FOLDER / "responses" / "fixture-new-file.txt"
    put(root, target, b"A changed canonical target membership.\n")
    check_stale(guard, decision.recheck)
    (root / target).unlink()
    decision.recheck()

    task = root / TASK
    initial = task.read_bytes()
    state = json.loads(initial)
    state["current_summary"] += " Isolated current-byte freshness control."
    task.write_bytes(owner.task_json_text(owner.canonical_state(state), task.parent).encode())
    check_stale(guard, decision.recheck)
    task.write_bytes(initial)
    decision.recheck()

    (root / selected).unlink()
    (root / selected).symlink_to(root / unselected)
    check_stale(guard, decision.recheck, "guard_scope")
    (root / selected).unlink()
    put(root, selected, b"Explicitly selected fixture bytes.\n")
    decision.recheck()
    return {"standalone_task_snapshot_equal": True, "explicit_work_retained_in_full_context_only": True,
            "unselected_work_excluded": True, "fresh_context_detects_changed_explicit_work": True,
            "fresh_target_detects_new_membership_and_changed_canonical_task": True,
            "explicit_symlink_refused": True, "owner_dispatches": 0}


def final_controls(root, guard, owner, revision):
    from unittest.mock import patch

    work = TASK_FOLDER / "artifacts/orchestration/work/G6-RELATIVISTIC-A/forecast-final"
    explicit = work / "selected-by-alias.json"
    put(root, explicit, b"An explicitly selected pruned producer input.\n")
    argument = request(root, "FINAL-CONTROL", revision)
    facts = guard.schema_check(vars(owner), "task", "response_transaction", root, argument)
    assert facts["input_valid"] and facts["transition_valid"]
    selected_paths = guard._argument_paths

    def alias_paths(project, request_data):
        return {*selected_paths(project, request_data), "./" + explicit.as_posix(), "./" + TASK}

    with patch.object(guard, "_argument_paths", alias_paths), patch(
            "ontology_standards.validate", return_value={"status": "conformant", "complete": True}):
        decision = guard.begin_action(root, "task", "response_transaction", argument, ["Tasks"], _observed=facts)
        assert decision.pre == guard._snapshot(root, ["Tasks"], task_store=True)
        assert explicit.as_posix() in decision.context and explicit.as_posix() not in decision.pre
        assert decision.pre[TASK] == decision.context[TASK]

        target = root / TASK
        original = target.read_bytes()
        state = json.loads(original)
        state["current_summary"] += " Isolated final Task target observation test."
        changed = owner.task_json_text(owner.canonical_state(state), target.parent).encode()
        external_inputs = guard._external_argument_context

        def after_context(project, request_data):
            target.write_bytes(changed)
            return external_inputs(project, request_data)

        try:
            with patch.object(guard, "_external_argument_context", after_context):
                check_stale(guard, decision.recheck)
        finally:
            target.write_bytes(original)
        decision.recheck()

        normalizer = guard.normalize

        def after_arguments(value, depth=0):
            result = normalizer(value, depth)
            if value is argument:
                target.write_bytes(changed)
            return result

        try:
            with patch.object(guard, "normalize", after_arguments):
                check_stale(guard, decision.recheck)
        finally:
            target.write_bytes(original)
        decision.recheck()
    def absent_tasks():
        tasks = root / "Tasks"
        hidden = root / ".forecast-hidden-tasks"
        tasks.rename(hidden)
        try:
            profile = guard.profile(root)
            _, _, plain = guard._context(root, profile, {})
            inventory = {}
            _, _, joined = guard._context(root, profile, {}, final_task=(inventory, lambda *args: None))
            assert "Tasks" not in plain and joined == plain and inventory == {"Tasks": None}

            def recreate(*args):
                tasks.mkdir()

            check_stale(guard, lambda: guard._context(root, profile, {}, final_task=({}, recreate)))
        finally:
            if tasks.is_dir():
                tasks.rmdir()
            hidden.rename(tasks)

    has_absent_root_check = EVIDENCE.name.startswith("guard-capacity-fresh-snapshots")
    if has_absent_root_check:
        absent_tasks()
    return {"selected_alias_is_context_only": True, "explicit_canonical_alias_has_exact_target_digest": True,
            "absent_task_root_is_bound_and_new_root_is_refused": has_absent_root_check,
            "task_change_during_external_context_refused": True, "task_change_during_live_request_check_refused": True}


def measure(root, expected_engine, revision, verify_controls):
    assert root.parent == ROOT and root.name.startswith(PREFIX)
    sys.path.insert(0, str((root / ENGINE).parent))
    import ontology_guards as guard
    from project_app_work import owner_read

    assert Path(guard.__file__) == root / ENGINE and guard.ENGINE_SOURCE_SHA256 == expected_engine
    owner = load(root / HELPER, "isolated_comparison_task_owner")
    checks.owner_request = lambda root, marker: request(root, marker, revision)
    observations = [checks.measure(root, guard, owner, f"SAMPLE-{sample}") for sample in range(3)]
    started = time.monotonic()
    reader = SimpleNamespace(root=root, package_root=(root / ENGINE).parents[1], project_id="sys4ai-the-aether-flow")
    try:
        current = owner_read(reader, "task", "continue", checks.SELECTOR)["continuation"]
        raw = (root / TASK).read_bytes()
        assert current["canonical_bytes"] == len(raw) and current["sha256"] == sha(raw)
        assert current["revision"] == revision and "orchestration" not in current
        status = "current"
    except Exception as error:
        status = getattr(error, "code", type(error).__name__)
    app = {"status": status, "seconds": round(time.monotonic() - started, 5)}
    observed_controls = controls(root, guard, owner, revision) if verify_controls else None
    if verify_controls and EVIDENCE != HERE:
        observed_controls.update(final_controls(root, guard, owner, revision))
    return {"engine_sha256": expected_engine, "measurements": observations, "app": app, "controls": observed_controls}


def bind_engine(root, raw):
    config = json.loads((root / CONFIG).read_bytes())
    selection = config["profiles"]["guards"]
    old = selection["bootstrap"]
    bootstrap = json.loads((root / old["path"]).read_bytes())
    bootstrap["engine"]["sha256"] = sha(raw)
    raw_bootstrap = encoded(bootstrap)
    put(root, ENGINE, raw)
    put(root, old["path"], raw_bootstrap)
    selection["bootstrap"]["sha256"] = sha(raw_bootstrap)
    put(root, CONFIG, config_bytes(config))


def child(*args):
    cmd = [sys.executable, "-B", str(Path(__file__).resolve()), *map(str, args)]
    result = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, timeout=55)
    if result.returncode:
        raise RuntimeError(result.stderr[-4000:])
    return json.loads(result.stdout)


def run():
    live = {path: ref(path) for path in (TASK, CONFIG, ENGINE, POLICY, HELPER, APP)}
    assert live[ENGINE]["sha256"] == GUARD_SHA
    captured_revision = json.loads(exact(live[TASK]))["revision"]
    assert not CAPTURED_REVISION or captured_revision == CAPTURED_REVISION
    selected = json.loads(exact(live[CONFIG]))["profiles"]["guards"]
    verification = json.loads(exact(selected["bootstrap"]))["verification"]
    manifest = json.loads((EVIDENCE / "candidate-manifest.json").read_bytes())
    original_engine = exact(live[ENGINE])
    candidate = exact(manifest["candidate"])
    comparisons = []
    with TemporaryDirectory(dir=ROOT, prefix=PREFIX) as base_name:
        base = Path(base_name).resolve()
        inventory = checks.copy_fixture(base, {"retained_task": live[TASK]}, {"guard_verification_input": verification})
        for size, events, artifacts in CASES:
            with TemporaryDirectory(dir=ROOT, prefix=PREFIX) as name:
                root = Path(name).resolve()
                shutil.copytree(base, root, dirs_exist_ok=True, symlinks=True)
                fixture = child("prepare", root, size or 0, events, artifacts, live[TASK]["sha256"])
                revision = captured_revision + events
                # Reverse the order in half the cases to control warmup effects.
                order = ("current", "candidate") if events in (0, 620) else ("candidate", "current")
                result = {}
                for name in order:
                    raw = candidate if name == "candidate" else original_engine
                    config = (root / CONFIG).read_bytes()
                    bootstrap_path = json.loads(config)["profiles"]["guards"]["bootstrap"]["path"]
                    bootstrap = (root / bootstrap_path).read_bytes()
                    try:
                        if name == "candidate":
                            bind_engine(root, raw)
                        result[name] = child("measure", root, sha(raw), revision, int(not events and name == "candidate"))
                    finally:
                        if name == "candidate":
                            put(root, CONFIG, config)
                            put(root, bootstrap_path, bootstrap)
                            put(root, ENGINE, original_engine)
                comparison = {"source_inventory": inventory, "fixture": fixture, **result}
                comparisons.append(comparison)
                summary = {"bytes": fixture["state_bytes"], "readers": {k: v["app"] for k, v in result.items()},
                           "guard": {name: [(row["status"], row.get("seconds", row.get("details", {}).get("elapsed_seconds")))
                                            for row in data["measurements"]] for name, data in result.items()}}
                print(json.dumps(summary), flush=True)
            assert not root.exists()
    assert all(ref(path) == value for path, value in live.items() if path != TASK)
    record = {"at": datetime.now(timezone.utc).isoformat(), "driver": ref(Path(__file__)),
              "source": live, "candidate": manifest["candidate"], "fixture_depth": len(ROOT.parts) + 1,
              "outcomes": comparisons, "live_owner_writes": 0, "owner_dispatches": 0, "fixtures_removed": True}
    report = EVIDENCE / "guard-comparison.json"
    with report.open("xb") as stream:
        stream.write(encoded(record))
    print(json.dumps({"evidence": ref(report)}), flush=True)


if __name__ == "__main__":
    if len(sys.argv) == 1:
        run()
    elif sys.argv[1] == "prepare":
        _, _, directory, size, events, artifacts, digest = sys.argv
        print(json.dumps(prepare_ledger(Path(directory), int(size), int(events), int(artifacts), digest)), flush=True)
    elif sys.argv[1] == "measure":
        _, _, directory, digest, revision, verify = sys.argv
        print(json.dumps(measure(Path(directory), digest, int(revision), bool(int(verify)))), flush=True)
