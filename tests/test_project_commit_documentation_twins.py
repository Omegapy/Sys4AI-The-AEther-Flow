"""Twins stay current through the commit stage: status reports them, and only the stage refreshes them.

Receipts and ledgers here are synthetic fixtures; they claim no actual launch or review.
"""
import json
from pathlib import Path
import subprocess
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from test_project_commit_documentation_followup import DeliveryTests, TWIN  # noqa: E402

CHANGED = "# Agents\n\nRun the check. Stop. Log it.\n"
CHANGED_PLAIN = "# Agents\n\nRun the check, then stop and log the result.\n"
CHANGED_RULES = [{"id": "R1", "section": "# Agents", "rule": "Run the check, then stop and log the result.",
                  "quote": "Run the check, then stop and log the result."}]
CHANGED_ROWS = [{"source_rule": {"section": 0, "quote": quote}, "check_rules": ["R1"], "verdict": "match", "note": ""}
                for quote in ("Run the check.", "Stop.", "Log it.")]
EMPTY = {"missing": [], "stale": [], "edited": [], "unverified": [], "other": [], "orphans": []}


class Twins(DeliveryTests):
    def twins(self):
        return self.call("status", status="ok")["twins"]

    def delivered_once(self):
        reserved = self.recorded(proposals=[])
        self.checked(reserved)
        return self.call("documentation-followup", reserved["source"],
                         status="documentation_followup_recorded")["followup"]

    def helper_check(self):
        done = subprocess.run([sys.executable, "-B", str(self.root / "tools/human_html.py"), "--project-root",
                               str(self.root), "check", "AGENTS.md"], capture_output=True, text=True)
        return json.loads(done.stdout)

    def test_a_changed_source_is_refreshed_only_by_the_stage(self):
        self.assertEqual(self.twins(), {"state": "pending", "current": 0, **EMPTY, "missing": [TWIN]})
        self.delivered_once()
        self.assertEqual(self.twins(), {"state": "current", "current": 1, **EMPTY})
        # A real source change makes the twin stale, and the next packet lists it.
        source = self.direct_commit({"AGENTS.md": CHANGED})
        self.assertEqual(self.twins(), {"state": "pending", "current": 0, **EMPTY, "stale": [TWIN]})
        self.assertEqual(self.helper_check()["findings"][0]["code"], "stale")
        reserved = self.call("next-documentation", status="documentation_reserved")
        packet = json.loads(Path(reserved["packet_file"]).read_text())
        self.assertEqual((reserved["source"], packet["twins"]),
                         (source, [{"source": "AGENTS.md", "state": "stale", "twin": TWIN}]))
        actor = self.start(reserved)
        self.assertEqual(self.deliver(reserved, actor, proposals=[], translation=CHANGED_PLAIN)["status"],
                         "documentation_recorded")
        check = self.rule_check(reserved, rules=CHANGED_RULES)
        self.assertEqual(self.ledger(check, rows=CHANGED_ROWS)["decision"], "accepted")
        refreshed = self.call("documentation-followup", source, status="documentation_followup_recorded")
        self.assertEqual(refreshed["paths"][0], TWIN)
        self.assertEqual(self.twins(), {"state": "current", "current": 1, **EMPTY})
        self.assertEqual(self.helper_check(), {"state": "accepted", "findings": []})
        page = (self.root / TWIN).read_text()
        self.assertIn(f'<meta name="sys4ai-twin-source-commit" content="{source}">', page)

    def test_a_hand_edited_twin_is_reported(self):
        self.delivered_once()
        page = (self.root / TWIN).read_text()
        # A prose edit passes the helper's checks, but status reports it.
        self.write(TWIN, page.replace("Run the check, then stop.", "Run the check, then go home."))
        self.assertEqual(self.helper_check()["state"], "accepted")
        self.assertEqual(self.twins(), {"state": "pending", "current": 0, **EMPTY, "edited": [TWIN]})
        # Committing the edit by hand does not make it current.
        self.git("commit", "-a", "-m", "Edit the twin by hand")
        self.assertEqual(self.twins(), {"state": "pending", "current": 0, **EMPTY, "unverified": [TWIN]})
        # An edit of the embedded agent text is rejected by the helper's check.
        self.write(TWIN, page.replace("Run the check. Stop.", "Run the check."))
        self.assertIn("agent_text_changed", {f["code"] for f in self.helper_check()["findings"]})
        self.write(TWIN, page)
        self.write("HUMAN/stray.html", "<html></html>\n")
        self.assertEqual(self.twins()["orphans"], ["HUMAN/stray.html"])

    def test_status_without_a_twin_scope_has_no_twin_report(self):
        (self.root / "human-html.json").unlink()
        self.git("commit", "-a", "-m", "Remove the twin scope")
        self.assertNotIn("twins", self.call("status", status="ok"))


if __name__ == "__main__":
    unittest.main()
