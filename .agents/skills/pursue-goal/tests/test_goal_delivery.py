"""Exercise delegated coordinator calls in disposable local repositories."""

from dataclasses import asdict, replace
from datetime import datetime, timedelta, timezone
import json
from pathlib import Path
import shlex
import subprocess
import sys
import tempfile
import time
import unittest
from unittest.mock import patch

SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"
PROJECT = SCRIPTS.parents[3]
sys.path.insert(0, str(PROJECT / "tests"))
sys.path.insert(0, str(SCRIPTS))

import test_project_commit as fixture
import goal_delivery as delivery
from goal_authority import reserve_decision
from goal_cycle import GoalCycle
from goal_native_host import CodexHost
from goal_recovery import reserve_recovery
from goal_state import ActorObservation, GoalError, GoalStore, UserInvocation, canonical_bytes, digest, sha256, utc_now


class DeliveryFixture(unittest.TestCase):
    with_owners = False
    fixture_class = fixture.CommitTests

    def setUp(self):
        self.fixture = self.fixture_class()
        self.addCleanup(self.fixture.doCleanups)
        self.fixture.setUp()
        if self.with_owners:
            self.fixture.load_owners()
        self.root = self.fixture.root
        self.base = self.fixture.base
        self.remote = self.fixture.bare_remote()
        self.git("push", "origin", f"{self.base}:refs/heads/main")
        self.store = GoalStore(self.root)
        self.flow, cp = delivery._open(self.root)
        self.destination, _ = self.flow.resolve_destination(cp.repo, "origin", "refs/heads/main")
        self.evidence = self.record("Verification/fixture.json", {"qualification": "synthetic actor observations"})
        native = self.record(".sys4ai/pursue-goal/native-fixture.json", {"runtime": "synthetic"})
        self.actor = ActorObservation(actor="/root", generation=1, session="delivery-fixture",
                                      observed_at=utc_now(), evidence=native)
        paths = ["editorial.md", "closeout.md", "Verification", "Research/Problems", "control_records/project-commit"]
        self.scope = {
            "objective": "Qualify the selected coordinator bridge.",
            "criteria": {"delivery": "Reopen exact delivery."},
            "exclusions": ["External transport"],
            "scientific_scope": {"mode": "fixed-assumption-audit", "protected_premises": ["Fixture only"],
                                 "target": "Isolated local observations"},
            "grants": [{"owner": "project-commit", "operation": op, "paths": paths}
                       for op in ("begin", "push", "register-research", "article-policy-adopt", "recover-transaction")],
            "resource_limits": {"time_seconds": 180},
            "continuation": "explicit-resume",
            "destination": self.destination,
        }
        invocation = UserInvocation(action="start", goal_id="delivery-goal", event_id="fixture-start",
                                    message_sha256="e" * 64, request_sha256=digest(self.scope), observed_at=utc_now())
        self.store.create("delivery-goal", self.scope, invocation=invocation, actor=self.actor)

    def git(self, *args):
        return fixture.git(self.root, *args)

    def record(self, name, value):
        raw = canonical_bytes(value)
        self.fixture.write(name, raw)
        return {"path": name, "sha256": sha256(raw)}

    def select(self, name, value):
        self.fixture.write(name, value)
        entry = self.fixture.worktree_field(name, "100644")
        selection = self.fixture.selection([entry])
        self.record("Verification/selection.json", selection)
        return ("begin", "--mode", "push", "--baseline", self.base, "--remote", "origin",
                "--ref", "refs/heads/main", "--selection", "Verification/selection.json", "--message", "Selected goal bytes")

    def reserve(self, args, retry=None, *, paths=()):
        call = delivery.prepare(self.root, args, paths=paths, destination=self.destination)
        snapshot = self.store.show("delivery-goal")
        ref = reserve_decision(self.store, "delivery-goal", snapshot.revision, snapshot.sha256,
                               actor=self.actor, call=call, evidence=[self.evidence],
                               rationale="Dispatch the checked fixture selection.", retry_receipt=retry)
        return call, ref

    def execute(self, args, reference, *, observer=None, verifier=None, original=None, paths=()):
        return delivery.run(self.root, args, store=self.store, reference=reference, paths=paths,
                            observe=observer or (lambda *a: self.actor),
                            verify=verifier or (lambda *a: True), original=original)

    def reconcile(self, call, ref, result, revision, *, outcome="committed"):
        receipt = self.record("Verification/receipt-" + digest(result) + ".json", result)
        snapshot = self.store.show("delivery-goal")
        observed = {"operation_id": ref["operation_id"], "owner": call["owner"], "target_id": call["target"]["id"],
                    "revision": revision, "observed_at": result.get("observed_at", utc_now()), "receipt": receipt}
        updated = self.store.reconcile_operation("delivery-goal", snapshot.revision, snapshot.sha256, actor=self.actor,
                                                 operation_id=ref["operation_id"], outcome=outcome, observation=observed)
        return updated.state["operations"][ref["operation_id"]]["result"]

    def review_and_commit(self, args):
        call, ref = self.reserve(args)
        executed = self.execute(args, ref)
        self.assertEqual(executed["status"], "ready", executed)
        reopened = delivery.observe_commit(self.root, call, reference=ref)
        source = executed["source_commit"]["source"]
        self.assertEqual(reopened["result"]["source"], source)
        self.reconcile(call, ref, reopened, source)
        reserved, curator = self.fixture.start_review(source)
        self.assertEqual(self.fixture.deliver(reserved, curator)["status"], "complete")
        return source


