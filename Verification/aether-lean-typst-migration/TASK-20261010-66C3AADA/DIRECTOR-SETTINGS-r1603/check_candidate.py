"""Exercise staged helpers with the exact paused snapshot and no live writes."""

import copy
import hashlib
import json
from pathlib import Path
import sys
import tempfile
import time


STAGE = Path(__file__).resolve().parent
ROOT = STAGE.parents[3]
sys.path.insert(0, str(STAGE / "candidate/.agents/skills/agent-task/scripts"))
import task_state as owner


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def reference(path):
    return {"path": path.relative_to(ROOT).as_posix(), "sha256": digest(path.read_bytes())}


def require_rejection(code, function, *args):
    try:
        function(*args)
    except (owner.TaskError, owner.orch.OrchestrationError) as failure:
        assert failure.code == code, (code, failure.code, str(failure))
        return
    raise AssertionError("Unexpected acceptance: " + code)


def canonical_event(task, event_id, actor, kind, data):
    return {
        "event_id": event_id,
        "actor": actor,
        "execution_id": task["orchestration"]["execution_id"],
        "generation": task["orchestration"]["generation"],
        "kind": kind,
        "data": data,
    }


def with_response(task, orchestration, status):
    timestamp = task["updated_at"]
    fields = ("current_summary", "next_step", "blockers", "open_questions")
    result = owner.apply_state_updates(task, {name: task[name] for name in fields}, status, timestamp)
    result["orchestration"] = orchestration
    sequence = result["response_count"]
    result["last_response"] = {
        "response_id": owner.canonical_response_id(sequence),
        "sequence": sequence,
        "created_at": timestamp,
        "path": "responses/" + owner.canonical_response_filename(sequence, timestamp),
        "supersedes_response_id": None,
    }
    return owner.canonical_state(result)


def check_transition(task, event, folder):
    with owner.orch.using_retained_verifications(owner.retained_task_verifications(task, folder)):
        orchestration, artifacts = owner.orch.apply(task, event, ROOT, folder)
    assert artifacts == []
    result = with_response(task, orchestration, task["status"])
    encoded = owner.task_json_text(result, folder)
    assert owner.validate_state_shape(result, folder, encoded) == []
    intent = {
        "schema_version": 2,
        "command": "orchestrate",
        "actor": event["actor"],
        "execution_id": event["execution_id"],
        "generation": event["generation"],
        "task_id": task["task_id"],
        "expected_revision": task["revision"],
        "event_id": event["event_id"],
        "event_sha256": owner.orch.hash_json(event),
        "pre_state_sha256": digest(owner.task_json_text(task, folder).encode()),
        "post_state_sha256": digest(encoded.encode()),
        "planned_state": result,
    }
    assert owner.intent_capacity(intent, folder) == 9_000_000
    assert len(owner.transaction_intent_text(intent, folder).encode()) < 9_000_000
    return result, intent


def current_role(name):
    catalog_path = STAGE / "role-catalog.json"
    rows = json.loads(catalog_path.read_bytes())["valid_roles"]
    row = next(row for row in rows if row["name"] == name)
    return {
        "name": name,
        "agents_path": row["agents_file"],
        "role_path": row["role_file"],
        "agents_sha256": row["agents_sha256"],
        "role_sha256": row["role_sha256"],
        "catalog": reference(catalog_path),
    }


start = time.monotonic()
dry_run = json.loads((STAGE / "replacement-dry-run.json").read_bytes())
audit = json.loads((STAGE / "dependency-reuse-audit.json").read_bytes())
folder = (ROOT / dry_run["task"]["path"]).parent
task, raw = owner.read_task_json(folder)
assert digest(raw.encode()) == dry_run["task"]["sha256"]
assert owner.task_json_text(task, folder) == raw
assert owner.state_capacity(task, folder) == 8_000_000
assert owner.state_capacity(task, None) == 1_000_000
assert owner.validate_state_shape(task, folder, raw) == []

successor, replacement_intent = check_transition(task, dry_run["event_fixture"], folder)
assert successor["revision"] == 1604
assert successor["orchestration"]["generation"] == 6
assert successor["orchestration"]["writer"] == "/root"
assert successor["orchestration"]["manager_id"] is None
assert successor["orchestration"]["events"][:-1] == task["orchestration"]["events"]
for key in ("subtasks", "candidates", "reviews", "syntheses", "results", "artifacts", "acceptances"):
    assert successor["orchestration"][key] == task["orchestration"][key]
