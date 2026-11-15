import hashlib
import json
from pathlib import Path
import subprocess


TASK = "TASK-20261115-6BB3C85A"
EXECUTION = "EXEC-20261115-RETAINED-VERIFY"
MANAGER = "retained-verification-manager"
ACTOR = "/root/retained_verification_manager"
WORKER = "retained-verification-worker"
SUBTASK = "RETAINED-VERIFICATION"
POLICY = "retained-verification-policy"
TASK_PATH = next(Path("Tasks").glob("*--6BB3C85A/task.json"))
MANAGER_DIR = Path("Verification/aether-retained-verification") / TASK / "manager"
WORK_DIR = MANAGER_DIR.parent / "work" / WORKER
BOOTSTRAP = MANAGER_DIR.parent / "bootstrap"
EARLIER = Path("Verification/aether-physics-cleanup/TASK-20261114-8242A6AF")
MIGRATION = Path("Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA")
TASK_HELPER = ".agents/skills/agent-task/scripts/task_state.py"


def read(path):
    return json.loads(Path(path).read_bytes())


def store(path, data):
    Path(path).write_text(json.dumps(data, indent=2) + "\n")


def ref(path):
    path = Path(path)
    return {"path": str(path), "sha256": hashlib.sha256(path.read_bytes()).hexdigest()}


def task():
    return read(TASK_PATH)


def submit(command, packet):
    current = task()
    assert current["orchestration"]["writer"] == ACTOR
    result = subprocess.run(
        [".venv/bin/python", "-B", TASK_HELPER, "--project-root", ".", command, TASK,
         "--expected-revision", str(current["revision"]), "--payload-file", "-"],
        input=json.dumps(packet), text=True, capture_output=True, timeout=60,
    )
    report = json.loads(result.stdout)
    if result.returncode or report.get("errors"):
        raise RuntimeError(json.dumps({"errors": report.get("errors"), "status": report.get("status"),
                                       "stderr": result.stderr}, indent=2))
    current = task()
    print(command, current["revision"], current["orchestration"]["stage"], flush=True)


def response(summary, next_step, files, evidence, *, blockers=(), open_questions=()):
    return {"work_completed": [summary], "verification_evidence": list(evidence),
            "user_response_summary": summary, "current_summary": summary,
            "next_step": next_step, "blockers": list(blockers), "open_questions": list(open_questions),
            "relevant_files": [{"path": str(path), "note": "Verified evidence or bound source"}
                               for path in files]}


def commit(kind, event_id, data, summary, next_step, files, evidence=None):
    event = {"event_id": event_id, "actor": ACTOR, "execution_id": EXECUTION,
             "generation": 1, "kind": kind, "data": data}
    submit("orchestrate", {"event": event,
                           "response": response(summary, next_step, files, evidence or [summary])})


def policy_ref():
    item = task()["orchestration"]["artifacts"][POLICY]
    path = TASK_PATH.parent / item["path"]
    actual = ref(path)
    assert actual["sha256"] == item["sha256"]
    return actual


def board(command, *arguments, payload=None):
    policy = policy_ref()
    argv = [".venv/bin/python", "-B", ".agents/skills/collaborate/scripts/collaborate.py",
            "--project-root", str(Path.cwd()), "--task-path", str(TASK_PATH),
            "--assignment", MANAGER, "--actor", ACTOR, "--execution", EXECUTION,
            "--generation", "1", "--policy-path", policy["path"], "--policy-sha256",
            policy["sha256"], command, *arguments]
    if payload:
        path = MANAGER_DIR / f"board-{command}-input.json"
        store(path, payload)
        argv.extend(["--payload-file", str(path)])
    result = subprocess.run(argv, capture_output=True, timeout=40, check=True)
    return json.loads(result.stdout)


