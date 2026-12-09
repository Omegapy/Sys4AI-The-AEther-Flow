"""Documentation stage delivery: the twin follow-up commit and the proposal route, through the CLI.

Receipts and approvals here are synthetic fixtures; they claim no actual launch or user decision.
"""
import json
from pathlib import Path
import subprocess
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from test_project_commit_documentation_job import JobTests, sha  # noqa: E402
from project_commit_git import Repository  # noqa: E402
from project_commit_documentation_followup import verify_documentation_followup  # noqa: E402

SOURCE_TEXT = "# Agents\n\nRun the check. Stop.\n"
TRANSLATION = "# Agents\n\nRun the check, then stop.\n"
NEW_TEXT = "# Agents\n\nCheck, then stop.\n"
PATCH = ("diff --git a/AGENTS.md b/AGENTS.md\n--- a/AGENTS.md\n+++ b/AGENTS.md\n"
         "@@ -1,3 +1,3 @@\n # Agents\n \n-Run the check. Stop.\n+Check, then stop.\n")
TWIN = "HUMAN/AGENTS.html"
RULES = [{"id": "R1", "section": "# Agents", "rule": "Run the check, then stop.", "quote": "Run the check, then stop."}]
ROWS = [{"source_rule": {"section": 0, "quote": "Run the check."}, "check_rules": ["R1"], "verdict": "match", "note": ""},
        {"source_rule": {"section": 0, "quote": "Stop."}, "check_rules": ["R1"], "verdict": "match", "note": ""}]


class DeliveryTests(JobTests):
    def recorded(self, *, proposals=None, patch=None, kind="agent-markdown", translation=TRANSLATION):
        reserved = self.reserve_work()
        actor = self.start(reserved)
        value = self.deliver(reserved, actor, proposals=proposals, patch=patch, kind=kind, translation=translation)
        self.assertEqual(value["status"], "documentation_recorded", value)
        return reserved

    def approval(self, key, decision, patch_sha256, paths, name="approval.json"):
        path = self.json_file(name, {"operation": "documentation-proposal", "project_id": "fixture", "proposal": key,
                                     "decision": decision, "patch_sha256": patch_sha256, "paths": paths,
                                     "authority_note": "Fixture decision; it claims no actual user approval."})
        return path, sha(Path(path).read_bytes())

    def decide(self, key, approval, **extra):
        path, digest = approval
        return self.call("documentation-proposal", key, "--approval", path, "--approval-sha256", digest, **extra)

    def rule_check(self, reserved, rules=RULES, recorded="rule_check_recorded", again=False):
        """Reserve, launch and record a fixture rule check; return the reservation."""
        source = reserved["source"]
        check = self.call("documentation-rulecheck", source, *(["--again"] if again else []),
                          status="rule_check_reserved")
        actor = "/root/claude_code/rulecheck_" + check["token"]
        reads = self.json_file("rule-reads.json", {"actor": actor, "role_files": check["role_files"]})
        self.call("rulecheck-start", source, "--token", check["token"], "--receipt",
                  self.claude_launch(check["description"] + " check", agent="arule001", use_id="toolu_rule",
                                     name="rule-launch.json"), "--role-reads", reads, status="rule_check_running")
        listed = Path(check["staging"]) / "AGENTS.rules.json"
        listed.write_text(json.dumps({"twin": TWIN, "rules": rules}))
        result = self.json_file("rule-result.json", {"source": source, "actor": actor, "rules": [
            {"twin": TWIN, "file": "AGENTS.rules.json", "sha256": sha(listed.read_bytes())}]})
        value = self.call("record-rulecheck", source, "--token", check["token"], "--receipt",
                          self.claude_completion(f"Rules {sha(Path(result).read_bytes())}", agent="arule001",
                                                 use_id="toolu_rule", name="rule-completed.json"),
                          "--result", result, status=recorded)
        return {**check, "rules_sha256": sha(listed.read_bytes()), "record": value}

    def ledger(self, check, rows=ROWS, unmatched=(), name="ledger.json", **changes):
        value = {"schema_version": 1, "kind": "documentation-rule-ledger", "source": check["source"], "twin": TWIN,
                 "reading_sha256": check["twins"][TWIN]["reading_sha256"], "rules_sha256": check["rules_sha256"],
                 "reviewer": "Fixture reviewer; claims no actual review.", "rows": rows, "unmatched": list(unmatched),
                 **changes}
        return self.call("documentation-ledger", check["source"], "--ledger", self.json_file(name, value))

    def checked(self, reserved):
        """A fixture rule check with an accepted ledger, so the governance twin may be committed."""
        self.assertEqual(self.ledger(self.rule_check(reserved))["decision"], "accepted")

    def changed(self, commit):
        return sorted(self.git("diff-tree", "-r", "--no-commit-id", "--name-only", commit).splitlines())


