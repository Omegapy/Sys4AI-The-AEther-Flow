"""Verify and record an observed current solver acknowledgement."""

import argparse
import json
from pathlib import Path
import sys

from task_operations import MANAGER, ROOT, encoded, event, keep, ref, state


def native_observation(ack):
    directory = Path("/Users/alex.omegapy/.codex/sessions/2026/11/11")
    paths = list(directory.glob(f"*-{ack['thread_id']}.jsonl"))
    assert len(paths) == 1
    source = paths[0]
    identity = observed_turn = None
    with source.open() as stream:
        for line in stream:
            row = json.loads(line)
            p = row["payload"]
            if row["type"] == "session_meta" and p["id"] == ack["thread_id"]:
                identity = p["source"]["subagent"]["thread_spawn"]
            if row["type"] == "turn_context" and p["turn_id"] == ack["turn_id"]:
                observed_turn = p
                break
    assert identity and observed_turn
    assert (identity["agent_path"], identity["parent_thread_id"], identity["depth"]) == (
        ack["native_id"], "01a1cbbd-d550-7bb3-ba1d-9a705137b449", 2
    )
    assert (observed_turn["model"], observed_turn["effort"]) == ("gpt-6.1-sol", "max")
    return {"source": source.name, "identity": {key: identity[key] for key in ("agent_path", "parent_thread_id", "depth")},
            "turn_id": observed_turn["turn_id"], "model": observed_turn["model"], "effort": observed_turn["effort"]}


def main(slot, revision, ack):
    task = state()
    assignment = "G6-FOUNDATIONS-" + slot
    contract_path = MANAGER / f"{assignment}-contract.json"
    contract = json.loads(contract_path.read_bytes())
    assert task["revision"] == revision
    a = task["orchestration"]["assignments"][assignment]
    assert a["state"] == "active" and a["native_receipt"] and a["role_reads"] is None
    assert ack["native_id"] == a["native_id"] == contract["expected_native_id"]
    assert ack["contract_sha256"] == ref(contract_path)["sha256"]
    assert ack["baseline_sha256"] == contract["baseline"]["sha256"]
    assert ack["policy_sha256"] == contract["policy"]["sha256"]
    assert ack["memory_sha256"] == contract["inputs"][2]["sha256"]
    assert ack["common_sha256"] == contract["common_packet"]["sha256"]
    for key in ("agents_sha256", "role_sha256"):
        assert ack[key] == a["role"][key] == contract["role"][key]
    assert ack["selected_input_count"] == 210 and ack["workload_counts"] == [63, 41, 21]
    assert not ack["failed_reads"] and ack["read_only"]
    observation = native_observation(ack)
    record = keep(f"{assignment}-read-ack.json", encoded({
        "actual_native_ready": ack, "direct_manager_check": observation,
        "assignment": assignment, "task_revision_at_recording": revision,
    }))
    data = {
        "assignment_id": assignment,
        "role_reads": {
            "agents_sha256": ack["agents_sha256"], "role_sha256": ack["role_sha256"],
            "evidence": f"Observed exact current native READY with complete role and input digests. Direct native settings match selected gpt-6.1-sol/max. Read and settings evidence {record['path']} SHA-256 {record['sha256']}.",
        },
    }
    after = event(
        revision, "assignment.reads", data,
        f"Recorded the exact current role and common-input reads for Foundations solver {slot}.",
        f"The actual READY and direct native settings are bound by SHA-256 {record['sha256']}.",
        "Complete genuine current admission and the collaboration checkpoints before issuing the substantive release.",
    )
    assert after["orchestration"]["assignments"][assignment]["role_reads"] == data["role_reads"]
    print(json.dumps(record))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("slot", choices=["A", "B"])
    parser.add_argument("--revision", required=True, type=int)
    args = parser.parse_args()
    main(args.slot, args.revision, json.load(sys.stdin))
