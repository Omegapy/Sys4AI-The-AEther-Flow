from pathlib import Path
import signal
import subprocess
import tempfile
import unittest
from unittest.mock import patch
from support import *
from ontology_core import load_project, OntologyError
from ontology_build import WIKI_INTENT, WIKI_MANIFEST, compile_project, write_generated
from ontology_wiki import filename, render_wiki, validate_links
import ontology_build


class BuildTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.addCleanup(self.temp.cleanup)
        self.root=make_project(Path(self.temp.name)/"project")

    def test_rebuild_byte_equivalence_and_recovery_after_deleted_projection(self):
        first=compile_project(self.root)
        before={p:(self.root/p).read_bytes() for p in first["outputs"]}
        second=compile_project(self.root)
        self.assertEqual(first,second)
        for p in before:(self.root/p).unlink()
        compile_project(self.root)
        self.assertEqual(before,{p:(self.root/p).read_bytes() for p in before})

    def test_conflicting_and_unknown_generated_files_are_preserved(self):
        result=compile_project(self.root)
        target=self.root/next(iter(result["outputs"]))
        target.write_text("User edited content")
        with self.assertRaises(OntologyError):compile_project(self.root)
        self.assertEqual(target.read_text(),"User edited content")
        with self.assertRaises(OntologyError):write_generated(load_project(self.root),{"SPECS.md":b"bad"},operation="bad")

    def test_stale_source_blocks_build_before_output(self):
        add_records(self.root,[record("bound-artifact")]);(self.root/"SPECS.md").write_text("Changed")
        with self.assertRaises(OntologyError):compile_project(self.root)
        self.assertFalse((self.root/".sys4ai").exists())

    def test_write_failure_rolls_back_prior_outputs_without_success_manifest(self):
        p=load_project(self.root)
        original=ontology_build.atomic_write
        calls=[]
        def fail(root,path,data,expected):
            calls.append(path)
            if path.endswith("two.json"):raise OSError("Injected output write failure")
            return original(root,path,data,expected)
        with patch.object(ontology_build,"atomic_write",side_effect=fail):
            with self.assertRaises(OSError):write_generated(p,{".sys4ai/ontology/one.json":b"one",".sys4ai/ontology/two.json":b"two"},operation="failure")
        self.assertFalse((self.root/".sys4ai/ontology/one.json").exists())
        self.assertFalse((self.root/".sys4ai/ontology/manifests/failure.json").exists())


