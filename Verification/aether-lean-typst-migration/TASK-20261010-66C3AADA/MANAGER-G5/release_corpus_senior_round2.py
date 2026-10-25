"""Check actual senior admission and prepare its unchanged substantive release."""
import hashlib
import json
from pathlib import Path
import subprocess

ROOT = Path.cwd()
BASE = Path(__file__).resolve().parent
TASK = Path("Tasks/Task-full-lean-4-and-typst-migration-2026-10-10--66C3AADA/task.json")
WORK = TASK.parent / "artifacts/orchestration/work/G5-CORPUS-SEN"
OWN = WORK / "round2"
EXPECTED = "726dca9592841826470545481f6af7f0ce960136c6dcc5d48d5a5d88045e9264"
checked = {}


def ref(path):
    path = Path(path)
    if path.is_absolute():
        path = path.relative_to(ROOT)
    raw = (ROOT / path).read_bytes()
    return {"path": str(path), "sha256": hashlib.sha256(raw).hexdigest(), "bytes": len(raw)}


def check(value):
    actual = ref(value["path"])
    assert actual["sha256"] == value["sha256"], value["path"]
    assert "bytes" not in value or value["bytes"] == actual["bytes"], value["path"]
    checked[(actual["path"], actual["sha256"])] = actual


def references(value):
    if isinstance(value, dict):
        if "path" in value and "sha256" in value:
            check(value)
        for child in value.values():
            references(child)
    elif isinstance(value, list):
        for child in value:
            references(child)


def read(path):
    value = json.loads((ROOT / path).read_bytes())
    check(ref(path))
    references(value)
    return value


def save(name, value):
    path = BASE / name
    with path.open("x") as stream:
        json.dump(value, stream, indent=2)
        stream.write("\n")
    return ref(path)


task_ref = ref(TASK)
assert task_ref["sha256"] == EXPECTED
state = json.loads((ROOT / TASK).read_bytes())
orch = state["orchestration"]
assert state["revision"] == 1013 and state["status"] == "open"
assert orch["stage"] == "active" and orch["writer"] == "/root/migration_manager_g5"
assert orch["manager_id"] == "MANAGER-G5" and orch["generation"] == 5
assignment = orch["assignments"]["G5-CORPUS-SEN"]
assert assignment["state"] == "active" and assignment["round"] == 2
assert assignment["native_id"] == "/root/migration_manager_g5/corpus_senior"
assert assignment["role_reads"] is not None
assert assignment["baseline"] == orch["subtasks"]["CORPUS-INVENTORY"]["digest"]
contract_path = BASE / "contract-G5-CORPUS-SEN-round2.json"
contract = read(contract_path)
assert assignment["fit"]["writes"] == contract["writes"] == [str(WORK)]
assert ref(contract_path)["sha256"] in assignment["input_receipt"]["artifact_sha256s"]
for path_key, hash_key in (("agents_path", "agents_sha256"), ("role_path", "role_sha256")):
    check({"path": contract["role"][path_key], "sha256": contract["role"][hash_key]})
summary = read(OWN / "checkpoint-summary.json")
terminal = read(OWN / "checkpoint-terminal.json")
assert terminal["actual_exit_code"] == 0 and terminal["session_id"] == 41606
assert terminal["terminal_chunk"] == "44a02e"
assert ref(OWN / "task-admission-r1013.json")["sha256"] == EXPECTED
names = ["admitted-scope.json", "start-resume-checkpoint.json",
         "shared-interface-checkpoint.json", "pending-checkpoint.json"]
for index, name in enumerate(names):
    value = read(OWN / name)
    assert value["returncode"] == 0 and value["stderr"] == ""
    assert value["task_before"] == value["task_after"] == {**task_ref, "revision": 1013}
    payload = json.loads(value["stdout"])
    if index == 0:
        assert payload["admitted_scope"] == str(ROOT / WORK)
        assert payload["snapshot"]["sha256"] == EXPECTED
    else:
        assert payload["remaining"] == 0
        assert payload["requests" if index == 3 else "items"] == []
pids = [terminal["driver_pid"], *terminal["subprocess_pids"]]
process = subprocess.run(["ps", "-p", ",".join(map(str, pids)),
                          "-o", "pid=,ppid=,stat=,command="], capture_output=True, text=True)
