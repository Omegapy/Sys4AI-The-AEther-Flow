from datetime import datetime, timedelta, timezone
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path
from shutil import copyfile
import subprocess
import sys

sys.path.insert(0, str(Path(".agents/skills/memory/scripts").resolve()))
from memory_core import json_bytes, render_record, sha256
from memory_publish import transaction_payload


helper = spec_from_file_location("manager", Path(__file__).with_name("manage-verification.py"))
m = module_from_spec(helper)
helper.loader.exec_module(m)

WORK = m.MANAGER_DIR
NOTE_ID = "MEM-20261115-6BB3C85A"
NOTE = f"MEMORY/{NOTE_ID}.md"
OPERATION = "MEMOP-AETHER-SELECTED-RETAINED-VERIFICATION"
CLI = [".venv/bin/python", "-B", ".agents/skills/memory/scripts/memory.py", "--project-root", str(Path.cwd())]
SUMMARY = "Exact archived source pins reopened selected older formal and PDF records through the installed readers while current production gates still rejected the predecessor runtime and delivery."
LIMIT = "This result covers the selected formal inventory and accepted nine-document PDF edition on the qualified local runtime."
BODY = """## Observation

After the shared supervisor changed, the original proof runner, the original retained formal reader qualification runner, and the original PDF adapter still had exact archived copies. The installed reader reopened four proof packages, six declaration statements, 29 exports, and the accepted delivery with nine PDFs and 118 page previews. Altered or missing archives and relocated records failed validation. The 60-second profile retained its live qualification.

## Lesson and applicability

When a retained reader pins an old executable, bind the exact record identity and its existing owner verification before resolving a recorded code reference to its exact archived bytes. Preserve distinct proof, reader, and delivery version pins. Test the ordinary live production owner separately and keep archived PDF verification historical.

## Disposition

Use this as planning context for later native tooling changes. The installed readers and focused tests implement the boundary for these selected records. Later tooling or new publication changes require comparable verification with their actual historical records and current runtime.
"""


def make_evidence():
    artifacts = []
    target = WORK / "retained-lesson-evidence"
    target.mkdir(exist_ok=True)
    checks = [WORK / (name + ".json") for name in ("formal", "delivery", "current-runtime")]
    script = WORK / "verify-installed.py"
    for path in [*checks, script]:
        archive = target / path.name
        copyfile(path, archive)
        artifacts.append(dict(m.ref(path), retained_path=str(archive)))
    completed_at = max(path.stat().st_mtime for path in checks)
    path = WORK / "memory-verification.json"
    m.store(path, {
        "schema_version": 1, "claim_level": "verified_outcome", "outcome": "passed",
        "applicability": "current", "observed_at": datetime.fromtimestamp(completed_at, timezone.utc).isoformat(),
        "command": "\n".join(f".venv/bin/python -B {script} {section}" for section in
                            ("formal", "delivery", "current-runtime")),
        "artifacts": artifacts, "limitations": [LIMIT], "details": SUMMARY,
    })
    return m.ref(path)


