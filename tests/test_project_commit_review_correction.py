"""Ordinary source review corrections and their independently checked memory evidence."""
from copy import deepcopy
import json
from pathlib import Path
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import Mock, patch

import test_project_commit as fixture
from project_commit_flow import ROLE_FILES
from project_commit_git import Hold, digest, encode
import project_commit_owners as owners
import project_commit_review_correction as correction


def decision_id(value):
    return digest(encode(value))


def subject(name, path, revision, evidence):
    memory = {"decision": "reuse", "reason": "The earlier note supports this example.",
              "id": name, "note": "MEMORY/" + name + ".md", "sha256": digest(name.encode())}
    return {"id": name, "scope": "One example", "paths": [path], "memory": memory,
            "ontology": {"decision": "none", "reason": "The source supplies no graph change."},
            "wiki": {"decision": "none", "reason": "The graph stays current."},
            "evidence": [{"path": path, "revision": revision, "sha256": evidence, "locator": "line:1"}]}


def memory_result(memory, *, historical):
    diagnostics = [{"code": "role_changed", "severity": "warning"}] if historical else []
    return {"path": memory["note"], "sha256": memory["sha256"], "diagnostics": diagnostics,
            "metadata": {"id": memory["id"], "state": "active", "lifecycle": {}},
            "evidence": {"durable": True, "historical_support": "supported", "diagnostics": diagnostics,
                         "current_applicability": "unverified" if historical else "current",
                         "verified_current": not historical}}


def withdraw(original):
    value = deepcopy(original)
    value["subjects"][0]["memory"] = {"decision": "none", "reason":
        "The rôle that vouched for the original result has changed. The release already records this comparison."}
    return value


