"""Claude Code receipts: host ListAgents observations the owners accept, and reviewer completions.

Records here are synthetic fixtures shaped like observed harness transcript lines; they claim no actual run.
"""
from __future__ import annotations

from datetime import datetime
import hashlib
import importlib.util
import json
from pathlib import Path
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, ROOT / path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


receipts = load("claude_code_receipts", "tools/claude_code_receipts.py")
sys.path.insert(0, str(ROOT / ".agents/skills/project-commit/scripts"))
import project_commit_receipts as review_receipts  # noqa: E402
from project_commit_git import Hold  # noqa: E402
SESSION = "11111111-2222-4333-8444-555555555555"


def call(uuid, tool_id, time, sidechain=False):
    return {"type": "assistant", "uuid": uuid, "sessionId": SESSION, "timestamp": time, "isSidechain": sidechain,
            "message": {"role": "assistant", "content": [{"type": "tool_use", "id": tool_id, "name": "ListAgents", "input": {}}]}}


def result(uuid, parent, tool_id, time, sidechain=False):
    return {"type": "user", "uuid": uuid, "sessionId": SESSION, "timestamp": time, "isSidechain": sidechain,
            "sourceToolAssistantUUID": parent,
            "message": {"role": "user", "content": [{"type": "tool_result", "tool_use_id": tool_id, "content": "This session is ..."}]}}


class ClaudeCodeReceiptToolTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.path = Path(self.temp.name) / "session.jsonl"
        u = [f"{i:08x}-0000-4000-8000-000000000000" for i in range(1, 7)]
        records = [
            call(u[0], "toolu_host", "2026-12-09T01:00:00.000Z"),
            result(u[1], u[0], "toolu_host", "2026-12-09T01:00:00.300Z"),
            call(u[2], "toolu_side", "2026-12-09T01:00:01.000Z", sidechain=True),
            result(u[3], u[2], "toolu_side", "2026-12-09T01:00:01.300Z", sidechain=True),
            call(u[4], "toolu_open", "2026-12-09T01:00:02.000Z"),
        ]
        self.lines = [json.dumps(r).encode() for r in records]
        self.path.write_bytes(b"\n".join(self.lines) + b"\n")

    def test_latest_host_call_with_result_is_copied_with_line_hashes(self):
        copied = receipts.observation(self.path)
        receipt = copied["native_receipt"]
        self.assertEqual(receipt["tool_use"]["id"], "toolu_host")
        self.assertEqual(copied["observed_at"], "2026-12-09T01:00:00.300Z")
        self.assertEqual(receipt["records_sha256"], [hashlib.sha256(line).hexdigest() for line in self.lines[:2]])
        self.assertIs(receipt["tool_use"]["isSidechain"], False)

    def test_subagent_or_unanswered_calls_are_never_used(self):
        for tool_id in ("toolu_side", "toolu_open", "toolu_missing"):
            with self.subTest(tool_id=tool_id), self.assertRaises(SystemExit):
                receipts.observation(self.path, tool_id)

    def test_both_owners_accept_the_copied_receipt(self):
        copied = receipts.observation(self.path)
        grant = {"actor_id": "/root", "actor_kind": "director", **copied}
        observed = datetime.fromisoformat(copied["observed_at"].replace("Z", "+00:00"))
        sys.path.insert(0, str(ROOT / ".agents/skills/ontology/scripts"))
        sys.path.insert(0, str(ROOT / ".agents/skills/memory/scripts"))
        try:
            import ontology_authority
            import memory_publish
            ontology_authority.validate_claude_code_observation(grant, observed)
            memory_publish._claude_code_receipt(grant, observed)
        finally:
            sys.path.remove(str(ROOT / ".agents/skills/ontology/scripts"))
            sys.path.remove(str(ROOT / ".agents/skills/memory/scripts"))


AGENT = "afixture0001"


def stamp(seconds):
    return f"2026-12-09T02:00:{seconds:02d}.000Z"


