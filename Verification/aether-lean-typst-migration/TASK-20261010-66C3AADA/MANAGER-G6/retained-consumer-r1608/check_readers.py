"""Compare installed and staged readers without changing live project files."""

from copy import deepcopy
import hashlib
import importlib.util
import io
import json
from pathlib import Path
import sys
import time
from unittest.mock import patch


STAGE = Path(__file__).resolve().parent
ROOT = STAGE.parents[4]
TASK = Path("Tasks/Task-full-lean-4-and-typst-migration-2026-10-10--66C3AADA/task.json")
FOLDER = ROOT / TASK.parent
ADAPTER = Path(".agents/skills/collaborate/scripts/collaboration_task.py")
SOURCE = Path("tools/physics/source_records.py")
RUNNER = Path("tools/physics/run_confined.py")
PROFILE = Path("control_records/physics/native-profiles/human-authorized-four-module-v1-r12.json")
PLAN = Path("Implementation_Plans/Plan_aether-flow-full-lean-4-and-typst-migration_2026-10-10_626FC890/plan.json")
sys.path[:0] = [str(ROOT / ADAPTER.parent), str(ROOT / SOURCE.parent)]
import source_records


def read_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def sha(data):
    return hashlib.sha256(data).hexdigest()


def failure(function, expected):
    try:
        function()
    except Exception as exc:
        observed = getattr(exc, "code", str(exc))
        assert observed == expected, (type(exc).__name__, observed, expected)
        return observed
    raise AssertionError("Expected rejection " + expected)


def fixture(current, owner):
    """Replace only the read boundary with a hypothetical active solver record."""
    task = deepcopy(current)
    orch = task["orchestration"]
    subtask = orch["subtasks"]["FOUNDATIONS"]
    assignment_id = "G6-FOUNDATIONS-READER-FIXTURE"
    actor = orch["writer"] + "/reader_fixture"
    namespace = TASK.parent / "artifacts/orchestration/work" / assignment_id
    assignment = deepcopy(orch["assignments"]["G5-FOUNDATIONS-A"])
    baseline = {
        "path": (TASK.parent / "artifacts/orchestration" / ("baseline_" + subtask["digest"] + ".json")).as_posix(),
        "sha256": subtask["digest"],
    }
    assignment.update(
        assignment_id=assignment_id, generation=6, state="active", native_id=actor,
        native_receipt={"tool": "collaboration.spawn_agent", "result": {"task_name": actor}},
        context=[baseline, *subtask["baseline"]["inputs"]], settings=orch["settings"],
        observations=[], input_receipt=None,
    )
    assignment["fit"]["writes"] = [namespace.as_posix()]
    orch["assignments"][assignment_id] = assignment
    raw = owner.task_json_text(owner.canonical_state(task), FOLDER)
    task = json.loads(raw)
    errors = owner.validate_state_shape(task, FOLDER, raw)
    assert not errors, errors
    binding = {
        "task_path": TASK.as_posix(), "assignment": assignment_id, "actor": actor,
        "execution": orch["execution_id"], "generation": 6,
    }
    return task, binding, ROOT / namespace


def collaboration_read(adapter, owner, task):
    context = object.__new__(adapter.Context)
    context.owner, context.orch = owner, owner.orch
    context.profile = owner._collaboration_profile
    context.task, context.root, context.folder = task, ROOT, FOLDER
    return context.call("current_subtask", "FOUNDATIONS", task, ROOT, FOLDER)


def native_read(owner, task, binding):
    with patch.object(source_records, "_task", return_value=(task, owner, FOLDER)):
        return source_records.admitted_scope(binding)


