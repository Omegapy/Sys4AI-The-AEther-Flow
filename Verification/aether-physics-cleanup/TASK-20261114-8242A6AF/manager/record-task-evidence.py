import hashlib
import json
import subprocess
from pathlib import Path

TASK = "TASK-20261114-8242A6AF"
EXECUTION = "EXEC-20261114-PHYSICS-CLEANUP"
ACTOR = "/root/physics_cleanup_manager"
MANAGER = "physics-cleanup-manager"
WORKER = "physics-cleanup-worker"
SUBTASK = "NATIVE-CLEANUP"
TASK_PATH = next(Path("Tasks").glob("*--8242A6AF/task.json"))
MANAGER_DIR = Path("Verification/aether-physics-cleanup") / TASK / "manager"
BOOTSTRAP = MANAGER_DIR.parent / "bootstrap"
VERIFICATION = Path("Verification/aether-lean-typst-migration")
WORK_DIR = VERIFICATION / TASK / "work" / WORKER
PREDECESSOR = VERIFICATION / "TASK-20261010-66C3AADA"
TASK_HELPER = ".agents/skills/agent-task/scripts/task_state.py"


def store(path, data):
    Path(path).write_text(json.dumps(data, indent=2) + "\n")


def ref(path):
    path = Path(path)
    return {"path": str(path), "sha256": hashlib.sha256(path.read_bytes()).hexdigest()}


def task():
    return json.loads(TASK_PATH.read_bytes())


def submit(command, packet):
    current = task()
    result = subprocess.run(
        [".venv/bin/python", "-B", TASK_HELPER, "--project-root", ".", command,
         TASK, "--expected-revision", str(current["revision"]), "--payload-file", "-"],
        input=json.dumps(packet), text=True, capture_output=True, timeout=90,
    )
    report = json.loads(result.stdout)
    if result.returncode or report.get("errors"):
        print(json.dumps({"errors": report.get("errors"), "status": report.get("status"),
                          "stderr": result.stderr}, indent=2), flush=True)
        raise SystemExit(result.returncode or 1)
    current = task()
    print(command, current["revision"], current["orchestration"]["stage"], flush=True)


def response(summary, next_step, files, evidence, blockers=(), open_questions=()):
    return {"work_completed": [summary], "verification_evidence": list(evidence),
            "user_response_summary": summary, "current_summary": summary,
            "next_step": next_step, "blockers": list(blockers),
            "open_questions": list(open_questions),
            "relevant_files": [{"path": str(p), "note": "Bound Task source or verified evidence"}
                               for p in files]}


def commit(kind, event_id, data, summary, next_step, files, evidence=None):
    event = {"event_id": event_id, "actor": ACTOR, "execution_id": EXECUTION,
             "generation": 1, "kind": kind, "data": data}
    packet = {"event": event,
              "response": response(summary, next_step, files, evidence or [summary])}
    submit("orchestrate", packet)


