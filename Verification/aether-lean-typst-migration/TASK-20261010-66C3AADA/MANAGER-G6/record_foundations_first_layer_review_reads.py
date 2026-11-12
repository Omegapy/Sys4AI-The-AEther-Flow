"""Verify the two exact existing reviewer acknowledgements against their native turns."""

import argparse
import json

from rebind_foundations_first_layer_review import selected_reviewer
from record_foundations_reads import native_observation
from task_operations import MANAGER, TASK, TASK_DIR, encoded, event, keep, read, ref, state


ACKNOWLEDGEMENTS = {
    "RA": ("first-layer-logic/admission/ordered-read-ack-r1684.json",
           "1986026f4f17f92a9ee2e6e8d3c5d320f6f5bd71712080d6a545e1ebb8a6db3e"),
    "RB": ("first-layer-decomposition/ordered-input-ack-r1685.json",
           "6bbf94a081454caa2240cb911e5cf809361446314f65c15c742863bf00ec01b5"),
}


def load(reference):
    return json.loads(read(reference))


def record(slot):
    revision = 1685 if slot == "RA" else 1686
    task = state()
    orch = task["orchestration"]
    assignment = selected_reviewer(task, slot)
    aid = assignment["assignment_id"]
    assert task["revision"] == revision and assignment["state"] == "active"
    contract_ref = ref(MANAGER / f"{aid}-first-layer-contract.json")
    contract = load(contract_ref)
    name, expected_digest = ACKNOWLEDGEMENTS[slot]
    ack_ref = ref(TASK_DIR / f"artifacts/orchestration/work/{aid}/round6" / name)
    assert ack_ref["sha256"] == expected_digest
    ack = load(ack_ref)
    assert ack["contract"] == contract_ref and ack["component"] == contract["component"]
    input_event_id = "G6-1684" if slot == "RA" else "G6-1685"
    committed = next(row for row in orch["events"] if row["event_id"] == input_event_id)
    assert committed["kind"] == "assignment.inputs" and committed["data"]["assignment_id"] == aid
    assert committed["data"]["receipt"] == assignment["input_receipt"]
    assert committed["data"]["context"] == assignment["context"]
    original = load(ref(MANAGER / f"{aid}-correction1-read-ack.json"))["actual_native_ready"]
    reported_task = {"path": ref(TASK)["path"], "sha256": "314052a3260d3277d9d0ec7b110162d555b5882f22db35d45c455abb6290ac86"}
    if slot == "RA":
        assert ack["observed_task"] == ref(TASK) == reported_task
        assert ack["observed_revision"] == 1685 and ack["committed_input_event"]["id"] == input_event_id
        assert ack["role"] == assignment["role"] == contract["role"]
        delivery = ack["same_native_input"]
        assert delivery["recipient_observed_earlier_non_waking_packet"]
        assert delivery["canonical_input_receipt"] == assignment["input_receipt"]
        assert ack["typed_result"] == contract["typed_result"]
        assert ack["prior_first_assessment"] == contract["first_assessment"]
        assert ack["prior_proposal_review"] == contract["original_mapped_review"]
        native = ack["actual_native"]
        assert native["settings"] == {"model": "gpt-6.1-sol", "effort": "max"}
        native_input = {"thread_id": native["thread"], "turn_id": native["turn"], "native_id": native["path"]}
        ordered = ack["ordered_context"]
        docs = ack["required_ordered_reads"]
        sender = delivery["sender_record"]
        assert not any(sender["path"] == p or sender["path"].startswith(p.rstrip("/") + "/") for p in contract["reads"])
        delivered = load(sender)
        assert delivered["context"] == ordered and delivered["contract"] == contract_ref
        scope = keep("foundations-first-layer-RA-read-boundary-r1685.json", encoded({
            "actual_task": reported_task, "exact_ack": ack_ref, "owner": aid, "path_reference": sender,
            "actual_observation": "The reviewer reported opening the sender provenance file once and checking digest and metadata fields. The path is outside the assigned read grant. The reviewer stopped further access.",
            "disposition": "The canonical input event, the earlier actual native message read by the recipient and the independently verified ordered context and selected native settings supply the read acknowledgement. The sender file is manager provenance. It contributes no scientific or independence evidence.",
        }))
    else:
        assert ack["task"] == reported_task and ack["task_revision_observed"] == 1685
        assert load(ref(MANAGER / "G6-FOUNDATIONS-RA-first-layer-manager-read-ack.json"))["observed_task"] == reported_task
        assert ack["canonical_assignment_inputs_revision"] == 1685 and ack["exact_non_waking_message_observed"]
        assert ack["bootstrap_only"] and ack["read_only"] and not ack["failed_reads"]
        assert ack["typed_result_sha256"] == contract["typed_result"]["sha256"]
        assert ack["first_assessment_sha256"] == contract["first_assessment"]["sha256"]
        assert ack["original_mapped_review_sha256"] == contract["original_mapped_review"]["sha256"]
        assert (ack["agents_sha256"], ack["role_sha256"]) == (assignment["role"]["agents_sha256"], assignment["role"]["role_sha256"])
        assert (ack["model"], ack["effort"]) == ("gpt-6.1-sol", "max")
        native_input = {key: ack[key] for key in ("thread_id", "turn_id", "native_id")}
        ordered = ack["exact_ordered_context"]
        docs = ack["ordered_role_policy_skill_reads"]
        scope = None
    assert native_input["thread_id"] == original["thread_id"] and native_input["turn_id"] != original["turn_id"]
    assert native_input["native_id"] == assignment["native_id"]
    actual = native_observation(native_input)
    assert ordered == assignment["context"] == [*contract["context_before_contract"], contract_ref]
    assert len(ordered) == 16 and [r["path"] for r in docs] == contract["required_reads"]
    for row in ordered + docs:
        raw = read({key: row[key] for key in ("path", "sha256")})
        if "bytes" in row:
            assert len(raw) == row["bytes"]
    evidence = keep(f"{aid}-first-layer-manager-read-ack.json", encoded({
        "task_at_commit": ref(TASK), "observed_task": reported_task, "owner_ack": ack_ref,
        "exact_context": ordered, "actual_native": actual, "read_boundary": scope,
    }))
    role_reads = {
        "agents_sha256": assignment["role"]["agents_sha256"], "role_sha256": assignment["role"]["role_sha256"],
        "evidence": f"Actual same-native first-layer read acknowledgement and selected settings verified. Evidence {evidence['path']} SHA-256 {evidence['sha256']}.",
    }
    after = event(revision, "assignment.reads", {"assignment_id": aid, "role_reads": role_reads},
        f"Recorded the existing Foundations {contract['component']} reviewer's exact current reads.",
        f"The actual native input observation, 16 ordered reads and selected GPT-6.1 Sol/max are bound by {evidence['sha256']}.",
        "Coordinate current admission and collaboration checkpoints for both independent first-layer reviewers.")
    assert selected_reviewer(after, slot)["role_reads"] == role_reads
    print(json.dumps({"ack": evidence, "read_boundary": scope}))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("slot", choices=sorted(ACKNOWLEDGEMENTS))
    record(parser.parse_args().slot)
