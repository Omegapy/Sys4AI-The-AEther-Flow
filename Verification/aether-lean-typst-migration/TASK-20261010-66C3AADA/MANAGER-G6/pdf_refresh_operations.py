"""Publish exact PDF refresh inputs and reserve the separate delivery owner."""

import argparse
import json
import subprocess
import sys

from task_operations import ACTOR, ASSIGNMENT, MANAGER, ROOT, TASK, artifact, encoded, event, keep, read, ref, state


TOOLS = ["spawn_agent", "list_agents", "send_message", "followup_task", "interrupt_agent"]
POLICY_ID = "G6-POLICY-PDF-REFRESH"
ROLE = "physics-delivery-engineer"
PREPARED = MANAGER / "pdf-refresh-prepared-v2.json"


def prepare(operation, revision, roster=None):
    task = state()
    o = task["orchestration"]
    assert (task["revision"], task["status"], o["stage"]) == (revision, "open", "active")
    p = json.loads(PREPARED.read_bytes())
    assert ref(PREPARED)["sha256"] == "afcbfbc8e8cbec55543e558d64eb1bbf832ed418db8ad289bb8bf78b61f19d13"
    sid, aid = p["subtask"], p["assignment"]
    read(p["inputs"])
    read(p["policy_source"])
    if operation == "policy":
        result = event(
            revision, "artifact.register", {"artifact_id": POLICY_ID, "assignment_id": ASSIGNMENT, "source_path": p["policy_source"]["path"]},
            "Registered the bounded PDF runtime refresh collaboration policy.",
            "The policy retains a single accountable delivery owner and a separate production consumer.",
            "Publish the exact PDF qualification definition through the Task owner.",
        )
        assert artifact(result, POLICY_ID)["sha256"] == p["policy_source"]["sha256"]
        return
    if operation == "define":
        baseline = p["baseline_template"]
        baseline["inputs"][0] = artifact(task, POLICY_ID)
        result = event(
            revision, "subtask.define", {"subtask_id": sid, "baseline": baseline},
            "Published the separate bounded current PDF qualification definition.",
            f"Prepared exact input package SHA-256 {p['inputs']['sha256']} binds old profile bytes, current runtime evidence and the unchanged formal profile.",
            "Reserve a distinct current physics delivery engineer in the observed released native slot.",
        )
        assert result["orchestration"]["subtasks"][sid]["baseline"] == baseline
        return
    assert roster["tool"] == "collaboration.list_agents"
    active = [x["agent_name"] for x in roster["result"]["agents"] if x["agent_status"] == "running"]
    assert ACTOR in active and len(active) < 4
    current = o["subtasks"][sid]
    baseline = current["baseline"]
    baseline_ref = artifact(task, "baseline_" + current["digest"])
    command = [
        str(ROOT / ".venv/bin/python"), "-B",
        str(ROOT / ".agents/skills/manage-subagent-roles/scripts/role_catalog.py"),
        "--repo-root", str(ROOT), "list", "--format", "json",
    ]
    raw_catalog = subprocess.check_output(command, cwd=ROOT)
    catalog = json.loads(raw_catalog)
    assert catalog["index_status"] == "current" and not catalog["invalid_roles"]
    catalog_ref = keep(f"{aid}-catalog-r{revision}.json", raw_catalog)
    selected = next(r for r in catalog["valid_roles"] if r["name"] == ROLE)
    role = dict(
        name=selected["name"], agents_path=selected["agents_file"], role_path=selected["role_file"],
        agents_sha256=selected["agents_sha256"], role_sha256=selected["role_sha256"], catalog=catalog_ref,
    )
    assert ref(role["agents_path"])["sha256"] == role["agents_sha256"]
    assert ref(role["role_path"])["sha256"] == role["role_sha256"]
    contract_path = MANAGER / f"{aid}-contract.json"
    release = MANAGER / "releases" / sid / aid
    read_paths = list(dict.fromkeys([
        *baseline["reads"], *[r["path"] for r in [baseline_ref, *baseline["inputs"], catalog_ref]],
        contract_path.relative_to(ROOT).as_posix(), release.relative_to(ROOT).as_posix(),
    ]))
    native_path = ACTOR + "/pdf_runtime"
    contract = keep(contract_path.name, encoded({
        "task_id": task["task_id"], "task_path": ref(TASK)["path"], "execution_id": o["execution_id"],
        "generation": 6, "assignment_id": aid, "subtask_id": sid, "slot": "WORKER",
        "expected_native_id": native_path, "expected_settings": {"model": "gpt-6.1-sol", "effort": "max"},
        "role": role, "baseline": baseline_ref, "inputs": baseline["inputs"], "work": baseline["writes"][0],
        "reads": read_paths, "writes": baseline["writes"], "protected": baseline["protected"],
        "criteria": baseline["criteria"], "release_directory": release.relative_to(ROOT).as_posix(),
        "required_reads": [
            "SOUL.md", "AGENTS.md", "ROLE.md", "SPECS.md", role["agents_path"], role["role_path"],
            "Policies/physics-research.md", "Policies/physics-publication.md",
            ".agents/skills/communication/SKILL.md", ".agents/skills/collaborate/SKILL.md",
        ],
        "bootstrap": "Read-only until the exact native receipt and role/input reads are committed. Then run actual current admission and the two initial collaboration checkpoints, and wait for the explicit qualification release.",
        "operation": "Use the installed prepare_profile, PDFSession and prepare_runtime operations under the current lease. The exact profile-root grant permits only the unique names specified in the packet. Prior files, external runtime, code, proof work and existing limits remain protected.",
    }))
    roster_ref = keep(f"{aid}-runtime-r{revision}.json", encoded({
        "observed_roster": roster, "native_capacity_available": 4 - len(active), "native_depth": 2,
        "inheritance": "Full-history fork without overrides from the current generation 6 manager.",
        "actual_manager_settings": ref(MANAGER.parent / "bootstrap-g6/actual-manager-settings.json"),
    }))
    fit = {
        "objective": baseline["objective"], "reads": read_paths, "writes": baseline["writes"],
        "capabilities": ["Native PDF profile and resource-bound qualification", "Exact provenance and all-page inspection"],
        "deliverable": baseline["deliverable"], "tools": ["exec_command", "view_image"], "skills": ["communication", "collaborate"],
        "authority": baseline["authority"], "risk": "Stale runtime, accidental prior file change, or improper self-consumer credit.",
        "stop": baseline["stop"], "rationale": "The delivery engineer owns this exact qualification. Foundations retains its separate consumer and scientific owners.",
    }
    result = event(
        revision, "assignment.reserve",
        {"assignment_id": aid, "subtask_id": sid, "slot": "WORKER", "role": role, "fit": fit,
         "runtime": {"tools": TOOLS, "depth": 2, "available_slots": 4 - len(active), "evidence": [roster_ref]},
         "settings": o["settings"], "context": [baseline_ref, *baseline["inputs"], contract]},
        "Reserved the distinct current PDF qualification owner.",
        f"Fresh role catalog, observed native capacity and exact bounded contract SHA-256 {contract['sha256']}.",
        "Launch the single reserved native delivery engineer, record actual receipt and current reads, then run admission.",
    )
    assert result["orchestration"]["assignments"][aid]["state"] == "reserved"
    print(json.dumps({"contract": contract, "native_id": native_path, "baseline": baseline_ref, "role": role}))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("operation", choices=["policy", "define", "reserve"])
    parser.add_argument("--revision", required=True, type=int)
    args = parser.parse_args()
    prepare(args.operation, args.revision, json.load(sys.stdin) if args.operation == "reserve" else None)