def reserve_worker():
    policy_source = MANAGER_DIR / "collaboration-policy.json"
    if "cleanup-policy-v1" not in task()["orchestration"]["artifacts"]:
        commit("artifact.register", "cleanup-collaboration-policy",
               {"artifact_id": "cleanup-policy-v1", "assignment_id": MANAGER,
                "source_path": str(policy_source)},
               "Registered the scoped native runner collaboration policy.",
               "Define the authorized single-worker patch and qualification baseline.", [policy_source],
               [f"Read current policy with SHA-256 {ref(policy_source)['sha256']}."])
    current = task()
    policy = ref(TASK_PATH.parent / current["orchestration"]["artifacts"]["cleanup-policy-v1"]["path"])
    manager = current["orchestration"]["assignments"][MANAGER]
    inputs = [policy, *manager["context"],
              ref("control_records/physics/native-profiles/final-native-only-g6-v1.json"),
              ref("control_records/physics/native-delivery-profiles/pdf-final-native-only-g6-v1.json"),
              ref(PREDECESSOR / "MANAGER-G6/retired-tex-source-qualification/qualify_native_only_v2.py")]
    reads = list(map(str, [WORK_DIR, MANAGER_DIR, BOOTSTRAP, TASK_PATH.parent, "tools/physics",
                           "tests/physics", "control_records/physics", "docs", "Policies", "Roles",
                           ".agents/skills", "SOUL.md", "SPECS.md", "AGENTS.md", "ROLE.md",
                           "aether-flow-ontology/lean", "aether-flow-ontology/publication", PREDECESSOR]))
    writes = list(map(str, [WORK_DIR, "tools/physics/run_confined.py", "tools/physics/native_pdf.py",
                            "control_records/physics/native-profiles",
                            "control_records/physics/native-delivery-profiles", "docs/sys4ai-runtime.md"]))
    protected = list(map(str, [TASK_PATH.parent, "Roles", "aether-flow-ontology", "MEMORY", BOOTSTRAP,
                              PREDECESSOR, "control_records/physics/runtime-selection-four-module-r7.json"]))
    baseline = {
        "objective": "Apply the exact approved 60-second cleanup patch and requalify the current local Lean, Lake, Typst and PDF runner routes.",
        "requirements": [
            "R1. Apply the exact two-file patch with one shared absolute cleanup deadline and verify the simulated deadline fixtures.",
            "R2. Run all owner-required actual Lean, Lake and Typst tool cases against exact current pins and reopen qualification.",
            "R3. Run all owner-required actual PDF cases, verify cancellation and timeout cleanup, and reopen qualification.",
            "R4. Reopen the integrated successor, update the current runtime pointer, retain attributable predecessor records, and restore exact preimages on unrecoverable qualification failure.",
        ],
        "inputs": inputs, "dependencies": [], "criteria": current["definition_of_done"],
        "category": "generic",
        "rationale": "The approved exact patch and established actual owner qualification procedures are determined.",
        "reads": reads, "writes": writes, "protected": protected, "authority": manager["fit"]["authority"],
        "implementation_required": True,
        "deliverable": "Exact handoff with source and profile digests, real owner qualification receipts, integrated successor readback, historical disposition and scoped fixture checks.",
        "stop": "Stop after verified delivery or an evidenced blocker and safe rollback.",
        "slots": [{"slot": "native-worker", "function": "worker",
                   "perspective": "Native build runner and runtime qualification", "solver_slot": None}],
    }
    if SUBTASK not in current["orchestration"]["subtasks"]:
        commit("subtask.define", "cleanup-subtask-defined", {"subtask_id": SUBTASK, "baseline": baseline},
               "Bound one generic implementation subtask to the approved patch and current owner qualification.",
               "Reserve the physics delivery engineer with exclusive scoped writes.",
               [policy["path"], BOOTSTRAP / "physics-cleanup-watchdog.patch"],
               ["Reviewed the user-authorized exact patch, selected toolchain and predecessor owner artifacts."])
    current = task()
    catalog = MANAGER_DIR / "worker-role-catalog.json"
    tool = subprocess.run(
        [".venv/bin/python", "-B", ".agents/skills/manage-subagent-roles/scripts/role_catalog.py",
         "--repo-root", ".", "list", "--format", "json"],
        capture_output=True, check=True, timeout=40,
    )
    json.loads(tool.stdout)
    catalog.write_bytes(tool.stdout)
    health_path = MANAGER_DIR / "collaboration-health.json"
    tool = subprocess.run(
        [".venv/bin/python", "-B", ".agents/skills/collaborate/scripts/collaborate.py",
         "--project-root", ".", "health"],
        capture_output=True, check=True, timeout=40,
    )
    if json.loads(tool.stdout).get("ready") is not True:
        raise SystemExit(tool.stdout.decode())
    health_path.write_bytes(tool.stdout)
    roster_path = MANAGER_DIR / "worker-launch-capacity.json"
    store(roster_path, {"tool": "collaboration.list_agents", "result": {"agents": [
        {"agent_name": "/root", "agent_status": "running"},
        {"agent_name": ACTOR, "agent_status": "running"},
    ]}, "maximum_concurrency": 4, "slots_available_at_observation": 2, "requested_child_depth": 2,
       "inherited_settings": current["orchestration"]["settings"],
       "handoff": "Worker inherits the full turn history. Model and reasoning effort are not overridden."})
    slot = current["orchestration"]["subtasks"][SUBTASK]
    baseline_ref = ref(TASK_PATH.parent / "artifacts/orchestration" / f"baseline_{slot['digest']}.json")
    agents = "Roles/physics-delivery-engineer/AGENTS.md"
    role = "Roles/physics-delivery-engineer/ROLE.md"
    selected_role = {"name": "physics-delivery-engineer", "agents_path": agents, "role_path": role,
                     "agents_sha256": ref(agents)["sha256"], "role_sha256": ref(role)["sha256"],
                     "catalog": ref(catalog)}
    fit = {k: baseline[k] for k in ("objective", "reads", "writes", "deliverable", "authority", "stop", "rationale")}
    fit.update(
        capabilities=["Native confined build execution", "Toolchain and runner qualification",
                      "Exact tool, source and delivery provenance", "Bounded synthetic fixture evidence"],
        tools=["exec_command", "list_agents", "send_message"],
        skills=["communication", "collaborate"],
        risk="Restore exact selected postimages on unrecoverable qualification failure and preserve unrelated changes.",
    )
    runtime = {"tools": manager["runtime"]["tools"], "depth": 2, "available_slots": 2,
               "evidence": [ref(roster_path), ref(health_path)]}
    commit("assignment.reserve", "cleanup-worker-reserved",
           {"assignment_id": WORKER, "subtask_id": SUBTASK, "slot": "native-worker", "role": selected_role,
            "fit": fit, "runtime": runtime, "settings": manager["settings"], "context": [baseline_ref, *inputs]},
           "Reserved the available native physics delivery engineer with current paired role evidence.",
           "Launch the reserved worker and bind the actual native receipt.",
           [baseline_ref["path"], catalog, roster_path],
           ["Current role catalog, healthy discussion owner and actual native roster were reviewed."])
    print(json.dumps({"worker": WORKER, "task_path": str(TASK_PATH), "policy": policy,
                      "baseline": baseline_ref, "roles": selected_role, "work_path": str(WORK_DIR)}), flush=True)


if __name__ == "__main__":
    reserve_worker()
