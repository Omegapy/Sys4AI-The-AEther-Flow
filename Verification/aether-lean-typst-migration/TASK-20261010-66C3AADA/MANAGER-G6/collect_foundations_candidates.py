"""Record stopped Foundations workers and the exact sealed candidate versions."""

import argparse
import json
import sys

from task_operations import artifact, event, read, state


def collect(operation, slot, revision, supplied):
    task = state()
    assert task["revision"] == revision
    o = task["orchestration"]
    sid = "FOUNDATIONS"
    aid = "G6-FOUNDATIONS-" + slot
    a = o["assignments"][aid]
    subtask = o["subtasks"][sid]
    leaf = supplied["leaf"]
    read(leaf)
    assert leaf["path"].startswith(a["fit"]["writes"][0] + "/")
    assert a["round"] == subtask["round"] == 6 and a["baseline"] == subtask["digest"]
    artifact_id = f"G6-FOUNDATIONS-{slot}-R6-CANDIDATE-LEAF"
    candidate_id = f"G6-CANDIDATE-FOUNDATIONS-{slot}-R6"
    if operation == "observe":
        receipt = supplied["receipt"]
        assert receipt["tool"] == "collaboration.list_agents"
        matches = [r for r in receipt["result"]["agents"] if r["agent_name"] == a["native_id"]]
        assert len(matches) == 1 and (matches[0]["agent_status"] == "completed" or "completed" in matches[0]["agent_status"])
        changes = [leaf, *supplied["terminal_evidence"]]
        for r in changes:
            read(r)
        after = event(
            revision, "assignment.observe", {"assignment_id": aid, "receipt": receipt, "changes": changes},
            f"Recorded the actual native terminal of the current Foundations solver {slot}.",
            f"The observed native completion and exact candidate leaf SHA-256 {leaf['sha256']} bind the stopped handoff.",
            "Preserve the exact sealed candidate for the complete current set and assigned independent review.",
        )
        assert after["orchestration"]["assignments"][aid]["state"] == "completed"
        return
    assert a["state"] == "completed"
    if operation == "artifact":
        after = event(
            revision, "artifact.register", {"artifact_id": artifact_id, "assignment_id": aid, "source_path": leaf["path"]},
            f"Registered the stopped solver {slot}'s exact current Foundations candidate leaf.",
            f"The preserved native draft and proof evidence index has SHA-256 {leaf['sha256']}.",
            "Bind the immutable candidate and preserve its historical logical-slot lineage.",
        )
        assert artifact(after, artifact_id)["sha256"] == leaf["sha256"]
        return
    previous = [row for row in o["candidates"].values()
                if o["assignments"][row["assignment_id"]]["subtask_id"] == sid
                and o["assignments"][row["assignment_id"]]["slot"] == slot]
    superseded = {row["supersedes"] for row in previous}
    leaves = [row for row in previous if row["candidate_id"] not in superseded]
    assert len(leaves) == 1 and leaves[0]["round"] == 3
    assert artifact(task, artifact_id)["sha256"] == leaf["sha256"]
    after = event(
        revision, "candidate.record",
        {"candidate_id": candidate_id, "assignment_id": aid, "artifact_id": artifact_id,
         "baseline": subtask["digest"], "round": 6, "supersedes": leaves[0]["candidate_id"],
         "findings": None,
         "revalidation": "New independently authored generation 6 candidate. It retains the full current science and native delivery evidence under the exact new baseline, with the former logical-slot artifact preserved as historical attribution."},
        f"Recorded the exact current Foundations candidate for independent solver slot {slot}.",
        f"The exact leaf, stopped native provenance and prior slot identity are preserved. Candidate SHA-256 {leaf['sha256']}.",
        "Confirm the complete current candidate set and dispatch only the distinct assigned reviewer to each exact candidate.",
    )
    assert after["orchestration"]["candidates"][candidate_id]["artifact_id"] == artifact_id


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("operation", choices=["observe", "artifact", "candidate"])
    parser.add_argument("slot", choices=["A", "B"])
    parser.add_argument("--revision", required=True, type=int)
    args = parser.parse_args()
    collect(args.operation, args.slot, args.revision, json.load(sys.stdin))
