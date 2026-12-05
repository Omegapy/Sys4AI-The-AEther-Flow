"""Deterministic cycle fixtures. Actual native qualification is separate."""

from datetime import datetime, timedelta, timezone
import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
from uuid import uuid4

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import goal_authority as authority
from goal_cycle import GoalCycle, inspect
from goal_native_host import CodexHost, NATIVE_DISPATCH, _read_turn, _role, _session_file, spawn_arguments, startup_ack
from goal_state import ActorObservation, GoalError, GoalStore, UserInvocation, digest, sha256, utc_now


READS = {"agents_sha256": "1" * 64, "role_sha256": "2" * 64}


class FixtureHost(CodexHost):
    def __init__(self, store, *, session="synthetic-1"):
        self.store = store
        self.identity = session
        self.action = "start"
        self.generation = 1
        self.launches = {}
        self.reject_prior = False

    def invocation(self, action, goal_id, request):
        if action != self.action:
            raise GoalError("invocation", "Synthetic current user command differs.")
        return UserInvocation(action=action, goal_id=goal_id, event_id=f"{self.identity}:{action}",
                              message_sha256=digest(action), request_sha256=digest(request), observed_at=utc_now())

    def actor(self, generation, *, actor="/root", native=None):
        value = {"fixture": self.identity, "actor": actor, "generation": generation, "native": native}
        evidence = self.store._object(f".sys4ai/pursue-goal/{digest(value)}.json", value)
        return ActorObservation(actor=actor, generation=generation, session=self.identity,
                                observed_at=utc_now(), evidence=evidence)

    def bound(self, snapshot, *, active=True):
        actor = self.actor(snapshot.state["execution"]["generation"])
        self.store._authorize_actor(snapshot, actor, active=active)
        return actor

    def prior_stop(self, snapshot):
        if self.reject_prior:
            raise GoalError("native_session", "Synthetic previous owner is still present.")
        return self.store._object(".sys4ai/pursue-goal/prior-stop.json", {"fixture": "stopped"})

    def _check_child_binding(self, binding):
        if binding["reads"] != READS:
            raise GoalError("native_role", "Synthetic role reads do not match.")
        return {"name": binding["role"], "mode": "child", **READS}

    def launch(self, actor, *, arguments_sha256, origin=None, dispatch=None):
        value = self.launches[actor]
        if value["arguments_sha256"] != arguments_sha256:
            raise GoalError("native_tools", "Synthetic launch mismatch.")
        return {**value, "actor": actor, "dispatch": dispatch, "transport": "plaintext"}

    def child(self, actor, *, role, reads, returned, assignment_id, launch, legacy_origin=None):
        return {"actor": actor, "role": role, "reads": reads, "result": returned,
                "assignment_id": assignment_id, "launch": launch}


