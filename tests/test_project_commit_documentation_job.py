"""Documentation stage job: reservation, native launch, delivery and catch-up through the CLI.

Receipts here are synthetic fixtures shaped like observed launch records; they claim no
actual launch.
"""
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

PROJECT = Path(__file__).resolve().parents[1]
ENTRY = PROJECT / "tools/project_commit.py"
SKILL = PROJECT / ".agents/skills/project-commit/scripts"
sys.path.insert(0, str(SKILL))
from project_commit_flow import CONTEXT_FILES, ROLE_FILES as KNOWLEDGE_ROLE_FILES  # noqa: E402
from project_commit_documentation_job import CONTEXT_FILES as JOB_CONTEXT, ROLE_FILES  # noqa: E402

STAGE = {"schema_version": 2, "module_id": "project-curator", "module_version": "2.0.0",
         "project": {"id": "fixture", "repository_id": None, "coordination_root": None}, "trigger": "project-commit",
         "documentation_stage": {"enabled": True, "role": "documentation-curator",
                                 "twin_scope": "human-html.json", "density_budgets": "agent-markdown-budgets.json"}}


def sha(data):
    return hashlib.sha256(data if isinstance(data, bytes) else data.encode()).hexdigest()


class JobTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(prefix="documentation-job-")
        self.addCleanup(temp.cleanup)
        self.folder = Path(temp.name).resolve()
        self.root = self.folder / "author"
        self.root.mkdir()
        self.git("init", "--initial-branch=main")
        self.git("config", "user.name", "Job Test")
        self.git("config", "user.email", "fixture@example.invalid")
        self.git("config", "core.hooksPath", str(self.root / ".git/hooks"))
        files = {path: "# Fixture input\n" for path in (*CONTEXT_FILES, *JOB_CONTEXT)}
        files.update({"project.json": json.dumps({"project_id": "fixture"}), "curator.yaml": json.dumps(STAGE),
                      "human-html.json": json.dumps({"schema_version": 1, "sources": ["AGENTS.md"]}),
                      "agent-markdown-budgets.json": json.dumps({"schema_version": 1, "files": {"AGENTS.md": {}}}),
                      "document-ownership.json": json.dumps({"schema_version": 1, "entries": []}),
                      "AGENTS.md": "# Agents\n\nRun the check.\n", "Research/note.md": "# Note\n"})
        for path, text in files.items():
            self.write(path, text)
        (self.root / "tools").mkdir(exist_ok=True)
        shutil.copy2(PROJECT / "tools/human_html.py", self.root / "tools/human_html.py")
        self.git("add", "--all")
        self.git("commit", "-m", "approved baseline")
        self.base = self.oid()
        self.call("begin", "--mode", "local", "--baseline", self.base, status="ready")

    def git(self, *args):
        result = subprocess.run(["git", "-C", str(self.root), *args], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        return result.stdout.strip()

    def oid(self, ref="HEAD"):
        return self.git("rev-parse", ref)

    def write(self, path, text):
        target = self.root / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text)

    def direct_commit(self, files, message="source change"):
        for path, text in files.items():
            self.write(path, text)
        self.git("add", "--all")
        self.git("commit", "-m", message)
        return self.oid()

    def json_file(self, name, value):
        path = self.folder / name
        path.write_text(json.dumps(value, sort_keys=True, indent=2) + "\n")
        return str(path)

    def call(self, *args, status=None):
        result = subprocess.run([sys.executable, "-B", str(ENTRY), "--project-root", str(self.root), *args],
                                capture_output=True, text=True)
        value = json.loads(result.stdout)
        if status:
            self.assertEqual(value.get("status"), status, value)
        return value

    def checkpoint_dirs(self):
        state = Path(self.git("rev-parse", "--path-format=absolute", "--git-common-dir")) / "sys4ai-project-commit"
        return sorted(p.name for p in state.glob("documentation-*")) if state.is_dir() else []

    # Synthetic Claude Code launch and completion records (fixtures, not receipts of a real run).
    def claude_launch(self, description, *, extra=None, agent="adoc0001", use_id="toolu_doc", name="launch.json"):
        use = {"type": "assistant", "uuid": "u-launch", "sessionId": "fixture-session",
               "timestamp": "2026-12-08T00:00:01.000Z",
               "message": {"content": [{"type": "tool_use", "id": use_id, "name": "Agent",
                                        "input": {"description": description, "subagent_type": "general-purpose",
                                                  "prompt": "Fixture.", **(extra or {})}}]}}
        result = {"type": "user", "uuid": "u-result", "sessionId": "fixture-session",
                  "sourceToolAssistantUUID": "u-launch", "timestamp": "2026-12-08T00:00:02.000Z",
                  "message": {"content": [{"type": "tool_result", "tool_use_id": use_id, "content": []}]},
                  "toolUseResult": {"isAsync": True, "status": "async_launched", "agentId": agent,
                                    "description": description}}
        return self.json_file(name, {"runtime": "claude-code", "tool": "claude-code.agent-launch",
                                     "tool_use": use, "tool_result": result})

    def claude_completion(self, final, *, agent="adoc0001", use_id="toolu_doc", name="completed.json"):
        note = {"type": "queue-operation", "operation": "enqueue", "sessionId": "fixture-session",
                "timestamp": "2026-12-08T00:00:09.000Z",
                "content": f"<task-notification>\n<task-id>{agent}</task-id>\n<tool-use-id>{use_id}</tool-use-id>\n"
                           "<status>completed</status>\n</task-notification>"}
        back = {"type": "queue-operation", "operation": "enqueue", "sessionId": "fixture-session",
                "timestamp": "2026-12-08T00:00:08.000Z", "content": f'<agent-message from="{agent}">\n  {final}\n</agent-message>'}
        return self.json_file(name, {"runtime": "claude-code", "tool": "claude-code.agent-completion",
                                     "notification": note, "handback": back})

    def reserve_work(self):
        source = self.direct_commit({"AGENTS.md": "# Agents\n\nRun the check. Stop.\n"})
        reserved = self.call("next-documentation", status="documentation_reserved")
        self.assertEqual(reserved["source"], source)
        return reserved

    def start(self, reserved):
        actor = "/root/claude_code/documentation_" + reserved["token"]
        reads = self.json_file("reads.json", {"actor": actor, "role_files": reserved["role_files"]})
        self.call("documentation-start", reserved["source"], "--token", reserved["token"], "--receipt",
                  self.claude_launch(reserved["description"] + " job"), "--role-reads", reads,
                  status="documentation_running")
        return actor

    def deliver(self, reserved, actor, *, cite=True, twins=None, proposals=None, translation=None, patch=None,
                kind="agent-markdown"):
        staging = Path(reserved["staging"])
        (staging / "AGENTS.translation.md").write_text(translation or "Agents: run the check, then stop.\n")
        (staging / "rewrite.diff").write_text(patch or "--- a/AGENTS.md\n+++ b/AGENTS.md\n")
        value = {"source": reserved["source"], "packet_sha256": reserved["packet_sha256"], "actor": actor,
                 "twins": twins if twins is not None else [{"source": "AGENTS.md", "translation": "AGENTS.translation.md",
                                                            "sha256": sha((staging / "AGENTS.translation.md").read_bytes())}],
                 "proposals": proposals if proposals is not None else [
                     {"id": "agents-compact", "kind": kind, "paths": ["AGENTS.md"],
                      "summary": "Shorter AGENTS.md.", "file": "rewrite.diff",
                      "sha256": sha((staging / "rewrite.diff").read_bytes())}]}
        result = self.json_file("result.json", value)
        final = f"Result {sha(Path(result).read_bytes())}" if cite else "Done."
        value = self.call("record-documentation", reserved["source"], "--token", reserved["token"],
                          "--receipt", self.claude_completion(final), "--result", result)
        if value.get("status") == "documentation_recorded":
            # The output shows the hash the job cites: the delivered file's own bytes.
            self.assertEqual(value["result_file_sha256"], sha(Path(result).read_bytes()))
        return value