def prepare():
    current = task()
    orchestration = current["orchestration"]
    manager = orchestration["assignments"][MANAGER]
    assert orchestration["stage"] == "active" and orchestration["writer"] == ACTOR
    catalog = MANAGER_DIR / "worker-role-catalog.json"
    health = MANAGER_DIR / "collaboration-health.json"
    roster = MANAGER_DIR / "worker-launch-capacity.json"
    assert read(health)["ready"] is True
    assert read(roster)["available_slots_used_for_reservation"] >= 1
    chosen = next(item for item in read(catalog)["valid_roles"] if item["name"] == "physics-delivery-engineer")
    role = {"name": chosen["name"], "agents_path": chosen["agents_file"], "role_path": chosen["role_file"],
            "agents_sha256": chosen["agents_sha256"], "role_sha256": chosen["role_sha256"],
            "catalog": ref(catalog)}
    assert role["agents_sha256"] == ref(role["agents_path"])["sha256"]
    assert role["role_sha256"] == ref(role["role_path"])["sha256"]
    if POLICY not in orchestration["artifacts"]:
        policy_source = MANAGER_DIR / "collaboration-policy.json"
        store(policy_source, {
            "version": 1, "project": str(Path.cwd()), "task": TASK, "execution": EXECUTION,
            "generation": 1, "manager": MANAGER,
            "participants": {
                MANAGER: {"namespace": str(MANAGER_DIR / "collaboration"), "subtask_id": None},
                WORKER: {"namespace": str(WORK_DIR / "collaboration"), "subtask_id": SUBTASK},
            },
            "subtasks": {SUBTASK: {"phase": "integration", "audience": [MANAGER, WORKER],
                                   "independent_first_pass": False, "reviewer_first_pass": False,
                                   "exchange_stop": "Stop discussion after the exact selected record paths reopen, production separation passes, and the manager disposes any current version-bound objections."}},
            "bounds": {"record_bytes": 65536, "output_bytes": 32768, "page_items": 20},
            "topology": "common-store-cooperative",
        })
        commit("artifact.register", "retained-board-policy", {"artifact_id": POLICY, "assignment_id": MANAGER,
               "source_path": str(policy_source)}, "Registered the selected Task collaboration policy.",
               "Define the integrated read-side verification baseline.", [policy_source])
    policy = policy_ref()
    earlier = read(EARLIER / "manager/successor-readback.json")
    inputs = [policy, *manager["context"], earlier["formal_provenance"]["inventory"],
              *(earlier["archived_family"][key] for key in ("family", "manifest", "accepted_record",
                                                            "candidate", "page_review", "recorded_runtime")),
              ref("MEMORY/MEM-20261114-9A4EF2C7.md")]
    for item in inputs:
        assert item == ref(item["path"])
    reads = list(map(str, [WORK_DIR, MANAGER_DIR, BOOTSTRAP, "Tasks", EARLIER, MIGRATION,
                           "tools/physics", "tests/physics", "control_records/physics",
                           "docs", "Policies", "Roles", "Research", "aether-flow-ontology",
                           ".agents/skills", "AGENTS.md", "SOUL.md", "ROLE.md", "SPECS.md",
                           "MEMORY/MEM-20261114-9A4EF2C7.md"]))
    writes = [str(WORK_DIR), "tools/physics/formal_check.py", "tools/physics/native_delivery.py",
              "tools/physics/validate_delivery.py", "tools/physics/historical_records.py",
              "tools/physics/retained_evidence.py", "tests/physics/test_retained_verification.py",
              "tests/physics/test_changed_delivery_adapter.py", "tests/physics/test_formal_reader_reuse.py",
              "docs/physics-research-records.md"]
    protected = list(map(str, ["Tasks", "Roles", "aether-flow-ontology", "Research", "MEMORY", BOOTSTRAP,
                                EARLIER, MIGRATION, "control_records/physics", "tools/physics/run_confined.py",
                                "tools/physics/native_pdf.py", "tools/physics/source_records.py",
                                "tools/physics/build.py", "tools/physics/records_v2.py", "Policies"]))
    baseline = {
        "objective": manager["fit"]["objective"],
        "requirements": [
            "R1. Reopen all ten selected proof receipts and 29 export references through installed formal readers, retaining canonical owner, replay, proof, declaration and exact original runner attribution.",
            "R2. Reopen the exact accepted v2 family delivery through the installed public delivery reader, checking its original native/PDF runner and adapter, nine PDF outputs and 118 preview or review references. Continue to support the selected historical companion.",
            "R3. Restrict archived resolution to exact selected paths, digests and read-side record context. Preserve fail-closed checks, current production authorization and strict native qualification. Do not import or run archived code.",
            "R4. Preserve current and historical byte pins. Test selected positive records, missing, modified and unselected versions, and reopen the current 60-second native, PDF and Lean import qualifications.",
        ],
        "inputs": inputs, "dependencies": [], "criteria": current["definition_of_done"],
        "category": "generic",
        "rationale": "The two reader call sites share an established exact provenance pattern. The original runner and adapter, authorized formal inventory, accepted family edition, preserved outputs, and current qualifying runtime are already fixed. A single worker can apply their existing read-only admission rules without selecting among scientific, release, or production proposals.",
        "reads": reads, "writes": writes, "protected": protected, "authority": manager["fit"]["authority"],
        "implementation_required": True,
        "deliverable": "The smallest integrated reader patch, provenance and failure regressions, relevant reader directions, and exact reproducible handoff in the worker scope.",
        "stop": "Stop after all retained and current checks pass or an evidenced blocker. Return changed paths, exact hashes and the original provenance/failure outcomes. Preserve originals and avoid external actions.",
        "slots": [{"slot": "reader-worker", "function": "worker",
                   "perspective": "Scientific-record provenance and read-side runtime verification",
                   "solver_slot": None}],
    }
    if SUBTASK not in task()["orchestration"]["subtasks"]:
        commit("subtask.define", "retained-readers-defined", {"subtask_id": SUBTASK, "baseline": baseline},
               "Bound one generic worker to the selected historical reader implementation and tests.",
               "Reserve the current physics delivery engineer with exclusive scoped writes.",
               [policy["path"], BOOTSTRAP / "live-reproduction.json"],
               ["Original and current runtime, proof and publication evidence references reopened exactly."])
    current = task()
    subtask = current["orchestration"]["subtasks"][SUBTASK]
    baseline_ref = ref(TASK_PATH.parent / "artifacts/orchestration" / f"baseline_{subtask['digest']}.json")
    fit = {key: baseline[key] for key in ("objective", "reads", "writes", "deliverable", "authority",
                                          "stop", "rationale")}
    fit.update(
        capabilities=["Read-side native delivery and scientific provenance", "Exact-version formal and PDF checks",
                      "Focused Python implementation and verification"],
        tools=["exec_command", "send_message"], skills=["collaborate", "communication"],
        risk="Historical reads must reject unselected or invalid original inputs and must never authorize a live build or release.",
    )
    if WORKER not in current["orchestration"]["assignments"]:
        runtime = {"tools": manager["runtime"]["tools"], "depth": 2, "available_slots": 1,
                   "evidence": [ref(roster), ref(health)]}
        commit("assignment.reserve", "retained-worker-reserved", {
            "assignment_id": WORKER, "subtask_id": SUBTASK, "slot": "reader-worker", "role": role,
            "fit": fit, "runtime": runtime, "settings": manager["settings"],
            "context": [baseline_ref, *inputs],
        }, "Reserved the physics delivery engineer for bounded reader changes.",
               "Bind the actual native launch and both role reads.",
               [baseline_ref["path"], catalog, roster])
    print(json.dumps({"worker": WORKER, "task_path": str(TASK_PATH), "policy": policy,
                      "baseline": baseline_ref, "roles": role, "work_path": str(WORK_DIR)}), flush=True)


if __name__ == "__main__":
    prepare()
