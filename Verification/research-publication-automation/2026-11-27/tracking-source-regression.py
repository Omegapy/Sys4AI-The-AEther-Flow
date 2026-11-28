"""Exercise local research review of an exact commit from a tracking ref."""
import importlib.util
import json
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path("tests").resolve()))
fixture = Path("Verification/accepted-research-publication/TASK-20261127-6492A86D"
               "/work/implementation/evidence/test_research_intake.py").resolve()
spec = importlib.util.spec_from_file_location("research_intake_fixture", fixture)
assert spec and spec.loader
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class TrackingSourceTest(module.ResearchIntakeTests):
    def test_recovery_without_moving_checkout(self):
        from test_project_commit import git, oid

        handoff = self.qualified_article()
        self.write("publication-handoff.json", json.dumps(handoff))
        git(self.root, "add", "--all")
        git(self.root, "commit", "-m", "Previously delivered article")
        source = oid(self.root)
        tracking_ref = "refs/remotes/origin/main"
        git(self.root, "update-ref", tracking_ref, source)
        git(self.root, "update-ref", "refs/heads/main", self.base, source)
        original_index = (self.root / ".git/index").read_bytes()

        arguments = ("register-research", "--baseline", self.base, "--handoff", "publication-handoff.json")
        waiting = self.call(*arguments, status="awaiting_source_commit")
        self.assertIsNone(waiting["source"])
        registered = self.call(*arguments, "--source-ref", tracking_ref, status="registered")
        self.assertEqual(registered["source"], source)
        self.assertEqual(registered["review_id"], waiting["review_id"])
        review = self.call("next-review", "--source", registered["review_id"], status="review_reserved")
        self.assertEqual(review["packet"]["source_ref"], tracking_ref)
        self.assertEqual(review["packet"]["source"], source)
        self.assertEqual(self.call(*arguments, status="registered")["review_id"], registered["review_id"])
        self.assertEqual(
            self.call("next-review", "--source", registered["review_id"], status="review_reserved")["token"],
            review["token"],
        )
        self.assertEqual(oid(self.root), self.base)
        self.assertEqual(oid(self.root, tracking_ref), source)
        self.assertEqual((self.root / ".git/index").read_bytes(), original_index)

        git(self.root, "update-ref", tracking_ref, self.base, source)
        held = self.call("next-review", "--source", registered["review_id"], status="pending")
        self.assertEqual(held["code"], "article_source_unreachable")


if __name__ == "__main__":
    suite = unittest.TestSuite([TrackingSourceTest("test_recovery_without_moving_checkout")])
    sys.exit(not unittest.TextTestRunner(verbosity=2).run(suite).wasSuccessful())
