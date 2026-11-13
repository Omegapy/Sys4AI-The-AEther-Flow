"""Measure exact installed guard behavior against isolated ledger growth."""

from datetime import datetime, timezone
from pathlib import Path
from types import SimpleNamespace
import importlib.util
import json
import subprocess
import sys
import tempfile
import time


HERE = Path(__file__).resolve().parent
MANAGER = HERE.parent.parent / "MANAGER-G6"
sys.path.insert(0, str(MANAGER / "task-capacity-r1751"))
from guard_bundle import CONFIG, ENGINE, config_bytes
from prepare import APP, HELPER, POLICY, ROOT, TASK, encoded, exact, ref, sha
from verify_owners import load, make_larger, put
import verify_guards as checks


REVISION = 2044
REQUEST = MANAGER / "r2043-assignment.reads-attempt1.request.json"
GUARD_SHA = "e5698c32b3d2a3ff88de6e9c6aed04074b9b62fec86862a2c7d097d97b54e3cd"
TASK_FOLDER = Path(TASK).parent
CASES = (
    ("installed", 14_000_000, None, 0),
    ("retained-20M", 20_000_000, 20_000_000, 0),
    ("growth-20M", 20_000_000, 20_000_000, 540),
    ("growth-22M", 22_000_000, 22_000_000, 620),
    ("growth-24M", 24_000_000, 24_000_000, 700),
)


def update_fixture_pins(root, limit):
    policy_file = root / POLICY
    old_policy = policy_file.read_bytes()
    policy = json.loads(old_policy)
    policy["exceptions"][0].update(state_max_bytes=limit, intent_max_bytes=limit + 1_000_000)
    raw_policy = encoded(policy)
    raw_helper = (root / HELPER).read_bytes()
    assert raw_helper.count(sha(old_policy).encode()) == 1
    raw_helper = raw_helper.replace(sha(old_policy).encode(), sha(raw_policy).encode())

    config = json.loads((root / CONFIG).read_bytes())
    guard = config["profiles"]["guards"]
    adapters = json.loads((root / guard["adapters"]["path"]).read_bytes())
    (adapter,) = [row for row in adapters["families"]["task"] if row["path"] == HELPER]
    adapter["sha256"] = sha(raw_helper)
    bootstrap = json.loads((root / guard["bootstrap"]["path"]).read_bytes())
    operation = f"ONTGUARD-CAPACITY-MEASUREMENT-{limit}"
    prefix = f"control_records/ontology/guard-bootstrap/{operation}"
    raw_adapters = encoded(adapters)
    adapter_ref = {"path": prefix + "-adapters.json", "sha256": sha(raw_adapters)}
    bootstrap.update(operation_id=operation, adapters=adapter_ref)
    raw_bootstrap = encoded(bootstrap)
    bootstrap_ref = {"path": prefix + "-bootstrap.json", "sha256": sha(raw_bootstrap)}
    guard.update(adapters=adapter_ref, bootstrap=bootstrap_ref)

    app = json.loads((root / APP).read_bytes())
    app["owners"]["task"]["files"].update({POLICY: sha(raw_policy), HELPER: sha(raw_helper)})
    for path, raw in ((POLICY, raw_policy), (HELPER, raw_helper), (APP, encoded(app)),
                      (adapter_ref["path"], raw_adapters), (bootstrap_ref["path"], raw_bootstrap),
                      (CONFIG, config_bytes(config))):
        put(root, path, raw)
    return {"policy": sha(raw_policy), "helper": sha(raw_helper), "app": sha(encoded(app)),
            "adapters": adapter_ref, "bootstrap": bootstrap_ref}


def compact(value):
    return json.dumps(value, ensure_ascii=False, separators=(",", ":")).encode()


def event_from_example(owner, example, index, count, revision):
    # Use actual field shapes from a representative recent large handoff.
    # The added rows are parser workload only and carry no runtime authority.
    original = {k: v for k, v in example.items() if k not in ("sha256", "revision")}
    original["event_id"] = f"G6-ISOLATED-CAPACITY-EVENT-{index:06}"
    fit = {**original["data"]["fit"], "reads": example["data"]["fit"]["reads"][:count]}
    original["data"] = {**original["data"], "fit": fit}
    return {**original, "sha256": owner.orch.hash_json(original), "revision": revision}


