"""Prepare and commit the same implementer's exact public-proof continuation."""

import argparse
from copy import deepcopy
import json
import subprocess
import sys

from rebind_foundations_first_layer_review import FIRST_LAYER
from rebind_foundations_pdf import NATIVE_TOOLS
from register_foundations_synthesis import ACCEPTANCE, ARTIFACT
from reserve_foundations_implementer import ACTUAL_ID, OWNER, references
from task_operations import ACTOR, MANAGER, ROOT, artifact, encoded, event, keep, read, ref, state


def load(reference):
    return json.loads(read(reference))


def prepare(revision, supplied):
    task = state()
    orch = task["orchestration"]
    assignment = orch["assignments"][OWNER]
    assert task["revision"] == revision and task["status"] == "open" and orch["stage"] == "active"
    assert assignment["state"] == "completed" and assignment["observations"]
    assert assignment["native_id"] == ACTUAL_ID and assignment["acceptance_id"] == ACCEPTANCE
    assert all(orch["assignments"][f"G6-FOUNDATIONS-{slot}"]["state"] == "completed" for slot in ("RA", "RB"))
    baseline = artifact(task, "baseline_" + assignment["baseline"])
    proposal = artifact(task, ARTIFACT)
    handoff = artifact(task, FIRST_LAYER)
    reviewed = load(handoff)
    approvals = {}
    for component, selection in supplied["review_inspections"].items():
        assert component in ("logic", "decomposition")
        inspection = load(selection)
        assert inspection["status"] == "passed_current_independent_first_layer_review"
        assert inspection["component"] == component and inspection["implementer_handoff"] == handoff
        canonical = artifact(task, inspection["registered_artifact_id"])
        assert read(canonical) == read(inspection["review"])
        packet = reviewed["review_packets"][component]
        leaves = [inspection["scientific_review"], inspection["nonvacuity_review"]]
        for leaf in leaves:
            result = load(leaf)
            assert result["decision"] == "approved" and not result["recovery_claim"]
            assert result["target"] == packet["theorem_target"] and result["exports"] == packet["theorem_exports_in_order"]
            assert result["source_model"] == packet["source_model"]
            assert result["owner"]["binding"]["actor"] != ACTUAL_ID
        approvals[component] = {
            "registered_review": canonical, "manager_inspection": selection,
            "scientific_review": leaves[0], "nonvacuity_review": leaves[1],
            "typed_result": packet["typed_result"], "target": packet["theorem_target"],
        }
    assert approvals

    roster = supplied["roster"]
    assert roster["tool"] == "collaboration.list_agents"
    active = [row["agent_name"] for row in roster["result"]["agents"] if row["agent_status"] == "running"]
    assert ACTOR in active and ACTUAL_ID not in active and len(active) < 4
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
    role["catalog"] = keep(f"{OWNER}-public-proof-catalog-r{revision}.json", raw_catalog)
    previous = ref(MANAGER / f"{OWNER}-contract.json")
    contract = load(previous)
    assert contract["expected_native_id"] == ACTUAL_ID and contract["writes"] == assignment["fit"]["writes"]
    recorded_preimages = {r["path"]: r["sha256"] for r in reviewed["preservation"]["all_15_canonical_preimages_or_absences"] if r["sha256"]}
    assert {r["path"]: r["sha256"] for r in contract["current_source_preimages"]} == recorded_preimages
    for source in contract["current_source_preimages"]:
        read(source)
    instructions = ref(MANAGER / "foundations-first-layer-public-proof-instructions.md")
    name = f"{OWNER}-public-proof-contract.json"
    extra = [handoff, previous, instructions]
    for component in ("logic", "decomposition"):
        if component in approvals:
            extra.extend(approvals[component].values())
    ordered = list({row["path"]: row for row in [*assignment["context"], *extra]}.values())
    assert baseline in ordered and proposal in ordered and len(ordered) < 200
    roots = set(assignment["fit"]["reads"])
    roots.update(row["path"] for row in ordered)
    roots.add(role["catalog"]["path"])
    roots.add((MANAGER / name).relative_to(ROOT).as_posix())
    for component in approvals.values():
        for key in ("scientific_review", "nonvacuity_review"):
            roots.update(row["path"] for row in references(load(component[key])))
    reads = [path for path in sorted(roots) if not any(path != root and path.startswith(root.rstrip("/") + "/") for root in roots)]
    assert len(reads) <= 500
    for row in ordered:
        read(row)
    fit = deepcopy(assignment["fit"])
    fit.update(
        objective="Execute current public first-layer proof acceptance for exact independently reviewed Foundations targets.",
        reads=reads,
        deliverable="Actual public theorem and definition-statement results, exact source preservation and stopped evidence.",
        stop="Return the bounded public acceptances and exact affected refusals, then stop every process and write.",
    )
    contract.update(
        role=role, reads=reads, instructions=instructions, context_before_contract=ordered,
        prior_contract=previous, stopped_first_layer=handoff, independent_reviews=approvals,
        bootstrap="Read-only same-native role and input acknowledgement. Wait for current admission and separate substantive release.",
    )
    contract_ref = keep(name, encoded(contract))
    roster_ref = keep(f"{OWNER}-public-proof-roster-r{revision}.json", encoded({
        "roster": roster, "same_native": ACTUAL_ID, "available_slots": 4 - len(active), "settings": assignment["settings"],
    }))
    prepared = keep(f"{OWNER}-public-proof-prepared.json", encoded({
        "revision": revision, "assignment": OWNER, "native_id": ACTUAL_ID, "contract": contract_ref,
        "context": [*ordered, contract_ref], "role": role, "fit": fit,
        "runtime": {"tools": NATIVE_TOOLS, "depth": 2, "available_slots": 4 - len(active), "evidence": [roster_ref]},
    }))
    print(json.dumps({"prepared": prepared, "contract": contract_ref, "components": list(approvals), "context_count": len(ordered) + 1}))


