"""Rule check of governance twins: plain-English input, a second agent, and a rule-by-rule ledger.

Receipts and ledgers here are synthetic fixtures; they claim no actual launch or review.
"""
import json
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from test_project_commit_documentation_followup import DeliveryTests, ROWS, RULES, TWIN  # noqa: E402
from test_project_commit_documentation_job import sha  # noqa: E402
from project_commit_documentation_rules import governance  # noqa: E402

DROPPED = "# Agents\n\nRun the check.\n"


class RuleCheck(DeliveryTests):
    def test_checker_input_is_plain_english_only(self):
        reserved = self.recorded(proposals=[])
        check = self.call("documentation-rulecheck", reserved["source"], status="rule_check_reserved")
        folder = Path(check["input"]).parent
        files = sorted(p.relative_to(folder).as_posix() for p in folder.rglob("*") if p.is_file())
        self.assertEqual(files, ["input/AGENTS.txt", "role/AGENTS.md", "role/ROLE.md"])
        text = (folder / "input/AGENTS.txt").read_text()
        # Headings and the translation only: no Markdown sentence, page markup or agent text.
        self.assertEqual(text, "# Agents\n\nRun the check, then stop.\n")
        self.assertNotIn("Run the check. Stop.", text)
        self.assertEqual(check["twins"][TWIN], {"source": "AGENTS.md", "input": "AGENTS.txt",
                                                "reading_sha256": sha(text)})
        for path, digest in check["role_files"].items():
            self.assertEqual(sha((folder / "role" / Path(path).name).read_bytes()), digest)
        self.assertEqual(check["description"], "rulecheck_" + check["token"])
        # Asking again returns the same reservation.
        again = self.call("documentation-rulecheck", reserved["source"], status="rule_check_reserved")
        self.assertEqual(again["token"], check["token"])
        self.assertEqual(self.call("status")["documentation"]["rule_checks"],
                         [{"source": reserved["source"], "state": "reserved", "ledgers": {}}])

    def test_dropped_rule_is_caught_and_the_followup_holds(self):
        reserved = self.recorded(proposals=[], translation=DROPPED)
        check = self.rule_check(reserved, rules=[{"id": "R1", "section": "# Agents", "rule": "Run the check.",
                                                  "quote": "Run the check."}])
        rows = [ROWS[0], {"source_rule": {"section": 0, "quote": "Stop."}, "check_rules": [], "verdict": "missing",
                          "note": "The plain text never says to stop."}]
        ledger = self.ledger(check, rows=rows)
        self.assertEqual((ledger["status"], ledger["decision"]), ("rule_ledger_recorded", "rejected"))
        self.assertEqual([(m["verdict"], m["quote"]) for m in ledger["mismatches"]], [("missing", "Stop.")])
        held = self.call("documentation-followup", reserved["source"])
        self.assertEqual((held["code"], held["twins"]), ("rule_check_pending", [{"twin": TWIN, "ledger": "rejected"}]))
        self.assertFalse((self.root / "HUMAN").exists())
        self.assertEqual(self.oid(), reserved["source"])
        self.assertEqual(self.call("status")["documentation"]["rule_checks"],
                         [{"source": reserved["source"], "state": "recorded", "ledgers": {TWIN: "rejected"}}])
        # The Director may deliver the job without the rejected twin; it stays missing until its source changes.
        left = self.call("documentation-followup", reserved["source"], "--leave-out", TWIN,
                         status="documentation_followup_not_needed")
        self.assertEqual((left["state"], left["skipped"]),
                         ("left_out", [{"source": "AGENTS.md", "reason": "rule_check_rejected"}]))
        self.assertFalse((self.root / "HUMAN").exists())
        self.assertEqual(self.call("status")["documentation"]["followups_pending"], [])

    def test_only_a_rejected_twin_can_be_left_out(self):
        reserved = self.recorded(proposals=[])
        self.checked(reserved)
        held = self.call("documentation-followup", reserved["source"], "--leave-out", TWIN)
        self.assertEqual(held["code"], "documentation_leave_out")
        self.assertEqual(self.oid(), reserved["source"])

    def test_a_listed_rule_must_quote_the_plain_text(self):
        reserved = self.recorded(proposals=[])
        # The Markdown sentence, which the checker can know from elsewhere but the plain text does not contain.
        source_quote = [{"id": "R1", "section": "# Agents", "rule": "Stop.", "quote": "Run the check. Stop."}]
        first = self.rule_check(reserved, rules=source_quote, recorded=None)
        self.assertEqual((first["record"]["code"], first["record"]["rule"]), ("rule_check_quote", "R1"))
        self.assertEqual(self.call("status")["documentation"]["rule_checks"][0]["state"], "running")
        # A running check is kept unless the Director drops it with --again.
        self.assertEqual(self.call("documentation-rulecheck", reserved["source"])["token"], first["token"])
        wrong_section = [{**RULES[0], "section": "## Startup"}]
        again = self.rule_check(reserved, rules=wrong_section, recorded=None, again=True)
        self.assertEqual(again["record"]["code"], "rule_check_quote")
        recorded = self.rule_check(reserved, again=True)
        self.assertNotEqual(again["token"], recorded["token"])
        self.assertEqual(self.ledger(recorded)["decision"], "accepted")

    def test_a_ledger_must_compare_rule_by_rule(self):
        reserved = self.recorded(proposals=[])
        rules = [{"id": "R1", "section": "# Agents", "rule": "Run the check, then stop.",
                  "quote": "Run the check, then stop."},
                 {"id": "R2", "section": "# Agents", "rule": "Stop after the check.", "quote": "then stop"}]
        check = self.rule_check(reserved, rules=rules)
        refused = {
            "a count alone": self.ledger(check, rows=[]),
            "a paraphrased quote": self.ledger(check, rows=[{**ROWS[0], "source_rule": {"section": 0,
                                                                                        "quote": "Run all checks."}}]),
            "an unknown checker rule": self.ledger(check, rows=[{**ROWS[0], "check_rules": ["R9"]}]),
            "an unlisted checker rule": self.ledger(check),
            "another rule list": self.ledger(check, unmatched=[{"id": "R2", "verdict": "added", "note": ""}],
                                             rules_sha256="0" * 64),
            "another reading": self.ledger(check, unmatched=[{"id": "R2", "verdict": "added", "note": ""}],
                                           reading_sha256="0" * 64),
        }
        self.assertEqual({k: v.get("code") for k, v in refused.items()}, dict.fromkeys(refused, "rule_ledger"))
        added = self.ledger(check, unmatched=[{"id": "R2", "verdict": "added", "note": "Not in the Markdown."}])
        self.assertEqual((added["decision"], added["mismatches"]),
                         ("rejected", [{"rule": "R2", "verdict": "added", "note": "Not in the Markdown."}]))
        restated = self.ledger(check, unmatched=[{"id": "R2", "verdict": "restated", "note": "Repeats R1."}])
        self.assertEqual(restated["decision"], "accepted")
        self.assertEqual(self.call("documentation-followup", reserved["source"])["status"],
                         "documentation_followup_recorded")

    def test_a_checker_misread_is_recorded_without_rejecting_a_faithful_twin(self):
        reserved = self.recorded(proposals=[])
        # The checker's statement adds a condition its passage does not state; the plain text keeps the rule.
        wrong = [{"id": "R1", "section": "# Agents", "rule": "Run the check only on request, then stop.",
                  "quote": "Run the check, then stop."}]
        check = self.rule_check(reserved, rules=wrong)
        misread = {**ROWS[0], "verdict": "misread", "reading_quote": "Run the check",
                   "note": "R1 adds 'only on request'; the input states no condition."}
        refused = {
            "no input passage": self.ledger(check, rows=[{k: v for k, v in misread.items() if k != "reading_quote"},
                                                         ROWS[1]]),
            "a passage the input lacks": self.ledger(check, rows=[{**misread, "reading_quote": "Run the check."},
                                                                  ROWS[1]]),
            "no note": self.ledger(check, rows=[{**misread, "note": " "}, ROWS[1]]),
            "an input passage on a match row": self.ledger(check, rows=[{**ROWS[0], "reading_quote": "Run the check"},
                                                                         ROWS[1]]),
        }
        self.assertEqual({k: v.get("code") for k, v in refused.items()}, dict.fromkeys(refused, "rule_ledger"))
        value = self.ledger(check, rows=[misread, ROWS[1]])
        listed = [{"row": 0, "quote": "Run the check.", "check_rules": ["R1"], "reading_quote": "Run the check",
                   "note": misread["note"]}]
        self.assertEqual((value["decision"], value["mismatches"], value["misreads"]), ("accepted", [], listed))
        # A real change still rejects the twin; a misread row cannot hide it.
        missing = {"source_rule": {"section": 0, "quote": "Stop."}, "check_rules": [], "verdict": "missing",
                   "note": "Dropped."}
        self.assertEqual(self.ledger(check, rows=[misread, missing], name="rejected.json")["decision"], "rejected")
        self.assertEqual(self.ledger(check, rows=[misread, ROWS[1]])["decision"], "accepted")
        done = self.call("documentation-followup", reserved["source"], status="documentation_followup_recorded")
        receipt = f"control_records/project-commit/followups/{reserved['source']}-documentation.json"
        proof = json.loads(self.git("show", f"{done['followup']}:{receipt}"))
        self.assertEqual(proof["rule_ledgers"][TWIN]["misreads"], listed)

    def test_the_rule_check_needs_a_second_agent(self):
        reserved = self.recorded(proposals=[])
        check = self.call("documentation-rulecheck", reserved["source"], status="rule_check_reserved")
        actor = "/root/claude_code/rulecheck_" + check["token"]
        reads = self.json_file("rule-reads.json", {"actor": actor, "role_files": check["role_files"]})
        # The translator's own agent ID with the rule-check name.
        same = self.claude_launch(check["description"] + " check", use_id="toolu_rule", name="rule-launch.json")
        value = self.call("rulecheck-start", reserved["source"], "--token", check["token"], "--receipt", same,
                          "--role-reads", reads)
        self.assertEqual(value["code"], "rule_check_actor")
        override = self.claude_launch(check["description"] + " check", agent="arule001", use_id="toolu_rule",
                                      name="override.json", extra={"model": "other"})
        value = self.call("rulecheck-start", reserved["source"], "--token", check["token"], "--receipt", override,
                          "--role-reads", reads)
        self.assertEqual(value["code"], "native_settings")

    def test_only_root_governance_and_policies_are_checked(self):
        self.assertEqual([p for p in ("AGENTS.md", "SOUL.md", "Policies/agent-markdown.md", "Roles/x/ROLE.md",
                                      "docs/guide.md", ".agents/skills/memory/SKILL.md", "Policies/notes.txt")
                          if governance(p)], ["AGENTS.md", "SOUL.md", "Policies/agent-markdown.md"])


if __name__ == "__main__":
    unittest.main()
