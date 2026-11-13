"""Exercise the exact old and proposed guard engines in a disposable project."""

from datetime import datetime, timezone
from pathlib import Path
import difflib
import importlib.util
import json
import subprocess
import sys
import tempfile
from unittest.mock import patch


STAGE = Path(__file__).resolve().parent
MANAGER = STAGE.parent.parent / "MANAGER-G6"
sys.path.insert(0, str(MANAGER / "task-capacity-r1751"))
import verify_guards as existing
from guard_bundle import CONFIG, ENGINE, config_bytes
from prepare import HELPER, PLAN, POLICY, ROOT, TASK, encoded, exact, ref, sha
from verify_owners import load, make_larger


OPERATION = "ONTGUARD-AETHER-TASK-SHAPE-G6-R2"
BOOTSTRAP = f"control_records/ontology/guard-bootstrap/{OPERATION}-bootstrap.json"
REVISION = 1948
HEAD_SHA = "0b3bb0ae005f2523b408e6925068012d5762795556f0eb8bbdbeaea986daf6e2"
GUARD_SHA = "8fede0a5153a859ac2371ddab0e7453f0ce72330428c3ff8cdd44c540b980ecd"
REQUEST = MANAGER / "r1947-assignment.reads-attempt1.request.json"
RETAINED_TASK = Path(TASK).parent / "artifacts/orchestration/work/G6-DYNAMICS-SEN/round1/checkpoints/task-r1948.json"


def owner_request(root, label):
    payload = json.loads(REQUEST.read_bytes())
    payload["event"]["event_id"] = f"G6-GUARD-TASK-SHAPE-{label}"
    return {"command": "orchestrate", "project_root": root, "tasks_root": root / "Tasks",
            "selector": existing.SELECTOR, "expected_revision": REVISION, "raw_payload": payload}


class CountedShapes(dict):
    def __init__(self):
        super().__init__()
        self.hits = self.stores = 0

    def get(self, key, default=None):
        value = super().get(key, default)
        self.hits += value is not None
        return value

    def __setitem__(self, key, value):
        self.stores += 1
        super().__setitem__(key, value)


def controls(root, guard, initial, ceiling):
    task = root / TASK
    memo = CountedShapes()
    snapshot = lambda current: guard._snapshot(root, ["Tasks"], task_store=True, task_shapes=current)
    task.write_bytes(initial)
    first = snapshot(memo)
    assert snapshot(memo) == first and (memo.hits, memo.stores) == (1, 1)
    assert snapshot(CountedShapes()) == first

    task.write_bytes(ceiling)
    changed = snapshot(memo)
    assert changed[TASK] == sha(ceiling) and changed != first and memo.stores == 2
    task.write_bytes(initial)
    assert snapshot(memo) == first and memo.stores == 3

    provider = (root / HELPER).with_name("orchestration_state.py")
    original_provider = provider.read_bytes()
    try:
        provider.write_bytes(original_provider + b"\n# Isolated owner fingerprint control.\n")
        assert snapshot(memo) == first and memo.stores == 4
    finally:
        provider.write_bytes(original_provider)

    malformed = json.loads(initial)
    malformed["unexpected_shape_test"] = True
    invalid_shape = (json.dumps(malformed, ensure_ascii=False, separators=(",", ":")) + "\n").encode()
    assert len(invalid_shape) < 10_000_000
    task.write_bytes(invalid_shape)
    reader = sys.modules["_guard_task_snapshot_reader"]
    assert reader.read_task_json(task.parent)[0]["unexpected_shape_test"] is True
    try:
        snapshot(memo)
    except guard.GuardError as error:
        assert error.code == "guard_task_authority" and memo.stores == 4
    else:
        raise AssertionError("Malformed current shape was admitted.")
    task.write_bytes(initial)

    policy = root / POLICY
    original_policy = policy.read_bytes()
    try:
        policy.write_bytes(original_policy + b"\n")
        try:
            snapshot(memo)
        except guard.GuardError as error:
            assert error.code == "guard_task_authority" and memo.stores == 4
        else:
            raise AssertionError("Changed selected capacity policy was admitted.")
    finally:
        policy.write_bytes(original_policy)

    role = root / ".agents/skills/manage-subagent-roles/scripts/role_catalog.py"
    cache = Path(importlib.util.cache_from_source(str(role)))
    fallback = CountedShapes()
    cache.parent.mkdir()
    try:
        cache.write_bytes(b"x" * ((1 << 20) + 1))
        assert snapshot(fallback) == first and fallback.stores == 0
    finally:
        cache.unlink()
        cache.parent.rmdir()
    alternate = root / "isolated-stamp-parent"
    alternate.mkdir()
    (alternate / cache.name).write_bytes(b"isolated optional stamp control")
    cache.parent.symlink_to(alternate, target_is_directory=True)
    try:
        assert snapshot(fallback) == first and fallback.stores == 0
    finally:
        cache.parent.unlink()

    moved = root / "isolated-selected-task-away"
    task.parent.rename(moved)
    try:
        with patch.object(guard.importlib.util, "cache_from_source", wraps=importlib.util.cache_from_source) as stamps:
            snapshot(fallback)
        assert stamps.call_count == 0 and fallback.stores == 0
    finally:
        moved.rename(task.parent)

    return {"identical_inventory": len(first), "new_decision_fresh": True,
            "changed_task_and_owner_require_validation": True,
            "malformed_task_and_changed_policy_refused": True,
            "oversize_and_symlinked_optional_stamps_use_full_validation": True,
            "missing_selected_folder_skips_optional_stamps": True}


