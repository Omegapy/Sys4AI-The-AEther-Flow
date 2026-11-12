"""Bind the returned current PDF handoff acknowledgements to each same solver."""

import argparse
import json
import sys

from record_foundations_reads import native_observation
from task_operations import MANAGER, encoded, event, keep, read, ref, state


def record(slot, revision, ack):
    aid = "G6-FOUNDATIONS-" + slot
    t = state()
    assert t["revision"] == revision
    a = t["orchestration"]["assignments"][aid]
    assert a["round"] == 6 and a["state"] == "active" and a["input_receipt"]
    c_ref = ref(MANAGER / (aid + "-pdf-resume-contract.json"))
    c = json.loads(read(c_ref))
    initial = json.loads((MANAGER / (aid + "-read-ack.json")).read_bytes())["actual_native_ready"]
    assert ack["thread_id"] == initial["thread_id"] and ack["native_id"] == a["native_id"] == initial["native_id"]
    expected = {
        "agents_sha256": a["role"]["agents_sha256"], "role_sha256": a["role"]["role_sha256"],
        "contract_sha256": c_ref["sha256"], "baseline_sha256": a["baseline"],
        "policy_sha256": c["policy"]["sha256"], "common_sha256": c["common_packet"]["sha256"],
        "own_checkpoint_sha256": c["own_sealed_science"]["sha256"],
        "runtime_sha256": c["active_pdf_runtime"]["combined_runtime"]["sha256"],
    }
    assert all(ack[k] == v for k, v in expected.items())
    assert not ack["failed_reads"] and ack["read_only"]
    assert ack["context_count"] == len(a["context"])
    checked = native_observation(ack)
    receipt = keep(aid + "-pdf-resume-read-ack.json", encoded({"actual_native_ready": ack, "direct_manager_check": checked}))
    role_reads = {
        "agents_sha256": a["role"]["agents_sha256"], "role_sha256": a["role"]["role_sha256"],
        "evidence": f"Observed exact current same-native round 6 role, input and owned checkpoint reads under selected gpt-6.1-sol/max. Evidence {receipt['path']} SHA-256 {receipt['sha256']}.",
    }
    after = event(
        revision, "assignment.reads", {"assignment_id": aid, "role_reads": role_reads},
        f"Recorded the exact current PDF handoff reads for the same Foundations solver {slot}.",
        f"The actual current READY, role and native metadata are bound by SHA-256 {receipt['sha256']}.",
        "Perform genuine current admission, separate runtime consumer and collaboration checks before manuscript delivery.",
    )
    assert after["orchestration"]["assignments"][aid]["role_reads"] == role_reads
    print(json.dumps(receipt))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("slot", choices=["A", "B"])
    parser.add_argument("--revision", required=True, type=int)
    args = parser.parse_args()
    record(args.slot, args.revision, json.load(sys.stdin))
