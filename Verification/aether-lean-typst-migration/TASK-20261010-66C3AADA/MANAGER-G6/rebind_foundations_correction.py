"""Prepare and commit an exact same-native Foundations correction handoff."""

import argparse
from copy import deepcopy
import json
import subprocess
import sys

from rebind_foundations_pdf import NATIVE_TOOLS
from task_operations import ACTOR, MANAGER, ROOT, artifact, encoded, event, keep, read, ref, state


def prepare(slot, revision, roster):
    task = state()
    assert task["revision"] == revision
    orch = task["orchestration"]
    subtask = orch["subtasks"]["FOUNDATIONS"]
    assignment_id = f"G6-FOUNDATIONS-{slot}"
    assignment = orch["assignments"][assignment_id]
    assert assignment["state"] == "completed" and assignment["observations"]
    assert assignment["baseline"] == subtask["digest"] and assignment["round"] == subtask["round"] == 6
    assert not subtask["active_conflicts"]
    solver = assignment["function"] == "solver"
    assert solver or assignment["function"] == "reviewer"

    assert roster["tool"] == "collaboration.list_agents"
    running = [row["agent_name"] for row in roster["result"]["agents"] if row["agent_status"] == "running"]
    assert ACTOR in running and assignment["native_id"] not in running and len(running) < 4
    capacity = 4 - len(running)
    old_contract_name = assignment_id + ("-pdf-resume-contract.json" if solver else "-contract.json")
    old_contract = ref(MANAGER / old_contract_name)
    contract = json.loads(read(old_contract))
    assert contract["expected_native_id"] == assignment["native_id"]
    assert contract["writes"] == assignment["fit"]["writes"]

    letter = slot[-1]
    rejected_id = f"G6-REVIEW-FOUNDATIONS-{letter}-R6"
    rejected = orch["reviews"][rejected_id]
    assert rejected["outcome"] == "rejected" and rejected["baseline"] == subtask["digest"]
    assert rejected["assignment_id"] == f"G6-FOUNDATIONS-R{letter}"
    findings = artifact(task, rejected["findings"])
    old_candidate_id = rejected["candidate_id"]
    candidate_id = old_candidate_id if solver else old_candidate_id + "-C1"
    candidate = orch["candidates"][candidate_id]
    assert candidate["round"] == subtask["round"] and candidate["baseline"] == subtask["digest"]
    assert candidate["assignment_id"] == f"G6-FOUNDATIONS-{letter}"
    assert not any(row["supersedes"] == candidate_id for row in orch["candidates"].values())
    candidate_ref = artifact(task, candidate["artifact_id"])
    if not solver:
        assert candidate["supersedes"] == old_candidate_id

    barrier = json.loads((MANAGER / "foundations-first-assessment-barrier-r1645.json").read_bytes())
    first = next(row["first_assessment"] for row in barrier["reviewers"] if row["assignment"] == rejected["assignment_id"])
    read(first)
    instructions_name = (f"foundations-{letter.lower()}-correction-instructions.md" if solver
                         else "foundations-mapped-rereview-instructions.md")
    instructions = ref(MANAGER / instructions_name)
    read(instructions)

    raw_catalog = subprocess.check_output([
        str(ROOT / ".venv/bin/python"), "-B", ".agents/skills/manage-subagent-roles/scripts/role_catalog.py",
        "--repo-root", str(ROOT), "list", "--format", "json",
    ], cwd=ROOT)
    catalog = json.loads(raw_catalog)
    assert catalog["index_status"] == "current" and not catalog["invalid_roles"]
    role = deepcopy(assignment["role"])
    selected = next(row for row in catalog["valid_roles"] if row["name"] == role["name"])
    assert (role["agents_path"], role["role_path"], role["agents_sha256"], role["role_sha256"]) == (
        selected["agents_file"], selected["role_file"], selected["agents_sha256"], selected["role_sha256"],
    )
    role["catalog"] = keep(f"{assignment_id}-correction1-catalog-r{revision}.json", raw_catalog)
    name = f"{assignment_id}-correction1-contract.json"
    fit = deepcopy(assignment["fit"])
    new_refs = [role["catalog"], old_contract, candidate_ref, findings, first, instructions]
    extra_reads = [source["path"] for source in new_refs] + [(MANAGER / name).relative_to(ROOT).as_posix()]
    for path in extra_reads:
        if not any(path == allowed or path.startswith(allowed.rstrip("/") + "/") for allowed in fit["reads"]):
            fit["reads"].append(path)
    contract.update(
        role=role, reads=fit["reads"], previous_contract=old_contract,
        candidate_id=candidate_id, candidate=candidate_ref, instructions=instructions,
        original_candidate_id=old_candidate_id, previous_review_id=rejected_id,
        mapped_findings=findings, first_assessment=first, correction=1,
        bootstrap="Confirm only current role and input reads after exact same-native wake. Use fresh admission and early checkpoints after canonical acknowledgement. Await the separate substantive release.",
    )
    contract_ref = keep(name, encoded(contract))
    context = [contract["baseline"], *subtask["baseline"]["inputs"], candidate_ref, findings, first, instructions, contract_ref]
    assert len({source["path"] for source in context}) == len(context)
    runtime_source = keep(f"{assignment_id}-correction1-roster-r{revision}.json", encoded({
        "roster": roster, "native_id": assignment["native_id"], "available_slots": capacity,
        "selection": "The same native instance retains the user-selected gpt-6.1-sol/max settings.",
    }))
    prepared = {
        "task_revision": revision, "assignment": assignment_id, "native_id": assignment["native_id"],
        "role": role, "fit": fit, "runtime": {"tools": NATIVE_TOOLS, "depth": 2, "available_slots": capacity, "evidence": [runtime_source]},
        "context": context, "contract": contract_ref, "candidate": candidate_ref,
        "review": findings, "baseline": subtask["digest"],
    }
    result = keep(f"{assignment_id}-correction1-prepared.json", encoded(prepared))
    print(json.dumps({key: prepared[key] for key in ("native_id", "context", "contract") } | {"prepared": result}))


