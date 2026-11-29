"""Exercise the goal owner without invoking native or external services."""

from dataclasses import replace
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from threading import Event, Thread
import unittest
from unittest.mock import patch

SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(SCRIPTS))

from goal_authority import authorize_commit, owner_call, reserve_decision
from goal_recommendations import (
    RecommendationAssignment, read_recommendation, record_disposition, submit_recommendation,
)
from goal_state import (
    ActorObservation, GoalError, GoalStore, ProjectionPending, UserInvocation, canonical_bytes,
    control_request, digest, sha256,
)


class GoalStateTest(unittest.TestCase):
    def setUp(self):
        work = TemporaryDirectory()
        self.addCleanup(work.cleanup)
        self.root = Path(work.name).resolve()
        (self.root / "project.json").write_text('{"project_id":"goal-fixture"}\n')
        self.store = GoalStore(self.root)
        self.repo = {"project_id": "goal-fixture", "root": str(self.root), "git_dir": str(self.root / ".git"),
                     "git_common_dir": str(self.root / ".git"), "branch": "refs/heads/test"}
        patcher = patch.object(self.store, "_repository", return_value=self.repo)
        patcher.start()
        self.addCleanup(patcher.stop)
        self.when = "2026-11-27T20:00:00+00:00"
        self.observation = self.file(".sys4ai/pursue-goal/runtime-1.json", {"kind": "fixture"})
        self.source = self.file("Research/evidence.json", {"kind": "fixture source"})
        self.target = self.file("TRDs/draft.json", {"revision": 1})
        self.assigned = self.file("Research/assignment.json", {"kind": "fixture role assignment"})
        self.destination = {"remote": "fixture", "ref": "refs/heads/qualified", "endpoint_sha256": "f" * 64}
        self.scope = {
            "objective": "Inspect a bounded assumption.",
            "criteria": {"scope": "Record the exact admissible case."},
            "exclusions": ["Publication outside the selected fixture"],
            "scientific_scope": {"mode": "fixed-assumption-audit", "protected_premises": ["Frozen domain"],
                                 "target": "Consequence at the selected model"},
            "grants": [{"owner": "trd", "operation": "approve", "paths": ["TRDs"]},
                       {"owner": "git", "operation": "push", "paths": ["Research"]}],
            "resource_limits": {"time_seconds": 120},
            "continuation": "explicit-resume",
            "destination": self.destination,
        }
        self.actor = ActorObservation(actor="/root", generation=1, session="fixture-1",
                                      observed_at=self.when, evidence=self.observation)
        self.call = owner_call("trd", "approve", {"id": "TRD-1", "path": self.target["path"],
                                                 "revision": 1, "sha256": self.target["sha256"]},
                               {"transition": "trd_done"}, ["TRDs/draft.json"])

    def file(self, relative, value):
        path = self.root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        content = canonical_bytes(value)
        path.write_bytes(content)
        return {"path": relative, "sha256": sha256(content)}

    def user(self, action, value, event_id="user-fixture-event-1"):
        return UserInvocation(action=action, goal_id="goal-one", event_id=event_id, observed_at=self.when,
                              request_sha256=digest(value), message_sha256="c" * 64)

    def create(self):
        return self.store.create("goal-one", self.scope, invocation=self.user("start", self.scope),
                                 actor=self.actor)

    def reserve(self):
        current = self.store.show("goal-one")
        return reserve_decision(self.store, "goal-one", current.revision, current.sha256,
                                actor=self.actor, call=self.call, evidence=[self.source],
                                rationale="Reviewed the exact educational fixture.")

    def observe(self, reference, outcome, receipt):
        current = self.store.show("goal-one")
        return self.store.reconcile_operation(
            "goal-one", current.revision, current.sha256, actor=self.actor,
            operation_id=reference["operation_id"], outcome=outcome,
            observation={"owner": "trd", "target_id": "TRD-1", "revision": 2,
                         "observed_at": self.when, "receipt": receipt,
                         "operation_id": reference["operation_id"]},
        )

    def revoke(self, current):
        request = control_request("goal-one", "revoke", current.revision, current.sha256, "Fixture revocation")
        return self.store.control("goal-one", current.revision, current.sha256, action="revoke",
                                  reason="Fixture revocation", invocation=self.user("revoke", request))

    def test_create_replay_stale_revision_and_fresh_process(self):
        snapshot = self.create()
        self.assertEqual(snapshot.revision, 1)
        self.assertEqual(self.create().sha256, snapshot.sha256)
        with self.assertRaisesRegex(GoalError, "another request"):
            self.store.create("another", self.scope, invocation=replace(
                self.user("start", self.scope), goal_id="another", request_sha256="e" * 64), actor=self.actor)
        with self.assertRaisesRegex(GoalError, "exact goal revision"):
            self.store.repair_projections("goal-one", 1, "0" * 64)
        result = subprocess.run([sys.executable, "-B", str(SCRIPTS / "goal_state.py"),
                                 "--project-root", str(self.root), "show", "goal-one"],
                                capture_output=True, check=True, text=True)
        self.assertEqual(json.loads(result.stdout)["sha256"], snapshot.sha256)
        self.assertIn("goal-one", (self.root / "GOALS/INDEX.md").read_text())

    def test_projection_failure_preserves_canonical_owner_result(self):
        with patch.object(self.store, "_project", side_effect=OSError("fixture projection fault")):
            with self.assertRaises(ProjectionPending) as raised:
                self.create()
        current = self.store.show("goal-one")
        self.assertEqual(current.sha256, raised.exception.sha256)
        self.assertEqual(self.store.repair_projections("goal-one", current.revision, current.sha256).sha256,
                         current.sha256)
        self.assertTrue((self.root / "GOALS/goal-one/GOAL.md").exists())

    def test_current_commit_window_rechecks_call_actor_evidence_and_target(self):
        self.create()
        reference = self.reserve()
        self.assertEqual(self.reserve(), reference)
        mismatched = {**self.call, "arguments_sha256": "0" * 64}
        with self.assertRaisesRegex(GoalError, "arguments changed"):
            with authorize_commit(self.store, reference, actor=self.actor, call=mismatched):
                self.fail("A changed request cannot enter this window.")
        with self.assertRaisesRegex(GoalError, "actor or session differs"):
            with authorize_commit(self.store, reference, actor=replace(self.actor, generation=2), call=self.call):
                self.fail("A foreign generation cannot enter this window.")
        (self.root / self.target["path"]).write_bytes(b"new target")
        with self.assertRaisesRegex(GoalError, "evidence bytes changed"):
            with authorize_commit(self.store, reference, actor=self.actor, call=self.call):
                self.fail("Changed target bytes cannot enter this window.")
        self.file(self.target["path"], {"revision": 1})
        (self.root / self.source["path"]).write_bytes(b"new evidence")
        with self.assertRaisesRegex(GoalError, "evidence bytes changed"):
            with authorize_commit(self.store, reference, actor=self.actor, call=self.call):
                self.fail("Changed evidence cannot enter this window.")

    def test_partial_commit_cannot_repeat_and_recovers_original_operation(self):
        self.create()
        reference = self.reserve()
        with self.assertRaisesRegex(RuntimeError, "interrupted"):
            with authorize_commit(self.store, reference, actor=self.actor, call=self.call):
                raise RuntimeError("interrupted after the commit-window marker")
        with self.assertRaisesRegex(GoalError, "unconsumed"):
            with authorize_commit(self.store, reference, actor=self.actor, call=self.call):
                self.fail("Do not repeat an uncertain effect.")
        partial = self.observe(reference, "partial", self.file("TRDs/owner-partial.json", {"revision": 2}))
        self.assertEqual(partial.state["pending_operation"], reference["operation_id"])
        with self.assertRaisesRegex(GoalError, "before advancing"):
            self.store.checkpoint("goal-one", partial.revision, partial.sha256, actor=self.actor,
                                  checkpoint=partial.state["checkpoint"])
        done = self.observe(reference, "committed", self.file("TRDs/owner-complete.json", {"revision": 2}))
        recorded = done.state["operations"][reference["operation_id"]]
        self.assertIsNone(done.state["pending_operation"])
        self.assertEqual(len(recorded["history"]), 1)
        self.assertEqual(recorded["status"], "committed")

    def test_revocation_before_commit_refuses_the_saved_intent(self):
        self.create()
        reference = self.reserve()
        self.revoke(self.store.show("goal-one"))
        with self.assertRaisesRegex(GoalError, "no authority"):
            with authorize_commit(self.store, reference, actor=self.actor, call=self.call):
                self.fail("Revoked authority must not reach the owner.")

    def test_revocation_orders_after_an_admitted_window(self):
        self.create()
        reference = self.reserve()
        placed, release, attempted, revoked = Event(), Event(), Event(), Event()
        errors = []

        def commit():
            try:
                with authorize_commit(self.store, reference, actor=self.actor, call=self.call):
                    placed.set()
                    if not release.wait(4):
                        raise RuntimeError("fixture timed out")
            except Exception as exc:
                errors.append(exc)

        def revoke():
            try:
                snapshot = self.store.show("goal-one")
                attempted.set()
                self.revoke(snapshot)
                revoked.set()
            except Exception as exc:
                errors.append(exc)

        publisher = Thread(target=commit)
        stopper = Thread(target=revoke)
        publisher.start()
        try:
            self.assertTrue(placed.wait(3))
            stopper.start()
            self.assertTrue(attempted.wait(3))
            self.assertFalse(revoked.wait(0.1))
        finally:
            release.set()
            publisher.join(5)
            if stopper.ident is not None:
                stopper.join(5)
        self.assertFalse(errors)
        self.assertTrue(revoked.is_set())
        final = self.observe(reference, "committed", self.file("TRDs/committed.json", {"revision": 2}))
        self.assertTrue(final.state["revoked"])
        self.assertEqual(final.state["operations"][reference["operation_id"]]["status"], "committed")

    def test_wrong_destination_and_symlink_escape_fail_before_admission(self):
        self.create()
        current = self.store.show("goal-one")
        different = {**self.destination, "ref": "refs/heads/another"}
        wrong = owner_call("git", "push", {"id": "range", "path": None,
                           "revision": "a" * 40, "sha256": None}, {}, ["Research/evidence.json"], different)
        with self.assertRaisesRegex(GoalError, "destination changed"):
            reserve_decision(self.store, "goal-one", current.revision, current.sha256, actor=self.actor,
                             call=wrong, evidence=[self.source], rationale="Fixture changed destination.")
        (self.root / "TRDs/link").symlink_to(self.root / "Research", target_is_directory=True)
        escaped = owner_call("trd", "approve", {"id": "another", "path": None,
                             "revision": "new", "sha256": None}, {}, ["TRDs/link/child"])
        with self.assertRaisesRegex(GoalError, "unsafe ancestor"):
            reserve_decision(self.store, "goal-one", current.revision, current.sha256, actor=self.actor,
                             call=escaped, evidence=[self.source], rationale="Fixture symlink scope.")

    def test_resume_and_mandate_revision_keep_original(self):
        created = self.create()
        request = control_request("goal-one", "pause", created.revision, created.sha256, "Fixture pause")
        paused = self.store.control("goal-one", created.revision, created.sha256, action="pause",
                                    reason="Fixture pause", invocation=self.user("pause", request))
        changed = {**self.scope, "resource_limits": {"time_seconds": 90}}
        request = {"revision": paused.revision, "sha256": paused.sha256, "scope": changed}
        revised = self.store.amend_mandate("goal-one", paused.revision, paused.sha256, changed,
                                          invocation=self.user("amend", request))
        self.assertEqual(revised.mandate["revision"], 2)
        self.assertEqual(revised.state["original_mandate"], created.state["original_mandate"])
        request = control_request("goal-one", "resume", revised.revision, revised.sha256, "Reopen fixture")
        resumed = self.store.resume("goal-one", revised.revision, revised.sha256, reason="Reopen fixture",
                                    invocation=self.user("resume", request), ownership_evidence=[self.assigned],
                                    actor=replace(self.actor, generation=2, session="fixture-2"))
        self.assertEqual(resumed.state["execution"]["generation"], 2)
        with self.assertRaisesRegex(GoalError, "actor or session differs"):
            self.store.checkpoint("goal-one", resumed.revision, resumed.sha256, actor=self.actor,
                                  checkpoint=resumed.state["checkpoint"])

    def test_changed_scientific_scope_invalidates_current_criteria_and_keeps_history(self):
        created = self.create()
        met = self.store.checkpoint("goal-one", created.revision, created.sha256, actor=self.actor,
                                    checkpoint={**created.state["checkpoint"], "criteria": {
                                        "scope": {"status": "met", "evidence": [self.source]},
                                    }})
        request = control_request("goal-one", "pause", met.revision, met.sha256, "Fixture pause")
        paused = self.store.control("goal-one", met.revision, met.sha256, action="pause",
                                    reason="Fixture pause", invocation=self.user("pause", request))
        changed = {**self.scope, "scientific_scope": {**self.scope["scientific_scope"],
                   "target": "A different scientific scope"}}
        request = {"revision": paused.revision, "sha256": paused.sha256, "scope": changed}
        revised = self.store.amend_mandate("goal-one", paused.revision, paused.sha256, changed,
                                          invocation=self.user("amend", request))
        self.assertEqual(revised.state["checkpoint"]["criteria"]["scope"]["status"], "unmet")
        archived, checksum = self.store._json(revised.state["checkpoints"][-1]["path"])
        self.assertEqual(checksum, revised.state["checkpoints"][-1]["sha256"])
        self.assertEqual(archived["checkpoint"]["criteria"]["scope"]["status"], "met")

    def test_registration_checkpoint_retains_distinct_review_ids_for_one_commit(self):
        created = self.create()
        first = {"handoff": self.source, "review_id": None, "source": None,
                 "pending_gate": "awaiting_source_commit", "receipts": [self.assigned]}
        checkpoint = {**created.state["checkpoint"], "research": [first]}
        awaiting = self.store.checkpoint("goal-one", created.revision, created.sha256,
                                         actor=self.actor, checkpoint=checkpoint)
        first = {**first, "review_id": "research-1", "source": "a" * 40, "pending_gate": "review"}
        second = {**first, "review_id": "research-2", "handoff": self.target}
        rebound = self.store.checkpoint("goal-one", awaiting.revision, awaiting.sha256,
                                        actor=self.actor, checkpoint={**checkpoint, "research": [first, second]})
        self.assertEqual(len(rebound.state["checkpoint"]["research"]), 2)
        self.assertEqual(len(rebound.state["checkpoints"]), 2)
        prior, _ = self.store._json(rebound.state["checkpoints"][-1]["path"])
        self.assertIsNone(prior["checkpoint"]["research"][0]["source"])

    def test_recommendation_author_version_disposition_and_failed_repeat(self):
        current = self.create()
        author = replace(self.actor, actor="/root/formulator")
        proposal = {"criterion_id": "scope", "route_id": "same-route", "question": "How narrow is the case?",
                    "study": "Audit one model", "contribution": "Checks the cited criterion",
                    "sources": [self.source], "assumptions": ["Frozen domain"], "conditions": ["Case one"],
                    "dependencies": ["Exact definition"], "alternatives": ["Second boundary"],
                    "cost": "One review", "acceptance": "Current source or counterexample",
                    "stop_rule": "Hold on missing evidence", "hypothesis": "The cited case is allowed",
                    "repeat_basis": None}

        def submit(snapshot, payload, supersedes=None, observed=author):
            assignment = RecommendationAssignment(assignment_id="role-1", role="recommendations-formulator",
                                                  author=author.actor, goal_id="goal-one",
                                                  goal_revision=snapshot.revision, goal_sha256=snapshot.sha256,
                                                  cycle=1, evidence=self.assigned, observed_at=self.when)
            return submit_recommendation(self.store, "goal-one", snapshot.revision, snapshot.sha256,
                                         recommendation_id="recommendation-one", assignment=assignment,
                                         actor=observed, proposal=payload, supersedes=supersedes)

        with self.assertRaisesRegex(GoalError, "distinct recommendation assignment"):
            submit(current, proposal, observed=self.actor)
        first = submit(current, proposal)
        self.assertEqual(first, submit(current, proposal))
        for status in ("accepted", "failed"):
            current = record_disposition(self.store, "goal-one", current.revision, current.sha256,
                                         actor=self.actor, recommendation=first, status=status,
                                         rationale="Reviewed the fixture disposition.", evidence=[self.source])
        with self.assertRaisesRegex(GoalError, "different basis"):
            submit(current, proposal, first)
        changed = {**proposal, "conditions": ["Case two"],
                   "repeat_basis": {"kind": "changed-conditions", "reason": "Select a different boundary."}}
        second = submit(current, changed, first)
        self.assertEqual(read_recommendation(self.store, "goal-one", second)["version"], 2)
        self.assertEqual(read_recommendation(self.store, "goal-one", first)["proposal"]["conditions"],
                         ["Case one"])
        self.assertIn("failed", (self.root / "RECOMMENDATIONS/goal-one/INDEX.md").read_text())

    def test_one_user_event_cannot_create_two_goals(self):
        self.create()
        invocation = replace(self.user("start", self.scope), goal_id="another")
        with self.assertRaisesRegex(GoalError, "already opened another goal"):
            self.store.create("another", self.scope, invocation=invocation, actor=self.actor)
        portable = (self.root / "GOALS/goal-one/goal.json").read_text()
        self.assertNotIn(self.actor.session, portable)
        self.assertNotIn('"kind":"fixture"', portable)

    def test_noncreate_requires_exact_target_even_without_revision(self):
        self.create()
        original = self.call
        self.call = owner_call("trd", "approve", {"id": "TRD-1", "path": None,
                                                 "revision": None, "sha256": None},
                               {"transition": "trd_done"}, [self.target["path"]])
        reference = self.reserve()
        with authorize_commit(self.store, reference, actor=self.actor, call=self.call):
            pass
        current = self.store.show("goal-one")
        receipt = self.file("TRDs/wrong-target.json", {"revision": 2})
        with self.assertRaisesRegex(GoalError, "another target"):
            self.store.reconcile_operation(
                "goal-one", current.revision, current.sha256, actor=self.actor,
                operation_id=reference["operation_id"], outcome="committed",
                observation={"owner": "trd", "target_id": "TRD-2", "revision": 2,
                             "observed_at": self.when, "receipt": receipt,
                             "operation_id": reference["operation_id"]},
            )
        self.call = original
        self.assertIsNotNone(self.observe(reference, "committed", receipt))

    def test_create_generated_id_requires_exact_linked_readback(self):
        self.scope["grants"].append({"owner": "trd", "operation": "create", "paths": ["TRDs"]})
        self.create()
        self.call = owner_call("trd", "create", {"id": "request-1", "path": None,
                                               "revision": None, "sha256": None},
                              {"title": "Create fixture"}, ["TRDs"])
        reference = self.reserve()
        with authorize_commit(self.store, reference, actor=self.actor, call=self.call):
            actual_receipt = self.file("TRDs/created.json", {"identity": "TRD-9"})
        snapshot = self.store.show("goal-one")
        observation = {"owner": "trd", "target_id": "TRD-9", "revision": 1,
                       "observed_at": self.when, "receipt": actual_receipt,
                       "operation_id": reference["operation_id"]}

        def reconcile(value):
            return self.store.reconcile_operation(
                "goal-one", snapshot.revision, snapshot.sha256, operation_id=reference["operation_id"],
                actor=self.actor, outcome="committed", observation=value,
            )

        with self.assertRaisesRegex(GoalError, "without linked create readback"):
            reconcile(observation)
        readback = {"schema_version": 1, "owner": "trd", "goal_id": "goal-one",
                    "operation_id": reference["operation_id"], "decision_sha256": reference["decision_sha256"],
                    "create_identity": "request-1", "target_id": "TRD-9", "receipt": actual_receipt}
        wrong = self.file("TRDs/other-readback.json", {**readback, "create_identity": "request-2"})
        with self.assertRaisesRegex(GoalError, "another exact intent"):
            reconcile({**observation, "create_readback": wrong})
        correct = self.file("TRDs/create-readback.json", readback)
        verified = reconcile({**observation, "create_readback": correct})
        self.assertIsNone(verified.state["pending_operation"])

    def test_completion_requires_current_cycle_and_exact_closeout_readback(self):
        self.scope["closeout_required"] = True
        first = self.create()

        def checkpoint(snapshot, **changes):
            return self.store.checkpoint("goal-one", snapshot.revision, snapshot.sha256, actor=self.actor,
                                         checkpoint={**snapshot.state["checkpoint"], **changes})

        def push(snapshot, commit):
            self.call = owner_call(
                "git", "push", {"id": "delivery", "path": None, "revision": commit, "sha256": None},
                {"head": commit}, [self.source["path"]], self.destination,
            )
            reference = self.reserve()
            with authorize_commit(self.store, reference, actor=self.actor, call=self.call):
                proof = self.file("Research/readback-" + commit[0] + ".json",
                                  {"status": "delivered", "observed_commit": commit,
                                   "destination": self.destination})
            current = self.store.show("goal-one")
            result = self.store.reconcile_operation(
                "goal-one", current.revision, current.sha256, actor=self.actor,
                operation_id=reference["operation_id"], outcome="committed",
                observation={"owner": "git", "target_id": "delivery", "revision": commit,
                             "observed_at": self.when, "receipt": proof,
                             "operation_id": reference["operation_id"]},
            )
            return result, {"operation_id": reference["operation_id"], "observed_commit": commit,
                            "receipt": proof, "observed_at": self.when}

        def finish(snapshot, link):
            assessment = {"actor": "/root/independent", "assignment_id": "ASSESS-1",
                          "goal_revision": snapshot.revision, "goal_sha256": snapshot.sha256,
                          "evidence": [self.source]}
            return self.store.complete("goal-one", snapshot.revision, snapshot.sha256,
                                       actor=self.actor, assessment=assessment,
                                       delivery_operation_id=link["operation_id"])

        first, old_readback = push(checkpoint(first, stage="delivery"), "a" * 40)
        second = checkpoint(first, cycle=2)
        with self.assertRaisesRegex(GoalError, "different cycle"):
            checkpoint(second, delivery=old_readback)
        second, cycle_readback = push(second, "b" * 40)
        met = checkpoint(second, delivery=cycle_readback,
                         criteria={"scope": {"status": "met", "evidence": [self.source]}})
        with self.assertRaisesRegex(GoalError, "required closeout"):
            finish(met, cycle_readback)
        second, final_readback = push(checkpoint(met, stage="closeout"), "c" * 40)
        unbound = self.file("Research/unbound.json", {"status": "delivered",
                            "observed_commit": "c" * 40, "destination": self.destination})
        with self.assertRaisesRegex(GoalError, "different owner readback"):
            checkpoint(second, delivery={**final_readback, "receipt": unbound})
        ready = checkpoint(second, delivery=final_readback)
        with self.assertRaisesRegex(GoalError, "exact linked delivery"):
            finish(ready, cycle_readback)
        self.assertEqual(finish(ready, final_readback).state["status"], "completed")


if __name__ == "__main__":
    unittest.main()
