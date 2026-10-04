"""Index integrity, stale inputs and no implicit rebuild at public read boundaries."""
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from support import add_records, make_project, record, write_json
from ontology_core import OntologyError, canonical_bytes, load_project, read_json, sha256
from ontology_semantic import INDEX, PACKAGE, _corpus, build_index, load_index


class SemanticIndexTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = make_project(Path(self.temp.name) / "project")
        write_json(self.root / "ontology-advanced.yaml", {"schema_version": 1, "extensions": [], "limits": {},
                   "profiles": {"semantic": {"enabled": True, "python": ".venv-ontology-semantic/bin/python",
                                             "model_manifest": ".sys4ai/ontology/semantic/model.json"}}})
        self.model = {"dimension": 384, "revision": "unit-fixture"}
        self.runtime = {"model": self.model, "packages": {"fastembed": "0.8.0"},
                        "worker_sha256": sha256(PACKAGE / "scripts/ontology_semantic_worker.py"),
                        "requirements_sha256": sha256(PACKAGE / "requirements-semantic.txt"),
                        "truncated_inputs": [], "offline": True}

    def tearDown(self):
        self.temp.cleanup()

    def build(self, side_effect=None):
        def embed(root, texts, **kwargs):
            if side_effect: side_effect()
            return [[1.0] + [0.0]*383 for text in texts], self.runtime
        with patch("ontology_semantic._embed", side_effect=embed):
            return build_index(self.root)

    def test_explicit_build_and_read_does_not_rebuild(self):
        self.assertEqual(self.build()["status"], "built")
        raw = (self.root / INDEX).read_bytes()
        with patch("ontology_semantic.model_context", return_value=self.model), \
             patch("ontology_semantic.backend_versions", return_value=self.runtime["packages"]), \
             patch("ontology_semantic._embed", side_effect=AssertionError("Index read must not embed")):
            self.assertTrue(load_index(load_project(self.root))["rows"])
        self.assertEqual(raw, (self.root / INDEX).read_bytes())

    def test_compact_complete_matrix_preserves_every_value_within_existing_bound(self):
        existing, _ = _corpus(load_project(self.root))
        add_records(self.root, [record("definition-" + str(i)) for i in range(193 - len(existing))])
        rows, documents = _corpus(load_project(self.root))
        vectors = [[(i * 384 + j - 37056) / 74113 for j in range(384)] for i in range(len(rows))]
        with patch("ontology_semantic._embed", return_value=(vectors, self.runtime)):
            result = build_index(self.root)
        raw = (self.root / INDEX).read_bytes()
        with patch("ontology_semantic.model_context", return_value=self.model), \
             patch("ontology_semantic.backend_versions", return_value=self.runtime["packages"]):
            value = load_index(load_project(self.root))
        self.assertEqual(result["records"], 193)
        self.assertGreater(len(canonical_bytes(value)), 2_000_000)
        self.assertLessEqual(len(raw), 2_000_000)
        self.assertEqual(result["sha256"], sha256(raw))
        self.assertEqual(value["rows"], rows)
        self.assertEqual(value["documents"], documents)
        self.assertEqual(value["vectors"], vectors)
        self.assertTrue(all(x.hex() == y.hex() for a, b in zip(vectors, value["vectors"]) for x, y in zip(a, b)))

    def test_old_pretty_index_reads_and_rebuilds_with_exact_byte_digest(self):
        self.build()
        original = read_json(self.root / INDEX)
        write_json(self.root / INDEX, original)
        with patch("ontology_semantic.model_context", return_value=self.model), \
             patch("ontology_semantic.backend_versions", return_value=self.runtime["packages"]):
            self.assertEqual(load_index(load_project(self.root)), original)
        rebuilt = self.build()
        self.assertEqual(read_json(self.root / INDEX), original)
        self.assertEqual(rebuilt["sha256"], sha256(self.root / INDEX))

    def test_compact_oversize_matrix_preserves_previous_index(self):
        self.build()
        original = (self.root / INDEX).read_bytes()
        existing, _ = _corpus(load_project(self.root))
        add_records(self.root, [record("definition-" + str(i)) for i in range(300 - len(existing))])
        rows, _ = _corpus(load_project(self.root))
        vectors = [[0.12345678901234567] * 384 for _ in rows]
        with patch("ontology_semantic._embed", return_value=(vectors, self.runtime)):
            with self.assertRaises(OntologyError) as oversized:
                build_index(self.root)
        self.assertEqual(oversized.exception.code, "embedding_limit")
        self.assertIn("2 MB", str(oversized.exception))
        self.assertEqual((self.root / INDEX).read_bytes(), original)

    def test_changed_profile_is_stale_and_saved_matrix_is_preserved(self):
        self.build(); raw = (self.root / INDEX).read_bytes()
        cfg = read_json(self.root / "ontology-advanced.yaml")
        cfg["limits"] = {"query_seconds": 5}
        write_json(self.root / "ontology-advanced.yaml", cfg)
        with self.assertRaises(OntologyError) as stale:
            load_index(load_project(self.root))
        self.assertEqual(stale.exception.code, "stale_semantic_index")
        self.assertEqual(raw, (self.root / INDEX).read_bytes())

    def test_changed_inputs_during_build_do_not_publish(self):
        def change():
            cfg = read_json(self.root / "ontology.yaml")
            cfg["project"]["purpose"] = "Changed after source selection."
            write_json(self.root / "ontology.yaml", cfg)
        with self.assertRaises(OntologyError) as stale:
            self.build(change)
        self.assertEqual(stale.exception.code, "source_changed")
        self.assertFalse((self.root / INDEX).exists())

    def test_forged_or_nonfinite_vectors_are_rejected(self):
        self.build()
        value = read_json(self.root / INDEX)
        value["vectors"][0] = [0.1]
        write_json(self.root / INDEX, value)
        with patch("ontology_semantic.model_context", return_value=self.model), \
             patch("ontology_semantic.backend_versions", return_value=self.runtime["packages"]):
            with self.assertRaises(OntologyError) as invalid:
                load_index(load_project(self.root))
        self.assertEqual(invalid.exception.code, "invalid_semantic_index")


if __name__ == "__main__":
    unittest.main()
