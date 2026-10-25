"""Inspect actual admission receipts and prepare unchanged round-two releases."""
import hashlib
import json
from pathlib import Path
import subprocess
from datetime import datetime, timezone

ROOT = Path.cwd()
BASE = Path(__file__).resolve().parent
TASK = Path("Tasks/Task-full-lean-4-and-typst-migration-2026-10-10--66C3AADA/task.json")
WORK = TASK.parent / "artifacts/orchestration/work"
EXPECTED = "dbe3c531f95279068aa2bc3409561079a13ad1ab3fe44ba8032ce0635772a308"
checked = {}


def ref(path):
    p = Path(path)
    if p.is_absolute():
        p = p.relative_to(ROOT)
    b = (ROOT / p).read_bytes()
    return {"path": str(p), "sha256": hashlib.sha256(b).hexdigest(), "bytes": len(b)}


def check(r):
    actual = ref(r["path"])
    assert actual["sha256"] == r["sha256"], r["path"]
    if "bytes" in r:
        assert actual["bytes"] == r["bytes"], r["path"]
    checked[(actual["path"], actual["sha256"])] = actual


def references(value):
    if isinstance(value, dict):
        if "path" in value and "sha256" in value:
            check(value)
        for item in value.values():
            references(item)
    elif isinstance(value, list):
        for item in value:
            references(item)


def read(path):
    value = json.loads((ROOT / path).read_text())
    check(ref(path))
    references(value)
    return value


def save(name, value):
    p = BASE / name
    with p.open("x") as f:
        f.write(json.dumps(value, indent=2) + "\n")
    return ref(p)


task_ref = ref(TASK)
assert task_ref["sha256"] == EXPECTED
state = json.loads((ROOT / TASK).read_text())
orch = state["orchestration"]
assert state["revision"] == 1005 and state["status"] == "open"
assert orch["writer"] == "/root/migration_manager_g5"
assert orch["manager_id"] == "MANAGER-G5" and orch["generation"] == 5
assert orch["stage"] == "active"
participants = {}
all_pids = [86497, 86499, 86503, 86515, 86536, 86537, 86538, 86539, 86543]
for short in ("RA", "RB"):
    aid = "G5-CORPUS-" + short
    a = orch["assignments"][aid]
    assert a["state"] == "active" and a["round"] == 2
    assert a["native_id"] == "/root/migration_manager_g5/corpus_" + short.lower()
    assert a["role_reads"] is not None
    assert a["baseline"] == orch["subtasks"]["CORPUS-INVENTORY"]["digest"]
    own = WORK / aid / "round2"
    cp = BASE / ("contract-" + aid + "-round2.json")
    contract = read(cp)
    assert a["fit"]["writes"] == contract["writes"]
    assert ref(cp)["sha256"] in a["input_receipt"]["artifact_sha256s"]
    check({"path": contract["role"]["agents_path"], "sha256": contract["role"]["agents_sha256"]})
    check({"path": contract["role"]["role_path"], "sha256": contract["role"]["role_sha256"]})
    if short == "RA":
        handoff = own / "admission-checkpoint-handoff.json"
        terminal = own / "checkpoint-shell-terminal.json"
        capture = own / "admission-task1005.json"
        records = ["admission-check.json", "checkpoint-start-resume.json", "checkpoint-shared-interface.json", "checkpoint-pending.json"]
    else:
        handoff = own / "checkpoint-summary.json"
        terminal = own / "checkpoint-terminal.json"
        capture = own / "task-admission-r1005.json"
        records = ["admitted-scope.json", "start-resume-checkpoint.json", "shared-interface-checkpoint.json", "pending-checkpoint.json"]
    read(handoff)
    terminal_value = read(terminal)
    assert terminal_value.get("actual_exit_code", terminal_value.get("exit_code")) == 0
    assert ref(capture)["sha256"] == EXPECTED
    for i, name in enumerate(records):
        value = read(own / name)
        assert value.get("exit_code", value.get("returncode")) == 0
        assert value["stderr"] == ""
        before = value.get("before_task", value.get("task_before"))
        after = value.get("after_task", value.get("task_after"))
        assert before["revision"] == after["revision"] == 1005
        assert before["sha256"] == after["sha256"] == EXPECTED
        if i == 0:
            actual_scope = value.get("return")
            if actual_scope is None:
                actual_scope = json.loads(value["stdout"])["admitted_scope"]
            assert actual_scope == str(ROOT / WORK / aid)
        else:
            payload = json.loads(value["stdout"])
            assert payload["remaining"] == 0
            assert payload["requests" if i == 3 else "items"] == []
    participants[short] = {
        "assignment": aid,
        "contract": ref(cp),
        "read_acknowledgement": ref(own / "read-acknowledgement.json"),
        "checkpoint_handoff": ref(handoff),
        "terminal": ref(terminal),
        "capture": ref(capture),
        "read_inspection": ref(BASE / ("corpus-" + short + "-round2-read-inspection.json")),
        "actual_checkpoint_session": 78870 if short == "RA" else 11800,
        "actual_checkpoint_terminal": "21d7f4" if short == "RA" else "926428",
    }