class Lifecycle(JobTests):
    def test_empty_packet_launches_nothing(self):
        source = self.direct_commit({"Research/note.md": "# Note\n\nMore.\n"})
        value = self.call("next-documentation", status="documentation_not_needed")
        self.assertEqual((value["class"], value["model_calls"], value["source"]), ("empty", 0, source))
        self.assertEqual(self.checkpoint_dirs(), [])
        self.assertEqual(self.call("next-documentation")["status"], "no_documentation_needed")

    def test_job_exports_only_named_files_and_runs_in_background(self):
        worktrees = [l for l in self.git("worktree", "list", "--porcelain").splitlines() if l.startswith("worktree ")]
        reserved = self.reserve_work()
        export = Path(reserved["export"])
        exported = sorted(p.relative_to(export).as_posix() for p in export.rglob("*") if p.is_file())
        self.assertEqual(exported, sorted({"AGENTS.md", *JOB_CONTEXT}))
        self.assertEqual(list(Path(reserved["staging"]).iterdir()), [])
        twin_packet = Path(reserved["export"]).parent / "twin-packets/HUMAN/AGENTS.html.json"
        self.assertEqual(json.loads(twin_packet.read_text())["source"], "AGENTS.md")
        self.assertEqual([l for l in self.git("worktree", "list", "--porcelain").splitlines()
                          if l.startswith("worktree ")], worktrees)
        actor = self.start(reserved)
        # Research continues: a source commit goes through the workflow while the job runs.
        self.write("Research/note.md", "# Note\n\nWhile the job runs.\n")
        entry = {"path": "Research/note.md", "from": "worktree", "sha256": sha((self.root / "Research/note.md").read_bytes())}
        selection = self.json_file("selection.json", {"branch": "refs/heads/main", "head": self.oid(), "entries": [entry]})
        began = self.call("begin", "--mode", "local", "--baseline", self.base, "--selection", selection,
                          "--message", "Research while documenting", status="ready")
        self.assertIsNotNone(began["source_commit"])
        self.assertEqual(began["documentation"]["job"]["state"], "running")
        self.assertEqual(self.call("next-documentation")["status"], "documentation_running")
        recorded = self.deliver(reserved, actor)
        self.assertEqual(recorded["status"], "documentation_recorded", recorded)
        self.assertEqual(recorded["proposals"], [reserved["token"] + ":agents-compact"])
        status = self.call("status")["documentation"]
        self.assertEqual((status["job"], status["processed"]), (None, reserved["source"]))
        self.assertEqual(status["followups_pending"], [reserved["source"]])
        self.assertEqual([p["kind"] for p in status["open_proposals"]], ["agent-markdown"])
        # The next job starts after the recorded source; the research commit alone needs nothing.
        self.assertEqual(self.call("next-documentation")["status"], "documentation_not_needed")

    def test_unlaunched_reservation_moves_to_the_newest_commit(self):
        first = self.reserve_work()
        self.direct_commit({"AGENTS.md": "# Agents\n\nSecond.\n"})
        newest = self.direct_commit({"AGENTS.md": "# Agents\n\nThird.\n"})
        second = self.call("next-documentation", status="documentation_reserved")
        self.assertEqual((second["source"], second["base"]), (newest, None))
        self.assertNotEqual(second["token"], first["token"])
        self.assertEqual(self.checkpoint_dirs(), ["documentation-" + second["token"]])
        self.assertEqual(len(json.loads(Path(second["packet_file"]).read_text())["commits"]), 1)

    def test_one_job_covers_the_pending_range_from_the_last_processed_source(self):
        reserved = self.reserve_work()
        self.deliver(reserved, self.start(reserved))
        middle = self.direct_commit({"AGENTS.md": "# Agents\n\nMiddle.\n"})
        newest = self.direct_commit({"Research/note.md": "# Newest\n"})
        job = self.call("next-documentation", status="documentation_reserved")
        packet = json.loads(Path(job["packet_file"]).read_text())
        self.assertEqual((job["source"], job["base"], packet["commits"]), (newest, reserved["source"], [middle, newest]))

    def test_running_job_survives_the_invocation_and_is_collected_later(self):
        reserved = self.reserve_work()
        actor = self.start(reserved)
        later = self.call("begin", "--mode", "local", "--baseline", self.base, status="ready")
        self.assertEqual(later["documentation"]["job"]["token"], reserved["token"])
        self.assertEqual(self.deliver(reserved, actor)["status"], "documentation_recorded")

    def test_job_whose_agent_is_gone_is_dropped_and_reserved_again(self):
        reserved = self.reserve_work()
        actor = self.start(reserved)
        wrong = self.call("documentation-abandon", reserved["source"], "--token", "0" * 32)
        self.assertEqual(wrong["code"], "documentation_lease")
        dropped = self.call("documentation-abandon", reserved["source"], "--token", reserved["token"],
                            status="documentation_abandoned")
        self.assertEqual((dropped["previous_state"], dropped["actor"]), ("running", actor))
        self.assertIsNone(self.call("status")["documentation"]["job"])
        self.assertEqual(self.checkpoint_dirs(), [])
        again = self.call("next-documentation", status="documentation_reserved")
        self.assertEqual((again["source"], again["base"], again["packet_sha256"]),
                         (reserved["source"], reserved["base"], reserved["packet_sha256"]))
        self.assertNotEqual(again["token"], reserved["token"])
        # A late result under the dropped token is refused before any file is read.
        late = self.call("record-documentation", reserved["source"], "--token", reserved["token"], "--receipt",
                         self.claude_completion("Result " + "0" * 64), "--result", str(self.folder / "absent.json"))
        self.assertEqual(late["code"], "documentation_lease")

    def test_push_delivers_without_waiting_for_a_running_job(self):
        remote = self.folder / "origin.git"
        remote.mkdir()
        subprocess.run(["git", "-C", str(remote), "init", "--bare", "--initial-branch=main"], check=True,
                       capture_output=True)
        self.git("remote", "add", "origin", str(remote))
        self.git("push", "origin", f"{self.base}:refs/heads/main")
        reserved = self.reserve_work()
        actor = self.start(reserved)
        self.call("begin", "--mode", "push", "--baseline", self.base, "--remote", "origin", "--ref",
                  "refs/heads/main", status="ready")
        # The knowledge review is the only gate on the outgoing source.
        review = self.call("next-review", status="review_reserved")
        packet, token = review["packet"], review["token"]
        self.assertEqual(packet["source"], reserved["source"])
        reviewer = "/root/fixture/knowledge_" + token
        launch = self.json_file("knowledge-launch.json", {"tool": "collaboration.spawn_agent",
                                                          "result": {"task_name": reviewer}})
        reads = self.json_file("knowledge-reads.json", {"actor": reviewer, "role_files": {
            path: packet["context_files"][path] for path in KNOWLEDGE_ROLE_FILES}})
        self.call("reviewer-start", packet["source"], "--token", token, "--receipt", launch, "--role-reads", reads,
                  status="review_running")
        subjects = [{"id": "editorial", "scope": "Fixture wording only", "paths": packet["paths"], "evidence": [],
                     "memory": {"decision": "none", "reason": "No durable finding."},
                     "ontology": {"decision": "none", "reason": "Meaning stayed the same."},
                     "wiki": {"decision": "none", "reason": "No generator input changed."}}]
        decision = self.json_file("decision.json", {"source": packet["source"], "actor": reviewer,
                                                    "packet_sha256": review["packet_sha256"], "subjects": subjects})
        done = self.json_file("knowledge-done.json", {"tool": "collaboration.list_agents", "result": {"agents": [
            {"agent_name": reviewer, "agent_status": {"completed": "Output " + sha(Path(decision).read_bytes())}}]}})
        self.call("record-review", packet["source"], "--token", token, "--receipt", done, "--decision", decision,
                  status="review_recorded")
        self.call("advance", packet["source"], status="complete")
        pushed = self.call("push", status="delivered")
        self.assertEqual(pushed["observed_commit"], reserved["source"])
        self.assertEqual(self.git("--git-dir", str(remote), "rev-parse", "refs/heads/main"), reserved["source"])
        self.assertEqual(self.call("status")["documentation"]["job"]["state"], "running")
        self.assertEqual(self.deliver(reserved, actor)["status"], "documentation_recorded")

    def test_codex_receipts_are_accepted(self):
        reserved = self.reserve_work()
        actor = "/root/fixture/documentation_" + reserved["token"]
        launch = self.json_file("codex-launch.json", {"tool": "collaboration.spawn_agent", "result": {"task_name": actor}})
        reads = self.json_file("reads.json", {"actor": actor, "role_files": reserved["role_files"]})
        self.call("documentation-start", reserved["source"], "--token", reserved["token"], "--receipt", launch,
                  "--role-reads", reads, status="documentation_running")
        staging = Path(reserved["staging"])
        result = self.json_file("result.json", {"source": reserved["source"], "packet_sha256": reserved["packet_sha256"],
                                                "actor": actor, "twins": [], "proposals": []})
        done = self.json_file("codex-done.json", {"tool": "collaboration.list_agents", "result": {"agents": [
            {"agent_name": actor, "agent_status": {"completed": "Result " + sha(Path(result).read_bytes())}}]}})
        self.call("record-documentation", reserved["source"], "--token", reserved["token"], "--receipt", done,
                  "--result", result, status="documentation_recorded")
        self.assertTrue(staging.is_dir())


