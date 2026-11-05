"""Advance original014 only after the genuinely current installed result."""
from team import *
from track_progress import CMD, PLAN, AUTH
import argparse
import time

parser = argparse.ArgumentParser()
parser.add_argument("--inspection-sha256", required=True)
parser.add_argument("--task-revision", required=True, type=int)
parser.add_argument("--plan-revision", required=True, type=int)
parser.add_argument("--plan-sha256", required=True)
args = parser.parse_args()
s = state()
assert s["revision"] == args.task_revision
terminal = json.loads((BASE / "corpus-round4-integration-terminal.json").read_bytes())
assert terminal["actual_terminal"]["exit_code"] == 0 and "session_id" not in terminal["actual_terminal"]
assert terminal["revision_after"] == s["revision"]
o = s["orchestration"]
assert s["status"] == "open" and o["stage"] == "active"
assert o["writer"] == "/root/migration_manager_g5" and o["generation"] == 5
assert o["assignments"]["G5-CORPUS-IMPL"]["state"] == "completed"
subtask = o["subtasks"]["CORPUS-INVENTORY"]
assert subtask["round"] == 4
sys.path.insert(0, str(ROOT / ".agents/skills/agent-task/scripts"))
import orchestration_state as owner

verified = owner.verified_current(o, "CORPUS-INVENTORY", s, ROOT, TASKDIR)
assert verified["result_id"] == "G5-RESULT-CORPUS-R4"
assert verified["round"] == 4 and verified["baseline"] == subtask["digest"]
assert "G5-CORPUS-IMPL-R4-RESULT" in verified["artifacts"]
result = o["results"][verified["result_id"]]
assert result["assignment_id"] == "G5-CORPUS-IMPL"
assert result["acceptance_id"] == "G5-ACCEPTANCE-CORPUS-R4"
inspection = ref(BASE / "corpus-manager-IMPL-round4-inspection.json")
assert inspection["sha256"] == args.inspection_sha256
assert inspection in verified["inspection"]
observed = json.loads((ROOT / inspection["path"]).read_bytes())
artifact = artifact_ref("G5-CORPUS-IMPL-R4-RESULT")
assert observed["handoff"]["sha256"] == artifact["sha256"]
assert (ROOT / observed["handoff"]["path"]).read_bytes() == (ROOT / artifact["path"]).read_bytes()
assert len(verified["criteria"]) == 3
assert {x["criterion"] for x in verified["criteria"]} == set(subtask["baseline"]["criteria"])
evidence_by_criterion = {x["criterion"]: x["evidence"] for x in verified["criteria"]}
sequence = 0


def call_exact(label, arguments, payload=None):
    global sequence
    sequence += 1
    argv = CMD + arguments
    start = time.monotonic()
    result = subprocess.run(argv, input=json.dumps(payload) if payload is not None else None,
                            capture_output=True, text=True)
    path = BASE / ("corpus-r4-plan-" + str(sequence).zfill(2) + "-" + label + ".json")
    with path.open("x") as stream:
        json.dump({"argv": argv, "payload": payload, "returncode": result.returncode,
                   "seconds": time.monotonic() - start, "stdout": result.stdout,
                   "stderr": result.stderr}, stream, indent=2)
        stream.write("\n")
    value = json.loads(result.stdout)
    assert result.returncode == 0 and value["status"] == "ok", ref(path)
    return value


def progress_exact(label, command, unit_id, payload):
    before = call_exact(label + "-before", ["show", PLAN])
    metadata = before["plan"]
    call_exact(label + "-apply", [command, PLAN, unit_id,
               "--expect-revision", str(metadata["revision"]),
               "--expect-sha256", metadata["sha256"], "--input", "-"],
               dict(payload, authority_basis=AUTH))
    after = call_exact(label + "-after", ["show", PLAN])
    assert after["plan"]["revision"] == metadata["revision"] + 1
    call_exact(label + "-validate", ["validate", PLAN])
    print(json.dumps({"operation": command, "unit": unit_id,
                      "revision": after["plan"]["revision"],
                      "validation": after["plan"]["validation_status"]}), flush=True)
    return after


initial = call_exact("initial", ["show", PLAN])
plan = initial["data"]["canonical"]
assert plan["revision"] == args.plan_revision and plan["status"] == "in_progress"
assert initial["plan"]["sha256"] == args.plan_sha256
units = {row["task_id"]: row for row in plan["tasks"]}
unit = units["TASK-014"]
assert unit["status"] == "in_progress"
assert units["TASK-009"]["status"] == units["TASK-012"]["status"] == units["TASK-013"]["status"] == "completed"
assert units["TASK-015"]["status"] == "blocked"
assert unit["acceptance_criteria"] == subtask["baseline"]["criteria"]
assert len(unit["verification_steps"]) == 3
for index, (criterion, step) in enumerate(zip(unit["acceptance_criteria"], unit["verification_steps"]), 1):
    progress_exact("criterion-" + str(index), "record-evidence", "TASK-014", {
        "evidence_type": "inspection", "result_status": "passed",
        "description": "Criterion: " + criterion + " Planned verification: " + step,
        "locator_or_command": artifact["path"] + " SHA256 " + artifact["sha256"] +
                              "; " + inspection["path"] + " SHA256 " + inspection["sha256"],
        "observed_result": evidence_by_criterion[criterion],
        "verification_level": "runtime_observed", "observation_source": "agent",
        "summary": "Record current original014 criterion " + str(index) +
                   " from the genuine same-owner installed map, complete selected inventory, actual preservation and manager verification."
    })
progress_exact("complete014", "update-task", "TASK-014", {
    "patch": {"status": "completed", "blocker_reason": None},
    "summary": "The current full corpus inventory and exact map integration satisfy all three original014 criteria after actual independent proposals, mapped reviews, distinct senior acceptance, separate implementation and owner verification. Historical corrections, all three distinct exposure incidents and all later scientific obligations remain."
})
final = progress_exact("activate015", "update-task", "TASK-015", {
    "patch": {"status": "in_progress", "blocker_reason": None},
    "summary": "Resume original015 Foundations after genuine current corpus integration. Freeze its complete current packet and home-owner workload through the original category, role, settings, input and native admission gates. Actual dependency-ordered formalization, precise unresolved obligations and source-faithful native content remain required; no team is dispatched by this plan event."
})
final_plan = final["data"]["canonical"]
assert len(final_plan["requirements"]) == len(plan["requirements"]) == 33
assert len(final_plan["tasks"]) == len(plan["tasks"]) == 34
definition_keys = ("task_id", "title", "action", "acceptance_criteria", "dependencies",
                   "design_basis", "parallel_group", "phase_id", "requirement_ids",
                   "risks", "target_artifacts", "verification_steps")
requirement_keys = ("requirement_id", "title", "outcome", "intent", "dependencies",
                    "acceptance_criteria", "negative_requirements", "source_ids")
for field, keys in (("tasks", definition_keys), ("requirements", requirement_keys)):
    assert [{k: row[k] for k in keys} for row in final_plan[field]] == [
        {k: row[k] for k in keys} for row in plan[field]]
assert state()["revision"] == s["revision"]
print(json.dumps({"task_revision": state()["revision"], "plan_revision": final["plan"]["revision"],
                  "next": "Observe this wrapper terminal, then prepare the complete current Foundations definition and original full team."}), flush=True)
