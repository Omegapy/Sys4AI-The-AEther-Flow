"""Bounded candidate checks; every publication identity is an isolated fixture.

No installed root helper or canonical record is written. Existing family tests
retain their actual backend and assertions; only two affected families run.
"""
from pathlib import Path
import copy
import hashlib
import importlib.util
import inspect
import json
import os
import shutil
import sys
import tempfile
import textwrap
import unittest
from unittest.mock import patch

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[3]
STAGE = OUT / "isolated-delivery"
TMP = OUT / "tmp"
TMP.mkdir(exist_ok=True)
tempfile.tempdir = str(TMP)
os.environ["TMPDIR"] = str(TMP)
os.environ["SYS4AI_GUARD_INSTALLED_ROOT"] = str(STAGE)
os.environ["SYS4AI_STANDARDS_PYTHON"] = str(ROOT / ".venv-ontology-standards/bin/python")
sys.dont_write_bytecode = True
H = lambda raw: hashlib.sha256(raw).hexdigest()


def save(name, value):
    (OUT / name).write_text(json.dumps(value, indent=2, sort_keys=True) + "\n")


def prepare():
    for skill in ("ontology", "memory", "agent-task", "to-trd", "to-implementation-plan",
                  "manage-subagent-roles", "init-new-project", "curate", "collaborate"):
        shutil.copytree(ROOT / ".agents/skills" / skill, STAGE / ".agents/skills" / skill,
                        dirs_exist_ok=True, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    for name in ("ONTOLOGY-depo", "MEMORY-depo"):
        shutil.copytree(ROOT / "reference-assets" / name, STAGE / "reference-assets" / name,
                        dirs_exist_ok=True, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    (STAGE / "tools").mkdir(parents=True, exist_ok=True)
    shutil.copyfile(ROOT / "tools/template_update.py", STAGE / "tools/template_update.py")
    for row in json.loads((OUT / "candidate-manifest.json").read_text())["changes"]:
        shutil.copyfile(ROOT / row["candidate"], STAGE / row["path"])
    sys.path[:0] = [str(ROOT / ".agents/skills/ontology/tests"),
                    str(ROOT / ".agents/skills/memory/tests"),
                    str(ROOT / ".agents/skills/ontology/scripts")]


prepare()
import guard_support as gs
from support import bind_director
import test_guarded_dispatch as gd
import test_core as memory_fixtures


class CaptureRepairChecks(unittest.TestCase):
    observations = []

    def setUp(self):
        gs.preserve_imports(self)

    def fixture(self, *, original=False):
        temporary = tempfile.TemporaryDirectory(dir=TMP)
        self.addCleanup(temporary.cleanup)
        root = gs.project(Path(temporary.name) / "project")
        memory_fixtures.build_project(root)
        bind_director(root)
        if original:
            shutil.copyfile(ROOT / ".agents/skills/memory/scripts/memory_capture.py",
                            root / ".agents/skills/memory/scripts/memory_capture.py")
            gs.fixture_selection(root)
        for name in list(sys.modules):
            if name.startswith("memory_") or name == "basic_memory_adapter":
                del sys.modules[name]
        sys.path.insert(0, str(root / ".agents/skills/memory/scripts"))
        owner = gs.load(root / ".agents/skills/memory/scripts/memory_capture.py", "capture_candidate_owner")
        payload = memory_fixtures.make_payload(root, memory_fixtures.make_record(root))
        grant = memory_fixtures.make_grant(root, payload)
        return root, owner, payload, grant

    def observe(self, name, **details):
        self.observations.append({"case": name, "passed": True, **details})

    def test_original_reproduces_post_commit_stale(self):
        root, owner, payload, grant = self.fixture(original=True)
        with self.assertRaises(Exception) as rejected:
            owner.capture(root, payload, grant, "/root", trigger="work-completed")
        self.assertEqual(getattr(rejected.exception, "code", None), "guard_stale")
        note = root / payload["changes"][0]["path"]
        self.assertEqual(H(note.read_bytes()), payload["changes"][0]["reviewed_record_sha256"])
        journal = json.loads((root / ".sys4ai/memory/maintenance/transactions/MEMOP-fixture-0001.json").read_text())
        self.assertEqual(journal["state"], "prepared")
        self.observe("original-post-commit-stale", error="guard_stale", note_committed=True, journal_state="prepared")

    def test_candidate_nested_capture_completes_and_retry_preserves(self):
        root, owner, payload, grant = self.fixture()
        result = owner.capture(root, payload, grant, "/root", trigger="work-completed")
        self.assertEqual(result["status"], "captured")
        self.assertEqual(result["publication"]["state"], "complete")
        for receipt in (result, result["publication"]):
            self.assertEqual(receipt["ontology_guard"]["semantic_status"], "conformant")
            self.assertTrue(receipt["ontology_guard"]["lock_rechecked"])
        journal_path = root / result["publication"]["journal_path"]
        self.assertEqual(json.loads(journal_path.read_text())["state"], "complete")
        note = root / payload["changes"][0]["path"]
        self.assertEqual(H(note.read_bytes()), payload["changes"][0]["reviewed_record_sha256"])
        before = {p: (p.read_bytes(), p.stat().st_mtime_ns) for p in (note, journal_path, root / "memory.yaml")}
        repeated = owner.capture(root, payload, grant, "/root", trigger="work-completed")
        self.assertEqual(repeated["publication"]["operation_id"], result["publication"]["operation_id"])
        self.assertEqual(before, {p: (p.read_bytes(), p.stat().st_mtime_ns) for p in before})
        self.observe("nested-capture-and-retry", outer=result["ontology_guard"], inner=result["publication"]["ontology_guard"],
                     note_sha256=H(note.read_bytes()), journal_sha256=H(journal_path.read_bytes()), preserved_retry=True)

    def test_configuration_source_and_actor_fail_closed(self):
        for condition in ("config", "source", "actor"):
            with self.subTest(condition=condition):
                root, owner, payload, grant = self.fixture()
                import memory_recovery
                original = memory_recovery._ontology_checkpoint
                changed = []
                def inject(*, targets=True):
                    if targets and not changed and condition != "actor":
                        target = root / ("memory.yaml" if condition == "config" else "docs/design.md")
                        if condition == "config":
                            config = json.loads(target.read_text())
                            config["integration"]["automatic_capture"] = False
                            target.write_text(json.dumps(config))
                        else:
                            target.write_text("# Changed evidence\n")
                        changed.append(condition)
                    return original(targets=targets)
                with patch.object(memory_recovery, "_ontology_checkpoint", inject):
                    with self.assertRaises(Exception) as rejected:
                        owner.capture(root, payload, grant, "/root/child" if condition == "actor" else "/root", trigger="work-completed")
                self.assertFalse((root / payload["changes"][0]["path"]).exists())
                self.assertFalse(list((root / ".sys4ai/memory/maintenance/transactions").glob("*.json")))
                if condition != "actor": self.assertEqual(changed, [condition])
                self.observe("capture-" + condition + "-rejected", error=getattr(rejected.exception, "code", type(rejected.exception).__name__), no_note_or_journal=True)

    def test_set_capture_keeps_configuration_target_and_stale_check(self):
        root, owner, payload, grant = self.fixture()
        note_before = gs.canonical_snapshot(root, "MEMORY")
        original = json.loads((root / "memory.yaml").read_text())
        digest = H((root / "memory.yaml").read_bytes())
        result = owner.set_capture(root, False, digest)
        self.assertTrue(result["mutated"])
        self.assertEqual(result["ontology_guard"]["semantic_status"], "conformant")
        changed = json.loads((root / "memory.yaml").read_text())
        changed["integration"]["automatic_capture"] = True
        self.assertEqual(changed, original)
        self.assertEqual(note_before, gs.canonical_snapshot(root, "MEMORY"))
        before = (root / "memory.yaml").read_bytes()
        with self.assertRaises(Exception) as rejected:
            owner.set_capture(root, True, digest)
        self.assertEqual(getattr(rejected.exception, "code", None), "config_conflict")
        self.assertEqual(before, (root / "memory.yaml").read_bytes())
        self.observe("set-capture-distinct-target", receipt=result["ontology_guard"], stale_error="config_conflict", preserved_other_configuration=True)

    def test_awareness_and_compatibility_are_read_only_and_exact(self):
        temporary = tempfile.TemporaryDirectory(dir=TMP)
        self.addCleanup(temporary.cleanup)
        root = Path(temporary.name)
        for skill in ("agent-task", "curate", "collaborate", "manage-subagent-roles", "memory", "ontology"):
            shutil.copytree(STAGE / ".agents/skills" / skill, root / ".agents/skills" / skill)
        shutil.copyfile(ROOT / "curator.yaml", root / "curator.yaml")
        sys.path.insert(0, str(root / ".agents/skills/agent-task/scripts"))
        owner = gs.load(root / ".agents/skills/agent-task/scripts/task_state.py", "capture_task_owner")
        (root / "Tasks").mkdir()
        owner.write_index(root / "Tasks", [])
        before = memory_fixtures.snapshot(root)
        result = owner.curator_awareness(root, [".agents/skills/memory/scripts/memory_capture.py"])
        self.assertEqual(result, {"state": "clear", "notices": [], "model_calls": 0, "task_writes": 0, "new_work": False})
        self.assertEqual(before, memory_fixtures.snapshot(root))
        altered = root / ".agents/skills/curate/scripts/curator_confinement.py"
        saved = altered.read_bytes(); altered.write_bytes(saved + b"\n# unreviewed fixture\n")
        before = memory_fixtures.snapshot(root)
        rejected = owner.curator_awareness(root, [], required=True)
        self.assertEqual(rejected["state"], "blocked")
        self.assertEqual(rejected["code"], "curator_adapter_unavailable")
        self.assertEqual(before, memory_fixtures.snapshot(root)); altered.write_bytes(saved)
        sys.path.insert(0, str(root / ".agents/skills/collaborate/scripts"))
        collab = gs.load(root / ".agents/skills/collaborate/scripts/collaboration_task.py", "capture_collab_owner")
        self.assertEqual(collab.provider_profile(root)[0], "current")
        sys.path.insert(0, str(root / ".agents/skills/ontology/scripts"))
        app = gs.load(root / ".agents/skills/ontology/scripts/project_app_work.py", "capture_reader_owner")
        from types import SimpleNamespace
        reader = SimpleNamespace(root=root, package_root=root / ".agents/skills/ontology")
        for selected in ("task", "memory", "curate"):
            app.compatibility(reader, selected)
        task_path = root / ".agents/skills/agent-task/scripts/task_state.py"
        task_path.write_bytes(task_path.read_bytes() + b"\n# unreviewed fixture\n")
        with self.assertRaises(Exception): collab.provider_profile(root)
        with self.assertRaises(Exception): app.compatibility(reader, "task")
        self.observe("awareness-and-dependent-pins", awareness=result, changed_curator_rejected=rejected,
                     current_collaboration_profile=True, current_reader_profiles=["task", "memory", "curate"], changed_task_rejected=True)


class AffectedFamilies(gd.GuardedDispatchTests):
    observations = []
    @classmethod
    def tearDownClass(cls):
        save("affected-family-evidence.json", {"schema_version": 1, "status": "passed" if len(cls.observations) == 12 else "incomplete",
             "backend": "actual-selected-standards", "native_identity": "synthetic isolated fixture receipts",
             "observations": cls.observations, "scope": "Only memory and Task families changed; original six-case assertions retained."})


# Select affected families without weakening any original per-family assertion.
source = textwrap.dedent(inspect.getsource(gd.GuardedDispatchTests.test_actual_family_matrix))
old = '("trd", "memory", "task", "plan", "role", "template", "setup", "ontology")'
assert source.count(old) == 1
source = source.replace(old, '("memory", "task")')
namespace = dict(vars(gd)); exec(compile(source, str(OUT / "affected-family-test.py"), "exec"), namespace)
AffectedFamilies.test_actual_family_matrix = namespace["test_actual_family_matrix"]
(OUT / "affected-family-test.py").write_text(source)

if __name__ == "__main__":
    suite = unittest.TestSuite()
    suite.addTests(unittest.defaultTestLoader.loadTestsFromTestCase(CaptureRepairChecks))
    suite.addTest(AffectedFamilies("test_actual_family_matrix"))
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    save("focused-result.json", {"status": "passed" if result.wasSuccessful() else "failed", "tests_run": result.testsRun,
         "failures": len(result.failures), "errors": len(result.errors), "skips": len(result.skipped),
         "checks": CaptureRepairChecks.observations,
         "fixture_identity": "Synthetic isolated fixtures, not native authority or root publication evidence.",
         "runtime": "Disposable copy of existing selected certified runtime; no installation or network.",
         "family_test_source_sha256": H((ROOT / ".agents/skills/ontology/tests/test_guarded_dispatch.py").read_bytes())})
    raise SystemExit(0 if result.wasSuccessful() else 1)
