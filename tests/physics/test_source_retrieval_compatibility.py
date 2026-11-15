"""Verify the project's current native corpus and retained path boundaries."""
import copy
from pathlib import Path
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / ".agents/skills/memory/scripts"))
from basic_memory_projection import implementation_inputs
from memory_core import load_config, validate_config
from memory_normalization import normalize_document
from memory_paths import MemoryError, corpus_allowed, iter_corpus, safe_path

PILOT = "aether-flow-ontology/lean/AEtherFlow/GRBenchmark/RestSpace.lean"
PAPER = "aether-flow-ontology/publication/aether_flow_ontology.typ"
ORIGINAL = "aether-flow-ontology/aether_flow_ontology.tex"


class ResearchRoots(unittest.TestCase):
    def test_selected_native_roots_and_boundaries(self):
        selected = load_config(ROOT)
        paths = {p.relative_to(ROOT).as_posix() for p in iter_corpus(ROOT, selected)}
        papers = {p for p in selected["corpus"]["include"]
                  if p.startswith("aether-flow-ontology/publication/aether_flow_") and p.endswith(".typ")}
        self.assertEqual(len(papers), 9)
        self.assertTrue(papers | {PILOT} <= paths)
        self.assertFalse(any(path.lower().endswith(".tex") for path in paths))
        self.assertNotIn("memory_normalize_tex.py", implementation_inputs(selected))
        excludes = (
            "Research/.env", "Research/credentials/notes.typ", "Research/Projects/child/paper.typ",
            "Research/reference-assets/paper.typ", "aether-flow-ontology/lean/.lake/vendor.lean",
            "Research/Problems/sealed/paper.typ", "Research/Problems/staging/paper.typ",
        )
        invalid = copy.deepcopy(selected)
        invalid["corpus"]["include"] = ["Verification/**/*.typ"]
        with self.assertRaises(MemoryError):
            validate_config(invalid)
        unsafe = copy.deepcopy(selected)
        unsafe["corpus"]["include"].extend([*excludes, ORIGINAL])
        for path in (*excludes, ORIGINAL):
            self.assertFalse(corpus_allowed(path, unsafe))

    def test_passive_previews_and_no_follow(self):
        selected = load_config(ROOT)
        selected["corpus"]["include"] = [PILOT, PAPER, ORIGINAL]
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary).resolve()
            fixtures = {PILOT: "theorem fixture : True := trivial\n",
                        PAPER: "= Paper\nScoped native text.\n", ORIGINAL: "Historical TeX\n"}
            for relative, value in fixtures.items():
                path = root / relative
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(value)
            self.assertEqual({p.relative_to(root).as_posix() for p in iter_corpus(root, selected)}, {PILOT, PAPER})
            for path, kind in ((PILOT, "lean"), (PAPER, "typ")):
                result = normalize_document(root, path, selected)
                self.assertEqual((result["format"], result["applicability"]), (kind, "unverified"))
                self.assertEqual(result["source_identity"], path)
                self.assertEqual(result["segments"][0]["line"], 1)
            with self.assertRaises(MemoryError):
                normalize_document(root, ORIGINAL, selected)
            with self.assertRaises(MemoryError):
                safe_path(root, PAPER.replace("/publication/", "/Publication/"))
            leaf = root / PAPER
            leaf.unlink()
            leaf.symlink_to(root / ORIGINAL)
            with self.assertRaises(MemoryError):
                list(iter_corpus(root, selected))


if __name__ == "__main__":
    unittest.main()