class DeliveryTests(DeliveryFixture):
    def test_completed_task_delivers_reviewed_local_commit_without_recommitting(self):
        goal_id, task_id = "delivery-goal", "TASK-fixture"
        task_path = "Tasks/Task-fixture/task.json"
        opened = self.record(task_path, {"task_id": task_id, "revision": 1, "status": "open"})
        link = {"owner": "task", "target_id": task_id, "revision": 1, "receipt": opened, "observed_at": utc_now()}
        snapshot = self.store.show(goal_id)
        self.store.checkpoint(goal_id, snapshot.revision, snapshot.sha256, actor=self.actor,
                              checkpoint={**snapshot.state["checkpoint"], "stage": "source-commit", "owner_links": [link]})
        host = CodexHost.__new__(CodexHost)
        host.store = self.store
        cycle = GoalCycle(self.store, host, verify=lambda *args: True)

        def task_owner(links, owner, *, closed):
            self.assertEqual((owner, closed), ("task", True))
            ref = self.store.check_reference(links[0]["receipt"])
            task, _ = self.store._json(ref["path"])
            if task["status"] != "completed":
                raise GoalError("owner_pending", "Reopen the completed Task.")
            return task

        def reserve(args, paths=()):
            call = cycle.git_call(goal_id, args, paths=paths)
            return cycle.reserve(goal_id, call, evidence=[self.evidence], rationale="Selected Task sources.")

        selected = self.select("editorial.md", "Reviewed local Task sources.\n")
        local = ("begin", "--mode", "local", "--baseline", self.base, *selected[selected.index("--selection"):])
        push_mode = ("begin", "--mode", "push", "--baseline", self.base, "--remote", "origin", "--ref", "refs/heads/main")
        paths = ("editorial.md",)
        with (patch.object(host, "bound", return_value=self.actor), patch.object(host, "observe", return_value=self.actor),
              patch.object(cycle, "_current_document", side_effect=task_owner)):
            reference = reserve(local)
            committed = cycle.run_git(local, reference)
            self.assertEqual(committed["status"], "ready", committed)
            source = committed["source_commit"]["source"]
            cycle.observe_git(reference)
            review, curator = self.fixture.start_review(source)
            self.assertEqual(self.fixture.deliver(review, curator)["status"], "complete")
            self.record("Verification/lean-coverage.json",
                        {"branch": "refs/heads/main", "head": source, "entries": [], "lean_scope": "project"})
            push_mode += ("--selection", "Verification/lean-coverage.json", "--message", "Verify Lean coverage")

            for _ in range(3):
                cycle.advance(goal_id, evidence=[self.evidence])
            self.assertEqual(self.store.show(goal_id).state["checkpoint"]["stage"], "delivery")
            with self.assertRaisesRegex(GoalError, "completed Task"):
                reserve(push_mode, paths)
            self.assertEqual(fixture.oid(self.remote), self.base)

            completed = self.record(task_path, {"task_id": task_id, "revision": 2, "status": "completed"})
            reference = reserve(push_mode, paths)
            from project_commit_git import Checkpoint

            save = Checkpoint.save

            def lose_acknowledgement(checkpoint):
                save(checkpoint)
                if checkpoint.run_binding()["mode"] == "push":
                    raise OSError("Fixture loses the acknowledgement of the saved push binding.")

            with patch.object(Checkpoint, "save", lose_acknowledgement):
                pending = cycle.run_git(push_mode, reference, paths=paths)
            self.assertEqual(pending["status"], "pending", pending)
            observed = cycle.observe_git(reference)
            self.assertEqual(observed["revision"], source)
            self.assertEqual(cycle.observe_git(reference), observed)

            reference = reserve(("push",))
            pushed = cycle.run_git(("push",), reference)
            self.assertEqual(pushed["status"], "delivered", pushed)
            cycle.observe_git(reference)
            delivered = cycle.advance(goal_id, evidence=[self.evidence]).state["checkpoint"]
            self.assertEqual(delivered["owner_links"][0]["receipt"], completed)
            self.assertEqual(delivered["delivery"]["observed_commit"], source)
        self.assertEqual(fixture.oid(self.remote), source)
        self.assertEqual(self.git("rev-list", "--count", f"{self.base}..{source}"), b"1\n")

    def test_current_selection_actor_and_verification_gate_the_source_commit(self):
        argv = self.select("editorial.md", "Selected content.\n")
        call, ref = self.reserve(argv)
        self.assertEqual(self.execute(argv, ref, verifier=lambda *a: False)["code"], "goal_commit_authority")
        self.assertEqual(self.execute(argv, ref, observer=lambda *a: replace(self.actor, generation=2))["status"], "pending")
        changed = argv[:-1] + ("Different message",)
        self.assertEqual(self.execute(changed, ref)["status"], "pending")
        self.assertEqual(fixture.oid(self.root), self.base)
        self.assertEqual(self.store.show("delivery-goal").state["operations"][ref["operation_id"]]["status"],
                         "reserved")
        self.assertEqual(delivery.observe_commit(self.root, call, reference=ref)["code"], "commit_intent_unobserved")

    def test_exact_push_checks_and_lost_acknowledgement_keep_unrelated_git_work(self):
        staged = "Preserve the original staged bytes.\n"
        working = "Keep the unrelated worktree change.\n"
        self.fixture.write("unrelated.md", staged)
        self.git("add", "--", "unrelated.md")
        self.fixture.write("unrelated.md", working)
        marker = self.fixture.folder / "hook-ran"
        hook = self.root / ".git/hooks/pre-commit"
        hook.write_text("#!/bin/sh\nprintf '%s\\n' ran >> " + shlex.quote(str(marker)) + "\n")
        hook.chmod(0o755)
        source = self.review_and_commit(self.select("editorial.md", "Selected for the cycle.\n"))
        self.assertEqual(marker.read_text(), "ran\n")
        self.assertEqual(self.git("show", ":unrelated.md"), staged.encode())
        self.assertEqual((self.root / "unrelated.md").read_text(), working)
        self.assertEqual(self.git("diff", "--name-only", self.base, source), b"editorial.md\n")

        call, reference = self.reserve(("push",))
        self.assertEqual(call["paths"], ["editorial.md"])
        self.git("remote", "set-url", "--push", "origin", str(self.fixture.folder / "unselected.git"))
        self.assertEqual(self.execute(("push",), reference)["code"], "push_readback_pending")
        self.assertEqual(fixture.oid(self.remote), self.base)
        self.git("config", "--unset-all", "remote.origin.pushurl")
        observe = self.flow.observe_destination
        from project_commit_git import Hold, Repository

        def lost_readback(*args):
            current = observe(*args)
            if current == source:
                raise Hold("fixture_readback_unavailable", "The fixture interrupts acknowledgement after the push.")
            return current

        with patch.object(self.flow, "observe_destination", side_effect=lost_readback):
            pending = self.execute(("push",), reference)
        self.assertEqual(pending["code"], "push_readback_pending", pending)
        self.assertEqual(fixture.oid(self.remote), source)
        run = Repository.run

        def reads_only(repo, command, *args, **options):
            self.assertNotEqual(command, "push")
            return run(repo, command, *args, **options)

        with patch.object(Repository, "run", reads_only):
            delivered = delivery.observe_delivery(self.root, call, reference=reference)
        self.assertEqual(delivered["status"], "delivered")
        self.assertEqual(delivered["observed_commit"], source)
        self.assertEqual(delivered["destination"], self.destination)
        self.assertEqual(delivery.observe_delivery(
            self.root, call, reference={**reference, "decision_sha256": "a" * 64})["code"],
            "push_intent_unobserved")
        self.reconcile(call, reference, delivered, source)

    def test_rejected_delivery_can_retry_and_close_in_one_exact_commit(self):
        source = self.review_and_commit(self.select("editorial.md", "Observed cycle evidence.\n"))
        args = ("push",)
        call, reference = self.reserve(args)
        reject = self.remote / "hooks/pre-receive"
        reject.write_text("#!/bin/sh\nexit 1\n")
        reject.chmod(0o755)
        pending = self.execute(args, reference)
        self.assertEqual(pending["code"], "push_rejected", pending)
        self.assertEqual(fixture.oid(self.remote), self.base)
        self.assertEqual(delivery.observe_delivery(self.root, call, reference=reference)["code"], "push_readback_pending")
        receipt = self.reconcile(call, reference, pending, self.base, outcome="no_effect")
        reject.unlink()
        call, reference = self.reserve(args, retry=receipt)
        self.assertEqual(self.execute(args, reference)["status"], "delivered")
        self.reconcile(call, reference, delivery.observe_delivery(self.root, call, reference=reference), source)

        snapshot = self.store.show("delivery-goal")
        self.store.checkpoint("delivery-goal", snapshot.revision, snapshot.sha256, actor=self.actor,
                              checkpoint={**snapshot.state["checkpoint"], "stage": "closeout"})
        closeout = self.review_and_commit(self.select("closeout.md", f"Evidence commit {source}\n"))
        final_call, final_ref = self.reserve(args)
        observed = self.execute(args, final_ref)
        self.assertEqual(observed["observed_commit"], closeout)
        self.reconcile(final_call, final_ref, delivery.observe_delivery(self.root, final_call, reference=final_ref), closeout)
        self.assertEqual(fixture.oid(self.remote), closeout)
        self.assertEqual(self.git("rev-list", "--count", f"{source}..{closeout}"), b"1\n")
        self.assertEqual(self.git("diff", "--name-only", source, closeout), b"closeout.md\n")

    def test_recovery_uses_the_original_goal_owned_git_transaction(self):
        from project_commit_git import Checkpoint

        args = self.select("editorial.md", "One commit after recovery.\n")
        call, original = self.reserve(args)
        with patch.object(Checkpoint, "finish_commit", side_effect=OSError("fixture interruption after the ref update")):
            pending = self.execute(args, original)
        self.assertEqual(pending["status"], "pending")
        source = fixture.oid(self.root)
        self.assertNotEqual(source, self.base)
        self.assertEqual(self.fixture.begin()["code"], "goal_recovery_required")
        self.assertEqual(delivery.observe_commit(self.root, call, reference=original)["code"], "commit_intent_unobserved")

        repair = delivery.prepare(self.root, args, destination=self.destination, original=original)
        snapshot = self.store.show("delivery-goal")
        recovery = reserve_recovery(self.store, original, snapshot.revision, snapshot.sha256,
                                    actor=self.actor, call=repair, evidence=[self.evidence])
        result = self.execute(args, recovery, original=original)
        self.assertEqual(result["status"], "ready", result)
        receipt = delivery.observe_commit(self.root, call, reference=original)
        self.assertEqual(receipt["result"]["source"], source)
        self.assertEqual(self.git("rev-list", "--count", f"{self.base}..HEAD"), b"1\n")

    def test_register_exact_verified_finding_then_reuse_identity_on_source_commit(self):
        finding = self.record("Research/Problems/fixture/scientific-finding.json", {"scope": "Local proof fixture"})
        approval = self.record("Verification/science.json", {"inspection": "synthetic approval"})
        manager = "/root/science_manager"
        fields = {"generation": 1, "native_receipt": {"fixture": "synthetic"}, "role_reads": {"fixture": "synthetic"}}
        assignments = {
            "manager": {**fields, "native_id": manager, "function": "manager", "state": "active"},
            "worker": {**fields, "native_id": manager + "/worker", "state": "completed", "subtask_id": "science"},
        }
        baseline = digest(finding)
        result = {"result_id": "accepted", "assignment_id": "worker", "changes": [finding],
                  "round": 1, "baseline": baseline}
        check = {"subtask_id": "science", "result_id": "accepted", "baseline": baseline,
                 "round": 1, "inspection": [approval]}
        events = [{"actor": manager, "execution_id": "fixture", "generation": 1, "kind": kind, "data": data}
                  for kind, data in (("result.record", result), ("subtask.verify", check))]
        task = self.record("Tasks/Task-science/task.json", {"schema_version": 2, "orchestration": {
            "stage": "active", "execution_id": "fixture", "generation": 1, "writer": manager, "manager_id": "manager",
            "assignments": assignments, "results": {"accepted": result}, "events": events,
            "subtasks": {"science": {"digest": baseline, "round": 1, "verified": [check]}}}})
        handoff = self.record("Verification/handoff.json", {
            "schema_version": 1, "kind": "scientific-finding", "project_id": "fixture", "article_id": "fixture",
            "finding_id": "exact-finding", "task": task, "result_id": "accepted",
            "approval": approval, "primary_sources": [finding]})
        args = ("register-research", "--baseline", self.base, "--handoff", handoff["path"])
        call, ref = self.reserve(args)
        requested = []

        def verify(_store, _ref, _call, checks, details):
            requested.append((checks, details["handoff"]["approval"]))
            return True

        waiting = self.execute(args, ref, verifier=verify)
        self.assertEqual(waiting["status"], "awaiting_source_commit", waiting)
        self.assertEqual(requested, [(("scientific_acceptance", "research_owner"), approval)])
        link = delivery.research_checkpoint(self.root, handoff, receipts=[approval])
        self.assertEqual((link["review_id"], link["source"], link["pending_gate"]),
                         (waiting["review_id"], None, "awaiting_source_commit"))
        self.reconcile(call, ref, link, finding["sha256"])
        source = self.fixture.direct_commit(finding["path"], (self.root / finding["path"]).read_text())
        call, ref = self.reserve(args)
        registered = self.execute(args, ref)
        self.assertEqual((registered["status"], registered["review_id"], registered["source"]),
                         ("registered", waiting["review_id"], source))
        review = self.fixture.call("next-review", "--source", waiting["review_id"], status="review_reserved")
        self.assertEqual(review["packet"]["source"], source)
        link = delivery.research_checkpoint(self.root, handoff)
        self.assertEqual(link["pending_gate"], "review_reserved")



