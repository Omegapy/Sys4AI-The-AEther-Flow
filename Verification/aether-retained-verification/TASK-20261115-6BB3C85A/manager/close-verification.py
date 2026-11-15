from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import sys


helper = spec_from_file_location("manager", Path(__file__).with_name("manage-verification.py"))
m = module_from_spec(helper)
helper.loader.exec_module(m)

WORK = m.MANAGER_DIR
HANDOFF = m.WORK_DIR / "HANDOFF.json"
ROSTER = WORK / "worker-completed-roster.json"
CHECKS = [WORK / (name + ".json") for name in ("formal", "delivery", "current-runtime")]
REGRESSIONS = WORK / "physics-regression.txt"
FULL_SUITE = WORK / "full-suite-comparison.json"
ARTIFACT = "retained-verification-handoff"
RESULT = "retained-readers-installed"


def report():
    worker = m.read(HANDOFF)
    assignment = m.task()["orchestration"]["assignments"][m.WORKER]
    assert worker["binding"]["actor"] == assignment["native_id"]
    for entry in worker["changes"] + worker["checks"]:
        assert m.ref(entry["path"]) == entry
    formal, delivery, runtime = (m.read(path)["result"] for path in CHECKS)
    assert len(formal["theorem_receipts"]) == 4 and len(formal["statement_receipts"]) == 6 and formal["exports"] == 29
    assert len(delivery["pdfs"]) == 9 and delivery["previews"] == 118
    assert delivery["public_read"]["status"] == delivery["pointed_read"]["status"] == "historical"
    assert runtime["cleanup_seconds"] == 60 and len(runtime["cases"]["native"]) == 8 and len(runtime["cases"]["pdf"]) == 4
    assert len(runtime["lean_import"]["checks"]) == 4
    assert REGRESSIONS.read_text().rstrip().endswith("OK")
    suite = m.read(FULL_SUITE)
    assert suite["pre_repair"]["errors"] == suite["live_readers_with_nine_new_regressions"]["errors"] == 2
    return worker, formal, delivery, runtime


def criteria():
    text = [
        "The installed formal reader independently reopened four proof receipts and six statement receipts and verified all 29 export bindings. It used the original proof runner and original retained-reader qualification identity.",
        "The public PDF reader found the same exact accepted family via explicit record and normal pointer. It opened the original runner and PDF adapter, published journal, nine accepted PDFs, 118 previews and full recorded page review. The retained three-document companion also reopened.",
        "Public read failures covered wrong owner, relocated record bytes, changed formal runner and PDF page archive, and missing PDF adapter. Published historical evidence did not pass live runtime, PDF profile, record, research-delivery or writer admission gates.",
        "Current protected runner and adapter bytes stayed exact with a 60-second cleanup deadline. The installed runtime reopened eight Lean, Lake and Typst cases, four PDF cases and the Lean import, export and recheck qualification.",
    ]
    return [dict(criterion=criterion, evidence=check)
            for criterion, check in zip(m.task()["definition_of_done"], text, strict=True)]


def copy_board(checkpoint):
    current = m.board("list", "--items", "20", "--subtask", m.SUBTASK)
    assert current["remaining"] == 0
    m.store(WORK / f"board-{checkpoint}.json", current)
    return current


def import_result():
    worker, *_ = report()
    current = copy_board("before-verification")
    selected = [row["message"]["message_id"] for row in current["items"]]
    snap = m.board("snapshot", payload={"operation_id": "before-verification", "selected_ids": selected})
    m.store(WORK / "board-before-verification-ref.json", snap)
    m.commit("artifact.register", "retained-worker-handoff", {
        "artifact_id": ARTIFACT, "assignment_id": m.WORKER, "source_path": str(HANDOFF),
    }, "Recorded the exact worker handoff and inspected the selected collaboration messages.",
        "Record the observed reader changes and independent checks.", [HANDOFF, snap["path"], *CHECKS])
    subtask = m.task()["orchestration"]["subtasks"][m.SUBTASK]
    m.commit("result.record", "retained-worker-result", {
        "result_id": RESULT, "assignment_id": m.WORKER, "acceptance_id": None,
        "baseline": subtask["digest"], "round": subtask["round"], "artifact_ids": [ARTIFACT],
        "changes": worker["changes"], "checks": worker["checks"] + [m.ref(path) for path in [*CHECKS, REGRESSIONS, FULL_SUITE]],
        "limitations": [
            "Historical compatibility is restricted to the exact retained formal inventory and selected PDF publication. The three-document review continues on its prior route.",
            "The reader verified existing archived evidence and previously issued tool qualification. This Task did not rerun predecessor tooling or render scientific source.",
            "The full physics suite has two pre-existing current-only fixture errors confirmed against the exact pre-repair readers and the same 60-second runner.",
        ],
    }, "Recorded separate public reader, original evidence and preserved active-runtime results.",
        "Observe the native worker completed and verify all four criteria.", [HANDOFF, *CHECKS, REGRESSIONS, FULL_SUITE],
        [item["evidence"] for item in criteria()])


