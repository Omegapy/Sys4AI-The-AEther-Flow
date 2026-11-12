"""Record an inspected, stopped Foundations mapped review."""

import argparse
import json

from task_operations import MANAGER, artifact, event, read, ref, state


def collect(operation, slot, revision, attempt=1, inspection_name=None):
    task = state()
    assert task["revision"] == revision
    orch = task["orchestration"]
    subtask = orch["subtasks"]["FOUNDATIONS"]
    assignment_id = f"G6-FOUNDATIONS-{slot}"
    assignment = orch["assignments"][assignment_id]
    assert assignment["baseline"] == subtask["digest"] and assignment["round"] == subtask["round"] == 6

    source = ref(MANAGER / (inspection_name or f"foundations-review-{slot}-manager-inspection-r1645.json"))
    inspected = json.loads(read(source))
    assert inspected["assignment"] == assignment_id and inspected["criterion_count"] == 3
    letter = slot[-1]
    edition = "R6-C1" if inspection_name else "R6"
    candidate_id = f"G6-CANDIDATE-FOUNDATIONS-{letter}-{edition}"
    assert inspected.get("candidate_id", candidate_id) == candidate_id
    candidate = orch["candidates"][candidate_id]
    assert inspected["candidate"] == artifact(task, candidate["artifact_id"])
    assert not any(row["supersedes"] == candidate_id for row in orch["candidates"].values())
    read(inspected["first_assessment_barrier"])
    read(inspected["first_assessment"])
    review = inspected["review"]
    read(review)
    assert review["path"].startswith(assignment["fit"]["writes"][0] + "/")
    outcome = inspected["outcome"]
    assert outcome in {"passed", "rejected"}
    artifact_id = f"{assignment_id}-{edition}-REVIEW"

    if operation == "observe":
        assert assignment["state"] == "active"
        terminal = inspected["actual_terminal"]
        receipt = json.loads(read(terminal))["actual_receipt"]
        assert receipt["tool"] == "collaboration.list_agents"
        rows = [row for row in receipt["result"]["agents"] if row["agent_name"] == assignment["native_id"]]
        assert len(rows) == 1 and (rows[0]["agent_status"] == "completed" or set(rows[0]["agent_status"]) == {"completed"})
        result = event(revision, "assignment.observe", {"assignment_id": assignment_id, "receipt": receipt, "changes": [review, source, terminal]},
                       f"Recorded the actual stopped native review for Foundations slot {slot}.",
                       f"The exact review, terminal and direct manager inspection are preserved at SHA-256 {source['sha256']}.",
                       "Register the immutable mapped findings through the current owner.", attempt=attempt)
        assert result["orchestration"]["assignments"][assignment_id]["state"] == "completed"
        return

    assert assignment["state"] == "completed"
    if operation == "artifact":
        result = event(revision, "artifact.register", {"artifact_id": artifact_id, "assignment_id": assignment_id, "source_path": review["path"]},
                       f"Registered the exact current Foundations review for slot {slot}.",
                       f"The complete review with its three criterion dispositions and native research draft has SHA-256 {review['sha256']}.",
                       "Record the mapped current disposition against the exact candidate.", attempt=attempt)
        assert artifact(result, artifact_id)["sha256"] == review["sha256"]
        return

    assert artifact(task, artifact_id)["sha256"] == review["sha256"]
    review_id = f"G6-REVIEW-FOUNDATIONS-{letter}-{edition}"
    data = {"review_id": review_id, "assignment_id": assignment_id, "candidate_id": candidate_id,
            "baseline": subtask["digest"], "round": 6, "outcome": outcome, "findings": artifact_id}
    next_step = ("Confirm the complete exact current pass set before selecting the distinct senior."
                 if outcome == "passed" else "Route required changes to their originating solvers and re-review exact successors before synthesis.")
    result = event(revision, "review.record", data,
                   f"Recorded the exact current mapped {outcome} outcome for Foundations candidate {letter}.",
                   f"The independent first assessment, original workload, full native review and actual terminal are bound by the inspected findings SHA-256 {review['sha256']}.",
                   next_step, attempt=attempt)
    assert result["orchestration"]["reviews"][review_id] == data


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("operation", choices=["observe", "artifact", "review"])
    parser.add_argument("slot", choices=["RA", "RB"])
    parser.add_argument("--revision", type=int, required=True)
    parser.add_argument("--attempt", type=int, default=1)
    parser.add_argument("--inspection", help="Exact correction 1 manager inspection filename in the current manager workspace.")
    args = parser.parse_args()
    collect(args.operation, args.slot, args.revision, args.attempt, args.inspection)