class ScopedCommitFixture(fixture.CommitTests):
    enrolled = fixture.ScopedCheckpointTests.enrolled
    scoped_anchor = fixture.ScopedCheckpointTests.scoped_anchor

    def json_file(self, name, value):
        return str(self.write("Verification/" + name, json.dumps(value, sort_keys=True) + "\n"))


class ScopedDeliveryTests(DeliveryFixture):
    fixture_class = ScopedCommitFixture

    def test_scoped_protected_commit_reopens_original_lineage_after_interruption(self):
        from project_commit_git import Checkpoint, ScopedCheckpoint

        self.fixture.call(*self.fixture.enrolled(receiver=self.remote), status="adopted")
        self.fixture.write("unrelated.md", "Preserve the staged selection.\n")
        self.git("add", "--", "unrelated.md")
        self.fixture.write("unrelated.md", "Preserve the later worktree edit.\n")
        args = self.select("editorial.md", "Exact protected source.\n")
        anchor = self.fixture.scoped_anchor()
        initial = anchor.read_bytes()
        call, original = self.reserve(args)
        self.assertEqual(anchor.read_bytes(), initial)
        self.assertEqual(self.execute(args, original, verifier=lambda *a: False)["code"], "goal_commit_authority")
        self.assertEqual(self.execute(args, original, observer=lambda *a: replace(self.actor, generation=2))["status"],
                         "pending")
        self.assertEqual(anchor.read_bytes(), initial)
        self.assertEqual(fixture.oid(self.root), self.base)

        with patch.object(Checkpoint, "finish_commit", side_effect=OSError("fixture lost the owner result")):
            self.assertEqual(self.execute(args, original)["status"], "pending")
        source = fixture.oid(self.root)
        self.assertNotEqual(source, self.base)
        awaiting_receipt = anchor.read_bytes()
        self.assertEqual(delivery.observe_commit(self.root, call, reference=original)["code"], "commit_intent_unobserved")
        repair = delivery.prepare(self.root, args, destination=self.destination, original=original)
        self.assertEqual(anchor.read_bytes(), awaiting_receipt)
        snapshot = self.store.show("delivery-goal")
        recovery = reserve_recovery(self.store, original, snapshot.revision, snapshot.sha256,
                                    actor=self.actor, call=repair, evidence=[self.evidence])
        with patch.object(ScopedCheckpoint, "finish_route", side_effect=OSError("fixture lost the lane close")):
            self.assertEqual(self.execute(args, recovery, original=original)["status"], "pending")
        recorded = self.flow.read_selected(delivery._open(self.root)[1])
        self.assertIsNone(recorded.state["git_transaction"])
        self.assertEqual(len(recorded.state["published_git"]), 1)
        row = recorded.state["published_git"][0]
        self.assertEqual(row["source"], source)
        operation = recorded.active_at(recorded.view)
        self.assertIsNotNone(operation)
        self.assertIsNone(operation["result_id"])
        index = (self.root / ".git/index").read_bytes()
        awaiting_close = anchor.read_bytes()
        held = delivery.observe_commit(self.root, call, reference=original)
        self.assertEqual(held["code"], "commit_readback_pending", held)
        rejoined = delivery.prepare(self.root, args, destination=self.destination, original=original)
        self.assertNotEqual(rejoined["arguments_sha256"], repair["arguments_sha256"])
        self.assertEqual(anchor.read_bytes(), awaiting_close)
        snapshot = self.store.show("delivery-goal")
        closing = reserve_recovery(self.store, original, snapshot.revision, snapshot.sha256,
                                   actor=self.actor, call=rejoined, evidence=[self.evidence])
        current = self.execute(args, closing, original=original)
        self.assertEqual(current["status"], "ready", current)
        settled = self.flow.read_selected(delivery._open(self.root)[1])
        self.assertEqual(settled.state["published_git"], [row])
        self.assertIsNone(settled.active_at(settled.view))
        self.assertEqual(settled.reopen_operation(settled.view, operation_id=operation["id"])["phase"], "complete")
        self.assertEqual((self.root / ".git/index").read_bytes(), index)
        complete = anchor.read_bytes()
        receipt = delivery.observe_commit(self.root, call, reference=original)
        self.assertEqual(receipt["result"], row)
        self.assertEqual(receipt["result"]["goal_intent"]["decision"], original)
        self.assertEqual(anchor.read_bytes(), complete)
        self.assertEqual(self.git("rev-list", "--count", f"{self.base}..HEAD"), b"1\n")
        self.assertEqual(self.git("show", ":unrelated.md"), b"Preserve the staged selection.\n")
        self.assertEqual((self.root / "unrelated.md").read_bytes(), b"Preserve the later worktree edit.\n")

    def test_scoped_goal_delivery_waits_for_original_receiver_and_releases_before_acknowledging(self):
        from project_commit_git import Hold

        seen = self.fixture.folder / "receiver-ran"
        release = self.fixture.folder / "finish-receiver"
        hook = self.remote / "hooks/post-receive"
        hook.parent.mkdir(exist_ok=True)
        hook.write_text("#!/bin/sh\n"
                        f"printf '%s\\n' ran >> {shlex.quote(str(seen))}\n"
                        "for unused in $(seq 1 400); do\n"
                        f"    [ -f {shlex.quote(str(release))} ] && exit 0\n"
                        "    sleep .05\ndone\nexit 1\n")
        hook.chmod(0o755)
        self.fixture.call(*self.fixture.enrolled(receiver=self.remote), status="adopted")
        source = self.review_and_commit(self.select("editorial.md", "Approved Goal delivery.\n"))
        args = ("push",)
        call, original = self.reserve(args)
        anchor = self.fixture.scoped_anchor()
        index_before = (self.root / ".git/index").read_bytes()
        program = """
import json, sys
from pathlib import Path
from dataclasses import replace
sys.path.insert(0, sys.argv[1])
from goal_state import ActorObservation, GoalStore, utc_now
from goal_delivery import run
root = Path(sys.argv[2])
actor = replace(ActorObservation(**json.loads(sys.argv[3])), observed_at=utc_now())
reference = json.loads(sys.argv[4])
print(run(root, ("push",), store=GoalStore(root), reference=reference,
          observe=lambda *args: actor, verify=lambda *args: True))
"""
        with tempfile.TemporaryFile() as diagnostics:
            controller = subprocess.Popen([sys.executable, "-IB", "-c", program, str(SCRIPTS),
                                           str(self.root), json.dumps(asdict(self.actor)), json.dumps(original)],
                                          cwd=self.root, stdout=diagnostics, stderr=diagnostics)
            try:
                deadline = time.monotonic() + 12
                while not seen.exists() and controller.poll() is None and time.monotonic() < deadline:
                    time.sleep(0.03)
                if not seen.exists() and controller.poll() is not None:
                    diagnostics.seek(0)
                    self.fail(diagnostics.read().decode())
                self.assertTrue(seen.exists(), "The exact local receiver hook did not start.")
                self.assertEqual(fixture.oid(self.remote), source)
                pending = anchor.read_bytes()
                held = delivery.observe_delivery(self.root, call, reference=original)
                self.assertEqual(held["code"], "push_readback_pending", held)
                self.assertEqual(anchor.read_bytes(), pending)
                self.assertIsNone(controller.poll())
                controller.terminate()
                controller.wait(timeout=5)
            finally:
                release.touch()
                if controller.poll() is None:
                    controller.terminate()
                    controller.wait(timeout=5)
        reopened = self.flow.read_selected(delivery._open(self.root)[1])
        operation = reopened.active_at(reopened.view)
        self.assertIsNotNone(operation)
        observation = anchor.parent / "operations" / operation["id"] / "attempt-1.json"
        deadline = time.monotonic() + 8
        while not observation.exists() and time.monotonic() < deadline:
            time.sleep(0.03)
        self.assertEqual(json.loads(observation.read_bytes())["state"], "quiescent")
        terminal_sender = anchor.read_bytes()
        held = delivery.observe_delivery(self.root, call, reference=original)
        self.assertEqual(held["code"], "push_readback_pending", held)
        self.assertEqual(anchor.read_bytes(), terminal_sender)
        with self.assertRaises(Hold) as wrong:
            delivery.prepare(self.root, args, destination=self.destination,
                             original={**original, "decision_sha256": "a" * 64})
        self.assertEqual(wrong.exception.result["code"], "goal_recovery_required")
        repair = delivery.prepare(self.root, args, destination=self.destination, original=original)
        self.assertEqual(repair["paths"], call["paths"])
        snapshot = self.store.show("delivery-goal")
        recovery = reserve_recovery(self.store, original, snapshot.revision, snapshot.sha256,
                                    actor=self.actor, call=repair, evidence=[self.evidence])
        result = self.execute(args, recovery, original=original)
        self.assertEqual(result["status"], "delivered", result)
        released = self.flow.read_selected(delivery._open(self.root)[1])
        self.assertIsNone(released.active_at(released.view))
        released_bytes = anchor.read_bytes()
        acknowledged = delivery.observe_delivery(self.root, call, reference=original)
        self.assertEqual(acknowledged["observed_commit"], source)
        self.assertEqual(acknowledged["goal_intent"]["decision"], original)
        self.assertEqual(delivery.observe_delivery(self.root, call, reference=original)["status"], "delivered")
        self.assertEqual(anchor.read_bytes(), released_bytes)
        self.assertEqual(seen.read_text(), "ran\n")
        self.assertEqual((self.root / ".git/index").read_bytes(), index_before)
        self.assertEqual(fixture.oid(self.root), source)
        self.reconcile(call, original, acknowledged, source)

        prior_push = released.run_binding()["last_push"]
        already_current, new_decision = self.reserve(args, paths=call["paths"])
        no_update = self.execute(args, new_decision, paths=call["paths"])
        self.assertEqual(no_update["status"], "delivered", no_update)
        self.assertEqual(no_update["outgoing"], [])
        self.assertEqual(no_update["goal_intent"]["decision"], new_decision)
        final = self.flow.read_selected(delivery._open(self.root)[1])
        self.assertEqual(final.run_binding()["last_push"], prior_push)
        no_update_bytes = anchor.read_bytes()
        reopened_no_update = delivery.observe_delivery(self.root, already_current, reference=new_decision)
        self.assertEqual(reopened_no_update["status"], "delivered", reopened_no_update)
        self.assertEqual(reopened_no_update["outgoing"], [])
        self.assertEqual(reopened_no_update["goal_intent"]["decision"], new_decision)
        self.assertEqual(reopened_no_update["observed_commit"], source)
        self.assertEqual(delivery.observe_delivery(self.root, call, reference=original)["goal_intent"]["decision"], original)
        self.assertEqual(fixture.oid(self.remote), source)
        self.assertEqual(seen.read_text(), "ran\n")
        self.assertEqual(anchor.read_bytes(), no_update_bytes)
        self.reconcile(already_current, new_decision, reopened_no_update, source)


