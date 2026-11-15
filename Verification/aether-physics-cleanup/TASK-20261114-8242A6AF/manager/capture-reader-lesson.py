from datetime import datetime, timedelta, timezone
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import json
import subprocess
import sys

sys.path.insert(0, str(Path(".agents/skills/memory/scripts").resolve()))
from memory_core import json_bytes, render_record, sha256
from memory_publish import transaction_payload

helper = spec_from_file_location("task_evidence", Path(__file__).with_name("record-task-evidence.py"))
owner = module_from_spec(helper)
helper.loader.exec_module(owner)

NOTE_ID = "MEM-20261114-9A4EF2C7"
NOTE = f"MEMORY/{NOTE_ID}.md"
OPERATION = "MEMOP-AETHER-NATIVE-RUNNER-READER-LINEAGE"
WORK = owner.MANAGER_DIR
ROSTER = WORK / "worker-completed-roster.json"
CHECKPOINT = WORK / "memory-checkpoint.json"
AUDIT = WORK / "successor-readback.json"
CLI = [".venv/bin/python", "-B", ".agents/skills/memory/scripts/memory.py",
       "--project-root", str(Path.cwd())]
BODY = """## Observation

The new shared native supervisor passed fresh Lean, Lake, Typst and PDF qualification. The earlier formal transition reopened on the original runner and rejected the changed supervisor while reopening the old qualification. The previously accepted v2 family reader rejected the changed implementation. Exact stored proof records, paper PDFs, previews and reviews retained their attribution.

## Lesson and applicability

When changing this shared runner, inspect the new boundary qualification and the existing formal and reviewed-delivery readers as separate gates. The new native and PDF profiles cannot satisfy an exact historical reader's predecessor digest. Preserve the old source and provenance, then record which live gates can reopen an earlier edition under the new source.

## Disposition

Use this lesson as planning context for future runner maintenance. Reopen one exact predecessor formal transition and the selected reviewed delivery after validating the new runtime. If historical evidence is intact and a current gate rejects, record that status with its exact code and evidence.
"""


def make_receipt():
    retained = WORK / "retained-lesson-evidence"
    retained.mkdir(exist_ok=True)
    artifacts = []
    for filename in ("predecessor-readback.json", "installed-runner-predecessor-readback.json", "successor-readback.json"):
        source = WORK / filename
        archive = retained / filename
        archive.write_bytes(source.read_bytes())
        artifacts.append({**owner.ref(source), "retained_path": str(archive)})
    data = {
        "schema_version": 1, "claim_level": "observed_failure", "outcome": "failed",
        "observed_at": datetime.fromtimestamp(AUDIT.stat().st_mtime, timezone.utc).isoformat(),
        "command": ".venv/bin/python -B " + str(WORK / "verify-successor.py") + " " +
                   str(owner.WORK_DIR / "qualification-v1/import-qualification.json"),
        "artifacts": artifacts,
        "limitations": ["The two reported failures are predecessor live read gates, after the current engineering qualification passed."],
        "details": "The retained formal transition rejected inspected runner bytes. The selected previously accepted native family reader returned delivery_implementation_changed.",
    }
    path = WORK / "memory-verification.json"
    owner.store(path, data)
    return owner.ref(path)


