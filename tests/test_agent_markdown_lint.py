"""Tests for the density lint and budget commands of tools/agent_markdown.py."""
from __future__ import annotations

import contextlib
import hashlib
import importlib.util
import io
import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

PROJECT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("agent_markdown", PROJECT / "tools/agent_markdown.py")
am = importlib.util.module_from_spec(spec)
spec.loader.exec_module(am)

SAMPLE = """---
name: the skill
---
# The heading

The agent reads a file. Then it stops.

- Run `the a an` now.
- See [the guide](docs/the-guide.md) first.

| The cell | An entry |
| --- | --- |

<!-- the the the -->
```text
the the the
```
"""
SHARED = "Run the read-only status check before the first reply in each new thread."


def tiktoken_ready():
    with patch.dict(os.environ, {}):
        return am.tokenizer()["name"] == "o200k_base"


class LintFixture(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name).resolve()
        self.write("AGENTS.md", SAMPLE)
        self.write("ROLE.md", f"# Role\n\n{SHARED}\n\nShort shared line here.\n")
        self.write("SOUL.md", f"# Soul\n\n{SHARED}\n\n{SHARED}\n\nShort shared line here.\n")

    def tearDown(self):
        self.tmp.cleanup()

    def write(self, name, text):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    def snapshot(self):
        return {p.relative_to(self.root).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
                for p in sorted(self.root.rglob("*")) if p.is_file()}

    def run_main(self, *args):
        with contextlib.redirect_stdout(io.StringIO()) as out:
            code = am.main(["--project-root", str(self.root), *args])
        return code, json.loads(out.getvalue())


class Density(LintFixture):
    def test_prose_metrics_skip_front_matter_headings_code_comments_and_link_targets(self):
        self.assertEqual(am.density(SAMPLE), {"words": 18, "articles": 5, "article_rate": round(5 / 18, 4),
                                              "sentences": 6, "average_sentence_words": 3.0})

    def test_article_free_text_scores_zero(self):
        text = "- New thread, first assistant turn: run read-only status check.\n"
        self.assertEqual(am.density(text)["articles"], 0)


