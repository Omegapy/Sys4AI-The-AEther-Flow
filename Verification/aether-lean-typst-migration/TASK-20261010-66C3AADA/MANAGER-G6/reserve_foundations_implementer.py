"""Reserve the distinct Foundations implementer for the accepted first layer."""

import argparse
import json
from pathlib import Path
import subprocess
import sys

from rebind_foundations_pdf import NATIVE_TOOLS
from register_foundations_synthesis import ACCEPTANCE, ARTIFACT, SUBTASK, SYNTHESIS
from task_operations import ACTOR, MANAGER, ROOT, TASK, TASK_DIR, artifact, encoded, event, keep, read, ref, state, task_state


OWNER = "G6-FOUNDATIONS-IMPL"
ACTUAL_ID = ACTOR + "/foundations_impl"


def load(reference):
    return json.loads(read(reference))


def references(value):
    if isinstance(value, dict):
        if set(value) == {"path", "sha256"}:
            if value["sha256"] is not None:
                yield value
        else:
            for child in value.values():
                yield from references(child)
    elif isinstance(value, list):
        for child in value:
            yield from references(child)


def native_reference_paths(initial):
    pending = list(initial)
    names = set()
    while pending:
        reference = pending.pop()
        name = reference["path"]
        if name in names:
            continue
        names.add(name)
        if Path(name).name in ("execution.json", "object-view.json", "run.json"):
            payload = load(reference)
            if payload["kind"] in ("formal_execution", "formal_object_view", "native_run"):
                pending.extend(references(payload))
    return names