def capture():
    state = owner.task()
    orchestration = state["orchestration"]
    assert state["status"] == "open" and orchestration["stage"] == "active"
    assert orchestration["subtasks"][owner.SUBTASK]["verified"] and (WORK / "board-assessed.json").is_file()
    status = json.loads(subprocess.check_output(CLI + ["capture-status"], timeout=30))
    if not status["automatic_capture"]:
        owner.store(CHECKPOINT, {"checkpoint": "reviewed", "capture": "off", "published": False})
        return
    now = datetime.now(timezone.utc)
    work = make_receipt()
    role = orchestration["assignments"][owner.MANAGER]["role"]
    origin = {"task_id": state["task_id"], "task_path": str(owner.TASK_PATH),
              "execution_id": owner.EXECUTION, "generation": 1,
              "role": {key: value for key, value in role.items() if key != "catalog"}}
    metadata = {
        "schema_version": 1, "id": NOTE_ID, "project_id": "sys4ai-the-aether-flow", "type": "lesson",
        "state": "active", "created": now.isoformat(), "modified": now.isoformat(), "confidence": "high",
        "title": "Recheck predecessor readers after changing the shared physics runner",
        "claim": {"level": "observed_failure", "summary": "Fresh runner qualification passed while the predecessor formal and v2 delivery live readers rejected their changed implementation inputs."},
        "sources": [{**work, "kind": "verification", "locator": "document"}],
        "applicability": ["Changes to the shared native Lean, Lake, Typst and PDF supervisor in this project."],
        "limitations": ["The observed rejection applies to the exact retained formal transition and accepted v2 family record tested in this Task."],
        "origin": origin, "lifecycle": {"supersedes": [], "superseded_by": None, "reason": None},
        "publication": {"actor_id": owner.ACTOR, "actor_kind": "manager", "approved_at": now.isoformat(),
                        "operation_id": OPERATION},
    }
    content = render_record({"metadata": metadata, "body": BODY})
    reviewed = {"path": NOTE, "sha256": sha256(content), "expected_sha256": None}
    transaction = transaction_payload(OPERATION, "publish", [{"path": NOTE, "expected_sha256": None,
                                      "content": content, "reviewed_record_sha256": reviewed["sha256"]}],
                                      "Record the observed post-qualification predecessor reader failures and valid archive attribution.")
    payload_path = WORK / "memory-publication.json"
    grant_path = WORK / "memory-grant.json"
    payload_path.write_bytes(json_bytes(transaction))
    roster_at = datetime.fromtimestamp(ROSTER.stat().st_mtime, timezone.utc)
    task_binding = {**owner.ref(owner.TASK_PATH), "task_id": state["task_id"],
                    "assignment_id": owner.MANAGER, "execution_id": owner.EXECUTION, "generation": 1}
    grant = {"schema_version": 1, "grant_id": OPERATION, "project_id": metadata["project_id"],
             "actor_id": owner.ACTOR, "actor_kind": "manager", "operation": "publish",
             "payload_sha256": sha256(json_bytes(transaction)), "config_sha256": status["config_sha256"],
             "scope": [NOTE, "control_records/memory", ".sys4ai/memory"],
             "native_receipt": json.loads(ROSTER.read_bytes()), "observed_at": roster_at.isoformat(),
             "expires_at": (roster_at + timedelta(minutes=5)).isoformat(), "task": task_binding,
             "reviewed_records": [reviewed], "privacy_redaction": False}
    owner.store(grant_path, grant)
    args = CLI + ["capture", str(payload_path), "--trigger", "failure-observed",
                  "--grant-file", str(grant_path), "--actor", owner.ACTOR]
    result = subprocess.run(args, capture_output=True, timeout=90)
    report = json.loads(result.stdout)
    report_path = WORK / "memory-publication-result.json"
    owner.store(report_path, report)
    checkpoint = {"checkpoint": "reviewed", "capture": "on", "evidence": work,
                  "operation": OPERATION, "receipt": owner.ref(report_path), "capture_exit": result.returncode}
    if Path(NOTE).is_file() and owner.ref(NOTE)["sha256"] == reviewed["sha256"]:
        reopened = subprocess.run(CLI + ["read", NOTE], capture_output=True, timeout=40)
        search = subprocess.run(CLI + ["search", "--mode", "lexical", "--selection", "saved-notes",
                                      "--limit", "2", NOTE_ID], capture_output=True, timeout=40)
        retrieved = reopened.returncode == 0 and search.returncode == 0 and NOTE_ID in search.stdout.decode()
        checkpoint.update({"published": True, "record": owner.ref(NOTE), "retrieved": retrieved})
    else:
        checkpoint.update({"published": False, "observation": "Optional capture did not create the reviewed record."})
    owner.store(CHECKPOINT, checkpoint)
    print(json.dumps(checkpoint), flush=True)


if __name__ == "__main__":
    capture()