incident_path = WORK / "G5-CORPUS-RB/round2/checkpoint-search-exposure.json"
addendum_path = WORK / "G5-CORPUS-RB/round2/checkpoint-search-exposure-addendum.json"
incident = read(incident_path)
addendum = read(addendum_path)
assert incident["terminal"]["chunk_id"] == "8932b0"
assert addendum["recognized_visible_snapshot_content"]["current_peer_material_recognized"] == []
process = subprocess.run(["ps", "-p", ",".join(map(str, all_pids)), "-o", "pid=,ppid=,stat=,command="], capture_output=True, text=True)
assert process.returncode == 1 and process.stdout == "" and process.stderr == ""

policy = TASK.parent / "artifacts/orchestration/G5-POLICY-CORPUS-INVENTORY.json"
prefix = [str(ROOT / ".venv/bin/python"), "-B", "-u", ".agents/skills/collaborate/scripts/collaborate.py",
          "--project-root", str(ROOT), "--task-path", str(TASK), "--assignment", "MANAGER-G5",
          "--actor", "/root/migration_manager_g5", "--execution", "EXEC-LEAN-TYPST-20261010",
          "--generation", "5", "--policy-path", str(policy), "--policy-sha256", ref(policy)["sha256"]]


def call(name, suffix):
    argv = prefix + suffix
    result = subprocess.run(argv, capture_output=True, text=True)
    receipt = save(name, {"argv": argv, "exit_code": result.returncode, "stdout": result.stdout, "stderr": result.stderr})
    assert result.returncode == 0, receipt
    return receipt, json.loads(result.stdout)


