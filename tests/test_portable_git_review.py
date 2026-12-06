"""Exercise portable final review through disposable Git worktrees and owners."""

from contextlib import contextmanager
import os
from types import SimpleNamespace
import unittest
from unittest.mock import patch

import test_project_commit as fixtures
from test_project_commit import git, oid

from project_commit_flow import (
    ROLE_FILES, arguments, checkpoint, delivery_context, execute_selected, observed_call,
    read_selected, scoped_request, selected_checkpoint, source_complete,
)
from project_commit_git import (
    Hold, Repository, ScopedCheckpoint, decode_json, digest, encode, key_for, reference,
    require, review_identity,
)
from project_commit_proof import issue_final_review, verify_final_review


class Interrupted(Exception):
    pass


class PortableFinalReviewTests(unittest.TestCase):
    write = fixtures.CommitTests.write
    call = fixtures.CommitTests.call
    bare_remote = fixtures.CommitTests.bare_remote
    scoped_call = fixtures.ScopedCheckpointTests.scoped_call
    linked = fixtures.ScopedCheckpointTests.linked
    enrolled = fixtures.ScopedCheckpointTests.enrolled
    begin_scoped = fixtures.ScopedCheckpointTests.begin_scoped
    scoped_anchor = fixtures.ScopedCheckpointTests.scoped_anchor

    def prepare(self, object_format="sha1"):
        env = patch.dict(os.environ, {})
        env.start()
        self.addCleanup(env.stop)
        for key in list(os.environ):
            if key.startswith("GIT_") and key != "GIT_TEMPLATE_DIR":
                os.environ.pop(key)
        os.environ.update(GIT_ALLOW_PROTOCOL="file", GIT_TERMINAL_PROMPT="0",
                          GIT_CONFIG_GLOBAL="/dev/null", GIT_CONFIG_NOSYSTEM="1",
                          GIT_DEFAULT_HASH=object_format)
        fixtures.CommitTests.setUp(self)
        self.receiving = self.linked()
        self.bare = self.bare_remote()
        self.bare_other = self.bare_remote("unselected")
        for name in ("origin", "unselected"):
            git(self.root, "push", name, "refs/heads/main")
        self.call(*self.enrolled(sibling=self.receiving, receiver=self.bare), status="adopted")
        self.assertEqual(self.begin_scoped()["status"], "ready")
        self.assertEqual(self.begin_scoped(self.receiving)["status"], "ready")
        self.source = fixtures.CommitTests.direct_commit(self, "editorial.md", "Accepted fixture text.\n")
        self.repo = Repository(self.root)
        self.source_info = self.repo.commit_info(self.source)
        self.alternate = self.commit_object(self.source_info["tree"], [self.base], "Other merge parent")
        self.final = self.commit_object(self.source_info["tree"], [self.source, self.alternate], "Reviewed merge")
        self.owner_record = self.folder / "accepted-publication.json"

    def commit_object(self, tree, parents, message):
        args = ["commit-tree", tree]
        for parent in parents:
            args.extend(("-p", parent))
        return git(self.root, *args, "-m", message).decode().strip()

    def current(self, checkout=None):
        return read_selected(checkpoint(str(checkout or self.root)))

    def stock(self, *args, checkout=None):
        path = str(checkout or self.root)
        return execute_selected(checkpoint(path), arguments(["--project-root", path, *args]))

    def start_stock_review(self):
        reserved = self.stock("next-review")
        self.assertEqual(reserved["status"], "review_reserved")
        packet, token = reserved["packet"], reserved["token"]
        actor = "/root/fixture/knowledge_" + token
        launch = ".fixture-reviewer-launch.json"
        reads = ".fixture-reviewer-reads.json"
        self.write(launch, encode({"tool": "collaboration.spawn_agent", "result": {"task_name": actor}}))
        self.write(reads, encode({"actor": actor, "role_files": {
            path: packet["context_files"][path] for path in ROLE_FILES}}))
        result = self.stock("reviewer-start", packet["source"], "--token", token, "--receipt", launch,
                            "--role-reads", reads)
        self.assertEqual(result["status"], "review_running")
        return reserved, actor

    def record_stock_review(self, reserved, actor, *, blocked=False, failed_native=False):
        packet, token = reserved["packet"], reserved["token"]
        decision_path = ".fixture-review-decision.json"
        receipt_path = ".fixture-reviewed.json"
        subjects = [{"id": "wording", "scope": "Exact fixture wording", "paths": packet["paths"], "evidence": [],
                     "memory": {"decision": "blocked" if blocked else "none", "reason": "Fixture test."},
                     "ontology": {"decision": "none", "reason": "No change to scientific meaning."},
                     "wiki": {"decision": "none", "reason": "The rendered page was outside this scope."}}] if packet["paths"] else []
        raw = encode({"source": packet["source"], "actor": actor, "packet_sha256": reserved["packet_sha256"],
                      "subjects": subjects})
        self.write(decision_path, raw)
        status = {"failed": "Controlled fixture failure"} if failed_native else {"completed": digest(raw)}
        self.write(receipt_path, encode({"tool": "collaboration.list_agents", "result": {"agents": [
            {"agent_name": actor, "agent_status": status}]}}))
        return self.stock("record-review", packet["source"], "--token", token, "--receipt", receipt_path,
                          "--decision", decision_path)

    def finish_stock_reviews(self):
        while not self.stock("status")["ready"]:
            reserved, actor = self.start_stock_review()
            self.assertEqual(self.record_stock_review(reserved, actor)["status"], "review_recorded")
            self.assertEqual(self.stock("advance", reserved["packet"]["source"])["status"], "complete")

    def owner_acceptance(self, *, edit=None):
        # A protected local test reader reopens this exact independently selected
        # outcome. Its native roster and publication decision are fixture inputs.
        cp = self.current()
        row = cp.state["reviews"][self.source]
        key, row_ref = cp.review_refs[self.source]
        stored = cp.review_rows[self.source]
        operation_ref = cp.store.lookup(cp.view, "operations", stored["operation_id"])
        operation = cp.store.get(operation_ref)
        proof_key = key_for("review_evidence", review_identity(row), row["packet_sha256"], row["completion"])
        missing = reference(b"unavailable fixture record")
        review = {"kind": "project-commit", "partition": "wording", "source": self.source,
                  "paths": ["editorial.md"], "input_sha256": review_identity(row),
                  "decision_sha256": row.get("decision_sha256", "0" * 64),
                  "context": row["packet"]["context_files"],
                  "evidence": {"review_key": key, "row": row_ref,
                               "receipt": cp.store.lookup(cp.view, "evidence", proof_key) or missing,
                               "result": (cp.store.lookup(cp.view, "results", operation["result_id"])
                                          if operation["result_id"] else None) or missing}}
        content = self.repo.tree_digest(self.final, "editorial.md")
        value = {"project": "fixture", "source": self.source_info, "final": self.repo.commit_info(self.final),
                 "scope": {"kind": "documentation", "basis": self.base, "changes": [
                     {"path": "editorial.md", "before_sha256": self.repo.tree_digest(self.base, "editorial.md"),
                      "sha256": content, "before_mode": "100644", "mode": "100644"}],
                     "dependencies": [{"path": "mixed.md", "sha256": self.repo.tree_digest(self.source, "mixed.md")}]},
                 "reviews": [review]}
        if edit is not None:
            edit(value)
        raw = encode({"state": "accepted", "owner": "fixture-publication", "accepted": value})
        self.owner_record.write_bytes(raw)
        self.approval = {"owner": "fixture-publication", "receipt": reference(raw)}
        return self.approval

    def reopen(self, selection):
        raw = self.owner_record.read_bytes()
        current = decode_json(raw)
        require(selection == self.approval == {"owner": current["owner"], "receipt": reference(raw)}
                and current["state"] == "accepted", "final_review_acceptance",
                "The exact fixture owner selection is stale.")
        return {**current["accepted"], "publication": selection}

    def issue(self, *, observed_final=None):
        with selected_checkpoint(checkpoint(str(self.root))) as owner:
            scoped_request(owner, "advance", {"source": self.source, "final_review": self.approval}, {})
            if owner.operation is None:
                return owner.replayed
            return observed_call(owner, lambda: issue_final_review(owner, self.approval,
                observed_final=observed_final or self.final, reopen_acceptance=self.reopen))

    def verify(self, selection, *, observed_final=None, cp=None):
        return verify_final_review(cp or self.current(self.receiving), selection,
                                   observed_final=observed_final or self.final, reopen_acceptance=self.reopen)

    def refs(self):
        return (oid(self.root), (self.root / ".git/index").read_bytes(), oid(self.receiving),
                Repository(self.receiving).index.read_bytes(), oid(self.bare), oid(self.bare_other))

    @contextmanager
    def held(self, code):
        with self.assertRaises(Hold) as raised:
            yield raised
        self.assertEqual(raised.exception.result["code"], code, raised.exception.result)

    def prepare_proof(self, object_format="sha1"):
        self.prepare(object_format)
        git(self.root, "merge", "--ff-only", self.final)
        self.finish_stock_reviews()
        self.owner_acceptance()
        return self.issue()

    def test_exact_receiving_readback_and_separately_selected_local_delivery(self):
        selection = self.prepare_proof()
        origin = self.refs()[:2]
        receiver = self.current(self.receiving)
        verify_before = self.refs(), self.scoped_anchor().read_bytes()
        verified = self.verify(selection, cp=receiver)
        self.assertEqual(verified["final"], self.repo.commit_info(self.final))
        self.assertEqual(verify_before, (self.refs(), self.scoped_anchor().read_bytes()))
        self.assertIsNone(receiver.active_at(receiver.view))
        git(self.receiving, "merge", "--ff-only", verified["final"]["source"])
        observed = self.verify(selection)
        self.assertEqual(verified, observed)
        self.assertEqual(self.refs()[:2], origin)

        self.write_sibling_change()
        receiver_before_push = self.refs()[2:4]
        push_checked_at = []
        with selected_checkpoint(checkpoint(str(self.receiving))) as owner:
            @contextmanager
            def admission():
                push_checked_at.append(self.verify(selection, cp=owner))
                yield

            with self.held("push_not_requested"):
                execute_selected(owner, SimpleNamespace(command="push", final_review=selection),
                                 admission=admission)
        self.assertEqual(oid(self.bare), self.base)
        rejected = self.scoped_call(self.receiving, "begin", "--mode", "push", "--baseline", self.base,
                                    "--remote", "unselected", "--ref", "refs/heads/main")
        self.assertEqual(rejected["code"], "checkpoint_transport_profile")
        self.assertEqual(oid(self.bare_other), self.base)

        self.assertEqual(self.begin_scoped(self.receiving, push_mode=True)["status"], "ready")
        with selected_checkpoint(checkpoint(str(self.receiving))) as owner:
            selected_range, _, _, _ = delivery_context(owner)
            self.assertEqual(selected_range["before"], self.base)
            self.assertEqual(selected_range["head"], self.final)
            self.assertEqual(set(selected_range["outgoing"]), {self.source, self.alternate, self.final})
            args = SimpleNamespace(command="push", final_review=selection, exact_range=selected_range)
            delivered = execute_selected(owner, args, admission=admission, expected_push=selected_range)
            self.assertEqual(delivered["observed_commit"], self.final)
            operation = owner.operation
            result_ref = owner.store.lookup(owner.view, "results", operation["result_id"])
            exact_result = owner.store.get(result_ref)
            request = owner.store.get(operation["intent"])["request"]
            self.assertEqual(request["arguments"], {"final_review": selection, "exact_range": selected_range})
            self.assertEqual(exact_result["observed"], delivered)
        self.assertEqual(len(push_checked_at), 2)
        self.assertEqual(oid(self.bare), self.final)
        self.assertEqual(oid(self.bare_other), self.base)
        self.assertEqual(self.refs()[:2], origin)
        self.assertEqual(self.refs()[2:4], receiver_before_push)
        self.assertEqual((self.receiving / "unrelated.md").read_text(), "newer worktree content\n")
        receiver = self.current(self.receiving)
        self.assertIsNone(receiver.active_at(receiver.view))
        raw = receiver.store.get_bytes(selection["receipt"])
        self.assertEqual(reference(raw), selection["receipt"])
        self.fixture_readback = {
            "proof_selection": selection, "canonical_receipt": decode_json(raw),
            "observed_final": observed["final"], "delivery_selected_range": selected_range,
            "delivery_operation_id": operation["id"], "delivery_result_id": operation["result_id"],
            "delivery_result_reference": result_ref, "delivery_result": delivered,
            "observed_receiver_ref": oid(self.bare), "observed_unselected_ref": oid(self.bare_other),
            "original_ref_and_index_preserved": True, "receiving_staged_and_unstaged_preserved": True,
            "receiving_readback_preserved_checkpoint_and_refs": True,
            "receiving_active_claim_after_delivery": receiver.active_at(receiver.view),
        }

    def test_full_sha256_identity_and_distinct_git_objects(self):
        selection = self.prepare_proof("sha256")
        self.assertEqual(len(self.final), 64)
        self.assertEqual(self.verify(selection)["final"]["source"], self.final)
        final = self.repo.commit_info(self.final)
        new_parent = self.commit_object(final["tree"], [self.base], "Different parent, same tree")
        alternate_objects = {
            "message": self.commit_object(final["tree"], final["parents"], "Changed message"),
            "ordered_parents": self.commit_object(final["tree"], final["parents"][::-1], "Reversed parents"),
            "same_tree_parent": self.commit_object(final["tree"], [self.source, new_parent], "Different parents"),
            "changed_tree": self.commit_object(self.repo.commit_info(self.base)["tree"],
                                               final["parents"], "Changed tree"),
        }
        before = self.refs(), self.scoped_anchor().read_bytes()
        for name, candidate in alternate_objects.items():
            with self.subTest(name=name), self.held("final_review_identity"):
                self.verify(selection, observed_final=candidate)
        with self.held("invalid_object"):
            self.verify(selection, observed_final=self.final[:12])
        with self.held("final_review_identity"):
            self.verify(selection, observed_final=final["tree"])
        self.assertEqual(before, (self.refs(), self.scoped_anchor().read_bytes()))

    def test_required_graph_and_raw_noncommit_are_observed(self):
        selection = self.prepare_proof()
        before = self.refs()
        final = self.repo.commit_info(self.final)
        shallow = self.repo.common / "shallow"
        shallow.write_text(self.final + "\n", encoding="ascii")
        self.assertEqual(self.repo.commit_info(self.final)["parents"], [])
        try:
            with self.held("final_review_history"):
                self.verify(selection)
        finally:
            shallow.unlink()
        self.assertEqual(self.verify(selection)["final"], final)

        self.owner_acceptance(edit=lambda v: v["scope"].update(basis=self.commit_object(final["tree"], [], "Other history")))
        with self.held("final_review_history"):
            self.issue()
        self.owner_acceptance(edit=lambda v: v["final"].update(source=final["tree"]))
        with self.held("final_review_identity"):
            self.issue(observed_final=final["tree"])
        self.assertEqual(self.refs(), before)

    def test_strict_selected_record_and_current_publication(self):
        selection = self.prepare_proof()
        cp = self.current()
        before = self.refs()
        record_path = cp.store.objects() / (selection["receipt"]["sha256"] + ".json")
        raw = record_path.read_bytes()
        record = decode_json(raw)
        malformed = (encode({**record, "schema_version": 3}),
                     b'{"schema_version":2,' + raw[1:],
                     encode({**record, "grant": False}),
                     encode({**record, "project": "other-project"}))
        with self.held("final_review_receipt"):
            self.verify({**selection, "receipt": reference(encode({**record, "project": "other-project"}))})
        with self.held("final_review_acceptance"):
            self.verify({**selection, "publication": {**selection["publication"], "owner": "wrong-owner"}})
        record_path.write_bytes(b" " + raw)
        try:
            with self.held("final_review_receipt"):
                self.verify(selection)
        finally:
            record_path.write_bytes(raw)

        indexed = selection["receipt"]
        for candidate in malformed:
            cp = self.current()
            alternate = cp.store.put_bytes(candidate)
            cp.store.compare_and_swap(cp.view, {("evidence", selection["key"]): alternate})
            try:
                with self.held("final_review_receipt"):
                    self.verify({**selection, "receipt": alternate})
            finally:
                cp = self.current()
                cp.store.compare_and_swap(cp.view, {("evidence", selection["key"]): indexed})
        accepted = self.owner_record.read_bytes()
        self.owner_record.write_bytes(accepted + b" ")
        try:
            with self.held("final_review_acceptance"):
                self.verify(selection)
        finally:
            self.owner_record.write_bytes(accepted)
        self.assertEqual(self.verify(selection)["receipt"], indexed)
        self.assertEqual(self.refs(), before)

    def test_publication_selection_changed_during_receiving_read_holds(self):
        selection = self.prepare_proof()
        before = self.refs(), self.scoped_anchor().read_bytes()
        canonical = self.owner_record.read_bytes()

        def selected_then_changed(value):
            observed = self.reopen(value)
            self.owner_record.write_bytes(canonical + b" ")
            return observed

        try:
            with self.held("final_review_acceptance"):
                verify_final_review(self.current(self.receiving), selection, observed_final=self.final,
                                    reopen_acceptance=selected_then_changed)
        finally:
            self.owner_record.write_bytes(canonical)
        self.assertEqual(self.verify(selection)["receipt"], selection["receipt"])
        self.assertEqual(before, (self.refs(), self.scoped_anchor().read_bytes()))

    def test_context_changed_during_last_acceptance_read_holds(self):
        selection = self.prepare_proof()
        before = self.refs(), self.scoped_anchor().read_bytes()
        path = self.receiving / ROLE_FILES[1]
        content = path.read_bytes()
        accepted_reads = []

        def change_role_at_last_read(value):
            result = self.reopen(value)
            accepted_reads.append(value)
            if len(accepted_reads) == 2:
                path.write_bytes(content + b"later role context\n")
            return result

        try:
            with self.held("final_review_context") as raised:
                verify_final_review(self.current(self.receiving), selection, observed_final=self.final,
                                    reopen_acceptance=change_role_at_last_read)
            self.assertEqual(raised.exception.result["path"], ROLE_FILES[1])
        finally:
            path.write_bytes(content)
        self.assertEqual(len(accepted_reads), 2)
        self.assertEqual(before, (self.refs(), self.scoped_anchor().read_bytes()))

    def test_context_and_exact_delta_hold_with_affected_scope(self):
        selection = self.prepare_proof()
        paths = (ROLE_FILES[0], "Policies/agent-markdown.md")
        for path in paths:
            with self.subTest(path=path):
                file = self.receiving / path
                content = file.read_bytes()
                file.write_bytes(content + b"changed role or policy context\n")
                try:
                    with self.held("final_review_context") as raised:
                        self.verify(selection)
                    self.assertEqual(raised.exception.result["partition"], "wording")
                    self.assertEqual(raised.exception.result["path"], path)
                finally:
                    file.write_bytes(content)
                self.assertEqual(self.verify(selection)["receipt"], selection["receipt"])

        for name, change in {
            "changed dependency": lambda v: v["scope"]["dependencies"][0].update(sha256="0" * 64),
            "changed preimage": lambda v: v["scope"]["changes"][0].update(before_sha256="0" * 64),
            "changed postimage": lambda v: v["scope"]["changes"][0].update(sha256="0" * 64),
            "mode-only change": lambda v: v["scope"]["changes"][0].update(mode="100755"),
            "incomplete delta": lambda v: (v["scope"].update(changes=[]), v["reviews"][0].update(paths=[])),
            "case alias": lambda v: v["scope"]["dependencies"].insert(0, {"path": "EDITORIAL.md", "sha256": "0" * 64}),
        }.items():
            with self.subTest(name=name):
                self.owner_acceptance(edit=change)
                with self.held("final_review_scope"):
                    self.issue()
        self.owner_acceptance(edit=lambda v: v["reviews"][0].update(paths=["../editorial.md"]))
        with self.held("invalid_path"):
            self.issue()
        self.assertEqual(oid(self.bare), self.base)

    def test_running_failed_and_before_terminal_closure(self):
        self.prepare()
        git(self.receiving, "merge", "--ff-only", self.source)
        reserved, actor = self.start_stock_review()
        before = self.refs()
        self.owner_acceptance()
        with self.held("final_review_incomplete"):
            self.issue()
        with self.held("review_running"):
            self.record_stock_review(reserved, actor, failed_native=True)
        self.owner_acceptance()
        with self.held("final_review_incomplete"):
            self.issue()
        self.assertEqual(self.record_stock_review(reserved, actor)["status"], "review_recorded")

        def stop_before_finish(owner, result):
            self.assertEqual(owner.operation["phase"], "effect_observed")
            self.assertEqual(result["status"], "complete")
            raise Interrupted()

        with patch.object(ScopedCheckpoint, "finish_route", stop_before_finish):
            with self.assertRaises(Interrupted):
                self.stock("advance", self.source)
        receiver = self.current(self.receiving)
        self.assertTrue(source_complete(receiver, self.source, self.source))
        self.owner_acceptance()
        with self.held("checkpoint_operation_pending"):
            self.issue()
        # A different lane can open the same review evidence but cannot close
        # or acquire the original operation. Its proof must also hold.
        with selected_checkpoint(checkpoint(str(self.receiving))) as receiver:
            scoped_request(receiver, "advance", {"source": self.source, "final_review": self.approval}, {})
            with self.held("final_review_incomplete"):
                observed_call(receiver, lambda: issue_final_review(receiver, self.approval,
                    observed_final=self.final, reopen_acceptance=self.reopen))
        self.assertEqual(self.stock("advance", self.source)["status"], "complete")
        self.owner_acceptance()
        selected = self.issue()
        with selected_checkpoint(checkpoint(str(self.root))) as owner:
            scoped_request(owner, "advance", {"source": self.source, "unrelated_intent": True}, {})
            self.assertEqual(self.verify(selected)["receipt"], selected["receipt"])
            owner.finish_route({"status": "complete", "fixture": "unrelated original-lane operation"})
        self.assertEqual(self.refs(), before)

    def test_blocked_stock_review_does_not_supply_completed_evidence(self):
        self.prepare()
        reserved, actor = self.start_stock_review()
        self.assertEqual(self.record_stock_review(reserved, actor, blocked=True)["status"], "review_recorded")
        self.assertEqual(self.stock("advance", self.source)["status"], "pending")
        self.owner_acceptance()
        with self.held("final_review_incomplete"):
            self.issue()
        self.assertEqual(oid(self.bare), self.base)

    def test_interrupted_index_publication_and_exact_retry_preserve_other_lane(self):
        self.prepare()
        self.finish_stock_reviews()
        self.owner_acceptance()
        self.write_sibling_change()
        before = self.refs()

        from project_commit_git import CheckpointStore
        original = CheckpointStore.compare_and_swap
        checkpoints = []

        def interrupt(store, view, updates, **kwargs):
            proof_keys = [key for key in updates if key[0] == "evidence"]
            if not proof_keys:
                return original(store, view, updates, **kwargs)
            (index, key), = proof_keys
            witnesses = {"key": key, "receipt": updates[index, key], "publication": self.approval}
            self.assertEqual(store.get_bytes(witnesses["receipt"]), encode(decode_json(store.get_bytes(witnesses["receipt"]))))
            if not checkpoints:
                with self.held("final_review_receipt"):
                    self.verify(witnesses)
                sibling_before = self.refs()[2:4]
                self.assertEqual(self.begin_scoped(self.receiving, push_mode=True)["status"], "ready")
                self.assertEqual(self.refs()[2:4], sibling_before)
                checkpoints.append(witnesses)
                raise Interrupted()
            updated = original(store, view, updates, **kwargs)
            checkpoints.append(witnesses)
            self.assertEqual(self.verify(witnesses)["receipt"], witnesses["receipt"])
            raise Interrupted()

        with patch.object(CheckpointStore, "compare_and_swap", interrupt):
            for _ in range(2):
                with self.assertRaises(Interrupted):
                    self.issue()
        self.assertEqual(checkpoints[0], checkpoints[1])
        self.assertEqual(self.issue(), checkpoints[0])
        self.assertEqual(self.issue(), checkpoints[0])
        self.assertEqual(self.refs(), before)
        self.assertEqual((self.receiving / "unrelated.md").read_text(), "newer worktree content\n")

    def write_sibling_change(self):
        path = self.receiving / "unrelated.md"
        path.write_text("separately staged content\n")
        git(self.receiving, "add", "--", "unrelated.md")
        path.write_text("newer worktree content\n")
