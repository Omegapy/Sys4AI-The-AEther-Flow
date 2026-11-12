"""Prepare the existing PDF qualification route for a distinct native owner."""

import json
from pathlib import Path

from task_operations import ASSIGNMENT, MANAGER, ROOT, TASK, TASK_DIR, artifact, encoded, keep, read, ref, state, task_state


SUBTASK = "PDF-RUNTIME-REFRESH"
WORKER = "G6-PDF-RUNTIME"
CONTROL = "control_records/physics/native-delivery-profiles"
PLAN = ROOT / "Implementation_Plans/Plan_aether-flow-full-lean-4-and-typst-migration_2026-10-10_626FC890/plan.json"


def rel(path):
    return path.relative_to(ROOT).as_posix()


def main():
    task = state()
    o = task["orchestration"]
    assert task["status"] == "open" and o["stage"] == "active"
    assert SUBTASK not in o["subtasks"] and WORKER not in o["assignments"]
    frozen_task = ref(TASK)
    plan_ref = ref(PLAN)
    plan = json.loads(read(plan_ref))
    original = next(t for t in plan["tasks"] if t["task_id"] == "TASK-011")
    assert original["status"] == "completed"
    assert next(t for t in plan["tasks"] if t["task_id"] == "TASK-015")["status"] == "in_progress"
    prior = o["subtasks"]["NATIVE-DELIVERY"]
    assert prior["round"] == 10 and prior["verified"][-1]["result_id"] == "G5-RESULT-NATIVE-DELIVERY-R10"
    work = MANAGER.parent / "work" / WORKER
    assert not work.exists()
    profiles = ROOT / CONTROL
    old_files = [ref(p) for p in sorted(profiles.rglob("*")) if p.is_file()]
    assert old_files and all(not (ROOT / r["path"]).is_symlink() for r in old_files)
    old_inventory = keep("pdf-refresh-preserved-profile-inventory.json", encoded({
        "root": CONTROL, "files": old_files, "purpose": "Preserve every prior profile, runtime and inventory shard.",
    }))
    reproduction = ref(MANAGER.parent / "bootstrap-g6/pdf-runtime-cache-reproduction-r1617.json")
    assert reproduction["sha256"] == "03aed6d1049a5747d861ec61f5e11c1935327b72dc9f46c0668a54014e97151b"
    inspection = ref(MANAGER / "foundations-admission-inspection-r1617.json")
    assert inspection["sha256"] == "ed2a220a508cea221397cf3bd7bdf23873e8a070e5c80b1ee2e4a583eaaa8acf"
    i = json.loads(read(inspection))
    cache = i["pdf"]["exact_added_cache"]
    assert cache["bytes"] == 2138 and cache["sha256"] == "7e66df92fc75891cb9a917742d26e6e1b2131a928fe7f7c0e1dc1148ac105799"
    old_worker = MANAGER.parent / "work/G5-NATIVE-DELIVERY/round9"
    old_engineering = json.loads((old_worker / "qualification-result.json").read_bytes())
    runtime = json.loads(read(old_engineering["runtime"]))
    assert runtime["native_profile"] == i["native"]["profile"]
    assert runtime["native_qualification"] == i["native"]["qualification"]
    profile = ref(profiles / "pdf-delivery-g6-r1617.json") if (profiles / "pdf-delivery-g6-r1617.json").exists() else None
    assert profile is None and not (profiles / "delivery-g6-r1617.json").exists()
    assert not (profiles / "pdf-delivery-g6-r1617-runtime").exists()
    owner_predecessor = task_state.capacity_policy(TASK_DIR)["successor"]["predecessor"]
    read(owner_predecessor)
    prior_result = artifact(task, "G5-NATIVE-DELIVERY-R10-RESULT")
    source_paths = [
        "tools/physics/native_pdf.py", "tools/physics/native_delivery.py", "tools/physics/run_confined.py",
        "tools/physics/source_records.py", "tools/physics/records_v2.py", "tools/physics/validate_delivery.py",
        "tools/physics/schema/native-delivery-v1.json", "control_records/physics/runtime-selection-four-module-r7.json",
        "control_records/collaboration-installation.json", ".agents/skills/collaborate/scripts/collaboration_task.py",
    ]
    selected = [
        prior_result, old_inventory, reproduction, inspection,
        *[v["pdf_diagnosis"] for v in i["solvers"].values()],
        ref(old_worker / "qualify.py"), ref(old_worker / "qualification-result.json"),
        old_engineering["pdf"], old_engineering["runtime"], old_engineering["profile"], old_engineering["qualification"],
        runtime["native_profile"], runtime["native_qualification"], *[ref(p) for p in source_paths],
    ]
    for item in selected:
        read(item)
    inputs = keep("pdf-refresh-inputs.json", encoded({
        "kind": "current_pdf_qualification_refresh",
        "foundations_unit": "TASK-015",
        "original_delivery_unit": "TASK-011",
        "plan_at_preparation": plan_ref,
        "previous_result": prior_result,
        "observed_only_inventory_addition": cache,
        "old_profiles_inventory": old_inventory,
        "native_profile": runtime["native_profile"],
        "native_qualification": runtime["native_qualification"],
        "old_pdf_profile": old_engineering["profile"],
        "old_pdf_qualification": old_engineering["qualification"],
        "engineering_pdf": old_engineering["pdf"],
        "current_profile_path": CONTROL + "/pdf-delivery-g6-r1617.json",
        "current_runtime_path": CONTROL + "/delivery-g6-r1617.json",
        "current_shards": CONTROL + "/pdf-delivery-g6-r1617-runtime",
        "owner_predecessor": owner_predecessor,
        "selected_inputs": selected,
        "duties": [
            "Use the installed native_pdf.prepare_profile with the actual current distinct owner. Compare both complete current roots against R9 and record the reproduced sole extra cache.",
            "Use the existing confined PDFSession qualification mode to actually observe boundary, timeout, cancellation and engineering-PDF inspection. Reopen every exact run and visually inspect every produced page.",
            "Record an immutable genuine qualification, reopen the installed pure validation route, and use native_delivery.prepare_runtime with the unchanged native profile and boundary qualification. Preserve all prior files and existing limits.",
            "Hold consumer-dependent release until the separate current Foundations consumers recheck the new profile and qualification under their own actual bindings.",
        ],
    }))
    policy = keep("pdf-refresh-policy.json", encoded({
        "version": 1, "project": str(ROOT), "task": task["task_id"], "execution": o["execution_id"],
        "generation": 6, "manager": ASSIGNMENT, "participants": {
            ASSIGNMENT: {"namespace": rel(MANAGER / "boards" / SUBTASK / "collaboration"), "subtask_id": None},
            WORKER: {"namespace": rel(work / "collaboration"), "subtask_id": SUBTASK},
        },
        "subtasks": {SUBTASK: {
            "phase": "integration", "audience": [ASSIGNMENT, WORKER],
            "independent_first_pass": False, "reviewer_first_pass": False,
            "exchange_stop": "Stop at an exact four-case qualification handoff or one identified runtime or owner blocker.",
        }},
        "bounds": {"record_bytes": 65536, "output_bytes": 32768, "page_items": 20},
        "topology": "common-store-cooperative",
    }))
    baseline = {
        "objective": "Refresh the exact project-local PDF qualification for the current runtime inventory used by Foundations.",
        "requirements": original["requirement_ids"],
        "inputs": [policy, inputs],
        "dependencies": ["RECORDS-ADMISSION", "NATIVE-TRUST", "PUBLICATION-INPUTS"],
        "criteria": [
            "The newly named current PDF profile binds the observed exact runtime, preserved old bytes and existing limits.",
            "The actual distinct delivery owner performs and preserves current confined boundary, timeout, cancellation and inspection with actual stopped process evidence and all engineering PDF pages visually checked.",
            "The combined runtime reopens through the existing exact owner reader with the prior native profile and boundary qualification and new PDF profile and qualification, keeping the separate production consumer gate.",
        ],
        "category": "generic",
        "rationale": "One accountable delivery engineer owns the bounded runtime refresh. The scientific team and distinct production consumers retain their existing separate roles.",
        "reads": list(dict.fromkeys([
            "SOUL.md", "AGENTS.md", "ROLE.md", "SPECS.md", "README.md", "Policies", "Roles", ".agents/skills",
            rel(TASK), rel(work), rel(MANAGER / "boards" / SUBTASK / "collaboration"),
            "tools/physics", "tools/runtime", ".venv", "project.json", "document-ownership.json",
            "control_records/physics", owner_predecessor["path"], *[r["path"] for r in selected],
        ])),
        "writes": [rel(work), CONTROL],
        "protected": [
            "Tasks", "Roles", "SOUL.md", "AGENTS.md", "ROLE.md", "SPECS.md", "Policies",
            ".agents/skills", "Research", "aether-flow-ontology", ".venv", "tools", "tests", ".sys4ai/physics",
            "control_records/physics/native-profiles", *[r["path"] for r in old_files],
        ],
        "authority": "Original Plan runtime delivery qualification through the current named owner. The exact grant required by the installed PDF producer is limited in use to unique new profile, shard and combined-runtime names.",
        "implementation_required": True,
        "deliverable": "A new exact PDF profile, four qualified observations, the combined runtime, old-byte preservation, terminal evidence and a bounded immutable handoff.",
        "stop": "Return current attributable engineering evidence and stopped processes, or the exact blocking gate. Production and scientific acceptance remain with their separately assigned owners.",
        "slots": [{"slot": "WORKER", "function": "worker", "perspective": "Existing confined native delivery and exact PDF runtime evidence.", "solver_slot": None}],
    }
    task_state.orch.baseline(baseline, ROOT)
    assert ref(TASK) == frozen_task and ref(PLAN) == plan_ref
    prepared = keep("pdf-refresh-prepared.json", encoded({
        "status": "prepared_awaiting_native_slot", "subtask": SUBTASK, "assignment": WORKER,
        "role": "physics-delivery-engineer", "baseline_template": baseline, "policy_source": policy,
        "inputs": inputs, "preserved_profile_count": len(old_files),
        "authority_boundary": "In-project refresh only. Current external runtime is observed read-only.",
    }))
    print(json.dumps(prepared))


if __name__ == "__main__":
    main()