class ReviewCorrectionTests(unittest.TestCase):
    def test_public_command_seal_native_binding_archive_and_retry(self):
        case = fixture.CommitTests()
        case.setUp()
        self.addCleanup(case.doCleanups)
        for path in ("first.md", "second.md"):
            case.write(path, "One reviewed example.\n")
        fixture.git(case.root, "add", "--", "first.md", "second.md")
        fixture.git(case.root, "commit", "-m", "Add examples")
        source = fixture.oid(case.root)
        case.begin()
        reserved, actor = case.start_review(source)
        subjects = [subject(name, path, source, digest((case.root / path).read_bytes()))
                    for name, path in [("older-note", "first.md"), ("other-note", "second.md")]]
        initial = case.deliver(reserved, actor, subjects=subjects, finish=False)
        self.assertEqual(initial["status"], "review_recorded")
        state_path = case.root / ".git/sys4ai-project-commit/state.json"
        before = state_path.read_bytes()
        original_row = json.loads(before)["reviews"][source]
        old = original_row["decision"]
        new = withdraw(old)
        raw = (json.dumps(new, ensure_ascii=False) + "\n").encode()
        self.assertNotEqual(digest(raw), decision_id(new))
        decision = case.write("successor.json", raw)
        case.write(".agents/skills/memory/scripts/memory.py", """import json, sys
from pathlib import Path
assert sys.argv[3] == 'read'
records = json.loads((Path(sys.argv[2]) / 'fixture-readback.json').read_text())
print(json.dumps(records[sys.argv[4]]))
""")
        orders = {s["memory"]["note"]: memory_result(s["memory"], historical=(i == 0)) for i, s in enumerate(subjects)}
        case.write("fixture-readback.json", json.dumps(orders))

        def receipt(file_sha, name=actor):
            return case.json_file("successor-native.json", {"tool": "collaboration.list_agents", "result": {"agents": [
                {"agent_name": name, "agent_status": {"completed": "Fixture successor " + file_sha}}]}})

        def submit(selected, proof, token=reserved["token"]):
            args = ["record-review", source, "--token", token, "--decision", str(decision), "--receipt", proof]
            return case.call(*args, *(["--supersedes", selected] if selected else []))

        prior_sha = original_row["decision_sha256"]
        for code, predecessor, proof_sha, issuing_actor, token in [
                ("review_already_recorded", None, digest(raw), actor, reserved["token"]),
                ("correction_predecessor", "0" * 64, digest(raw), actor, reserved["token"]),
                ("correction_delivery", prior_sha, decision_id(new), actor, reserved["token"]),
                ("review_running", prior_sha, digest(raw), "/root/another_reviewer", reserved["token"]),
                ("review_lease", prior_sha, digest(raw), actor, "another-lease")]:
            with self.subTest(code=code):
                self.assertEqual(submit(predecessor, receipt(proof_sha, issuing_actor), token)["code"], code)
                self.assertEqual(state_path.read_bytes(), before)
        obtained = submit(prior_sha, receipt(digest(raw)))
        self.assertEqual(obtained["decision_sha256"], decision_id(new))
        after = state_path.read_bytes()
        revised = json.loads(after)["reviews"][source]
        self.assertEqual(revised["decision"], new)
        self.assertEqual(revised["decision_file_sha256"], digest(raw))
        [archived] = revised["decision_revisions"]
        for key in ("decision", "decision_sha256", "native_completion", "native_completion_sha256"):
            self.assertEqual(archived[key], original_row[key])
        self.assertEqual(archived["readback"]["diagnostics"], ["role_changed"])
        for key in ("native", "token", "actions", "completion", "packet", "packet_sha256"):
            self.assertEqual(revised[key], original_row[key])
        self.assertEqual(submit(prior_sha, receipt(digest(raw))), obtained)
        self.assertEqual(state_path.read_bytes(), after)
        changed_bytes = raw + b"\n"
        decision.write_bytes(changed_bytes)
        self.assertEqual(submit(prior_sha, receipt(digest(changed_bytes)))["code"], "correction_retry")
        self.assertEqual(state_path.read_bytes(), after)
        decision.write_bytes(raw)
        self.assertEqual(submit(None, receipt(digest(raw)))["status"], "review_recorded")
        self.assertEqual(case.call("advance", source)["status"], "complete")
        closed = json.loads(state_path.read_bytes())["reviews"][source]
        self.assertEqual(set(closed["actions"]), {"other-note/memory"})
        self.assertEqual(closed["completion"]["review_sha256"], decision_id(new))

    def test_only_one_unacted_ordinary_reuse_can_change(self):
        old = {"subjects": [subject(n, n, "a" * 40, "b" * 64) for n in ("first", "second")], "source": "a" * 40}
        def denied(change, code="correction_scope"):
            version = withdraw(old)
            change(version)
            with self.assertRaises(Hold) as caught:
                correction.changed_reuse(old, version)
            self.assertEqual(caught.exception.result["code"], code)
        denied(lambda v: v.update(source="c" * 40))
        denied(lambda v: v.update(findings=[]))
        denied(lambda v: v["subjects"].pop())
        denied(lambda v: v["subjects"].reverse())
        denied(lambda v: v["subjects"][1]["memory"].update(decision="none"))
        denied(lambda v: v["subjects"][0]["ontology"].update(reason="Different ontology judgment."))
        denied(lambda v: v["subjects"][0]["evidence"][0].update(locator="line:2"))
        denied(lambda v: v["subjects"][0]["memory"].update(journal="extra field"))
        denied(lambda v: v["subjects"][0]["memory"].update(decision="blocked"))
        denied(lambda v: v["subjects"][0]["memory"].update(reason="skip"), "correction_reason")
        denied(lambda v: v["subjects"][0]["memory"].update(reason=old["subjects"][0]["memory"]["reason"]), "correction_reason")
        old["subjects"][0]["memory"]["decision"] = "publish"
        denied(lambda v: None)

    def test_only_a_verified_active_historical_note_can_be_withdrawn(self):
        memory = subject("earlier", "source.test", "a" * 40, "b" * 64)["memory"]
        mutations = [lambda r: r.update(diagnostics=[]), lambda r: r["diagnostics"].append({"code": "file_absent", "severity": "warning"}),
                     lambda r: r.update(path="MEMORY/another.md"), lambda r: r.update(sha256="0" * 64),
                     lambda r: r["metadata"].update(state="superseded"), lambda r: r["metadata"].update(id="another"),
                     lambda r: r["evidence"].update(durable=False), lambda r: r["evidence"].update(historical_support="unsupported"),
                     lambda r: r["evidence"].update(current_applicability="current"), lambda r: r["evidence"].update(verified_current=True)]
        for change in mutations:
            found = memory_result(memory, historical=True)
            change(found)
            with self.subTest(readback=found), patch.object(correction, "owner", return_value=found), self.assertRaises(Hold):
                correction.rejected_reuse(None, memory)
        with tempfile.TemporaryDirectory() as tmp:
            repo = SimpleNamespace(root=Path(tmp))
            selected = {**memory, "journal": owners.JOURNALS + "/fixture.json"}
            journal = repo.root / selected["journal"]
            journal.parent.mkdir(parents=True)
            journal.write_bytes(encode({"state": "complete", "receipt": {"records": []}}))
            with patch.object(correction, "owner", return_value=memory_result(memory, historical=True)), self.assertRaises(Hold) as caught:
                correction.rejected_reuse(repo, selected)
            self.assertEqual(caught.exception.result["code"], "memory_readback")

    def test_source_action_remaining_reuse_and_lease_guards_are_atomic(self):
        token = "a" * 32
        actor = "/root/knowledge_" + token
        source = "c" * 40
        roles = {p: "a" * 64 for p in ROLE_FILES}
        old = {"source": source, "actor": actor, "subjects": [subject(n, n, source, "a" * 64) for n in ("old", "keep")]}
        old_sha, new = decision_id(old), withdraw(old)
        observation = {"agent_name": actor, "agent_status": {"completed": "Fixture " + decision_id(new)}}
        row = {"token": token, "packet": {"source": source, "context_files": roles}, "decision": old, "decision_sha256": old_sha,
               "native": {"actor": actor, "role_reads": {"actor": actor, "role_files": roles},
                          "launch": {"tool": "collaboration.spawn_agent", "result": {"task_name": actor}}},
               "native_completion": {"agent_name": actor, "agent_status": {"completed": "Fixture " + old_sha}},
               "native_completion_sha256": "d" * 64, "completion": None, "actions": {"keep/memory": {"status": "complete"}}}
        for change, code in [
            (lambda r, s: r["packet"].update(article={}), "correction_source"),
            (lambda r, s: r.update(completion={"source": source}), "correction_source"),
            (lambda r, s: s["published_git"].append({"kind": "followup", "linked_source": source}), "correction_source"),
            (lambda r, s: s.update(git_transaction={"kind": "followup"}), "correction_source"),
            (lambda r, s: r["actions"].update({"old/memory": {"status": "started"}}), "correction_acted"),
            (lambda r, s: r["actions"].update({"old/memory": {"status": "complete"}}), "correction_acted"),
            (lambda r, s: r["native"]["launch"]["result"].update(task_name="/root/another"), "correction_delivery"),
            (lambda r, s: r["native"].update(role_reads={}), "correction_delivery"),
            (lambda r, s: r["native_completion"]["agent_status"].update(completed="Unbound old completion"), "correction_predecessor"),
            (lambda r, s: None, "memory_readback")]:
            current = deepcopy(row)
            cp = SimpleNamespace(repo=None, state={"published_git": [], "git_transaction": None}, save=Mock())
            change(current, cp.state)
            preserved = deepcopy(current)
            def read(repo, name, command, path):
                selected = next(s["memory"] for s in old["subjects"] if s["memory"]["note"] == path)
                return memory_result(selected, historical=True)
            with self.subTest(code=code), patch.object(correction, "owner", side_effect=read), patch.object(owners, "owner", side_effect=read):
                with self.assertRaises(Hold) as caught:
                    correction.correct_memory_reuse(cp, current, old_sha, new, decision_id(new), observation, "e" * 64)
                self.assertEqual(caught.exception.result["code"], code)
                self.assertEqual(current, preserved)
                cp.save.assert_not_called()


if __name__ == "__main__":
    unittest.main()