for key, value in (
    ("actor", "/root/migration_manager_g5"),
    ("event_sha256", "0" * 64),
    ("pre_state_sha256", "0" * 64),
    ("generation", 6),
):
    require_rejection("TASK_CAPACITY_INTENT", owner.intent_capacity, {**replacement_intent, key: value}, folder)

for mutation in ("prefix", "replacement", "writer", "generation"):
    changed = copy.deepcopy(successor)
    extension = changed["orchestration"]
    if mutation == "prefix":
        extension["events"][600]["actor"] = "/root"
        assert extension["events"][600] != successor["orchestration"]["events"][600]
    elif mutation == "replacement":
        extension["events"][-1]["data"]["user_authorized"] = False
    elif mutation == "writer":
        extension["writer"] = "/root/unrelated"
    else:
        extension["generation"] = 7
    require_rejection("TASK_CAPACITY_ANCESTRY", owner.state_capacity, changed, folder)

# The remaining native receipts are deliberately synthetic fixture data. No
# control operation is invoked and no canonical Task or Plan file is written.
fixture_ref = reference(STAGE / "current-turn-settings.json")
old_manager = task["orchestration"]["assignments"]["MANAGER-G5"]
role = current_role("task-manager")
settings = {"mode": "verified_inheritance", "model": None, "effort": None, "evidence": [fixture_ref]}
runtime = {
    "tools": ["spawn_agent", "list_agents", "send_message", "followup_task", "interrupt_agent"],
    "depth": 2,
    "available_slots": 1,
    "evidence": [fixture_ref],
}
fit = {
    **old_manager["fit"],
    "writes": [(STAGE / "fixture-manager-writes").relative_to(ROOT).as_posix()],
    "authority": "Isolated fixture. No native or canonical write authority.",
}
reservation = canonical_event(successor, "FIXTURE-G6-RESERVE", "/root", "manager.reserve", {
    "assignment_id": "MANAGER-G6",
    "role": role,
    "fit": fit,
    "runtime": runtime,
    "settings": settings,
    "context": [fixture_ref],
    "source_refs": [dry_run["handoff"]],
    "authority": "Isolated fixture checking the reviewed continuation.",
    "bootstrap_receipt": {"tool": "collaboration.list_agents", "result": {"agents": [{"agent_name": "/root", "agent_status": "running"}]}},
})
reserved, _ = check_transition(successor, reservation, folder)
assert reserved["orchestration"]["stage"] == "reserved"
new_manager = "/root/migration_manager_g6"
receipt = canonical_event(reserved, "FIXTURE-G6-RECEIPT", "/root", "manager.receipt", {
    "assignment_id": "MANAGER-G6",
    "receipt": {"tool": "collaboration.spawn_agent", "result": {"task_name": new_manager}},
})
recorded, _ = check_transition(reserved, receipt, folder)
assert recorded["orchestration"]["stage"] == "receipt_recorded"
activate = canonical_event(recorded, "FIXTURE-G6-ACTIVATE", "/root", "manager.activate", {
    "assignment_id": "MANAGER-G6",
    "role_reads": {
        "agents_sha256": role["agents_sha256"],
        "role_sha256": role["role_sha256"],
        "evidence": "Synthetic acknowledgement for the isolated owner fixture.",
    },
})
activated, activation_intent = check_transition(recorded, activate, folder)
extension = activated["orchestration"]
assert extension["writer"] == new_manager and extension["stage"] == "active"
require_rejection("TASK_CAPACITY_INTENT", owner.intent_capacity, {**activation_intent, "event_id": "OTHER"}, folder)
resume = {"actor": new_manager, "generation": 6, "execution_id": extension["execution_id"]}
owner.orch.lifecycle(activated, resume, "update", "open", ROOT, folder)
activated = with_response(activated, extension, "open")
extension = activated["orchestration"]
encoded = owner.task_json_text(activated, folder)
assert owner.validate_state_shape(activated, folder, encoded) == []
assert owner.intent_capacity({
    **resume, "schema_version": 2, "command": "update", "task_id": activated["task_id"],
    "expected_revision": activated["revision"] - 1, "planned_state": activated,
    "post_state_sha256": digest(encoded.encode()),
}, folder) == 9_000_000