class CycleTests(unittest.TestCase):
    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name).resolve()
        subprocess.run(["git", "init", "--quiet", "--initial-branch=fixture", str(self.root)], check=True)
        self.file("project.json", {"project_id": "cycle-fixture"})
        self.proof = self.file("fixture/evidence.json", {"source": "deterministic owner evidence"})
        self.store = GoalStore(self.root)
        self.host = FixtureHost(self.store)
        self.blocked_checks = set()
        self.calls = []
        self.cycle = GoalCycle(self.store, self.host, verify=self.verify)
        self.destination = {"remote": "fixture", "ref": "refs/heads/fixture", "endpoint_sha256": "a" * 64}
        self.scope = {
            "objective": "Establish two independent fixture results.",
            "criteria": {"mode": "Check the mode structure.", "energy": "Check the energy identity."},
            "exclusions": ["Real external delivery"],
            "scientific_scope": {"mode": "fixed-assumption-audit", "protected_premises": ["Fixture assumptions"],
                                 "target": "Bounded model only"},
            "resource_limits": {"time_seconds": 180},
            "continuation": "explicit-resume", "destination": self.destination,
            "grants": [{"owner": owner, "operation": operation, "paths": [path]}
                       for owner, path, operations in (
                           ("trd", "fixture", ("create", "set-status")),
                           ("plan", "fixture", ("create", "set-status")),
                           ("task", "fixture", ("new", "manager-reserve", "manager-receipt", "manager-activate")),
                           ("native", "GOALS/cycle", ("spawn",)),
                           ("project-commit", "fixture", ("begin", "push")),
                       ) for operation in operations],
        }
        self.stage_owner = patch.object(GoalCycle, "_current_document", autospec=True,
                                        side_effect=self.fixture_document)
        self.stage_owner.start()
        self.addCleanup(self.stage_owner.stop)
        self.serial = 0

    def file(self, name, value):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        raw = (json.dumps(value) + "\n").encode()
        path.write_bytes(raw)
        return {"path": name, "sha256": sha256(raw)}

    def verify(self, name, snapshot, observations):
        self.calls.append((name, snapshot.state["checkpoint"]["stage"], observations))
        return name not in self.blocked_checks

    def current(self):
        return self.store.show("cycle")

    def fixture_document(self, cycle, links, owner, *, closed=False):
        if owner == "task" and closed:
            link = next(link for link in links if link["owner"] == "task")
            ref = self.store.check_reference(link["receipt"])
            task, _ = self.store._json(ref["path"], canonical=False)
            self.assertEqual((task["task_id"], task["revision"]), (link["target_id"], link["revision"]))
            if task["status"] != "completed":
                raise GoalError("owner_pending", "Reopen the completed Task.")
        return {f"{owner}_id": self.fixture_document_id(owner)}

    def fixture_document_id(self, owner):
        return f"{owner}-fixture-{self.current().state['checkpoint']['cycle']}"

    def task_link(self, status, revision):
        task_id = self.fixture_document_id("task")
        receipt = self.file(f"Tasks/{task_id}/task.json", {"task_id": task_id, "status": status, "revision": revision})
        return {"owner": "task", "target_id": task_id, "revision": revision, "receipt": receipt,
                "observed_at": utc_now()}

    def advance(self, **kwargs):
        return self.cycle.advance("cycle", evidence=[self.proof], **kwargs)

    def owner(self, owner, operation, *, destination=None, interrupted=False):
        self.serial += 1
        revision = f"{self.serial:040x}" if operation == "push" else 1
        identity = self.fixture_document_id(owner) if owner in {"trd", "plan", "task"} else f"fixture-{self.serial}"
        target = {"id": identity, "path": None, "revision": revision, "sha256": None}
        call = authority.owner_call(owner, operation, target, {"sequence": self.serial}, ["fixture"], destination)
        reference = self.cycle.reserve("cycle", call, evidence=[self.proof], rationale="Exact fixture effect.")
        with authority.authorize_commit(self.store, reference, actor=self.host.bound(self.current()), call=call):
            pass
        if interrupted:
            return reference, call
        if operation == "push":
            with patch("goal_cycle.delivery.observe_delivery", return_value=self.push_report(call)):
                self.cycle.observe_git(reference)
        else:
            self.cycle.reconcile(reference, outcome="committed",
                                 observation=self.effect(reference, call, self.proof))
        return reference, call

    def effect(self, reference, call, receipt):
        return {"owner": call["owner"], "target_id": call["target"]["id"], "revision": call["target"]["revision"],
                "observed_at": utc_now(), "receipt": receipt, "operation_id": reference["operation_id"]}

    def push_report(self, call):
        return {"status": "delivered", "destination": self.destination,
                "observed_commit": call["target"]["revision"], "observed_at": utc_now()}

    def launch(self, name, *, role="recommendations-formulator"):
        task_name = name.replace("-", "_")
        arguments = spawn_arguments(self.root, task_name, role=role, assignment_id=name, reads=READS)
        reference = self.cycle.admit_native("cycle", arguments, evidence=[self.proof], rationale="Native fixture.")
        actor = f"/root/{task_name}"
        self.host.launches[actor] = {"call_id": name, "observed_at": utc_now(), "arguments_sha256": digest(arguments)}
        self.cycle.observe_native(reference)
        return actor

    def study(self, criterion):
        name = f"propose-{criterion}"
        actor = self.launch(name)
        snapshot = self.current()
        handoff = self.file(f"fixture/{name}.json", {
            "goal_id": "cycle", "goal_revision": snapshot.revision, "goal_sha256": snapshot.sha256,
            "cycle": snapshot.state["checkpoint"]["cycle"], "assignment_id": name,
            "recommendation_id": criterion, "supersedes": None,
            "proposal": {"criterion_id": criterion, "route_id": criterion,
                         "question": f"Check {criterion}?", "study": "Compute the selected exact model result.",
                         "contribution": "Check one original criterion.", "sources": [self.proof],
                         "assumptions": [], "conditions": [], "dependencies": [], "alternatives": [],
                         "cost": "One fixture study.", "acceptance": "Compare exact evidence.",
                         "stop_rule": "Stop once the criterion can be evaluated.", "hypothesis": f"{criterion} holds.",
                         "repeat_basis": None},
        })
        self.cycle.recommendation("cycle", author=actor, assignment_id=name, submitted=handoff, reads=READS,
                                  status="accepted", rationale="Select the justified exact fixture study.")
        self.advance()
        for owner, operations in (
            ("trd", ("create", "set-status")), ("plan", ("create", "set-status", "set-status")),
            ("task", ("new", "manager-reserve", "manager-receipt", "manager-activate")),
        ):
            for operation in operations:
                self.owner(owner, operation)
            self.advance(links=[self.task_link("open", 1)] if owner == "task" else [])

    def deliver_study(self, criterion, *, needs_local_commit=False):
        self.advance()
        handoff = self.file(f"fixture/{criterion}-research.json", {"finding": criterion})
        reviews = {"review_id": None, "source": None, "pending_gate": "awaiting_source_commit"}

        def research(root, selected, *, receipts):
            self.assertEqual((root, selected), (self.root, handoff))
            return {"handoff": selected, "receipts": list(receipts), **reviews}

        with patch("goal_cycle.delivery.research_checkpoint", side_effect=research):
            self.advance(handoffs=[{"handoff": handoff, "receipts": [self.proof]}])
            self.assertEqual(inspect(self.store, "cycle")["research"][0]["pending_gate"], "awaiting_source_commit")
            with self.assertRaisesRegex(GoalError, "after its source is committed"):
                self.advance()
            if needs_local_commit:
                self.owner("project-commit", "begin")
            reviews.update(review_id=f"research-{criterion}", source="b" * 40, pending_gate="review_pending")
            self.advance()
            self.advance()
            with self.assertRaisesRegex(GoalError, "required local publication"):
                self.advance()
            reviews["pending_gate"] = None
            self.advance()
            with self.assertRaisesRegex(GoalError, "completed Task"):
                self.advance()
            for operation in ("begin", "push"):
                with self.assertRaisesRegex(GoalError, "completed Task"):
                    self.owner("project-commit", operation, destination=self.destination)

            completed = self.task_link("completed", 2)
            with self.assertRaisesRegex(GoalError, "no exact verified destination"):
                self.advance()
            with self.assertRaisesRegex(GoalError, "push mode"):
                self.owner("project-commit", "begin")
            self.owner("project-commit", "begin", destination=self.destination)
            reference, call = self.owner("project-commit", "push", destination=self.destination)
            row = self.current().state["operations"][reference["operation_id"]]
            intent = authority._decision(self.store, row["decision"])
            self.assertIn(completed["receipt"], intent["evidence"])
            with patch("goal_cycle.delivery.observe_delivery", return_value=self.push_report(call)):
                delivered = self.advance()
            task = next(link for link in delivered.state["checkpoint"]["owner_links"] if link["owner"] == "task")
            self.assertEqual(task["receipt"], completed["receipt"])
        self.advance()
        return call

    def evaluate(self, criterion, *, later=False):
        state = self.current().state["checkpoint"]
        results = {**state["criteria"], criterion: {"status": "met", "evidence": [self.proof]}}
        return self.cycle.evaluate("cycle", criteria=results, next_basis=[self.proof] if later else None,
                                   claim={"outcome": "verified-derivation", "summary": "Scoped fixture proof.",
                                          "evidence": [self.proof]})

    def test_two_cycles_registered_research_closeout_and_independent_final_verdict(self):
        self.scope["closeout_required"] = True
        self.cycle.start("cycle", self.scope)
        self.study("mode")
        self.deliver_study("mode")
        result = self.evaluate("mode", later=True)
        self.assertEqual(result.state["checkpoint"]["cycle"], 2)
        self.assertEqual(result.state["checkpoint"]["criteria"]["energy"]["status"], "unmet")
        self.study("energy")
        self.deliver_study("energy", needs_local_commit=True)
        self.evaluate("energy")
        self.owner("project-commit", "begin", destination=self.destination)
        _, closeout = self.owner("project-commit", "push", destination=self.destination)
        with patch("goal_cycle.delivery.observe_delivery", return_value=self.push_report(closeout)):
            self.advance()
        assessor = self.launch("assessor", role="fixture-reviewer")
        exact = self.current()
        verdict = {"goal_id": "cycle", "goal_revision": exact.revision, "goal_sha256": exact.sha256,
                   "assignment_id": "assessor", "verdict": "blocked",
                   "criteria": exact.state["checkpoint"]["criteria"]}
        rejected = self.file("fixture/rejected-verdict.json", verdict)
        with self.assertRaisesRegex(GoalError, "passing assessment"):
            self.cycle.complete("cycle", author=assessor, role="fixture-reviewer", reads=READS,
                                assignment_id="assessor", assessment=rejected)
        self.assertEqual(self.current().sha256, exact.sha256)
        verdict["verdict"] = "pass"
        accepted = self.file("fixture/final-verdict.json", verdict)
        with patch("goal_cycle.delivery.observe_delivery", return_value=self.push_report(closeout)):
            result = self.cycle.complete("cycle", author=assessor, role="fixture-reviewer", reads=READS,
                                         assignment_id="assessor", assessment=accepted)
        self.assertEqual(result.state["status"], "completed")
        self.assertEqual(result.state["completion"]["assessment"]["actor"], assessor)
        self.assertEqual(result.state["checkpoint"]["delivery"]["observed_commit"], closeout["target"]["revision"])

    def test_failed_gate_stale_evidence_and_bounded_successor(self):
        self.cycle.start("cycle", self.scope)
        self.study("mode")
        self.blocked_checks.add("stage_science")
        with self.assertRaisesRegex(GoalError, "stage science"):
            self.advance()
        held = self.current()
        self.file(self.proof["path"], {"source": "changed input"})
        with self.assertRaisesRegex(GoalError, "changed"):
            self.advance()
        self.assertEqual(self.current().sha256, held.sha256)
        replacement = self.file("fixture/new-hypothesis.json", {"basis": "Distinct testable hypothesis"})
        result = self.cycle.failed_science("cycle", evidence=[replacement], reason="The exact check rejected this route.",
                                          replacement_basis=[replacement])
        self.assertEqual(result.state["checkpoint"]["cycle"], 2)
        self.assertEqual(result.state["checkpoint"]["criteria"]["mode"]["status"], "unmet")
        self.assertIn("failed", {item["status"] for item in result.state["recommendations"].values()})

    def test_stop_resume_and_reconcile_same_admitted_git_effect(self):
        self.cycle.start("cycle", self.scope)
        self.study("mode")
        self.advance()
        self.advance()
        reference, call = self.owner("project-commit", "begin", interrupted=True)
        self.host.action = "pause"
        stopped = self.cycle.control("cycle", "pause", "The user requested an orderly stop.")
        self.assertEqual(stopped.state["pending_operation"], reference["operation_id"])
        with self.assertRaises(GoalError):
            self.cycle.reserve("cycle", call, evidence=[self.proof], rationale="No blind replay.")
        fresh = FixtureHost(self.store, session="synthetic-2")
        fresh.action = "resume"
        resumed_cycle = GoalCycle(self.store, fresh, verify=self.verify)
        fresh.reject_prior = True
        with self.assertRaisesRegex(GoalError, "still present"):
            resumed_cycle.resume("cycle", "Resume after observed stopping.", ownership_evidence=[self.proof])
        self.assertEqual(self.current().sha256, stopped.sha256)
        fresh.reject_prior = False
        resumed = resumed_cycle.resume("cycle", "Resume after observed stopping.", ownership_evidence=[self.proof])
        self.assertEqual(resumed.state["execution"]["generation"], 2)
        with self.assertRaisesRegex(GoalError, "observed actor or session"):
            self.cycle.advance("cycle", evidence=[self.proof])
        with self.assertRaisesRegex(GoalError, "Reconcile"):
            resumed_cycle.advance("cycle", evidence=[self.proof])
        with patch("goal_cycle.delivery.observe_begin", return_value={
            "status": "ready", "head": "b" * 40, "destination": None, "observed_at": utc_now(),
        }) as readback:
            first = resumed_cycle.observe_git(reference)
            revision = self.current().revision
            second = resumed_cycle.observe_git(reference)
        self.assertEqual(first, second)
        self.assertEqual(readback.call_count, 2)
        self.assertEqual(self.current().revision, revision)

    def test_retry_backoff_and_unchanged_failure_hold(self):
        self.cycle.start("cycle", self.scope)
        self.study("mode")
        self.advance()
        self.advance()
        reference, call = self.owner("project-commit", "begin", interrupted=True)
        observation = self.effect(reference, call, self.proof)
        self.cycle.reconcile(reference, outcome="no_effect", observation=observation)
        result = self.current().state["operations"][reference["operation_id"]]["result"]
        with self.assertRaisesRegex(GoalError, "two-second"):
            self.cycle.reserve("cycle", call, evidence=[self.proof], rationale="Transient exact retry.", retry_receipt=result)
        future = datetime.now(timezone.utc) + timedelta(seconds=5)
        with patch("goal_cycle.datetime") as clock:
            clock.now.return_value = future
            clock.fromisoformat.side_effect = datetime.fromisoformat
            retry = self.cycle.reserve("cycle", call, evidence=[self.proof], rationale="Transient exact retry.",
                                       retry_receipt=result)
        with authority.authorize_commit(self.store, retry, actor=self.host.bound(self.current()), call=call):
            pass
        self.cycle.reconcile(retry, outcome="no_effect", observation=self.effect(retry, call, self.proof))
        result = self.current().state["operations"][reference["operation_id"]]["result"]
        with self.assertRaisesRegex(GoalError, "materially new"):
            self.cycle.reserve("cycle", call, evidence=[self.proof], rationale="Reject unchanged failure.",
                               retry_receipt=result)

    def test_inspection_and_wrong_user_event_do_not_admit_work(self):
        self.host.action = "resume"
        with self.assertRaisesRegex(GoalError, "command differs"):
            self.cycle.start("cycle", self.scope)
        self.assertFalse((self.root / "GOALS").exists())
        self.host.action = "start"
        started = self.cycle.start("cycle", self.scope)
        self.assertEqual(inspect(self.store, "cycle")["revision"], started.revision)
        self.assertEqual(inspect(self.store, "cycle")["criterion_id"], "mode")
        self.assertEqual(self.current().sha256, started.sha256)

    def test_new_native_reservation_requires_binding_and_preserves_legacy_no_effect(self):
        started = self.cycle.start("cycle", self.scope)
        arguments = {"task_name": "original", "message": "Original unbound recommendation."}
        target = {"id": "/root/original", "path": None, "revision": None, "sha256": None}
        call = authority.owner_call("native", "spawn", target, arguments, ["GOALS/cycle"])
        with self.assertRaises(GoalError):
            self.cycle.reserve("cycle", call, evidence=[self.proof], rationale="Unbound new dispatch.")
        with self.assertRaises(GoalError):
            self.cycle.admit_native("cycle", arguments, evidence=[self.proof], rationale="Unbound new dispatch.")
        wrong_reads = {**READS, "role_sha256": "a" * 64}
        wrong = spawn_arguments(self.root, "original", role="recommendations-formulator",
                                assignment_id="original", reads=wrong_reads)
        with self.assertRaisesRegex(GoalError, "role reads"):
            self.cycle.admit_native("cycle", wrong, evidence=[self.proof], rationale="Wrong role pair.")
        self.assertEqual(self.current().sha256, started.sha256)
        # Model the existing r2 decision written before the new reservation gate.
        reference = authority.reserve_decision(self.store, "cycle", started.revision, started.sha256,
                                               actor=self.host.bound(started), call=call, evidence=[self.proof],
                                               rationale="Historical reserved intent.")
        self.cycle.reconcile(reference, outcome="no_effect",
                             observation={**self.effect(reference, call, self.proof), "revision": "no-launch"})
        self.assertEqual(self.current().state["operations"][reference["operation_id"]]["status"], "no_effect")
        self.assertTrue(self.store._missing(f"{NATIVE_DISPATCH}/{digest(arguments)}.json"))