def prepare():
    state = m.task()
    orchestration = state["orchestration"]
    assert orchestration["stage"] == "active" and orchestration["writer"] == m.ACTOR
    assert orchestration["subtasks"][m.SUBTASK]["verified"] and m.read(WORK / "board-assessed.json")["eligible"]
    status = json.loads(subprocess.check_output(CLI + ["capture-status"], timeout=30))
    reviewed = {"checkpoint": "reviewed", "capture": "on" if status["automatic_capture"] else "off",
                "prior_lesson": m.ref("MEMORY/MEM-20261114-9A4EF2C7.md"),
                "disposition": "The old lesson described an observed failure on the previous reader. This checkpoint records the distinct selected correction and its independent positive and negative results."}
    checkpoint = WORK / "memory-checkpoint.json"
    if not status["automatic_capture"]:
        m.store(checkpoint, dict(reviewed, published=False))
        return
    assert not Path(NOTE).exists()
    now = datetime.now(timezone.utc)
    work = make_evidence()
    role = orchestration["assignments"][m.MANAGER]["role"]
    origin = {"task_id": state["task_id"], "task_path": str(m.TASK_PATH),
              "execution_id": m.EXECUTION, "generation": 1,
              "role": {key: value for key, value in role.items() if key != "catalog"}}
    metadata = {
        "schema_version": 1, "id": NOTE_ID, "project_id": "sys4ai-the-aether-flow",
        "type": "lesson", "state": "active", "created": now.isoformat(), "modified": now.isoformat(),
        "confidence": "high", "title": "Bind retained native verification to the exact selected record and runner",
        "claim": {"level": "verified_outcome", "summary": SUMMARY},
        "sources": [dict(work, kind="verification", locator="document")],
        "applicability": ["Historical Lean and Typst/PDF verification when the shared native supervisor changes."],
        "limitations": [LIMIT], "origin": origin,
        "lifecycle": {"supersedes": [], "superseded_by": None, "reason": None},
        "publication": {"actor_id": m.ACTOR, "actor_kind": "manager", "operation_id": OPERATION,
                        "approved_at": now.isoformat()},
    }
    content = render_record({"metadata": metadata, "body": BODY})
    selected = {"path": NOTE, "sha256": sha256(content), "expected_sha256": None}
    transaction = transaction_payload(OPERATION, "publish", [{"path": NOTE, "expected_sha256": None,
                                      "content": content, "reviewed_record_sha256": selected["sha256"]}],
                                      "Capture the tested predecessor reader correction and its production boundary.")
    roster = WORK / "memory-native-roster.json"
    observed = datetime.fromtimestamp(roster.stat().st_mtime, timezone.utc)
    task_binding = dict(m.ref(m.TASK_PATH), task_id=state["task_id"], assignment_id=m.MANAGER,
                        execution_id=m.EXECUTION, generation=1)
    grant = {"schema_version": 1, "grant_id": OPERATION, "project_id": metadata["project_id"],
             "actor_id": m.ACTOR, "actor_kind": "manager", "operation": "publish",
             "payload_sha256": sha256(json_bytes(transaction)), "config_sha256": status["config_sha256"],
             "scope": [NOTE, "control_records/memory", ".sys4ai/memory"], "native_receipt": m.read(roster),
             "observed_at": observed.isoformat(), "expires_at": (observed + timedelta(minutes=5)).isoformat(),
             "task": task_binding, "reviewed_records": [selected], "privacy_redaction": False}
    payload = WORK / "memory-publication.json"
    approval = WORK / "memory-grant.json"
    payload.write_bytes(json_bytes(transaction))
    m.store(approval, grant)
    result = subprocess.run(CLI + ["capture", str(payload), "--trigger", "task-completed", "--grant-file",
                                  str(approval), "--actor", m.ACTOR], capture_output=True, timeout=60)
    publication = WORK / "memory-publication-result.json"
    m.store(publication, json.loads(result.stdout))
    reviewed.update(receipt=m.ref(publication), evidence=work, capture_exit=result.returncode, operation=OPERATION)
    if Path(NOTE).is_file() and m.ref(NOTE)["sha256"] == selected["sha256"]:
        reopened = subprocess.run(CLI + ["read", NOTE], capture_output=True, timeout=30)
        observed = json.loads(reopened.stdout)
        assert reopened.returncode == 0 and observed["sha256"] == selected["sha256"]
        reviewed.update(published=True, record=m.ref(NOTE), retrieved=True,
                        verified_current=observed["evidence"]["verified_current"])
    else:
        reviewed.update(published=False, retrieval="No committed selected note was observed.")
    m.store(checkpoint, reviewed)
    print(json.dumps(reviewed))


if __name__ == "__main__":
    prepare()