def commit(revision, delivered):
    task = state()
    assert task["revision"] == revision
    assignment = task["orchestration"]["assignments"][OWNER]
    prepared = load(ref(MANAGER / f"{OWNER}-public-proof-prepared.json"))
    assert assignment["state"] == "completed" and assignment["native_id"] == prepared["native_id"] == ACTUAL_ID
    assert delivered["tool"] == "collaboration.send_message" and delivered["native_id"] == ACTUAL_ID
    assert delivered["context"] == prepared["context"] and delivered["contract"] == prepared["contract"]
    delivery = keep(f"{OWNER}-public-proof-input-delivery.json", encoded(delivered))
    receipt = {
        "tool": "collaboration.send_message", "native_id": ACTUAL_ID,
        "artifact_sha256s": [r["sha256"] for r in prepared["context"]],
        "evidence": f"Actual non-waking exact packet and outcome at {delivery['path']} SHA-256 {delivery['sha256']}. Recipient observation is separate.",
    }
    outcome = event(revision, "assignment.inputs", {
        "assignment_id": OWNER, "receipt": receipt, **{key: prepared[key] for key in ("role", "fit", "runtime", "context")},
        "reason": "Same distinct implementer public-proof continuation using exact stopped current scientific and nonvacuity judgments. Protect both canonical preimages and retain original operation attribution.",
    }, "Committed the exact independent first-layer findings to the existing Foundations implementer.",
        f"The actual non-waking send and exact context are recorded with SHA-256 {delivery['sha256']}.",
        "Wake the same implementer for exact role reads, admission, checkpoints and a separate public-proof release.")
    current = outcome["orchestration"]["assignments"][OWNER]
    assert current["state"] == "active" and current["native_id"] == ACTUAL_ID and current["input_receipt"] == receipt


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("operation", choices=["prepare", "commit"])
    parser.add_argument("--revision", required=True, type=int)
    arguments = parser.parse_args()
    (prepare if arguments.operation == "prepare" else commit)(arguments.revision, json.load(sys.stdin))