class Refusals(JobTests):
    def test_launch_must_use_the_reserved_name_and_inherit_settings(self):
        reserved = self.reserve_work()
        actor = "/root/claude_code/documentation_" + reserved["token"]
        reads = self.json_file("reads.json", {"actor": actor, "role_files": reserved["role_files"]})
        wrong = self.call("documentation-start", reserved["source"], "--token", reserved["token"], "--receipt",
                          self.claude_launch("knowledge_" + reserved["token"]), "--role-reads", reads)
        self.assertEqual(wrong["code"], "native_receipt")
        override = self.call("documentation-start", reserved["source"], "--token", reserved["token"], "--receipt",
                             self.claude_launch(reserved["description"], extra={"model": "other"}), "--role-reads", reads)
        self.assertEqual(override["code"], "native_settings")
        bad_reads = self.json_file("bad.json", {"actor": actor, "role_files": {p: "0" * 64 for p in ROLE_FILES}})
        self.assertEqual(self.call("documentation-start", reserved["source"], "--token", reserved["token"], "--receipt",
                                   self.claude_launch(reserved["description"]), "--role-reads", bad_reads)["code"],
                         "role_reads")

    def test_delivery_must_be_cited_staged_and_in_scope(self):
        reserved = self.reserve_work()
        actor = self.start(reserved)
        self.assertEqual(self.deliver(reserved, actor, cite=False)["code"], "documentation_delivery_unbound")
        outside = [{"source": "AGENTS.md", "translation": "../packet.json", "sha256": "0" * 64}]
        self.assertEqual(self.deliver(reserved, actor, twins=outside)["code"], "documentation_result")
        foreign = [{"source": "SOUL.md", "translation": "AGENTS.translation.md",
                    "sha256": sha(b"Agents: run the check, then stop.\n")}]
        self.assertEqual(self.deliver(reserved, actor, twins=foreign)["code"], "documentation_result")
        self.assertEqual(self.call("status")["documentation"]["job"]["state"], "running")

    def test_token_must_select_the_current_job(self):
        reserved = self.reserve_work()
        reads = self.json_file("reads.json", {"actor": "x", "role_files": {}})
        held = self.call("documentation-start", reserved["source"], "--token", "0" * 32, "--receipt",
                         self.claude_launch("documentation_" + "0" * 32), "--role-reads", reads)
        self.assertEqual(held["code"], "documentation_lease")


if __name__ == "__main__":
    unittest.main()
