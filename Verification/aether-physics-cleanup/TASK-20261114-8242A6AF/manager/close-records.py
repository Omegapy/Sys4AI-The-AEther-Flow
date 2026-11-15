from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import json
import subprocess
import sys

helper = spec_from_file_location("task_evidence", Path(__file__).with_name("record-task-evidence.py"))
owner = module_from_spec(helper)
helper.loader.exec_module(owner)

HANDOFF = owner.WORK_DIR / "HANDOFF.json"
READBACK = owner.MANAGER_DIR / "successor-readback.json"
BOARD_OBSERVATION = owner.MANAGER_DIR / "board-material-read.json"
NATIVE_STATUS = owner.MANAGER_DIR / "worker-completed-roster.json"
REGRESSION = owner.MANAGER_DIR / "focused-native-regression.txt"
RESULT_ID = "cleanup-qualified-runtime"
ARTIFACT_ID = "cleanup-worker-handoff-v1"
DECISION_ID = "cleanup-reader-scope-disposition-v1"


def read(path):
    return json.loads(Path(path).read_bytes())


def board(command, *arguments, payload=None):
    current = owner.task()
    orch = current["orchestration"]
    policy = orch["artifacts"]["cleanup-policy-v1"]
    argv = [".venv/bin/python", "-B", ".agents/skills/collaborate/scripts/collaborate.py",
            "--project-root", str(Path.cwd()), "--task-path", str(owner.TASK_PATH),
            "--assignment", owner.MANAGER, "--actor", owner.ACTOR,
            "--execution", orch["execution_id"], "--generation", str(orch["generation"]),
            "--policy-path", str(owner.TASK_PATH.parent / policy["path"]),
            "--policy-sha256", policy["sha256"], command, *arguments]
    if payload:
        path = owner.MANAGER_DIR / f"board-{command}-input.json"
        owner.store(path, payload)
        argv.extend(["--payload-file", str(path)])
    result = subprocess.run(argv, capture_output=True, timeout=40)
    if result.returncode:
        raise RuntimeError(result.stdout.decode())
    return json.loads(result.stdout)


def inspect_handoff():
    worker = read(HANDOFF)
    audit = read(READBACK)
    assert worker["status"] == "committed" and audit["exact_patch"]["cleanup_seconds"] == 60
    assert audit["successor"]["delivery_runtime"] == worker["qualified"]["delivery_profile"]
    assert audit["successor"]["native"]["qualification"] == worker["qualified"]["native_qualification"]
    assert audit["successor"]["pdf"]["qualification"] == worker["qualified"]["pdf_qualification"]
    assert audit["fresh_lean_import"]["qualification"] == worker["qualified"]["import_qualification"]
    assert len(audit["successor"]["native"]["cases"]) == 8 and len(audit["successor"]["pdf"]["cases"]) == 4
    assert len(audit["fresh_lean_import"]["checks"]) == 4
    assert audit["formal_provenance"]["exact_receipts"] == 10 and audit["formal_provenance"]["exact_exports"] == 29
    assert audit["archived_family"]["canonical_pdfs_reopened"] == 9
    assert audit["archived_family"]["recorded_review_and_preview_pages_reopened"] == 118
    assert audit["archived_family"]["live_freshness"]["code"] == "delivery_implementation_changed"
    assert audit["formal_provenance"]["live_transition"]["error"] == "Inspected evidence bytes changed: tools/physics/run_confined.py"
    assert audit["retained_companion"]["status"] == "historical"
    for ref in worker["checks"] + worker["changes"]:
        assert owner.ref(ref["path"]) == ref
    assert "Ran 6 tests" in REGRESSION.read_text() and REGRESSION.read_text().rstrip().endswith("OK")
    return worker, audit


def criteria():
    checks = [
        "Exact approved two-file patch, source digests, updated PDF pin, and deterministic clock checks show 46-second late reap and no additional wait at the 60-second hard cleanup limit.",
        "The installed native owner reopens eight actual Lean/Lake/Typst cases. A separate fresh Lean compile/import/trusted-export/leanchecker replay fixture qualified.",
        "The installed PDF owner reopens boundary, timeout, cancellation and rendered inspection; the integrated Typst-to-PDF fixture also rendered successfully.",
        "The runtime guide resolves the independently reopened integrated successor. Exact old records, the manuscript family PDFs and recorded page evidence remain attributable. The predecessor formal and v2 delivery live readers fail the exact edition checks and are disclosed separately.",
    ]
    return [dict(criterion=criterion, evidence=check)
            for criterion, check in zip(owner.task()["definition_of_done"], checks, strict=True)]


