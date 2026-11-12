"""Record exact current reads for a same-native Foundations correction."""

import argparse
import json
import sys

from record_foundations_reads import native_observation
from task_operations import MANAGER, encoded, event, keep, read, ref, state


def record(slot, revision, ack):
    task = state()
    assert task["revision"] == revision
    aid = f"G6-FOUNDATIONS-{slot}"
    a = task["orchestration"]["assignments"][aid]
    assert a["state"] == "active" and a["round"] == 6 and a["input_receipt"]
    contract_ref = ref(MANAGER / f"{aid}-correction1-contract.json")
    c = json.loads(read(contract_ref))
    prior_name = f"{aid}-pdf-resume-read-ack.json" if a["function"] == "solver" else f"{aid}-read-ack.json"
    prior = json.loads((MANAGER / prior_name).read_bytes())["actual_native_ready"]
    assert ack["thread_id"] == prior["thread_id"] and ack["turn_id"] != prior["turn_id"]
    assert ack["native_id"] == a["native_id"] == c["expected_native_id"] == prior["native_id"]
    expected = {
        "model": "gpt-6.1-sol", "effort": "max", "agents_sha256": a["role"]["agents_sha256"],
        "role_sha256": a["role"]["role_sha256"], "contract_sha256": contract_ref["sha256"],
        "baseline_sha256": a["baseline"], "policy_sha256": c["policy"]["sha256"],
        "common_sha256": c["common_packet"]["sha256"], "candidate_sha256": c["candidate"]["sha256"],
        "mapped_findings_sha256": c["mapped_findings"]["sha256"], "first_assessment_sha256": c["first_assessment"]["sha256"],
        "context_count": len(a["context"]),
    }
    assert all(ack[key] == value for key, value in expected.items())
    assert ack["read_only"] and not ack["failed_reads"] and ack["exact_non_waking_message_observed"]
    assert a["context"][-1] == contract_ref
    for source in a["context"]:
        read(source)
    observed = native_observation(ack)
    evidence = keep(f"{aid}-correction1-read-ack.json", encoded({"actual_native_ready": ack, "direct_manager_check": observed}))
    role_reads = {
        "agents_sha256": expected["agents_sha256"], "role_sha256": expected["role_sha256"],
        "evidence": f"Observed the exact same-native correction input acknowledgement and selected gpt-6.1-sol/max metadata. Exact record {evidence['path']} SHA-256 {evidence['sha256']}.",
    }
    after = event(revision, "assignment.reads", {"assignment_id": aid, "role_reads": role_reads},
                  f"Recorded the exact mapped correction reads for existing Foundations slot {slot}.",
                  f"Native same-instance continuity, exact input versions and the current selected settings bind SHA-256 {evidence['sha256']}.",
                  "Complete the actual current admission and collaboration checks before a separate substantive release.")
    assert after["orchestration"]["assignments"][aid]["role_reads"] == role_reads
    print(json.dumps(evidence))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("slot", choices=["A", "B", "RA", "RB"])
    parser.add_argument("--revision", type=int, required=True)
    args = parser.parse_args()
    record(args.slot, args.revision, json.load(sys.stdin))
