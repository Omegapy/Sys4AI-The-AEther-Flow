"""Reconcile and register each exact stopped first-layer review."""

import argparse
import json

from rebind_foundations_first_layer_review import COMPONENTS, FIRST_LAYER, selected_reviewer
from task_operations import MANAGER, artifact, event, read, ref, state


def load(reference):
    return json.loads(read(reference))


def record(slot, operation, revision, attempt):
    task = state()
    orch = task["orchestration"]
    assert task["revision"] == revision and task["status"] == "open" and orch["stage"] == "active"
    assignment = selected_reviewer(task, slot)
    inspected = ref(MANAGER / f"foundations-first-layer-{slot}-final-manager-inspection-r1687.json")
    inspection = load(inspected)
    assert inspection["status"] == "passed_current_independent_first_layer_review"
    assert inspection["component"] == COMPONENTS[slot]
    assert inspection["implementer_handoff"] == artifact(task, FIRST_LAYER)
    assert inspection["assignment"] == assignment["assignment_id"]
    source = inspection["review"]
    read(source)
    for key in ("scientific_review", "nonvacuity_review", "first_assessment", "original_mapped_review", "visual_freshness"):
        read(inspection[key])
    if operation == "observe":
        assert assignment["state"] == "active"
        terminal_ref = inspection["native_terminal"]
        terminal = load(terminal_ref)
        receipt = terminal["actual_native_receipt"]
        native = [row for row in receipt["result"]["agents"] if row["agent_name"] == assignment["native_id"]]
        assert len(native) == 1 and set(native[0]["agent_status"]) == {"completed"}
        assert terminal["writes_stopped"] and terminal["actual_final_writer"]["exit_code"] == 0
        result = event(revision, "assignment.observe", {
            "assignment_id": assignment["assignment_id"], "receipt": receipt, "changes": [source, inspected, terminal_ref],
        }, f"Observed the stopped independent Foundations {COMPONENTS[slot]} reviewer.",
            f"The genuine native completion, final writer and scoped review inspection bind {inspected['sha256']}.",
            "Register the exact independent first-layer review evidence.", attempt=attempt)
        assert selected_reviewer(result, slot)["state"] == "completed"
        return
    assert assignment["state"] == "completed"
    artifact_id = inspection["registered_artifact_id"]
    result = event(revision, "artifact.register", {
        "artifact_id": artifact_id, "assignment_id": assignment["assignment_id"], "source_path": source["path"],
    }, f"Registered the exact current independent Foundations {COMPONENTS[slot]} review.",
        f"The exact scientific and nonvacuity leaves, current review PDF, retained mapped review and native terminal are bound by {source['sha256']}.",
        "Bind the exact applicable independent reviews to the same original implementer for actual public proof acceptance.", attempt=attempt)
    assert read(artifact(result, artifact_id)) == read(source)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("slot", choices=sorted(COMPONENTS))
    parser.add_argument("operation", choices=["observe", "artifact"])
    parser.add_argument("--revision", type=int, required=True)
    parser.add_argument("--attempt", type=int, default=1)
    arguments = parser.parse_args()
    record(arguments.slot, arguments.operation, arguments.revision, arguments.attempt)
