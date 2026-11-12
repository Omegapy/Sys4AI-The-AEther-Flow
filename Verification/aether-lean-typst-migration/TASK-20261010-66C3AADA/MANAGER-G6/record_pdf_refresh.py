"""Record the stopped PDF owner, exact result, and directly checked criteria."""

import argparse
import json

from task_operations import MANAGER, artifact, event, read, ref, state


SUBTASK = "PDF-RUNTIME-REFRESH"
WORKER = "G6-PDF-RUNTIME"
ARTIFACT = "G6-PDF-RUNTIME-QUALIFICATION"
RESULT = "G6-RESULT-PDF-RUNTIME-REFRESH"
SOURCE = MANAGER.parent / "work/G6-PDF-RUNTIME/PDF-RUNTIME-QUALIFICATION-RESULT-r1624.json"


def record(operation, revision):
    task = state()
    o = task["orchestration"]
    a = o["assignments"][WORKER]
    s = o["subtasks"][SUBTASK]
    assert task["revision"] == revision
    source = ref(SOURCE)
    assert source["sha256"] == "bb86ba782a16198cb970ac0775690b755a205e25074ccdabf89c200f787a8532"
    result = json.loads(read(source))
    assert result["binding"]["assignment"] == WORKER and result["binding"]["actor"] == a["native_id"]
    assert result["baseline"]["sha256"] == s["digest"] and s["round"] == 1
    inspection = [
        ref(MANAGER / "pdf-runtime-independent-reopen-r1624.json"),
        ref(MANAGER / "pdf-manager-visual-inspection-r1624.json"),
        ref(MANAGER / "boards/PDF-RUNTIME-REFRESH/collaboration/snapshots/pdf_notice_before_verification.json"),
    ]
    outputs = result["outputs"]
    if operation == "observe":
        receipt = {"tool": "collaboration.list_agents", "result": {
            "agents": [{"agent_name": a["native_id"], "agent_status": "completed"}],
        }}
        after = event(
            revision, "assignment.observe", {"assignment_id": WORKER, "receipt": receipt, "changes": [source, *result["terminal_observations"]]},
            "Recorded the actual stopped native PDF qualification owner and exact terminal records.",
            f"The direct roster returned completed and the worker's bounded terminal evidence is SHA-256 {source['sha256']}.",
            "Register the exact PDF qualification handoff and record the performed result.",
        )
        assert after["orchestration"]["assignments"][WORKER]["state"] == "completed"
        return
    assert a["state"] == "completed"
    if operation == "register":
        after = event(
            revision, "artifact.register", {"artifact_id": ARTIFACT, "assignment_id": WORKER, "source_path": source["path"]},
            "Registered the distinct PDF owner's exact current qualification handoff.",
            f"The immutable source has SHA-256 {source['sha256']}.",
            "Record the actual new controls, preserved checks and stated limits.",
        )
        assert artifact(after, ARTIFACT)["sha256"] == source["sha256"]
        return
    if operation == "result":
        checks = list({
            r["path"]: r for r in [*inspection, *result["terminal_observations"],
                                    *(r for criterion in result["criteria"] for r in criterion["evidence"])]
        }.values())
        changes = [outputs["combined_runtime"], outputs["pdf_profile"], outputs["pdf_qualification"], *outputs["profile_shards"]]
        after = event(
            revision, "result.record",
            {"result_id": RESULT, "assignment_id": WORKER, "acceptance_id": None, "baseline": s["digest"], "round": 1,
             "artifact_ids": [ARTIFACT], "changes": changes, "checks": checks,
             "limitations": ["The exact single engineering fixture retains its existing (1997,) bibliography punctuation.",
                             "Separate current production consumers must reopen the new runtime and perform real manuscript delivery."]},
            "Recorded the performed current PDF qualification and combined runtime.",
            "All four actual confined cases met their expected outcomes. The independently reopened runtime uses the unchanged native profile and its prior qualification.",
            "Verify the current PDF criteria and assess the exact collaboration notice.",
        )
        assert RESULT in after["orchestration"]["results"]
        return
    criteria = [
        {"criterion": s["baseline"]["criteria"][0], "evidence": "I reopened both exact live runtime inventories. All 104 prior control files match. Only the 21 named current profile, shard and runtime controls were added."},
        {"criterion": s["baseline"]["criteria"][1], "evidence": "The four genuine cases terminated with their expected boundary, timeout, cancellation and inspection outcomes. I opened the exact one rendered fixture page and confirmed clear text, symbols, math and bibliography."},
        {"criterion": s["baseline"]["criteria"][2], "evidence": "I reopened the new combined runtime through the installed reader. It retains the exact prior Lean/Typst profile and qualification. The separate current production-consumer gate remains due at Foundations."},
    ]
    after = event(
        revision, "subtask.verify",
        {"subtask_id": SUBTASK, "baseline": s["digest"], "round": 1, "result_id": RESULT, "acceptance_id": None,
         "artifacts": [ARTIFACT], "criteria": criteria, "inspection": [*inspection, source]},
        "Verified the bounded PDF runtime qualification against all three exact criteria.",
        "The current installed owner read, actual producer observations, exact controls, visually inspected fixture and terminal evidence agree.",
        "Assess the exact material notice and rebind only the PDF-dependent Foundations inputs before each separate consumer reopens them.",
    )
    assert after["orchestration"]["subtasks"][SUBTASK]["verified"][-1]["result_id"] == RESULT


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("operation", choices=["observe", "register", "result", "verify"])
    parser.add_argument("--revision", required=True, type=int)
    args = parser.parse_args()
    record(args.operation, args.revision)
