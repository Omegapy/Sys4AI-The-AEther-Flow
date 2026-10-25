"""Focused Project-app identity, provenance, permission and adapter checks."""
from pathlib import Path
import hashlib
import base64
import json
import os
import sys
import tempfile
import unittest
from unittest.mock import patch

PACKAGE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PACKAGE / "scripts"))
from project_app_core import ProjectReader
from project_app_sources import AppError, read_bytes
from project_app_work import compatibility, detail, owner_read


class ProjectAppReaders(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name).resolve()
        self.put("project.json", {"project_id": "sample-project", "project_name": "Sample project", "purpose": "Read local research", "relative_path": "."})
        (self.root / "README.md").write_text("# Sample project\nA local research project.\n")
        digest = hashlib.sha256((self.root / "README.md").read_bytes()).hexdigest()
        section = {"text": "A local research project.", "sources": [{"path": "README.md", "sha256": digest}],
                   "reviewed_sha256": hashlib.sha256(b"A local research project.").hexdigest(), "reviewed_at": "2026-09-29T00:00:00Z"}
        self.config = {"schema_version": 1, "project_id": "sample-project", "home": {"purpose": section, "scope": section, "audience": section, "sections": []},
                       "documents": [{"title": "Project overview", "path": "README.md"}], "start_here": {"label": "Read the overview", "path": "README.md"}}
        self.put("project-app.json", self.config)
        self.reader = ProjectReader(self.root, PACKAGE)

    def tearDown(self):
        self.temp.cleanup()

    def put(self, name, value):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(value))

    def test_child_identity_provenance_revocation_and_preservation(self):
        before = {p.name: p.read_bytes() for p in self.root.iterdir()}
        first = self.reader.read("home")
        self.assertEqual(first["identity"]["id"], "sample-project")
        self.assertEqual(first["content"]["purpose"]["status"], "reviewed")
        second = self.reader.read("home")
        for key in ("purpose", "scope", "audience"):
            self.assertEqual(first["content"][key]["text"], second["content"][key]["text"])
            self.assertEqual(first["content"][key]["reviewed_sha256"], second["content"][key]["reviewed_sha256"])
        self.assertEqual(before, {p.name: p.read_bytes() for p in self.root.iterdir()})
        handle = first["content"]["documents"][0]["source_id"]
        self.assertIn("local research", self.reader.read("source", {"source_id": handle})["text"])
        (self.root / "README.md").write_text("Changed source content.")
        self.assertEqual(self.reader.read("home")["content"]["purpose"]["status"], "review_needed")
        self.config["documents"] = []
        self.config["start_here"] = None
        self.put("project-app.json", self.config)
        revoked = self.reader.read("home")
        self.assertEqual(revoked["content"]["purpose"]["status"], "withheld")
        self.assertNotIn("A local research project", json.dumps(revoked))
        self.assertEqual(self.reader.read("source", {"source_id": handle})["status"], "unavailable")

    def test_optional_identity_failure_is_local_and_primary_change_revokes(self):
        self.put("ontology.yaml", {"project": {"id": "another-project", "root": "."}})
        self.assertEqual(self.reader.read("context")["status"], "ready")
        self.assertEqual(self.reader.read("knowledge")["status"], "unavailable")
        self.put("project.json", {"project_id": "changed", "project_name": "Changed"})
        self.assertEqual(self.reader.read("home")["issues"], ["identity_changed"])

    def test_no_path_traversal_symlink_hardlink_or_unknown_owner_execution(self):
        for path in ("../README.md", "/etc/passwd"):
            with self.assertRaises(AppError):
                read_bytes(self.root, path)
        os.symlink(self.root / "README.md", self.root / "alias.md")
        with self.assertRaises(AppError):
            read_bytes(self.root, "alias.md")
        os.link(self.root / "README.md", self.root / "hardlink.md")
        with self.assertRaises(AppError):
            read_bytes(self.root, "README.md")
        script = self.root / ".agents/skills/agent-task/scripts/task_state.py"
        script.parent.mkdir(parents=True)
        script.write_text("raise RuntimeError('MUST NOT EXECUTE')")
        with self.assertRaises(AppError):
            compatibility(self.reader, "task")
        self.assertFalse((self.root / "MUST NOT EXECUTE").exists())

    def test_public_task_projection_omits_native_material(self):
        identifier = "TASK-20260929-12345678"
        packet = {"continuation": {"task_id": identifier, "revision": 2, "description": "Build a reader", "status": "active", "current_summary": "Reader prepared", "definition_of_done": ["Read Home"], "relevant_files": [], "private_native_material": "DO_NOT_RETURN", "collaboration": {"count": 777}}}
        last_response = {"response_id": "RESP-0002", "sequence": 2, "created_at": "2026-09-29T00:00:00Z", "path": "responses/Task-Response-0002-2026-09-29T00-00-00Z.md", "supersedes_response_id": "RESP-0001", "authority_basis": "DO_NOT_RETURN", "native_count": 777}
        packet['continuation'].update(name='Build reader', last_response=last_response,
            sha256='a' * 64, canonical_bytes=2200000,
            canonical_state_path=str(self.root / 'Tasks/Task-build-reader-2026-09-29--12345678/task.json'))
        def owner(*args):
            self.assertEqual(args[2], 'continue')
            return packet
        with patch("project_app_work.owner_read", side_effect=owner):
            result = detail(self.reader, identifier)
        serialized = json.dumps(result)
        self.assertNotIn("DO_NOT_RETURN", serialized)
        self.assertNotIn("777", serialized)
        self.assertEqual(result["item"]["criteria"], ["Read Home"])
        history = result["item"]["history"]
        self.assertEqual(len(history), 1)
        self.assertEqual(history[0]["response_id"], "RESP-0002")
        self.assertEqual(history[0]["sequence"], 2)
        self.assertEqual(history[0]["created_at"], "2026-09-29T00:00:00Z")
        self.assertEqual(history[0]["supersedes_response_id"], "RESP-0001")
        self.assertEqual(history[0]["recorded_path"], last_response["path"])
        self.assertIn("Earlier responses", history[0]["coverage"])
        plan_history = [{"revision": n, "action_id": "EDIT", "timestamp": "2026-09-29T00:00:00Z", "status_before": None, "status_after": "draft", "summary": "Recorded change", "authority_basis": "DO_NOT_RETURN", "affected_ids": ["DO_NOT_RETURN"], "native_count": 777} for n in range(1, 15)]
        with patch("project_app_work.owner_read", return_value={"data": {"canonical": {"history": plan_history}}}):
            planned = detail(self.reader, "PLAN-20260929-12345678")
        self.assertEqual([row["revision"] for row in planned["item"]["history"][1:]], list(range(3, 15)))
        self.assertIn("Earlier entries may be omitted", planned["item"]["history"][0]["coverage"])
        self.assertNotIn("DO_NOT_RETURN", json.dumps(planned))
        self.assertNotIn("777", json.dumps(planned))
        with patch("project_app_work.owner_read", return_value={"document": {}}):
            requirements = detail(self.reader, "TRD-20260929-12345678")
        self.assertIn("unavailable through the supported TRD show route", requirements["item"]["history"][0])

    def test_permission_change_during_read_discards_result(self):
        def changed():
            self.config["documents"] = []
            self.config["start_here"] = None
            self.put("project-app.json", self.config)
            return {"status": "ready", "content": {"text": "DO_NOT_RETURN"}}
        with patch.object(self.reader, "home", side_effect=changed):
            result = self.reader.read("home")
        self.assertEqual(result["issues"], ["permissions_changed"])
        self.assertNotIn("DO_NOT_RETURN", json.dumps(result))

    def test_selected_tex_pdf_chunks_and_revocation(self):
        source = PACKAGE.parents[2] / "aether-flow-ontology/aether_flow_ontology.pdf"
        raw = source.read_bytes()
        (self.root / "docs").mkdir()
        (self.root / "docs/paper.pdf").write_bytes(raw)
        (self.root / "docs/paper.tex").write_text(r"\section{Source assumptions}")
        self.config["documents"] += [{"title": "Historical PDF", "path": "docs/paper.pdf"},
                                     {"title": "Editable source", "path": "docs/paper.tex"}]
        self.put("project-app.json", self.config)
        docs = self.reader.documents(self.reader.config())
        self.assertEqual(self.reader.read("source", {"source_id": docs[2]["source_id"]})["text"], r"\section{Source assumptions}")
        handle, recovered = docs[1]["source_id"], bytearray()
        first = self.reader.read("source", {"source_id": handle})
        while handle:
            result = self.reader.read("source", {"source_id": handle})
            self.assertEqual(result["status"], "ready")
            self.assertEqual(result["metadata"]["offset"], len(recovered))
            self.assertEqual(result["sha256"], hashlib.sha256(raw).hexdigest())
            self.assertLessEqual(len(json.dumps(result).encode()), 65536)
            recovered.extend(base64.b64decode(result["metadata"]["data_base64"], validate=True))
            handle = result["metadata"]["next_source_id"]
        self.assertEqual(bytes(recovered), raw)
        continuation = first["metadata"]["next_source_id"]
        self.assertIsNotNone(continuation)
        (self.root / "docs/paper.pdf").write_bytes(raw + b"\n")
        self.assertEqual(self.reader.read("source", {"source_id": continuation})["issues"], ["source_changed"])
        (self.root / "docs/paper.pdf").write_bytes(raw)
        self.config["documents"] = self.config["documents"][:1]
        self.put("project-app.json", self.config)
        self.assertEqual(self.reader.read("source", {"source_id": continuation})["issues"], ["source_unavailable"])

    def test_real_memory_owner_exact_read_and_corpus_revocation(self):
        depot = PACKAGE.parents[2]
        manifest = json.loads((PACKAGE / "assets/project-app/owner-compatibility.json").read_text())
        for path, digest in manifest["owners"]["memory"]["files"].items():
            raw = (depot / path).read_bytes()
            self.assertEqual(hashlib.sha256(raw).hexdigest(), digest)
            dest = self.root / path
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(raw)
        sys.path.insert(0, str(depot / ".agents/skills/memory/scripts"))
        from memory_core import default_config
        config = default_config("sample-project", "Sample project")
        config["project"] = {"id": "sample-project", "name": "Sample project", "root": "."}
        self.put("memory.yaml", config)
        identifier = "MEM-20260929-12345678"
        timestamp = "2026-09-29T00:00:00Z"
        meta = {"schema_version": 1, "id": identifier, "project_id": "sample-project", "type": "lesson", "title": "A saved fixture finding", "state": "active",
                "created": timestamp, "modified": timestamp, "claim": {"level": "performed_work", "summary": "A fixture source was inspected."}, "applicability": ["This synthetic fixture"],
                "limitations": [], "confidence": "high", "sources": [{"path": "README.md", "sha256": hashlib.sha256((self.root / "README.md").read_bytes()).hexdigest(), "locator": "section:Sample project", "kind": "source"}],
                "origin": {"task_id": None, "task_path": None, "execution_id": None, "generation": None, "role": None}, "lifecycle": {"supersedes": [], "superseded_by": None, "reason": None},
                "publication": {"actor_id": "/fixture", "actor_kind": "director", "operation_id": "fixture-publication", "approved_at": timestamp}}
        folder = self.root / "MEMORY"
        folder.mkdir()
        record = folder / (identifier + ".md")
        record.write_text("---\n" + json.dumps(meta) + "\n---\nA saved fixture finding.\n")
        (self.root / "docs").mkdir()
        for index in range(16):
            (self.root / f"docs/match-{index}.md").write_text("fixture " * 30)
        mixed = owner_read(self.reader, "memory", "search", "fixture")
        self.assertEqual(len(mixed["results"]), 15)
        self.assertTrue(all(row["kind"] == "source" for row in mixed["results"]))
        selected = self.reader.read("memory", {"query": "fixture"})
        self.assertEqual(selected["status"], "ready", selected)
        self.assertEqual(len(selected["items"]), 1, selected)
        selected_handle = selected["items"][0]["source"]["source_id"]
        self.assertEqual(self.reader.read("source", {"source_id": selected_handle})["text"], "A saved fixture finding.\n")
        result = self.reader.read("memory", {"query": identifier})
        self.assertEqual(len(result.get("items", [])), 1, result)
        handle = result["items"][0]["source"]["source_id"]
        opened = self.reader.read("source", {"source_id": handle})
        self.assertEqual(opened["status"], "ready", opened)
        self.assertEqual(opened["metadata"]["applicability"], ["This synthetic fixture"])
        self.assertEqual(opened["metadata"]["state"], "active")
        self.assertTrue(opened["evidence"]["sources"])
        record.unlink()
        self.assertEqual(self.reader.read("source", {"source_id": handle})["status"], "unavailable")

    def test_isolated_pdf_requires_current_completed_producer_receipt(self):
        import pymupdf
        depot = PACKAGE.parents[2]
        manifest = json.loads((PACKAGE / "assets/project-app/owner-compatibility.json").read_text())
        for path, digest in manifest["owners"]["memory"]["files"].items():
            raw = (depot / path).read_bytes()
            self.assertEqual(hashlib.sha256(raw).hexdigest(), digest)
            target = self.root / path
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(raw)
        sys.path.insert(0, str(depot / ".agents/skills/memory/scripts"))
        from memory_core import default_config
        from memory_normalization import build_normalized
        config = default_config("sample-project", "Sample project")
        self.put("memory.yaml", config)
        (self.root / "MEMORY").mkdir()
        (self.root / "research").mkdir()
        source = self.root / "research/audit.pdf"
        with pymupdf.open() as document:
            document.new_page().insert_text((72, 72), "NORMALIZED-PDF-SENTINEL")
            document.save(source)
        (self.root / "research/audit.tex").write_text(r"\section{Audit} TEX-SENTINEL")
        self.assertTrue(owner_read(self.reader, "memory", "search", "TEX-SENTINEL")["results"])
        self.assertFalse(owner_read(self.reader, "memory", "search", "NORMALIZED-PDF-SENTINEL")["results"])
        products = build_normalized(self.root, config)
        self.assertFalse(owner_read(self.reader, "memory", "search", "NORMALIZED-PDF-SENTINEL")["results"])
        # Synthetic receipt tests the read contract, not actual owner authority.
        receipt = {"schema_version": 1, "operation": "reindex", "status": "complete", "project_id": "sample-project",
                   "payload": {"config_sha256": hashlib.sha256((self.root / "memory.yaml").read_bytes()).hexdigest()},
                   "normalization": products}
        receipt_path = config["state"]["maintenance"] + "/backend-fixture.json"
        self.put(receipt_path, receipt)
        def files():
            return {str(p.relative_to(self.root)): (hashlib.sha256(p.read_bytes()).hexdigest(), p.stat().st_mtime_ns)
                    for p in self.root.rglob("*") if p.is_file()}
        before = files()
        result = owner_read(self.reader, "memory", "search", "NORMALIZED-PDF-SENTINEL")
        self.assertEqual(len(result["results"]), 1, result)
        self.assertEqual(result["results"][0]["locator"], "research/audit.pdf#page=1")
        self.assertEqual(before, files())
        product = next(p for p in products["products"] if p["source_path"] == "research/audit.pdf")
        cached_path = self.root / product["path"]
        original = cached_path.read_bytes()
        cached_path.write_bytes(original.replace(b"NORMALIZED-PDF-SENTINEL", b"TAMPERED-PDF-SENTINEL"))
        self.assertFalse(owner_read(self.reader, "memory", "search", "TAMPERED-PDF-SENTINEL")["results"])
        cached_path.write_bytes(original)
        cached = json.loads(original)
        cached["document"]["producer"]["project_id"] = "wrong-project"
        self.put(product["path"], cached)
        self.assertFalse(owner_read(self.reader, "memory", "search", "NORMALIZED-PDF-SENTINEL")["results"])
        cached_path.write_bytes(original)
        original_source = source.read_bytes()
        source.write_bytes(original_source + b"\n")
        self.assertFalse(owner_read(self.reader, "memory", "search", "NORMALIZED-PDF-SENTINEL")["results"])
        source.write_bytes(original_source)
        config["corpus"]["exclude"].append("research/audit.pdf")
        self.put("memory.yaml", config)
        self.assertFalse(owner_read(self.reader, "memory", "search", "NORMALIZED-PDF-SENTINEL")["results"])


if __name__ == "__main__":
    unittest.main()
