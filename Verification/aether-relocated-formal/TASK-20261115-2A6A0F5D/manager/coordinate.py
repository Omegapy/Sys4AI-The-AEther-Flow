import hashlib
import json
from pathlib import Path
import subprocess
import sys

TASK = "TASK-20261115-2A6A0F5D"
EXEC = "EXEC-20261115-RELOCATED-FORMAL"
MANAGER = "relocated-formal-manager"
ACTOR = "/root/relocated_formal_manager"
WORKER = "relocated-formal-worker"
NATIVE_WORKER = "/root/relocated_formal_manager/repair_formal_paths"
SUBTASK = "RELOCATED-FORMAL"
POLICY = "relocated-formal-collaboration"
TASK_PATH = Path("Tasks/Task-verify-retained-formal-records-from-relocated-clones-2026-11-15--2A6A0F5D/task.json")
AREA = Path("Verification/aether-relocated-formal") / TASK
HERE = AREA / "manager"
WORK = AREA / "work" / WORKER
BOOT = AREA / "bootstrap"
PYTHON = Path(".venv/bin/python")
TASK_HELPER = Path(".agents/skills/agent-task/scripts/task_state.py")
BASELINE = "95ac42b1ab9a0379d3f4a2d7e4a139e09a0e0450"
ROSTER = HERE / "worker-capacity.json"
CATALOG = HERE / "worker-role-catalog.json"
HEALTH = HERE / "collaboration-health.json"
ROLE = "physics-delivery-engineer"
CODE = [
    "tools/physics/formal_check.py",
    "tools/physics/retained_formal_context.py",
    "tests/physics/test_relocated_formal.py",
    "docs/physics-research-records.md",
]


def read(path):
    return json.loads(Path(path).read_bytes())


def store(path, data):
    Path(path).write_text(json.dumps(data, indent=2, sort_keys=True) + "\n")


def ref(path):
    path = Path(path)
    return {"path": str(path), "sha256": hashlib.sha256(path.read_bytes()).hexdigest()}


def task():
    return read(TASK_PATH)


def response(summary, next_step, files, evidence):
    return {"work_completed": [summary], "verification_evidence": list(evidence),
            "user_response_summary": summary, "current_summary": summary,
            "next_step": next_step, "blockers": [], "open_questions": [],
            "relevant_files": [{"path": str(path), "note": "Verified evidence or bound source"}
                               for path in files]}


def submit(command, packet):
    current = task()
    assert current["orchestration"]["writer"] == ACTOR
    cmd = [str(PYTHON), "-B", str(TASK_HELPER), "--project-root", ".", command, TASK,
           "--expected-revision", str(current["revision"]), "--payload-file", "-"]
    run = subprocess.run(cmd, input=json.dumps(packet), text=True, capture_output=True, timeout=85)
    try:
        report = json.loads(run.stdout)
    except json.JSONDecodeError:
        raise RuntimeError(run.stderr or run.stdout) from None
    if run.returncode or report.get("errors") or report.get("recovery_required"):
        raise RuntimeError(json.dumps({k: report.get(k) for k in (
            "errors", "status", "warnings", "recovery_required", "revision_after"
        )}, indent=2))
    after = task()
    assert after["revision"] == report["revision_after"] > current["revision"]
    print(command, after["revision"], after["orchestration"]["stage"], flush=True)
    return report


def commit(kind, event_id, data, summary, next_step, files, evidence=None):
    event = {"event_id": event_id, "actor": ACTOR, "execution_id": EXEC,
             "generation": 1, "kind": kind, "data": data}
    return submit("orchestrate", {"event": event, "response": response(
        summary, next_step, files, evidence or [summary])})


def artifact(artifact_id):
    item = task()["orchestration"]["artifacts"][artifact_id]
    exact = ref(TASK_PATH.parent / item["path"])
    assert exact["sha256"] == item["sha256"]
    return exact


def board(command, *arguments, payload=None):
    policy = artifact(POLICY)
    argv = [str(PYTHON), "-B", ".agents/skills/collaborate/scripts/collaborate.py",
            "--project-root", str(Path.cwd()), "--task-path", str(TASK_PATH),
            "--assignment", MANAGER, "--actor", ACTOR, "--execution", EXEC,
            "--generation", "1", "--policy-path", policy["path"], "--policy-sha256",
            policy["sha256"], command, *arguments]
    if payload is not None:
        path = HERE / f"board-{command}-{payload.get('operation_id', 'current')}.json"
        store(path, payload)
        argv.extend(["--payload-file", str(path)])
    run = subprocess.run(argv, capture_output=True, text=True, timeout=60, check=True)
    return json.loads(run.stdout)


