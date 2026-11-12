"""Prepare and reserve one current Foundations solver through the Task owner."""

import argparse
import json
import subprocess
import sys

from task_operations import ACTOR, MANAGER, ROOT, TASK, TASK_DIR, artifact, encoded, event, keep, read, ref, state, task_state


ROLES = {"A": "physics-mathematics-researcher", "B": "physics-mathematics-philosophy-researcher"}
TOOLS = ["spawn_agent", "list_agents", "send_message", "followup_task", "interrupt_agent"]


def relative(path):
    return path.relative_to(ROOT).as_posix()


def reserve(slot, revision, roster):
    task = state()
    o = task["orchestration"]
    assert (task["revision"], task["status"], o["stage"]) == (revision, "open", "active")
    assert roster["tool"] == "collaboration.list_agents"
    active = [row["agent_name"] for row in roster["result"]["agents"] if row["agent_status"] == "running"]
    assert ACTOR in active
    capacity = 4 - len(active)
    assert capacity > 0
    sid = "FOUNDATIONS"
    assignment = "G6-FOUNDATIONS-" + slot
    native_id = ACTOR + "/foundations_" + slot.lower()
    assert assignment not in o["assignments"]
    s = o["subtasks"][sid]
    baseline = s["baseline"]
    assert s["round"] == 5 and baseline["category"] == "extra-complex"
    current_baseline = artifact(task, "baseline_" + s["digest"])
    common = baseline["inputs"][1]
    common_value = json.loads(read(common))
    policy_ref = artifact(task, "G6-POLICY-FOUNDATIONS")
    policy = json.loads(read(policy_ref))
    work = policy["participants"][assignment]["namespace"].removesuffix("/collaboration")
    assert work == relative(TASK_DIR / "artifacts/orchestration/work" / assignment)
    release_directory = relative(MANAGER / "releases" / sid / assignment)
    predecessor = task_state.capacity_policy(TASK_DIR)["successor"]["predecessor"]
    read(predecessor)

    result = subprocess.check_output([
        str(ROOT / ".venv/bin/python"), "-B",
        str(ROOT / ".agents/skills/manage-subagent-roles/scripts/role_catalog.py"),
        "--repo-root", str(ROOT), "list", "--format", "json",
    ], cwd=ROOT)
    catalog = json.loads(result)
    assert catalog["index_status"] == "current" and not catalog["invalid_roles"]
    catalog_ref = keep(f"{assignment}-catalog-r{revision}.json", result)
    selected = next(r for r in catalog["valid_roles"] if r["name"] == ROLES[slot])
    role = dict(
        name=selected["name"], agents_path=selected["agents_file"], role_path=selected["role_file"],
        agents_sha256=selected["agents_sha256"], role_sha256=selected["role_sha256"], catalog=catalog_ref,
    )
    for path_key, sha_key in (("agents_path", "agents_sha256"), ("role_path", "role_sha256")):
        assert ref(role[path_key])["sha256"] == role[sha_key]

    read_names = [p for p in baseline["reads"] if p not in {relative(TASK_DIR), relative(MANAGER.parent)}]
    read_names.extend([
        "AGENTS.md", relative(TASK), work, release_directory,
        predecessor["path"], relative(MANAGER / f"{assignment}-contract.json"),
        *[p["namespace"] for p in policy["participants"].values()],
        *[r["path"] for r in [catalog_ref, current_baseline, *baseline["inputs"], *common_value["selected_inputs"]]],
    ])
    reads = list(dict.fromkeys(read_names))
    reads = [p for p in reads if not any(p != q and p.startswith(q.rstrip("/") + "/") for q in reads)]
    perspective = next(x["perspective"] for x in baseline["slots"] if x["slot"] == slot)
    settings = ref(MANAGER.parent / "bootstrap-g6/actual-manager-settings.json")
    assert json.loads(read(settings))["effort"] == "max"
    runtime = keep(f"{assignment}-runtime-r{revision}.json", encoded({
        "roster": roster, "available_slots": capacity,
        "depth": 2, "tools": TOOLS,
        "selected_settings": settings,
        "inherited_context": "Native full-history fork without overrides. Current manager history contains no generation 6 Foundations candidate content. Current siblings receive only operational metadata until both launches and sealing gates.",
        "prior_nested_launch_evidence": json.loads((MANAGER.parent / "bootstrap-g6/native-capability-and-selection.json").read_bytes())["retained_nested_launches"],
    }))
    contract = {
        "task_id": task["task_id"], "execution_id": o["execution_id"], "generation": 6,
        "assignment_id": assignment, "subtask_id": sid, "slot": slot, "function": "solver",
        "expected_native_id": native_id, "expected_settings": {"model": "gpt-6.1-sol", "effort": "max"},
        "role": role, "baseline": current_baseline, "inputs": baseline["inputs"], "common_packet": common,
        "policy": policy_ref, "owner_predecessor": predecessor, "work": work, "release_directory": release_directory,
        "objective": baseline["objective"], "perspective": perspective, "criteria": baseline["criteria"],
        "deliverable": baseline["deliverable"], "stop": baseline["stop"], "reads": reads, "writes": [work],
        "protected": baseline["protected"],
        "required_reads": [
            "SOUL.md", "AGENTS.md", "ROLE.md", "SPECS.md", role["agents_path"], role["role_path"],
            "Policies/physics-research.md", "Policies/physics-publication.md",
            ".agents/skills/communication/SKILL.md", ".agents/skills/communication-physics-writing/SKILL.md",
            ".agents/skills/communication-physics-writing/references/lean-typst-publication.md",
            ".agents/skills/collaborate/SKILL.md",
        ],
        "bootstrap": "Read-only until actual role and input ACK, canonical receipt and role-read confirmation. Then perform current owner admission and before-start/shared-interface collaboration checks. Wait for the explicit exact substantive release before scientific work.",
        "predecessor_access": "The predecessor is for the installed read owner's exact verification and an optional digest check. Its historical Task body and individual prior candidates are outside solver reading context.",
        "collaboration": "Use the current registered policy and helper. Preserve the four checkpoints and first-pass seals. Board namespace grants are for helper-filtered reads. Before release communicate only identity, versions, checks and operational status.",
        "constraints": "Use confined Lean and Typst owner routes within the actual current assignment. Keep original source records, canonical Task/Plan, shared controls and external delivery protected. This assignment grants no further delegation.",
    }
    contract_ref = keep(f"{assignment}-contract.json", encoded(contract))
    packet = [current_baseline, *baseline["inputs"], contract_ref]
    fit = {
        "objective": baseline["objective"],
        "capabilities": ["Full-scope exact mathematical constructions and proof attempts", "Physical and source correspondence", "Confined Lean evidence and native research draft with every-page inspection"],
        "reads": reads, "writes": [work], "deliverable": baseline["deliverable"], "tools": ["exec_command", "view_image"],
        "skills": ["communication", "communication-physics-writing", "collaborate"],
        "authority": baseline["authority"], "risk": "Premise weakening, missing individual claims, stale proof inputs or candidate exposure.",
        "stop": baseline["stop"], "rationale": perspective,
    }
    after = event(
        revision, "assignment.reserve",
        {"assignment_id": assignment, "subtask_id": sid, "slot": slot, "role": role, "fit": fit,
         "runtime": {"tools": TOOLS, "depth": 2, "available_slots": capacity, "evidence": [runtime]},
         "settings": o["settings"], "context": packet},
        f"Reserved distinct current Foundations solver slot {slot}.",
        f"Fresh role catalog, exact paired sources, native capacity and inheritance are bound to contract SHA-256 {contract_ref['sha256']}.",
        "Launch the reserved native agent once, observe its actual receipt and required reads, then run current admission.",
    )
    assert after["orchestration"]["assignments"][assignment]["state"] == "reserved"
    print(json.dumps({"contract": contract_ref, "expected_native_id": native_id, "role": role, "baseline": current_baseline, "work": work}))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("slot", choices=["A", "B"])
    parser.add_argument("--revision", required=True, type=int)
    args = parser.parse_args()
    reserve(args.slot, args.revision, json.load(sys.stdin))