assert process.returncode == 1 and process.stdout == process.stderr == ""
policy = TASK.parent / "artifacts/orchestration/G5-POLICY-CORPUS-INVENTORY.json"
prefix = [str(ROOT / ".venv/bin/python"), "-B", "-u",
          ".agents/skills/collaborate/scripts/collaborate.py",
          "--project-root", str(ROOT), "--task-path", str(TASK),
          "--assignment", "MANAGER-G5", "--actor", "/root/migration_manager_g5",
          "--execution", "EXEC-LEAN-TYPST-20261010", "--generation", "5",
          "--policy-path", str(policy), "--policy-sha256", ref(policy)["sha256"]]


def call(name, suffix):
    argv = prefix + suffix
    result = subprocess.run(argv, capture_output=True, text=True)
    receipt = save(name, {"argv": argv, "exit_code": result.returncode,
                          "stdout": result.stdout, "stderr": result.stderr})
    assert result.returncode == 0 and result.stderr == "", receipt
    return receipt, json.loads(result.stdout)


digest_ref, digest = call("corpus-SEN-round2-manager-digest.json",
                          ["digest", "--subtask", "CORPUS-INVENTORY", "--items", "20"])
assert digest["remaining"] == 0 and digest["items"] == []
snapshot_payload = save("corpus-SEN-round2-snapshot-payload.json",
                        {"operation_id": "corpus-senior-r2-r1013", "selected_ids": []})
snapshot_ref, snapshot = call("corpus-SEN-round2-snapshot-receipt.json",
                              ["snapshot", "--payload-file", snapshot_payload["path"]])
assert ref(TASK) == task_ref
inspection = save("corpus-SEN-round2-admission-inspection.json", {
    "status": "passed_checkpoint_admission_only", "task": task_ref, "revision": 1013,
    "contract": ref(contract_path), "summary": ref(OWN / "checkpoint-summary.json"),
    "terminal": ref(OWN / "checkpoint-terminal.json"),
    "read_inspection": ref(BASE / "corpus-SEN-round2-read-inspection.json"),
    "read_commit_terminal": ref(BASE / "corpus-SEN-round2-reads-terminal.json"),
    "manager_digest": digest_ref, "manager_snapshot_receipt": snapshot_ref,
    "manager_snapshot": snapshot,
    "process_observation": {"argv": process.args, "exit_code": process.returncode,
                            "stdout": process.stdout, "stderr": process.stderr},
    "reference_count": len(checked), "reference_bytes": sum(x["bytes"] for x in checked.values()),
    "checked_references": list(checked.values()), "mismatches": [],
    "limits": "This establishes current admission only. Empty eligible board coverage does not erase historical material or either exposure incident. Full current synthesis and its scientific, native draft, preservation and terminal duties remain."
})
release = save("corpus-release-SEN-round2.json", {
    "task_revision": 1013, "task_sha256": EXPECTED,
    "assignment_id": "G5-CORPUS-SEN", "native_id": assignment["native_id"], "round": 2,
    "contract": ref(contract_path),
    "read_acknowledgement": ref(OWN / "read-acknowledgement.json"),
    "read_currentness_addendum": ref(OWN / "read-currentness-addendum.json"),
    "read_commit_revision": 1013, "admitted_checkpoint": ref(OWN / "checkpoint-summary.json"),
    "terminal": ref(OWN / "checkpoint-terminal.json"), "admission_inspection": inspection,
    "current_context": ref(BASE / "corpus-current-senior-context-round2.json"),
    "release": "NEW substantive corpus senior release under the exact unchanged round2 contract. Complete the deferred before-use readings and coherent current synthesis of both canonical proposals and mapped passes. Preserve all three criteria, nine papers, complete original later duties, both distinct exposure incidents and unknowns, both current first assessments, original audit failures and their justified corrections. Preserve and accurately assess all 16 consumer routes, including their mathematical and specification duties. Use genuine unchanged successful reader observations with current dependency checks where permitted; no duplicate long public reader solely because ownership advances. Produce exact versioned data, crosswalks, material dispositions, finite separate-implementer contract and actual qualified research_draft with all selected pages inspected, supported promotion and current freshness. Complete remaining participant checkpoints, preserve failures and prior files, then return the immutable bounded full synthesis and all actual process/native stopped-write evidence.",
    "limits": "Only the current own senior root is writable. No canonical map/Task/Plan, shared source, proof, framework, profile, qualification, knowledge, Git or external writes. No nested agent or setting override. Manager exact acceptance and same separate implementer remain later gates; this release is not scientific or inventory acceptance."
})
assert ref(TASK) == task_ref
print(json.dumps({"inspection": inspection, "release": release, "task_unchanged": True}), flush=True)
