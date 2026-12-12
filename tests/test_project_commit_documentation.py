"""Tests for the deterministic documentation work packet (project_commit_documentation)."""
import ast
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

PROJECT = Path(__file__).resolve().parents[1]
SCRIPTS = PROJECT / ".agents/skills/project-commit/scripts"
sys.path.insert(0, str(SCRIPTS))
import project_commit_documentation as doc  # noqa: E402
from project_commit_git import Hold, Repository  # noqa: E402

STAGE = {"schema_version": 2, "module_id": "project-curator", "module_version": "2.0.0",
         "project": {"id": "p", "repository_id": None, "coordination_root": None}, "trigger": "project-commit",
         "documentation_stage": {"enabled": True, "role": "documentation-curator",
                                 "twin_scope": "human-html.json", "density_budgets": "agent-markdown-budgets.json"}}
OWNERSHIP = {"schema_version": 1, "entries": [
    {"id": "project-readme", "path": "README.md", "pattern": False, "sha256": None, "class": "documentation",
     "owner": "project", "generator": None, "sources": [], "sections": [], "interfaces": []},
    {"id": "role-index", "path": "Roles/INDEX.md", "pattern": False, "sha256": None, "class": "generated",
     "owner": "project", "generator": "role_catalog.reindex", "sources": ["Roles", "tools/catalog.py"],
     "sections": [], "interfaces": []}]}
TWIN_RECORD = "project-commit-documentation-followup"
GIT_ENV = {"GIT_AUTHOR_NAME": "Fixture", "GIT_AUTHOR_EMAIL": "fixture@example.invalid",
           "GIT_COMMITTER_NAME": "Fixture", "GIT_COMMITTER_EMAIL": "fixture@example.invalid",
           "GIT_AUTHOR_DATE": "2026-12-07T00:00:00Z", "GIT_COMMITTER_DATE": "2026-12-07T00:00:00Z"}


def twin_page(source, text):
    sha = hashlib.sha256(text.encode()).hexdigest()
    return (f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">'
            f'<meta name="sys4ai-twin-source" content="{source}">'
            f'<meta name="sys4ai-twin-source-sha256" content="{sha}"></head><body></body></html>\n')


class Fixture(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name).resolve()
        self.git("init", "-q", "-b", "main")
        (self.root / "tools").mkdir()
        shutil.copy2(PROJECT / "tools/human_html.py", self.root / "tools/human_html.py")
        self.agents = "# Agents\n\nRun the status check.\n"
        self.write({
            "curator.yaml": json.dumps(STAGE), "document-ownership.json": json.dumps(OWNERSHIP),
            "human-html.json": json.dumps({"schema_version": 1, "sources": ["AGENTS.md"]}),
            "agent-markdown-budgets.json": json.dumps({"schema_version": 1, "files": {
                "AGENTS.md": {}, "SOUL.md": {}}}),
            "AGENTS.md": self.agents, "SOUL.md": "# Soul\n", "Roles/a/ROLE.md": "# Role\n",
            "Roles/INDEX.md": "# Index\n", "tools/catalog.py": "print(1)\n", "Research/note.md": "# Note\n",
            "README.md": "Use `tools/catalog.py` to list roles. Read [the agents](AGENTS.md).\n",
            "docs/guide.md": "See [agents](../AGENTS.md#start) and [web](https://example.invalid/AGENTS.md).\n",
            "AGENTS.html": twin_page("AGENTS.md", self.agents)})
        self.base = self.commit("Initial fixture")
        self.repo = Repository(self.root)

    def tearDown(self):
        self.tmp.cleanup()

    def git(self, *args):
        env = {**{k: v for k, v in os.environ.items() if not k.startswith("GIT_")}, **GIT_ENV}
        return subprocess.run(["git", "-C", str(self.root), *args], check=True, capture_output=True,
                              text=True, env=env).stdout.strip()

    def write(self, files):
        for name, text in files.items():
            path = self.root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text)

    def commit(self, message, files=None, remove=()):
        self.write(files or {})
        for name in remove:
            (self.root / name).unlink()
        self.git("add", "-A")
        self.git("commit", "-q", "--allow-empty", "-m", message)
        return self.git("rev-parse", "HEAD")

    def packet(self, source, base=None):
        return doc.build_packet(self.repo, source, base)


