"""Exercise the proposed inventory and recovery changes without writing the live project."""
import hashlib
import importlib.util
import json
from pathlib import Path
import shutil
import sys
import tempfile
import unittest

tempfile.tempdir = str(Path(tempfile.gettempdir()).resolve())
project = Path.cwd()
evidence = Path(__file__).resolve().parent
scripts = project / ".agents/skills/ontology/scripts"
tests = scripts.parent / "tests"
task_scripts = project / ".agents/skills/agent-task/scripts"
sys.path[0:0] = [str(scripts), str(task_scripts), str(tests)]
import ontology_guards as installed
import task_state

spec = importlib.util.spec_from_file_location("shared_cone_candidate_guard", evidence / "candidate/ontology_guards.py")
candidate = importlib.util.module_from_spec(spec)
spec.loader.exec_module(candidate)
report = {}


def require_limit(callback):
    try:
        callback()
    except installed.GuardError as error:
        assert error.code == "guard_resource_limit", str(error)
        return
    except candidate.GuardError as error:
        assert error.code == "guard_resource_limit", str(error)
        return
    raise AssertionError("Expected the configured inventory limit to reject this input")


def sha(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


selection = installed.profile(project)
require_limit(lambda: installed._context(project, selection, {}))
definition, adapters, complete = candidate._context(project, selection, {})
project_targets = sorted(k for k in complete if k == "Tasks" or k.startswith("Tasks/"))
old_task_scan = installed._snapshot(project, ["Tasks"], task_store=True)
assert old_task_scan == {p: complete[p] for p in project_targets}
other_scan = installed._snapshot(project, [p for p in complete if p not in old_task_scan])
assert {**old_task_scan, **other_scan} == complete
actual = {p: sha(project / p) for p, v in complete.items() if isinstance(v, str)}
assert actual == {p: v for p, v in complete.items() if isinstance(v, str)}
report["live_inventory"] = dict(snapshot_entries=len(complete), task_entries=len(old_task_scan),
    independently_rehashed_files=len(actual), old_task_scan_identical=True, original_two_scan_union_identical=True,
    old_combined_scan="guard_resource_limit", combined_digest=candidate.digest(complete))
assert len(project_targets) > 9000
assert candidate.MAX_FILES == installed.MAX_FILES == 10000
assert candidate.MAX_BYTES == installed.MAX_BYTES == 128 * 1024 * 1024

with tempfile.TemporaryDirectory() as temporary:
    root = Path(temporary)
    fixture_scripts = root / ".agents/skills/agent-task/scripts"
    shutil.copytree(task_scripts, fixture_scripts, ignore=shutil.ignore_patterns("__pycache__"))
    (root / "Tasks").mkdir()
    for group in range(3):
        (root / f"part-{group}").mkdir()
    groups = [f"part-{group}" for group in range(3)]
    # Three small directories keep directory membership below the separate limit.
    for index in range(9997):
        (root / groups[index % 3] / f"item-{index}").touch()
    assert len(candidate._snapshot(root, groups)) == 10000
    extra = root / groups[0] / "additional"
    extra.touch()
    require_limit(lambda: candidate._snapshot(root, groups))
    selected = ["Tasks", *groups]
    assert len(candidate._snapshot(root, selected, task_store=True)) == 10002
    for index in range(1998):
        (root / groups[index % 3] / f"more-{index}").touch()
    at_limit = candidate._snapshot(root, selected, task_store=True)
    assert len(at_limit) == candidate.MAX_TASK_CONTEXT_PATHS == 12000
    last = root / groups[2] / "more-1997"
    last.write_text("changed")
    assert candidate._snapshot(root, selected, task_store=True)[str(last.relative_to(root))] == sha(last)
    (root / groups[1] / "over-capacity").touch()
    require_limit(lambda: candidate._snapshot(root, selected, task_store=True))
report["path_boundaries"] = {"ordinary_pass":10000, "ordinary_reject":10001,
    "combined_pass":12000,"combined_reject":12001,"last_group_byte_change_detected":True}

stored = {"repair_type":"transaction","operation_id":"TXN-092774421c4145fe99b86dd2b18879b5",
          "actor":"/root/shared_cone_manager","execution_id":"EXEC-SHARED-SHEAR-CONE","generation":1}
def validate(payload, key="raw_payload"):
    return candidate.schema_check(vars(task_state),"task","command_reconcile", project,
                 {"tasks_root":project / "Tasks", key:payload})
assert validate(stored)["input_valid"] and validate(stored, "payload")["input_valid"]
for bad in [dict(stored, user_authorized=True), {"repair_type":"unknown"},
            {"repair_type":"remove-lock","lock_name":"catalog","expected_owner":{},"user_authorized":False}]:
    try:
        validate(bad)
    except task_state.TaskError:
        continue
    raise AssertionError("Invalid or unauthorized recovery unexpectedly succeeded")
report["recovery_schema"] = "Both argument spellings accepted the exact transaction. Invalid repair, extra confirmation field and unconfirmed lock removal were rejected."
from test_guard_engine import GuardSnapshotCapacityTests
old_module = sys.modules["ontology_guards"]
try:
    # The existing regression suite imports the module by its public name.
    sys.modules["ontology_guards"] = candidate
    suite=unittest.defaultTestLoader.loadTestsFromTestCase(GuardSnapshotCapacityTests)
    result=unittest.TextTestRunner(stream=sys.stderr).run(suite)
    assert result.wasSuccessful()
finally:
    sys.modules["ontology_guards"]=old_module
report["existing_inventory_regressions"] = result.testsRun
report["candidate_sha256"] = sha(evidence / "candidate/ontology_guards.py")
report["status"] = "passed"
print(json.dumps(report, indent=2))