def deliver():
    worker, audit = inspect_handoff()
    current = owner.task()
    orch = current["orchestration"]
    info = orch["subtasks"][owner.SUBTASK]
    observation = board("list", "--items", "20", "--subtask", owner.SUBTASK)
    assert observation["remaining"] == 0
    entries = [row for row in observation["items"] if row["message"]["material"]]
    selected = [row["message"]["message_id"] for row in entries]
    assert selected == ["physics-cleanup-worker.prior_runner_read_notice"]
    owner.store(BOARD_OBSERVATION, observation)
    before = board("snapshot", payload={"operation_id": "before-verification", "selected_ids": selected})
    owner.store(owner.MANAGER_DIR / "board-before-verification-ref.json", before)
    message = entries[0]["message"]
    receipt = board("acknowledge", payload={"operation_id": "acknowledge-reader-finding",
                    "mid": message["message_id"], "state": "acknowledged",
                    "evidence": f"Inspected the exact message and reproduced both legacy outcomes in {owner.ref(READBACK)}."})
    owner.store(owner.MANAGER_DIR / "board-acknowledgement-ref.json", receipt)
    scope_review = {"message": entries[0]["source"], "qualified_current_runtime": audit["successor"]["delivery_runtime"],
                    "fresh_lean_import": audit["fresh_lean_import"]["qualification"],
                    "historical_formal_reader": audit["formal_provenance"]["live_transition"],
                    "historical_delivery_reader": audit["archived_family"]["live_freshness"],
                    "exact_attestation": owner.ref(READBACK),
                    "disposition": "New runner qualification and current runtime selection verified. Exact predecessor input, records, outputs and reviews retained for attributable historical evidence. Existing live predecessor readers reject edition drift and have no qualification on the successor.",
                    "scope": "The approved mechanical patch and runtime qualification cover native tooling and leave research and prior review sources as historical evidence."}
    review_path = owner.MANAGER_DIR / "reader-scope-disposition.json"
    owner.store(review_path, scope_review)
    owner.commit("artifact.register", "cleanup-worker-handoff-imported",
                 {"artifact_id": ARTIFACT_ID, "assignment_id": owner.WORKER, "source_path": str(HANDOFF)},
                 "Registered the exact worker handoff and reviewed the material predecessor reader finding.",
                 "Record the performed result and confirm the native worker stopped.",
                 [HANDOFF, READBACK, review_path],
                 ["New owner qualifications and affected predecessor provenance reopened independently."])
    owner.commit("result.record", "cleanup-result-recorded",
                 {"result_id": RESULT_ID, "assignment_id": owner.WORKER, "acceptance_id": None,
                  "baseline": info["digest"], "round": info["round"], "artifact_ids": [ARTIFACT_ID],
                  "changes": worker["changes"], "checks": worker["checks"] + [owner.ref(READBACK), owner.ref(REGRESSION), owner.ref(review_path)],
                  "limitations": [
                      "The 60-second post-signal upper bound was exercised deterministically; actual fixture child processes terminated earlier.",
                      "Qualification is for the selected Darwin arm64 local toolchain and fixture cases.",
                      "Predecessor live formal and accepted-v2 freshness readers reject the changed runner; exact retained proof, paper and review provenance reopens separately.",
                  ]},
                 "Recorded the actual patch, tool qualification and version-specific reader outcomes.",
                 "Reconcile the native worker and verify the current canonical criteria.",
                 [HANDOFF, READBACK, REGRESSION], [item["evidence"] for item in criteria()])


