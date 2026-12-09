"""Documentation stage lint: changed agent Markdown is linted at its commit, and nothing is written."""
import hashlib
import json
from pathlib import Path
import shutil
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from test_project_commit_documentation_job import JobTests, PROJECT  # noqa: E402

GROWN = "# Agents\n\n" + "Run the check and record every result in the shared log before you stop. " * 6 + "\n"
BUDGET = {"basis": "accepted", "utf8-bytes/4": 8, "o200k_base": 8}


class StageLint(JobTests):
    def setUp(self):
        super().setUp()
        (self.root / "tools/agent_markdown.py").write_bytes((PROJECT / "tools/agent_markdown.py").read_bytes())
        shutil.copytree(PROJECT / ".agents/skills/curate/scripts", self.root / ".agents/skills/curate/scripts",
                        ignore=shutil.ignore_patterns("__pycache__"))
        self.direct_commit({"agent-markdown-budgets.json": json.dumps({"schema_version": 1, "files": {
            "AGENTS.md": BUDGET}}), "README.md": "# Fixture\n\nSee `tools/thing.py`.\n",
            "tools/thing.py": "VALUE = 1\n"}, message="lint tool and budgets")
        self.assertEqual(self.call("next-documentation")["status"], "documentation_not_needed")

    def files(self):
        return {p.relative_to(self.root).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
                for p in sorted(self.root.rglob("*")) if p.is_file() and ".git" not in p.relative_to(self.root).parts}

    def test_file_grown_past_its_budget_is_reported(self):
        source = self.direct_commit({"AGENTS.md": GROWN})
        before, index = self.files(), self.git("ls-files", "--stage")
        job = self.call("next-documentation", status="documentation_reserved")
        self.assertEqual(job["source"], source)
        lint = job["lint"]
        self.assertEqual((lint["state"], lint["over_budget"], lint["without_budget"]),
                         ("over_budget", ["AGENTS.md"], []))
        report = json.loads(Path(lint["file"]).read_text())
        self.assertEqual(report["commit"], source)
        self.assertEqual(report["files"][0]["sha256"], hashlib.sha256(GROWN.encode()).hexdigest())
        self.assertGreater(report["files"][0]["tokens"], 8)
        self.assertEqual(Path(lint["file"]).parent, Path(job["packet_file"]).parent)
        self.assertEqual(self.call("status")["documentation"]["lint"]["over_budget"], ["AGENTS.md"])
        # The lint changes no project file and no index entry.
        self.assertEqual((self.files(), self.git("ls-files", "--stage")), (before, index))
        self.assertEqual(self.git("status", "--porcelain"), "")

    def test_lint_reads_the_commit_not_the_working_tree(self):
        self.direct_commit({"AGENTS.md": "# Agents\n\nRun it.\n"})
        self.write("AGENTS.md", GROWN)
        lint = self.call("next-documentation", status="documentation_reserved")["lint"]
        self.assertEqual((lint["state"], lint["over_budget"]), ("within_budget", []))

    def test_no_lint_without_changed_agent_markdown(self):
        research = self.direct_commit({"Research/note.md": "# Note\n\nMore research.\n"})
        value = self.call("next-documentation", status="documentation_not_needed")
        self.assertEqual((value["source"], value["class"], "lint" in value), (research, "empty", False))
        # A job with work but no changed agent Markdown runs no lint either.
        self.direct_commit({"tools/thing.py": "VALUE = 2\n"})
        job = self.call("next-documentation", status="documentation_reserved")
        self.assertIsNone(job["lint"])
        self.assertFalse((Path(job["packet_file"]).parent / "lint.json").exists())
        self.assertEqual(json.loads(Path(job["packet_file"]).read_text())["documentation"],
                         [{"path": "README.md", "references": ["tools/thing.py"]}])
        self.assertIsNone(self.call("status")["documentation"]["lint"])


if __name__ == "__main__":
    unittest.main()