def reserve(revision, supplied, attempt):
    task = state()
    assert task["revision"] == revision == 1678 and task["status"] == "open"
    orch = task["orchestration"]
    assert orch["stage"] == "active" and OWNER not in orch["assignments"]
    st = orch["subtasks"][SUBTASK]
    definition = st["baseline"]
    assert st["round"] == 6 and st["active_conflicts"] == []

    def check(current):
        retained = task_state.retained_task_verifications(current, TASK_DIR)
        with task_state.orch.using_retained_verifications(retained):
            return task_state.orch.acceptance_current(orch, ACCEPTANCE, current, ROOT, TASK_DIR)

    accepted = task_state.orch.versioned(check)(task)
    assert accepted["synthesis_id"] == SYNTHESIS and accepted["artifact_id"] == ARTIFACT
    proposal_ref = artifact(task, ARTIFACT)
    proposal = load(proposal_ref)
    proposal_spec = load(proposal["implementation_proposal"])
    assert proposal_spec["scope"] == {
        "all_plan_requirements": 33, "all_plan_units": 34, "home_owner_claims": 41,
        "open_owner_duties": 21, "original_plan_unit": "TASK-015", "papers": 9, "selected_claims": 63,
    }

    roster = supplied["roster"]
    assert roster["tool"] == "collaboration.list_agents"
    active = [row["agent_name"] for row in roster["result"]["agents"] if row["agent_status"] == "running"]
    assert ACTOR in active and ACTUAL_ID not in active and len(active) < 4
    team = [orch["assignments"]["G6-FOUNDATIONS-" + slot] for slot in ("A", "B", "RA", "RB", "SEN")]
    assert all(a["state"] == "completed" and a["observations"] and a["native_id"] not in active for a in team)
    assert len({a["native_id"] for a in team}) == 5
    catalog_bytes = subprocess.check_output([
        str(ROOT / ".venv/bin/python"), "-B", ".agents/skills/manage-subagent-roles/scripts/role_catalog.py",
        "--repo-root", str(ROOT), "list", "--format", "json",
    ], cwd=ROOT)
    catalog = json.loads(catalog_bytes)
    assert catalog["index_status"] == "current" and not catalog["invalid_roles"]
    role_row = next(row for row in catalog["valid_roles"] if row["name"] == "physics-mathematics-researcher")
    role = {
        "name": role_row["name"], "agents_path": role_row["agents_file"], "role_path": role_row["role_file"],
        "agents_sha256": role_row["agents_sha256"], "role_sha256": role_row["role_sha256"],
        "catalog": keep(f"{OWNER}-catalog-r{revision}-attempt{attempt}.json", catalog_bytes),
    }
    assert ref(role["agents_path"])["sha256"] == role["agents_sha256"]
    assert ref(role["role_path"])["sha256"] == role["role_sha256"]

    baseline = artifact(task, "baseline_" + st["digest"])
    policy, common_ref, memory, *_ = definition["inputs"]
    common = load(common_ref)
    first_layer = ref(MANAGER / "foundations-first-layer-preimages-r1674.json")
    preflight = load(first_layer)
    assert preflight["status"] == "preflight_only"
    for source in preflight["sources"]:
        read(source)
    assert [row["destination"] for row in proposal_spec["ordered_lean_homes"][:2]] == [r["path"] for r in preflight["sources"]]
    adopt = proposal_spec["prepared_independent_target_evidence"]["frozen_target_adoption"]
    assert adopt == common["current_target_adoption"]
    adoption = load(adopt)
    target_refs = [r for row in adoption["decisions"] for r in row["trusted_closure"]]
    old_executions = [row["record"] for phases in preflight["original_operations"].values() for row in phases.values()]
    native_paths = native_reference_paths(old_executions)
    historic_source_root = MANAGER.parent / "work/G5-FOUNDATIONS-IMPL"
    method = [ref(historic_source_root / p) for p in (
        "stage1/typed-positive-v2.py", "stage1-acceptance/public-acceptance-v1.py",
        "stage1-acceptance/run-definition-statements-v1.py",
    )]
    admitted_work = load(policy)["participants"][OWNER]["namespace"].removesuffix("/collaboration")
    assert admitted_work in definition["writes"] and not (ROOT / admitted_work).is_symlink()
    board = (MANAGER / "boards/FOUNDATIONS/collaboration").relative_to(ROOT).as_posix()
    release_dir = (MANAGER / "releases/FOUNDATIONS" / OWNER).relative_to(ROOT).as_posix()
    contract_name = f"{OWNER}-contract.json"
    instructions = ref(MANAGER / "foundations-implementer-first-layer-instructions.md")
    predecessor = task_state.capacity_policy(TASK_DIR)["successor"]["predecessor"]
    read(predecessor)
    ordered = [baseline, *definition["inputs"], proposal_ref, proposal["implementation_proposal"],
               proposal["claim_selection"], proposal["material_dispositions"], first_layer,
               adopt, preflight["historical_records"]["stage1"], preflight["historical_records"]["old_acceptance"],
               instructions]
    assert len(ordered) == len({r["path"] for r in ordered})
    for r in ordered:
        read(r)
    docs = ["SOUL.md", "AGENTS.md", "ROLE.md", "SPECS.md", role["agents_path"], role["role_path"],
            "Policies/physics-research.md", "Policies/physics-publication.md", ".agents/skills/communication/SKILL.md",
            ".agents/skills/communication-physics-writing/SKILL.md",
            ".agents/skills/communication-physics-writing/references/lean-typst-publication.md",
            ".agents/skills/collaborate/SKILL.md"]
    base_reads = [p for p in definition["reads"] if not p.startswith(("Tasks/", "Verification/"))]
    selected_refs = [
        *ordered, *method, role["catalog"], *common["selected_inputs"], *references(proposal_spec),
        *references(load(proposal["claim_selection"])), *proposal["candidate_refs"], *proposal["mapped_review_refs"],
        *references(preflight), *target_refs, predecessor,
    ]
    # The native inventory is one already-pinned support unit. Keep the exact
    # operative reference inventory in the contract instead of granting a broader owner root.
    inventory_dir = (MANAGER.parent / "work/G5-RUNTIME/prepared-four-module-r7").relative_to(ROOT).as_posix()
    exact_paths = [r["path"] for r in selected_refs if not r["path"].startswith("/")]
    reads = list(dict.fromkeys([
        *base_reads, *docs, ref(TASK)["path"], admitted_work, board, release_dir, inventory_dir,
        (MANAGER / contract_name).relative_to(ROOT).as_posix(), *exact_paths,
        *sorted(name for name in native_paths if not name.startswith("/")),
    ]))
    reads = [p for p in reads if not any(p != root and p.startswith(root.rstrip("/") + "/") for root in reads)]
    assert len(reads) <= 500
    assert all(any(path == root or path.startswith(root.rstrip("/") + "/") for root in reads)
               for path in [*exact_paths, *[name for name in native_paths if not name.startswith("/")]])
    assert not any(path in reads for path in (str(TASK_DIR.relative_to(ROOT)), str(MANAGER.parent.relative_to(ROOT))))
    contract = keep(contract_name, encoded({
        "task_id": task["task_id"], "execution_id": orch["execution_id"], "generation": 6, "subtask": SUBTASK,
        "assignment_id": OWNER, "slot": "IMPL", "function": "implementer", "round": 6,
        "expected_native_id": ACTUAL_ID, "expected_settings": {"model": "gpt-6.1-sol", "effort": "max"},
        "role": role, "baseline": baseline, "inputs": definition["inputs"], "common_packet": common_ref,
        "policy": policy, "memory": memory, "acceptance": ACCEPTANCE, "synthesis": proposal_ref,
        "implementation_specification": proposal["implementation_proposal"], "claim_selection": proposal["claim_selection"],
        "first_layer_preflight": first_layer, "r2_target_adoption": adopt, "historical_method": method,
        "current_source_preimages": preflight["sources"], "required_reads": docs, "context_before_contract": ordered,
        "active_pdf_runtime": common["active_pdf_runtime"], "owner_predecessor": predecessor,
        "reads": reads, "work": admitted_work, "writes": [admitted_work], "release_directory": release_dir,
        "protected": [*definition["protected"], *[r["path"] for r in proposal_spec["proposed_homes_exact"]]],
        "criteria": definition["criteria"], "instructions": instructions,
        "bootstrap": "Read only with an own-root acknowledgement. Wait for the canonical role reads, current admission and actual collaboration checkpoints, and a new manager substantive release.",
    }))
    runtime = keep(f"{OWNER}-runtime-r{revision}-attempt{attempt}.json", encoded({
        "roster": roster, "available_slots": 4 - len(active), "depth": 2, "tools": NATIVE_TOOLS,
        "inheritance": "Full-history fork, exact selected gpt-6.1-sol/max, with model and effort arguments omitted.",
    }))
    fit = {
        "objective": "Prepare first-layer current typed evidence for the exact accepted Foundations implementation.",
        "capabilities": ["Lean statement, environment and proof correspondence", "Physical and mathematical scope preservation", "Current native evidence"],
        "reads": reads, "writes": [admitted_work], "tools": ["exec_command", "view_image"],
        "skills": ["communication", "communication-physics-writing", "collaborate"], "authority": definition["authority"],
        "deliverable": "Exact Logic/Decomposition typed evidence and separate review inputs, actual preservation and stopped evidence.",
        "risk": "Confusing the Logic proof and mixed statement targets, weakening the exact trust boundary, or importing prepared but unaccepted predecessor support.",
        "stop": "Return the bounded current first-layer evidence for assigned independent review, then stop every job and write.",
        "rationale": "The physics-mathematics role covers exact proof correspondence, nonvacuity scope and scientific implementation. The delivery-only role excludes mathematical repair.",
    }
    context = [*ordered, contract]
    result = event(revision, "assignment.reserve", {
        "assignment_id": OWNER, "subtask_id": SUBTASK, "slot": "IMPL", "role": role,
        "fit": fit, "settings": orch["settings"], "context": context,
        "runtime": {"tools": NATIVE_TOOLS, "depth": 2, "available_slots": 4 - len(active), "evidence": [runtime]},
    }, "Reserved the distinct implementer for the exact accepted Foundations proposal.",
        f"The current first-layer grants, exact source preimages, target decisions and accepted proposal bind {contract['sha256']}.",
        "Launch the implementer once. Record its actual receipt and ordered reads before current admission and substantive release.", attempt=attempt)
    assignment = result["orchestration"]["assignments"][OWNER]
    assert assignment["state"] == "reserved" and assignment["acceptance_id"] == ACCEPTANCE
    print(json.dumps({"contract": contract, "native_id": ACTUAL_ID, "role": role, "context_count": len(context), "read_path_count": len(reads)}))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--revision", required=True, type=int)
    parser.add_argument("--attempt", type=int, default=1)
    arguments = parser.parse_args()
    reserve(arguments.revision, json.load(sys.stdin), arguments.attempt)