class Followup(DeliveryTests):
    def test_followup_commits_checked_twins_with_one_receipt(self):
        reserved = self.recorded(proposals=[])
        self.checked(reserved)
        source, head = reserved["source"], self.oid()
        done = self.call("documentation-followup", source, status="documentation_followup_recorded")
        commit = done["followup"]
        receipt = f"control_records/project-commit/followups/{source}-documentation.json"
        self.assertEqual(self.oid(), commit)
        self.assertEqual(self.git("rev-parse", "HEAD^"), head)
        self.assertEqual(self.git("log", "-1", "--format=%s", commit),
                         "Record human-readable documentation for " + source)
        self.assertIn("Project-Documentation-Source: " + source, self.git("log", "-1", "--format=%B", commit))
        self.assertEqual(self.changed(commit), ["HUMAN/AGENTS.html", receipt])
        proof = json.loads(self.git("show", f"{commit}:{receipt}"))
        self.assertEqual((proof["kind"], proof["source"], proof["parent"], sorted(proof["changes"])),
                         ("project-commit-documentation-followup", source, head, ["HUMAN/AGENTS.html"]))
        self.assertEqual(list(proof["rule_ledgers"]), [TWIN])
        self.assertEqual(proof["rule_ledgers"][TWIN]["sha256"], sha((self.folder / "ledger.json").read_bytes()))
        self.assertTrue(verify_documentation_followup(Repository(self.root), "fixture", commit))
        checked = subprocess.run([sys.executable, "-B", str(self.root / "tools/human_html.py"), "--project-root",
                                  str(self.root), "check", "AGENTS.md"], capture_output=True, text=True)
        self.assertEqual(json.loads(checked.stdout)["state"], "accepted", checked.stdout)
        self.assertEqual(self.git("status", "--porcelain"), "")
        self.assertEqual(self.call("status")["documentation"]["followups_pending"], [])
        # Neither stage loops on the follow-up.
        self.assertEqual(self.call("next-documentation")["class"], "generated")
        queued = [row["source"] for row in self.call("begin", "--mode", "local", "--baseline", self.base,
                                                      status="ready")["sources"]]
        self.assertIn(source, queued)
        self.assertNotIn(commit, queued)
        self.assertEqual(self.call("documentation-followup", source)["status"], "documentation_followup_done")

    def test_superseded_twin_is_skipped(self):
        reserved = self.recorded(proposals=[])
        newer = self.direct_commit({"AGENTS.md": "# Agents\n\nNewer.\n"})
        skipped = self.call("documentation-followup", reserved["source"], status="documentation_followup_not_needed")
        self.assertEqual((skipped["state"], skipped["skipped"]), ("superseded", [{"source": "AGENTS.md",
                                                                                   "reason": "superseded"}]))
        self.assertEqual(self.oid(), newer)

    def test_translation_with_other_headings_is_rejected(self):
        reserved = self.recorded(proposals=[], translation="# Other\n\nText.\n")
        held = self.call("documentation-followup", reserved["source"])
        self.assertEqual(held["code"], "twin_rejected")
        self.assertFalse((self.root / "HUMAN").exists())
        self.assertEqual(self.oid(), reserved["source"])

    def test_uncommitted_twin_edit_is_preserved(self):
        reserved = self.recorded(proposals=[])
        self.write("HUMAN/AGENTS.html", "<p>My notes.</p>\n")
        held = self.call("documentation-followup", reserved["source"])
        self.assertEqual(held["code"], "documentation_path_changed")
        self.assertEqual((self.root / "HUMAN/AGENTS.html").read_text(), "<p>My notes.</p>\n")
        self.assertEqual(self.oid(), reserved["source"])

    def test_a_commit_that_reuses_the_trailer_is_not_trusted(self):
        reserved = self.recorded(proposals=[])
        self.checked(reserved)
        commit = self.call("documentation-followup", reserved["source"])["followup"]
        message = self.git("log", "-1", "--format=%B", commit)
        self.write("HUMAN/AGENTS.html", (self.root / "HUMAN/AGENTS.html").read_text() + "<!-- edited -->\n")
        self.git("commit", "-a", "-m", message)
        edited = self.oid()
        self.assertFalse(verify_documentation_followup(Repository(self.root), "fixture", edited))
        queued = [row["source"] for row in self.call("begin", "--mode", "local", "--baseline", self.base,
                                                      status="ready")["sources"]]
        self.assertIn(edited, queued)


