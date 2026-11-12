"""Bind the existing reviewers to exact stopped first-layer evidence."""

import argparse
from copy import deepcopy
import json
from pathlib import Path
import subprocess
import sys

from rebind_foundations_pdf import NATIVE_TOOLS
from register_foundations_synthesis import ACCEPTANCE, ARTIFACT, SUBTASK
from reserve_foundations_implementer import OWNER, native_reference_paths, references
from task_operations import ACTOR, MANAGER, ROOT, artifact, encoded, event, keep, read, ref, state


FIRST_LAYER = "G6-FOUNDATIONS-IMPL-R6-FIRST-LAYER"
COMPONENTS = {"RA": "logic", "RB": "decomposition"}


def load(row):
    return json.loads(read(row))


def selected_reviewer(task, slot):
    return task["orchestration"]["assignments"]["G6-FOUNDATIONS-" + slot]


def prepare(slot, revision, roster):
    task = state()
    orch = task["orchestration"]
    st = orch["subtasks"][SUBTASK]
    assignment = selected_reviewer(task, slot)
    aid = assignment["assignment_id"]
    component = COMPONENTS[slot]
    assert task["revision"] == revision and task["status"] == "open" and orch["stage"] == "active"
    assert assignment["state"] == "completed" and assignment["observations"] and assignment["function"] == "reviewer"
    assert assignment["baseline"] == st["digest"] and assignment["round"] == st["round"] == 6
    assert orch["assignments"][OWNER]["state"] == "completed" and orch["assignments"][OWNER]["acceptance_id"] == ACCEPTANCE
    handoff = artifact(task, FIRST_LAYER)
    proposal = artifact(task, ARTIFACT)
    implementation = load(proposal)
    inspected = ref(MANAGER / f"foundations-first-layer-{component}-manager-inspection-r1681.json")
    inspection = load(inspected)
    assert inspection["status"] == "passed_typed_packet_inspection"
    result_ref = inspection["result"]
    result = load(result_ref)
    assert result["component"] == component
    instructions = ref(MANAGER / "foundations-first-layer-review-instructions.md")
    candidate_id = f"G6-CANDIDATE-FOUNDATIONS-{slot[-1]}-R6-C1"
    candidate = artifact(task, orch["candidates"][candidate_id]["artifact_id"])
    prior_review_id = f"G6-REVIEW-FOUNDATIONS-{slot[-1]}-R6-C1"
    prior_review = artifact(task, orch["reviews"][prior_review_id]["findings"])
    assert orch["reviews"][prior_review_id]["outcome"] == "passed"
    assert orch["reviews"][prior_review_id]["candidate_id"] == candidate_id
    barrier = load(ref(MANAGER / "foundations-first-assessment-barrier-r1645.json"))
    first = next(row["first_assessment"] for row in barrier["reviewers"] if row["assignment"] == aid)
    previous_contract = ref(MANAGER / f"{aid}-correction1-contract.json")
    previous = load(previous_contract)
    assert previous["expected_native_id"] == assignment["native_id"] and previous["writes"] == assignment["fit"]["writes"]
    policy, common, memory, *_ = st["baseline"]["inputs"]
    runtime = load(common)["active_pdf_runtime"]

    assert roster["tool"] == "collaboration.list_agents"
    active = [r["agent_name"] for r in roster["result"]["agents"] if r["agent_status"] == "running"]
    assert ACTOR in active and assignment["native_id"] not in active and len(active) < 4
    raw_catalog = subprocess.check_output([
        str(ROOT / ".venv/bin/python"), "-B", ".agents/skills/manage-subagent-roles/scripts/role_catalog.py",
        "--repo-root", str(ROOT), "list", "--format", "json",
    ], cwd=ROOT)
    catalog = json.loads(raw_catalog)
    assert catalog["index_status"] == "current" and not catalog["invalid_roles"]
    role = deepcopy(assignment["role"])
    selected = next(r for r in catalog["valid_roles"] if r["name"] == role["name"])
    assert (role["agents_path"], role["role_path"], role["agents_sha256"], role["role_sha256"]) == (
        selected["agents_file"], selected["role_file"], selected["agents_sha256"], selected["role_sha256"],
    )
    role["catalog"] = keep(f"{aid}-first-layer-catalog-r{revision}.json", raw_catalog)
    baseline = artifact(task, "baseline_" + st["digest"])
    exact = [baseline, *st["baseline"]["inputs"], candidate, prior_review, first, proposal, handoff,
             result_ref, inspected, instructions]
    for row in exact:
        read(row)
    roots = set(assignment["fit"]["reads"])
    roots.update([r["path"] for r in exact] + [role["catalog"]["path"], previous_contract["path"]])
    roots.update(r["path"] for r in references(implementation["native_research_draft"]))
    for name in ("implementation_proposal", "claim_selection", "material_dispositions"):
        roots.add(implementation[name]["path"])
    roots.update(r["path"] for r in references(load(implementation["claim_selection"])))
    roots.update(r["path"] for r in references(result))
    roots.update(r["path"] for r in load(result["write_exclusion"])["protected"])
    for locator in result["theorem_locators"] + result["definition_locators"]:
        roots.update(r["path"] for r in references(load(locator["export"])))
    roots.update(native_reference_paths([result["trusted_export"], *[load(result["input_closure"])[k]
                                                                       for k in ("candidate_compile", "candidate_export", "replay")]]))
    roots.add((MANAGER.parent / "work/G5-RUNTIME/prepared-four-module-r7").relative_to(ROOT).as_posix())
    contract_name = f"{aid}-first-layer-contract.json"
    roots.add((MANAGER / contract_name).relative_to(ROOT).as_posix())
    release_dir = (MANAGER / "releases/FOUNDATIONS" / aid).relative_to(ROOT).as_posix()
    roots.add(release_dir)
    roots = {path for path in roots if not path.startswith("/")}
    reads = [path for path in sorted(roots) if not any(path != root and path.startswith(root.rstrip("/") + "/") for root in roots)]
    assert len(reads) <= 500 and all(any(row["path"] == p or row["path"].startswith(p + "/") for p in reads) for row in exact)
    fit = deepcopy(assignment["fit"])
    fit.update(
        objective=f"Independently review current Foundations {component} implementation and nonvacuity.",
        reads=reads,
        deliverable="Current source, scientific and nonvacuity review, eligible exact theorem-review leaves and current native review draft.",
        stop="Return the exact assigned component review and evidence, then stop all processes and writes.",
    )
    contract = keep(contract_name, encoded({
        "task_id": task["task_id"], "execution_id": orch["execution_id"], "generation": 6, "subtask": SUBTASK,
        "assignment_id": aid, "slot": slot, "function": "reviewer", "component": component, "round": 6,
        "expected_native_id": assignment["native_id"], "expected_settings": {"model": "gpt-6.1-sol", "effort": "max"},
        "role": role, "baseline": baseline, "inputs": st["baseline"]["inputs"], "common_packet": common,
        "policy": policy, "memory": memory, "prior_contract": previous_contract, "original_candidate": candidate,
        "original_mapped_review": prior_review, "first_assessment": first, "acceptance": ACCEPTANCE,
        "accepted_synthesis": proposal, "stopped_implementer_handoff": handoff, "typed_result": result_ref,
        "manager_typed_inspection": inspected, "instructions": instructions, "active_pdf_runtime": runtime,
        "owner_predecessor": previous["owner_predecessor"], "context_before_contract": exact, "required_reads": previous["required_reads"],
        "reads": reads, "writes": fit["writes"], "work": fit["writes"][0], "release_directory": release_dir,
        "criteria": st["baseline"]["criteria"], "protected": st["baseline"]["protected"],
        "bootstrap": "Same native ordered role/input acknowledgement only. Wait for committed reads, current admission and separate substantive review release.",
    }))
    roster_ref = keep(f"{aid}-first-layer-roster-r{revision}.json", encoded({
        "roster": roster, "native_id": assignment["native_id"], "available_slots": 4 - len(active),
        "settings": assignment["settings"],
    }))
    result = keep(f"{aid}-first-layer-prepared.json", encoded({
        "revision": revision, "assignment_id": aid, "native_id": assignment["native_id"], "role": role,
        "fit": fit, "runtime": {"tools": NATIVE_TOOLS, "depth": 2, "available_slots": 4 - len(active), "evidence": [roster_ref]},
        "context": [*exact, contract], "contract": contract,
    }))
    print(json.dumps({"prepared": result, "contract": contract, "component": component, "read_paths": len(reads), "context_count": len(exact) + 1}))


