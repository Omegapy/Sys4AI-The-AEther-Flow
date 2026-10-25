"""Serial actual plan tracking after genuine current PROJECTOR verification."""
from team import *
from track_progress import CMD, PLAN, AUTH
import time

s = state()
v = s["orchestration"]["subtasks"]["PROJECTOR"]["verified"][-1]
assert v["result_id"] == "G5-RESULT-PROJECTOR-R6" and v["round"] == 6
assert s["orchestration"]["assignments"]["G5-PROJECTOR-IMPL"]["state"] == "completed"
assessment = json.loads((BASE / "projector-final-manager-assessment-round6.json").read_bytes())
assert assessment["eligible"] and not assessment["pending"]
sequence = 0

def call_exact(label, args, payload=None):
    global sequence
    sequence += 1
    argv = CMD + args
    start = time.monotonic()
    r = subprocess.run(argv, input=json.dumps(payload) if payload is not None else None,
                       capture_output=True, text=True)
    p = BASE / ("projector-r6-plan-" + str(sequence).zfill(2) + "-" + label + ".json")
    with p.open("x") as f:
        json.dump({"argv": argv, "payload": payload, "returncode": r.returncode,
                   "seconds": time.monotonic() - start, "stdout": r.stdout,
                   "stderr": r.stderr}, f, indent=2)
        f.write("\n")
    out = json.loads(r.stdout)
    assert r.returncode == 0 and out["status"] == "ok", ref(p)
    return out

def progress_exact(label, command, task, payload):
    before = call_exact(label + "-before", ["show", PLAN])
    metadata = before["plan"]
    result = call_exact(label + "-apply", [
        command, PLAN, task, "--expect-revision", str(metadata["revision"]),
        "--expect-sha256", metadata["sha256"], "--input", "-"
    ], dict(payload, authority_basis=AUTH))
    after = call_exact(label + "-after", ["show", PLAN])
    checked = call_exact(label + "-validate", ["validate", PLAN])
    print(json.dumps({"operation": command, "task": task,
                      "revision": after["plan"]["revision"],
                      "validation": after["plan"]["validation_status"]}), flush=True)
    return after

initial = call_exact("initial", ["show", PLAN])
plan = initial["data"]["canonical"]
unit = next(x for x in plan["tasks"] if x["task_id"] == "TASK-009")
assert unit["status"] == "in_progress"
assert unit["acceptance_criteria"] == [x["criterion"] for x in v["criteria"]]
assert len(unit["verification_steps"]) == 3
for index, (criterion, step) in enumerate(zip(v["criteria"], unit["verification_steps"]), 1):
    progress_exact("criterion-" + str(index), "record-evidence", "TASK-009", {
        "evidence_type": "inspection", "result_status": "passed",
        "description": "Criterion: " + criterion["criterion"] + " Planned verification: " + step,
        "locator_or_command": str((BASE / "projector-final-manager-inspection-round6.json").relative_to(ROOT))
        + "; Verification/aether-lean-typst-migration/" + TASK
        + "/work/G5-PROJECTOR-IMPL/round6-final/terminal-handoff.json",
        "observed_result": criterion["evidence"]
        + " Actual current public validations and genuine current integrated reviews are distinct "
        "from the preserved original native campaign and its measured resource evidence.",
        "verification_level": "runtime_observed", "observation_source": "agent",
        "summary": "Record exact current original009 criterion " + str(index)
        + " after actual complete six-role R6 workflow and stopped implementation."
    })
progress_exact("complete009", "update-task", "TASK-009", {
    "patch": {"status": "completed", "blocker_reason": None},
    "summary": "Original009 current evidence verified: actual positive formal acceptance with genuine "
    "current RB reviews, both intended causal errors, exact original restoration and twelve-operation "
    "resource applicability, then final current positive reopening. No new native proof run or source "
    "mutation. Original scientific limits and all later migration scope remain."
})
final = progress_exact("resume012", "update-task", "TASK-012", {
    "patch": {"status": "in_progress", "blocker_reason": None},
    "summary": "Current original009 and delivery prerequisites restored. Continue the same pilot owner "
    "for affected exact result/correspondence/delivery bindings under original012 then013, preserving "
    "prior completed outcomes, two write roots and all six criteria. Original014 corpus links and "
    "015 Foundations remain later full scope."
})
print(json.dumps({"plan_revision": final["plan"]["revision"],
                  "plan_status": final["plan"]["plan_status"],
                  "next": "Exact same-owner pilot successor preparation/admission; no dispatch by this script."}), flush=True)