def prepare():
    state = task()
    orchestration = state["orchestration"]
    manager = orchestration["assignments"][MANAGER]
    assert orchestration["writer"] == ACTOR and orchestration["stage"] == "active"
    assert read(HEALTH)["ready"] and read(ROSTER)["available_slots_used_for_reservation"] >= 1
    chosen = next(row for row in read(CATALOG)["valid_roles"] if row["name"] == ROLE)
    role = {"name": ROLE, "agents_path": chosen["agents_file"], "role_path": chosen["role_file"],
            "agents_sha256": chosen["agents_sha256"], "role_sha256": chosen["role_sha256"],
            "catalog": ref(CATALOG)}
    assert role["agents_sha256"] == ref(role["agents_path"])["sha256"]
    assert role["role_sha256"] == ref(role["role_path"])["sha256"]
    if POLICY not in orchestration["artifacts"]:
        path = HERE / "collaboration-policy.json"
        store(path, {
            "version": 1, "project": str(Path.cwd()), "task": TASK, "execution": EXEC,
            "generation": 1, "manager": MANAGER,
            "participants": {
                MANAGER: {"namespace": str(HERE / "collaboration"), "subtask_id": None},
                WORKER: {"namespace": str(WORK / "collaboration"), "subtask_id": SUBTASK},
            },
            "subtasks": {SUBTASK: {
                "phase": "integration", "audience": [MANAGER, WORKER],
                "independent_first_pass": False, "reviewer_first_pass": False,
                "exchange_stop": "Stop when the exact historical context and rejection controls are evidenced and material findings are disposed.",
            }},
            "bounds": {"record_bytes": 65536, "output_bytes": 32768, "page_items": 20},
            "topology": "common-store-cooperative",
        })
        commit("artifact.register", "relocated-collaboration", {
            "artifact_id": POLICY, "assignment_id": MANAGER, "source_path": str(path),
        }, "Registered the bounded historical-reader collaboration policy.",
            "Define the repair baseline and selection boundary.", [path])
    policy = artifact(POLICY)
    inputs = [policy, *manager["context"]]
    assert all(item == ref(item["path"]) for item in inputs)
    reads = list(map(str, [WORK, HERE, BOOT, "Tasks", "Verification", "tools/physics", "tests/physics",
                           "control_records/physics", "docs", "Policies", "Roles", "Research",
                           "aether-flow-ontology", ".agents/skills", ".sys4ai/physics/runtime",
                           "AGENTS.md", "SOUL.md", "ROLE.md", "SPECS.md", ".gitattributes",
                           "MEMORY/MEM-20261115-6BB3C85A.md"]))
    writes = [str(WORK), *CODE]
    protected = list(map(str, ["Tasks", "Roles", "Research", "aether-flow-ontology", "MEMORY",
                                BOOT, ".gitattributes", "control_records/physics", ".sys4ai/physics/runtime",
                               "Verification/aether-lean-typst-migration", "Verification/aether-retained-verification",
                               "Verification/aether-physics-cleanup", "tools/physics/run_confined.py",
                               "tools/physics/source_records.py", "tools/physics/native_pdf.py",
                               "tools/physics/native_delivery.py", "tools/physics/retained_evidence.py"]))
    baseline = {
        "objective": "Repair selected historical Lean reads so the archived observations can be verified from a relocated checkout.",
        "requirements": [
            "Keep all original archive, LFS, runner and live qualification bytes exact.",
            "Preserve exact argument, sandbox, environment, qualification, source and ownership checks in historical and current reads.",
            "Use only the ten exact inventory records. Test the accepted relocation and negative controls.",
        ],
        "inputs": inputs, "dependencies": [], "criteria": state["definition_of_done"],
        "category": "generic",
        "rationale": "One known verifier root mismatch affects the common read entry points. The historical files, owner, pinned runtime and target behavior are already fixed. The patch and its focused checks form one coherent implementation.",
        "reads": reads, "writes": writes, "protected": protected,
        "authority": "Implement only the selected historical read-side repair, focused regressions and brief reader notes. Manager owns Git, clone provisioning, final acceptance and canonical state.",
        "implementation_required": True,
        "deliverable": "A surgical reader patch and exact handoff with real relocated evidence, targeted regressions and residual limitations.",
        "stop": "Stop at the scoped implementation and tested handoff, or a direct evidenced blocker. Preserve canonical and archive bytes.",
        "slots": [{"slot": "formal-reader", "function": "worker",
                   "perspective": "Exact archived proof verification and native read-side provenance", "solver_slot": None}],
    }
    if SUBTASK not in task()["orchestration"]["subtasks"]:
        commit("subtask.define", "relocated-reader-defined", {"subtask_id": SUBTASK, "baseline": baseline},
               "Defined one generic worker for the read-side repair and focused tests.",
               "Reserve a current role with exclusive access to the scoped reader files.", [policy["path"], BOOT / "clone-baseline.json"])
    orchestration = task()["orchestration"]
    subtask = orchestration["subtasks"][SUBTASK]
    baseline_ref = ref(TASK_PATH.parent / "artifacts/orchestration" / f"baseline_{subtask['digest']}.json")
    fit = {key: baseline[key] for key in ("objective", "reads", "writes", "deliverable", "authority", "stop", "rationale")}
    fit.update(capabilities=["Archive and current native provenance", "Focused formal-reader implementation",
                             "Exact-version context and negative regression verification"],
               tools=["exec_command", "send_message"], skills=["collaborate", "communication"],
               risk="Read-only scope and strict context equality must hold after checkout relocation.")
    if WORKER not in orchestration["assignments"]:
        runtime = {"tools": manager["runtime"]["tools"], "depth": 2, "available_slots": 1,
                   "evidence": [ref(ROSTER), ref(HEALTH)]}
        commit("assignment.reserve", "relocated-worker-reserved", {
            "assignment_id": WORKER, "subtask_id": SUBTASK, "slot": "formal-reader", "role": role,
            "fit": fit, "runtime": runtime, "settings": manager["settings"], "context": [baseline_ref, *inputs],
        }, "Reserved the physics delivery engineer for the historical reader repair.",
            "Bind the actual native launch and both role reads.", [baseline_ref["path"], CATALOG, ROSTER])
    print(json.dumps({"worker": WORKER, "task_path": str(TASK_PATH), "policy": policy,
                      "baseline": baseline_ref, "role": role, "working_area": str(WORK)}), flush=True)


if __name__ == "__main__":
    command, = sys.argv[1:]
    if command == "prepare":
        prepare()
    else:
        raise ValueError(command)