class Proposals(DeliveryTests):
    def test_governance_edit_becomes_a_proposal_and_no_commit(self):
        reserved = self.recorded(patch=PATCH)
        self.checked(reserved)
        followup = self.call("documentation-followup", reserved["source"], status="documentation_followup_recorded")
        self.assertNotIn("AGENTS.md", self.changed(followup["followup"]))
        self.assertEqual((self.root / "AGENTS.md").read_text(), SOURCE_TEXT)
        listed = self.call("status")["documentation"]["open_proposals"]
        self.assertEqual([(p["id"], p["kind"], p["paths"], p["summary"]) for p in listed],
                         [(reserved["token"] + ":agents-compact", "agent-markdown", ["AGENTS.md"], "Shorter AGENTS.md.")])

    def test_approved_proposal_enters_as_an_ordinary_source_commit(self):
        reserved = self.recorded(patch=PATCH)
        key = reserved["token"] + ":agents-compact"
        approved = self.decide(key, self.approval(key, "approve", sha(PATCH), ["AGENTS.md"]),
                               status="documentation_proposal_approved")
        self.assertEqual((self.root / "AGENTS.md").read_text(), NEW_TEXT)
        self.assertEqual(self.oid(), reserved["source"])
        status = self.call("status")["documentation"]
        self.assertEqual((status["open_proposals"], [p["id"] for p in status["approved_proposals"]]), ([], [key]))
        selection = self.json_file("selection.json", approved["selection"])
        began = self.call("begin", "--mode", "local", "--baseline", self.base, "--selection", selection,
                          "--message", approved["message"], status="ready")
        commit = began["source_commit"]["source"]
        self.assertEqual(self.git("show", f"{commit}:AGENTS.md") + "\n", NEW_TEXT)
        self.assertIn(commit, [row["source"] for row in began["sources"]])
        self.assertEqual(self.call("status")["documentation"]["approved_proposals"], [])
        job = self.call("next-documentation", status="documentation_reserved")
        self.assertEqual((job["source"], job["base"]), (commit, reserved["source"]))

    def test_decisions_need_the_exact_approval(self):
        reserved = self.recorded(patch=PATCH)
        key = reserved["token"] + ":agents-compact"
        path, _ = self.approval(key, "approve", sha(PATCH), ["AGENTS.md"])
        self.assertEqual(self.decide(key, (path, "0" * 64))["code"], "documentation_approval")
        other = self.approval(key, "approve", "1" * 64, ["AGENTS.md"], name="other.json")
        self.assertEqual(self.decide(key, other)["code"], "documentation_approval")
        paths = self.approval(key, "approve", sha(PATCH), ["SOUL.md"], name="paths.json")
        self.assertEqual(self.decide(key, paths)["code"], "documentation_approval")
        self.write("AGENTS.md", "# Agents\n\nMy local edit.\n")
        good = self.approval(key, "approve", sha(PATCH), ["AGENTS.md"], name="good.json")
        self.assertEqual(self.decide(key, good)["code"], "proposal_paths_changed")
        self.assertEqual((self.root / "AGENTS.md").read_text(), "# Agents\n\nMy local edit.\n")
        self.write("AGENTS.md", SOURCE_TEXT)
        declined = self.decide(key, self.approval(key, "decline", None, [], name="decline.json"),
                               status="documentation_proposal_declined")
        self.assertIsNone(declined["released"])
        self.assertEqual((self.root / "AGENTS.md").read_text(), SOURCE_TEXT)
        self.assertEqual(self.call("status")["documentation"]["open_proposals"], [])
        self.assertEqual(self.decide(key, good)["code"], "documentation_proposal_closed")

    def test_tool_fix_is_prepared_in_a_sparse_curator_worktree(self):
        reserved = self.recorded(patch=PATCH, kind="tool")
        key = reserved["token"] + ":agents-compact"
        ready = self.call("documentation-prepare", key, "--path", "SOUL.md", status="curator_worktree_ready")
        folder = Path(ready["worktree"])
        self.assertEqual(ready["branch"], f"curator/agents-compact-{reserved['token'][:8]}")
        files = sorted(p.relative_to(folder).as_posix() for p in folder.rglob("*")
                       if p.is_file() and ".git" not in p.relative_to(folder).parts)
        self.assertEqual(files, ["AGENTS.md", "SOUL.md"])
        self.assertEqual((folder / "AGENTS.md").read_text(), NEW_TEXT)
        self.assertEqual((self.root / "AGENTS.md").read_text(), SOURCE_TEXT)
        listed = self.call("status")["documentation"]["open_proposals"]
        self.assertEqual(listed[0]["prepared"], {"worktree": str(folder), "branch": ready["branch"]})
        declined = self.decide(key, self.approval(key, "decline", None, [], name="decline.json"),
                               status="documentation_proposal_declined")
        self.assertEqual(declined["released"], {"worktree_removed": True, "branch_kept": False})
        self.assertFalse(folder.exists())
        self.assertNotIn(ready["branch"], self.git("branch", "--list", "curator/*"))


if __name__ == "__main__":
    unittest.main()