def commit(slot, revision, delivered):
    task = state()
    assignment = selected_reviewer(task, slot)
    aid = assignment["assignment_id"]
    assert task["revision"] == revision and assignment["state"] == "completed"
    prepared = load(ref(MANAGER / f"{aid}-first-layer-prepared.json"))
    assert delivered["tool"] == "collaboration.send_message"
    assert delivered["native_id"] == prepared["native_id"] == assignment["native_id"]
    assert delivered["context"] == prepared["context"] and delivered["contract"] == prepared["contract"]
    delivery = keep(f"{aid}-first-layer-input-delivery.json", encoded(delivered))
    receipt = {
        "tool": "collaboration.send_message", "native_id": prepared["native_id"],
        "artifact_sha256s": [r["sha256"] for r in prepared["context"]],
        "evidence": f"Actual non-waking input message and exact versions at {delivery['path']} SHA-256 {delivery['sha256']}. Recipient observation remains separate.",
    }
    outcome = event(revision, "assignment.inputs", {
        "assignment_id": aid, "receipt": receipt, **{key: prepared[key] for key in ("role", "fit", "runtime", "context")},
        "reason": "Bind exact stopped first-layer output to the same existing reviewer for current independent scientific and nonvacuity review. Preserve prior mapped proposal findings and the unchanged Foundations baseline.",
    }, f"Committed the exact first-layer review packet for existing Foundations slot {slot}.",
        f"The actual send and exact input versions are preserved by SHA-256 {delivery['sha256']}.",
        "Wake the same reviewer for exact read acknowledgement, current admission and a new substantive review release.")
    current = selected_reviewer(outcome, slot)
    assert current["state"] == "active" and current["native_id"] == prepared["native_id"] and current["input_receipt"] == receipt


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("operation", choices=["prepare", "commit"])
    parser.add_argument("slot", choices=sorted(COMPONENTS))
    parser.add_argument("--revision", required=True, type=int)
    args = parser.parse_args()
    (prepare if args.operation == "prepare" else commit)(args.slot, args.revision, json.load(sys.stdin))
