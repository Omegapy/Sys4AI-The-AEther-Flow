"""One focused assertion of selected research roots and retained confinement."""
import copy
import json
from pathlib import Path
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / ".agents/skills/memory/scripts"))
from memory_core import validate_config
from memory_paths import MemoryError, corpus_allowed, iter_corpus, safe_path


class ResearchRoots(unittest.TestCase):
    def test_selected_roots_and_boundaries(self):
        selected = json.loads((ROOT / "Verification/aether-initialization/qualification-manager/memory.yaml.preparation-candidate").read_text())
        validate_config(selected)
        paths = [p.relative_to(ROOT).as_posix() for p in iter_corpus(ROOT, selected)]
        manuscripts = [p for p in selected["corpus"]["include"] if p.startswith("aether-flow-ontology/")]
        self.assertEqual(len(manuscripts), 9)
        self.assertTrue(set(manuscripts) <= set(paths))
        for path in ("Research/.env", "Research/credentials/data.tex", "Research/Projects/child/paper.tex", "Research/reference-assets/data.tex"):
            self.assertFalse(corpus_allowed(path, selected))
        invalid = copy.deepcopy(selected)
        invalid["corpus"]["include"] = ["Verification/**/*.tex"]
        with self.assertRaises(MemoryError):
            validate_config(invalid)
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp).resolve()
            (root / "Research").mkdir()
            (root / "Research/paper.tex").write_text("Selected source")
            self.assertEqual([p.relative_to(root).as_posix() for p in iter_corpus(root, selected)], ["Research/paper.tex"])
            with self.assertRaises(MemoryError):
                safe_path(root, "research/paper.tex")
            (root / "Research/alias.tex").symlink_to(root / "Research/paper.tex")
            with self.assertRaises(MemoryError):
                list(iter_corpus(root, selected))


if __name__ == "__main__":
    unittest.main()
