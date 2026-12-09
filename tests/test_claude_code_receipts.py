"""tools/claude_code_receipts.py copies host ListAgents observations the owners accept."""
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


if __name__ == "__main__":
    unittest.main()
