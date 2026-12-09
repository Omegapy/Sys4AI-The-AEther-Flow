"""The wiki readback reopens a record that the ontology owner's read byte cap drops.

Owner fixtures here are synthetic; they claim no actual run.
"""
import json
from pathlib import Path
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))
import test_project_commit  # noqa: E402,F401  (puts the coordinator scripts on sys.path)
import project_commit_owners as owners  # noqa: E402
from project_commit_git import Hold, digest  # noqa: E402

ID = "urn:sys4ai:ontology:project:fixture:large-record"


class WikiReadbackTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(prefix="wiki-readback-")
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.repo = SimpleNamespace(root=self.root)
        self.write("docs/source.md", "Primary evidence.\n")
        self.source = {"path": "docs/source.md", "sha256": digest(b"Primary evidence.\n"), "locator": "line:1"}
        self.record = {"@id": ID, "definition": "A large fixture record.", "scope_note": "Fixture limits apply.",
                       "sources": [self.source]}
        self.write("ontology.yaml", json.dumps({"project_files": ["p.jsonld"], "binding_files": ["b.jsonld"]}))
        self.write("p.jsonld", json.dumps({"@graph": [self.record]}))
        self.write("b.jsonld", json.dumps({"@graph": [{"@id": "urn:binding", "subject": ID}]}))
        self.page = f"ONTOLOGY/WIKI/large-record-{digest(ID.encode())[:12]}.md"
        self.write(self.page, "\n".join([ID, self.record["definition"], self.record["scope_note"],
                                         self.source["path"], self.source["locator"], self.source["sha256"]]) + "\n")

    def write(self, path, text):
        target = self.root / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text)

    def read(self, result):
        with patch.object(owners, "owner", return_value=result):
            return owners.wiki_page(self.repo, ID)

    def capped(self, available=1):
        return {"status": "ok", "results": [],
                "truncation": {"truncated": True, "available_results": available, "returned_results": 0}}

    def test_a_capped_record_is_reopened_from_the_canonical_files(self):
        path, data = self.read(self.capped())
        self.assertEqual(path, self.page)
        self.assertIn(self.record["definition"], data)

    def test_a_stale_source_still_holds_the_page(self):
        self.write("docs/source.md", "Changed evidence.\n")
        with self.assertRaises(Hold) as held:
            self.read(self.capped())
        self.assertEqual(held.exception.result["code"], "wiki_source_pending")

    def test_other_read_outcomes_keep_their_refusal(self):
        for result in ({"status": "no_match", "results": [], "truncation": {"truncated": False, "available_results": 0}},
                       self.capped(available=2)):
            with self.subTest(result=result["status"]), self.assertRaises(Hold) as held:
                self.read(result)
            self.assertEqual(held.exception.result["code"], "ontology_lookup_pending")

    def test_a_capped_id_missing_from_the_canonical_files_is_refused(self):
        self.write("p.jsonld", json.dumps({"@graph": []}))
        with self.assertRaises(Hold) as held:
            self.read(self.capped())
        self.assertEqual(held.exception.result["code"], "ontology_lookup_pending")


if __name__ == "__main__":
    unittest.main()