class NativeSourceTests(unittest.TestCase):
    def test_session_lookup_stays_within_the_selected_codex_profile(self):
        with TemporaryDirectory() as folder:
            base = Path(folder).resolve()
            home = base / "home"
            isolated = base / "isolated-codex"
            thread = str(uuid4())
            default_log = home / ".codex" / "sessions" / f"rollout-default-{thread}.jsonl"
            isolated_log = isolated / "sessions" / f"rollout-isolated-{thread}.jsonl"
            for log in (default_log, isolated_log):
                log.parent.mkdir(parents=True)
                log.touch()
            with patch("goal_native_host.Path.home", return_value=home), patch.dict(os.environ):
                os.environ.pop("CODEX_HOME", None)
                self.assertEqual(_session_file(thread), default_log)
                os.environ["CODEX_HOME"] = str(isolated)
                self.assertEqual(_session_file(thread), isolated_log)
                isolated_log.unlink()
                with self.assertRaisesRegex(GoalError, "unique supported Codex-owned session"):
                    _session_file(thread)
                os.environ["CODEX_HOME"] = "relative-profile"
                with self.assertRaisesRegex(GoalError, "absolute Codex home"):
                    _session_file(thread)

    def test_role_catalog_modes_and_invalid_responses(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        root = Path(directory.name).resolve()
        (root / "project.json").write_text('{"project_id":"fixture"}', encoding="utf-8")
        store = GoalStore(root)
        entries = {}
        for mode, name in (("child", "recommendations-formulator"), ("host", "goal-manager")):
            pair = root / "Roles" / name
            pair.mkdir(parents=True)
            entry = {"name": name, "valid": True, "diagnostics": [], "folder": f"Roles/{name}",
                     "description": "Selected role fixture"}
            for kind, filename in (("agents", "AGENTS.md"), ("role", "ROLE.md")):
                path = pair / filename
                path.write_text(filename, encoding="utf-8")
                entry[f"{kind}_file"] = path.relative_to(root).as_posix()
                entry[f"{kind}_sha256"] = sha256(path.read_bytes())
            if mode == "host":
                entry["mode"] = mode
            entries[mode] = entry
        with patch("goal_native_host.subprocess.run") as show:
            for mode, entry in entries.items():
                show.return_value = subprocess.CompletedProcess([], 0, json.dumps(entry), "")
                result = _role(store, entry["name"], mode)
                self.assertEqual(result, {field: {**entry, "mode": mode}[field]
                                          for field in ("name", "mode", *READS)})
                self.assertEqual(show.call_args.args[0][-6:],
                                 ["show", entry["name"], "--mode", mode, "--format", "json"])
                self.assertTrue(show.call_args.kwargs["check"])
            child, host = entries["child"], entries["host"]
            for mode, entry, response in (
                ("child", child, {**child, "mode": "host"}),
                ("child", child, {**child, "mode": None}),
                ("child", child, {**child, "valid": False}),
                ("child", child, {**child, "name": "another"}),
                ("host", host, {key: value for key, value in host.items() if key != "mode"}),
                ("child", child, [child]),
                ("child", child, {**child, "role_sha256": "0" * 64}),
            ):
                with self.subTest(mode=mode, response=response):
                    show.return_value = subprocess.CompletedProcess([], 0, json.dumps(response), "")
                    with self.assertRaises(GoalError):
                        _role(store, entry["name"], mode)
            show.side_effect = subprocess.CalledProcessError(2, ["show"])
            with self.assertRaises(GoalError):
                _role(store, child["name"], "child")

    def test_exact_live_source_shape_and_closed_turn(self):
        with TemporaryDirectory() as folder:
            root = Path(folder).resolve()
            (root / "project.json").write_text('{"project_id":"fixture"}', encoding="utf-8")
            store = GoalStore(root)
            session, thread, turn = [str(uuid4()) for _ in range(3)]
            record = root / "runtime.jsonl"
            process = {"host": "fixture-host", "boot": str(uuid4()), "pid": 20, "start": [3000]}
            scope = {"fixture": "exact scope"}
            raw = json.dumps(scope).encode()
            (root / "mandate.json").write_bytes(raw)

            def event(kind, **payload):
                with record.open("a", encoding="utf-8") as target:
                    target.write(json.dumps({"type": kind, "timestamp": utc_now(), "payload": payload}) + "\n")

            event("session_meta", id=thread, session_id=session, thread_source="user",
                  runtime_workspace_roots=[str(root.parent)])
            event("event_msg", type="task_started", turn_id=turn)
            event("turn_context", turn_id=turn, model="fixture-model", effort="fixture-effort", cwd=str(root.parent))
            event("event_msg", type="item_completed", turn_id=turn, thread_id=thread,
                  item={"type": "UserMessage", "client_id": "user-1",
                        "content": [{"type": "text", "text": f"$pursue-goal start native --project-root '{root}' "
                                     f"--mandate 'mandate.json@{sha256(raw)}'"}]})
            metadata = {"turn_id": turn}
            event("response_item", type="function_call", namespace="collaboration", name="list_agents",
                  call_id="roster-1", arguments="{}", internal_chat_message_metadata_passthrough=metadata)
            event("response_item", type="function_call_output", call_id="roster-1",
                  output=json.dumps({"agents": [{"agent_name": "/root", "agent_status": "running"}]}),
                  internal_chat_message_metadata_passthrough=metadata)
            with (patch.dict(os.environ, {"CODEX_THREAD_ID": thread, "CODEX_SESSION_ID": session}),
                  patch("goal_native_host._session_file", return_value=record),
                  patch("goal_native_host._app_ancestor", return_value=process),
                  patch("goal_native_host._role", return_value={"mode": "host", **READS})):
                host = CodexHost(store, READS)
                self.assertEqual(host.invocation("start", "native", scope).event_id, "user-1")
                with self.assertRaisesRegex(GoalError, "exact mandate bytes"):
                    host.invocation("start", "native", {"fixture": "changed scope"})
                self.assertEqual(host.actor(1).actor, "/root")
                event("event_msg", type="task_complete", turn_id=turn)
                with self.assertRaisesRegex(GoalError, "turn"):
                    host.actor(1)


class RecordedNativeLaunchTests(unittest.TestCase):
    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name).resolve()
        (self.root / "project.json").write_text('{"project_id":"fixture"}', encoding="utf-8")
        self.store = GoalStore(self.root)
        self.parent, self.parent_turn, self.receiver, self.receiver_turn = (str(uuid4()) for _ in range(4))
        self.current, self.current_turn = (str(uuid4()) for _ in range(2))
        self.actor = "/root/formulator"
        self.role = "recommendations-formulator"
        self.assignment = "qual-recommendation"
        self.settings = {"model": "fixture-model", "effort": "fixture-effort"}
        self.arguments = spawn_arguments(self.root, "formulator", role=self.role, assignment_id=self.assignment,
                                         reads=READS)
        self.arg_sha = digest(self.arguments)
        self.ack = startup_ack(self.arguments["message"], actor=self.actor, reads=READS)
        self.ack_text = json.dumps(self.ack, sort_keys=True)
        self.opaque = "Opaque fixture bytes for the encrypted startup"
        self.origin = self.store._object("fixture/origin.json", {
            "root": str(self.root), "actor": "/root", "thread": self.parent, "turn": self.parent_turn,
            "session": self.parent, "settings": self.settings,
        })
        self.host = object.__new__(CodexHost)
        self.host.store = self.store
        patcher = patch("goal_native_host._role", return_value={"name": self.role, "mode": "child", **READS})
        self.role_check = patcher.start()
        self.addCleanup(patcher.stop)
        self.dispatch = self.host.prepare_launch(self.arguments)

    def event(self, thread, family, **payload):
        self.seconds += 1
        stamp = (datetime(2026, 1, 1, tzinfo=timezone.utc) + timedelta(seconds=self.seconds)).isoformat()
        with (self.root / f"{thread}.jsonl").open("a", encoding="utf-8") as stream:
            stream.write(json.dumps({"type": family, "timestamp": stamp, "payload": payload}) + "\n")

    def tool(self, thread, turn, call_id, name, arguments, result, *, activity=None):
        metadata = {"turn_id": turn}
        self.event(thread, "response_item", type="function_call", namespace="collaboration", name=name,
                   call_id=call_id, arguments=json.dumps(arguments), internal_chat_message_metadata_passthrough=metadata)
        if activity:
            self.event(thread, "event_msg", type="item_completed", thread_id=thread, turn_id=turn, item=activity)
        self.event(thread, "response_item", type="function_call_output", call_id=call_id, output=json.dumps(result),
                   internal_chat_message_metadata_passthrough=metadata)

    def roster(self, thread, turn, call_id, result=None):
        rows = [{"agent_name": "/root", "agent_status": "running"}]
        if result is not None:
            rows.append({"agent_name": self.actor, "agent_status": {"completed": result}})
        self.tool(thread, turn, call_id, "list_agents", {}, {"agents": rows})

    def root_turn(self, thread, turn):
        self.event(thread, "session_meta", id=thread, session_id=thread, thread_source="user")
        self.event(thread, "event_msg", type="task_started", turn_id=turn, root_turn_id=turn)
        self.event(thread, "turn_context", turn_id=turn, root_turn_id=turn, **self.settings)

    def recorded(self, problem=None, *, plaintext=False, roster_output=None):
        self.seconds = 0
        for record in self.root.glob("*.jsonl"):
            record.unlink()
        parent, turn = self.parent, self.parent_turn
        receiver, child_turn = self.receiver, self.receiver_turn
        self.root_turn(parent, turn)
        activity = {"type": "SubAgentActivity", "kind": "started", "id": "launch",
                    "agent_path": self.actor, "agent_thread_id": receiver, "model": self.settings["model"],
                    "reasoning_effort": self.settings["effort"]}
        if problem == "activity":
            activity["agent_path"] = "/root/another"
        if problem == "call":
            activity["id"] = "another-call"
        arguments = self.arguments if plaintext else {**self.arguments, "message": self.opaque}
        if problem == "target":
            arguments["task_name"] = "another"
        launch = lambda: self.tool(parent, turn, "launch", "spawn_agent", arguments,
                                   {"task_name": self.actor}, activity=activity)
        launch()
        if problem == "roster-too-early":
            self.roster(parent, turn, "early-roster", self.ack_text)
        self.event(receiver, "session_meta", id=receiver, session_id=parent, thread_source="subagent",
                   parent_thread_id=parent, forked_from_id=None if problem=="fork" else parent,
                   subagent_history_start_ordinal=2, agent_path=self.actor,
                   source={"subagent": {"thread_spawn": {"parent_thread_id": parent,
                                                         "agent_path": self.actor, "depth": 1}}})
        self.event(receiver, "event_msg", type="task_started", turn_id=turn, root_turn_id=turn)
        self.event(receiver, "event_msg", type="task_started", turn_id=child_turn, root_turn_id=turn,
                   turn_attribution={"turn_id": child_turn, "root_turn_id": turn, "initiating_agent_path": "/root",
                                     "parent_turn_id": self.current_turn if problem=="parent-turn" else turn})
        settings = {**self.settings, "effort": "different"} if problem=="effort" else self.settings
        self.event(receiver, "turn_context", turn_id=child_turn, root_turn_id=turn, **settings)
        provenance = {"provenance": {"type": "tool", "namespace": "collaboration"}}
        delivery = {"type": "agent_message", "id": "native-delivery", "author": "/root", "recipient": self.actor,
                    "content": [
                        {"type": "input_text",
                         "text": f"Message Type: NEW_TASK\nTask name: {self.actor}\nSender: /root\nPayload:\n"},
                        {"type": "encrypted_content",
                         "encrypted_content": "unequal opaque" if problem=="opaque" else self.opaque}],
                    "internal_chat_message_metadata_passthrough": {
                        "turn_id": self.current_turn if problem=="receiver-turn" else child_turn,
                        "content_item_metadata": [provenance, provenance]}}
        if problem == "envelope":
            delivery["author"] = "/root/another"
        self.event(receiver, "response_item", **delivery)
        self.event(receiver, "response_item", **{**delivery, "id": "other-native-message",
                   "content": [{"type": "input_text", "text": "Message Type: MESSAGE\n"}]})
        if problem == "duplicate-delivery":
            self.event(receiver, "response_item", **delivery)
        terminal = json.dumps({**self.ack, "arguments_sha256": "f" * 64}) if problem=="ack" else self.ack_text
        if problem == "reads":
            terminal = json.dumps({**self.ack, "role_sha256": "f" * 64})
        if problem != "no-ack":
            self.event(receiver, "event_msg", type="item_completed", thread_id=receiver, turn_id=child_turn,
                       item={"type": "AgentMessage", "phase": "final_answer", "id": "first-answer",
                             "content": [{"type": "Text", "text": terminal}]})
            self.event(receiver, "event_msg", type="task_complete", turn_id=child_turn, root_turn_id=turn,
                       last_agent_message="different terminal" if problem=="terminal" else terminal)
        if problem == "followup-first":
            self.tool(parent, turn, "premature-work", "followup_task", {"target": self.actor}, {})
        if roster_output is not None:
            metadata = {"turn_id": turn}
            self.event(parent, "response_item", type="function_call", namespace="collaboration",
                       name="list_agents", call_id="incomplete-roster", arguments="{}",
                       internal_chat_message_metadata_passthrough=metadata)
            self.event(parent, "response_item", type="function_call_output", call_id="incomplete-roster",
                       output=roster_output, internal_chat_message_metadata_passthrough=metadata)
        if problem not in {"no-roster", "roster-too-early"}:
            self.roster(parent, turn, "original-roster", terminal)
        if problem == "duplicate-result":
            launch()
        self.tool(parent, turn, "work", "followup_task", {"target": self.actor}, {})
        self.roster(parent, turn, "later-roster", "Later work output.")
        self.event(parent, "event_msg", type="task_complete", turn_id=turn, root_turn_id=turn)
        self.root_turn(self.current, self.current_turn)
        self.roster(self.current, self.current_turn, "fresh-roster")

    def launch(self, **kwargs):
        file = lambda thread: self.root / f"{thread}.jsonl"
        current = _read_turn(file(self.current), self.current)
        with (patch("goal_native_host._session_file", side_effect=file),
              patch.object(self.host, "current_turn", return_value=current)):
            return self.host.launch(self.actor, arguments_sha256=self.arg_sha, origin=self.origin, **kwargs)

    def test_encrypted_ack_reopens_original_roster_after_followup_and_new_session(self):
        self.recorded()
        observed = self.launch(dispatch=self.dispatch)
        self.assertEqual(observed["transport"], "encrypted")
        self.assertEqual(observed["startup"]["thread"], self.receiver)
        self.assertEqual(observed["startup"]["roster"]["call_id"], "original-roster")
        self.assertEqual(observed["dispatch"], self.dispatch)
        persisted = json.dumps(observed)
        for private in (self.opaque, self.arguments["message"], self.ack_text):
            self.assertNotIn(private, persisted)
        returned = self.store._object("fixture/returned.json", {"current": True})
        path = self.root / f"{self.current}.jsonl"
        self.roster(self.current, self.current_turn, "startup-only-roster", self.ack_text)
        with patch.object(self.host, "current_turn", return_value=_read_turn(path, self.current)):
            with self.assertRaises(GoalError):
                self.host.child(self.actor, role=self.role, reads=READS, returned=returned,
                                assignment_id=self.assignment, launch=observed)
        result = json.dumps({"assignment": self.assignment, "receipt": returned, **READS})
        self.roster(self.current, self.current_turn, "work-roster", result)
        with patch.object(self.host, "current_turn", return_value=_read_turn(path, self.current)):
            proof = self.host.child(self.actor, role=self.role, reads=READS, returned=returned,
                                    assignment_id=self.assignment, launch=observed)
            self.assertEqual(proof["launch"]["startup"], observed["startup"])
            self.assertEqual(proof["roster"]["call_id"], "work-roster")
            with self.assertRaises(GoalError):
                self.host.child(self.actor, role=self.role, reads=READS, returned=returned,
                                assignment_id="different-assignment", launch=observed)

    def test_ambiguous_mismatched_and_stale_encrypted_bindings_hold(self):
        for problem in ("activity", "call", "target", "fork", "parent-turn", "effort", "receiver-turn",
                        "opaque", "envelope", "duplicate-delivery", "ack", "reads", "no-ack", "terminal",
                        "followup-first", "no-roster", "roster-too-early", "duplicate-result"):
            with self.subTest(problem=problem):
                self.recorded(problem)
                with self.assertRaises(GoalError):
                    self.launch(dispatch=self.dispatch)
        self.recorded()
        self.role_check.return_value = {"name": self.role, "mode": "child", **READS, "role_sha256": "f" * 64}
        with self.assertRaises(GoalError):
            self.launch(dispatch=self.dispatch)

    def test_aborted_startup_roster_matches_later_actual_roster(self):
        self.recorded(roster_output="aborted before dispatch")
        observed = self.launch(dispatch=self.dispatch)
        self.assertEqual(observed["startup"]["roster"]["call_id"], "original-roster")

    def test_aborted_startup_roster_cannot_supply_missing_receipt(self):
        self.recorded("no-roster", roster_output="aborted before dispatch")
        with self.assertRaisesRegex(GoalError, "lacks a settled startup roster"):
            self.launch(dispatch=self.dispatch)

    def test_other_malformed_startup_roster_holds(self):
        self.recorded(roster_output="unexpected transport failure")
        with self.assertRaisesRegex(GoalError, "native tool result could not be read"):
            self.launch(dispatch=self.dispatch)

    def test_plaintext_uses_original_exact_arguments_digest(self):
        self.recorded(plaintext=True)
        self.assertEqual(self.launch()["transport"], "plaintext")
        self.assertEqual(self.launch(dispatch=self.dispatch)["transport"], "plaintext")
        with self.assertRaises(GoalError):
            startup_ack(self.arguments["message"] + "\n", actor=self.actor, reads=READS)

    def test_predecessor_plaintext_reopens_its_original_read_and_assignment_proof(self):
        self.arguments["message"] = f"{self.role} {self.assignment} {' '.join(READS.values())}"
        self.arg_sha = digest(self.arguments)
        self.recorded(plaintext=True)
        saved = self.launch()
        legacy = {key: saved[key] for key in ("actor", "call_id", "arguments_sha256", "sha256", "observed_at")}
        returned = self.store._object("fixture/returned.json", {"current": True})
        self.roster(self.current, self.current_turn, "work-roster",
                    json.dumps({"assignment": self.assignment, "receipt": returned, **READS}))
        path = self.root / f"{self.current}.jsonl"
        with (patch("goal_native_host._session_file", side_effect=lambda t: self.root / f"{t}.jsonl"),
              patch.object(self.host, "current_turn", return_value=_read_turn(path, self.current))):
            proof = self.host.child(self.actor, role=self.role, reads=READS, returned=returned,
                                    assignment_id=self.assignment, launch=legacy, legacy_origin=self.origin)
            self.assertEqual(proof["launch"]["transport"], "plaintext")
            with self.assertRaisesRegex(GoalError, "plaintext"):
                self.host.child(self.actor, role=self.role, reads=READS, returned=returned,
                                assignment_id="different", launch=legacy, legacy_origin=self.origin)


if __name__ == "__main__":
    unittest.main()