def launch():
    use = {"type": "assistant", "uuid": "u-launch", "sessionId": SESSION, "timestamp": stamp(1), "isSidechain": False,
           "message": {"content": [{"type": "tool_use", "id": "toolu_launch", "name": "Agent",
                                    "input": {"description": "knowledge_t1 review", "prompt": "Fixture."}}]}}
    done = {"type": "user", "uuid": "u-launched", "sessionId": SESSION, "sourceToolAssistantUUID": "u-launch",
            "timestamp": stamp(2), "isSidechain": False,
            "message": {"content": [{"type": "tool_result", "tool_use_id": "toolu_launch", "content": "Launched."}]},
            "toolUseResult": {"status": "async_launched", "agentId": AGENT, "description": "knowledge_t1 review"}}
    return {"runtime": "claude-code", "tool": "claude-code.agent-launch", "tool_use": use, "tool_result": done}


def resume(at=10, *, to=AGENT, resumed=AGENT, name="SendMessage", success=True, sidechain=False):
    use = {"type": "assistant", "uuid": "u-resume", "sessionId": SESSION, "timestamp": stamp(at), "isSidechain": sidechain,
           "message": {"content": [{"type": "tool_use", "id": "toolu_resume", "name": name,
                                    "input": {"to": to, "message": "Revise the decision."}}]}}
    done = {"type": "user", "uuid": "u-resumed", "sessionId": SESSION, "sourceToolAssistantUUID": "u-resume",
            "timestamp": stamp(at + 1), "isSidechain": sidechain,
            "message": {"content": [{"type": "tool_result", "tool_use_id": "toolu_resume", "content": "Resuming."}]},
            "toolUseResult": {"success": success, "resumedAgentId": resumed}}
    return {"tool_use": use, "tool_result": done}


def completion(use_id, at, extra=None):
    note = {"type": "queue-operation", "operation": "enqueue", "sessionId": SESSION, "timestamp": stamp(at + 1),
            "content": f"<task-notification>\n<task-id>{AGENT}</task-id>\n<tool-use-id>{use_id}</tool-use-id>\n"
                       "<status>completed</status>\n</task-notification>"}
    back = {"type": "queue-operation", "operation": "enqueue", "sessionId": SESSION, "timestamp": stamp(at),
            "content": f'<agent-message from="{AGENT}">\n  decision_sha256: fixture\n</agent-message>'}
    return {"runtime": "claude-code", "tool": "claude-code.agent-completion", "notification": note, "handback": back,
            **(extra or {})}


class ResumedCompletionTests(unittest.TestCase):
    actor = "/root/claude_code/knowledge_t1"

    def observe(self, value):
        return review_receipts.completion_observation(value, launch(), self.actor)

    def refused(self, value):
        with self.assertRaises(Hold) as caught:
            self.observe(value)
        return caught.exception.result["code"]

    def test_the_first_completion_binds_the_launch(self):
        observed = self.observe(completion("toolu_launch", 5))
        self.assertEqual((observed["agent_id"], observed["agent_name"]), (AGENT, self.actor))

    def test_a_resumed_completion_binds_through_its_exact_resume(self):
        observed = self.observe(completion("toolu_resume", 20, {"resume": resume()}))
        self.assertIn("decision_sha256", observed["agent_status"]["completed"])

    def test_a_resumed_completion_needs_its_resume_records(self):
        self.assertEqual(self.refused(completion("toolu_resume", 20)), "review_running")
        self.assertEqual(self.refused(completion("toolu_launch", 20, {"resume": resume()})), "review_running")

    def test_the_resume_must_reach_the_launched_agent(self):
        for changed in ({"to": "aother0002"}, {"resumed": "aother0002"}, {"success": False}, {"sidechain": True}):
            with self.subTest(changed=changed):
                value = completion("toolu_resume", 20, {"resume": resume(**changed)})
                self.assertEqual(self.refused(value), "review_running")

    def test_the_resume_falls_between_the_launch_and_the_completion(self):
        self.assertEqual(self.refused(completion("toolu_resume", 20, {"resume": resume(at=1)})), "review_running")
        self.assertEqual(self.refused(completion("toolu_resume", 10, {"resume": resume(at=12)})), "review_running")

    def test_only_a_sendmessage_record_can_resume(self):
        self.assertEqual(self.refused(completion("toolu_resume", 20, {"resume": resume(name="Agent")})),
                         "receipt_runtime")
        malformed = completion("toolu_resume", 20, {"resume": {**resume(), "extra": {}}})
        self.assertEqual(self.refused(malformed), "receipt_runtime")
        self.assertEqual(self.refused(completion("toolu_launch", 5, {"other": {}})), "receipt_runtime")


if __name__ == "__main__":
    unittest.main()
