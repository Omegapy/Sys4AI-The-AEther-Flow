"""Exercise the exact reviewed capacity candidate against the retained project and isolated fixtures."""

import hashlib
import importlib.util
import json
from pathlib import Path
import shutil
import sys
import tempfile
import unittest


ROOT = Path.cwd().resolve()
HERE = Path(__file__).resolve().parent
SCRIPTS = ROOT / ".agents/skills/ontology/scripts"
TASK_SCRIPTS = ROOT / ".agents/skills/agent-task/scripts"
ORIGINAL = "9e5ddff93e4d8c987131e8effca1486934af424c57642bf7fbf7668aefff9533"
CANDIDATE = "9143a9feca8ccf2aa8fbc3a65c993e9f79d6ae89aecc9e3d16353489a227a52e"
REQUEST = ROOT / ".sys4ai/pursue-goal/knowledge-reviews/GOAL-GR-RECOVERY-20261203/plan-23-update-84dfb23cd6.json"


def checksum(data):
    return hashlib.sha256(data).hexdigest()


def engine_file(filename):
    path = HERE / filename / "ontology_guards.py"
    expected = ORIGINAL if filename == "original" else CANDIDATE
    assert checksum(path.read_bytes()) == expected
    spec = importlib.util.spec_from_file_location("ontology_guards", path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def working_context(module, request):
    measurement = {}

    def observe(frame, event, unused):
        if event == "return" and frame.f_code is module._snapshot_read.__code__:
            selected = frame.f_locals
            if "visited" in selected:
                paths = selected["visited"]
                measurement.update(visited=len(paths), read_bytes=selected["count"],
                                   task_paths=sum(p.startswith("Tasks/") or p == "Tasks" for p in paths))

    previous = sys.getprofile()
    try:
        sys.setprofile(observe)
        _, _, retained = module._context(ROOT, module.profile(ROOT), request)
        measurement.update(outcome="accepted", retained=len(retained))
    except module.GuardError as exc:
        measurement.update(outcome="rejected", code=exc.code)
    finally:
        sys.setprofile(previous)
    return measurement


def fixture_boundaries(module):
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp).resolve()
        installed = root / TASK_SCRIPTS.relative_to(ROOT)
        installed.parent.mkdir(parents=True)
        shutil.copytree(TASK_SCRIPTS, installed, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
        (root / "Tasks").mkdir()
        (root / "Tasks/INDEX.md").write_text("# Synthetic capacity fixture\n")
        group = root / "inputs"
        group.mkdir()
        for side in ("A", "B"):
            (group / side).mkdir()
        # Five directories/index entries and 15,995 files constitute 16,000 visited paths.
        for number in range(15995):
            side = "A" if number % 2 == 0 else "B"
            (group / side / str(number)).write_bytes(b"x")
        accepted = module._snapshot(root, {"Tasks", "inputs"}, task_store=True)
        assert len(accepted) == 15998 and checksum(b"x") == accepted["inputs/A/0"]
        (group / "A/over").write_bytes(b"x")
        try:
            module._snapshot(root, {"Tasks", "inputs"}, task_store=True)
        except module.GuardError as exc:
            assert exc.code == "guard_resource_limit"
        else:
            raise AssertionError("16,001 Task-context paths were accepted")
        try:
            module._snapshot(root, {"inputs"})
        except module.GuardError as exc:
            assert exc.code == "guard_resource_limit"
        else:
            raise AssertionError("The ordinary inventory admitted more than its 10,000-path limit")
        return {"task_context_16000": "accepted", "task_context_16001": "rejected",
                "ordinary_10000_limit": "retained", "synthetic_contents": "x"}


def run():
    tempfile.tempdir = str(Path(tempfile.gettempdir()).resolve())
    sys.path.insert(0, str(SCRIPTS))
    request = json.loads(REQUEST.read_bytes())
    old = engine_file("original")
    new = engine_file("candidate")
    old_raw = (HERE / "original/ontology_guards.py").read_bytes()
    new_raw = (HERE / "candidate/ontology_guards.py").read_bytes()
    assert old_raw.replace(b"MAX_TASK_CONTEXT_PATHS = 12000\n", b"MAX_TASK_CONTEXT_PATHS = 16000\n") == new_raw
    assert (old.MAX_TASK_CONTEXT_PATHS, new.MAX_TASK_CONTEXT_PATHS) == (12000, 16000)
    assert old.MAX_BYTES == new.MAX_BYTES == 128 * 1024**2
    assert old.MAX_FILES == new.MAX_FILES == 10000
    base = working_context(old, {})
    refused = working_context(old, request)
    admitted = working_context(new, request)
    assert base["outcome"] == "accepted" and refused["code"] == "guard_resource_limit"
    assert admitted["outcome"] == "accepted" and admitted["visited"] == base["visited"] + 3
    assert base["task_paths"] == admitted["task_paths"]
    fixture = fixture_boundaries(new)
    tests = SCRIPTS.parent / "tests"
    sys.path.insert(0, str(tests))
    suite = unittest.defaultTestLoader.loadTestsFromName("test_guard_engine.GuardSnapshotCapacityTests")
    report = unittest.TextTestRunner(stream=sys.stderr, verbosity=1).run(suite)
    assert report.testsRun >= 2 and report.wasSuccessful()
    return {"status": "passed", "original_engine": ORIGINAL, "candidate_engine": CANDIDATE,
            "original_routine_context": base, "original_plan_update": refused, "candidate_plan_update": admitted,
            "fixture_boundaries": fixture, "existing_capacity_regressions_passed": report.testsRun,
            "ordinary_path_limit": new.MAX_FILES, "total_bytes_limit": new.MAX_BYTES,
            "plan_input_sha256": checksum(REQUEST.read_bytes())}


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