def worker(root, edition):
    assert root.is_relative_to(STAGE) and root.name.startswith("guard-shape-fixture-")
    sys.path.insert(0, str((root / ENGINE).parent))
    import ontology_guards as guard

    task = root / TASK
    initial = task.read_bytes()
    assert sha(initial) == HEAD_SHA and json.loads(initial)["revision"] == REVISION
    owner = load(root / HELPER, "geometry_guard_shape_timing_owner")
    ceiling, padding = make_larger(owner, json.loads(initial), task.parent, 10_000_000)
    assert Path(guard.__file__) == root / ENGINE
    existing.owner_request = owner_request
    outcomes = []
    for label, raw in [("CURRENT", initial), ("CEILING", ceiling)]:
        task.write_bytes(raw)
        outcomes.append(existing.measure(root, guard, owner, label))
    negative = controls(root, guard, initial, ceiling) if edition == "candidate" else None
    task.write_bytes(initial)
    return {"edition": edition, "engine": guard.ENGINE_SOURCE_SHA256,
            "outcomes": outcomes, "padding_rows": padding, "controls": negative}


def changes(root, candidate, verification=None):
    config = json.loads((root / CONFIG).read_bytes())
    selected = config["profiles"]["guards"]
    bootstrap = json.loads((root / selected["bootstrap"]["path"]).read_bytes())
    bootstrap["operation_id"] = OPERATION
    bootstrap["engine"]["sha256"] = sha(candidate)
    if verification is not None:
        bootstrap["verification"] = verification
    bootstrap_raw = encoded(bootstrap)
    selected["bootstrap"] = {"path": BOOTSTRAP, "sha256": sha(bootstrap_raw)}
    desired = [(ENGINE, candidate), (BOOTSTRAP, bootstrap_raw), (CONFIG, config_bytes(config))]
    return [{"path": path, "content": raw.decode(), "sha256": sha(raw),
             "expected_sha256": sha((root / path).read_bytes()) if (root / path).exists() else None}
            for path, raw in desired]


