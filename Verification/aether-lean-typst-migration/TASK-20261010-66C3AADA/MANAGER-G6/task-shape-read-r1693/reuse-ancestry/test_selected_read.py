"""Verify exact selected Task shape reuse and live authority rechecks."""

from copy import deepcopy
import importlib.util
import json
from pathlib import Path
import tempfile
import time
from unittest.mock import patch

from task_operations import MANAGER, ROOT, TASK, encoded, keep, read, ref


STAGE = Path(__file__).resolve().parent
CAPACITY = ".agents/skills/agent-task/assets/task-capacity-TASK-20261010-66C3AADA.json"


def load(name, path):
    specification = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(specification)
    specification.loader.exec_module(module)
    return module


def refuse(code, action):
    try:
        action()
    except Exception as exc:
        assert getattr(exc, "code", str(exc)) == code, (type(exc), str(exc))
        return code
    raise AssertionError(f"Expected {code}")


def timed(action):
    started = time.monotonic()
    result = action()
    return result, time.monotonic() - started


def main():
    live_adapter = ref(".agents/skills/collaborate/scripts/collaboration_task.py")
    staged_adapter = ref(STAGE / "collaboration_task.py")
    assert staged_adapter["sha256"] == "961f68cb4e558d8d966572c137b588cdfd1e6b6a56dc2c8f8c513414328015da"
    candidate = load("staged_selected_shape_reuse", ROOT / staged_adapter["path"])
    original = load("installed_selected_shape_reuse", ROOT / live_adapter["path"])
    task = ref(TASK)
    current_text = read(task).decode()
    historical = ref(MANAGER.parent / "MANAGER-G5/paused-task-r1603.json")
    historical_text = read(historical).decode()
    project = ref("project.json")
    capacity = ref(CAPACITY)
    evidence = {}
    with tempfile.TemporaryDirectory(prefix="owner-fixture-", dir=STAGE) as directory:
        fixture = Path(directory)
        for path, digest in candidate.OWNER_PROFILE.items():
            dest = fixture / path
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(read({"path": path, "sha256": digest}))
        project_path = fixture / "project.json"
        project_path.write_bytes(read(project))
        current = candidate.task_module(fixture)
        base = original.task_module(fixture)
        folder = fixture / "Tasks" / current.MIGRATION_CAPACITY_TASK_FOLDER
        folder.mkdir(parents=True)
        owner = current._owner
        before = []
        after = []
        with patch.object(owner, "validate_state_shape", wraps=owner.validate_state_shape) as shape:
            for text in (current_text, historical_text, current_text, historical_text, current_text, historical_text):
                left, seconds = timed(lambda: base.validate_state_shape(json.loads(text), folder, text))
                before.append(seconds)
                right, seconds = timed(lambda: current.validate_state_shape(json.loads(text), folder, text))
                after.append(seconds)
                assert left == right == []
            assert shape.call_count == 2 and len(current._shape_successes) == 2
            bound = json.loads(current_text)
            changed = deepcopy(bound)
            changed["current_summary"] = "Different decoded compact state in the isolated fixture."
            bad = current.validate_state_shape(changed, folder, current_text)
            assert bad == base.validate_state_shape(changed, folder, current_text)
            assert any(issue["code"] == "CANONICAL_JSON_FORMAT" for issue in bad) and shape.call_count == 3
            changed_text = json.dumps(changed, ensure_ascii=False, separators=(",", ":"), allow_nan=False) + "\n"
            assert current.validate_state_shape(changed, folder, changed_text) == base.validate_state_shape(changed, folder, changed_text) == []
            assert shape.call_count == 4
            other = fixture / "Tasks/other-task"
            for provider in (base, current):
                refuse("ORCH_STATE_LIMIT", lambda: provider.validate_state_shape(bound, other, current_text))
            assert shape.call_count == 5
        evidence["separate_exact_snapshot_admissions"] = {"ordinary_cold_checks": 2, "warm_reuses": 4}
        evidence["decoded_object_and_nonselected_path"] = "Original owner outcomes preserved."

        changed_identity = json.loads(read(project))
        changed_identity["project_id"] = "isolated-nonselected-project"
        project_path.write_bytes(encoded(changed_identity))
        evidence["warmed_project_identity_change"] = refuse(
            "TASK_CAPACITY_IDENTITY", lambda: current.validate_state_shape(bound, folder, current_text))
        project_path.write_bytes(read(project))
        policy = owner.capacity_policy(folder)
        assert policy is not None and len(current_text.encode("utf-8")) > len(current_text)
        smaller = dict(policy, state_max_bytes=len(current_text.encode("utf-8")) - 1)
        with patch.object(owner, "capacity_policy", return_value=smaller):
            evidence["actual_utf8_byte_bound"] = refuse(
                "ORCH_STATE_LIMIT", lambda: current.validate_state_shape(bound, folder, current_text))
        capacity_path = fixture / CAPACITY
        capacity_path.unlink()
        evidence["warmed_missing_capacity_policy"] = refuse(
            "ORCH_STATE_LIMIT", lambda: current.validate_state_shape(bound, folder, current_text))
        capacity_path.write_bytes(read(capacity) + b" ")
        evidence["warmed_capacity_file_change"] = refuse(
            "TASK_CAPACITY_POLICY", lambda: current.validate_state_shape(bound, folder, current_text))
        evidence["fresh_provider_capacity_pin_change"] = refuse(
            "COLLAB_OWNER_UNSUPPORTED", lambda: candidate.task_module(fixture))
        capacity_path.write_bytes(read(capacity))
        assert candidate.task_module(fixture) is current
        actual_source = fixture / ".agents/skills/agent-task/scripts/orchestration_state.py"
        actual_source.write_bytes(actual_source.read_bytes() + b"\n# isolated owner drift\n")
        evidence["fresh_unsupported_owner_profile"] = refuse(
            "COLLAB_OWNER_UNSUPPORTED", lambda: candidate.task_module(fixture))
    assert ref(TASK) == task and ref(project["path"]) == project and ref(CAPACITY) == capacity
    assert ref(live_adapter["path"]) == live_adapter
    observed = keep("task-shape-read-r1693/reuse-ancestry/selected-reader-tests.json", encoded({
        "status": "passed", "actual_task": task, "actual_historical_task": historical,
        "original_adapter": live_adapter, "staged_adapter": staged_adapter, "actual_policy": capacity,
        "ordinary_seconds": before, "staged_seconds": after, "observed_fixture_outcomes": evidence,
    }))
    print(json.dumps({"evidence": observed, "ordinary_seconds": before, "staged_seconds": after}))


if __name__ == "__main__":
    main()
