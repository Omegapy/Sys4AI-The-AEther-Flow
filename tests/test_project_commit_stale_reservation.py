"""An undecided review whose role or policy inputs changed is reserved again under the current inputs.

Fixtures here are synthetic; they claim no actual run.
"""
import json
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import test_project_commit as fixture  # noqa: E402


class StaleReservationTests(unittest.TestCase):
    def setUp(self):
        self.case = fixture.CommitTests()
        self.case.setUp()
        self.addCleanup(self.case.doCleanups)

    def state(self):
        return json.loads((self.case.root / ".git/sys4ai-project-commit/state.json").read_text())

    def test_a_policy_change_retires_the_undecided_reservation(self):
        case = self.case
        source = case.direct_commit("editorial.md", "A source change\n")
        case.begin()
        stale, actor = case.start_review(source)
        case.direct_commit(fixture.CONTEXT_FILES[-1], "# A rewritten policy\n")

        self.assertEqual(case.deliver(stale, actor)["code"], "review_stale")
        fresh = case.call("next-review", status="review_reserved")
        self.assertEqual(fresh["packet"]["source"], source)
        self.assertNotEqual(fresh["token"], stale["token"])
        self.assertNotEqual(fresh["packet"]["context_files"], stale["packet"]["context_files"])
        retired = self.state()["retired_reviews"]
        self.assertEqual([(r["source"], r["token"], r["actor"]) for r in retired], [(source, stale["token"], actor)])
        # The retired token no longer leases.
        self.assertEqual(case.deliver(stale, actor)["status"], "pending")

        reserved, actor = case.start_review(source)
        self.assertEqual(reserved["token"], fresh["token"])
        self.assertEqual(case.deliver(reserved, actor)["status"], "complete")

    def test_a_current_or_decided_reservation_is_kept(self):
        case = self.case
        source = case.direct_commit("editorial.md", "A source change\n")
        case.begin()
        reserved, actor = case.start_review(source)
        self.assertEqual(case.call("next-review", status="review_running")["token"], reserved["token"])
        self.assertEqual(case.deliver(reserved, actor, finish=False)["status"], "review_recorded")
        case.direct_commit(fixture.CONTEXT_FILES[-1], "# A rewritten policy\n")
        case.call("next-review")
        self.assertNotIn("retired_reviews", self.state())
        self.assertEqual(self.state()["reviews"][source]["token"], reserved["token"])


if __name__ == "__main__":
    unittest.main()
