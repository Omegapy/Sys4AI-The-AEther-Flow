"""Saved-goal selection and receipt binding in an isolated project."""

import json
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
import sys
import unittest
from unittest.mock import patch
from uuid import uuid4

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from goal_native_host import CodexHost, _command, _read_turn
from goal_state import GoalError, GoalStore, digest, sha256, utc_now


class SavedGoalTests(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        self.home = self.root / "profile"
        self.thread = str(uuid4())
        self.turn_id = str(uuid4())
        (self.root / "project.json").write_text('{"project_id":"fixture"}')
        self.store = GoalStore(self.root)
        self.scope = {"objective": "Measure a local model."}
        raw = json.dumps(self.scope).encode()
        self.path = "scope.json"
        (self.root / self.path).write_bytes(raw)
        self.pin = self.path + "@" + sha256(raw)
        self.command = "$pursue-goal start GOAL-local --mandate " + self.pin
        self.file = self.home / "attachments" / str(uuid4()) / "goal-objective.md"
        self.file.parent.mkdir(parents=True)
        self.file.write_text("$pursue-goal start GOAL-local\nStudy the stated model.\n")
        self.pointer = f"Read the Codex goal objective file at {self.file} before continuing."
        self.host = object.__new__(CodexHost)
        self.host.store = self.store
        self.host.thread = self.thread
        self.turn = SimpleNamespace(thread_goal=None, context={"cwd": str(self.root)}, user=None, questions={})
        self.host.current_turn = lambda: self.turn
        home = patch("goal_native_host._codex_home", return_value=self.home)
        home.start()
        self.addCleanup(home.stop)
        self.select(self.pointer)

    def select(self, objective):
        self.host.codex_goal = {"threadId": self.thread, "status": "active", "createdAt": 1, "objective": objective}
        self.turn.thread_goal = dict(self.host.codex_goal)

    def user(self, body):
        self.turn.user = {"timestamp": utc_now(), "payload": {"item": {
            "type": "UserMessage", "id": "selection-1", "content": [{"type": "text", "text": body}],
        }}}

    def start(self):
        return self.host.invocation("start", "GOAL-local", self.scope)

    def test_inline_native_start_and_markdown_break(self):
        self.select(self.command)
        self.user("/goal " + self.command)
        self.assertEqual(self.start().event_id, "selection-1")
        self.user("Start GOAL-local.")
        self.assertEqual(self.start().request_sha256, digest(self.scope))
        self.assertEqual(_command("$pursue-goal start GOAL-local\\\nStudy the model.", self.store, str(self.root)),
                         ("start", "GOAL-local", None))

    def test_attachment_and_live_selection_are_distinct(self):
        self.file.write_text(self.command)
        self.user("Start GOAL-local.")
        self.assertIsNone(self.host.saved_goal()["native_mandate"])
        with self.assertRaisesRegex(GoalError, "native revision has no exact mandate pin"):
            self.start()
        self.select(self.pointer + "\n" + self.command)
        self.assertEqual(self.start().goal_id, "GOAL-local")
        self.turn.thread_goal["status"] = "paused"
        with self.assertRaisesRegex(GoalError, "active selection"):
            self.start()
        self.assertFalse((self.root / "GOALS").exists())

    def test_short_skill_start_reuses_native_scope(self):
        short = "$pursue-goal start GOAL-local"
        for objective in (self.command, self.pointer + "\n" + self.command):
            with self.subTest(objective=objective):
                self.select(objective)
                self.user(short)
                self.assertEqual(self.start().request_sha256, digest(self.scope))
                self.assertIsNone(self.host._start_selection.get("user_mandate"))
                with self.assertRaisesRegex(GoalError, "exact mandate bytes"):
                    self.host.invocation("start", "GOAL-local", {"objective": "A different study."})
        self.select(short + "\nMeasure a local model.")
        for request in (short, "Start GOAL-local."):
            self.user(request)
            self.assertEqual(self.start().event_id, "selection-1")

    def test_short_skill_start_requires_matching_authorized_source(self):
        short = "$pursue-goal start GOAL-local"
        self.file.write_text(self.command)
        self.user(short)
        with self.assertRaises(GoalError):
            self.start()
        self.select(self.command)
        for request in ("$pursue-goal start GOAL-elsewhere", short + " --project-root /elsewhere",
                        short + " --mandate " + self.path + "@" + "0" * 64, "$pursue-goal amend GOAL-local"):
            self.user(request)
            with self.assertRaises(GoalError):
                self.start()
        self.user(short)
        self.host.codex_goal = None
        with self.assertRaises(GoalError):
            self.start()
        self.assertFalse((self.root / "GOALS").exists())

    def test_user_choice_binds_question_version_and_original_event(self):
        path, checksum = self.pin.rsplit("@", 1)
        answer = self.host.start_option({"path": path, "sha256": checksum})
        self.assertEqual(answer, "Start GOAL-local using " + self.pin)
        question = {"title": "Select the local study scope.", "options": [answer, "Leave pending"]}
        call = {"arguments": json.dumps({"questions": [question]})}
        output = {"timestamp": utc_now(), "payload": {"output": '{"accepted":true}'}}
        self.turn.questions["q1"] = (call, output)
        with self.assertRaisesRegex(GoalError, "explicit user request"):
            self.start()
        selection = [{"questionItemId": json.dumps(["request_user_input_async", "q1", 0]),
                      "question": question["title"], "answer": answer}]
        self.user("<send_user_message_question_reply>\n" + json.dumps(selection)
                  + "\n</send_user_message_question_reply>")
        inv = self.start()
        self.assertEqual(inv.message_sha256, digest(self.turn.user["payload"]["item"]["content"]))
        self.assertEqual(self.host._start_selection["question"]["call_id"], "q1")
        with self.assertRaisesRegex(GoalError, "exact mandate bytes"):
            self.host.invocation("start", "GOAL-local", {"objective": "Changed"})
        self.turn.questions.clear()
        with self.assertRaisesRegex(GoalError, "no matching question"):
            self.start()
        self.assertFalse((self.root / "GOALS").exists())

    def test_selection_requires_matching_thread_project_and_brief(self):
        self.host.codex_goal["threadId"] = str(uuid4())
        with self.assertRaisesRegex(GoalError, "active selection"):
            self.host.saved_goal()
        self.select(self.pointer)
        self.file.write_text("[$pursue-goal](/elsewhere/pursue-goal/SKILL.md) start GOAL-local\nBrief.")
        with self.assertRaisesRegex(GoalError, "another checkout"):
            self.host.saved_goal()

    def test_notification_survives_turn_boundary_and_clear(self):
        record = self.root / "events.jsonl"
        def put(kind, **fields):
            with record.open("a") as stream:
                stream.write(json.dumps({"type": kind, "timestamp": utc_now(), "payload": fields}) + "\n")
        put("event_msg", type="thread_goal_updated", threadId=self.thread, goal=self.host.codex_goal)
        put("event_msg", type="task_started", turn_id=self.turn_id)
        put("event_msg", type="thread_goal_cleared", threadId=str(uuid4()))
        self.assertEqual(_read_turn(record, self.thread).thread_goal, self.host.codex_goal)
        put("event_msg", type="thread_goal_cleared", threadId=self.thread)
        self.assertIsNone(_read_turn(record, self.thread).thread_goal)


if __name__ == "__main__":
    unittest.main()