def verify():
    worker, _ = inspect_handoff()
    receipt = read(NATIVE_STATUS)
    actual = next(row for row in receipt["result"]["agents"] if row["agent_name"] == worker["binding"]["actor"])
    assert actual["agent_status"] == "completed"
    owner.commit("assignment.observe", "cleanup-worker-completed",
                 {"assignment_id": owner.WORKER, "receipt": receipt, "changes": worker["changes"]},
                 "Observed the native worker complete and confirmed its exact final changed files.",
                 "Verify the single implementation subtask and record the owner disposition.",
                 [NATIVE_STATUS, HANDOFF], [str(actual)])
    info = owner.task()["orchestration"]["subtasks"][owner.SUBTASK]
    review_path = owner.MANAGER_DIR / "reader-scope-disposition.json"
    inspection = [owner.ref(path) for path in (READBACK, review_path, REGRESSION, BOARD_OBSERVATION, NATIVE_STATUS)]
    owner.commit("subtask.verify", "cleanup-subtask-verified",
                 {"subtask_id": owner.SUBTASK, "baseline": info["digest"], "round": info["round"],
                  "result_id": RESULT_ID, "acceptance_id": None, "artifacts": [ARTIFACT_ID],
                  "criteria": criteria(), "inspection": inspection},
                 "Verified the performed implementation and every scoped runtime criterion.",
                 "Record the exact board disposition and complete the project memory checkpoint.",
                 [READBACK, review_path, REGRESSION], [item["evidence"] for item in criteria()])
    item = next(row["message"] for row in read(BOARD_OBSERVATION)["items"] if row["message"]["material"])
    assessments = [{"message_id": item["message_id"], "target": item["targets"][0],
                    "disposition": "addressed", "owner": owner.MANAGER, "decision_kind": "verification",
                    "decision_id": owner.SUBTASK, "evidence": [owner.ref(READBACK), owner.ref(review_path)],
                    "reason": "The owner reproduced the stale legacy live checks and verified the exact old retained evidence. The fresh native, Lean import and PDF routes reopen and the newly documented runtime is selected. Scope and limitations are explicit in the verified result."}]
    assessed = board("assess", payload={"subtask": owner.SUBTASK, "assessments": assessments})
    assert assessed["eligible"] and not assessed["pending"]
    owner.store(owner.MANAGER_DIR / "board-assessed.json", assessed)
    snapshot = board("snapshot", payload={"operation_id": "verified-reader-disposition",
                                         "selected_ids": [item["message_id"]], "assessments": assessments})
    owner.store(owner.MANAGER_DIR / "board-disposition-ref.json", snapshot)
    owner.commit("artifact.register", "cleanup-board-disposition-imported",
                 {"artifact_id": DECISION_ID, "assignment_id": owner.MANAGER, "source_path": snapshot["path"]},
                 "Recorded the current owner disposition for the exact material reader finding.",
                 "Complete the project memory checkpoint and finalize the verified Task.",
                 [snapshot["path"], review_path], [assessments[0]["reason"]])


def finish():
    review_path = owner.MANAGER_DIR / "reader-scope-disposition.json"
    board_ref = read(owner.MANAGER_DIR / "board-disposition-ref.json")
    memory = owner.MANAGER_DIR / "memory-checkpoint.json"
    assert read(memory)["checkpoint"] == "reviewed"
    terminal_evidence = [READBACK, review_path, REGRESSION, Path(board_ref["path"]), memory]
    checked = criteria()
    done = "Applied the shared 60-second cleanup deadline, qualified the selected Lean/Lake/Typst and PDF runners, and documented the verified integrated successor."
    lines = [row["evidence"] for row in checked]
    owner.commit("execution.finish", "cleanup-execution-finished",
                 {"outcome": "delivered", "criteria": checked,
                  "inspection": [owner.ref(path) for path in terminal_evidence]},
                 done, "Write the canonical completion response.", terminal_evidence, lines)
    response = owner.response(done, None, terminal_evidence + [HANDOFF],
                              lines, open_questions=[
                                  "The prior formal and accepted-v2 delivery live readers remain pinned to predecessor runner bytes. The preserved records and original evidence remain attributable.",
                              ])
    response.update(actor=owner.ACTOR, execution_id=owner.EXECUTION, generation=1, completion_evidence=checked)
    owner.submit("complete", response)


if __name__ == "__main__":
    command = {"deliver": deliver, "verify": verify, "finish": finish}
    command[sys.argv[1]]()
