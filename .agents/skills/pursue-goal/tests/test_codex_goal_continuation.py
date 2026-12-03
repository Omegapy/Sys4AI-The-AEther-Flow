"""Exercise native goal continuations through the normal host and isolated goal store."""

import json
import os
from contextlib import nullcontext
from datetime import datetime, timezone
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import Mock, patch
from uuid import uuid4

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from goal_native_host import CodexHost, _MEMORY_RELEASE_CHOICE
from goal_cycle import GoalCycle
from goal_state import GoalError, GoalStore, control_request, sha256, utc_now


class ContinuationTests(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        subprocess.run(["git", "init", "-q", str(self.root)], check=True)
        (self.root / "project.json").write_text('{"project_id":"fixture"}')
        self.store = GoalStore(self.root)
        self.thread, self.session = str(uuid4()), str(uuid4())
        self.record = self.root / "rollout.jsonl"
        self.home = self.root / "profile"
        self.attachment = self.home / "attachments" / str(uuid4()) / "goal-objective.md"
        self.attachment.parent.mkdir(parents=True)
        self.attachment.write_text("$pursue-goal start GOAL-local\nStudy a local model.\n")
        self.live = {"threadId": self.thread, "createdAt": 1, "status": "active",
                     "objective": f"Read the Codex goal objective file at {self.attachment} before continuing."}
        self.reads = {"agents_sha256": "a" * 64, "role_sha256": "b" * 64}
        self.process = {"host": "fixture", "boot": str(uuid4()), "pid": os.getpid(), "start": ["fixture start"]}
        for mock in (patch.dict(os.environ, {"CODEX_THREAD_ID": self.thread, "CODEX_SESSION_ID": self.session}),
                     patch("goal_native_host._session_file", return_value=self.record),
                     patch("goal_native_host._codex_home", return_value=self.home),
                     patch("goal_native_host._app_ancestor", return_value=self.process),
                     patch("goal_native_host._role", return_value={"name": "goal-manager", "mode": "host", **self.reads})):
            mock.start()
            self.addCleanup(mock.stop)
        self.event("session_meta", id=self.thread, session_id=self.session, thread_source="user",
                   runtime_workspace_roots=[str(self.root)])
        self.origin = self.start_turn("composer")
        self.event("event_msg", type="thread_goal_updated", threadId=self.thread, goal=self.live)
        scope = {"objective": "Study a local model.", "criteria": {"measure": "Check its scope."},
                 "exclusions": ["External delivery"], "scientific_scope": {"mode": "fixed-assumption-audit",
                 "protected_premises": ["Fixed domain"], "target": "An observed consequence."},
                 "grants": [{"owner": "trd", "operation": "create", "paths": ["TRDs"]}],
                 "resource_limits": {"cycles": 2}, "continuation": "explicit-resume", "destination": None}
        raw = json.dumps(scope).encode()
        (self.root / "scope.json").write_bytes(raw)
        self.scope_ref = {"path": "scope.json", "sha256": sha256(raw)}
        host = self.host()
        option = host.start_option(self.scope_ref)
        title = "Select the version for this goal."
        metadata = {"turn_id": self.origin}
        self.event("response_item", type="function_call", namespace="functions", name="request_user_input_async",
                   call_id="version", arguments=json.dumps({"questions": [{"title": title, "options": [option]}]}),
                   internal_chat_message_metadata_passthrough=metadata)
        self.event("response_item", type="function_call_output", call_id="version", output='{"accepted":true}',
                   internal_chat_message_metadata_passthrough=metadata)
        answer = [{"questionItemId": json.dumps(["request_user_input_async", "version", 0]),
                   "question": title, "answer": option}]
        self.user(self.origin, "selected", "<send_user_message_question_reply>\n" + json.dumps(answer)
                  + "\n</send_user_message_question_reply>")
        invocation = host.invocation("start", "GOAL-local", scope)
        self.snapshot = self.store.create("GOAL-local", scope, invocation=invocation, actor=host.actor(1))

    def event(self, kind, **payload):
        with self.record.open("a", encoding="utf-8") as stream:
            stream.write(json.dumps({"type": kind, "payload": payload, "timestamp": utc_now()}) + "\n")

    def start_turn(self, trigger, *, roster=True):
        turn = str(uuid4())
        self.event("event_msg", type="task_started", turn_id=turn, root_turn_id=turn,
                   turn_attribution={"turn_id": turn, "turn_trigger": trigger, "root_turn_id": turn,
                                     "parent_turn_id": None, "initiating_agent_path": None})
        self.event("turn_context", turn_id=turn, model="fixture-model", effort="fixture-effort", cwd=str(self.root))
        if roster:
            metadata = {"turn_id": turn}
            self.event("response_item", type="function_call", namespace="collaboration", name="list_agents",
                       call_id=turn, arguments="{}", internal_chat_message_metadata_passthrough=metadata)
            self.event("response_item", type="function_call_output", call_id=turn,
                       output='{"agents":[{"agent_name":"/root","agent_status":"running"}]}',
                       internal_chat_message_metadata_passthrough=metadata)
        return turn

    def end(self, turn, kind="task_complete"):
        self.event("event_msg", type=kind, turn_id=turn)

    def user(self, turn, identity, body):
        self.event("event_msg", type="item_completed", thread_id=self.thread, turn_id=turn,
                   item={"type": "UserMessage", "client_id": identity, "content": [{"type": "text", "text": body}]})

    def host(self):
        return CodexHost(self.store, self.reads, codex_goal=self.live)

    def edit_delivery(self, *, added=None, provenance="harness", alter_brief=False):
        selected = self.home / "attachments" / str(uuid4()) / "goal-objective.md"
        selected.parent.mkdir()
        skill = self.root / ".agents/skills/project-commit-push/SKILL.md"
        skill.parent.mkdir(parents=True, exist_ok=True)
        skill.write_text("# Project commit and push\n")
        line = f"Use [$project-commit-push]({skill}) to push to the remote. Do it after a task is done."
        brief = self.attachment.read_text()
        selected.write_text((brief.replace("local model", "new model") if alter_brief else brief)
                            + "\n" + (added or line))
        self.select_in_editor(selected, provenance)
        return selected

    def select_in_editor(self, selected, provenance="harness"):
        now = datetime.now(timezone.utc)
        self.live = {**self.live, "objective": f"Read the Codex goal objective file at {selected} before continuing.",
                     "updatedAt": int(now.timestamp())}
        text = ('<codex_internal_context source="user_goal">\nUser set the goal: "' + self.live["objective"]
                + '"\nUser set goal status: "active".\n</codex_internal_context>')
        records = [("response_item", {"type": "message", "id": "msg_" + str(uuid4()), "role": "user",
                    "content": [{"type": "input_text", "text": text}], "internal_chat_message_metadata_passthrough": {
                        "content_item_kinds": ["user.goal"], "content_item_metadata": [
                            {"provenance": {"type": provenance, "hook": False}}]}}),
                   ("event_msg", {"type": "thread_goal_updated", "threadId": self.thread, "goal": self.live})]
        with self.record.open("a") as stream:
            for kind, payload in records:
                stream.write(json.dumps({"type": kind, "payload": payload, "timestamp": now.isoformat()}) + "\n")

    def fresh_attachment(self, brief):
        self.end(self.origin)
        self.origin = self.start_turn("composer")
        self.attachment = self.home / "attachments" / str(uuid4()) / "goal-objective.md"
        self.attachment.parent.mkdir()
        self.attachment.write_text(brief)
        self.select_in_editor(self.attachment)

    def test_editor_selected_prose_starts_and_continues_without_a_version_choice(self):
        self.fresh_attachment("$pursue-goal start GOAL-fresh\nStudy a local model.\n")
        self.live["updatedAt"] += 1  # A usage notification keeps the original editor selection.
        self.event("event_msg", type="thread_goal_updated", threadId=self.thread, goal=self.live)
        self.user(self.origin, "fresh-start", "/goal " + self.live["objective"])
        current = GoalCycle(self.store, self.host(), verify=lambda *_args: False).start(
            "GOAL-fresh", self.snapshot.mandate["scope"])
        self.assertEqual(current.state["control"]["event_id"], "fresh-start")
        proof = self.store._json(self.host().bound(current).evidence["path"])[0]
        self.assertIn("attachment_editor", proof["codex_goal"])
        self.assertNotIn("question", proof["codex_goal"])
        repeated = GoalCycle(self.store, self.host(), verify=lambda *_args: False).start(
            "GOAL-fresh", self.snapshot.mandate["scope"])
        self.assertEqual((repeated.revision, repeated.sha256), (current.revision, current.sha256))
        self.edit_delivery()
        self.end(self.origin)
        self.start_turn("goal")
        continued = self.store._json(self.host().bound(current).evidence["path"])[0]
        self.assertEqual(continued["post_task_delivery"]["condition"], "after-task-completion")
        self.assertEqual(continued["continuation"]["user_event_id"], "fresh-start")

    def test_editor_selected_pin_is_reused_by_a_short_start(self):
        self.fresh_attachment("$pursue-goal start GOAL-fresh --mandate scope.json@" + self.scope_ref["sha256"])
        for prompt in ("$pursue-goal start GOAL-fresh", "Start GOAL-fresh."):
            self.user(self.origin, str(uuid4()), prompt)
            self.assertEqual(self.host().invocation("start", "GOAL-fresh", self.snapshot.mandate["scope"]).goal_id,
                             "GOAL-fresh")
            with self.assertRaisesRegex(GoalError, "exact mandate bytes"):
                self.host().invocation("start", "GOAL-fresh", {"objective": "Changed"})

    def test_changed_attachment_and_unrelated_turn_cannot_start_from_the_editor(self):
        self.fresh_attachment("$pursue-goal start GOAL-fresh\nStudy a local model.\n")
        self.user(self.origin, "unrelated", "Report progress.")
        with self.assertRaises(GoalError):
            self.host().invocation("start", "GOAL-fresh", self.snapshot.mandate["scope"])
        self.attachment.write_text("$pursue-goal start GOAL-fresh\nA changed model.\n")
        self.live["updatedAt"] += 2
        self.event("event_msg", type="thread_goal_updated", threadId=self.thread, goal=self.live)
        self.user(self.origin, "changed-start", "$pursue-goal start GOAL-fresh")
        with self.assertRaisesRegex(GoalError, "selected attachment version"):
            self.host().invocation("start", "GOAL-fresh", self.snapshot.mandate["scope"])
        self.assertFalse((self.root / "GOALS/GOAL-fresh").exists())

    def test_editor_delivery_append_preserves_live_science_and_automatic_turns(self):
        self.edit_delivery()
        for automatic in (False, True):
            if automatic:
                self.end(self.origin)
                self.start_turn("goal")
            actor = self.host().bound(self.snapshot)
            proof = self.store._json(actor.evidence["path"])[0]
            self.assertEqual(actor.generation, 1)
            self.assertEqual(proof["codex_goal"]["user_mandate"], self.scope_ref)
            self.assertEqual(proof["post_task_delivery"]["condition"], "after-task-completion")
            self.assertNotEqual(proof["current_codex_selection"]["brief_sha256"], proof["codex_goal"]["brief_sha256"])
        self.assertIsNone(self.snapshot.mandate["scope"]["destination"])

    def test_edited_goal_can_resume_then_continue_in_new_generation(self):
        self.edit_delivery()
        self.check_resume_and_continuation("Resume")

    def stop_for_editor(self):
        self.snapshot = GoalCycle(self.store, self.host(), verify=lambda *_: False).hold("GOAL-local", "Await owner.")
        self.event("event_msg", type="thread_goal_updated", threadId=self.thread,
                   goal={**self.live, "status": "blocked"})
        self.end(self.origin)
        return self.start_turn("composer")

    def status_editor(self, *, provenance="harness", identifier="msg_reactivated", goal=None, timestamp=None):
        when = datetime.now(timezone.utc)
        self.live = {**(goal or self.live), "updatedAt": timestamp or int(when.timestamp())}
        metadata = {"content_item_kinds": ["user.goal"],
                    "content_item_metadata": [{"provenance": {"type": provenance, "hook": False}}]}
        self.event("response_item", type="message", role="user", id=identifier,
                   content=[{"type": "input_text", "text": '<codex_internal_context source="user_goal">\n'
                            'User set goal status: "active".\n</codex_internal_context>'}],
                   internal_chat_message_metadata_passthrough=metadata)
        self.event("event_msg", type="thread_goal_updated", threadId=self.thread, goal=self.live)

    def test_attributable_editor_resume_with_separate_companion_then_automatic_turn(self):
        turn = self.stop_for_editor()
        self.user(turn, "owner-steering", "Release the approved dataset with its updated field names.")
        self.status_editor()
        host = self.host()
        cycle = GoalCycle(self.store, host, verify=lambda key, *_: key == "resume_ownership_and_effects")
        with patch("goal_native_host._process_start", return_value=self.process["start"]):
            resumed = cycle.resume("GOAL-local", "Resume by the user's native goal control.",
                                   ownership_evidence=[self.scope_ref])
        self.assertEqual(resumed.mandate, self.snapshot.mandate)
        self.assertEqual(resumed.state["control"]["event_id"], "owner-steering")
        observation = self.store._json(host.bound(resumed).evidence["path"])[0]
        proof = observation["codex_goal"]["editor_reactivation"]
        self.assertEqual(proof["stopped_project"], {"revision": self.snapshot.revision,
                                                     "sha256": self.snapshot.sha256, "status": "blocked"})
        self.assertEqual(proof["transition"]["editor_event_id"], "msg_reactivated")
        self.assertEqual(proof["transition"]["companion_sha256"], resumed.state["control"]["message_sha256"])
        self.assertEqual(proof["transition"]["companion_event_id"], "owner-steering")
        self.end(turn)
        next_turn = self.start_turn("goal")
        actor = self.host().bound(resumed)
        replay = self.store._json(actor.evidence["path"])[0]
        self.assertEqual(actor.generation, 2)
        self.assertEqual(replay["turn"], next_turn)
        self.assertEqual(replay["codex_goal"]["editor_reactivation"], proof)

    def test_status_editor_can_reopen_an_unannounced_tool_stop_only_with_a_new_native_update(self):
        self.edit_delivery()
        self.end(self.origin)
        earlier = self.start_turn("composer")
        self.user(earlier, "first-resume", "Resume")
        cycle = GoalCycle(self.store, self.host(), verify=lambda key, *_: key == "resume_ownership_and_effects")
        with patch("goal_native_host._process_start", return_value=self.process["start"]):
            self.snapshot = cycle.resume("GOAL-local", "Resume the selected brief.", ownership_evidence=[self.scope_ref])
        self.live = {**self.live, "updatedAt": 2}
        self.event("event_msg", type="thread_goal_updated", threadId=self.thread, goal=self.live)
        self.snapshot = GoalCycle(self.store, self.host(), verify=lambda *_: False).hold("GOAL-local", "Await owner.")
        self.end(earlier)
        turn = self.start_turn("composer")
        self.user(turn, "human", "Apply the chosen change.")
        baseline, original = self.record.read_bytes(), self.live
        self.status_editor(timestamp=2)
        self.assertIsNone(self.host().current_turn().editor_reactivation)
        self.record.write_bytes(baseline)
        self.live = original
        self.status_editor()
        host = self.host()
        request = control_request("GOAL-local", "resume", self.snapshot.revision, self.snapshot.sha256, "Continue.")
        self.assertEqual(host.invocation("resume", "GOAL-local", request).event_id, "human")
        observed = host._start_selection["editor_reactivation"]
        self.assertEqual(observed["transition"]["previous_announced_status"], "active")
        self.assertEqual(observed["stopped_project"]["status"], "blocked")
        cycle = GoalCycle(self.store, host, verify=lambda key, *_: key == "resume_ownership_and_effects")
        with patch("goal_native_host._process_start", return_value=self.process["start"]):
            resumed = cycle.resume("GOAL-local", "Continue.", ownership_evidence=[self.scope_ref])
        self.end(turn)
        self.start_turn("goal")
        actor = self.host().bound(resumed)
        proof = self.store._json(actor.evidence["path"])[0]
        self.assertEqual(actor.generation, 3)
        self.assertEqual(proof["codex_goal"]["editor_reactivation"], observed)
        self.assertEqual(proof["codex_goal"]["post_task_delivery"]["condition"], "after-task-completion")

    def test_editor_reactivation_needs_this_goal_and_human_companion(self):
        turn = self.stop_for_editor()
        baseline, original = self.record.read_bytes(), self.live
        request = control_request("GOAL-local", "resume", self.snapshot.revision, self.snapshot.sha256, "Resume.")
        for control, options, extra in [
            ("Inspect the dataset.", None, None),
            ("Please pause this research.", {}, None),
            ("Do not resume the current work.", {}, None),
            ("$pursue-goal cancel GOAL-local", {}, None),
            ("Approve the data.", {"provenance": "tool"}, None),
            ("Approve the data.", {"timestamp": 3}, None),
            ("Approve the data.", {"goal": {**original, "createdAt": 2}}, None),
            ("Approve the data.", {}, "Stop the current task."),
            (None, {}, None),
        ]:
            with self.subTest(control=control, options=options, extra=extra):
                self.record.write_bytes(baseline)
                self.live = original
                if control:
                    self.user(turn, "human", control)
                if options is not None:
                    self.status_editor(**options)
                if extra:
                    self.user(turn, "later", extra)
                with self.assertRaises(GoalError):
                    self.host().invocation("resume", "GOAL-local", request)
        self.record.write_bytes(baseline)
        self.live = original
        self.user(turn, "earlier", "Pause the work.")
        self.user(turn, "latest", "Consider changing the dataset.")
        self.status_editor()
        with self.assertRaises(GoalError):
            self.host().invocation("resume", "GOAL-local", request)

    def test_handled_push_retains_the_distinct_resume_across_automatic_turns(self):
        self.edit_delivery()
        self.end(self.origin)
        resumed_turn = self.start_turn("composer")
        self.user(resumed_turn, "resume", "Resume")
        skill = self.root / ".agents/skills/project-commit-push/SKILL.md"
        self.user(resumed_turn, "push", f"Please use [$project-commit-push]({skill}) for the checkpoint.")
        self.user(resumed_turn, "followup", "Can you push to the remote?")
        reason = "Resume the existing study."
        request = control_request("GOAL-local", "resume", self.snapshot.revision, self.snapshot.sha256, reason)
        host = self.host()
        with self.assertRaises(GoalError):
            host.invocation("resume", "GOAL-local", request)
        source = "a" * 40
        destination = {"remote": "origin", "ref": "refs/heads/main"}
        pushed = {"status": "delivered", "destination": destination, "exit_code": 0,
                  "head": source, "observed_commit": source, "outgoing": [source]}
        flow, coordinator = Mock(), Mock()
        coordinator.locked.side_effect = nullcontext
        coordinator.run_binding.return_value = {"mode": "push", "last_push": pushed, "destination": destination}
        flow.source_complete.return_value = True
        with patch("goal_delivery._open", return_value=(flow, coordinator)):
            with self.assertRaisesRegex(GoalError, "completed coordinator push"):
                host.record_handled_push("GOAL-local", resume_event_id="resume", source="b" * 40, push_event_id="push")
            flow.delivery_context.return_value = ({"before": "b" * 40}, None, None, None)
            with self.assertRaisesRegex(GoalError, "observed destination commit"):
                host.record_handled_push("GOAL-local", resume_event_id="resume", source=source, push_event_id="push")
            flow.delivery_context.return_value = ({"before": source}, None, None, None)
            handled = host.record_handled_push("GOAL-local", resume_event_id="resume", source=source, push_event_id="push")
            followup = host.record_handled_push("GOAL-local", resume_event_id="resume", source=source, push_event_id="followup")
        self.user(resumed_turn, "progress", "What is happening?")
        original = host.current_turn().user_events[0]
        self.assertEqual(host.invocation("resume", "GOAL-local", request).observed_at, original["timestamp"])
        cycle = GoalCycle(self.store, host, verify=lambda check, *_: check == "resume_ownership_and_effects")
        with patch("goal_native_host._process_start", return_value=self.process["start"]):
            resumed = cycle.resume("GOAL-local", reason, ownership_evidence=[handled])
        self.assertEqual(resumed.state["control"]["event_id"], "resume")
        admitted = self.store._json(host.bound(resumed).evidence["path"])[0]
        self.assertEqual(admitted["delivery_maintenance_choices"][0]["completed_push"]["handled"], handled)
        self.assertEqual(admitted["delivery_maintenance_choices"][1]["completed_push"]["handled"], followup)
        inquiry = admitted["delivery_maintenance_choices"][2]
        self.assertEqual(inquiry["event_id"], "progress")
        self.assertTrue(inquiry["status_inquiry"])
        self.end(resumed_turn)
        self.start_turn("goal")
        continued = self.store._json(self.host().bound(resumed).evidence["path"])[0]
        self.assertEqual(continued["continuation"]["delivery_maintenance_choices"], admitted["delivery_maintenance_choices"])

    def test_a_push_cannot_consume_an_intervening_stop(self):
        self.edit_delivery()
        self.end(self.origin)
        turn = self.start_turn("composer")
        self.user(turn, "resume", "Resume")
        self.user(turn, "stop", "Pause this research.")
        skill = self.root / ".agents/skills/project-commit-push/SKILL.md"
        self.user(turn, "push", f"Use [$project-commit-push]({skill}) for the previous checkpoint.")
        with self.assertRaisesRegex(GoalError, "intervening human instruction"):
            self.host().record_handled_push("GOAL-local", resume_event_id="resume", source="a" * 40)

    def test_status_cannot_start_a_resume_or_consume_a_stop(self):
        self.edit_delivery()
        self.end(self.origin)
        turn = self.start_turn("composer")
        self.user(turn, "status", "Status?")
        request = control_request("GOAL-local", "resume", self.snapshot.revision, self.snapshot.sha256, "Continue the study.")
        with self.assertRaises(GoalError):
            self.host().invocation("resume", "GOAL-local", request)
        self.user(turn, "resume", "Resume")
        self.user(turn, "stop", "What is happening? Pause the research.")
        self.user(turn, "latest-status", "What's the status?")
        with self.assertRaises(GoalError):
            self.host().invocation("resume", "GOAL-local", request)

    def test_task_capacity_choice_stays_bound_to_its_study_and_original_resume(self):
        self.check_capacity_choice("Authorize the Task-specific capacity update", "task_capacity_choice")

    def test_independently_approved_paper_policy_stays_bound_to_its_project_and_resume(self):
        self.check_capacity_choice(
            "Allow independently approved research PDFs in this project up to 2,000,000 bytes",
            "research_pdf_capacity_choice",
            pdf_policy={"project_id": self.store.project_id,
                        "document_type": "independently-approved-research-pdf", "maximum_bytes": 2_000_000})

    def check_capacity_choice(self, answer, kind, pdf_policy=None):
        from goal_native_host import _selected_option, _user_request

        self.edit_delivery()
        record = {"task_id": "TASK-fixture", "orchestration": {"writer": "/root/manager",
                  "execution_id": "EXEC-fixture", "generation": 1}}
        frozen = self.store._object("Verification/frozen-task.json", record)
        canonical = self.store._object("Tasks/Task-fixture/task.json", record)
        link = {"owner": "task", "target_id": record["task_id"], "revision": 8,
                "observed_at": utc_now(), "receipt": canonical}
        checkpoint = {**self.snapshot.state["checkpoint"], "owner_links": [link]}
        self.snapshot = self.store.checkpoint("GOAL-local", self.snapshot.revision, self.snapshot.sha256,
                                              actor=self.host().bound(self.snapshot), checkpoint=checkpoint)
        self.end(self.origin)
        turn = self.start_turn("composer")
        self.user(turn, "resume", "Resume")
        question = {"title": "Which evidence capacity update do you authorize?",
                    "options": [answer, "Keep the current capacity limit"]}
        metadata = {"turn_id": turn}
        self.event("response_item", type="function_call", namespace="functions", name="request_user_input_async",
                   call_id="capacity", arguments=json.dumps({"questions": [question]}),
                   internal_chat_message_metadata_passthrough=metadata)
        self.event("response_item", type="function_call_output", call_id="capacity", output='{"accepted":true}',
                   internal_chat_message_metadata_passthrough=metadata)
        reply = [{"questionItemId": json.dumps(["request_user_input_async", "capacity", 0]),
                  "question": question["title"], "answer": answer}]
        self.user(turn, "capacity-choice", "<send_user_message_question_reply>\n" + json.dumps(reply)
                  + "\n</send_user_message_question_reply>")
        host = self.host()
        observed = host.current_turn()
        _, checksum, body = _user_request(observed.user)
        selected, binding = _selected_option(observed, body)
        proof = {"project": self.store.project_id, "goal_id": "GOAL-local", "task_id": record["task_id"],
                 "canonical_task": canonical, "frozen_task": frozen, "native_thread": self.thread, "turn": turn,
                 "actual_user_event": "capacity-choice", "user_message_sha256": checksum,
                 "native_question_binding": binding, "offered_question": question, "answer": selected,
                 "manager": "/root/manager", "current_execution": "EXEC-fixture", "task_generation": 1}
        if pdf_policy is not None:
            proof["approved_research_pdf_policy"] = pdf_policy
            for field, value in (("project_id", "another-project"), ("document_type", "all-files"),
                                 ("maximum_bytes", 2_000_001)):
                changed = {**proof, "approved_research_pdf_policy": {**pdf_policy, field: value}}
                invalid = self.store._object("Verification/wrong-policy-" + field + ".json", changed)
                with self.assertRaisesRegex(GoalError, "project and exact byte limit"):
                    host.record_capacity_choice("GOAL-local", resume_event_id="resume", authority=invalid)
        wrong = self.store._object("Verification/foreign-choice.json", {**proof, "task_id": "TASK-elsewhere"})
        with self.assertRaisesRegex(GoalError, "existing study Task"):
            host.record_capacity_choice("GOAL-local", resume_event_id="resume", authority=wrong)
        auth = self.store._object("Verification/capacity-authority.json", proof)
        handled = host.record_capacity_choice("GOAL-local", resume_event_id="resume", authority=auth)
        cycle = GoalCycle(self.store, host, verify=lambda check, *_: check == "resume_ownership_and_effects")
        with patch("goal_native_host._process_start", return_value=self.process["start"]):
            resumed = cycle.resume("GOAL-local", "Resume the science.", ownership_evidence=[handled])
        attestation = self.store._json(host.bound(resumed).evidence["path"])[0]
        self.assertEqual(resumed.state["control"]["event_id"], "resume")
        self.assertEqual(attestation["delivery_maintenance_choices"][0][kind]["handled"], handled)

    def test_same_turn_release_choice_preserves_the_original_research_control(self):
        self.edit_delivery()
        metadata = {"turn_id": self.origin}
        offered = _MEMORY_RELEASE_CHOICE
        self.event("response_item", type="function_call", namespace="functions", name="request_user_input_async",
                   call_id="release", arguments=json.dumps({"questions": [offered]}),
                   internal_chat_message_metadata_passthrough=metadata)
        self.event("response_item", type="function_call_output", call_id="release", output='{"accepted":true}',
                   internal_chat_message_metadata_passthrough=metadata)
        answer = [{"questionItemId": json.dumps(["request_user_input_async", "release", 0]),
                   "question": offered["title"], "answer": offered["options"][0]}]
        self.user(self.origin, "release-answer", "<send_user_message_question_reply>\n" + json.dumps(answer)
                  + "\n</send_user_message_question_reply>")
        actor = self.host().bound(self.snapshot)
        observed = self.store._json(actor.evidence["path"])[0]
        self.assertEqual(observed["codex_goal"]["user_event_id"], "selected")
        self.assertEqual(observed["delivery_maintenance_choices"][0]["event_id"], "release-answer")
        self.end(self.origin)
        self.start_turn("goal")
        continued = self.host().bound(self.snapshot)
        observation = self.store._json(continued.evidence["path"])[0]
        self.assertEqual(observation["continuation"]["delivery_maintenance_choices"],
                         observed["delivery_maintenance_choices"])

    def test_a_delivery_edit_cannot_hide_other_same_turn_steering(self):
        self.edit_delivery()
        self.user(self.origin, "stop", "Pause this study.")
        with self.assertRaises(GoalError):
            self.host().bound(self.snapshot)

    def test_delivery_prompt_follows_task_and_plan_closeout(self):
        self.edit_delivery()
        host = self.host()
        actor = host.bound(self.snapshot)
        cycle = GoalCycle(self.store, host, verify=lambda name, *_: name == "stage_owner_closeout")
        checkpoint = {**self.snapshot.state["checkpoint"], "stage": "owner-closeout"}
        self.store.checkpoint("GOAL-local", self.snapshot.revision, self.snapshot.sha256,
                              actor=actor, checkpoint=checkpoint)
        with self.assertRaises(GoalError):
            cycle.advance("GOAL-local", evidence=[self.scope_ref])
        with patch.object(cycle, "_current_document", return_value={"status": "completed"}) as reopen:
            after = cycle.advance("GOAL-local", evidence=[self.scope_ref])
        self.assertEqual([call.args[1] for call in reopen.call_args_list], ["task", "plan"])
        self.assertTrue(all(call.kwargs == {"closed": True} for call in reopen.call_args_list))
        self.assertEqual(after.state["checkpoint"]["stage"], "evaluation")
        self.assertIn("project-commit-push", after.state["checkpoint"]["next_action"])
        self.assertIsNone(after.mandate["scope"]["destination"])

    def test_mismatched_editor_or_changed_brief_preserves_admission_boundary(self):
        baseline, live = self.record.read_bytes(), self.live
        for kwargs in ({"provenance": "hook"}, {"added": "Push immediately."}, {"alter_brief": True}):
            with self.subTest(kwargs=kwargs):
                self.record.write_bytes(baseline)
                self.live = live
                self.edit_delivery(**kwargs)
                with self.assertRaises(GoalError):
                    self.host().bound(self.snapshot)

    def test_edited_file_modified_after_user_event_rejected(self):
        selected = self.edit_delivery()
        future = datetime.now(timezone.utc).timestamp() + 3
        os.utime(selected, (future, future))
        with self.assertRaisesRegex(GoalError, "after the goal editor"):
            self.host().bound(self.snapshot)

    def test_two_automatic_turns_reuse_the_human_selection_and_generation(self):
        self.end(self.origin)
        first = self.start_turn("goal")
        self.host().bound(self.snapshot)
        self.end(first)
        last = self.start_turn("goal")
        host = self.host()
        actor = host.bound(self.snapshot)
        proof = self.store._json(actor.evidence["path"])[0]
        self.assertEqual(proof["turn"], last)
        self.assertEqual(proof["continuation"], {"activation_turn": self.origin, "user_event_id": "selected", "goal_turns": 2})
        self.assertEqual(proof["codex_goal"]["user_mandate"], self.scope_ref)
        self.assertEqual(proof["codex_goal"]["question"]["call_id"], "version")
        updated = self.store.checkpoint("GOAL-local", self.snapshot.revision, self.snapshot.sha256,
                                        actor=actor, checkpoint=self.snapshot.state["checkpoint"])
        self.assertEqual(updated.state["execution"], self.snapshot.state["execution"])
        self.assertEqual(updated.state["control"], self.snapshot.state["control"])
        with self.assertRaises(GoalError):
            host.invocation("start", "GOAL-local", self.snapshot.mandate["scope"])

    def test_interrupted_or_unfinished_origin_cannot_continue(self):
        original = self.record.read_bytes()
        for kind in ("turn_aborted", None):
            with self.subTest(kind=kind):
                self.record.write_bytes(original)
                if kind:
                    self.end(self.origin, kind)
                self.start_turn("goal")
                with self.assertRaises(GoalError):
                    self.host().bound(self.snapshot)

    def test_current_or_intervening_human_turn_prevents_autonomous_dispatch(self):
        self.end(self.origin)
        unrelated = self.start_turn("composer")
        self.user(unrelated, "unrelated", "An unrelated question.")
        with self.assertRaises(GoalError):
            self.host().bound(self.snapshot)
        self.end(unrelated)
        self.start_turn("goal")
        with self.assertRaises(GoalError):
            self.host().bound(self.snapshot)

    def test_pause_clear_or_replacement_cannot_be_hidden_by_a_later_update(self):
        self.end(self.origin)
        original = self.record.read_bytes()
        for value in (None, {**self.live, "status": "paused"}, {**self.live, "createdAt": 2},
                      {**self.live, "objective": "A different goal"}):
            with self.subTest(value=value):
                self.record.write_bytes(original)
                self.event("event_msg", type="thread_goal_updated" if value else "thread_goal_cleared",
                           threadId=self.thread, goal=value)
                self.event("event_msg", type="thread_goal_updated", threadId=self.thread, goal=self.live)
                self.start_turn("goal")
                with self.assertRaises(GoalError):
                    self.host().bound(self.snapshot)

    def test_changed_process_brief_or_mandate_does_not_reuse_start(self):
        self.end(self.origin)
        self.start_turn("goal")
        with patch("goal_native_host._app_ancestor", return_value={**self.process, "boot": str(uuid4())}):
            with self.assertRaises(GoalError):
                self.host().bound(self.snapshot)
        brief = self.attachment.read_bytes()
        self.attachment.write_bytes(brief + b"Another sentence.\n")
        with self.assertRaises(GoalError):
            self.host().bound(self.snapshot)
        self.attachment.write_bytes(brief)
        (self.root / "scope.json").write_bytes(b"{}")
        with self.assertRaises(GoalError):
            self.host().bound(self.snapshot)

    def test_current_roster_and_uninterrupted_user_authority_are_required(self):
        self.end(self.origin)
        turn = self.start_turn("goal", roster=False)
        with self.assertRaisesRegex(GoalError, "list_agents"):
            self.host().bound(self.snapshot)
        self.user(turn, "steering", "Pause this study")
        self.end(turn)
        self.start_turn("goal")
        with self.assertRaises(GoalError):
            self.host().bound(self.snapshot)

    def test_an_intervening_change_of_settings_requires_reconciliation(self):
        self.end(self.origin)
        earlier = self.start_turn("goal")
        self.event("turn_context", turn_id=earlier, model="another-model", effort="fixture-effort", cwd=str(self.root))
        self.end(earlier)
        self.start_turn("goal")
        with self.assertRaisesRegex(GoalError, "model or reasoning"):
            self.host().bound(self.snapshot)

    def test_previous_automatic_owner_must_stop_before_explicit_transfer(self):
        self.end(self.origin)
        self.start_turn("goal")
        with patch("goal_native_host._process_start", return_value=self.process["start"]):
            with self.assertRaisesRegex(GoalError, "automatic turn"):
                self.host().prior_stop(self.snapshot)

    def check_resume_and_continuation(self, message):
        self.end(self.origin)
        resumed_turn = self.start_turn("composer")
        self.user(resumed_turn, "resumed", message)
        host = self.host()
        reason = "Resume the approved study."
        request = control_request("GOAL-local", "resume", self.snapshot.revision, self.snapshot.sha256, reason)
        inv = host.invocation("resume", "GOAL-local", request)
        with patch("goal_native_host._process_start", return_value=self.process["start"]):
            stop = host.prior_stop(self.snapshot)
        resumed = self.store.resume("GOAL-local", self.snapshot.revision, self.snapshot.sha256, invocation=inv,
                                    actor=host.actor(2), reason=reason, ownership_evidence=[stop])
        self.assertEqual(host.bound(resumed).generation, 2)
        self.end(resumed_turn)
        self.start_turn("goal")
        continued = self.host().bound(resumed)
        proof = self.store._json(continued.evidence["path"])[0]
        self.assertEqual(continued.generation, 2)
        self.assertEqual(proof["codex_goal"]["activation_action"], "resume")
        self.assertEqual(proof["codex_goal"]["user_mandate"], self.scope_ref)
        self.assertEqual(proof["continuation"]["activation_turn"], resumed_turn)
        self.assertEqual(proof["continuation"]["user_event_id"], "resumed")

    def test_explicit_resume_continues_under_its_own_generation(self):
        self.check_resume_and_continuation("$pursue-goal resume GOAL-local")

    def test_short_resume_after_restart_reuses_the_selected_mandate(self):
        with patch("goal_native_host._app_ancestor", return_value={**self.process, "boot": str(uuid4())}):
            self.check_resume_and_continuation("Resume")

    def save_pause_checkpoint(self):
        self.user(self.origin, "paused", "$pursue-goal pause GOAL-local")
        reason = "Pause at the saved reading edition."
        request = control_request("GOAL-local", "pause", self.snapshot.revision, self.snapshot.sha256, reason)
        self.snapshot = self.store.control("GOAL-local", self.snapshot.revision, self.snapshot.sha256,
                                           action="pause", reason=reason,
                                           invocation=self.host().invocation("pause", "GOAL-local", request))
        path = self.root / "saved checkpoint.json"
        checkpoint = {"goal": "GOAL-local", "native_goal": {"status": "paused", "thread": self.thread},
                      "project_goal": {"status": "paused", "revision": self.snapshot.revision,
                                       "sha256": self.snapshot.sha256}}
        path.write_text(json.dumps(checkpoint))
        return path

    def test_linked_pause_checkpoint_resumes_and_continues(self):
        path = self.save_pause_checkpoint()
        self.check_resume_and_continuation(f"Resume from [Saved checkpoint](<{path}>)")
        resumed = self.store.show("GOAL-local")
        admission = self.store._json(resumed.state["execution"]["evidence"]["path"])[0]
        self.assertEqual(admission["codex_goal"]["resume_checkpoint"],
                         {"path": path.name, "sha256": sha256(path.read_bytes())})
        path.write_text(path.read_text() + "\n")
        with self.assertRaisesRegex(GoalError, "same user event and checkpoint bytes"):
            self.host().bound(resumed)

    def test_linked_pause_checkpoint_must_match_current_revision_and_chat(self):
        path = self.save_pause_checkpoint()
        checkpoint = json.loads(path.read_bytes())
        self.end(self.origin)
        turn = self.start_turn("composer")
        self.user(turn, "resumed", f"Resume from [Saved checkpoint]({path})")
        request = control_request("GOAL-local", "resume", self.snapshot.revision, self.snapshot.sha256, "Continue.")
        for key, field, value in (("project_goal", "revision", self.snapshot.revision - 1),
                                  ("project_goal", "sha256", "0" * 64), ("native_goal", "thread", str(uuid4()))):
            with self.subTest(field=field):
                path.write_text(json.dumps({**checkpoint, key: {**checkpoint[key], field: value}}))
                with self.assertRaises(GoalError):
                    self.host().invocation("resume", "GOAL-local", request)
        self.assertEqual(self.store.show("GOAL-local").state["status"], "paused")

    def test_short_resume_needs_a_matching_native_goal_and_explicit_user_event(self):
        self.end(self.origin)
        turn = self.start_turn("composer")
        request = control_request("GOAL-local", "resume", self.snapshot.revision, self.snapshot.sha256, "Continue.")
        with self.assertRaises(GoalError):
            self.host().invocation("resume", "GOAL-local", request)
        self.user(turn, "other", "Resume the other study")
        with self.assertRaises(GoalError):
            self.host().invocation("resume", "GOAL-local", request)
        next_turn = self.start_turn("composer")
        self.user(next_turn, "resumed", "Resume")
        with self.assertRaises(GoalError):
            CodexHost(self.store, self.reads).invocation("resume", "GOAL-local", request)
        for change in ({"status": "paused"}, {"createdAt": 2}, {"threadId": str(uuid4())}):
            with self.subTest(change=change):
                host = CodexHost(self.store, self.reads, codex_goal={**self.live, **change})
                with self.assertRaises(GoalError):
                    host.invocation("resume", "GOAL-local", request)
        self.attachment.write_bytes(self.attachment.read_bytes() + b"Changed research scope.\n")
        with self.assertRaises(GoalError):
            self.host().invocation("resume", "GOAL-local", request)

    def test_short_resume_checks_the_previously_approved_scope_bytes(self):
        self.end(self.origin)
        turn = self.start_turn("composer")
        self.user(turn, "resumed", "Resume")
        (self.root / self.scope_ref["path"]).write_text("{}")
        request = control_request("GOAL-local", "resume", self.snapshot.revision, self.snapshot.sha256, "Continue.")
        with self.assertRaises(GoalError):
            self.host().invocation("resume", "GOAL-local", request)


if __name__ == "__main__":
    unittest.main()
