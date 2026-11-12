"""Invoke the installed Task owner for the exact generation 6 execution."""

import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys


MANAGER = Path(__file__).resolve().parent
ROOT = MANAGER.parents[3]
TASK_ID = "TASK-20261010-66C3AADA"
TASK_DIR = ROOT / "Tasks/Task-full-lean-4-and-typst-migration-2026-10-10--66C3AADA"
TASK = TASK_DIR / "task.json"
OWNER = ROOT / ".agents/skills/agent-task/scripts/task_state.py"
ACTOR, ASSIGNMENT = "/root/migration_manager_g6", "MANAGER-G6"
sys.path.insert(0, str(OWNER.parent))
import task_state


def ref(path):
    path = ROOT / path
    return {"path": path.relative_to(ROOT).as_posix(), "sha256": hashlib.sha256(path.read_bytes()).hexdigest()}


def read(reference):
    assert ref(reference["path"]) == reference, reference
    return (ROOT / reference["path"]).read_bytes()


def keep(name, data):
    path = MANAGER / name
    with path.open("xb") as handle:
        handle.write(data)
    return ref(path)


def encoded(value):
    return (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode("utf-8")


def state():
    task, raw = task_state.read_task_json(TASK_DIR)
    issues = task_state.validate_state_shape(task, TASK_DIR, raw)
    assert not issues, issues
    o = task["orchestration"]
    assert (o["generation"], o["manager_id"], o["writer"]) == (6, ASSIGNMENT, ACTOR)
    return task


def artifact(task, artifact_id):
    record = task["orchestration"]["artifacts"][artifact_id]
    reference = ref(TASK_DIR / record["path"])
    assert reference["sha256"] == record["sha256"]
    return reference


def event(revision, kind, data, summary, verification, next_step, relevant=(), attempt=1):
    task = state()
    assert task["revision"] == revision, (task["revision"], revision)
    payload = {
        "event": {
            "event_id": f"G6-{revision + 1}", "actor": ACTOR,
            "execution_id": task["orchestration"]["execution_id"], "generation": 6,
            "kind": kind, "data": data,
        },
        "response": {
            "work_completed": [summary], "verification_evidence": [verification],
            "user_response_summary": summary, "current_summary": summary, "next_step": next_step,
            "blockers": [], "open_questions": [], "relevant_files": list(relevant),
        },
    }
    label = f"r{revision}-{kind}-attempt{attempt}"
    request = encoded(payload)
    keep(label + ".request.json", request)
    command = [
        str(ROOT / ".venv/bin/python"), "-B", str(OWNER), "--project-root", str(ROOT),
        "--format", "json", "orchestrate", TASK_ID, "--expected-revision", str(revision),
        "--payload-file", "-",
    ]
    result = subprocess.run(command, input=request, capture_output=True, cwd=ROOT)
    keep(label + ".stdout.json", result.stdout)
    keep(label + ".stderr", result.stderr)
    after = state()
    if result.returncode:
        print(json.dumps({"failed": kind, "returncode": result.returncode, "observed_revision": after["revision"]}), flush=True)
        print(result.stdout.decode()[-5000:])
        print(result.stderr.decode()[-3000:])
        raise SystemExit(result.returncode)
    record = after["orchestration"]["events"][-1]
    assert after["revision"] == revision + 1 and all(record[k] == v for k, v in payload["event"].items())
    print(json.dumps({"event": kind, "revision": after["revision"], "task": ref(TASK)}), flush=True)
    return after


def publish_inputs(operation, revision):
    path = MANAGER / "foundations-prepared.json"
    value = json.loads(path.read_bytes())
    assert value["status"] == "prepared"
    if operation in {"policy", "memory"}:
        source = value[operation + "_source"]
        read(source)
        item_id = {"policy": "G6-POLICY-FOUNDATIONS", "memory": "G6-FOUNDATIONS-MEMORY"}[operation]
        after = event(
            revision, "artifact.register",
            {"artifact_id": item_id, "assignment_id": ASSIGNMENT, "source_path": source["path"]},
            f"The generation 6 Foundations {operation} is registered.",
            f"The exact reviewed source has SHA-256 {source['sha256']}.",
            "Bind the remaining current Foundations inputs and admit the two independent solver slots.",
        )
        assert artifact(after, item_id)["sha256"] == source["sha256"]
        return
    task = state()
    old = task["orchestration"]["subtasks"]["FOUNDATIONS"]
    assert (old["digest"], old["round"]) == (value["previous_baseline"]["sha256"], 4)
    baseline = value["baseline_template"]
    baseline["inputs"][0] = artifact(task, "G6-POLICY-FOUNDATIONS")
    baseline["inputs"][2] = artifact(task, "G6-FOUNDATIONS-MEMORY")
    for source in baseline["inputs"]:
        read(source)
    assert old["baseline"]["slots"] == baseline["slots"]
    reason = (
        "The approved generation change revoked the six earlier assignments. This revision binds the current "
        "generation 6 policy, common inputs and frozen memory for new distinct owners. All 63 selected claims, "
        "41 home-owner claims, 21 open owner obligations, original criteria, dependencies and six logical functions remain."
    )
    after = event(
        revision, "subtask.revise", {"subtask_id": "FOUNDATIONS", "baseline": baseline, "reason": reason},
        "The Foundations definition preserves its original science and binds the generation 6 team.",
        f"The exact inspection of 210 prior inputs and nine prerequisite results is retained in the preparation record SHA-256 {ref(path)['sha256']}.",
        "Reserve both independent solver slots through the current role, settings, capacity and exact packet gates.",
        [{"path": value["common_packet"]["path"], "note": "Identical common scientific input for both solvers."}],
    )
    s = after["orchestration"]["subtasks"]["FOUNDATIONS"]
    assert s["round"] == 5 and s["baseline"] == baseline
    assert artifact(after, "baseline_" + s["digest"])["sha256"] == s["digest"]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("operation", choices=["policy", "memory", "baseline"])
    parser.add_argument("--revision", required=True, type=int)
    args = parser.parse_args()
    publish_inputs(args.operation, args.revision)