def run():
    live_task, live_plan, live_guard, live_config = (ref(path) for path in (TASK, PLAN, ENGINE, CONFIG))
    retained_task = ref(RETAINED_TASK)
    assert retained_task["sha256"] == HEAD_SHA and live_guard["sha256"] == GUARD_SHA
    assert exact(live_guard) == (STAGE / "preimage" / ENGINE).read_bytes()
    candidate = (STAGE / "candidate" / ENGINE).read_bytes()
    compile(candidate, ENGINE, "exec")
    selected = json.loads(exact(live_config))["profiles"]["guards"]
    original_bootstrap = json.loads(exact(selected["bootstrap"]))
    with tempfile.TemporaryDirectory(dir=STAGE, prefix="guard-shape-fixture-") as temporary:
        root = Path(temporary).resolve()
        inventory = existing.copy_fixture(root, {"retained_task": live_task},
                                          {"guard_verification_input": original_bootstrap["verification"]})
        (root / TASK).write_bytes(exact(retained_task))
        from ontology_guard_setup import preview_repair

        def measure(edition):
            call = [sys.executable, "-B", "-u", str(Path(__file__)), edition, str(root)]
            result = subprocess.run(call, cwd=ROOT, capture_output=True, text=True, timeout=55)
            if result.returncode:
                raise RuntimeError(result.stderr[-6000:])
            return json.loads(result.stdout)

        baseline = measure("baseline")
        trial = preview_repair(root, operation_id=OPERATION, changes=changes(root, candidate))
        existing.install_fixture_edition(root, trial)
        revised = measure("candidate")
        assert revised["engine"] == sha(candidate) and baseline["engine"] == GUARD_SHA
        assert all(row["status"] == "conformant" for row in revised["outcomes"])
        for old, new in zip(baseline["outcomes"], revised["outcomes"], strict=True):
            assert all(old[key] == new[key] for key in ("canonical_sha256", "canonical_bytes", "owner_dispatches"))
            if old["status"] == "conformant":
                assert all(old[key] == new[key] for key in
                           ("actual_facts_sha256", "authority_entries", "action_id", "backend", "budget_seconds"))
    assert ref(ENGINE) == live_guard and ref(CONFIG) == live_config
    report = {"at": datetime.now(timezone.utc).isoformat(), "measured_task": retained_task,
              "live_task_at_fixture_capture": live_task, "plan": live_plan,
              "driver": ref(Path(__file__)),
              "installed_preimage": live_guard, "installed_config": live_config,
              "candidate": ref(STAGE / "candidate" / ENGINE), "fixture_inventory": inventory,
              "baseline": baseline, "candidate_measurements": revised,
              "supported_trial_preview": trial["preview_sha256"], "installed_writes": 0,
              "fixture_removed": True}
    verification = STAGE / "guard-performance-verification.json"
    with verification.open("xb") as stream:
        stream.write(encoded(report))
    diff = difflib.unified_diff(exact(live_guard).decode().splitlines(keepends=True),
                               candidate.decode().splitlines(keepends=True),
                               f"a/{ENGINE}", f"b/{ENGINE}")
    with (STAGE / "changes.diff").open("x", encoding="utf-8") as stream:
        stream.write("".join(diff))
    final = changes(ROOT, candidate, ref(verification))
    preview = preview_repair(ROOT, operation_id=OPERATION, changes=final)
    preview_path = STAGE / "supported-live-readonly-preview.json"
    with preview_path.open("xb") as stream:
        stream.write(encoded(preview))
    selected = []
    for row in final:
        path = STAGE / "candidate" / row["path"]
        raw = row["content"].encode()
        if path.exists():
            assert path.read_bytes() == raw
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            with path.open("xb") as stream:
                stream.write(raw)
        selected.append({"target": row["path"], "expected_sha256": row["expected_sha256"],
                         "candidate": ref(path)})
    bundle = {"operation_id": OPERATION, "preimage": live_guard, "verification": ref(verification),
              "preview": ref(preview_path), "preview_sha256": preview["preview_sha256"],
              "changes": selected, "diff": ref(STAGE / "changes.diff"), "installed_writes": 0}
    with (STAGE / "candidate-bundle.json").open("xb") as stream:
        stream.write(encoded(bundle))
    assert ref(ENGINE) == live_guard and ref(CONFIG) == live_config
    print(json.dumps({"report": report, "bundle": ref(STAGE / "candidate-bundle.json")}), flush=True)


if __name__ == "__main__":
    if len(sys.argv) == 1:
        run()
    else:
        print(json.dumps(worker(Path(sys.argv[2]), sys.argv[1])), flush=True)
