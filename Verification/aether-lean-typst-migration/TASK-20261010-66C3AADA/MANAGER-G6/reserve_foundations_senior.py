"""Reserve the distinct Foundations senior after the exact current mapped passes."""

import argparse
import json
import subprocess
import sys

from rebind_foundations_pdf import NATIVE_TOOLS
from task_operations import ACTOR, MANAGER, ROOT, TASK, TASK_DIR, artifact, encoded, event, keep, read, ref, state, task_state


def reserve(revision, supplied):
    task = state()
    assert task["revision"] == revision
    orch = task["orchestration"]
    sid, aid = "FOUNDATIONS", "G6-FOUNDATIONS-SEN"
    subtask = orch["subtasks"][sid]
    baseline = artifact(task, "baseline_" + subtask["digest"])
    definition = subtask["baseline"]
    assert definition["category"] == "extra-complex" and subtask["round"] == 6
    assert not subtask["active_conflicts"] and aid not in orch["assignments"]

    def current(owner_task):
        with task_state.orch.using_retained_verifications(task_state.retained_task_verifications(owner_task, TASK_DIR)):
            candidates = task_state.orch.candidate_set(orch, sid, owner_task, ROOT, TASK_DIR)
            reviews = task_state.orch.review_set(orch, sid, candidates, ROOT, TASK_DIR)
            return candidates, reviews

    candidates, reviews = task_state.orch.versioned(current)(task)
    assert candidates == [f"G6-CANDIDATE-FOUNDATIONS-{slot}-R6-C1" for slot in ("A", "B")]
    assert reviews == [f"G6-REVIEW-FOUNDATIONS-{slot}-R6-C1" for slot in ("A", "B")]
    owners = [orch["assignments"][f"G6-FOUNDATIONS-{slot}"] for slot in ("A", "B", "RA", "RB")]
    assert all(owner["state"] == "completed" and owner["observations"] for owner in owners)
    candidate_refs = [artifact(task, orch["candidates"][cid]["artifact_id"]) for cid in candidates]
    review_refs = [artifact(task, orch["reviews"][rid]["findings"]) for rid in reviews]
    materials = supplied["materials"]
    material = json.loads(read(materials))
    assert material["task"] == ref(TASK) and material["current_candidates"] == candidate_refs and material["current_reviews"] == review_refs

    roster = supplied["roster"]
    assert roster["tool"] == "collaboration.list_agents"
    running = [row["agent_name"] for row in roster["result"]["agents"] if row["agent_status"] == "running"]
    assert ACTOR in running and len(running) < 4 and not {a["native_id"] for a in owners}.intersection(running)
    raw_catalog = subprocess.check_output([
        str(ROOT / ".venv/bin/python"), "-B", ".agents/skills/manage-subagent-roles/scripts/role_catalog.py",
        "--repo-root", str(ROOT), "list", "--format", "json",
    ], cwd=ROOT)
    catalog = json.loads(raw_catalog)
    assert catalog["index_status"] == "current" and not catalog["invalid_roles"]
    selected = next(row for row in catalog["valid_roles"] if row["name"] == "physics-mathematics-philosophy-researcher")
    role = {"name": selected["name"], "agents_path": selected["agents_file"], "role_path": selected["role_file"],
            "agents_sha256": selected["agents_sha256"], "role_sha256": selected["role_sha256"],
            "catalog": keep(f"{aid}-catalog-r{revision}.json", raw_catalog)}
    assert ref(role["agents_path"])["sha256"] == role["agents_sha256"]
    assert ref(role["role_path"])["sha256"] == role["role_sha256"]

    common = definition["inputs"][1]
    packet = json.loads(read(common))
    policy_ref = definition["inputs"][0]
    policy = json.loads(read(policy_ref))
    work = policy["participants"][aid]["namespace"].removesuffix("/collaboration")
    release_dir = (MANAGER / "releases/FOUNDATIONS" / aid).relative_to(ROOT).as_posix()
    instructions = ref(MANAGER / "foundations-senior-instructions.md")
    predecessor = task_state.capacity_policy(TASK_DIR)["successor"]["predecessor"]
    read(predecessor)
    contract_name = f"{aid}-contract.json"
    reads = list(dict.fromkeys([
        *owners[2]["fit"]["reads"], *owners[3]["fit"]["reads"], work, release_dir,
        (MANAGER / contract_name).relative_to(ROOT).as_posix(), predecessor["path"],
        *[r["path"] for r in [*candidate_refs, *review_refs, materials, instructions, role["catalog"],
                               *material["prior_reviews"], *material["first_assessments"],
                               *material["material_evidence"], material["board_snapshot"]]],
    ]))
    reads = [path for path in reads if not any(path != allowed and path.startswith(allowed.rstrip("/") + "/") for allowed in reads)]
    actor = ACTOR + "/foundations_sen"
    contract = keep(contract_name, encoded({
        "task_id": task["task_id"], "execution_id": orch["execution_id"], "generation": 6, "subtask": sid,
        "assignment_id": aid, "slot": "SEN", "function": "senior", "round": 6, "expected_native_id": actor,
        "expected_settings": {"model": "gpt-6.1-sol", "effort": "max"}, "role": role,
        "baseline": baseline, "inputs": definition["inputs"], "common_packet": common, "policy": policy_ref,
        "candidate_ids": candidates, "candidates": candidate_refs, "review_ids": reviews, "reviews": review_refs,
        "materials": materials, "instructions": instructions, "owner_predecessor": predecessor,
        "active_pdf_runtime": packet["active_pdf_runtime"], "work": work, "writes": [work], "reads": reads,
        "release_directory": release_dir, "criteria": definition["criteria"], "protected": definition["protected"],
        "required_reads": ["SOUL.md", "AGENTS.md", "ROLE.md", "SPECS.md", role["agents_path"], role["role_path"],
                           "Policies/physics-research.md", "Policies/physics-publication.md", ".agents/skills/communication/SKILL.md",
                           ".agents/skills/communication-physics-writing/SKILL.md",
                           ".agents/skills/communication-physics-writing/references/lean-typst-publication.md", ".agents/skills/collaborate/SKILL.md"],
        "bootstrap": "Read-only role, exact context and actual native acknowledgement. Wait for committed reads, current admission, early collaboration checkpoints and the separate substantive release.",
    }))
    runtime = keep(f"{aid}-runtime-r{revision}.json", encoded({
        "roster": roster, "available_slots": 4 - len(running), "depth": 2, "tools": NATIVE_TOOLS,
        "inheritance": "Full-history fork without overrides, using the selected gpt-6.1-sol/max settings.",
    }))
    fit = {
        "objective": "Synthesize both exact passed Foundations candidates into one coherent and finite implementation proposal.",
        "capabilities": ["Mathematical, physical and interpretive synthesis", "Exact domain and dependency review", "Source-faithful native exposition"],
        "reads": reads, "writes": [work], "tools": ["exec_command", "view_image"],
        "skills": ["communication", "communication-physics-writing", "collaborate"], "authority": definition["authority"],
        "deliverable": "One coherent source and formal selection, all criterion and material dispositions, current native synthesis and exact stopped-write evidence.",
        "risk": "Combining incompatible premises, losing an individual obligation or attributing historical evidence to a current owner.",
        "stop": "Return the exact complete selection or a documented material conflict after both current candidates, mapped reviews and all material inputs are examined.",
        "rationale": "Foundations requires one selection across formal constructions, adopted physical assumptions and interpretive source claims. The distinct senior fits all three and owns only its evidence namespace.",
    }
    context = [baseline, *definition["inputs"], *candidate_refs, *review_refs, materials, instructions, contract]
    result = event(revision, "assignment.reserve", {"assignment_id": aid, "subtask_id": sid, "slot": "SEN", "role": role,
                   "fit": fit, "settings": orch["settings"], "context": context,
                   "runtime": {"tools": NATIVE_TOOLS, "depth": 2, "available_slots": 4 - len(running), "evidence": [runtime]}},
                   "Reserved the distinct current Foundations senior after both exact mapped passes.",
                   f"The current pass set, full retained first-assessment lineage, exact material context and fresh role pair are bound by contract SHA-256 {contract['sha256']}.",
                   "Launch the exact senior once, record its actual receipt and scoped reads, then verify current admission before substantive synthesis.")
    assert result["orchestration"]["assignments"][aid]["state"] == "reserved"
    print(json.dumps({"contract": contract, "native_id": actor, "role": role, "context": context}))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--revision", type=int, required=True)
    args = parser.parse_args()
    reserve(args.revision, json.load(sys.stdin))
