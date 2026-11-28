"""Isolated coordinator regression with explicitly deterministic native fixtures."""

from datetime import datetime, timedelta, timezone
import json
from pathlib import Path
import shutil
from types import SimpleNamespace
import unittest
from unittest.mock import patch

from test_project_commit import CommitTests, OWNER_SOURCE, digest, git, oid
from project_commit_article_operations import ADOPTION, POLICY, OPERATIONS, adopt, atomic_write
from project_commit_git import Checkpoint, Repository, encode
from project_commit_proof import receipt_path, verify_followup
from ontology_article_config import GRAPH_ROOT


class ResearchIntakeTests(CommitTests):
    def load_owners(self):
        owners = super().load_owners()
        relative = Path(".agents/skills/agent-task/scripts")
        shutil.copytree(OWNER_SOURCE / relative, self.root / relative, ignore=shutil.ignore_patterns("__pycache__"))
        return owners

    def record(self, path, value):
        raw = (json.dumps(value, sort_keys=True) + "\n").encode()
        self.write(path, raw)
        return {"path": path, "sha256": digest(raw)}

    def load_record(self, path):
        return json.loads((self.root / path).read_bytes())

    def selected_studies(self, *extra):
        paths = sorted(str(p.relative_to(self.root)) for p in (self.root / "Research/Problems").rglob("*") if p.is_file())
        return self.selection([self.worktree_field(p, "100644") for p in [*paths, *extra]])

    def qualified_article(self, approved=True):
        handoff = self.article_inputs(science=approved)
        delivery = self.load_record(handoff["delivery"]["path"])
        delivery["results"] = self.record(delivery["results"]["path"], {
            "results": [{"result_id": "first-result"}, {"result_id": "second-result"}]})
        handoff["delivery"] = self.record(handoff["delivery"]["path"], delivery)
        task = self.load_record(handoff["task"]["path"])
        orchestra = task["orchestration"]
        orchestra["results"]["science"]["changes"].extend([delivery["entrypoint"], delivery["results"]])
        orchestra["results"]["delivery"]["changes"][0] = handoff["delivery"]
        handoff["task"] = self.record(handoff["task"]["path"], task)
        return handoff

    def standalone(self, study="standalone", finding_id="standalone", source_name="scientific-finding.md", *,
                   edition="", content="This test fixture supports a bounded answer.\n"):
        path = f"Research/Problems/{study}/{source_name}"
        primary = self.write(path, content)
        primary_ref = {"path": path, "sha256": digest(primary.read_bytes())}
        owner = "/root/scientific_owner"
        worker = owner + "/implementation"
        task_path = f"Tasks/Task-{finding_id}{edition}/task.json"
        approval = self.record(f"Verification/{finding_id}{edition}/inspection.json", {"approved": "Test fixture only."})
        baseline = digest(finding_id.encode())
        result = {"result_id": "result-exact", "assignment_id": "worker", "baseline": baseline,
                  "round": 1, "changes": [primary_ref]}
        checked = {"subtask_id": "science", "result_id": result["result_id"],
                   "baseline": baseline, "round": 1, "inspection": [approval]}
        assignments = {key: {"native_id": actor, "function": function, "subtask_id": "science", "generation": 1,
                             "state": "completed", "native_receipt": {"fixture": "mock native receipt"},
                             "role_reads": {"fixture": "mock read"}}
                       for key, actor, function in [("manager", owner, "manager"), ("worker", worker, "worker")]}
        task = self.record(task_path, {"schema_version": 2, "orchestration": {
            "stage": "finished", "generation": 1, "execution_id": "fixture", "writer": owner, "manager_id": "manager",
            "assignments": assignments, "results": {result["result_id"]: result},
            "subtasks": {"science": {"digest": baseline, "round": 1, "verified": [checked]}},
            "events": [{"kind": kind, "actor": owner, "execution_id": "fixture", "generation": 1, "data": data}
                       for kind, data in [("result.record", result), ("subtask.verify", checked)]]}})
        return {"schema_version": 1, "kind": "scientific-finding", "project_id": "fixture", "article_id": study,
                "finding_id": finding_id, "task": task, "result_id": result["result_id"],
                "approval": approval, "primary_sources": [primary_ref]}

    def authority(self):
        now = datetime.now(timezone.utc)
        return self.record("fixture-authority.json", {
            "schema_version": 1, "project_id": "fixture", "project_root": str(self.root), "actor_id": "/root",
            "actor_kind": "director", "native_receipt": {"tool": "collaboration.list_agents", "result": {
                "agents": [{"agent_name": "/root", "agent_status": "running"}]}},
            "observed_at": now.isoformat(), "expires_at": (now + timedelta(minutes=4)).isoformat(), "task": None})["path"]

    def policy_inputs(self, routes, *, predecessor=False):
        policy = self.record("fixture-policy.json", {
            "schema_version": 1, "enabled": True, "project_id": "fixture", "project_root": str(self.root),
            "acceptance_routes": routes, "source_prefix": "Research/Problems/", "graph_root": GRAPH_ROOT,
            "operations": OPERATIONS})
        approval = self.record("fixture-policy-approval-" + str(predecessor).lower() + ".json", {
            "schema_version": 1, "operation": "adopt-article-publication", "project_id": "fixture",
            "project_root": str(self.root), "policy_sha256": policy["sha256"], "authority_note": "Isolated fixture only.",
            **({"previous_policy_sha256": digest((self.root / POLICY).read_bytes()),
                "previous_adoption_sha256": digest((self.root / ADOPTION).read_bytes())} if predecessor else {})})
        return SimpleNamespace(policy=policy["path"], approval=approval["path"],
                               approval_sha256=approval["sha256"], authority=self.authority())

    def apply_policy(self, args):
        return self.call("article-policy-adopt", "--policy", args.policy, "--approval", args.approval,
                         "--approval-sha256", args.approval_sha256, "--authority", args.authority)

    def start_scoped(self, review_id):
        packet = self.call("next-review", "--source", review_id, status="review_reserved")
        token = packet["token"]
        actor = "/root/fixture/knowledge_" + token
        receipt = self.json_file("scope-launch.json", {"tool": "collaboration.spawn_agent",
                                                           "result": {"task_name": actor}})
        reads = self.json_file("scope-reads.json", {"actor": actor, "role_files": {
            key: sha for key, sha in packet["packet"]["context_files"].items() if key.startswith("Roles/")}})
        self.call("reviewer-start", review_id, "--token", token, "--receipt", receipt,
                  "--role-reads", reads, status="review_running")
        return packet, actor

    def record_scoped(self, review_id, reservation, actor, findings, *, capture=False):
        packet = reservation["packet"]
        subject = {"id": "research", "scope": "Deterministic fixture", "paths": packet["paths"], "evidence": [],
                   "memory": {"decision": "none", "reason": "The fixture needs no local memory."},
                   "ontology": {"decision": "none", "reason": "The findings carry the owner intent."},
                   "wiki": {"decision": "none", "reason": "Findings carry the reader page scope."}}
        if capture:
            subject["evidence"] = findings[0]["sources"]
            subject["memory"] = {"decision": "publish", "reason": "Test the current automatic capture preference."}
        decision = self.json_file("scope-decision.json", {"source": packet["source"],
            "packet_sha256": reservation["packet_sha256"], "actor": actor, "findings": findings, "subjects": [subject]})
        proof = self.json_file("scope-completion.json", {"tool": "collaboration.list_agents", "result": {"agents": [
            {"agent_name": actor, "agent_status": {"completed": digest(Path(decision).read_bytes())}}]}})
        return self.call("record-review", review_id, "--token", reservation["token"],
                         "--receipt", proof, "--decision", decision)

    def publication(self, ontology, source, path, finding_id):
        ref = self.file_ref(source, path)
        question = f"What did {finding_id} validate?"
        answer = f"The isolated case supports {finding_id}."
        record = ontology.record(finding_id, identity="fixture", definition=question + " " + answer,
                                 scope_note="Only in the fixture. Only the frozen input.",
                                 sources=[{k: ref[k] for k in ("path", "sha256", "locator")}])
        return {"id": finding_id, "decision": "publish", "reason": "Independent reader asked this fixture question.",
                "question": question, "answer": answer, "assumptions": ["Only the frozen input."],
                "limits": ["Only in the fixture."], "sources": [ref], "affected_ids": [record["@id"]],
                "records": [record], "prior": []}

    def fixture_remote(self):
        remote = self.folder / "delivery.git"
        remote.mkdir()
        git(remote, "init", "--bare", "--initial-branch=main")
        git(self.root, "remote", "add", "origin", str(remote))
        git(self.root, "push", "origin", f"{self.base}:refs/heads/main")
        return remote

    def test_approved_article_two_findings_and_interrupted_wiki_then_followup(self):
        _, ontology = self.load_owners()
        preference = self.owner_call("memory", "capture-status")
        self.owner_call("memory", "set-capture", "off", "--expected-config-sha256", preference["config_sha256"])
        remote = self.fixture_remote()
        self.qualified_article()
        first = self.begin(remote=True, selection=self.selected_studies())
        source = first["source_commit"]["source"]
        [research] = first["research_intake"]
        self.assertEqual(research["source"], source, research)
        self.assertEqual(research["route"], "native-v2")
        review_id = research["review_id"]
        ordinary, ordinary_actor = self.start_review(source)
        self.assertEqual(self.deliver(ordinary, ordinary_actor)["status"], "complete")
        reservation, actor = self.start_scoped(review_id)
        self.assertEqual(reservation["packet"]["article"]["finding_ids"], ["first-result", "second-result"])
        path = "Research/Problems/fixture-article/note.typ"
        first_finding, second_finding = [self.publication(ontology, source, path, finding_id)
                                        for finding_id in ["first-result", "second-result"]]
        self.assertEqual(self.record_scoped(review_id, reservation, actor, [first_finding])["code"],
                         "research_finding_coverage")
        decision = self.record_scoped(review_id, reservation, actor, [first_finding, second_finding], capture=True)
        self.assertEqual(decision["status"], "review_recorded")
        self.assertEqual(self.call("push", status="pending")["code"], "push_review_pending")
        self.assertEqual(oid(remote), self.base)
        policy = self.policy_inputs(["native-v2"])
        installed = self.apply_policy(policy)
        self.assertEqual(installed["status"], "adopted", installed)
        page = self.root / "ONTOLOGY/WIKI/INDEX.md"
        original = page.read_bytes()
        self.write("ONTOLOGY/WIKI/INDEX.md", "Deliberate generated third-state fixture.\n")
        held = self.call("advance", review_id, "--article-authority", policy.authority, status="pending")
        self.assertEqual(held.get("next_step"), "products/build-wiki", held)
        self.assertEqual(oid(self.root), source)
        receipts = self.root / "control_records/ontology/receipts"
        [publication_receipt] = list(receipts.glob("ONTOP-article-*.json"))
        bound_receipt = publication_receipt.read_bytes()
        [admission_receipt] = list((self.root / "control_records/project-commit/article-admissions").glob("*.json"))
        bound_admission = admission_receipt.read_bytes()
        page.write_bytes(original)
        published = self.call("advance", review_id, "--article-authority", policy.authority, status="complete")
        self.assertEqual(len(published["local"]["pages"]), 2)
        self.assertEqual(published["memory"]["research"]["disposition"], "automatic_capture_off")
        self.assertEqual(publication_receipt.read_bytes(), bound_receipt)
        self.assertEqual(admission_receipt.read_bytes(), bound_admission)
        second_run = self.begin(remote=True)
        self.assertEqual(second_run["research_intake"][0]["review_id"], review_id)
        self.assertEqual(oid(self.root), source)
        self.assertEqual(git(self.root, "rev-list", "--count", f"{source}..HEAD"), b"0\n")
        self.assertTrue(self.call("advance", review_id, status="complete")["current_wiki"]["pages"])
        followup = self.record("fixture-followup.json", {
            "schema_version": 1, "operation": "commit-article-followup", "project_id": "fixture",
            "project_root": str(self.root), "source": source, "review_sha256": decision["decision_sha256"],
            "authority_note": "Fixture scope only."})
        args = ["article-followup", review_id, "--approval", followup["path"], "--approval-sha256",
                followup["sha256"], "--authority", policy.authority]
        committed = self.call(*args, status="complete")["git"]["commit"]
        self.assertTrue(verify_followup(Repository(self.root), "fixture", committed))
        self.assertEqual(oid(self.root), committed)
        self.assertEqual(self.call(*args, status="complete")["git"]["commit"], committed)
        self.assertEqual(git(self.root, "rev-list", "--count", f"{source}..HEAD"), b"1\n")
        self.assertTrue((self.root / receipt_path(source, review_id)).is_file())
        self.assertEqual(self.call("push", status="delivered")["observed_commit"], committed)
        self.assertEqual(oid(remote), committed)
        print(json.dumps({"case": "article", "pages": 2, "resumed_at": held["next_step"],
                          "followups": 1, "remote": "isolated bare fixture", "source": source, "review_id": review_id}))

    def test_standalone_registration_and_successor_hold_then_resumption(self):
        _, ontology = self.load_owners()
        working = self.standalone()
        # Registration before commit uses the actual public owner route.
        handoff = self.record("fixture-handoff.json", working)
        registration = self.call("register-research", "--baseline", self.base, "--handoff", handoff["path"],
                                 status="awaiting_source_commit")
        self.assertEqual(oid(self.root), self.base)
        source = self.begin(selection=self.selected_studies())["source_commit"]["source"]
        review_id = registration["review_id"]
        pending = self.call("status")["research_intake"]
        self.assertTrue(any(item.get("review_id") == review_id and item["source"] == source for item in pending), pending)
        reservation, actor = self.start_scoped(review_id)
        finding = self.publication(ontology, source, working["primary_sources"][0]["path"], "standalone")
        self.assertEqual(self.record_scoped(review_id, reservation, actor, [finding])["status"], "review_recorded")
        original = self.policy_inputs(["native-v2"])
        installed = self.apply_policy(original)
        self.assertEqual(installed["status"], "adopted", installed)
        held = self.call("advance", review_id, "--article-authority", original.authority, status="pending")
        self.assertEqual(held.get("code"), "article_policy_route", held)
        successor = self.policy_inputs(["native-v2", "standalone-v1"], predecessor=True)
        checkpoint = Checkpoint(Repository(self.root), "fixture")

        def interrupt(root, path, data, expected):
            if path == POLICY:
                raise InterruptedError("Isolated interruption after successor adoption receipt.")
            atomic_write(root, path, data, expected)

        with checkpoint.locked(), patch("project_commit_article_operations.atomic_write", side_effect=interrupt):
            with self.assertRaises(InterruptedError):
                adopt(checkpoint, successor)
        self.assertEqual(self.call("advance", review_id, "--article-authority", successor.authority,
                                   status="pending")["code"], "article_policy_adoption_pending")
        old = (self.root / POLICY).read_bytes()
        self.write(POLICY, b'{"third_state":true}\n')
        self.assertEqual(self.apply_policy(successor)["code"], "article_policy_conflict")
        self.assertEqual((self.root / POLICY).read_bytes(), b'{"third_state":true}\n')
        self.write(POLICY, old)
        installed = self.apply_policy(successor)
        self.assertEqual(installed["status"], "adopted")
        self.assertEqual(self.apply_policy(successor), installed)
        published = self.call("advance", review_id, "--article-authority", successor.authority, status="complete")
        self.assertEqual(len(published["local"]["pages"]), 1)
        self.assertEqual(git(self.root, "rev-list", "--count", f"{source}..HEAD"), b"0\n")
        print(json.dumps({"case": "standalone", "initial_hold": held["code"], "pages": 1,
                          "resumed_adoption": installed["policy"], "review_id": review_id}))

    def test_two_distinct_handoffs_in_one_commit_and_one_folder(self):
        self.qualified_article()
        first = self.standalone(study="fixture-article", finding_id="extra-result", source_name="other-result.md")
        second = self.standalone(study="independent", finding_id="independent")
        for offered in (first, second):
            self.record(f"Research/Problems/{offered['article_id']}/publication-handoff-{offered['finding_id']}.json", offered)
        first = self.begin(selection=self.selected_studies())
        source = first["source_commit"]["source"]
        items = first["research_intake"]
        distinct = {item["review_id"]: item for item in items if item["status"] == "registered"}
        self.assertEqual(len(distinct), 3, items)
        self.assertEqual({item["source"] for item in distinct.values()}, {source})
        ordinary = self.start_review(source)
        self.assertEqual(self.deliver(*ordinary)["status"], "complete")
        for review_id in distinct:
            packet = self.call("next-review", "--source", review_id, status="review_reserved")["packet"]
            self.assertEqual(packet["source"], source)
            self.assertEqual(packet["review_id"], review_id)
        replay = self.begin()
        self.assertEqual({row["review_id"] for row in replay["research_intake"] if row["status"] == "registered"}, set(distinct))
        self.assertEqual(oid(self.root), source)
        print(json.dumps({"case": "same_mixed_commit", "independent_reviews": len(distinct), "source": source}))

    def test_verified_approval_subset_keeps_another_finding_pending(self):
        _, ontology = self.load_owners()
        self.qualified_article()
        invocation = self.begin(selection=self.selected_studies())
        source = invocation["source_commit"]["source"]
        review_id = invocation["research_intake"][0]["review_id"]
        reservation, actor = self.start_scoped(review_id)
        publish = self.publication(ontology, source, "Research/Problems/fixture-article/note.typ", "first-result")
        blocked = {"id": "second-result", "decision": "blocked", "question": "Which claim has direct evidence?",
                   "reason": "The selected independent claim review is still missing."}
        decision = self.record_scoped(review_id, reservation, actor, [publish, blocked])
        self.assertEqual(decision["status"], "review_recorded")
        policy = self.policy_inputs(["native-v2"])
        self.assertEqual(self.apply_policy(policy)["status"], "adopted")
        first = self.call("advance", review_id, "--article-authority", policy.authority, status="pending")
        self.assertEqual(first["code"], "research_findings_pending", first)
        self.assertEqual(first["pending"]["findings"][0]["id"], "second-result")
        self.assertEqual(first["local"]["state"], "verified")
        self.assertEqual(len(first["local"]["pages"]), 1)
        repeat = self.call("advance", review_id, status="pending")
        self.assertEqual(repeat["local"], first["local"])
        [scope] = [row for row in self.call("status")["sources"] if row.get("review_id") == review_id]
        self.assertIsNone(scope["completion"])
        self.assertEqual(oid(self.root), source)
        print(json.dumps({"case": "one_approved_one_blocked", "verified_pages": 1,
                          "still_pending": first["pending"]["findings"][0]["id"]}))

    def test_already_covered_finding_requires_exact_support(self):
        self.qualified_article()
        invocation = self.begin(selection=self.selected_studies())
        source = invocation["source_commit"]["source"]
        review_id = invocation["research_intake"][0]["review_id"]
        reservation, actor = self.start_scoped(review_id)
        ref = self.file_ref(source, "Research/Problems/fixture-article/results.json", "json:/results/0")
        missing = {"id": "first-result", "decision": "none", "reason": "The graph already covers the exact result."}
        result = self.record_scoped(review_id, reservation, actor, [missing])
        self.assertEqual(result["code"], "article_findings")
        covered = {**missing, "question": "What does the fixture support?", "answer": "A bounded fixture result.",
                   "sources": [ref], "assumptions": ["Fixed fixture inputs."], "limits": ["Only the fixture."],
                   "affected_ids": [], "prior": []}
        second = {**covered, "id": "second-result", "sources": [
            self.file_ref(source, "Research/Problems/fixture-article/results.json", "json:/results/1")]}
        self.assertEqual(self.record_scoped(review_id, reservation, actor, [covered, second])["status"], "review_recorded")
        result = self.call("advance", review_id, status="complete")
        self.assertEqual(result["publication"], "none")
        self.assertEqual(oid(self.root), source)
        self.assertFalse((self.root / GRAPH_ROOT).exists())
        print(json.dumps({"case": "already_covered", "exact_passages_checked": 2, "no_publication_write": True}))

    def test_correction_same_path_recovers_new_exact_handoff_and_preserves_prior_receipt(self):
        _, ontology = self.load_owners()
        path = "Research/Problems/standalone/scientific-finding.md"
        manifest = "Research/Problems/standalone/research-manifest.json"
        first_approved = self.standalone(edition="-original")
        self.record(manifest, {"owner": {"binding": {"task_path": first_approved["task"]["path"]}}})
        first = self.begin(selection=self.selected_studies())
        [original_intake] = first["research_intake"]
        owner = self.policy_inputs(["native-v2", "standalone-v1"])
        self.assertEqual(self.apply_policy(owner)["status"], "adopted")
        original_id, original_source = original_intake["review_id"], original_intake["source"]
        reservation, actor = self.start_scoped(original_id)
        original_finding = self.publication(ontology, original_source, path, "standalone")
        self.assertEqual(self.record_scoped(original_id, reservation, actor, [original_finding])["status"], "review_recorded")
        original = self.call("advance", original_id, "--article-authority", owner.authority, status="complete")
        receipt = original["local"]["canonical_receipt"]
        previous_bytes = (self.root / receipt["path"]).read_bytes()

        correction = self.standalone(edition="-corrected", content="The corrected test fixture has a narrower scope.\n")
        self.record(manifest, {"owner": {"binding": {"task_path": correction["task"]["path"]}}})
        changed = self.begin(selection=self.selected_studies())
        [new_intake] = changed["research_intake"]
        new_id, new_source = new_intake["review_id"], new_intake["source"]
        self.assertNotEqual(new_id, original_id)
        self.assertNotEqual(new_source, original_source)
        corrected, worker = self.start_scoped(new_id)
        changed_finding = self.publication(ontology, new_source, path, "standalone")
        preimage = original_finding["records"][0]
        changed_finding["prior"] = [{"id": preimage["@id"], "sha256": digest(encode(preimage))}]
        decision = self.record_scoped(new_id, corrected, worker, [changed_finding])
        self.assertEqual(decision["status"], "review_recorded")
        finished = self.call("advance", new_id, "--article-authority", owner.authority, status="complete")
        self.assertNotEqual(finished["local"]["canonical_receipt"], receipt)
        self.assertEqual((self.root / receipt["path"]).read_bytes(), previous_bytes)
        self.assertEqual(oid(self.root), new_source)
        queue = self.begin()["sources"]
        self.assertEqual({row["review_id"] for row in queue if row.get("review_id")}, {original_id, new_id})
        self.assertTrue(all(row["status"] == "complete" for row in queue if row.get("review_id")), queue)
        print(json.dumps({"case": "same_path_correction", "old_review": original_id, "new_review": new_id,
                          "prior_receipt_retained": True, "current_wiki_verified": True}))

    def test_push_discovers_already_committed_approval_hold_with_new_ordinary_selection(self):
        remote = self.fixture_remote()
        self.qualified_article(approved=False)
        path = "Research/Problems/"
        git(self.root, "add", "--", path)
        git(self.root, "commit", "-m", "Research awaiting approval.")
        draft = oid(self.root)
        self.write("editorial.md", "Small wording edit.\n")
        invocation = self.begin(remote=True, selection=self.selection([self.worktree_field("editorial.md")]))
        self.assertEqual(invocation["research_intake"][0]["code"], "article_scientific_acceptance")
        ordinary = self.start_review(draft)
        self.assertEqual(self.deliver(*ordinary)["status"], "complete")
        ordinary = self.start_review(invocation["source_commit"]["source"])
        self.assertEqual(self.deliver(*ordinary)["status"], "complete")
        blocked = self.call("push", status="pending")
        self.assertEqual(blocked["code"], "push_research_intake_pending", blocked)
        self.assertIn(draft, blocked["pending"][0]["related_sources"])
        self.assertEqual(oid(remote), self.base)
        self.assertFalse((self.root / GRAPH_ROOT).exists())
        print(json.dumps({"case": "awaiting_approval", "reason": invocation["research_intake"][0]["code"],
                          "remote_unchanged": True, "ordinary_review_unchanged": True}))

    def test_ordinary_nonresearch_commit(self):
        self.write("editorial.md", "Ordinary reviewed wording.\n")
        result = self.begin(selection=self.selection([self.worktree_field("editorial.md")]))
        self.assertNotIn("research_intake", result)
        ordinary = self.start_review(result["source_commit"]["source"])
        self.assertEqual(self.deliver(*ordinary)["status"], "complete")
        self.assertTrue(self.call("status")["ready"])
        print(json.dumps({"case": "ordinary_nonresearch", "ready": True}))

    def test_ordinary_new_push_excludes_remote_present_unselected_research(self):
        remote = self.fixture_remote()
        self.qualified_article()
        git(self.root, "add", "--", "Research/Problems")
        git(self.root, "commit", "-m", "Historical research delivery.")
        past = oid(self.root)
        git(self.root, "push", "origin", f"{past}:refs/heads/main")
        self.begin()
        ordinary = self.start_review(past)
        self.assertEqual(self.deliver(*ordinary)["status"], "complete")
        self.write("editorial.md", "One newly selected routine edit.\n")
        selected = self.begin(remote=True, selection=self.selection([self.worktree_field("editorial.md")]))
        [historical] = selected["research_intake"]
        self.assertFalse(historical["selected"], historical)
        source = selected["source_commit"]["source"]
        ordinary = self.start_review(source)
        self.assertEqual(self.deliver(*ordinary)["status"], "complete")
        delivered = self.call("push", status="delivered")
        self.assertEqual(delivered["outgoing"], [source])
        self.assertEqual(oid(remote), source)
        print(json.dumps({"case": "ordinary_push", "outgoing": delivered["outgoing"],
                          "historical_research_retained_outside_range": True}))

    def test_partial_selected_source_reopens_owner_registered_handoff(self):
        handoff = self.qualified_article()
        ref = self.record("fixture-handoff.json", handoff)
        original = self.call("register-research", "--baseline", self.base, "--handoff", ref["path"],
                             status="awaiting_source_commit")
        path = "Research/Problems/fixture-article/note.typ"
        first = self.begin(selection=self.selection([self.worktree_field(path, "100644")]))
        await_source = [item for item in first["research_intake"] if item.get("review_id") == original["review_id"]]
        self.assertEqual(len(await_source), 1, first["research_intake"])
        self.assertEqual(await_source[0]["status"], "awaiting_source_commit")
        self.assertFalse(any(item["code"] == "research_approval" for item in first["research_intake"]
                             if "code" in item))
        second = self.begin(selection=self.selected_studies())
        match = [item for item in second["research_intake"] if item.get("review_id") == original["review_id"]]
        self.assertEqual(len(match), 1, second["research_intake"])
        self.assertEqual(match[0]["source"], second["source_commit"]["source"])
        self.assertEqual(match[0]["status"], "registered")
        print(json.dumps({"case": "partial_source_commit", "pending_preserved": True, "same_handoff_attached": True}))

    def test_current_successor_fences_old_reserved_and_unattached_reviews(self):
        self.fixture_remote()
        manifest = "Research/Problems/standalone/research-manifest.json"
        older = self.standalone(edition="-older")
        self.record(manifest, {"owner": {"binding": {"task_path": older["task"]["path"]}}})
        original = self.begin(selection=self.selected_studies())
        [old] = original["research_intake"]
        ordinary = self.start_review(old["source"])
        self.assertEqual(self.deliver(*ordinary)["status"], "complete")
        old_packet = self.call("next-review", "--source", old["review_id"], status="review_reserved")

        unattached = self.standalone(edition="-middle", content="Fleeting reviewed middle source.\n")
        handoff = self.record("fixture-uncommitted-middle.json", unattached)
        middle = self.call("register-research", "--baseline", self.base, "--handoff", handoff["path"],
                           status="awaiting_source_commit")
        latest = self.standalone(edition="-latest", content="Current exact approved source.\n")
        self.record(manifest, {"owner": {"binding": {"task_path": latest["task"]["path"]}}})
        invocation = self.begin(remote=True, selection=self.selected_studies())
        [current] = invocation["research_intake"]
        self.assertEqual(current["status"], "registered")
        self.assertEqual({item["review_id"] for item in invocation["superseded_research"]},
                         {old["review_id"], middle["review_id"]})
        ordinary = self.start_review(current["source"])
        self.assertEqual(self.deliver(*ordinary)["status"], "complete")
        new_packet = self.call("next-review", status="review_reserved")
        self.assertEqual(new_packet["packet"]["review_id"], current["review_id"])
        blocked = self.call("push", status="pending")
        self.assertEqual(blocked["pending"], [current["review_id"]])
        checkpoint = Checkpoint(Repository(self.root), "fixture")
        with checkpoint.locked():
            historic = checkpoint.state["reviews"][old["review_id"]]
            self.assertEqual(historic["packet"], old_packet["packet"])
            self.assertEqual(historic["token"], old_packet["token"])
        print(json.dumps({"case": "current_successor", "history_retained": True,
                          "current_only_push_gate": current["review_id"]}))

    def test_current_successor_preserves_prior_unreconciled_owner_mutation(self):
        _, ontology = self.load_owners()
        manifest = "Research/Problems/standalone/research-manifest.json"
        earlier = self.standalone(edition="-before-owner-interruption")
        self.record(manifest, {"owner": {"binding": {"task_path": earlier["task"]["path"]}}})
        first = self.begin(selection=self.selected_studies())
        [previous] = first["research_intake"]
        owner = self.policy_inputs(["native-v2", "standalone-v1"])
        self.assertEqual(self.apply_policy(owner)["status"], "adopted")
        old_id = previous["review_id"]
        reservation, actor = self.start_scoped(old_id)
        finding = self.publication(ontology, previous["source"], earlier["primary_sources"][0]["path"], "standalone")
        self.assertEqual(self.record_scoped(old_id, reservation, actor, [finding])["status"], "review_recorded")
        self.write("ONTOLOGY/WIKI/INDEX.md", "A deliberate third-state fixture.\n")
        held = self.call("advance", old_id, "--article-authority", owner.authority, status="pending")
        self.assertEqual(held.get("next_step"), "products/build-wiki", held)
        receipts = self.root / "control_records/ontology/receipts"
        [receipt] = list(receipts.glob("ONTOP-article-*.json"))
        before = receipt.read_bytes()
        successor = self.standalone(edition="-after-owner-interruption", content="New approved current source.\n")
        self.record(manifest, {"owner": {"binding": {"task_path": successor["task"]["path"]}}})
        latest = self.begin(selection=self.selected_studies())
        [current] = latest["research_intake"]
        self.assertNotEqual(current["review_id"], old_id)
        self.assertNotIn("superseded_research", latest)
        [older] = [row for row in latest["sources"] if row.get("review_id") == old_id]
        self.assertEqual(older["article_publication"]["state"], "due")
        self.assertEqual(receipt.read_bytes(), before)
        print(json.dumps({"case": "pending_owner_mutation", "historical_operation_retained": True,
                          "new_research_review_registered": True}))


if __name__ == "__main__":
    names = [name for name in ResearchIntakeTests.__dict__ if name.startswith("test_")]
    suite = unittest.TestSuite(ResearchIntakeTests(name) for name in names)
    raise SystemExit(not unittest.TextTestRunner(verbosity=2).run(suite).wasSuccessful())