def pad_ledger(owner, state, folder, target):
    stamp = state["created_at"]
    refs = state["thread_refs"]

    def test_row(index):
        return {"thread_id": f"isolated-forecast-pad-{index:06}", "title": "z" * 180,
                "first_seen_at": stamp, "last_seen_at": stamp}

    raw = owner.task_json_encoding(owner.canonical_state(state)).encode()
    row_bytes = len(compact(test_row(0))) + 1
    rows, tail = divmod(target - len(raw), row_bytes)
    assert refs and 0 < rows < 100_000 and tail <= 320
    refs.extend(test_row(index) for index in range(rows))
    refs[-1]["title"] += "x" * tail
    final = owner.task_json_text(owner.canonical_state(state), folder).encode()
    assert len(final) == target
    return final, rows


def larger_with_responses(root, owner, original, target, extra):
    # This valid structural fixture retains the full original history and adds
    # synthetic events and Responses only in the disposable project.
    state = json.loads(compact(original))
    extension = state["orchestration"]
    example = next(row for row in extension["events"] if row["revision"] == 2024)
    assert example["kind"] == "assignment.inputs"
    start = state["revision"]
    timestamp = state["updated_at"]
    start_sequence = state["response_count"]
    payload = json.loads(REQUEST.read_bytes())["response"]
    payload = owner.validate_response_payload(payload, "orchestrate", state, root)
    payload.update(actor=extension["writer"], execution_id=extension["execution_id"], generation=extension["generation"],
                   work_completed=["Synthetic isolated response for prospective capacity measurement."])
    for index in range(1, extra + 1):
        sequence = start_sequence + index
        response_id = owner.canonical_response_id(sequence)
        filename = owner.canonical_response_filename(sequence, timestamp)
        relpath = f"responses/{filename}"
        response = owner.render_response_markdown(state, state, payload, response_id, timestamp)
        assert not (root / TASK_FOLDER / relpath).exists()
        put(root, TASK_FOLDER / relpath, response.encode())
    state.update(revision=start + extra, response_count=sequence,
                 last_response={"response_id": response_id, "sequence": sequence, "created_at": timestamp,
                                "path": relpath, "supersedes_response_id": None})

    # Size using compact representative rows, then use the owner's exact
    # encoder and pad the final fraction through validated fixture metadata.
    free = target - len(compact(state)) - 1
    budget = (free - 2500) // extra
    sizes = [len(compact(event_from_example(owner, example, 1, n, start + 1))) + 1
             for n in range(len(example["data"]["fit"]["reads"]) + 1)]
    base_count = max(n for n, size in enumerate(sizes) if size <= budget)
    remainder = free - 2500 - sizes[base_count] * extra
    longer = remainder // (sizes[base_count + 1] - sizes[base_count])
    assert 0 <= longer < extra
    extension["events"].extend(event_from_example(owner, example, index,
                                                   base_count + (index <= longer), start + index)
                               for index in range(1, extra + 1))
    raw, pad_count = pad_ledger(owner, state, root / TASK_FOLDER, target)
    final = json.loads(raw)
    assert final["orchestration"]["events"][:len(original["orchestration"]["events"])] == original["orchestration"]["events"]
    put(root, TASK, raw)
    put(root, TASK_FOLDER / "TASK.md", owner.render_task_markdown(final).encode())
    catalog = owner.scan_catalog(root / "Tasks", check_projections=False)
    owner.require_valid_catalog(catalog)
    put(root, "Tasks/INDEX.md", owner.render_index_markdown(list(catalog["states"].values()), timestamp).encode())
    return raw, pad_count