@unittest.skipUnless(fixture.OWNERS_AVAILABLE, "Run with the installed coordinator owner packages.")
class PolicyRecoveryTests(DeliveryFixture):
    fixture_class = ScopedCommitFixture
    with_owners = True

    def select_policy(self):
        from project_commit_article_operations import GRAPH_ROOT, OPERATIONS

        policy = self.record("Verification/policy.json", {
            "schema_version": 1, "enabled": True, "project_id": "fixture", "project_root": str(self.root),
            "acceptance_routes": ["standalone-v1"], "source_prefix": "Research/Problems/", "graph_root": GRAPH_ROOT,
            "operations": OPERATIONS})
        approval = self.record("Verification/policy-approval.json", {
            "schema_version": 1, "operation": "adopt-article-publication", "project_id": "fixture",
            "project_root": str(self.root), "policy_sha256": policy["sha256"], "authority_note": "Bound local fixture."})
        now = datetime.now(timezone.utc)
        authority = self.record("Verification/policy-actor.json", {
            "schema_version": 1, "project_id": "fixture", "project_root": str(self.root), "actor_id": "/root",
            "actor_kind": "director", "native_receipt": {"tool": "collaboration.list_agents", "result": {
                "agents": [{"agent_name": "/root", "agent_status": "running"}]}},
            "observed_at": now.isoformat(), "expires_at": (now + timedelta(minutes=4)).isoformat(), "task": None})
        return ("article-policy-adopt", "--policy", policy["path"], "--approval", approval["path"],
                "--approval-sha256", approval["sha256"], "--authority", authority["path"])

    def test_interrupted_policy_adoption_reopens_the_original_receipt(self):
        from project_commit_article_operations import ADOPTION, POLICY, atomic_write

        args = self.select_policy()
        call, original = self.reserve(args)

        def leave_receipt(root, path, content, expected):
            if path == POLICY:
                raise OSError("synthetic interruption after the adoption receipt")
            return atomic_write(root, path, content, expected)

        with patch("project_commit_article_operations.atomic_write", side_effect=leave_receipt):
            self.assertEqual(self.execute(args, original)["status"], "pending")
        self.assertFalse((self.root / POLICY).exists())
        partial_receipt = (self.root / ADOPTION).read_bytes()
        self.assertEqual(self.fixture.call(*args, status="pending")["code"], "article_policy_conflict")
        repair = delivery.prepare(self.root, args, original=original)
        snapshot = self.store.show("delivery-goal")
        retry = reserve_recovery(self.store, original, snapshot.revision, snapshot.sha256,
                                 actor=self.actor, call=repair, evidence=[self.evidence])
        resumed = self.execute(args, retry, original=original)
        self.assertEqual(resumed["status"], "adopted", resumed)
        self.assertEqual((self.root / ADOPTION).read_bytes(), partial_receipt)
        self.assertEqual(delivery.observe_policy(self.root, call, reference=original)["receipt"], resumed["receipt"])
        self.assertEqual(self.fixture.call(*args, status="adopted")["receipt"], resumed["receipt"])

    def test_scoped_adopted_policy_waits_for_the_original_worktree_claim(self):
        from project_commit_article_operations import ADOPTION, POLICY
        from project_commit_git import ScopedCheckpoint

        config = (self.root / "ontology.yaml").read_bytes()
        self.fixture.call(*self.fixture.enrolled(), status="adopted")
        self.fixture.write("ontology.yaml", config)
        args = self.select_policy()
        call, original = self.reserve(args)
        with patch.object(ScopedCheckpoint, "finish_route", side_effect=OSError("fixture interrupted after adoption")):
            self.assertEqual(self.execute(args, original)["status"], "pending")
        cp = self.flow.read_selected(delivery._open(self.root)[1])
        self.assertEqual(cp.state["article_policy_intents"], {})
        operation = cp.active_at(cp.view)
        self.assertIsNotNone(operation)
        installed = {name: (self.root / name).read_bytes() for name in (ADOPTION, POLICY)}
        anchor = self.fixture.scoped_anchor()
        retained = anchor.read_bytes()
        held = delivery.observe_policy(self.root, call, reference=original)
        self.assertEqual(held["code"], "article_policy_readback_pending", held)
        repair = delivery.prepare(self.root, args, original=original)
        self.assertEqual(anchor.read_bytes(), retained)
        snapshot = self.store.show("delivery-goal")
        retry = reserve_recovery(self.store, original, snapshot.revision, snapshot.sha256,
                                 actor=self.actor, call=repair, evidence=[self.evidence])
        resumed = self.execute(args, retry, original=original)
        self.assertEqual(resumed["status"], "adopted", resumed)
        self.assertEqual({name: (self.root / name).read_bytes() for name in installed}, installed)
        settled = self.flow.read_selected(delivery._open(self.root)[1])
        self.assertIsNone(settled.active_at(settled.view))
        self.assertEqual(settled.reopen_operation(settled.view, operation_id=operation["id"])["phase"], "complete")
        retained = anchor.read_bytes()
        self.assertEqual(delivery.observe_policy(self.root, call, reference=original)["receipt"], resumed["receipt"])
        self.assertEqual(anchor.read_bytes(), retained)


if __name__ == "__main__":
    unittest.main()
