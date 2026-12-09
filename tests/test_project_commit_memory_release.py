"""A held memory intent that the owner never began can take a corrected reviewed payload.

Owner fixtures here are synthetic; they claim no actual run.
"""
import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))
import test_project_commit as fixture  # noqa: E402
import project_commit_owners as owners  # noqa: E402
from project_commit_git import Hold  # noqa: E402

KEY = "note/memory"


def bound(payload_sha256):
    return {"operation": "publish", "operation_id": "MEMOP-fixture-0001", "payload_sha256": payload_sha256,
            "trigger": "decision-recorded"}


class Checkpoint:
    def __init__(self):
        self.repo = object()
        self.saves = 0

    def save(self):
        self.saves += 1


class ReleaseRuleTests(unittest.TestCase):
    def held(self, **extra):
        return {"actions": {KEY: {"status": "started", "bound": bound("a" * 64), "before": None, "changes": {},
                                  "result": {}, **extra}}}

    def release(self, row, *, journal=None, payload="b" * 64):
        cp = Checkpoint()
        with patch.object(owners, "raw", return_value=journal) as read:
            owners.release_unstarted_memory(cp, row, KEY, bound(payload))
        return cp, read

    def test_an_unstarted_intent_takes_the_corrected_payload(self):
        row = self.held()
        cp, read = self.release(row)
        read.assert_called_once_with(cp.repo, owners.JOURNALS + "/MEMOP-fixture-0001.json", optional=True)
        self.assertEqual(row["released_actions"], [{"key": KEY, "bound": bound("a" * 64)}])
        self.assertEqual(owners.action_intent(cp, row, KEY, bound("b" * 64))["bound"], bound("b" * 64))

    def test_an_owner_journal_keeps_the_recorded_intent(self):
        row = self.held()
        cp, _ = self.release(row, journal=b"{}")
        self.assertNotIn("released_actions", row)
        with self.assertRaises(Hold) as held:
            owners.action_intent(cp, row, KEY, bound("b" * 64))
        self.assertEqual(held.exception.result["code"], "owner_action_changed")

    def test_recorded_changes_completion_or_the_same_payload_keep_the_intent(self):
        cases = [({"changes": {"MEMORY/MEM-20260908-A1B2C3D4.md": [None, "c" * 64]}}, "b" * 64),
                 ({"status": "complete"}, "b" * 64), ({}, "a" * 64)]
        for extra, payload in cases:
            with self.subTest(extra=extra, payload=payload[:1]):
                row = self.held(**extra)
                cp, read = self.release(row, payload=payload)
                self.assertIn(KEY, row["actions"])
                self.assertNotIn("released_actions", row)
                self.assertEqual(cp.saves, 0)
                read.assert_not_called()


@unittest.skipUnless(fixture.OWNERS_AVAILABLE, "Run with the installed project owner packages")
class ReleaseThroughOwnerTests(unittest.TestCase):
    def test_a_refused_payload_is_corrected_before_the_owner_starts(self):
        case = fixture.CommitTests()
        case.setUp()
        self.addCleanup(case.doCleanups)
        memory, _ = case.load_owners()
        path = "docs/design.md"
        source = case.direct_commit(path, "# Approved design\nUse scoped project records from current evidence.\n")
        case.begin()
        reserved, actor = case.start_review(source)
        subject = case.memory_subject(source, path, "publish", trigger="decision-recorded")
        self.assertEqual(case.deliver(reserved, actor, subjects=[subject], finish=False)["status"], "review_recorded")

        def attempt(record, name):
            payload = memory.make_payload(case.root, record)
            rel = f"control_records/{name}.json"
            case.write(rel, memory.json_bytes(payload))
            action = {"kind": "memory", "subject": subject["id"], "payload": rel, "actor": "/root",
                      "trigger": "decision-recorded", "grant_file": memory.make_grant(case.root, payload, suffix=name + "-grant")}
            return case.call("advance", source, "--action", case.json_file(name + "-action.json", action)), payload

        # A design source cannot support a verified outcome, so the owner refuses before its journal.
        refused, first = attempt(memory.make_record(case.root, level="verified_outcome"), "refused")
        self.assertEqual(refused["pending"][0]["owner_code"], "evidence_unqualified", refused)
        journal = case.root / owners.JOURNALS / (first["operation_id"] + ".json")
        self.assertFalse(journal.exists())
        done, second = attempt(memory.make_record(case.root), "corrected")
        self.assertEqual(done["status"], "complete", done)
        self.assertEqual(done["actions"][subject["id"] + "/memory"]["result"]["disposition"], "publish")
        self.assertTrue(journal.exists())
        state = json.loads((case.root / ".git/sys4ai-project-commit/state.json").read_text())
        released = state["reviews"][source]["released_actions"]
        self.assertEqual([(r["key"], r["bound"]["payload_sha256"]) for r in released],
                         [(subject["id"] + "/memory", fixture.digest(memory.json_bytes(first)))])
        self.assertNotEqual(first, second)


if __name__ == "__main__":
    unittest.main()