def commit(slot, revision, delivery):
    task = state()
    assert task["revision"] == revision
    assignment_id = f"G6-FOUNDATIONS-{slot}"
    prepared = json.loads((MANAGER / f"{assignment_id}-correction1-prepared.json").read_bytes())
    orch = task["orchestration"]
    assignment = orch["assignments"][assignment_id]
    assert assignment["state"] == "completed" and assignment["native_id"] == prepared["native_id"]
    assert orch["subtasks"]["FOUNDATIONS"]["digest"] == prepared["baseline"]
    assert delivery["tool"] == "collaboration.send_message" and delivery["native_id"] == prepared["native_id"]
    assert delivery["context"] == prepared["context"] and delivery["prepared_revision"] == prepared["task_revision"]
    witnessed = keep(f"{assignment_id}-correction1-input-delivery.json", encoded(delivery))
    receipt = {
        "tool": delivery["tool"], "native_id": prepared["native_id"],
        "artifact_sha256s": [source["sha256"] for source in prepared["context"]],
        "evidence": f"Actual non-waking send_message for the exact same-native context. Sender outcome and full digest set {witnessed['path']} SHA-256 {witnessed['sha256']}. Recipient observation is checked separately.",
    }
    data = {"assignment_id": assignment_id, "receipt": receipt, **{key: prepared[key] for key in ("role", "fit", "runtime", "context")},
            "reason": "Target the exact mapped findings and candidate version on the unchanged current Foundations baseline. Preserve the originating native owner, role and write scope."}
    after = event(revision, "assignment.inputs", data,
                  f"Committed the exact Foundations correction input to existing slot {slot}.",
                  f"The observed same-native send and exact context are preserved at SHA-256 {witnessed['sha256']}.",
                  "Wake the same native owner for exact reads, current admission and separate substantive release.")
    current = after["orchestration"]["assignments"][assignment_id]
    assert current["native_id"] == prepared["native_id"] and current["input_receipt"] == receipt
    assert current["baseline"] == prepared["baseline"] and current["state"] == "active"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("operation", choices=["prepare", "commit"])
    parser.add_argument("slot", choices=["A", "B", "RA", "RB"])
    parser.add_argument("--revision", required=True, type=int)
    args = parser.parse_args()
    (prepare if args.operation == "prepare" else commit)(args.slot, args.revision, json.load(sys.stdin))