class PacketClasses(Fixture):
    def test_unrelated_commit_gives_empty_packet(self):
        result = self.packet(self.commit("Research", {"Research/note.md": "# Note\n\nMore.\n"}))
        packet = result["packet"]
        self.assertEqual(packet["class"], "empty")
        self.assertEqual([packet[k] for k in ("agent_markdown", "twins", "generated_views", "documentation")],
                         [[], [], [], []])
        self.assertEqual(packet["model_calls"], 0)

    def test_changed_agent_markdown_and_stale_twin(self):
        packet = self.packet(self.commit("Agents", {"AGENTS.md": self.agents + "Stop.\n"}))["packet"]
        self.assertEqual(packet["class"], "work")
        self.assertEqual([r["path"] for r in packet["agent_markdown"]], ["AGENTS.md"])
        self.assertEqual(packet["twins"], [{"source": "AGENTS.md", "twin": "AGENTS.html", "state": "stale"}])
        self.assertEqual([(r["path"], r["references"]) for r in packet["documentation"]],
                         [("README.md", ["AGENTS.md"]), ("docs/guide.md", ["AGENTS.md"])])

    def test_scope_addition_reports_missing_twin(self):
        source = self.commit("Scope", {"human-html.json": json.dumps(
            {"schema_version": 1, "sources": ["AGENTS.md", "SOUL.md"]})})
        packet = self.packet(source)["packet"]
        self.assertEqual(packet["twins"], [{"source": "SOUL.md", "twin": "SOUL.html", "state": "missing"}])

    def test_pattern_scope_names_twins_of_governance_files_only(self):
        source = self.commit("Pattern scope", {"human-html.json": json.dumps({
            "schema_version": 2, "purpose": "Governance only.", "include": ["AGENTS.md", "SOUL.md", "Roles/*/ROLE.md"]}),
            ".agents/skills/x/ACTIONS.md": "# Actions\n"})
        packet = self.packet(source)["packet"]
        self.assertEqual(packet["scope"]["twins"], "configured")
        self.assertEqual(packet["twins"], [{"source": "Roles/a/ROLE.md", "twin": "Roles/a/ROLE.html", "state": "missing"},
                                           {"source": "SOUL.md", "twin": "SOUL.html", "state": "missing"}])
        bad = self.commit("Bad scope", {"human-html.json": json.dumps({"schema_version": 2, "include": ["AGENTS.md"]})})
        with self.assertRaises(Hold) as caught:
            self.packet(bad)
        self.assertEqual(caught.exception.result["code"], "documentation_input")

    def test_generated_view_is_stale_only_without_its_regeneration(self):
        packet = self.packet(self.commit("Role", {"Roles/a/ROLE.md": "# Role\n\nNew.\n"}))["packet"]
        self.assertEqual(packet["generated_views"], [{"id": "role-index", "path": "Roles/INDEX.md",
                                                      "generator": "role_catalog.reindex",
                                                      "changed_sources": ["Roles/a/ROLE.md"]}])
        packet = self.packet(self.commit("Role and index", {"Roles/a/ROLE.md": "# Role\n\nNewer.\n",
                                                           "Roles/INDEX.md": "# Index\n\nNew.\n"}))["packet"]
        self.assertEqual((packet["generated_views"], packet["class"]), ([], "empty"))

    def test_nested_path_is_not_a_mention_of_a_root_file(self):
        self.commit("Docs", {"docs/guide.md": "See Roles/a/AGENTS.md and AGENTS.md.bak only.\n"})
        packet = self.packet(self.commit("Agents", {"AGENTS.md": self.agents + "Halt.\n"}))["packet"]
        self.assertEqual([r["path"] for r in packet["documentation"]], ["README.md"])

    def test_readme_mentioning_a_changed_tool_is_reported(self):
        packet = self.packet(self.commit("Tool", {"tools/catalog.py": "print(2)\n"}))["packet"]
        self.assertEqual(packet["documentation"], [{"path": "README.md", "references": ["tools/catalog.py"]}])
        self.assertEqual([v["id"] for v in packet["generated_views"]], ["role-index"])

    def test_twin_record_is_generated(self):
        page = twin_page("AGENTS.md", self.agents).replace("<body>", "<body><main></main>")
        packet = self.packet(self.commit("Record human-readable documentation for x", {
            "AGENTS.html": page, doc.FOLLOWUPS + "x-documentation.json": self.receipt("AGENTS.html", kind=TWIN_RECORD)}))
        self.assertEqual(packet["packet"]["class"], "generated")
        self.assertEqual(len(packet["packet"]["generated_commits"]), 1)

    def test_twin_changed_without_a_receipt_is_a_source_commit(self):
        page = twin_page("AGENTS.md", self.agents).replace("<body>", "<body><main></main>")
        packet = self.packet(self.commit("Edit a twin by hand", {"AGENTS.html": page}))["packet"]
        # No source changed, and a twin page is never a path that documentation refers to.
        self.assertEqual((packet["class"], packet["generated_commits"], packet["documentation"]), ("empty", [], []))

    def receipt(self, *paths, kind="project-commit-followup"):
        return json.dumps({"kind": kind, "schema_version": 1, "changes": {p: {"sha256": "0" * 64} for p in paths}})

    def test_knowledge_followup_is_generated(self):
        source = self.commit("Record project knowledge for x", {
            doc.FOLLOWUPS + "x.json": self.receipt("MEMORY/note.md", "Roles/a/ROLE.md"),
            "MEMORY/note.md": "# Note\n", "Roles/a/ROLE.md": "# Changed\n"})
        self.assertEqual(self.packet(source)["packet"]["class"], "generated")

    def test_receipt_that_does_not_cover_every_path_is_a_source_commit(self):
        source = self.commit("Mixed", {doc.FOLLOWUPS + "y.json": self.receipt("MEMORY/note.md"),
                                        "MEMORY/note.md": "# Note\n", "Roles/a/ROLE.md": "# Changed\n"})
        packet = self.packet(source)["packet"]
        self.assertEqual((packet["class"], [v["id"] for v in packet["generated_views"]]), ("work", ["role-index"]))

    def test_merge_bringing_receipts_is_a_source_commit(self):
        self.git("checkout", "-q", "-b", "upstream")
        self.commit("Upstream", {doc.FOLLOWUPS + "z.json": self.receipt("MEMORY/n.md"), "MEMORY/n.md": "# N\n",
                                 "Roles/a/ROLE.md": "# Upstream\n"})
        self.git("checkout", "-q", "main")
        self.commit("Local", {"Research/note.md": "# Local\n"})
        self.git("merge", "-q", "--no-ff", "-m", "Merge upstream", "upstream")
        packet = self.packet(self.git("rev-parse", "HEAD"))["packet"]
        self.assertEqual((packet["class"], packet["generated_commits"]), ("work", []))

    def test_disabled_and_unconfigured_stage_launch_nothing(self):
        disabled = json.loads(json.dumps(STAGE)); disabled["documentation_stage"]["enabled"] = False
        packet = self.packet(self.commit("Off", {"curator.yaml": json.dumps(disabled), "AGENTS.md": "# A\n"}))["packet"]
        self.assertEqual((packet["class"], packet["agent_markdown"]), ("disabled", []))
        packet = self.packet(self.commit("Old", {"curator.yaml": json.dumps({"schema_version": 1}),
                                                 "AGENTS.md": "# B\n"}))["packet"]
        self.assertEqual(packet["class"], "unconfigured")

    def test_missing_helper_reports_twins_unavailable(self):
        source = self.commit("No helper", {"AGENTS.md": "# C\n"}, remove=["tools/human_html.py"])
        packet = self.packet(source)["packet"]
        self.assertEqual((packet["scope"]["twins"], packet["twins"]), ("helper_unavailable", []))
        self.assertEqual([r["path"] for r in packet["agent_markdown"]], ["AGENTS.md"])


