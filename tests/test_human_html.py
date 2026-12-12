"""Tests for tools/human_html.py: mapping, scope, status, packet, wrap and every twin check."""
from __future__ import annotations

import contextlib
import fnmatch
import io
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

PROJECT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT / "tools"))
import human_html as hh  # noqa: E402

AGENTS = """# Agents

<!-- sys4ai:test-marker -->
Read [SOUL.md](SOUL.md) before work. Run `tools/human_html.py status` after each commit.
Compare a < b & "c" exactly.

## Startup

1. Read `ROLE.md`.
2. Keep 3 receipts in control_records/project-commit/ for 30 days.

| Case | Action |
| --- | --- |
| Empty thread | Wait for the first message. |
"""
AGENTS_PLAIN = """# Agents

Before any work, read [SOUL.md](SOUL.md). After each commit, run `tools/human_html.py status` to see which twins need work.
The comparison a < b & "c" is meant literally.

## Startup

When an agent starts, it first reads `ROLE.md`. It keeps 3 receipts in control_records/project-commit/ for 30 days.

| Situation | What to do |
| --- | --- |
| The thread is empty | Wait for the first message. |
"""
SKILL = """---
name: task
description: Start or continue a Task.
---

# Task skill

See [goal entry](references/goal-entry.md#entry) and [Agents](../../../AGENTS.md).

```text
.venv/bin/python -B tools/task.py status
```
"""
SKILL_PLAIN = """This skill is called task. Its description: start or continue a Task.

# Task skill

Read the [goal entry](references/goal-entry.md#entry) section and the root [Agents](../../../AGENTS.md) file.
To check a Task, run:

```text
.venv/bin/python -B tools/task.py status
```
"""
OWNERSHIP = {"schema_version": 1, "entries": [
    {"id": "paired-role-index", "path": "Roles/INDEX.md", "pattern": False, "sha256": None, "class": "generated",
     "owner": "project", "generator": "role_catalog.reindex", "sources": ["Roles"], "sections": [], "interfaces": []}]}
SKILL_PATH = ".agents/skills/task/SKILL.md"


def git(root, *args):
    return subprocess.run(["git", "-C", str(root), "-c", "user.name=Test", "-c", "user.email=test@example.invalid",
                           "-c", "commit.gpgsign=false", *args], check=True, capture_output=True).stdout.decode().strip()