def run():
    preserved_paths = (TASK, PLAN, ADAPTER, SOURCE, RUNNER, PROFILE)
    before = {p.as_posix(): sha((ROOT / p).read_bytes()) for p in preserved_paths}
    assert before[ADAPTER.as_posix()] == sha((STAGE / "collaboration_task.preimage.py").read_bytes())
    previous = read_module("installed_read_preimage", STAGE / "collaboration_task.preimage.py")
    candidate = read_module("staged_retained_read", STAGE / "collaboration_task.py")
    old, new = previous.task_module(ROOT), candidate.task_module(ROOT)
    assert previous.OWNER_PROFILES == candidate.OWNER_PROFILES
    assert new is candidate.task_module(ROOT)
    current = json.loads((ROOT / TASK).read_bytes())
    assert (current["revision"], current["orchestration"]["generation"]) == (1608, 6)
    task, binding, workspace = fixture(current, new)
    observations = {}

    for label, adapter, owner in (("installed", previous, old), ("staged", candidate, new)):
        start = time.monotonic()
        if label == "installed":
            assert failure(lambda: collaboration_read(adapter, owner, task), "COLLAB_GATE") == "COLLAB_GATE"
            assert failure(lambda: native_read(owner, task, binding), "ORCH_VERIFICATION_STALE") == "ORCH_VERIFICATION_STALE"
        else:
            assert collaboration_read(adapter, owner, task)["round"] == 4
            assert native_read(owner, task, binding) == workspace
        observations[label] = round(time.monotonic() - start, 4)

    retained = new.capacity_policy(FOLDER)["successor"]["predecessor"]
    predecessor_path = ROOT / retained["path"]
    raw_predecessor = predecessor_path.read_bytes()
    assert sha(raw_predecessor) == retained["sha256"]
    historical = json.loads(raw_predecessor)
    assert collaboration_read(previous, old, historical) == collaboration_read(candidate, new, historical)
    legacy = {"schema_version": 1, "folder_name": FOLDER.name, "version": 1}
    nonselected = {"schema_version": 2, "folder_name": "Task-nonselected", "orchestration": {"version": 1}}
    for value in (legacy, nonselected):
        for owner in (old, new):
            assert owner.orch.versioned(lambda row: row)(value) is value

    historical_scope = TASK.parent / "artifacts/orchestration/work/G5-FOUNDATIONS-A"
    admission_path = historical_scope / "round3/checkpoints/public-admission-task-r1379.json"
    admission_data = (ROOT / admission_path).read_bytes()
    admission = {"path": admission_path.as_posix(), "sha256": sha(admission_data)}
    saved = json.loads(admission_data)["orchestration"]
    saved_assignment = saved["assignments"]["G5-FOUNDATIONS-A"]
    historic_binding = {
        "task_path": TASK.as_posix(), "assignment": saved_assignment["assignment_id"],
        "actor": saved_assignment["native_id"], "execution": saved["execution_id"], "generation": 5,
    }
    for owner in (old, new):
        with patch.object(source_records, "task_provider", return_value=owner):
            assert source_records.retained_scope(historic_binding, admission) == ROOT / historical_scope
    with patch.object(source_records, "task_provider", return_value=new):
        failure(lambda: source_records.admitted_scope(historic_binding), "scope_lease")

    original_open = Path.open

    def changed_predecessor(path, *args, **kwargs):
        if path == predecessor_path:
            return io.BytesIO(raw_predecessor[:-1] + b" ")
        return original_open(path, *args, **kwargs)

    with patch.object(Path, "open", changed_predecessor):
        failure(lambda: collaboration_read(candidate, new, task), "COLLAB_GATE")
        failure(lambda: native_read(new, task, binding), "TASK_CAPACITY_PREIMAGE")

    current_verification = task["orchestration"]["subtasks"]["CORPUS-INVENTORY"]["verified"][-1]
    artifact = task["orchestration"]["artifacts"][current_verification["artifacts"][0]]
    artifact_path = FOLDER / artifact["path"]
    original_read = Path.read_bytes

    def changed_artifact(path):
        data = original_read(path)
        return data + b" " if path == artifact_path else data

    with patch.object(Path, "read_bytes", changed_artifact):
        failure(lambda: collaboration_read(candidate, new, task), "COLLAB_GATE")
        failure(lambda: native_read(new, task, binding), "ORCH_ARTIFACT_CHANGED")

    assignment = task["orchestration"]["assignments"][binding["assignment"]]
    assignment["state"] = "stopped"
    failure(lambda: native_read(new, task, binding), "scope_lease")
    assignment["state"] = "active"
    assignment["context"] = assignment["context"][1:]
    failure(lambda: native_read(new, task, binding), "ORCH_INPUT_PACKET")

    owner_path = ".agents/skills/agent-task/scripts/orchestration_state.py"
    pinned_read = candidate.read_bytes

    def changed_provider(root, path):
        data = pinned_read(root, path)
        return data + b"\n" if path == owner_path else data

    with patch.object(candidate, "read_bytes", changed_provider):
        failure(lambda: candidate.task_module(ROOT), "COLLAB_OWNER_UNSUPPORTED")

    assert before == {p.as_posix(): sha((ROOT / p).read_bytes()) for p in preserved_paths}
    return {
        "status": "passed",
        "task_revision": 1608,
        "plan_revision": 480,
        "candidate_sha256": sha((STAGE / "collaboration_task.py").read_bytes()),
        "preimage_sha256": before[ADAPTER.as_posix()],
        "preserved_live_sha256s": before,
        "current_consumers": {
            "collaboration": "actual Context.call rejected before and accepted after for identical fixture",
            "physics": "actual admitted_scope rejected before and accepted after for identical fixture",
        },
        "rejections": [
            "changed exact predecessor", "changed current retained artifact", "stopped assignment",
            "missing current input packet", "historical lease reuse", "changed pinned provider after cache",
        ],
        "legacy_and_nonselected": "schema-1 and ordinary versioned calls preserved; real G5 dependency and historical scope unchanged",
        "seconds": observations,
        "scope": "Read-only live evidence with a synthetic G6 solver record injected only at test read boundaries. No native solver launch, live adoption or canonical mutation.",
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