def verify():
    worker, *_ = report()
    receipt = m.read(ROSTER)
    status = next(row for row in receipt["result"]["agents"] if row["agent_name"] == worker["binding"]["actor"])
    assert status["agent_status"] == "completed"
    m.commit("assignment.observe", "retained-worker-stopped", {
        "assignment_id": m.WORKER, "receipt": receipt, "changes": worker["changes"],
    }, "Observed the reserved native worker completed and confirmed its exact changed files.",
        "Verify the integrated result and dispose current discussion.", [ROSTER, HANDOFF])
    subtask = m.task()["orchestration"]["subtasks"][m.SUBTASK]
    refs = [m.ref(path) for path in [*CHECKS, REGRESSIONS, FULL_SUITE, WORK / "board-before-verification.json", ROSTER]]
    checks = criteria()
    m.commit("subtask.verify", "retained-criteria-verified", {
        "subtask_id": m.SUBTASK, "baseline": subtask["digest"], "round": subtask["round"],
        "result_id": RESULT, "acceptance_id": None, "artifacts": [ARTIFACT],
        "criteria": checks, "inspection": refs,
    }, "Verified the installed read-side repair against every Task criterion.",
        "Record disposition of current collaboration and assess project memory.",
        [*CHECKS, REGRESSIONS], [item["evidence"] for item in checks])


def board_gate():
    current = copy_board("before-completion")
    selected = [row["message"]["message_id"] for row in current["items"]]
    material = [row["message"] for row in current["items"] if row["message"]["material"]]
    decisions = m.read(WORK / "board-reviewed-assessments.json") if material else []
    assessed = m.board("assess", payload={"subtask": m.SUBTASK, "assessments": decisions})
    assert assessed["eligible"] and not assessed["pending"]
    m.store(WORK / "board-assessed.json", assessed)
    snap = m.board("snapshot", payload={"operation_id": "verified-dispositions",
                                       "selected_ids": selected, "assessments": decisions})
    m.store(WORK / "board-disposition-ref.json", snap)
    m.commit("artifact.register", "retained-board-dispositions", {
        "artifact_id": "retained-verified-discussion", "assignment_id": m.MANAGER, "source_path": snap["path"],
    }, "Verified the exact collaboration versions and their current Task dispositions.",
        "Complete the project memory checkpoint and close the verified Task.", [snap["path"]])


def finish():
    report()
    memory = WORK / "memory-checkpoint.json"
    reviewed = m.read(memory)
    assert reviewed["checkpoint"] == "reviewed"
    snap = m.read(WORK / "board-disposition-ref.json")
    assert m.ref(snap["path"])["sha256"] == snap["sha256"]
    files = [*CHECKS, REGRESSIONS, FULL_SUITE, Path(snap["path"]), memory]
    checks = criteria()
    lines = [item["evidence"] for item in checks]
    summary = "Restored verification for the selected older formal and PDF records with their original runner provenance and archived evidence. The current qualified 60-second deadline remains in force."
    m.commit("execution.finish", "retained-execution-delivered", {
        "outcome": "delivered", "criteria": checks, "inspection": [m.ref(path) for path in files],
    }, summary, "Write the verified canonical completion response.", files, lines)
    response = m.response(summary, None, files + [HANDOFF], lines)
    response.update(actor=m.ACTOR, execution_id=m.EXECUTION, generation=1, completion_evidence=checks)
    m.submit("complete", response)


if __name__ == "__main__":
    commands = {"import": import_result, "verify": verify, "board": board_gate, "finish": finish}
    commands[sys.argv[1]]()