class TwinFixture(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        files = {"AGENTS.md": AGENTS, "SOUL.md": "# Soul\n", "ROLE.md": "# Role\n", "README.md": "# Readme\n",
                 "Roles/INDEX.md": "# Index\n", SKILL_PATH: SKILL,
                 ".agents/skills/task/references/goal-entry.md": "# Goal entry\n\n## Entry\n\nUse the exact mandate.\n",
                 "control_records/project-commit/.keep": "",
                 "document-ownership.json": json.dumps(OWNERSHIP),
                 hh.SCOPE_FILE: json.dumps({"schema_version": 1, "sources": ["AGENTS.md", SKILL_PATH]})}
        for name, text in files.items():
            path = self.root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
        git(self.root, "init", "-q")
        git(self.root, "add", "-A")
        git(self.root, "commit", "-q", "-m", "fixture")
        self.commit = git(self.root, "rev-parse", "HEAD")

    def tearDown(self):
        self.tmp.cleanup()

    def wrap(self, source, text):
        return hh.wrap(self.root, source, "HEAD", text)

    def wrap_both(self):
        self.assertEqual(self.wrap("AGENTS.md", AGENTS_PLAIN)["state"], "written")
        self.assertEqual(self.wrap(SKILL_PATH, SKILL_PLAIN)["state"], "written")

    def twin(self, source="AGENTS.md"):
        return self.root / hh.twin_path(source)

    def codes(self, findings):
        return {f["code"] for f in findings}

    def mutate(self, old, new, source="AGENTS.md"):
        data = self.twin(source).read_text(encoding="utf-8")
        self.assertIn(old, data)
        return hh.check_twin(self.root, source, data.replace(old, new, 1).encode("utf-8"))


class MappingAndScope(TwinFixture):
    def test_a_twin_sits_beside_its_source(self):
        self.assertEqual(hh.twin_path("AGENTS.md"), "AGENTS.html")
        self.assertEqual(hh.twin_path(".agents/skills/task/SKILL.md"), ".agents/skills/task/SKILL.html")
        self.assertEqual(hh.twin_path("Roles/knowledge-curator/ROLE.md"), "Roles/knowledge-curator/ROLE.html")
        self.assertEqual(hh.twin_path("Policies/agent-markdown.md"), "Policies/agent-markdown.html")
        # The former mirror folder, read only to move or verify a page made before the move.
        self.assertEqual(hh.legacy_twin_path("AGENTS.md"), "HUMAN/AGENTS.html")
        self.assertEqual(hh.legacy_twin_path(".agents/skills/task/SKILL.md"), "HUMAN/skills/task/SKILL.html")

    def set_scope(self, sources):
        (self.root / hh.SCOPE_FILE).write_text(json.dumps({"schema_version": 1, "sources": sources}))

    def test_two_sources_for_one_twin_are_refused(self):
        self.set_scope(["Policies/Note.md", "Policies/note.md"])
        with self.assertRaises(hh.TwinError) as caught:
            hh.load_scope(self.root)
        self.assertEqual(caught.exception.code, "scope_collision")

    def test_excluded_files_have_no_twin(self):
        for path in ("README.md", "Roles/INDEX.md", "Tasks/T-1/task.md", "TRDs/trd.md", "Implementation_Plans/p/PLAN.md",
                     "ONTOLOGY/WIKI/page.md", "MEMORY/note.md", "aether-flow-ontology/README.md", "Research/a/b.md"):
            self.set_scope([path])
            with self.assertRaises(hh.TwinError, msg=path) as caught:
                hh.load_scope(self.root)
            self.assertEqual(caught.exception.code, "scope_refused", path)
        for path in ("AGENTS.txt", "../AGENTS.md", "./AGENTS.md", "/AGENTS.md"):
            self.set_scope([path])
            with self.assertRaises(hh.TwinError, msg=path):
                hh.load_scope(self.root)
        self.set_scope(["Roles/knowledge-curator/README.md"])
        self.assertEqual(hh.load_scope(self.root), ["Roles/knowledge-curator/README.md"])

    def test_pattern_scope_names_only_governance_markdown(self):
        for name in ("Policies/p.md", "Roles/r/ROLE.md", "Roles/r/AGENTS.md", ".agents/skills/task/README.md",
                     ".agents/skills/task/ACTIONS.md", "Evidence/x/.agents/skills/task/SKILL.md", "Policies/sub/deep.md"):
            path = self.root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text("# Text\n", encoding="utf-8")
        (self.root / hh.SCOPE_FILE).write_text(json.dumps({"schema_version": 2, "purpose": "Governance only.", "include": [
            "AGENTS.md", "SOUL.md", "README.md", "Policies/*.md", "Roles/*/ROLE.md", "Roles/*/AGENTS.md",
            ".agents/skills/*/SKILL.md", ".agents/skills/*/README.md"]}))
        self.assertEqual(hh.load_scope(self.root), [".agents/skills/task/README.md", SKILL_PATH, "AGENTS.md",
                                                    "Policies/p.md", "Roles/r/AGENTS.md", "Roles/r/ROLE.md", "SOUL.md"])

    def test_pattern_scope_format_is_checked(self):
        for doc, code in (({"schema_version": 2, "include": ["AGENTS.md"]}, "scope_format"),
                          ({"schema_version": 2, "purpose": "x", "include": []}, "scope_format"),
                          ({"schema_version": 2, "purpose": "x", "include": ["AGENTS.txt"]}, "scope_pattern"),
                          ({"schema_version": 2, "purpose": "x", "include": ["../AGENTS.md"]}, "scope_pattern"),
                          ({"schema_version": 2, "purpose": "x", "include": ["**/SKILL.md"]}, "scope_pattern"),
                          ({"schema_version": 2, "purpose": "x", "include": ["AGENTS.md", "AGENTS.md"]}, "scope_duplicate")):
            (self.root / hh.SCOPE_FILE).write_text(json.dumps(doc))
            with self.assertRaises(hh.TwinError, msg=doc) as caught:
                hh.load_scope(self.root)
            self.assertEqual(caught.exception.code, code, doc)

    def test_status_without_scope_says_unconfigured(self):
        (self.root / hh.SCOPE_FILE).unlink()
        self.assertEqual(hh.status(self.root)["state"], "unconfigured")


class StatusAndPacket(TwinFixture):
    def test_status_reports_missing_current_stale_and_orphan(self):
        states = lambda: {r["source"]: r["state"] for r in hh.status(self.root)["twins"]}  # noqa: E731
        self.assertEqual(states(), {"AGENTS.md": "missing", SKILL_PATH: "missing"})
        self.wrap_both()
        self.assertEqual(hh.status(self.root)["state"], "current")
        (self.root / "AGENTS.md").write_text(AGENTS + "\nNew rule.\n", encoding="utf-8")
        self.assertEqual(states()["AGENTS.md"], "stale")
        self.assertEqual(self.codes(hh.check(self.root, ["AGENTS.md"])["findings"]), {"stale"})
        (self.root / "AGENTS.md").write_text(AGENTS, encoding="utf-8")
        # A twin page with no source in scope is an orphan: beside the sources, or left in the former mirror.
        page = self.twin().read_bytes()
        (self.root / "HUMAN/skills").mkdir(parents=True)
        for name in ("stray.html", "HUMAN/AGENTS.html", "HUMAN/skills/old.html"):
            (self.root / name).write_bytes(page)
        result = hh.status(self.root)
        self.assertEqual((result["state"], result["orphans"]),
                         ("pending", ["HUMAN/AGENTS.html", "HUMAN/skills/old.html", "stray.html"]))
        self.assertIn("orphan", self.codes(hh.check(self.root, [])["findings"]))

    def test_status_ignores_files_that_are_not_twin_pages(self):
        self.wrap_both()
        for name in (".DS_Store", "._AGENTS.html", ".agents/skills/task/.DS_Store", "HUMAN/.localized"):
            (self.root / name).parent.mkdir(parents=True, exist_ok=True)
            (self.root / name).write_bytes(b"\x00\x00\x00\x01Bud1")
        (self.root / "notes.html").write_text("<html><body>A person's own page.</body></html>")
        (self.root / "HUMAN/notes.txt").write_text("not a twin")
        result = hh.status(self.root)
        self.assertEqual((result["state"], result["orphans"]), ("current", []))
        self.assertNotIn("orphan", self.codes(hh.check(self.root, [])["findings"]))

    def test_packet_is_byte_identical_and_lists_literals(self):
        first = json.dumps(hh.packet(self.root, "AGENTS.md", "HEAD"), sort_keys=True).encode()
        second = json.dumps(hh.packet(self.root, "AGENTS.md", self.commit), sort_keys=True).encode()
        self.assertEqual(first, second)
        job = json.loads(first)
        self.assertEqual((job["commit"], job["twin"]), (self.commit, "AGENTS.html"))
        self.assertEqual([s["heading"] for s in job["sections"]], ["Agents", "Startup"])
        startup = job["sections"][1]["literals"]
        self.assertEqual(startup["code"], ["ROLE.md"])
        self.assertEqual(startup["paths"], ["control_records/project-commit/"])
        self.assertEqual(startup["numbers"], ["3", "30"])
        self.assertEqual("".join(s["text"] for s in job["sections"]), AGENTS)

    def test_packet_needs_a_configured_source(self):
        with self.assertRaises(hh.TwinError) as caught:
            hh.packet(self.root, "SOUL.md", "HEAD")
        self.assertEqual(caught.exception.code, "scope_missing")


class AcceptedTwin(TwinFixture):
    def test_wrapped_twins_pass_every_check(self):
        self.wrap_both()
        self.assertEqual(hh.check(self.root, []), {"state": "accepted", "findings": []})
        page = self.twin().read_text(encoding="utf-8")
        self.assertIn('<meta name="sys4ai-twin-source" content="AGENTS.md">', page)
        self.assertIn(f'<meta name="sys4ai-twin-source-commit" content="{self.commit}">', page)
        self.assertIn(hh.sha256(AGENTS.encode()), page)
        self.assertIn("The Markdown file is authoritative", page)
        self.assertEqual(page.count('<details class="agent-text">'), 2)
        self.assertNotIn("<script", page.lower())
        self.assertNotIn("<link", page.lower())
        self.assertIn("<style>", page)
        skill = self.twin(SKILL_PATH).read_text(encoding="utf-8")
        # A twin sits beside its source, so its links read as the source writes them.
        self.assertIn('href="references/goal-entry.md#entry"', skill)
        self.assertIn('href="../../../AGENTS.md"', skill)
        self.assertIn('<a href="SKILL.md">', skill)

    def test_a_page_moved_out_of_the_former_mirror_equals_a_fresh_page(self):
        for source, text, plain in (("AGENTS.md", AGENTS, AGENTS_PLAIN), (SKILL_PATH, SKILL, SKILL_PLAIN)):
            fresh = hh.page(source, self.commit, text.encode(), plain).encode()
            beside, hh.twin_path = hh.twin_path, hh.legacy_twin_path
            try:
                old = hh.page(source, self.commit, text.encode(), plain).encode()
            finally:
                hh.twin_path = beside
            self.assertNotEqual(old, fresh, source)
            self.assertEqual(hh.moved(old, hh.legacy_twin_path(source), hh.twin_path(source)), fresh, source)
            self.assertEqual(hh.check_twin(self.root, source, hh.moved(old, hh.legacy_twin_path(source),
                                                                       hh.twin_path(source))), [], source)

    def test_embedded_agent_text_round_trips_exactly(self):
        self.wrap_both()
        for source, text in (("AGENTS.md", AGENTS), (SKILL_PATH, SKILL)):
            doc = hh.parse_twin(self.twin(source).read_bytes())
            self.assertEqual("".join("".join(s["agent"]) for s in doc.sections), text)
            self.assertEqual(doc.sections[0]["level"], 0 if source == SKILL_PATH else 1)

    def test_reading_has_headings_and_plain_text_only(self):
        self.wrap_both()
        text = hh.reading(self.twin().read_bytes())
        # Headings and the translation; no Markdown line, marker or page chrome. A link whose label is its target
        # shows no target.
        self.assertEqual(text, "# Agents\n\nBefore any work, read SOUL.md. After each commit, run tools/human_html.py "
                               "status to see which twins need work. The comparison a < b & \"c\" is meant literally."
                               "\n\n## Startup\n\nWhen an agent starts, it first reads ROLE.md. It keeps 3 receipts in "
                               "control_records/project-commit/ for 30 days.\n| Situation What to do\n"
                               "| The thread is empty Wait for the first message.\n")
        with contextlib.redirect_stdout(io.StringIO()) as out:
            self.assertEqual(hh.main(["--project-root", str(self.root), "reading", "AGENTS.md"]), 0)
        self.assertEqual(out.getvalue(), text)

    def test_reading_numbers_ordered_items_and_shows_link_targets(self):
        # A nested item is indented under the item it belongs to, so a reader sees which item it continues.
        plain = AGENTS_PLAIN.replace(
            "When an agent starts, it first reads `ROLE.md`. It keeps 3 receipts in control_records/project-commit/ "
            "for 30 days.\n",
            "When an agent starts:\n\n1. It reads `ROLE.md`.\n2. It keeps 3 receipts in control_records/project-commit/ "
            "for 30 days.\n   - One receipt per commit.\n3. It stops.\n")
        self.assertEqual(self.wrap("AGENTS.md", plain)["state"], "written")
        self.assertEqual(self.wrap(SKILL_PATH, SKILL_PLAIN)["state"], "written")
        self.assertIn("When an agent starts:\n1. It reads ROLE.md.\n2. It keeps 3 receipts in "
                      "control_records/project-commit/ for 30 days.\n  - One receipt per commit.\n3. It stops.\n",
                      hh.reading(self.twin().read_bytes()))
        # The page links relative to the twin; the reading names the target as the source writes it.
        self.assertIn('href="references/goal-entry.md#entry"', self.twin(SKILL_PATH).read_text(encoding="utf-8"))
        self.assertIn("Read the goal entry (references/goal-entry.md#entry) section and the root Agents "
                      "(../../../AGENTS.md) file.", hh.reading(self.twin(SKILL_PATH).read_bytes()))
        self.assertEqual(hh.check_twin(self.root, "AGENTS.md", self.twin().read_bytes()), [])

    def test_link_label_with_code_span_stays_a_link(self):
        render = lambda text: hh.inline(text, lambda href: "T:" + href)
        self.assertEqual(render("Read ([`goal-manager` instructions](Roles/x.md) and [role](Roles/y.md))."),
                         'Read (<a href="T:Roles/x.md"><code>goal-manager</code> instructions</a> and '
                         '<a href="T:Roles/y.md">role</a>).')
        # A code span that starts first keeps link-like text literal.
        self.assertEqual(render("Type `[a](b)` then [c](d)."),
                         'Type <code>[a](b)</code> then <a href="T:d">c</a>.')
        self.assertEqual(render("![`x` chart](img.png) end"), "<code>x</code> chart end")

    def test_command_line_exit_codes(self):
        self.wrap_both()
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(hh.main(["--project-root", str(self.root), "check"]), 0)
            self.assertEqual(hh.main(["--project-root", str(self.root), "status"]), 0)
            self.assertEqual(hh.main(["--project-root", str(self.root), "packet", "AGENTS.md", "--commit", "HEAD"]), 0)
            (self.root / "stray.html").write_bytes(self.twin().read_bytes())
            self.assertEqual(hh.main(["--project-root", str(self.root), "check"]), 1)
            self.assertEqual(hh.main(["--project-root", str(self.root), "packet", "SOUL.md", "--commit", "HEAD"]), 2)


class RejectedTwin(TwinFixture):
    def rejected(self, translation, source="AGENTS.md"):
        result = self.wrap(source, translation)
        self.assertEqual(result["state"], "rejected")
        self.assertFalse(self.twin(source).exists())
        return self.codes(result["findings"]), result["findings"]

    def test_missing_code_span(self):
        codes, findings = self.rejected(AGENTS_PLAIN.replace("`tools/human_html.py status`", "the status command"))
        self.assertEqual(codes, {"missing_literal"})
        self.assertEqual(findings[0]["literal"], "tools/human_html.py status")

    def test_missing_path_and_number(self):
        _, findings = self.rejected(AGENTS_PLAIN.replace("in control_records/project-commit/ for 30 days", "for a month"))
        self.assertEqual({(f["kind"], f["literal"]) for f in findings},
                         {("paths", "control_records/project-commit/"), ("numbers", "30")})

    def test_literal_in_another_section_does_not_count(self):
        moved = AGENTS_PLAIN.replace("It keeps 3 receipts", "It keeps receipts").replace(
            "run `tools/human_html.py status`", "run `tools/human_html.py status` (3 receipts)")
        _, findings = self.rejected(moved)
        self.assertEqual([(f["section"], f["literal"]) for f in findings], [(1, "3")])

    def test_missing_fenced_command(self):
        codes, _ = self.rejected(SKILL_PLAIN.replace(".venv/bin/python -B tools/task.py status", "the status script"),
                                 SKILL_PATH)
        self.assertEqual(codes, {"missing_literal"})

    def test_broken_link_and_fragment(self):
        codes, _ = self.rejected(AGENTS_PLAIN.replace("(SOUL.md)", "(SOUL-missing.md)"))
        self.assertEqual(codes, {"missing_link"})
        codes, _ = self.rejected(SKILL_PLAIN.replace("#entry", "#nowhere"), SKILL_PATH)
        self.assertEqual(codes, {"missing_fragment"})

    def test_translation_must_keep_headings_and_safe_links(self):
        for text, code in ((AGENTS_PLAIN.replace("## Startup", "## Start up"), "translation_headings"),
                           (AGENTS_PLAIN.replace("(SOUL.md)", "(javascript:alert(1))"), "link_scheme"),
                           (AGENTS_PLAIN.replace("(SOUL.md)", "(../outside.md)"), "link_outside")):
            with self.assertRaises(hh.TwinError, msg=code) as caught:
                self.wrap("AGENTS.md", text)
            self.assertEqual(caught.exception.code, code)

    def test_link_to_another_twin_is_rejected(self):
        self.assertEqual(self.wrap(SKILL_PATH, SKILL_PLAIN)["state"], "written")
        codes, _ = self.rejected(AGENTS_PLAIN.replace("(SOUL.md)", "(.agents/skills/task/SKILL.html)"))
        self.assertEqual(codes, {"twin_link"})

    def test_edited_twins_are_rejected(self):
        self.wrap_both()
        cases = {
            "headings_changed": ('data-heading="Startup"', 'data-heading="Start"'),
            "agent_text_changed": ("2. Keep 3 receipts", "2. Keep 4 receipts"),
            "twin_link": ('href="SOUL.md"', 'href=".agents/skills/task/SKILL.html"'),
            "forbidden_tag": ("</main>", "<script>alert(1)</script></main>"),
            "forbidden_attribute": ('<section class="twin-section"', '<section onclick="x()" class="twin-section"'),
            "remote_resource": ("</style>", "body { background: url(https://example.invalid/a.png); }</style>"),
            "link_scheme": ('href="SOUL.md"', 'href="javascript:alert(1)"'),
            "link_absolute": ('href="SOUL.md"', 'href="//example.invalid/SOUL.md"'),
        }
        for code, (old, new) in cases.items():
            self.assertIn(code, self.codes(self.mutate(old, new)), code)
        self.assertIn("forbidden_tag", self.codes(self.mutate("</main>", '<img src="https://example.invalid/a.png"></main>')))
        self.assertEqual(self.codes(hh.check_twin(self.root, SKILL_PATH, self.twin().read_bytes())), {"wrong_source"})


class ProjectLayout(unittest.TestCase):
    def test_agent_search_skips_every_twin_of_the_project(self):
        # .ignore keeps derived pages out of agent search; it must cover each place the scope puts a twin.
        patterns = [line.lstrip("/").split("/") for line in (PROJECT / ".ignore").read_text(encoding="utf-8").splitlines()
                    if line and not line.startswith("#")]

        def skipped(path):
            have = path.split("/")
            return any(len(want) == len(have) and all(fnmatch.fnmatchcase(h, w) for w, h in zip(want, have))
                       for want in patterns)
        twins = [hh.twin_path(source) for source in hh.load_scope(PROJECT)]
        self.assertTrue(twins)
        self.assertEqual([twin for twin in twins if not skipped(twin)], [])
        self.assertFalse(skipped("AGENTS.md") or skipped("Policies/agent-markdown.md"))


if __name__ == "__main__":
    unittest.main()