class Range(Fixture):
    def test_range_unites_source_commits_and_skips_generated_ones(self):
        first = self.commit("Soul", {"SOUL.md": "# Soul\n\nNew.\n"})
        self.commit("Twin", {"AGENTS.html": twin_page("AGENTS.md", "other"), doc.FOLLOWUPS + "t-documentation.json":
                             json.dumps({"kind": TWIN_RECORD, "schema_version": 1, "changes": {"AGENTS.html": {}}})})
        last = self.commit("Research", {"Research/note.md": "# Changed\n"})
        packet = self.packet(last, self.base)["packet"]
        self.assertEqual(packet["commits"], [first, last])
        self.assertEqual(len(packet["generated_commits"]), 1)
        self.assertEqual([r["path"] for r in packet["agent_markdown"]], ["SOUL.md"])

    def test_base_must_be_an_ancestor(self):
        source = self.commit("Next", {"SOUL.md": "# x\n"})
        with self.assertRaises(Hold):
            self.packet(self.base, source)


class Determinism(Fixture):
    def test_same_commit_gives_identical_bytes_whatever_the_working_tree(self):
        source = self.commit("Agents", {"AGENTS.md": self.agents + "Stop.\n", "tools/catalog.py": "print(3)\n"})
        first = self.packet(source)
        self.write({"AGENTS.md": "# Uncommitted\n", "human-html.json": "not json",
                    "document-ownership.json": "{}"})
        self.git("add", "README.md")
        second = self.packet(source)
        self.assertEqual(first, second)
        self.assertEqual(doc.encode(first["packet"]), doc.encode(second["packet"]))

    def test_cli_prints_the_packet_and_writes_nothing(self):
        source = self.commit("Agents", {"AGENTS.md": self.agents + "Go.\n"})
        before = self.git("status", "--porcelain", "--ignored")
        out = subprocess.run([sys.executable, "-B", str(SCRIPTS / "project_commit_documentation.py"),
                              "--project-root", str(self.root), "packet", source],
                             capture_output=True, text=True, check=True)
        result = json.loads(out.stdout)
        self.assertEqual((result["status"], result["packet"]["class"]), ("ok", "work"))
        self.assertEqual(result["packet_sha256"], self.packet(source)["packet_sha256"])
        self.assertEqual(self.git("status", "--porcelain", "--ignored"), before)


class Isolation(unittest.TestCase):
    def test_module_imports_no_model_or_network_client(self):
        tree = ast.parse((SCRIPTS / "project_commit_documentation.py").read_text())
        imported = {a.name for n in ast.walk(tree) if isinstance(n, ast.Import) for a in n.names}
        imported |= {n.module for n in ast.walk(tree) if isinstance(n, ast.ImportFrom) and n.module}
        self.assertEqual(imported & {"urllib.request", "http.client", "socket", "requests", "httpx",
                                     "openai", "anthropic", "subprocess"}, set())


if __name__ == "__main__":
    unittest.main()