class WikiRecoveryTests(unittest.TestCase):
    STOP_AFTER_REPLACEMENT = """
import os
import signal
import sys

scripts, root, stop_path = sys.argv[1:]
sys.path.insert(0, scripts)
from ontology import main
import ontology_build

replace = ontology_build.atomic_write
def stop_after_replacement(root, path, data, expected):
    replace(root, path, data, expected)
    if path == stop_path:
        os.kill(os.getpid(), signal.SIGKILL)

ontology_build.atomic_write = stop_after_replacement
raise SystemExit(main(["--project-root", root, "build-wiki"]))
"""

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = make_project(Path(self.temp.name) / "project")
        self.page = "ONTOLOGY/WIKI/" + filename(project_id("article"))
        self.manifest = self.root / WIKI_MANIFEST
        self.intent = self.root / WIKI_INTENT

    def _cli(self, command):
        result = subprocess.run([sys.executable, "-B", str(PACKAGE / "scripts/ontology.py"),
                                 "--project-root", str(self.root), command],
                                capture_output=True, text=True, timeout=30)
        self.assertTrue(result.stdout, result.stderr)
        return result.returncode, json.loads(result.stdout)

    def _wiki(self):
        exit_code, result = self._cli("build-wiki")
        self.assertEqual(exit_code, 0, result)
        self.assertEqual(result["status"], "complete")
        return result

    def _stop_after(self, path):
        result = subprocess.run([sys.executable, "-I", "-B", "-c", self.STOP_AFTER_REPLACEMENT,
                                 str(PACKAGE / "scripts"), str(self.root), path],
                                capture_output=True, text=True, timeout=30)
        self.assertEqual(result.returncode, -signal.SIGKILL, (result.stdout, result.stderr))

    def _interrupt_new_page(self):
        before = self._wiki()
        add_records(self.root, [record("article")])
        self._stop_after(self.page)
        self.assertEqual(sha256(self.manifest), before["manifest"]["sha256"])
        intent = read_json(self.intent)
        self.assertEqual(intent["before_manifest_sha256"], before["manifest"]["sha256"])
        expected = render_wiki(self.root)
        page_no = sorted(expected).index(self.page)
        self.assertEqual(intent["output_digests"][page_no], [None, sha256(self.root / self.page)])
        self.assertEqual((self.root / self.page).read_bytes(), expected[self.page])
        return intent

    def _verify_readback_and_replay(self, result):
        manifest = read_json(self.manifest)
        self.assertEqual(result["manifest"]["sha256"], sha256(self.manifest))
        self.assertEqual(result["outputs"], manifest["outputs"])
        paths = [self.manifest, *(self.root / path for path in manifest["outputs"])]
        observed = {path: path.stat() for path in paths}
        rendered = {path: (self.root / path).read_bytes() for path in manifest["outputs"]}
        self.assertEqual({path: sha256(data) for path, data in rendered.items()}, manifest["outputs"])
        self.assertTrue(validate_links(self.root, rendered)["valid"])
        self.assertIn(project_id("article").encode(), rendered[self.page])
        self.assertFalse(self.intent.exists())
        self.assertEqual(self._wiki(), result)
        for path, attributes in observed.items():
            self.assertEqual(path.stat().st_ino, attributes.st_ino)
            self.assertEqual(path.stat().st_mtime_ns, attributes.st_mtime_ns)

    def test_resume_after_process_is_killed_before_manifest(self):
        intent = self._interrupt_new_page()
        _, health = self._cli("health")
        self.assertNotEqual(health["generated"]["build-wiki"]["status"], "current")
        result = self._wiki()
        self.assertEqual(result["manifest"]["sha256"], intent["manifest_sha256"])
        self.assertEqual(result["context"]["snapshot_sha256"], intent["snapshot_sha256"])
        self._verify_readback_and_replay(result)

    def test_third_state_edit_holds_and_preserves_pending_intent(self):
        self._interrupt_new_page()
        prior_manifest, accepted_intent = self.manifest.read_bytes(), self.intent.read_bytes()
        edited = self.root / self.page
        edited.write_text("An unrelated edit after interruption.")
        exit_code, result = self._cli("build-wiki")
        self.assertNotEqual(exit_code, 0)
        self.assertEqual(result["error"]["code"], "generated_conflict")
        self.assertEqual(result["error"]["path"], self.page)
        self.assertEqual(edited.read_text(), "An unrelated edit after interruption.")
        self.assertEqual(self.manifest.read_bytes(), prior_manifest)
        self.assertEqual(self.intent.read_bytes(), accepted_intent)

    def test_changed_inputs_hold_without_claiming_the_interrupted_build(self):
        self._interrupt_new_page()
        prior_manifest, accepted_intent = self.manifest.read_bytes(), self.intent.read_bytes()
        partial_page = (self.root / self.page).read_bytes()
        add_records(self.root, [record("unrelated-new-source")])
        exit_code, result = self._cli("build-wiki")
        self.assertNotEqual(exit_code, 0)
        self.assertEqual(result["error"]["code"], "wiki_inputs_changed")
        self.assertEqual(self.manifest.read_bytes(), prior_manifest)
        self.assertEqual(self.intent.read_bytes(), accepted_intent)
        self.assertEqual((self.root / self.page).read_bytes(), partial_page)
        self.assertFalse((self.root / "ONTOLOGY/WIKI" / filename(project_id("unrelated-new-source"))).exists())

    def test_identical_output_without_prior_ownership_remains_a_conflict(self):
        self._wiki()
        add_records(self.root, [record("article")])
        target = self.root / self.page
        expected = render_wiki(self.root)[self.page]
        target.write_bytes(expected)
        exit_code, result = self._cli("build-wiki")
        self.assertNotEqual(exit_code, 0)
        self.assertEqual(result["error"]["code"], "generated_conflict")
        self.assertEqual(result["error"]["path"], self.page)
        self.assertEqual(target.read_bytes(), expected)
        self.assertFalse(self.intent.exists())

    def test_intent_left_after_manifest_reuses_verified_receipt(self):
        self._wiki()
        add_records(self.root, [record("article")])
        self._stop_after(WIKI_MANIFEST)
        intent = read_json(self.intent)
        self.assertEqual(intent["manifest_sha256"], sha256(self.manifest))
        original = {path: (self.root / path).stat().st_ino for path in (WIKI_MANIFEST, self.page)}
        result = self._wiki()
        self.assertEqual(intent["manifest_sha256"], result["manifest"]["sha256"])
        for path, inode in original.items():
            self.assertEqual((self.root / path).stat().st_ino, inode)
        self._verify_readback_and_replay(result)


if __name__ == "__main__": unittest.main()