digest_ref, digest = call("corpus-reviewers-round2-manager-digest.json", ["digest", "--subtask", "CORPUS-INVENTORY", "--items", "20"])
assert digest["remaining"] == 0 and digest["items"] == []
snapshot_payload = save("corpus-reviewers-round2-snapshot-payload.json", {"operation_id": "corpus-reviewers-r2-r1005", "selected_ids": []})
snapshot_receipt, snapshot = call("corpus-reviewers-round2-snapshot-receipt.json", ["snapshot", "--payload-file", snapshot_payload["path"]])
assert ref(TASK) == task_ref
disposition = save("corpus-RB-round2-checkpoint-exposure-disposition.json", {
    "kind": "attributable_reviewer_context_exception_disposition",
    "manager": "/root/migration_manager_g5", "task_revision": 1005,
    "created_at": datetime.now(timezone.utc).isoformat(),
    "incident": ref(incident_path), "addendum": ref(addendum_path),
    "assessment": {
        "observed": "The broad rg searched two installed collaboration documents and the reviewer's own historical namespace. Recognized returned content was own round-one native delivery metadata and historical IF/projector synthesis identifiers. The exact trailing snapshot filename/revision was not visible. This is an actual context-boundary exception.",
        "temporal_attribution": "The reviewer reports that only its round-two read acknowledgement existed then; its genuine Task1005 capture was produced afterward. The current capture is exact. This retains the owner's reported chronology; manager does not invent an independent pre-exposure timestamp or full-output record.",
        "unknown": "Truncated omitted output was not recovered; no complete-content or pristine-context claim is made. No current peer scientific argument or verdict was recognized. Unknown content is not proof that no historical peer material was present.",
        "decision": "Continue the same current assigned review with this explicit exposure attribution. The inspected record establishes no changed problem input, candidate, conclusion or recognized current peer verdict requiring a material rebind. This is a bounded operational materiality decision, not a certification of pristine independence or a scientific pass.",
        "first_assessment": "Preserve a genuine immutable current assigned-candidate first assessment before other current verdicts, disclose this exception, and distinguish it from the already disclosed solver-B memory incident. Do not claim a new clean-context initial pass.",
        "escalation": "Any subsequently recognized current peer scientific or verdict exposure, changed scientific input, or substantive defect returns to the manager for the normal affected-owner stop/reconciliation and current input/review gates."
    },
    "continuation_limits": [
        "No recovery or repetition of the broad search; use explicitly named sources and bounded fields.",
        "No peer proposal or current other-reviewer verdict access before the first-assessment barrier.",
        "Keep the unchanged contract, common inputs, candidate bytes, original three criteria and six-role team.",
        "Retain the incident/addendum and this disposition in the first assessment, final review and later senior/manager context.",
        "No new Task event, scientific input, scientific verdict, knowledge publication or owner transfer is created by this evidence record."
    ],
    "separate_solver_incident": ref(BASE / "corpus-B-round2-input-boundary-disposition.json")
})
inspection = save("corpus-reviewers-round2-admission-inspection.json", {
    "status": "passed_checkpoint_admission_only", "task": task_ref, "revision": 1005,
    "participants": participants, "manager_digest": digest_ref,
    "manager_snapshot_receipt": snapshot_receipt, "manager_snapshot": snapshot,
    "process_observation": {"argv": process.args, "exit_code": process.returncode, "stdout": process.stdout, "stderr": process.stderr},
    "reference_count": len(checked), "reference_bytes": sum(x["bytes"] for x in checked.values()),
    "checked_references": list(checked.values()), "unexpected_mismatches": [],
    "RB_context_disposition": disposition,
    "limits": "No current candidate scientific verdict or first assessment. Actual checkpoint terminal receipts are attributed to each owner and independently supported by current PID absence. Empty eligible board coverage does not erase historical material."
})
for short, participant in participants.items():
    release = {
        "task_revision": 1005, "task_sha256": EXPECTED,
        "assignment_id": participant["assignment"],
        "native_id": "/root/migration_manager_g5/corpus_" + short.lower(), "round": 2,
        "contract": participant["contract"], "read_acknowledgement": participant["read_acknowledgement"],
        "read_commit_revision": 1004 if short == "RA" else 1005,
        "admitted_checkpoint": participant["checkpoint_handoff"],
        "terminal": participant["terminal"], "admission_inspection": inspection,
        "release": "NEW substantive current mapped corpus review release under the unchanged exact contract. Complete the current assigned-candidate semantic, source, relation, evidence-lineage and original three-criterion assessment across all nine papers. Preserve an immutable own current first assessment before any other current reviewer verdict or comparative feedback; report only its path/hash and actual process state. Reuse exact unchanged successful public validation with current dependencies where permitted; no repeated long reader solely because ownership advances. Run genuine affected checks when required. Complete actual qualified research_draft/all-page delivery and remaining participant checkpoints, then stop all owned processes/writes and return exact immutable handoff plus real terminals.",
        "limits": "No current peer candidate access, source/framework/profile/qualification/proof changes, canonical writes, extra delegation, Git or external distribution. Preserve failures and current-versus-historical evidence. All original later proof and implementation duties remain."
    }
    if short == "RB":
        release["own_checkpoint_context_exception"] = disposition
        release["context_instruction"] = "Preserve both distinct incidents honestly. This operational disposition grants no scientific pass and no pristine-context claim; return any concrete material exposure or defect through the existing owner route. Do not broaden memory or namespace searches."
    rr = save("corpus-release-" + short + "-round2.json", release)
    print(json.dumps(rr), flush=True)
print(json.dumps({"inspection": inspection, "disposition": disposition, "task_unchanged": ref(TASK) == task_ref}), flush=True)