source = owner.retained_task_verifications(activated, folder)
expected = {
    sid: row["predecessor"]["verification_sha256"]
    for sid, row in audit["prior_verified_subtasks"].items()
    if row["predecessor"]["status"] == "pass"
}
with owner.orch.using_retained_verifications(source):
    for sid, expected_hash in expected.items():
        result = owner.orch.verified_current(extension, sid, activated, ROOT, folder)
        assert owner.orch.hash_json(result) == expected_hash, sid
    require_rejection("ORCH_VERIFICATION_STALE", owner.orch.verified_current, extension, "CAPACITY-MAINTENANCE", activated, ROOT, folder)
    require_rejection("ORCH_PRODUCER", owner.orch.producer, extension, "G5-FOUNDATIONS-A")
    owner.orch.current_subtask(extension, "FOUNDATIONS", activated, ROOT, folder)
require_rejection("ORCH_VERIFICATION_STALE", owner.orch.verified_current, extension, "BASELINE", activated, ROOT, folder)

subtask = extension["subtasks"]["FOUNDATIONS"]
old_solver = task["orchestration"]["assignments"]["G5-FOUNDATIONS-A"]
common = folder / "artifacts/orchestration" / ("baseline_" + subtask["digest"] + ".json")
new_solver_id = "G6-FOUNDATIONS-A-FIXTURE"
solver_fit = {
    **old_solver["fit"],
    "writes": [(folder / "artifacts/orchestration/work" / new_solver_id).relative_to(ROOT).as_posix()],
    "authority": "Isolated dependency and assignment fixture.",
}
solver_event = canonical_event(activated, "FIXTURE-G6-FOUNDATIONS-A", new_manager, "assignment.reserve", {
    "assignment_id": new_solver_id,
    "subtask_id": "FOUNDATIONS",
    "slot": old_solver["slot"],
    "role": current_role(old_solver["role"]["name"]),
    "fit": solver_fit,
    "runtime": runtime,
    "settings": settings,
    "context": [reference(common)],
})
solver_reserved, _ = check_transition(activated, solver_event, folder)
assert solver_reserved["orchestration"]["assignments"][new_solver_id]["state"] == "reserved"
assert solver_reserved["orchestration"]["assignments"][new_solver_id]["generation"] == 6

superseded = copy.deepcopy(activated)
new = superseded["orchestration"]
prior = new["subtasks"]["BASELINE"]["verified"][-1]
new_id = "FIXTURE-NEW-BASELINE-RESULT"
new["results"][new_id] = {**new["results"][prior["result_id"]], "result_id": new_id}
new["events"].append({"kind": "result.record", "generation": 6, "execution_id": new["execution_id"], "data": {"result_id": new_id}})
with owner.orch.using_retained_verifications(source):
    require_rejection("ORCH_VERIFICATION_STALE", owner.orch.verified_current, new, "BASELINE", superseded, ROOT, folder)

with tempfile.TemporaryDirectory(prefix="aether-settings-fixture-") as tmp:
    isolated = Path(tmp)
    (isolated / "project.json").write_bytes((ROOT / "project.json").read_bytes())
    isolated_folder = isolated / folder.relative_to(ROOT)
    isolated_folder.mkdir(parents=True)
    selected = owner.capacity_policy(folder)["successor"]
    changed_snapshot = isolated / selected["predecessor"]["path"]
    changed_snapshot.parent.mkdir(parents=True)
    changed_snapshot.write_bytes(b"changed predecessor")
    require_rejection("TASK_CAPACITY_PREIMAGE", owner.retained_task_verifications, activated, isolated_folder)

assert reference(folder / "task.json") == dry_run["task"]
assert reference(ROOT / dry_run["plan"]["path"]) == dry_run["plan"]
print(json.dumps({
    "status": "passed_staged_owner_and_dependency_checks",
    "native_controls_exercised": 0,
    "synthetic_fixture_transitions": 5,
    "exact_replacement_dry_run": True,
    "revalidated_historical_dependencies": sorted(expected),
    "stale_capacity_maintenance_still_rejected": True,
    "foundations_first_solver_reservation_fixture": "pass",
    "canonical_task_and_plan_unchanged": True,
    "seconds": round(time.monotonic() - start, 3),
}, indent=2))