def worker(root, label, limit, target, extra, captured_sha):
    assert root.is_relative_to(HERE) and root.name.startswith("forecast-fixture-")
    sys.path.insert(0, str((root / ENGINE).parent))
    import ontology_guards as guard
    from project_app_work import owner_read

    assert Path(guard.__file__) == root / ENGINE and guard.ENGINE_SOURCE_SHA256 == GUARD_SHA
    initial = (root / TASK).read_bytes()
    assert sha(initial) == captured_sha
    pins = update_fixture_pins(root, limit) if label != "installed" else None
    owner = load(root / HELPER, "isolated_forecast_task_owner")
    original = json.loads(initial)
    assert original["revision"] == REVISION
    if extra:
        raw, padding = larger_with_responses(root, owner, original, target, extra)
    elif target:
        raw, padding = make_larger(owner, original, root / TASK_FOLDER, target)
    else:
        raw, padding = initial, 0
    if not extra:
        put(root, TASK, raw)

    def request(selected_root, marker):
        payload = json.loads(REQUEST.read_bytes())
        payload["event"]["event_id"] = f"G6-ISOLATED-CAPACITY-{marker}"
        return {"command": "orchestrate", "project_root": selected_root, "tasks_root": selected_root / "Tasks",
                "selector": checks.SELECTOR, "expected_revision": REVISION + extra, "raw_payload": payload}

    def app_continue():
        started = time.monotonic()
        reader = SimpleNamespace(root=root, package_root=(root / ENGINE).parents[1], project_id="sys4ai-the-aether-flow")
        try:
            continuation = owner_read(reader, "task", "continue", checks.SELECTOR)["continuation"]
            assert continuation["canonical_bytes"] == len(raw) and continuation["sha256"] == sha(raw)
            assert continuation["revision"] == REVISION + extra and "orchestration" not in continuation
            status = "current"
        except Exception as error:
            status = getattr(error, "code", type(error).__name__)
        return {"status": status, "seconds": round(time.monotonic() - started, 5)}

    # Produce ordinary interpreter caches in the disposable project only,
    # as in the already selected capacity verification.
    import py_compile
    for path in (HELPER, str(Path(HELPER).with_name("orchestration_state.py")),
                 str(Path(HELPER).with_name("native_observations.py")),
                 ".agents/skills/manage-subagent-roles/scripts/role_catalog.py"):
        py_compile.compile(str(root / path), doraise=True)

    checks.owner_request = request
    measures = [checks.measure(root, guard, owner, f"{label}-{sample}") for sample in range(2)]
    result = {"case": label, "state_limit": limit, "intent_limit": limit + 1_000_000,
              "isolated_fixture_pins": pins, "added_response_and_event_count": extra,
              "added_test_thread_rows": padding, "guard": measures, "app": app_continue()}
    assert (root / TASK).read_bytes() == raw
    return result


def run():
    live = {path: ref(path) for path in (TASK, CONFIG, ENGINE, POLICY, HELPER, APP)}
    assert live[ENGINE]["sha256"] == GUARD_SHA
    assert json.loads(exact(live[TASK]))["revision"] == REVISION
    selected = json.loads(exact(live[CONFIG]))["profiles"]["guards"]
    verification = json.loads(exact(selected["bootstrap"]))["verification"]
    results = []
    for label, limit, target, extra in CASES:
        with tempfile.TemporaryDirectory(dir=HERE, prefix="forecast-fixture-") as temporary:
            root = Path(temporary).resolve()
            inventory = checks.copy_fixture(root, {"retained_task": live[TASK]}, {"guard_verification_input": verification})
            cmd = [sys.executable, "-B", str(Path(__file__).resolve()), str(root), label,
                   str(limit), str(target or 0), str(extra), live[TASK]["sha256"]]
            executed = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, timeout=55)
            row = {"case": label, "source_inventory": inventory, "worker_exit": executed.returncode}
            if executed.returncode == 0:
                row.update(json.loads(executed.stdout))
            else:
                row["fixture_error"] = executed.stderr[-4500:]
            results.append(row)
            print(json.dumps(row), flush=True)
        assert not root.exists()
    assert all(ref(path) == value for path, value in live.items() if path != TASK)
    report = HERE / "capacity-forecast.json"
    with report.open("xb") as stream:
        stream.write(encoded({"at": datetime.now(timezone.utc).isoformat(), "driver": ref(Path(__file__)),
                              "captured_live_sources": live, "request": ref(REQUEST), "observations": results,
                              "owner_dispatches": 0, "live_writes": 0, "fixture_removed": True}))
    print(json.dumps({"evidence": ref(report)}), flush=True)


if __name__ == "__main__":
    if len(sys.argv) == 1:
        run()
    else:
        fixture, case, maximum, target, extra, checksum = sys.argv[1:]
        value = worker(Path(fixture), case, int(maximum), int(target), int(extra), checksum)
        print(json.dumps(value), flush=True)
