"""Reserve one exact current mapped Foundations reviewer."""

import argparse
import json
import subprocess
import sys

from task_operations import ACTOR, MANAGER, ROOT, TASK, TASK_DIR, artifact, encoded, event, keep, read, ref, state, task_state


ROLES = {"RA": "physics-mathematics-researcher", "RB": "physics-mathematics-philosophy-researcher"}
TOOLS = ["spawn_agent", "list_agents", "send_message", "followup_task", "interrupt_agent"]


def relative(path):
    return path.relative_to(ROOT).as_posix()


def reserve(slot, revision, roster):
    task = state()
    assert task["revision"] == revision
    o = task["orchestration"]
    sid = "FOUNDATIONS"
    s = o["subtasks"][sid]
    assert s["round"] == 6 and s["baseline"]["category"] == "extra-complex"

    def current(current_task):
        with task_state.orch.using_retained_verifications(task_state.retained_task_verifications(current_task, TASK_DIR)):
            return task_state.orch.candidate_set(o, sid, current_task, ROOT, TASK_DIR)

    assert task_state.orch.versioned(current)(task) == ["G6-CANDIDATE-FOUNDATIONS-A-R6", "G6-CANDIDATE-FOUNDATIONS-B-R6"]
    assert all(o["assignments"]["G6-FOUNDATIONS-" + k]["state"] == "completed" for k in ("A", "B"))
    aid = "G6-FOUNDATIONS-" + slot
    solver_slot = slot[-1]
    candidate_id = "G6-CANDIDATE-FOUNDATIONS-" + solver_slot + "-R6"
    candidate = artifact(task, o["candidates"][candidate_id]["artifact_id"])
    mapped_scope = o["assignments"][o["candidates"][candidate_id]["assignment_id"]]["fit"]["writes"][0]
    common = s["baseline"]["inputs"][1]
    packet = json.loads(read(common))
    baseline = artifact(task, "baseline_" + s["digest"])
    policy_ref = artifact(task, "G6-POLICY-FOUNDATIONS")
    policy = json.loads(read(policy_ref))
    work = policy["participants"][aid]["namespace"].removesuffix("/collaboration")
    release_dir = relative(MANAGER / "releases/FOUNDATIONS" / aid)

    active = [r["agent_name"] for r in roster["result"]["agents"] if r["agent_status"] == "running"]
    assert roster["tool"] == "collaboration.list_agents" and ACTOR in active and len(active) < 4
    raw_catalog = subprocess.check_output([
        str(ROOT / ".venv/bin/python"), "-B", ".agents/skills/manage-subagent-roles/scripts/role_catalog.py",
        "--repo-root", str(ROOT), "list", "--format", "json",
    ], cwd=ROOT)
    catalog = json.loads(raw_catalog)
    assert catalog["index_status"] == "current" and not catalog["invalid_roles"]
    role_source = next(row for row in catalog["valid_roles"] if row["name"] == ROLES[slot])
    catalog_ref = keep(f"{aid}-catalog-r{revision}.json", raw_catalog)
    role = {
        "name": role_source["name"], "agents_path": role_source["agents_file"], "role_path": role_source["role_file"],
        "agents_sha256": role_source["agents_sha256"], "role_sha256": role_source["role_sha256"], "catalog": catalog_ref,
    }
    assert ref(role["agents_path"])["sha256"] == role["agents_sha256"]
    assert ref(role["role_path"])["sha256"] == role["role_sha256"]

    instructions = ref(MANAGER / "foundations-reviewer-instructions.md")
    predecessor = task_state.capacity_policy(TASK_DIR)["successor"]["predecessor"]
    read(predecessor)
    name = aid + "-contract.json"
    reads = [p for p in s["baseline"]["reads"] if p not in {relative(TASK_DIR), relative(MANAGER.parent)}]
    reads += [
        "AGENTS.md", relative(TASK), work, mapped_scope, release_dir, relative(MANAGER / name), predecessor["path"],
        *[p["namespace"] for p in policy["participants"].values()],
        *[r["path"] for r in [catalog_ref, baseline, candidate, instructions, *s["baseline"]["inputs"], *packet["selected_inputs"]]],
    ]
    reads = list(dict.fromkeys(reads))
    reads = [p for p in reads if not any(p != q and p.startswith(q.rstrip("/") + "/") for q in reads)]
    actor = ACTOR + "/foundations_" + slot.lower()
    contract = keep(name, encoded({
        "task_id": task["task_id"], "execution_id": o["execution_id"], "generation": 6, "subtask": sid,
        "assignment_id": aid, "slot": slot, "function": "reviewer", "expected_native_id": actor,
        "expected_settings": {"model": "gpt-6.1-sol", "effort": "max"}, "role": role,
        "baseline": baseline, "inputs": s["baseline"]["inputs"], "common_packet": common, "policy": policy_ref,
        "candidate_id": candidate_id, "mapped_solver_slot": solver_slot, "candidate": candidate,
        "instructions": instructions, "owner_predecessor": predecessor, "active_pdf_runtime": packet["active_pdf_runtime"],
        "work": work, "reads": reads, "writes": [work], "release_directory": release_dir,
        "criteria": s["baseline"]["criteria"], "protected": s["baseline"]["protected"],
        "required_reads": [
            "SOUL.md", "AGENTS.md", "ROLE.md", "SPECS.md", role["agents_path"], role["role_path"],
            "Policies/physics-research.md", "Policies/physics-publication.md",
            ".agents/skills/communication/SKILL.md", ".agents/skills/communication-physics-writing/SKILL.md",
            ".agents/skills/communication-physics-writing/references/lean-typst-publication.md", ".agents/skills/collaborate/SKILL.md",
        ],
        "bootstrap": "Read-only until actual receipt, exact role/input reads, current admission, early collaboration checkpoints and separate substantive release.",
        "first_assessment_boundary": "Use your assigned candidate only. Board grants are for helper-filtered reads. Preserve your exact first assessment before other verdicts or comparative feedback. Do not load the peer solver or reviewer work.",
    }))
    runtime = keep(f"{aid}-runtime-r{revision}.json", encoded({
        "roster": roster, "available_slots": 4 - len(active), "depth": 2, "tools": TOOLS,
        "inheritance": "Full-history fork without overrides. Current manager context contains no other review verdict.",
    }))
    fit = {
        "objective": "Independently review the exact mapped current Foundations candidate.",
        "capabilities": ["Formal, scientific and nonvacuity review", "Source/native correspondence and all-page checks", "Exact current confined review delivery"],
        "reads": reads, "writes": [work], "deliverable": "Immutable complete mapped first assessment, native reviewed handoff and actual terminal evidence.",
        "tools": ["exec_command", "view_image"], "skills": ["communication", "communication-physics-writing", "collaborate"],
        "authority": s["baseline"]["authority"], "risk": "Stale candidate, unreviewed premise change or first-assessment exposure.",
        "stop": "Return exact pass or actionable rejection, all criteria, current verified native review and stopped work.",
        "rationale": next(x["perspective"] for x in s["baseline"]["slots"] if x["slot"] == slot),
    }
    after = event(
        revision, "assignment.reserve",
        {"assignment_id": aid, "subtask_id": sid, "slot": slot, "role": role, "fit": fit,
         "runtime": {"tools": TOOLS, "depth": 2, "available_slots": 4 - len(active), "evidence": [runtime]},
         "settings": o["settings"], "context": [baseline, *s["baseline"]["inputs"], candidate, instructions, contract]},
        f"Reserved the distinct current Foundations reviewer {slot} for candidate {candidate_id}.",
        f"Current candidate, fresh exact role pair and observed capacity are bound by contract SHA-256 {contract['sha256']}.",
        "Launch the exact reserved reviewer, record actual receipt and reads, then complete current admission before independent first assessment.",
    )
    assert after["orchestration"]["assignments"][aid]["state"] == "reserved"
    print(json.dumps({"contract": contract, "native_id": actor, "baseline": baseline, "role": role, "candidate": candidate}))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("slot", choices=["RA", "RB"])
    parser.add_argument("--revision", required=True, type=int)
    args = parser.parse_args()
    reserve(args.slot, args.revision, json.load(sys.stdin))
