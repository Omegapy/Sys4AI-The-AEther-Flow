"""Scoped Git, native delivery binding, and owner recovery regression fixtures."""
from __future__ import annotations

import hashlib
from copy import deepcopy
import importlib.util
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch


PROJECT = Path(__file__).resolve().parents[1]
ENTRY = PROJECT / "tools/project_commit.py"
SKILL = PROJECT / ".agents/skills/project-commit/scripts"
OWNER_SOURCE = Path(os.environ.get("PROJECT_COMMIT_TEST_OWNER_SOURCE", str(PROJECT))).resolve()
OWNERS_AVAILABLE = all((OWNER_SOURCE / ".agents/skills" / name / "scripts" / (name + ".py")).is_file()
                       for name in ("memory", "ontology"))
sys.path.insert(0, str(SKILL))
from project_commit_flow import CONTEXT_FILES, ROLE_FILES, observe_destination, push
from project_commit_article import begin_article
from project_commit_git import Checkpoint, Hold, Repository, digest
from project_commit_owners import collect_changes


def git(root, *args, data=None):
    result = subprocess.run(["git", "-C", str(root), *args], input=data, capture_output=True, check=False)
    if result.returncode:
        raise AssertionError((args, result.returncode, result.stderr.decode(errors="replace")))
    return result.stdout


def oid(root, ref="HEAD"):
    return git(root, "rev-parse", ref).decode().strip()


class CommitTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(prefix="project-commit-test-")
        self.addCleanup(temp.cleanup)
        self.folder = Path(temp.name).resolve()
        self.root = self.folder / "author"
        self.root.mkdir()
        git(self.root, "init", "--initial-branch=main")
        git(self.root, "config", "user.name", "Commit Test")
        git(self.root, "config", "user.email", "fixture@example.invalid")
        git(self.root, "config", "core.hooksPath", str(self.root / ".git/hooks"))
        self.write("project.json", json.dumps({"project_id": "fixture"}))
        for path in CONTEXT_FILES:
            self.write(path, "# Fixture input\n")
        self.original = "".join(f"line {i:02}\n" for i in range(1, 31))
        self.write("mixed.md", self.original)
        self.write("unrelated.md", "initial\n")
        self.write("editorial.md", "Original wording\n")
        git(self.root, "add", "--all")
        git(self.root, "commit", "-m", "approved baseline")
        self.base = oid(self.root)

    def write(self, path, text):
        selected = self.root / path
        selected.parent.mkdir(parents=True, exist_ok=True)
        selected.write_bytes(text if isinstance(text, bytes) else text.encode())
        return selected

    def json_file(self, name, value):
        path = self.folder / name
        path.write_text(json.dumps(value, sort_keys=True, indent=2) + "\n")
        return str(path)

    def call(self, *args, status=None):
        result = subprocess.run([sys.executable, "-B", str(ENTRY), "--project-root", str(self.root), *args],
                                capture_output=True, text=True, check=False)
        try:
            value = json.loads(result.stdout)
        except ValueError as exc:
            raise AssertionError(result.stderr + result.stdout) from exc
        self.assertEqual(result.returncode, value.get("status") == "pending", value)
        if status:
            self.assertEqual(value.get("status"), status, value)
        return value

    def begin(self, *, remote=False, selection=None, message=None):
        args = ["begin", "--mode", "push" if remote else "local", "--baseline", self.base]
        if remote:
            args += ["--remote", "origin", "--ref", "refs/heads/main"]
        if selection is not None:
            args += ["--selection", self.json_file("selection.json", selection), "--message", message or "selected source"]
        return self.call(*args)

    def selection(self, entries, **fields):
        return {"branch": "refs/heads/main", "head": oid(self.root), "entries": entries, **fields}

    def worktree_field(self, path, mode=None):
        selected = {"path": path, "from": "worktree", "sha256": digest((self.root / path).read_bytes())}
        if mode:
            selected["mode"] = mode
        return selected

    def test_project_lean_selection_keeps_scope_and_reuses_local_review(self):
        tracked = "ResearchSources/Existing.lean"
        self.base = self.direct_commit(tracked, "def existing := 0\n")
        self.write(tracked, "def existing := 1\n")
        git(self.root, "add", "--", tracked)
        self.write(tracked, "def existing := 0\n")
        self.assertEqual(self.call("lean-selection", status="pending")["code"], "lean_staged_version_pending")
        self.write(tracked, "def existing := 1\n")
        index_only = self.write("IndexOnly.lean", "def indexOnly := 2\n")
        git(self.root, "add", "--", "IndexOnly.lean")
        index_only.unlink()
        for path in ("Root.lean", "Verification/replay/Candidate.lean"):
            self.write(path, "theorem fixture : True := True.intro\n")
        self.write(".gitignore", "**/.lake/\n")
        self.write("Proof/.lake/packages/vendor/Dependency.lean", "def dependency := 0\n")
        staged = b"Preserve this staged change.\n"
        self.write("unrelated.md", staged)
        git(self.root, "add", "--", "unrelated.md")
        self.write("unrelated.md", b"Separate unstaged change.\n")
        self.write("editorial.md", "Include the explicitly selected update.\n")
        selection_path = self.json_file("other-selection.json", self.selection([self.worktree_field("editorial.md")]))
        selection = self.call("lean-selection", "--selection", selection_path)
        self.assertEqual({entry["path"] for entry in selection["entries"]},
                         {tracked, "IndexOnly.lean", "Root.lean", "Verification/replay/Candidate.lean", "editorial.md"})
        self.assertEqual(next(entry["from"] for entry in selection["entries"]
                              if entry["path"] == "IndexOnly.lean"), "staged")
        incomplete = {**selection, "entries": [entry for entry in selection["entries"] if entry["path"] != "Root.lean"]}
        held = self.begin(selection=incomplete)
        self.assertEqual(held["code"], "lean_selection_incomplete", held)
        self.assertEqual(oid(self.root), self.base)

        local = self.begin(selection=selection)
        source = local["source_commit"]["source"]
        self.assertEqual(local["binding"]["lean_scope"], "project")
        self.assertEqual(git(self.root, "show", ":unrelated.md"), staged)
        self.assertEqual(git(self.root, "show", f"{source}:{tracked}"), b"def existing := 1\n")
        self.assertEqual(git(self.root, "show", f"{source}:IndexOnly.lean"), b"def indexOnly := 2\n")
        self.assertFalse(index_only.exists())
        reserved, actor = self.start_review(source)
        completed = self.deliver(reserved, actor)
        self.assertEqual(completed["status"], "complete")
        self.assertEqual(self.begin(selection=selection)["source_commit"]["source"], source)

        remote = self.bare_remote()
        push_selection = self.call("lean-selection")
        self.assertEqual(push_selection["entries"], [])
        switched = self.begin(remote=True)
        self.assertEqual(switched["binding"]["lean_scope"], "project")
        self.assertIsNone(switched["source_commit"])
        self.assertEqual(oid(self.root), source)
        self.assertEqual(self.call("next-review")["status"], "no_review_needed")
        self.assertEqual(self.call("advance", source)["completion"], completed["completion"])
        self.assertEqual(self.call("push", status="delivered")["observed_commit"], source)
        self.assertEqual(oid(remote, "refs/heads/main"), source)
        self.assertEqual(git(self.root, "rev-list", "--count", f"{self.base}..{source}"), b"1\n")

    def test_project_lean_push_holds_a_new_source_after_review(self):
        remote = self.bare_remote()
        git(self.root, "push", "origin", f"{self.base}:refs/heads/main")
        self.write("Initial.lean", "def fixture := 0\n")
        selected = self.begin(remote=True, selection=self.call("lean-selection"))
        source = selected["source_commit"]["source"]
        self.assertEqual(self.call("push", status="pending")["code"], "push_review_pending")
        reserved, actor = self.start_review(source)
        self.assertEqual(self.deliver(reserved, actor)["status"], "complete")
        self.write("Verification/new/Other.lean", "def other := 1\n")
        self.assertEqual(self.begin(remote=True)["code"], "lean_sources_pending")
        held = self.call("push", status="pending")
        self.assertEqual(held["code"], "lean_sources_pending", held)
        self.assertEqual(held["paths"], ["Verification/new/Other.lean"])
        self.assertEqual(oid(remote, "refs/heads/main"), self.base)

    def test_project_lean_selection_holds_distinct_staged_hunks_before_commit(self):
        path = "Proof.lean"
        original = "".join(f"def fixture{i} := 0\n" for i in range(20))
        self.base = self.direct_commit(path, original)
        staged = original.replace("fixture2 := 0", "fixture2 := 1")
        self.write(path, staged)
        git(self.root, "add", "--", path)
        working = original.replace("fixture17 := 0", "fixture17 := 2")
        self.write(path, working)

        held = self.begin(selection=self.call("lean-selection"))
        self.assertEqual(held["code"], "lean_staged_version_pending", held)
        self.assertEqual(held["path"], path)
        self.assertEqual(oid(self.root), self.base)
        self.assertEqual(git(self.root, "show", f":{path}"), staged.encode())
        self.assertEqual((self.root / path).read_text(), working)

    def direct_commit(self, path, text):
        self.write(path, text)
        git(self.root, "add", "--", path)
        git(self.root, "commit", "-m", "independent source")
        return oid(self.root)

    def start_review(self, source=None, *, article=False):
        args = ("--source", source) if article else ()
        reserved = self.call("next-review", *args, status="review_reserved")
        if source:
            self.assertEqual(reserved["packet"]["source"], source)
        source, token = reserved["packet"]["source"], reserved["token"]
        actor = "/root/fixture/knowledge_" + token
        receipt = self.json_file("launch.json", {"tool": "collaboration.spawn_agent", "result": {
            "task_name": actor}})
        reads = self.json_file("reads.json", {"actor": actor, "role_files": {
            path: reserved["packet"]["context_files"][path] for path in ROLE_FILES}})
        self.call("reviewer-start", source, "--token", token, "--receipt", receipt,
                  "--role-reads", reads, status="review_running")
        return reserved, actor

    def file_ref(self, source, path, locator="line:1"):
        return {"revision": source, "path": path,
                "sha256": digest(git(self.root, "show", source + ":" + path)), "locator": locator}

    def deliver(self, reserved, actor, *, subjects=None, findings=None, bind=True, finish=True):
        source, token = reserved["packet"]["source"], reserved["token"]
        if subjects is None:
            subjects = [{"id": "editorial", "scope": "Fixture wording only", "paths": reserved["packet"]["paths"],
                         "evidence": [], "memory": {"decision": "none", "reason": "No durable finding."},
                         "ontology": {"decision": "none", "reason": "Meaning stayed the same."},
                         "wiki": {"decision": "none", "reason": "No generator input changed."}}]
        value = {"source": source, "packet_sha256": reserved["packet_sha256"], "actor": actor, "subjects": subjects}
        if findings is not None:
            value["findings"] = findings
        decision = self.json_file("decision.json", value)
        final = f"Fixture output {digest(Path(decision).read_bytes())}" if bind else "Fixture without exact output."
        receipt = self.json_file("completed.json", {"tool": "collaboration.list_agents", "result": {
            "agents": [{"agent_name": actor, "agent_status": {"completed": final}}]}})
        result = self.call("record-review", source, "--token", token, "--receipt", receipt, "--decision", decision)
        if finish and result["status"] == "review_recorded":
            return self.call("advance", source)
        return result

    def article_inputs(self, *, science=True):
        """A deterministic adapter fixture. It claims no actual owner run."""
        root = "Research/Problems/fixture-article/"
        scope = "Verification/fixture-native/"
        task = "Tasks/Task-fixture/task.json"
        fixture_actor = "/root/fixture_manager"
        binding = {"task_path": task, "execution": "fixture", "generation": 1,
                   "actor": fixture_actor + "/build", "assignment": "build"}

        def record(path, value):
            data = json.dumps(value, sort_keys=True) + "\n"
            self.write(path, data)
            return {"path": path, "sha256": digest(data.encode())}

        def content(path, value):
            self.write(path, value)
            return {"path": path, "sha256": digest(value.encode())}

        source = content(root + "note.typ", "Frozen research exposition.\n")
        primary = content(root + "primary.md", "The validation finding is scoped.\n")
        pdf = content(root + "note.pdf", "Fixture PDF identity.\n")
        built = content(scope + "document.pdf", "Fixture PDF identity.\n")
        composition = record(root + "composition.json", {"entrypoint": source})
        results = record(root + "results.json", {"findings": [primary]})
        correspondence = record(root + "correspondence.json", {"composition": composition})
        manifest = record(scope + "manifest.json", {"schema_version": 2, "owner": binding, "documents": [{
            "id": "fixture-article", "canonical_pdf": pdf["path"], "composition": composition,
            "dependencies": [{"role": "source", "non_secret": True, "source": source}],
        }]})
        accepted = record(scope + "accepted.json", {"manifest": manifest, "owner": binding, "state": "accepted",
                                                   "documents": [{"id": "fixture-article", "outputs": [built]}]})
        delivery = {"document_id": "fixture-article", "manifest": manifest, "record": accepted, "pdf": built}
        research = record(root + "research-manifest.json", {"problem_id": "fixture-article", "documents": [{
            "document_id": "fixture-article", "entrypoint": source, "delivery": delivery,
        }]})
        receipt = record(root + "delivery.json", {"kind": "qualified_local_research_delivery",
                         "status": "accepted_local_research_draft", "validation_checkpoint": "final_delivery",
                         "validator_status": "current", "binding": binding, "scientific_acceptance": "accept-fixture",
                         "delivery": delivery, "entrypoint": source, "pdf": pdf, "composition": composition,
                         "research_manifest": research, "results": results, "correspondence": correspondence})
        approval = {"acceptance_id": "accept-fixture", "synthesis_id": "synthesize-fixture", "inspection": [primary]}
        owner = lambda actor, function: {"native_id": actor, "function": function, "generation": 1, "state": "completed",
                                         "role_reads": {"evidence": "Fixture metadata."}}
        task_ref = record(task, {"orchestration": {"stage": "finished", "generation": 1, "execution_id": "fixture",
                          "manager_id": "manager", "assignments": {
                              "build": owner(binding["actor"], "worker"), "manager": owner(fixture_actor, "manager")},
                          "events": [{"kind": "acceptance.record", "actor": fixture_actor, "execution_id": "fixture",
                                      "generation": 1, "data": approval}],
                          "syntheses": {"synthesize-fixture": {}},
                          "acceptances": {"accept-fixture": approval} if science else {},
                          "results": {
                              "science": {"acceptance_id": "accept-fixture", "assignment_id": "science", "changes": [primary]},
                              "delivery": {"assignment_id": "build", "changes": [receipt, pdf]}},
                          "subtasks": {"accepted": {"verified": [{"result_id": "science"}, {"result_id": "delivery"}]}}}})
        self.write("tools/physics/validate_delivery.py", """# Deterministic test-double response, not production owner proof.
import argparse
import hashlib
import json
from pathlib import Path

p = argparse.ArgumentParser()
p.add_argument("manifest")
p.add_argument("--record")
p.add_argument("--checkpoint")
p.add_argument("--binding-json")
args = p.parse_args()
record = Path(args.record).read_bytes()
value = json.loads(record)
assert args.manifest == value["manifest"]["path"]
assert json.loads(args.binding_json) == value["owner"]
assert args.checkpoint == "final_delivery"
print(json.dumps({"status": "current", "checkpoint": args.checkpoint,
                  "record": {"path": args.record, "sha256": hashlib.sha256(record).hexdigest()}}))
""")
        return {"schema_version": 1, "project_id": "fixture", "article_id": "fixture-article",
                "task": task_ref, "delivery": receipt, "primary_sources": [primary]}

    def separate_article_inputs(self, *, predecessor=None, editorial="verified", receipt_path=None):
        """Exercise independent matching owner records with the deterministic delivery adapter."""
        handoff = self.article_inputs()
        original_task = json.loads((self.root / handoff["task"]["path"]).read_bytes())
        original = original_task["orchestration"]
        wrapper = json.loads((self.root / handoff["delivery"]["path"]).read_bytes())
        before = wrapper["entrypoint"]
        root = "Research/Problems/fixture-article/"
        version = "v2" if predecessor else "v1"
        clone = "Verification/fixture-" + version + "/"
        delivered_task = "Tasks/Task-fresh-delivery/task.json"

        def persist(path, value):
            raw = json.dumps(value, sort_keys=True) + "\n"
            self.write(path, raw)
            return {"path": path, "sha256": digest(raw.encode())}

        def actor(native_id, function, subtask=None, writes=()):
            return {"native_id": native_id, "function": function, "generation": 1,
                    "state": "completed", "subtask_id": subtask, "fit": {"writes": list(writes)},
                    "role_reads": {"evidence": "Test fixture role check."},
                    "native_receipt": {"tool": "collaboration.spawn_agent", "result": {"task_name": native_id}}}

        def verify(owner, subtask, result_id, result):
            baseline = digest(subtask.encode())
            recorded = {**result, "baseline": baseline, "round": 1, "result_id": result_id}
            checked = {"subtask_id": subtask, "baseline": baseline, "round": 1, "result_id": result_id}
            owner.setdefault("subtasks", {})[subtask] = {"digest": baseline, "round": 1, "verified": [checked]}
            owner.setdefault("results", {})[result_id] = recorded
            for kind, data in (("result.record", recorded), ("subtask.verify", checked)):
                owner.setdefault("events", []).append({"kind": kind, "data": data, "actor": owner["writer"],
                                                      "execution_id": owner["execution_id"], "generation": 1})

        original["writer"] = original["assignments"]["manager"]["native_id"]
        original["assignments"]["manager"] = actor(original["writer"], "manager")
        original["assignments"]["science"] = actor(original["writer"] + "/science", "implementer", "science")
        verify(original, "science", "science", {**original["results"]["science"],
                                               "changes": [before, *handoff["primary_sources"]]})
        handoff["scientific_task"] = persist(handoff["task"]["path"], {**original_task, "schema_version": 2})

        manager = "/root/new_delivery"
        binding = {"actor": manager + "/build", "assignment": "fresh-build", "execution": "fresh-delivery",
                   "generation": 1, "task_path": delivered_task}
        current = {"execution_id": binding["execution"], "generation": 1, "stage": "finished",
                   "writer": manager, "manager_id": "manager", "assignments": {
                       "manager": actor(manager, "manager"),
                       "fresh-build": actor(binding["actor"], "worker", "delivery", [clone, root]),
                   }}
        source = before
        output_scope = root
        if predecessor:
            output_scope = root + "candidates/eligible-editorial/"
            revised = b"Frozen research exposition with a more direct heading.\n"
            self.write(output_scope + "note.typ", revised)
            source = {"path": output_scope + "note.typ", "sha256": digest(revised)}
            review_actor = binding["actor"] if editorial == "self" else manager + "/review"
            reviewer_scope = root if editorial == "can_write_source" else clone
            current["assignments"]["review"] = actor(review_actor, "worker", "independent-review", [reviewer_scope])
            equivalence = {"schema_version": 1, "kind": "article_editorial_equivalence",
                           "article_id": handoff["article_id"], "scientific_task": handoff["scientific_task"],
                           "scientific_acceptance": "accept-fixture", "reviewer_assignment": "review",
                           "predecessor": predecessor, "decision": "science_preserved",
                           "reason": "The heading edit retains the same scoped result.",
                           "changes": [{"before": before, "after": source}], "primary_sources": handoff["primary_sources"]}
            handoff["editorial_equivalence"] = persist(clone + "editorial.json", equivalence)
            verify(current, "independent-review", "review", {
                "assignment_id": "review", "changes": [handoff["editorial_equivalence"]]})
            if editorial == "stale":
                current["events"].append({**current["events"][-2], "data": {**current["results"]["review"],
                                                                            "result_id": "unverified"}})
            if editorial == "missing":
                del handoff["editorial_equivalence"]

        pdf_bytes = ("Fresh determinate PDF fixture " + version + "\n").encode()
        paths = (output_scope + "note.pdf", clone + "document.pdf")
        for path in paths:
            self.write(path, pdf_bytes)
        pdf, built = ({"path": path, "sha256": digest(pdf_bytes)} for path in paths)
        labels = persist(output_scope + "labels.json", {"labels": ["lemma"]})
        composition = persist(output_scope + "composition.json", {"entrypoint": source, "label_inventory": labels})
        manifest = persist(clone + "manifest.json", {"schema_version": 2, "owner": binding, "documents": [{
            "id": handoff["article_id"], "entrypoint": "note.typ", "canonical_pdf": pdf["path"], "composition": composition,
            "dependencies": [{"role": "source", "logical_path": "note.typ", "non_secret": True, "source": source},
                             {"role": "data", "logical_path": "labels.json", "non_secret": True, "source": labels}],
        }]})
        accepted = persist(clone + "accepted.json", {"manifest": manifest, "owner": binding, "state": "accepted",
                    "documents": [{"id": handoff["article_id"], "outputs": [built]}]})
        delivery = {"document_id": handoff["article_id"], "manifest": manifest, "record": accepted, "pdf": built}
        research = persist(root + "research-" + version + ".json", {"problem_id": handoff["article_id"], "documents": [{
            "document_id": handoff["article_id"], "entrypoint": source, "delivery": delivery,
        }]})
        receipt = persist(receipt_path or root + "delivery-eligible-" + version + ".json",
                          {**wrapper, "binding": binding, "delivery": delivery, "entrypoint": source,
                           "pdf": pdf, "composition": composition, "research_manifest": research})
        verify(current, "delivery", "fresh-delivery", {"assignment_id": "fresh-build", "changes": [receipt, pdf]})
        handoff["task"] = persist(delivered_task, {"schema_version": 2, "orchestration": current})
        handoff["delivery"] = receipt
        self.write("article.json", json.dumps(handoff))
        return handoff

    def write_closeout_task(self, handoff, value):
        path = handoff["task"]["path"]
        raw = (json.dumps(value, sort_keys=True) + "\n").encode()
        self.write(path, raw)
        return {**handoff, "task": {"path": path, "sha256": digest(raw)}}

    def accepted_open_task(self):
        handoff = self.article_inputs()
        task = json.loads((self.root / handoff["task"]["path"]).read_bytes())
        task.update(schema_version=2, task_id="TASK-FIXTURE", status="open", revision=9, response_count=8)
        orchestration = task["orchestration"]
        manager = orchestration["assignments"]["manager"]
        manager["native_receipt"] = {"tool": "collaboration.spawn_agent", "result": {"task_name": manager["native_id"]}}
        orchestration.update(writer=manager["native_id"], stage="active", verifications=[])
        return self.write_closeout_task(handoff, task), task

    def closeout_task(self, task, primary, *, completed=True):
        """Project-shaped Task events for the deterministic controller fixture."""
        current = deepcopy(task)
        orchestration = current["orchestration"]
        verification = {"outcome": "delivered", "inspection": primary,
                        "criteria": [{"criterion": "Fixture delivery.", "evidence": "Fixture evidence."}]}
        event = {"event_id": "fixture-finish", "actor": orchestration["writer"],
                 "execution_id": orchestration["execution_id"], "generation": orchestration["generation"],
                 "kind": "execution.finish", "data": verification}
        encoded = json.dumps(event, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()
        orchestration["events"].append({**event, "revision": task["revision"] + 1, "sha256": digest(encoded)})
        orchestration["verifications"].append(verification)
        orchestration["stage"] = "finished"
        steps = 2 if completed else 1
        current.update(status="completed" if completed else "open", next_step=None if completed else "Close.",
                       revision=task["revision"] + steps, response_count=task["response_count"] + steps)
        current["updated_at"] = "2026-11-26T20:00:00+00:00"
        current["last_response"] = {"path": "responses/Task-Response-fixture.md", "sequence": current["response_count"],
                                    "created_at": current["updated_at"]}
        return current

    def test_article_interruption_reuses_source_review_and_keeps_unrelated_git_work(self):
        self.direct_commit("earlier.md", "Earlier ordinary review remains queued.\n")
        handoff = self.article_inputs()
        path = Path(self.json_file("article.json", handoff))
        selected = self.write("article.json", path.read_bytes())
        self.write("unrelated.md", "staged value\n")
        git(self.root, "add", "--", "unrelated.md")
        self.write("unrelated.md", "working value\n")
        self.write("MEMORY/local-only.md", "Private fixture, never select.\n")
        cp = Checkpoint(Repository(self.root), "fixture")
        args = SimpleNamespace(handoff=selected.name, baseline=self.base)
        with cp.locked(), patch.object(cp, "finish_commit", side_effect=InterruptedError):
            with self.assertRaises(InterruptedError):
                begin_article(cp, args)
        source = oid(self.root)
        first = self.call("begin-article", "--baseline", self.base, "--handoff", selected.name, status="article_ready")
        self.assertEqual(first["source_commit"]["source"], source)
        self.assertEqual(git(self.root, "show", ":unrelated.md"), b"staged value\n")
        self.assertEqual((self.root / "unrelated.md").read_bytes(), b"working value\n")
        self.assertEqual(git(self.root, "ls-tree", "-r", "--name-only", source, "MEMORY", "Tasks"), b"")
        self.direct_commit("later.md", "Independent later work.\n")
        again = self.call("begin-article", "--baseline", self.base, "--handoff", selected.name, status="article_ready")
        self.assertEqual(again["review"]["token"], first["review"]["token"])
        self.assertEqual(again["review"]["packet"], first["review"]["packet"])
        lease, actor = self.start_review(source, article=True)
        first_ref = self.file_ref(source, handoff["primary_sources"][0]["path"])
        question, answer = "What did the fixture validate?", "A scoped validation finding."
        finding = {"id": "first", "decision": "publish", "reason": "A distinct supported question.",
                   "question": question, "answer": answer, "assumptions": ["Fixture conditions."],
                   "limits": ["The local case."], "sources": [first_ref],
                   "affected_ids": ["single-fixture-id"], "prior": [], "records": [{
                       "@id": "single-fixture-id", "kind": "instance", "definition": question + " " + answer,
                       "scope_note": "Fixture conditions. The local case.",
                       "sources": [{k: first_ref[k] for k in ("locator", "path", "sha256")}],
                   }]}
        none = {"id": "editorial", "decision": "none", "reason": "The separate wording change adds no finding."}
        result = self.deliver(lease, actor, findings=[finding, none], finish=False)
        self.assertEqual(result["findings"], [finding, none])
        review = self.call("next-review", "--source", source, status="review_recorded")
        self.assertEqual(review["decision_sha256"], result["decision_sha256"])
        self.assertEqual(review["token"], lease["token"])
        self.assertEqual(self.call("advance", source)["code"], "article_owner_required")
        self.write("unselected-owner.json", "{}\n")
        held = self.call("advance", source, "--article-authority", "unselected-owner.json", status="pending")
        self.assertEqual(held["code"], "article_policy_missing")
        self.assertEqual(held["publication"], "due")
        self.assertIsNone(held["local"])

    @unittest.skipUnless(OWNERS_AVAILABLE, "Run with the installed project owner packages")
    def test_article_admission_preserves_a_third_state(self):
        from project_commit_article_operations import OntologyError
        from ontology_article_config import CONFIG, GRAPH_ROOT, plan, read_sources, records

        self.load_owners()
        path = "Research/Problems/fixture-article/primary.md"
        content = b"# Scoped primary evidence\n"
        self.write(path, content)
        refs = [{"path": path, "sha256": digest(content), "locator": "line:1"}]
        read_sources(self.root, "fixture-article", refs)
        graph = f"{GRAPH_ROOT}/fixture-article.jsonld"
        before = (self.root / CONFIG).read_bytes()
        after, empty = plan(before, refs, graph)
        expected = json.loads(before)
        expected["source_allowlist"].append(path)
        expected["project_files"].append(graph)
        self.assertEqual(json.loads(after), expected)
        self.assertEqual(plan(after, refs, graph), (after, None))
        journal = {"before": before.decode(), "status": "started", "changes": [
            {"path": CONFIG, "before_sha256": digest(before), "sha256": digest(after)},
            {"path": graph, "before_sha256": None, "sha256": digest(empty)}]}
        self.write(graph, empty)
        self.assertEqual(records(self.root, "receipt.json", journal, refs, graph), (after, empty))
        expected["retrieval"]["default_hops"] = 1
        edited = json.dumps(expected).encode()
        self.write(CONFIG, edited)
        with self.assertRaises(OntologyError) as failure:
            records(self.root, "receipt.json", journal, refs, graph)
        self.assertEqual(failure.exception.code, "article_admission_conflict")
        self.assertEqual((self.root / CONFIG).read_bytes(), edited)
        self.assertEqual((self.root / graph).read_bytes(), empty)

    def test_article_portable_proof_excludes_private_memory_and_derived_links(self):
        from project_commit_proof import article_portable

        proof = {"article_id": "fixture-article", "actions": [{"name": "article/ontology"}],
                 "primary_sources": {"article": [{"path": "Research/Problems/fixture-article/primary.md"}]}}
        graph = "ONTOLOGY/modules/project/articles/fixture-article.jsonld"
        article_portable(proof, {graph: b'{"source":"public"}'})
        for evidence in ({graph: b'{"hidden":"MEMORY/private-note.md"}'},
                         {".sys4ai/ontology/links/unselected.json": b"{}"}):
            with self.assertRaises(Hold) as failure:
                article_portable(proof, evidence)
            self.assertEqual(failure.exception.result["code"], "article_followup_private")

    @unittest.skipUnless(OWNERS_AVAILABLE, "Run with the installed project owner packages")
    def test_article_owner_input_uses_the_installed_ontology_preview(self):
        from project_commit_owners import article_ontology_owner

        _, ontology = self.load_owners()
        candidate = ontology.record("article-owner-preview", identity="fixture")
        proposal = ontology.proposal(self.root, [candidate], operation_id="ONTOP-article-input-preview")
        path = self.write("proposal-preview.json", ontology.canonical_bytes(proposal))
        cli = self.owner_call("ontology", "preview", path.name)
        private = article_ontology_owner(Repository(self.root), "preview", proposal=proposal)
        self.assertEqual(private, cli)
        self.assertFalse((self.root / "control_records/ontology/intents/ONTOP-article-input-preview.json").exists())

    def test_article_holds_missing_science_stale_delivery_and_out_of_scope_evidence(self):
        def begin(handoff):
            self.write("article.json", json.dumps(handoff))
            return self.call("begin-article", "--baseline", self.base, "--handoff", "article.json")

        handoff = self.article_inputs(science=False)
        self.assertEqual(begin(handoff)["code"], "article_scientific_acceptance")
        handoff = self.article_inputs()
        self.write(handoff["delivery"]["path"], "Stale receipt.\n")
        self.assertEqual(begin(handoff)["code"], "article_stale")
        handoff = self.article_inputs()
        private = self.write("MEMORY/private.md", "Not a primary source.\n")
        handoff["primary_sources"] = [{"path": "MEMORY/private.md", "sha256": digest(private.read_bytes())}]
        self.assertEqual(begin(handoff)["code"], "article_primary_scope")
        self.assertEqual(oid(self.root), self.base)

    def test_article_joins_independent_owner_tasks_and_reviewed_versioned_source(self):
        args = ("begin-article", "--baseline", self.base, "--handoff", "article.json")
        first = self.separate_article_inputs()
        accepted = self.call(*args, status="article_ready")
        predecessor = accepted["source_commit"]["source"]
        self.assertEqual(accepted["article"]["handoff"], first)
        self.assertEqual(git(self.root, "ls-tree", "-r", "--name-only", predecessor, "Tasks", "Verification"), b"")
        second = self.separate_article_inputs(predecessor=predecessor)
        editorial = self.call(*args, status="article_ready")
        current = editorial["source_commit"]["source"]
        paths = [row["path"] for row in editorial["article"]["files"]]
        self.assertIn("Research/Problems/fixture-article/candidates/eligible-editorial/note.typ", paths)
        self.assertNotEqual(editorial["article"]["version"], accepted["article"]["version"])
        self.assertEqual(editorial["article"]["primary_sources"], accepted["article"]["primary_sources"])
        self.assertEqual(editorial["article"]["handoff"], second)
        self.assertEqual(editorial["source_commit"]["parents"], [predecessor])
        self.assertEqual(self.call(*args, status="article_ready")["source_commit"]["source"], current)

    def test_article_receipt_name_resolves_a_general_direct_child_for_independent_owners(self):
        args = ("begin-article", "--baseline", self.base, "--handoff", "article.json")
        scope = "Research/Problems/fixture-article/"
        for path in (
            scope + "delivery-.json",
            scope + "delivery-Release-7.json",
            scope + "delivery-release_7.json",
            scope + "delivery-" + "r" * 81 + ".json",
            scope + "editorial/delivery-release-7.json",
            "Research/Problems/different-article/delivery-release-7.json",
        ):
            with self.subTest(path=path):
                self.separate_article_inputs(receipt_path=path)
                self.assertEqual(self.call(*args)["code"], "article_delivery_acceptance")
                self.assertEqual(oid(self.root), self.base)
        selected = scope + "delivery-reviewed-2026-r17.json"
        single = self.article_inputs()
        receipt = self.write(selected, (self.root / single["delivery"]["path"]).read_bytes())
        single["delivery"] = {"path": selected, "sha256": digest(receipt.read_bytes())}
        self.write("article.json", json.dumps(single))
        self.assertEqual(self.call(*args)["code"], "article_delivery_acceptance")
        handoff = self.separate_article_inputs(receipt_path=selected)
        accepted = self.call(*args, status="article_ready")
        self.assertEqual(accepted["article"]["handoff"], handoff)
        self.assertIn(handoff["delivery"], accepted["article"]["files"])

    def test_article_holds_an_unverified_or_nonindependent_editorial_change(self):
        args = ("begin-article", "--baseline", self.base, "--handoff", "article.json")
        self.separate_article_inputs()
        predecessor = self.call(*args, status="article_ready")["source_commit"]["source"]
        for editorial in ("missing", "self", "stale", "can_write_source"):
            with self.subTest(editorial=editorial):
                self.separate_article_inputs(predecessor=predecessor, editorial=editorial)
                self.assertEqual(self.call(*args)["code"], "article_editorial_equivalence")
                self.assertEqual(oid(self.root), predecessor)
        self.separate_article_inputs(predecessor=self.base)
        self.assertEqual(self.call(*args)["code"], "article_editorial_equivalence")
        self.assertEqual(oid(self.root), predecessor)

    def test_article_reuses_original_source_and_review_across_delivered_task_closeout(self):
        handoff, task = self.accepted_open_task()
        args = ("begin-article", "--baseline", self.base, "--handoff", "article.json")
        self.write("article.json", json.dumps(handoff))
        initial = self.call(*args, status="article_ready")
        source = initial["source_commit"]["source"]
        token = initial["review"]["token"]
        self.write_closeout_task(handoff, self.closeout_task(task, handoff["primary_sources"], completed=False))
        lease, actor = self.start_review(source, article=True)
        self.assertEqual(lease["token"], token)
        closed = self.write_closeout_task(handoff, self.closeout_task(task, handoff["primary_sources"]))
        finding = {"id": "unchanged", "decision": "none", "reason": "A fixture without new knowledge."}
        delivered = self.deliver(lease, actor, findings=[finding], finish=False)
        self.assertEqual(delivered["status"], "review_recorded")
        for envelope in (handoff, closed):
            self.write("article.json", json.dumps(envelope))
            repeated = self.call(*args, status="article_ready")
            self.assertEqual(repeated["source_commit"]["source"], source)
            self.assertEqual(repeated["review"]["token"], token)
            self.assertEqual(repeated["review"]["packet"], initial["review"]["packet"])
            self.assertEqual(repeated["review"]["decision_sha256"], delivered["decision_sha256"])
        self.assertEqual(oid(self.root), source)
        cp = Checkpoint(Repository(self.root), "fixture")
        with cp.locked():
            self.assertEqual(len(cp.state["articles"]), 1)
            self.assertEqual(len(cp.state["reviews"]), 1)

    def test_article_requires_the_frozen_task_proof_for_closeout_continuity(self):
        handoff, task = self.accepted_open_task()
        args = ("begin-article", "--baseline", self.base, "--handoff", "article.json")
        self.write("article.json", json.dumps(handoff))
        source = self.call(*args, status="article_ready")["source_commit"]["source"]
        closed = self.closeout_task(task, handoff["primary_sources"])
        changes = {
            "native owner revoked": ("assignments", "manager", "state", "revoked"),
            "different execution": ("execution_id", "replacement"),
            "different generation": ("generation", 2),
            "scientific proof changed": ("acceptances", "accept-fixture", "inspection", []),
            "delivery proof changed": ("results", "delivery", "changes", []),
            "stopped": ("stage", "stopped"),
            "unproved closeout": ("events", -1, "sha256", "0" * 64),
        }
        for name, (*parents, key, value) in changes.items():
            with self.subTest(name=name):
                changed = deepcopy(closed)
                selected = changed["orchestration"]
                for part in parents:
                    selected = selected[part]
                selected[key] = value
                fresh = self.write_closeout_task(handoff, changed)
                for envelope in (handoff, fresh):
                    self.write("article.json", json.dumps(envelope))
                    self.assertEqual(self.call(*args)["code"], "article_stale")
                    self.assertEqual(oid(self.root), source)
        fresh = self.write_closeout_task(handoff, closed)
        primary = handoff["primary_sources"][0]["path"]
        original = (self.root / primary).read_bytes()
        self.write(primary, "Changed scientific evidence.\n")
        self.write("article.json", json.dumps(fresh))
        self.assertEqual(self.call(*args)["code"], "article_stale")
        self.write(primary, original)
        cp = Checkpoint(Repository(self.root), "fixture")
        with cp.locked():
            for row in cp.state["articles"].values():
                row.pop("task_origins")
            cp.save()
        for envelope in (handoff, fresh):
            self.write("article.json", json.dumps(envelope))
            self.assertEqual(self.call(*args)["code"], "article_stale")
        self.assertEqual(oid(self.root), source)

    def test_exact_post_filter_git_blob_is_checked_before_source_publication(self):
        self.direct_commit(".gitattributes", "editorial.md text eol=lf\n")
        head = oid(self.root)
        before = (self.root / ".git/index").read_bytes()
        selected = b"Accepted version with CRLF.\r\n"
        self.write("editorial.md", selected)
        fields = [{**self.worktree_field("editorial.md"), "blob_sha256": digest(selected)}]
        self.assertEqual(self.begin(selection=self.selection(fields))["code"], "selection_blob_stale")
        self.assertEqual(oid(self.root), head)
        self.assertEqual((self.root / ".git/index").read_bytes(), before)
        self.assertEqual((self.root / "editorial.md").read_bytes(), selected)

    def test_exact_partial_hunk_keeps_staged_and_worktree_deltas(self):
        staged = self.original.replace("line 03", "staged 03")
        self.write("mixed.md", staged)
        git(self.root, "add", "--", "mixed.md")
        self.write("unrelated.md", "intentionally staged\n")
        git(self.root, "add", "--", "unrelated.md")
        self.write("unrelated.md", "working bytes remain\n")
        selected = self.original.replace("line 21", "selected 21")
        self.write("mixed.md", selected)
        exact_patch = git(self.root, "diff", "--no-ext-diff", "HEAD", "--", "mixed.md").decode()
        working = staged.replace("line 21", "selected 21").replace("line 29", "unstaged 29")
        self.write("mixed.md", working)
        request = self.selection([{"path": "mixed.md", "from": "patch", "sha256": digest(selected.encode())}],
                                 patch=exact_patch)
        mark = "literal $(touch unexpected) and a user trailer"
        first = self.begin(selection=request, message=mark)
        self.assertEqual("ready", first["status"], first)
        self.assertEqual(selected.encode(), git(self.root, "show", "HEAD:mixed.md"))
        self.assertEqual(staged.replace("line 21", "selected 21").encode(), git(self.root, "show", ":mixed.md"))
        self.assertEqual(b"intentionally staged\n", git(self.root, "show", ":unrelated.md"))
        self.assertEqual(working.encode(), (self.root / "mixed.md").read_bytes())
        self.assertEqual("working bytes remain\n", (self.root / "unrelated.md").read_text())
        self.assertEqual(mark, git(self.root, "show", "-s", "--format=%s").decode().strip())
        self.assertFalse((self.root / "unexpected").exists())
        self.assertEqual(first["source_commit"], self.begin(selection=request, message=mark)["source_commit"])
        self.assertEqual(b"1\n", git(self.root, "rev-list", "--count", self.base + "..HEAD"))

    def test_worktree_content_and_mode_must_match_selection(self):
        path = self.write("editorial.md", "Changed wording\n")
        request = self.selection([self.worktree_field("editorial.md")])
        before = (self.root / ".git/index").read_bytes()
        path.chmod(0o755)
        self.assertEqual(self.begin(selection=request)["code"], "selection_mode_stale")
        self.assertEqual(oid(self.root), self.base)
        self.assertEqual((self.root / ".git/index").read_bytes(), before)
        request["entries"][0]["mode"] = "100755"
        result = self.begin(selection=request)
        self.assertEqual(result["status"], "ready", result)
        self.assertTrue(git(self.root, "ls-tree", "HEAD", "editorial.md").startswith(b"100755"))

    def test_selected_staged_blob_excludes_new_unstaged_content(self):
        self.write("editorial.md", "Staged version\n")
        git(self.root, "add", "--", "editorial.md")
        self.write("editorial.md", "Unstaged version\n")
        fields = [{"path": "editorial.md", "from": "staged", "sha256": digest(b"Staged version\n")}]
        result = self.begin(selection=self.selection(fields))
        self.assertEqual(result["status"], "ready", result)
        self.assertEqual(git(self.root, "show", "HEAD:editorial.md"), b"Staged version\n")
        self.assertEqual((self.root / "editorial.md").read_text(), "Unstaged version\n")

    def test_resume_completed_git_index_handoff_without_duplicate(self):
        self.begin()
        self.write("editorial.md", "Selected postimage\n")
        repo = Repository(self.root)
        cp = Checkpoint(repo, "fixture")
        request = self.selection([self.worktree_field("editorial.md")])
        with cp.locked():
            result = cp.commit(request, "one verified candidate", kind="source")
        self.assertIsNotNone(result)
        self.assertEqual(result["source"], oid(self.root))
        recovered = self.begin()
        self.assertEqual(recovered["source_commit"]["source"], result["source"])
        self.assertEqual(b"1\n", git(self.root, "rev-list", "--count", self.base + "..HEAD"))
        self.assertIsNone(self.call("status")["git_transaction"])

    def test_intervening_index_edit_leaves_candidate_and_preserves_stage(self):
        self.begin()
        self.write("editorial.md", "Selected postimage\n")
        self.write("unrelated.md", "Contemporary stage\n")
        repo = Repository(self.root)
        cp = Checkpoint(repo, "fixture")
        original_run = repo.run

        def run(*args, **kwargs):
            result = original_run(*args, **kwargs)
            if args[0] == "commit":
                git(self.root, "add", "--", "unrelated.md")
            return result

        with cp.locked(), patch.object(repo, "run", side_effect=run):
            with self.assertRaises(Hold) as raised:
                cp.commit(self.selection([self.worktree_field("editorial.md")]), "candidate", kind="source")
            self.assertEqual(raised.exception.result["code"], "index_changed")
        self.assertEqual(self.base, oid(self.root))
        self.assertEqual(b"Contemporary stage\n", git(self.root, "show", ":unrelated.md"))
        self.assertEqual("index_changed", self.begin()["code"])
        self.assertIsNotNone(self.call("status")["git_transaction"]["candidate"])

    def test_compare_and_swap_does_not_overwrite_a_ref_race(self):
        self.begin()
        self.write("editorial.md", "Selected postimage\n")
        before = (self.root / ".git/index").read_bytes()
        repo = Repository(self.root)
        cp = Checkpoint(repo, "fixture")
        raced = git(self.root, "commit-tree", oid(self.root, "HEAD^{tree}"), "-p", self.base,
                    data=b"Racing commit\n").decode().strip()
        original_run = repo.run

        def run(*args, **kwargs):
            if args[0] == "update-ref":
                git(self.root, "update-ref", args[3], raced, self.base)
            return original_run(*args, **kwargs)

        with cp.locked(), patch.object(repo, "run", side_effect=run):
            with self.assertRaises(Hold):
                cp.commit(self.selection([self.worktree_field("editorial.md")]), "candidate", kind="source")
        self.assertEqual(raced, oid(self.root))
        self.assertEqual(before, (self.root / ".git/index").read_bytes())

    def test_merge_ancestry_catchup_and_fake_followup_trailer(self):
        git(self.root, "switch", "-c", "codex/fixture-side")
        side = self.direct_commit("side.md", "Independent side branch\n")
        git(self.root, "switch", "main")
        self.write("editorial.md", "Main branch change\n")
        git(self.root, "add", "--", "editorial.md")
        git(self.root, "commit", "-m", f"False link\n\nProject-Knowledge-Source: {side}")
        main = oid(self.root)
        git(self.root, "merge", "--no-ff", "-m", "Review the merge", "codex/fixture-side")
        merge = oid(self.root)
        found = self.begin()
        self.assertEqual({side, main, merge}, {r["source"] for r in found["sources"]})
        for _ in range(2):
            reserved, actor = self.start_review()
            self.assertEqual(self.deliver(reserved, actor)["status"], "complete")
        reserved, actor = self.start_review(merge)
        self.assertEqual({main, side}, {d["parent"] for d in reserved["packet"]["differences"]})
        self.assertEqual(self.deliver(reserved, actor)["status"], "complete")
        self.assertEqual(self.call("next-review")["status"], "no_review_needed")

    def test_native_lease_and_delivery_require_exact_decision_binding(self):
        source = self.direct_commit("editorial.md", "Editorial correction\n")
        self.begin()
        reserved, actor = self.start_review(source)
        repeated = self.call("next-review", status="review_running")
        self.assertEqual(reserved["token"], repeated["token"])
        self.assertEqual(self.deliver(reserved, actor, bind=False)["code"], "review_delivery_unbound")
        self.assertEqual(self.deliver(reserved, actor)["status"], "complete")
        self.assertEqual(oid(self.root), source)
        self.assertEqual(self.call("push")["code"], "push_not_requested")

    def test_current_role_change_holds_the_review_continuation(self):
        self.direct_commit("editorial.md", "A source change\n")
        self.begin()
        reserved, actor = self.start_review()
        self.write(ROLE_FILES[0], "# A different role artifact\n")
        self.assertEqual(self.deliver(reserved, actor)["code"], "review_stale")

    def test_empty_stage_catches_an_existing_terminal_commit(self):
        self.assertEqual(self.begin()["sources"], [])
        source = self.direct_commit("editorial.md", "Committed independently\n")
        empty = self.selection([])
        result = self.begin(selection=empty)
        self.assertIsNone(result["source_commit"])
        self.assertEqual([source], [r["source"] for r in result["sources"]])
        self.assertEqual(oid(self.root), source)

    def bare_remote(self, name="origin"):
        remote = self.folder / f"{name}.git"
        remote.mkdir()
        git(remote, "init", "--bare", "--initial-branch=main")
        git(self.root, "remote", "add", name, str(remote))
        return remote

    @unittest.skipUnless(shutil.which("git-lfs"), "Git LFS must be present for the actual hook test")
    def test_local_bare_lfs_reject_and_retry_preserves_verified_source(self):
        remote = self.bare_remote()
        git(self.root, "lfs", "install", "--local")
        hook = self.root / ".git/hooks/pre-push"
        self.assertIn(b"git lfs pre-push", hook.read_bytes())
        git(self.root, "push", "origin", f"{self.base}:refs/heads/main/guard")
        self.write(".gitattributes", "*.lfs filter=lfs diff=lfs merge=lfs -text\n")
        self.write("asset.lfs", b"Git LFS fixture bytes\n")
        request = self.selection([self.worktree_field("asset.lfs", "100644"),
                                  self.worktree_field(".gitattributes", "100644")])
        began = self.begin(remote=True, selection=request)
        source = began["source_commit"]["source"]
        self.assertEqual(self.call("push")["code"], "push_review_pending")
        reserved, actor = self.start_review(source)
        self.assertEqual(self.deliver(reserved, actor)["status"], "complete")
        index_after_source = (self.root / ".git/index").read_bytes()
        rejected = self.call("push", status="pending")
        self.assertEqual(rejected.get("code"), "push_rejected", rejected)
        self.assertIsNone(rejected["observed_commit"])
        self.assertEqual(oid(self.root), source)
        self.assertEqual((self.root / ".git/index").read_bytes(), index_after_source)
        git(remote, "update-ref", "-d", "refs/heads/main/guard", self.base)
        delivered = self.call("push", status="delivered")
        self.assertEqual(delivered["observed_commit"], oid(remote))
        self.assertEqual(delivered["observed_commit"], source)
        raw = (self.root / "asset.lfs").read_bytes()
        lfs_id = hashlib.sha256(raw).hexdigest()
        self.assertIn(lfs_id.encode(), git(remote, "show", "HEAD:asset.lfs"))
        self.assertEqual(raw, (remote / "lfs/objects" / lfs_id[:2] / lfs_id[2:4] / lfs_id).read_bytes())
        self.assertEqual(self.call("push")["outgoing"], [])
        self.assertEqual(b"1\n", git(self.root, "rev-list", "--count", self.base + "..HEAD"))

    def test_push_keeps_the_resolved_endpoint_after_remote_name_changes(self):
        first = self.bare_remote()
        second = self.bare_remote("other")
        git(self.root, "push", "origin", f"{self.base}:refs/heads/main")
        git(self.root, "push", "other", f"{self.base}:refs/heads/main")
        source = self.direct_commit("editorial.md", "Scoped result\n")
        self.begin(remote=True)
        reserved, actor = self.start_review(source)
        self.assertEqual(self.deliver(reserved, actor)["status"], "complete")
        cp = Checkpoint(Repository(self.root), "fixture")
        calls = 0

        def change_remote(repo, endpoint, ref):
            nonlocal calls
            observed = observe_destination(repo, endpoint, ref)
            calls += 1
            if calls == 1:
                git(self.root, "remote", "set-url", "origin", str(second))
            return observed

        with cp.locked(), patch("project_commit_flow.observe_destination", side_effect=change_remote):
            self.assertEqual(push(cp)["observed_commit"], source)
        self.assertEqual(oid(first), source)
        self.assertEqual(oid(second), self.base)

    def test_push_suppresses_second_push_only_rewrite(self):
        selected = self.bare_remote()
        redirected = self.bare_remote("redirected")
        git(self.root, "push", "origin", f"{self.base}:refs/heads/main")
        git(self.root, "push", "redirected", f"{self.base}:refs/heads/main")
        hint = str(self.folder / "logical.git")
        git(self.root, "remote", "set-url", "origin", hint)
        git(self.root, "config", f"url.{selected}.pushInsteadOf", hint)
        git(self.root, "config", f"url.{redirected}.pushInsteadOf", str(selected))
        self.assertEqual(git(self.root, "remote", "get-url", "--push", "origin").decode().strip(), str(selected))
        source = self.direct_commit("editorial.md", "Deliver only to the selected endpoint.\n")
        self.begin(remote=True)
        reserved, actor = self.start_review(source)
        self.assertEqual(self.deliver(reserved, actor)["status"], "complete")
        fetch_rewrite = f"url.{redirected}.insteadOf"
        git(self.root, "config", fetch_rewrite, str(selected))
        existing_config = self.root / ".git/config"
        config_before = existing_config.read_bytes()
        held = self.call("push")
        self.assertEqual(held.get("code"), "push_readback_pending", held)
        self.assertEqual(held.get("cause"), "remote_rewrite", held)
        self.assertEqual((oid(selected), oid(redirected)), (self.base, self.base))
        self.assertEqual(existing_config.read_bytes(), config_before)
        git(self.root, "config", "--unset", fetch_rewrite)
        config_before = existing_config.read_bytes()
        result = self.call("push")
        observed = {
            "selected_ref": oid(selected), "other_ref": oid(redirected), "unchanged_other": self.base,
            "reviewed": source, "status": result["status"], "result_code": result.get("code"),
            "fetch_rewrite_hold": held["cause"],
            "unchanged_git_config": existing_config.read_bytes() == config_before,
        }
        print(json.dumps(observed, sort_keys=True), flush=True)
        self.assertEqual(result["status"], "delivered", observed)
        self.assertEqual(result["observed_commit"], observed["selected_ref"])
        self.assertEqual(observed["selected_ref"], source, observed)
        self.assertEqual(observed["other_ref"], self.base, observed)
        self.assertTrue(observed["unchanged_git_config"], observed)

    @unittest.skipUnless(shutil.which("git-lfs"), "Git LFS must be present for the actual hook test")
    def test_push_preserves_named_receivepack_and_lfs_urls(self):
        selected = self.bare_remote()
        lfs_store = self.bare_remote("lfs-store")
        git(self.root, "lfs", "install", "--local")
        hook = self.root / ".git/hooks/pre-push"
        hook_before = hook.read_bytes()
        self.assertIn(b"git lfs pre-push", hook_before)

        git(self.root, "config", "remote.origin.receivepack", str(self.folder / "fixture-absent-receive-pack"))
        git(self.root, "config", "remote.origin.lfspushurl", lfs_store.as_uri())
        self.write(".lfsconfig", f'[remote "origin"]\n  lfsurl = {selected.as_uri()}\n')
        self.write(".gitattributes", "*.lfs filter=lfs diff=lfs merge=lfs -text\n")
        self.write("asset.lfs", b"Explicit named LFS push endpoint\n")
        request = self.selection([self.worktree_field("asset.lfs", "100644"),
                                  self.worktree_field(".gitattributes", "100644"),
                                  self.worktree_field(".lfsconfig", "100644")])
        source = self.begin(remote=True, selection=request)["source_commit"]["source"]
        reserved, actor = self.start_review(source)
        self.assertEqual(self.deliver(reserved, actor)["status"], "complete")
        config = self.root / ".git/config"
        config_before = config.read_bytes()
        rejected = self.call("push")
        self.assertEqual(rejected.get("code"), "push_rejected", rejected)
        self.assertIsNone(rejected["observed_commit"])
        self.assertEqual(config.read_bytes(), config_before)
        self.assertEqual(oid(self.root), source)

        git(self.root, "config", "--unset", "remote.origin.receivepack")
        config_before = config.read_bytes()
        result = self.call("push", status="delivered")
        self.assertEqual(result["observed_commit"], oid(selected))
        first = digest((self.root / "asset.lfs").read_bytes())
        object_name = Path("lfs/objects") / first[:2] / first[2:4] / first
        self.assertTrue((lfs_store / object_name).is_file())
        self.assertFalse((selected / object_name).exists())
        self.assertEqual(config.read_bytes(), config_before)

        git(self.root, "config", "--unset", "remote.origin.lfspushurl")
        file_config = f'[remote "origin"]\n  lfsurl = {lfs_store.as_uri()}\n'
        self.write(".lfsconfig", file_config)
        self.write("asset.lfs", b"Selected LFS endpoint from the tracked-config name\n")
        request = self.selection([self.worktree_field("asset.lfs"), self.worktree_field(".lfsconfig")])
        next_source = self.begin(remote=True, selection=request)["source_commit"]["source"]
        reserved, actor = self.start_review(next_source)
        self.assertEqual(self.deliver(reserved, actor)["status"], "complete")
        self.assertEqual(self.call("push", status="delivered")["observed_commit"], oid(selected))
        second = digest((self.root / "asset.lfs").read_bytes())
        object_name = Path("lfs/objects") / second[:2] / second[2:4] / second
        self.assertTrue((lfs_store / object_name).is_file())
        self.assertFalse((selected / object_name).exists())
        self.assertEqual(hook.read_bytes(), hook_before)
        print(json.dumps({"configured_receivepack_rejected": rejected["code"], "retry_ref": source,
                          "lfs_push_override_object": first, "tracked_lfs_url_object": second,
                          "selected_ref": oid(selected), "ordinary_hook_unchanged": True}, sort_keys=True),
              flush=True)


    def test_adjacent_admission_and_publication_preimages_compose(self):
        a, b, c = [digest(s.encode()) for s in ("config before", "empty", "published")]
        self.assertEqual(collect_changes({"actions": {
            "subject/admission": {"status": "complete", "sequence": 1, "changes": {"graph": [None, b], "config": [a, b]}},
            "subject/ontology": {"status": "complete", "sequence": 2, "changes": {"graph": [b, c]}},
        }}), {"graph": [None, c], "config": [a, b]})
        with self.assertRaises(Hold):
            collect_changes({"actions": {
                "subject/admission": {"status": "complete", "sequence": 1, "changes": {"graph": [None, b]}},
                "subject/ontology": {"status": "complete", "sequence": 2, "changes": {"graph": [a, c]}},
            }})

    def load_owners(self):
        def load(name, path):
            spec = importlib.util.spec_from_file_location(name, path)
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            return module

        source = OWNER_SOURCE / ".agents/skills"
        memory = load("project_commit_memory_fixture", source / "memory/tests/test_core.py")
        ontology = load("project_commit_ontology_fixture", source / "ontology/tests/support.py")
        memory.build_project(self.root, project_id="fixture")
        ontology.make_project(self.root, project_id="fixture")
        project = json.loads((self.root / "ontology.yaml").read_bytes())["project"]
        self.write("project.json", json.dumps({"project_id": project["id"],
                                              "project_name": project["name"], "purpose": project["purpose"]}))
        config = json.loads((self.root / "memory.yaml").read_bytes())
        for proof in config["publication"]["director"]["authority"]:
            proof["sha256"] = digest((self.root / proof["path"]).read_bytes())
        self.write("memory.yaml", memory.json_bytes(config))
        ontology.bind_director(self.root)
        for name in ("memory", "ontology"):
            shutil.copytree(source / name / "scripts", self.root / ".agents/skills" / name / "scripts",
                            ignore=shutil.ignore_patterns("__pycache__"))
        generated = self.owner_call("ontology", "build-wiki")
        self.assertEqual(generated["status"], "complete")
        git(self.root, "add", "--all")
        git(self.root, "commit", "-m", "installed owner fixture baseline")
        self.base = oid(self.root)
        return memory, ontology

    def owner_call(self, name, *args):
        script = self.root / ".agents/skills" / name / "scripts" / (name + ".py")
        result = subprocess.run([sys.executable, "-B", str(script), "--project-root", str(self.root), *args],
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        return json.loads(result.stdout)

    def article_policy_fixture(self):
        from datetime import datetime, timedelta, timezone
        from project_commit_article_operations import GRAPH_ROOT, OPERATIONS

        _, ontology = self.load_owners()
        now = datetime.now(timezone.utc)
        authority = {"schema_version": 1, "project_id": "fixture", "project_root": str(self.root),
                     "actor_id": "/root", "actor_kind": "director", "task": None,
                     "observed_at": now.isoformat(), "expires_at": (now + timedelta(minutes=4)).isoformat(),
                     "native_receipt": {"tool": "collaboration.list_agents", "result": {
                         "agents": [{"agent_name": "/root", "agent_status": "running"}]}}}
        self.write("fixture-article-authority.json", json.dumps(authority))
        policy = {"schema_version": 1, "enabled": True, "project_id": "fixture", "project_root": str(self.root),
                  "acceptance_routes": ["standalone-v1"], "source_prefix": "Research/Problems/",
                  "graph_root": GRAPH_ROOT, "operations": OPERATIONS}
        policy_bytes = json.dumps(policy, sort_keys=True).encode()
        self.write("fixture-article-policy.json", policy_bytes)
        approval = {"schema_version": 1, "operation": "adopt-article-publication", "project_id": "fixture",
                    "project_root": str(self.root), "policy_sha256": digest(policy_bytes),
                    "authority_note": "Separately approved deterministic fixture."}
        args = self.article_policy_args(approval)
        self.call("article-policy-adopt", "--policy", args.policy, "--approval", args.approval,
                  "--approval-sha256", args.approval_sha256, "--authority", args.authority, status="adopted")
        return ontology, approval

    def article_policy_args(self, approval, name="fixture-article-approval.json"):
        content = json.dumps(approval, sort_keys=True).encode()
        self.write(name, content)
        return SimpleNamespace(policy="fixture-article-policy.json", approval=name,
                               approval_sha256=digest(content), authority="fixture-article-authority.json")

    @unittest.skipUnless(OWNERS_AVAILABLE, "Run with the installed project owner packages")
    def test_article_policy_binding_renewal_recovers_same_policy_and_preserves_pending_work(self):
        from project_commit_article_operations import ADOPTION, POLICY, WIKI_INTENT, adopt, adopted, atomic_write

        ontology, approval = self.article_policy_fixture()
        original_policy = (self.root / POLICY).read_bytes()
        original_adoption = (self.root / ADOPTION).read_bytes()
        expected = {**approval, "previous_policy_sha256": digest(original_policy),
                    "previous_adoption_sha256": digest(original_adoption)}
        arguments = self.article_policy_args(expected, name="fixture-article-successor.json")
        self.write("AGENTS.md", "# Reviewed current fixture governance\n")
        ontology.bind_director(self.root)
        original_wiki_intent = b"retained fixture publication work\n"
        self.write(WIKI_INTENT, original_wiki_intent)
        cp = Checkpoint(Repository(self.root), "fixture")
        retained_review = {"packet": {"worktree": str(cp.repo.git_dir)}, "article_publication": {
            "state": "due", "intent": {"identity": {"policy_sha256": digest(original_policy)}}}}

        def interrupt(root, path, content, previous):
            atomic_write(root, path, content, previous)
            if path == ADOPTION:
                raise InterruptedError("Interrupted exact receipt replacement.")

        with cp.locked():
            cp.state["reviews"]["retained-fixture-review"] = retained_review
            cp.save()
            with self.assertRaises(Hold) as old_binding:
                adopted(cp)
            self.assertEqual(old_binding.exception.result["code"], "article_policy_unadopted")
            with patch.object(cp, "goal_intent", {"fixture": "delegated adoption"}):
                with self.assertRaises(Hold) as delegated:
                    adopt(cp, arguments)
            self.assertEqual(delegated.exception.result["code"], "article_policy_conflict")
            with patch("project_commit_article_operations.atomic_write", side_effect=interrupt):
                with self.assertRaises(InterruptedError):
                    adopt(cp, arguments)

        self.assertEqual((self.root / POLICY).read_bytes(), original_policy)
        recorded = cp.directory / "article-adoption-history" / f"{digest(original_adoption)}.json"
        self.assertEqual(recorded.read_bytes(), original_adoption)
        with cp.locked():
            with self.assertRaises(Hold) as staged:
                adopted(cp)
            self.assertEqual(staged.exception.result["code"], "article_policy_adoption_pending")
            stale = self.article_policy_args({**expected, "previous_adoption_sha256": "0" * 64},
                                             name="fixture-article-stale.json")
            with self.assertRaises(Hold) as held:
                adopt(cp, stale)
            self.assertEqual(held.exception.result["code"], "article_policy_conflict")
            result = adopt(cp, arguments)
            self.assertEqual(adopt(cp, arguments), result)
            self.assertEqual(adopted(cp)[1], digest(original_policy))
            self.assertEqual(cp.state["reviews"]["retained-fixture-review"], retained_review)
            self.assertNotIn(str(self.root), cp.state["article_policy_intents"])
            recorded.write_bytes(original_adoption + b" ")
            with self.assertRaises(Hold) as altered:
                adopt(cp, arguments)
            self.assertEqual(altered.exception.result["code"], "article_policy_conflict")
            recorded.write_bytes(original_adoption)
        self.assertEqual((self.root / POLICY).read_bytes(), original_policy)
        self.assertEqual((self.root / WIKI_INTENT).read_bytes(), original_wiki_intent)
        self.assertEqual(recorded.read_bytes(), original_adoption)

    @unittest.skipUnless(OWNERS_AVAILABLE, "Run with the installed project owner packages")
    def test_article_policy_binding_renewal_cannot_change_director_scope(self):
        from project_commit_article_operations import ADOPTION, POLICY, adopt

        _, approval = self.article_policy_fixture()
        original_policy = (self.root / POLICY).read_bytes()
        original_adoption = (self.root / ADOPTION).read_bytes()
        arguments = self.article_policy_args({
            **approval, "previous_policy_sha256": digest(original_policy),
            "previous_adoption_sha256": digest(original_adoption)},
            name="fixture-article-out-of-scope.json")
        config = json.loads((self.root / "ontology.yaml").read_bytes())
        config["publication"]["binding"]["scope"].append("Unrelated")
        self.write("ontology.yaml", json.dumps(config))
        cp = Checkpoint(Repository(self.root), "fixture")
        with cp.locked():
            with self.assertRaises(Hold) as held:
                adopt(cp, arguments)
            self.assertEqual(held.exception.result["code"], "article_policy_conflict")
            self.assertNotIn(str(self.root), cp.state.get("article_policy_intents", {}))
        self.assertEqual((self.root / POLICY).read_bytes(), original_policy)
        self.assertEqual((self.root / ADOPTION).read_bytes(), original_adoption)
        self.assertFalse((cp.directory / "article-adoption-history").exists())

    def memory_subject(self, source, path, decision, **extra):
        return {"id": "local-design", "scope": "Selected fixture design implication", "paths": [path],
                "evidence": [self.file_ref(source, path, "line:2")],
                "memory": {"decision": decision, "reason": "Exact durable design evidence.", **extra},
                "ontology": {"decision": "none", "reason": "No semantic graph change is needed."},
                "wiki": {"decision": "none", "reason": "Generator inputs remain current."}}

    @unittest.skipUnless(OWNERS_AVAILABLE, "Run with the installed project owner packages")
    def test_real_memory_publication_reuse_and_portable_followup(self):
        memory, _ = self.load_owners()
        self.write("ONTOLOGY/WIKI/untouched.md", "Unrelated local wiki note.\n")
        path = "docs/design.md"
        source = self.direct_commit(path, "# Approved design\nUse scoped project records from current evidence.\n")
        self.begin()
        reserved, actor = self.start_review(source)
        subject = self.memory_subject(source, path, "publish", trigger="decision-recorded")
        self.assertEqual(self.deliver(reserved, actor, subjects=[subject])["pending"][0]["code"], "memory_owner_pending")
        note = memory.make_record(self.root)
        payload = memory.make_payload(self.root, note)
        grant = memory.make_grant(self.root, payload)
        payload_path = "control_records/commit-fixture-memory.json"
        self.write(payload_path, memory.json_bytes(payload))
        action = self.json_file("memory-action.json", {"kind": "memory", "subject": subject["id"],
                                "payload": payload_path, "grant_file": grant, "actor": "/root",
                                "trigger": "decision-recorded"})
        wiki_path = ".sys4ai/ontology/manifests/build-wiki.json"
        wiki_before = (self.root / wiki_path).read_bytes()
        result = self.call("advance", source, "--action", action, status="complete")
        followup = result["completion"]["followup"]
        self.assertEqual(oid(self.root), followup)
        self.assertEqual(wiki_before, (self.root / wiki_path).read_bytes())
        self.assertEqual((self.root / "ONTOLOGY/WIKI/untouched.md").read_text(), "Unrelated local wiki note.\n")
        self.assertNotIn(b"untouched.md", git(self.root, "diff", "--name-only", source, followup))
        self.assertNotIn(b"grant", git(self.root, "diff", "--name-only", source, followup))
        note_path = payload["changes"][0]["path"]
        note_sha = payload["changes"][0]["reviewed_record_sha256"]
        self.assertEqual(digest(git(self.root, "show", f"{followup}:{note_path}")), note_sha)
        self.assertEqual(self.call("advance", source)["completion"], result["completion"])
        journal = self.root / f".sys4ai/memory/maintenance/transactions/{payload['operation_id']}.json"
        verified_journal = journal.read_bytes()
        remote = self.bare_remote()
        self.assertIsNone(self.begin(remote=True, selection=self.call("lean-selection"))["source_commit"])
        self.assertEqual(self.call("next-review")["status"], "no_review_needed")
        self.assertEqual(self.call("advance", source)["actions"], result["actions"])
        self.assertEqual(self.call("push", status="delivered")["observed_commit"], followup)
        self.assertEqual(oid(remote, "refs/heads/main"), followup)
        self.assertEqual((self.root / wiki_path).read_bytes(), wiki_before)
        self.assertEqual(journal.read_bytes(), verified_journal)

        clone = self.folder / "fresh"
        git(self.folder, "clone", "--no-local", str(self.root), str(clone))
        self.assertFalse((clone / ".git/sys4ai-project-commit").exists())
        author = self.root
        self.root = clone
        try:
            result = self.begin()
            self.assertEqual([source], [row["source"] for row in result["sources"]])
            git(clone, "config", "user.name", "Fixture reader")
            git(clone, "config", "user.email", "reader@example.invalid")
            git(clone, "switch", "-c", "main-copy", source)
            git(clone, "cherry-pick", "--no-commit", followup)
            self.write("review-escape.md", "Extra change outside the exact portable proof.\n")
            git(clone, "add", "--", "review-escape.md")
            git(clone, "commit", "-m", f"Copied proof with extra change\n\nProject-Knowledge-Source: {source}")
            tampered = oid(clone)
            self.assertIn(tampered, {item["source"] for item in self.begin()["sources"]})
        finally:
            self.root = author

        second = self.direct_commit("editorial.md", "Clarify the same accepted design.\n")
        self.begin()
        reserved, actor = self.start_review(second)
        reuse = self.memory_subject(second, "editorial.md", "reuse", note=note_path, sha256=note_sha,
                                    id=note["metadata"]["id"], journal=f".sys4ai/memory/maintenance/transactions/{payload['operation_id']}.json")
        reuse["evidence"] = [self.file_ref(second, "editorial.md")]
        result = self.deliver(reserved, actor, subjects=[reuse])
        self.assertEqual(result["status"], "complete", result)
        self.assertIsNone(result["completion"]["followup"])
        self.assertEqual(result["actions"]["local-design/memory"]["result"]["note_id"], note["metadata"]["id"])
        self.assertEqual(oid(self.root), second)

    @unittest.skipUnless(OWNERS_AVAILABLE, "Run with the installed project owner packages")
    def test_real_capture_opt_out_keeps_manual_save_available(self):
        memory, _ = self.load_owners()
        prior = self.owner_call("memory", "capture-status")
        self.owner_call("memory", "set-capture", "off", "--expected-config-sha256", prior["config_sha256"])
        path = "docs/design.md"
        source = self.direct_commit(path, "# Revised approved design\nUse the current bounded records.\n")
        self.begin()
        reserved, actor = self.start_review(source)
        subject = self.memory_subject(source, path, "publish", trigger="decision-recorded")
        result = self.deliver(reserved, actor, subjects=[subject])
        self.assertEqual(result["status"], "complete", result)
        self.assertIsNone(result["completion"]["followup"])
        self.assertFalse((self.root / ".sys4ai/memory/maintenance/transactions").exists())
        payload = memory.make_payload(self.root, memory.make_record(self.root))
        grant = memory.make_grant(self.root, payload)
        path = "control_records/commit-fixture-memory.json"
        self.write(path, memory.json_bytes(payload))
        result = self.owner_call("memory", "publish", path, "--grant-file", grant, "--actor", "/root")
        self.assertEqual(result["state"], "complete")
        self.assertEqual(oid(self.root), source)
        self.assertFalse(self.owner_call("memory", "capture-status")["automatic_capture"])

    @unittest.skipUnless(OWNERS_AVAILABLE, "Run with the installed project owner packages")
    def test_real_admission_ontology_receipt_and_interrupted_wiki(self):
        _, ontology = self.load_owners()
        path = "docs/knowledge.md"
        self.write(path, "# Scope\nA local fixture supports a bounded glossary claim.\n")
        git(self.root, "add", "--", path)
        git(self.root, "commit", "-m", "New primary evidence")
        source = oid(self.root)
        self.begin()
        reserved, actor = self.start_review(source)
        evidence = self.file_ref(source, path, "lines:1-2")
        key = ontology.project_id("readback-record", "fixture")
        subject = {"id": "new-claim", "scope": "Bounded fixture glossary", "paths": [path], "evidence": [evidence],
                   "memory": {"decision": "none", "reason": "The source only updates operational glossary."},
                   "ontology": {"decision": "publish", "reason": "New verified glossary entry.", "question": "What is the approved glossary entry?",
                                "affected_ids": [key], "sources": [evidence]},
                   "wiki": {"decision": "refresh", "reason": "A new graph entry needs its reader page.",
                            "expect": [{"id": key, "contains": ["Evidence limits apply."]}]}}
        queued = self.deliver(reserved, actor, subjects=[subject])
        self.assertEqual(queued["pending"][0]["code"], "source_admission_pending", queued)
        module = "ONTOLOGY/modules/project/readback.jsonld"
        config_path = self.root / "ontology.yaml"
        config_before = digest(config_path.read_bytes())
        config = json.loads(config_path.read_bytes())
        config["source_allowlist"].append(path)
        config["project_files"].append(module)
        ontology.write_json(config_path, config)
        ontology.write_json(self.root / module, {"@context": config["context"]["path"], "@graph": []})
        changes = [
            {"path": "ontology.yaml", "before_sha256": config_before, "sha256": digest(config_path.read_bytes())},
            {"path": module, "before_sha256": None, "sha256": digest((self.root / module).read_bytes())},
        ]
        owner_evidence = self.owner_call("ontology", "health", "--scope", "canonical")
        self.assertTrue(owner_evidence["canonical_ready"])
        owner_path = "control_records/fixture-source-setup.json"
        ontology.write_json(self.root / owner_path, owner_evidence)
        config_receipt = "control_records/fixture-admission.json"
        ontology.write_json(self.root / config_receipt, {
            "schema_version": 1, "kind": "project-commit-source-admission", "project_id": "fixture",
            "source": source, "packet_sha256": reserved["packet_sha256"], "sources": [evidence], "changes": changes,
            "owner": {"actor": "/root", "kind": "director", "operation_id": "fixture-source-admission",
                      "evidence": {"path": owner_path, "sha256": digest((self.root / owner_path).read_bytes())}},
        })
        admission = self.json_file("admission.json", {"kind": "admission", "subject": subject["id"], "changes": changes,
                                   "owner_receipt": config_receipt, "owner_receipt_sha256": digest((self.root / config_receipt).read_bytes())})
        pending = self.call("advance", source, "--action", admission, status="pending")
        self.assertEqual(pending["pending"][0]["code"], "ontology_owner_pending", pending)
        actual = ontology.record("readback-record", identity="fixture", scope_note="Evidence limits apply.",
                                 sources=[{k: evidence[k] for k in ("path", "sha256", "locator")}])
        payload = ontology.proposal(self.root, [actual], operation_id="ONTOP-commit-fixture-readback")
        payload["changes"][0].update(path=module, expected_sha256=digest((self.root / module).read_bytes()))
        grant = ontology.grant(self.root, payload)
        payload_path, grant_path = "control_records/fixture-proposal.json", "control_records/fixture-grant.json"
        ontology.write_json(self.root / payload_path, payload)
        ontology.write_json(self.root / grant_path, grant)
        preview = grant["preview_sha256"]
        receipt = self.owner_call("ontology", "publish", payload_path, "--grant-file", grant_path, "--expected-preview-sha256", preview)
        self.assertEqual(receipt["status"], "complete")
        action = self.json_file("ontology-action.json", {"kind": "ontology-receipt", "subject": subject["id"],
                                                       "operation_id": payload["operation_id"], "preview_sha256": preview})
        wiki = self.root / "ONTOLOGY/WIKI/INDEX.md"
        wiki_original = wiki.read_bytes()
        wiki.write_bytes(b"Hand-edited generated page.\n")
        held = self.call("advance", source, "--action", action, status="pending")
        self.assertEqual(held["pending"][-1]["owner_code"], "generated_conflict", held)
        self.assertEqual(wiki.read_bytes(), b"Hand-edited generated page.\n")
        self.assertEqual(oid(self.root), source)
        receipt_path = self.root / f"control_records/ontology/receipts/{payload['operation_id']}.json"
        sealed_receipt = receipt_path.read_bytes()
        wiki.write_bytes(wiki_original)
        complete = self.call("advance", source, status="complete")
        self.assertEqual(complete["actions"]["new-claim/ontology"]["result"]["compile_reused"], True)
        self.assertEqual(complete["actions"]["products/build-wiki"]["result"]["disposition"], "rebuilt")
        self.assertEqual(receipt_path.read_bytes(), sealed_receipt)
        self.assertEqual(git(self.root, "show", f"HEAD:{module}"), payload["changes"][0]["content"].encode())
        self.assertEqual(b"1\n", git(self.root, "rev-list", "--count", f"{source}..HEAD"))
        self.assertEqual(self.call("next-review")["status"], "no_review_needed")
        followup = oid(self.root)
        wiki_manifest = self.root / ".sys4ai/ontology/manifests/build-wiki.json"
        verified_manifest = wiki_manifest.read_bytes()
        remote = self.bare_remote()
        self.assertIsNone(self.begin(remote=True, selection=self.call("lean-selection"))["source_commit"])
        self.assertEqual(self.call("next-review")["status"], "no_review_needed")
        self.assertEqual(self.call("advance", source)["actions"], complete["actions"])
        self.assertEqual(self.call("push", status="delivered")["observed_commit"], followup)
        self.assertEqual(oid(remote, "refs/heads/main"), followup)
        self.assertEqual(wiki_manifest.read_bytes(), verified_manifest)
        self.assertEqual(receipt_path.read_bytes(), sealed_receipt)


    @unittest.skipUnless(OWNERS_AVAILABLE, "Run with the installed project owner packages")
    def test_real_generator_only_refresh_leaves_science_and_memory_unwritten(self):
        self.load_owners()
        remote = self.bare_remote()
        helper = ".agents/skills/ontology/scripts/ontology_wiki.py"
        source = self.direct_commit(helper, (self.root / helper).read_bytes() + b"\n# Generator fixture version.\n")
        status = self.owner_call("ontology", "health", "--scope", "canonical")
        self.assertEqual(status["generated"]["build-wiki"]["status"], "stale")
        self.begin(remote=True, selection=self.call("lean-selection"))
        self.assertEqual(self.call("push", status="pending")["code"], "push_review_pending")
        reserved, actor = self.start_review(source)
        subject = {"id": "generator", "scope": "Generator input version", "paths": [helper],
                   "evidence": [],
                   "memory": {"decision": "none", "reason": "Implementation wording has no durable finding."},
                   "ontology": {"decision": "none", "reason": "Canonical meanings did not change."},
                   "wiki": {"decision": "refresh", "reason": "The wiki manifest binds earlier helper bytes."}}
        result = self.deliver(reserved, actor, subjects=[subject])
        self.assertEqual(result["status"], "complete", result)
        self.assertEqual(result["actions"]["products/build-wiki"]["result"]["disposition"], "rebuilt")
        paths = git(self.root, "diff", "--name-only", source, "HEAD").decode().splitlines()
        self.assertIn(".sys4ai/ontology/manifests/build-wiki.json", paths)
        self.assertTrue(all(p.startswith((".sys4ai/ontology/manifests/", "ONTOLOGY/WIKI/",
                                          "control_records/project-commit/followups/"))
                            for p in paths))
        self.assertEqual(self.call("next-review")["status"], "no_review_needed")
        self.assertEqual(self.call("push", status="delivered")["observed_commit"], oid(self.root))
        self.assertEqual(oid(remote, "refs/heads/main"), oid(self.root))

    @unittest.skipUnless(OWNERS_AVAILABLE, "Run with the installed project owner packages")
    def test_real_memory_correction_binds_the_predecessor(self):
        memory, _ = self.load_owners()
        old = memory.make_record(self.root)
        initial = memory.make_payload(self.root, old)
        grant = memory.make_grant(self.root, initial, suffix="original-grant")
        payload_path = "control_records/fixture-original-memory.json"
        self.write(payload_path, memory.json_bytes(initial))
        receipt = self.owner_call("memory", "publish", payload_path, "--grant-file", grant, "--actor", "/root")
        previous = initial["changes"][0]
        git(self.root, "add", "--", previous["path"], receipt["journal_path"])
        git(self.root, "commit", "-m", "Existing durable note")
        self.base = oid(self.root)
        path = "docs/design.md"
        source = self.direct_commit(path, "# Revised design\nThe design now preserves a reviewed exact predecessor.\n")
        self.begin()
        reserved, actor = self.start_review(source)
        subject = self.memory_subject(source, path, "supersede", trigger="decision-recorded",
                                      note=previous["path"], sha256=previous["reviewed_record_sha256"])
        self.assertEqual(self.deliver(reserved, actor, subjects=[subject])["pending"][0]["code"], "memory_owner_pending")
        operation = "MEMOP-project-commit-correction"
        successor = memory.make_record(self.root, record_id="MEM-20260908-FEDC4321", operation_id=operation)
        successor["metadata"]["lifecycle"]["supersedes"] = [old["metadata"]["id"]]
        reason = "Correct the exact predecessor after the revised design."
        successor["metadata"]["lifecycle"]["reason"] = reason
        old["metadata"].update(state="superseded", modified=successor["metadata"]["modified"],
                               publication=successor["metadata"]["publication"])
        old["metadata"]["lifecycle"].update(superseded_by=successor["metadata"]["id"], reason=reason)
        older = memory.make_payload(self.root, old, expected=previous["reviewed_record_sha256"])["changes"]
        newer = memory.make_payload(self.root, successor)["changes"]
        payload = memory.transaction_payload(operation, "supersede", older + newer, reason)
        grant = memory.make_grant(self.root, payload, suffix="corrected-grant")
        payload_path = "control_records/fixture-memory-correction.json"
        self.write(payload_path, memory.json_bytes(payload))
        action = self.json_file("correction-action.json", {"kind": "memory", "subject": subject["id"],
                                "payload": payload_path, "grant_file": grant, "actor": "/root", "trigger": "decision-recorded"})
        result = self.call("advance", source, "--action", action, status="complete")
        self.assertEqual(result["actions"]["local-design/memory"]["result"]["operation_id"], operation)
        reopened_old = self.owner_call("memory", "read", previous["path"])
        reopened_new = self.owner_call("memory", "read", newer[0]["path"])
        self.assertEqual(reopened_old["metadata"]["state"], "superseded")
        self.assertEqual(reopened_new["metadata"]["state"], "active")
        self.assertEqual(reopened_old["metadata"]["lifecycle"]["superseded_by"], reopened_new["metadata"]["id"])
        self.assertIn(reopened_old["metadata"]["id"], reopened_new["metadata"]["lifecycle"]["supersedes"])
        self.assertIn("evidence_changed", [d["code"] for d in reopened_old["diagnostics"]])
        self.assertEqual(self.call("advance", source)["completion"], result["completion"])

    def test_push_lost_acknowledgment_is_resolved_by_real_destination(self):
        remote = self.bare_remote()
        git(self.root, "push", "origin", f"{self.base}:refs/heads/main")
        source = self.direct_commit("editorial.md", "Deliver verified work.\n")
        self.begin(remote=True)
        reserved, actor = self.start_review(source)
        self.assertEqual(self.deliver(reserved, actor)["status"], "complete")
        repo = Repository(self.root)
        cp = Checkpoint(repo, "fixture")
        run = repo.run
        calls = 0

        def disappear(*args, **kwargs):
            nonlocal calls
            result = run(*args, **kwargs)
            if args[0] == "push":
                self.assertEqual(result.returncode, 0)
                calls += 1
                raise Hold("git_timeout", "Fixture lost the acknowledgment after actual delivery.")
            return result

        with cp.locked(), patch.object(repo, "run", side_effect=disappear):
            delivered = push(cp)
        self.assertEqual(delivered["status"], "delivered")
        self.assertEqual(delivered["observed_commit"], source)
        self.assertEqual(oid(remote), source)
        self.assertEqual(self.call("push")["outgoing"], [])
        self.assertEqual(calls, 1)




class ScopedCheckpointTests(unittest.TestCase):
    setUp = CommitTests.setUp
    write = CommitTests.write
    call = CommitTests.call
    bare_remote = CommitTests.bare_remote

    def scoped_call(self, root, *args):
        proc = subprocess.run([sys.executable, "-B", str(ENTRY), "--project-root", str(root), *args],
                              capture_output=True, text=True, timeout=45)
        value = json.loads(proc.stdout)
        self.assertEqual(proc.returncode, value.get("status") == "pending", value)
        return value

    def selection(self, *, root=None, path="editorial.md", text="Scoped exact content.\n"):
        root = root or self.root
        target = root / path
        target.write_text(text)
        branch = git(root, "symbolic-ref", "HEAD").decode().strip()
        value = {"branch": branch, "head": oid(root), "entries": [{"path": path, "from": "worktree",
                    "sha256": digest(target.read_bytes())}]}
        (root / "scoped-selection.json").write_text(json.dumps(value))
        return ("begin", "--mode", "local", "--baseline", self.base,
                "--selection", "scoped-selection.json", "--message", "Selected scoped Git content")

    def linked(self):
        sibling = self.folder / "sibling"
        git(self.root, "worktree", "add", "-q", "-b", "sibling", str(sibling))
        return sibling

    def enrolled(self, *, sibling=None, receiver=None, receiver_command=None):
        from datetime import datetime, timedelta, timezone
        import uuid
        from project_commit_git import encode, git_registration, hooks_profile, node, typed

        root = self.root
        actor = "/root/fixture_checkpoint_director"
        now = datetime.now(timezone.utc)
        self.write("checkpoint-policy.md", "Fixture-only exact Director authority.\n")
        self.write("ontology.yaml", json.dumps({"project": {"id": "fixture"}, "publication": {"enabled": True,
            "binding": {"actor_id": actor, "scope": [], "authority": [{"path": "checkpoint-policy.md",
                        "sha256": digest((root / "checkpoint-policy.md").read_bytes())}]}}}))
        auth = {"schema_version": 1, "project_id": "fixture", "project_root": str(root), "actor_id": actor,
                "actor_kind": "director", "native_receipt": {"tool": "collaboration.list_agents",
                    "result": {"agents": [{"agent_name": actor, "agent_status": "running"}]}},
                "observed_at": now.isoformat(), "expires_at": (now + timedelta(minutes=4)).isoformat(), "task": None}
        raw = encode(auth)
        self.write("checkpoint-authority.json", raw)
        worktrees = [Repository(root)]
        if sibling is not None:
            worktrees.append(Repository(sibling))
        anchor = self.scoped_anchor()
        old = anchor.read_bytes() if anchor.exists() else None
        provider = {file.name: digest(file.read_bytes()) for file in SKILL.glob("project_commit_*.py")}
        receivers = {}
        if receiver is not None:
            hooks = {p.name: {"path": str(p), "sha256": digest(p.read_bytes()), "mode": p.stat().st_mode & 0o777}
                     for p in (receiver / "hooks").glob("*") if p.stat().st_mode & 0o111 and not p.name.endswith(".sample")}
            receivers[digest(os.fsencode(str(receiver)))] = {"path": str(receiver), "node": node(receiver),
                "hooks": hooks, "receivepack": {"path": str(receiver_command), "sha256": digest(receiver_command.read_bytes())}
                if receiver_command else None}
        selection = typed("checkpoint_selection", project="fixture", project_root=str(root), family_id=uuid.uuid4().hex,
            baseline=self.base, legacy_sha256=digest(old), worktrees=[{"worktree_id": uuid.uuid4().hex,
                "registration": git_registration(repo), "hook_profile": {"containment": "process_group",
                "hooks": hooks_profile(repo)}} for repo in worktrees], authority={"path": "checkpoint-authority.json",
                "sha256": digest(raw)}, installed_closure=provider, reader_closure={"goal": "v1-compatible",
                "curator_session": "v1-compatible", "legacy_reader": "canonical-same-path-fence"},
            reconciliation={"active_original_effects": []}, receivers=receivers,
            eligible_routes=["begin", "begin-article", "register-research", "status", "next-review",
                "reviewer-start", "record-review", "advance", "article-policy-adopt", "article-followup",
                "push", "session_article"])
        selected = encode(selection)
        self.write("checkpoint-selection.json", selected)
        return ("checkpoint-adopt", "--selection", "checkpoint-selection.json", "--selection-sha256", digest(selected))

    def begin_scoped(self, root=None, *, push_mode=False):
        args = ("begin", "--mode", "push" if push_mode else "local", "--baseline", self.base)
        if push_mode:
            args += ("--remote", "origin", "--ref", "refs/heads/main")
        return self.scoped_call(root or self.root, *args)

    def scoped_anchor(self):
        return self.root / ".git/sys4ai-project-commit/state.json"

    def test_scoped_public_adoption_keeps_exact_legacy_and_original_path_fence(self):
        sibling = self.linked()
        self.assertEqual(self.begin_scoped()["status"], "ready")
        old = self.scoped_anchor().read_bytes()
        adoption = self.enrolled(sibling=sibling)
        first = self.call(*adoption, status="adopted")
        self.assertEqual(first["legacy"]["sha256"], digest(old))
        self.assertEqual(json.loads(self.scoped_anchor().read_bytes())["schema_version"], 2)
        with self.assertRaises(Hold) as raised:
            Checkpoint(Repository(self.root), "fixture").read_state()
        self.assertEqual(raised.exception.result["code"], "checkpoint_identity")
        archive = self.scoped_anchor().parent / "legacy/v1" / (digest(old) + ".json")
        self.assertEqual(archive.read_bytes(), old)
        self.assertEqual(self.begin_scoped(sibling)["status"], "ready")
        self.assertEqual(self.call(*adoption, status="adopted"), first)
        hidden = self.scoped_anchor().with_name("retained-manifest")
        self.scoped_anchor().rename(hidden)
        try:
            pending = self.begin_scoped()
            self.assertEqual(pending["code"], "checkpoint_identity")
            self.assertFalse(self.scoped_anchor().exists())
        finally:
            hidden.rename(self.scoped_anchor())

    def test_scoped_adoption_holds_active_legacy_review_without_modifying_it(self):
        self.write("editorial.md", "Fixture source pending review.\n")
        git(self.root, "add", "--", "editorial.md")
        git(self.root, "commit", "-qm", "source")
        self.assertEqual(self.begin_scoped()["status"], "ready")
        self.call("next-review", status="review_reserved")
        old = self.scoped_anchor().read_bytes()
        self.assertEqual(self.call(*self.enrolled())["code"], "checkpoint_legacy_review")
        self.assertEqual(self.scoped_anchor().read_bytes(), old)

    def test_scoped_real_hook_crash_retains_lane_and_replays_one_candidate(self):
        import fcntl
        import shlex
        import time
        sibling = self.linked()
        hook_dir = self.root / ".git/hooks"
        hook_dir.mkdir(exist_ok=True)
        started, release = self.folder / "post-commit-running", self.folder / "post-commit-release"
        hook = hook_dir / "post-commit"
        hook.write_text("#!/bin/sh\n"
            "git show HEAD:editorial.md | grep -q 'Selected frozen content' || exit 0\n"
            f"printf '%s' \"$$\" > {shlex.quote(str(started))}\n"
            f"while [ ! -f {shlex.quote(str(release))} ]; do sleep 0.05; done\n")
        hook.chmod(0o755)
        self.call(*self.enrolled(sibling=sibling), status="adopted")
        args = self.selection(text="Selected frozen content.\n")
        original_index = (self.root / ".git/index").read_bytes()
        executable = [sys.executable, "-B", str(ENTRY), "--project-root", str(self.root)]
        with tempfile.TemporaryFile() as log:
            proc = subprocess.Popen([*executable, *args], stdout=log, stderr=log)
            try:
                deadline = time.monotonic() + 12
                while not started.exists() and time.monotonic() < deadline and proc.poll() is None:
                    time.sleep(0.02)
                self.assertTrue(started.exists(), "The real selected post-commit hook did not start.")
                view = json.loads(self.scoped_anchor().read_bytes())
                detached, = self.scoped_anchor().parent.glob("operations/*/commit-*/detached")
                candidate = oid(detached)
                self.assertNotEqual(candidate, self.base)
                with self.scoped_anchor().with_name("lock").open("rb+") as common:
                    fcntl.flock(common, fcntl.LOCK_EX | fcntl.LOCK_NB)
                proc.kill()
                proc.wait(timeout=5)
                self.assertEqual(self.call(*args)["code"], "operation_busy")
                independent = self.selection(root=sibling, text="Unrelated sibling work.\n")
                sibling_commit = self.scoped_call(sibling, *independent)["source_commit"]["source"]
                self.assertNotEqual(sibling_commit, self.base)
                self.assertEqual((self.root / ".git/index").read_bytes(), original_index)
                self.assertEqual(oid(self.root), self.base)
                self.assertGreater(json.loads(self.scoped_anchor().read_bytes())["revision"], view["revision"])
            finally:
                release.touch()
                if proc.poll() is None:
                    proc.kill()
                    proc.wait(timeout=5)
        deadline = time.monotonic() + 8
        while True:
            result = self.call(*args)
            if result.get("code") != "operation_busy" or time.monotonic() > deadline:
                break
            time.sleep(0.05)
        self.assertEqual(result["status"], "ready", result)
        self.assertEqual(result["source_commit"]["source"], candidate)
        self.assertEqual(oid(self.root), candidate)
        self.assertEqual(self.call(*args)["source_commit"]["source"], candidate)
        self.assertEqual(oid(sibling), sibling_commit)
        self.assertEqual(git(self.root, "rev-list", "--count", f"{self.base}..HEAD").strip(), b"1")

    def test_scoped_public_delivery_binds_exact_local_receiver_and_replays(self):
        remote = self.bare_remote()
        self.call(*self.enrolled(receiver=remote), status="adopted")
        self.assertEqual(self.begin_scoped(push_mode=True)["status"], "ready")
        delivered = self.call("push", status="delivered")
        self.assertEqual(delivered["observed_commit"], self.base)
        self.assertEqual(oid(remote), self.base)
        self.assertEqual(self.call("push", status="delivered")["outgoing"], [])

    def test_scoped_simultaneous_disjoint_cas_preserves_both_results(self):
        from concurrent.futures import ThreadPoolExecutor
        sibling = self.linked()
        self.call(*self.enrolled(sibling=sibling), status="adopted")
        first = self.selection(root=self.root, text="Primary disjoint commit.\n")
        second = self.selection(root=sibling, text="Sibling disjoint commit.\n")
        with ThreadPoolExecutor(max_workers=2) as pool:
            left = pool.submit(self.scoped_call, self.root, *first)
            right = pool.submit(self.scoped_call, sibling, *second)
            results = [left.result(), right.result()]
        for result, root in zip(results, (self.root, sibling), strict=True):
            self.assertEqual(result["status"], "ready", result)
            self.assertEqual(result["source_commit"]["source"], oid(root))
            self.assertNotEqual(oid(root), self.base)
        self.assertNotEqual(oid(self.root), oid(sibling))

    def test_scoped_same_path_replacement_does_not_inherit_registration(self):
        sibling = self.linked()
        self.call(*self.enrolled(sibling=sibling), status="adopted")
        self.assertEqual(self.begin_scoped(sibling)["status"], "ready")
        git(self.root, "worktree", "remove", str(sibling))
        git(self.root, "worktree", "add", "-q", str(sibling), "sibling")
        self.assertEqual(self.begin_scoped(sibling)["code"], "worktree_unregistered")

    def transition(self, command, kind, **fields):
        from project_commit_git import encode, typed
        authority = self.root / "checkpoint-authority.json"
        selection = typed(kind, project="fixture", project_root=str(self.root),
            manifest_sha256=digest(self.scoped_anchor().read_bytes()),
            authority={"path": authority.name, "sha256": digest(authority.read_bytes())}, **fields)
        raw = encode(selection)
        name = "checkpoint-transition-" + digest(raw)[:12] + ".json"
        self.write(name, raw)
        return (command, "--selection", name, "--selection-sha256", digest(raw))

    def test_scoped_move_requires_exact_owner_relocation_with_same_nodes(self):
        from project_commit_git import git_registration, hooks_profile
        sibling = self.linked()
        self.call(*self.enrolled(sibling=sibling), status="adopted")
        self.assertEqual(self.begin_scoped(sibling)["status"], "ready")
        before = self.scoped_call(sibling, "status")
        moved = self.folder / "moved-linked"
        git(self.root, "worktree", "move", str(sibling), str(moved))
        self.assertEqual(self.begin_scoped(moved)["code"], "worktree_identity")
        repository = Repository(moved)
        transition = self.transition("checkpoint-relocate", "worktree_relocation",
            worktree_id=before["worktree_id"], registration=git_registration(repository),
            hook_profile={"containment": "process_group", "hooks": hooks_profile(repository)})
        original = self.call(*transition, status="selected")
        self.assertEqual(self.scoped_call(moved, "status")["worktree_id"], before["worktree_id"])
        result = self.scoped_call(moved, *self.selection(root=moved))
        self.assertEqual(result["status"], "ready", result)
        self.assertEqual(self.call(*transition, status="selected"), original)
        self.assertEqual(oid(self.root), self.base)

    def test_scoped_mode_transition_preserves_canonical_history_and_research(self):
        self.assertEqual(self.begin_scoped()["status"], "ready")
        old = self.scoped_anchor().read_bytes()
        adoption = self.enrolled()
        accepted = self.call(*adoption, status="adopted")
        suspend = self.transition("checkpoint-mode", "checkpoint_mode", mode="suspended")
        suspended = self.call(*suspend, status="selected")
        self.assertEqual(self.scoped_anchor().name, "state.json")
        self.assertEqual(self.call("status")["checkpoint_version"], 2)
        self.assertEqual(self.begin_scoped()["code"], "checkpoint_suspended")
        resumed = self.transition("checkpoint-mode", "checkpoint_mode", mode="research_only")
        self.assertEqual(self.call(*resumed, status="selected")["mode"], "research_only")
        self.assertEqual(self.begin_scoped()["status"], "ready")
        self.assertEqual(self.call(*suspend, status="selected"), suspended)
        self.assertEqual(self.call(*adoption, status="adopted"), accepted)
        archive = self.scoped_anchor().parent / "legacy/v1" / (digest(old) + ".json")
        self.assertEqual(archive.read_bytes(), old)

    def test_scoped_actual_ref_before_index_crash_replays_original_candidate(self):
        sibling = self.linked()
        self.call(*self.enrolled(sibling=sibling), status="adopted")
        self.write("unrelated.md", "Independent staged content.\n")
        git(self.root, "add", "--", "unrelated.md")
        before = (self.root / ".git/index").read_bytes()
        args = self.selection()
        injection = r"""
import os, sys
from pathlib import Path
sys.path.insert(0, sys.argv.pop(1))
import project_commit_git as owner
import project_commit_flow as flow
index = Path(sys.argv[2]) / ".git/index"
original = owner.atomic_bytes
def interrupt(path, data, **kwargs):
    if path == index:
        os._exit(84)
    return original(path, data, **kwargs)
owner.atomic_bytes = interrupt
raise SystemExit(flow.main(sys.argv[1:]))
"""
        cmd = [sys.executable, "-B", "-c", injection, str(SKILL), "--project-root", str(self.root), *args]
        interrupted = subprocess.run(cmd, capture_output=True, timeout=30)
        self.assertEqual(interrupted.returncode, 84, interrupted.stderr.decode())
        candidate = oid(self.root)
        self.assertNotEqual(candidate, self.base)
        self.assertEqual((self.root / ".git/index").read_bytes(), before)
        self.assertTrue((self.root / ".git/index.lock").is_file())
        independent = self.scoped_call(sibling, *self.selection(root=sibling, text="Sibling while index pending.\n"))
        self.assertEqual(independent["status"], "ready", independent)
        result = self.call(*args, status="ready")
        self.assertEqual(result["source_commit"]["source"], candidate)
        self.assertFalse((self.root / ".git/index.lock").exists())
        self.assertEqual(git(self.root, "show", ":unrelated.md"), b"Independent staged content.\n")
        self.assertEqual(self.call(*args)["source_commit"]["source"], candidate)

    def test_scoped_push_rejects_newer_fast_forward_base_until_explicit_begin(self):
        import shlex
        remote = self.bare_remote()
        initial = self.base
        git(self.root, "push", "origin", f"{initial}:refs/heads/main")
        middle = CommitTests.direct_commit(self, "editorial.md", "Intermediate approved source.\n")
        final = CommitTests.direct_commit(self, "editorial.md", "Frozen final source.\n")
        git(self.root, "push", "origin", f"{middle}:refs/heads/intermediate-fixture")
        program = self.folder / "scoped-receive-guard"
        moved = self.folder / "receiver-intervened"
        program.write_text("#!/bin/sh\n"
            f"if [ ! -e {shlex.quote(str(moved))} ]; then\n"
            f"  git --git-dir={shlex.quote(str(remote))} update-ref refs/heads/main {middle} {initial} || exit 2\n"
            f"  touch {shlex.quote(str(moved))}\n"
            "fi\n"
            'exec git receive-pack "$@"\n')
        program.chmod(0o755)
        git(self.root, "config", "remote.origin.receivepack", str(program))
        # The exact fixture cutoff authorizes the prepared ordinary history.
        self.base = final
        self.call(*self.enrolled(receiver=remote, receiver_command=program), status="adopted")
        self.assertEqual(self.begin_scoped(push_mode=True)["status"], "ready")
        before = (self.root / ".git/index").read_bytes()
        result = self.call("push")
        self.assertEqual(result["code"], "push_rejected", result)
        self.assertEqual(oid(remote), middle)
        self.assertEqual(oid(self.root), final)
        self.assertEqual((self.root / ".git/index").read_bytes(), before)
        self.assertEqual(self.call("push")["code"], "checkpoint_delivery_changed")
        self.assertEqual(self.begin_scoped(push_mode=True)["status"], "ready")
        self.assertEqual(self.call("push", status="delivered")["observed_commit"], final)
        self.assertEqual(oid(remote), final)


    def test_scoped_receiver_hook_and_lost_acknowledgment_keep_one_effect(self):
        import shlex
        import time
        remote = self.bare_remote()
        hooks = remote / "hooks"
        hooks.mkdir(exist_ok=True)
        seen, release = self.folder / "receive-effects", self.folder / "finish-post-receive"
        hook = hooks / "post-receive"
        hook.write_text("#!/bin/sh\n"
            f"printf 'receipt\\n' >> {shlex.quote(str(seen))}\n"
            f"while [ ! -f {shlex.quote(str(release))} ]; do sleep 0.05; done\n")
        hook.chmod(0o755)
        self.call(*self.enrolled(receiver=remote), status="adopted")
        self.assertEqual(self.begin_scoped(push_mode=True)["status"], "ready")
        with tempfile.TemporaryFile() as log:
            proc = subprocess.Popen([sys.executable, "-B", str(ENTRY), "--project-root", str(self.root), "push"],
                                    stdout=log, stderr=log)
            try:
                deadline = time.monotonic() + 12
                while not seen.exists() and time.monotonic() < deadline and proc.poll() is None:
                    time.sleep(0.02)
                self.assertTrue(seen.exists(), "The selected actual post-receive hook did not start.")
                self.assertEqual(oid(remote), self.base)
                status = self.call("status", status="ok")
                self.assertIsNone(status["git_transaction"])
                self.assertEqual(status["binding"]["last_push"]["status"], "started")
                proc.kill()
                proc.wait(timeout=5)
                self.assertEqual(self.call("push")["code"], "operation_busy")
            finally:
                release.touch()
                if proc.poll() is None:
                    proc.kill()
                    proc.wait(timeout=5)
        deadline = time.monotonic() + 8
        while True:
            result = self.call("push")
            if result.get("code") != "operation_busy" or time.monotonic() > deadline:
                break
            time.sleep(0.05)
        self.assertEqual(result["status"], "delivered", result)
        self.assertEqual(result["observed_commit"], self.base)
        self.assertEqual(seen.read_text(), "receipt\n")
        self.assertEqual(self.call("push", status="delivered")["outgoing"], [])


    def test_scoped_worktree_mode_preimage_survives_detached_hook(self):
        import shlex
        git(self.root, "config", "core.filemode", "true")
        script = self.root / ".git/hooks/post-commit"
        script.parent.mkdir(exist_ok=True)
        path = self.root / "editorial.md"
        script.write_text("#!/bin/sh\nchmod u+x " + shlex.quote(str(path)) + "\n")
        script.chmod(0o755)
        self.call(*self.enrolled(), status="adopted")
        selected = self.selection()
        content = path.read_bytes()
        held = self.call(*selected)
        self.assertEqual(held["code"], "selection_mode_stale", held)
        self.assertEqual(oid(self.root), self.base)
        self.assertEqual(path.read_bytes(), content)
        self.assertTrue(path.stat().st_mode & 0o100)
        path.chmod(0o644)
        recovered = self.call(*selected, status="ready")
        self.assertEqual(oid(self.root), recovered["source_commit"]["source"])
        self.assertEqual(git(self.root, "rev-list", "--count", f"{self.base}..HEAD").strip(), b"1")


if __name__ == "__main__":
    unittest.main()