class Budgets(LintFixture):
    def test_budget_records_measures_and_lint_flags_growth(self):
        code, result = self.run_main("budget", "--basis", "inventory", "AGENTS.md", "ROLE.md")
        self.assertEqual((code, result["state"]), (0, "recorded"))
        stored = json.loads((self.root / am.BUDGETS).read_text())
        entry = stored["files"]["AGENTS.md"]
        self.assertEqual((entry["basis"], entry[am.PROXY]), ("inventory", -(-len(SAMPLE.encode()) // 4)))
        self.assertEqual(entry["sha256"], hashlib.sha256(SAMPLE.encode()).hexdigest())
        code, result = self.run_main("lint", "--proxy")
        self.assertEqual((code, result["state"], result["over_budget"]), (0, "within_budget", []))
        self.write("AGENTS.md", SAMPLE + "Another rule that grows this file well past its recorded budget.\n")
        code, result = self.run_main("lint", "--proxy")
        self.assertEqual((code, result["state"], result["over_budget"]), (1, "over_budget", ["AGENTS.md"]))
        self.assertEqual(result["tokenizer"], {"name": am.PROXY, "reason": "proxy selected"})

    def test_accepted_basis_replaces_inventory_budget(self):
        self.run_main("budget", "--basis", "inventory", "AGENTS.md")
        self.write("AGENTS.md", "# Agents\n\nShorter.\n")
        self.run_main("budget", "--basis", "accepted", "AGENTS.md")
        entry = json.loads((self.root / am.BUDGETS).read_text())["files"]["AGENTS.md"]
        self.assertEqual((entry["basis"], entry[am.PROXY]), ("accepted", -(-len(b"# Agents\n\nShorter.\n") // 4)))

    def test_lint_changes_no_file(self):
        self.run_main("budget", "--basis", "inventory", "AGENTS.md", "ROLE.md", "SOUL.md")
        before = self.snapshot()
        self.run_main("lint")
        self.run_main("lint", "--proxy", "AGENTS.md")
        self.assertEqual(self.snapshot(), before)

    def test_unbudgeted_file_is_reported_not_flagged(self):
        code, result = self.run_main("lint", "--proxy", "SOUL.md")
        self.assertEqual((code, result["without_budget"], result["over_budget"]), (0, ["SOUL.md"], []))

    def test_lint_refuses_non_markdown_and_missing_selection(self):
        self.write("notes.txt", "text")
        self.assertEqual(self.run_main("lint", "notes.txt")[0], 1)
        self.assertEqual(self.run_main("lint")[1]["state"], "held")


class Duplicates(LintFixture):
    def test_long_passages_shared_across_files_are_reported(self):
        result = am.lint(self.root, ["ROLE.md", "SOUL.md", "AGENTS.md"], proxy=True)
        self.assertEqual(result["duplicates"], [{"passage": SHARED, "words": 13, "paths": ["ROLE.md", "SOUL.md"]}])

    def test_repeats_inside_one_file_are_not_cross_file_duplicates(self):
        self.assertEqual(am.lint(self.root, ["SOUL.md"], proxy=True)["duplicates"], [])


class Tokenizer(unittest.TestCase):
    def test_uncached_encoding_falls_back_without_download(self):
        with tempfile.TemporaryDirectory() as empty, patch.dict(os.environ, {"TIKTOKEN_CACHE_DIR": empty}):
            measure = am.tokenizer()
        self.assertEqual(measure["name"], am.PROXY)
        self.assertIn(measure["reason"], ("tiktoken is not installed in this interpreter",
                                          "o200k_base encoding is not cached; no download attempted"))

    @unittest.skipUnless(tiktoken_ready(), "o200k_base is not installed and cached for this interpreter")
    def test_o200k_base_counts_when_installed_and_cached(self):
        measure = am.tokenizer()
        self.assertEqual((measure["name"], measure["count"]("hello world")), ("o200k_base", 2))

    def test_module_imports_no_model_or_network_client(self):
        import ast
        tree = ast.parse((PROJECT / "tools/agent_markdown.py").read_text())
        imported = {alias.name for node in ast.walk(tree) if isinstance(node, ast.Import) for alias in node.names}
        imported |= {node.module for node in ast.walk(tree) if isinstance(node, ast.ImportFrom) and node.module}
        banned = {"urllib.request", "http.client", "socket", "requests", "httpx", "openai", "anthropic"}
        self.assertEqual(imported & banned, set())


class Committed(LintFixture):
    def git(self, *args):
        import subprocess
        done = subprocess.run(["git", "-C", str(self.root), *args], capture_output=True, text=True)
        self.assertEqual(done.returncode, 0, done.stderr)
        return done.stdout.strip()

    def commit(self, budget):
        self.write("rules/budgets.json", json.dumps({"schema_version": 1, "files": {
            "AGENTS.md": {"basis": "accepted", am.PROXY: budget, "o200k_base": budget}}}))
        self.git("init", "--initial-branch=main")
        self.git("config", "user.name", "Lint Test")
        self.git("config", "user.email", "fixture@example.invalid")
        self.git("add", "--all")
        self.git("commit", "-m", "fixture")
        return self.git("rev-parse", "HEAD")

    def test_commit_reads_committed_bytes_and_budgets_only(self):
        commit = self.commit(budget=5)
        self.write("AGENTS.md", "# Short\n")
        self.write("rules/budgets.json", "not json")
        before = self.snapshot()
        code, result = self.run_main("lint", "--commit", commit, "--budgets", "rules/budgets.json", "AGENTS.md")
        self.assertEqual((code, result["state"], result["over_budget"], result["commit"]),
                         (1, "over_budget", ["AGENTS.md"], commit))
        self.assertEqual(result["files"][0]["sha256"], hashlib.sha256(SAMPLE.encode()).hexdigest())
        self.assertEqual(self.snapshot(), before)

    def test_commit_without_budget_file_reports_files_without_budget(self):
        commit = self.commit(budget=10_000)
        code, result = self.run_main("lint", "--commit", commit, "--budgets", "absent.json", "AGENTS.md")
        self.assertEqual((code, result["without_budget"]), (0, ["AGENTS.md"]))
        code, result = self.run_main("lint", "--commit", commit, "--budgets", "rules/budgets.json", "AGENTS.md")
        self.assertEqual((code, result["state"]), (0, "within_budget"))

    def test_commit_refuses_missing_files_and_short_ids(self):
        commit = self.commit(budget=5)
        for args in (["--commit", commit, "MISSING.md"], ["--commit", commit, "rules/budgets.json"],
                     ["--commit", commit[:12], "AGENTS.md"]):
            code, result = self.run_main("lint", *args)
            self.assertEqual((code, result["state"]), (1, "held"), args)


if __name__ == "__main__":
    unittest.main()
