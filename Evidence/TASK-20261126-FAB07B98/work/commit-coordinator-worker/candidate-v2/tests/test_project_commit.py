"""Scoped Git, native delivery binding, and owner recovery regression fixtures."""
from __future__ import annotations

import hashlib
import importlib.util
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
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

    def direct_commit(self, path, text):
        self.write(path, text)
        git(self.root, "add", "--", path)
        git(self.root, "commit", "-m", "independent source")
        return oid(self.root)

    def start_review(self, source=None):
        reserved = self.call("next-review", status="review_reserved")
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

    def deliver(self, reserved, actor, *, subjects=None, bind=True, finish=True):
        source, token = reserved["packet"]["source"], reserved["token"]
        if subjects is None:
            subjects = [{"id": "editorial", "scope": "Fixture wording only", "paths": reserved["packet"]["paths"],
                         "evidence": [], "memory": {"decision": "none", "reason": "No durable finding."},
                         "ontology": {"decision": "none", "reason": "Meaning stayed the same."},
                         "wiki": {"decision": "none", "reason": "No generator input changed."}}]
        decision = self.json_file("decision.json", {"source": source, "packet_sha256": reserved["packet_sha256"],
                                                    "actor": actor, "subjects": subjects})
        final = f"Fixture output {digest(Path(decision).read_bytes())}" if bind else "Fixture without exact output."
        receipt = self.json_file("completed.json", {"tool": "collaboration.list_agents", "result": {
            "agents": [{"agent_name": actor, "agent_status": {"completed": final}}]}})
        result = self.call("record-review", source, "--token", token, "--receipt", receipt, "--decision", decision)
        if finish and result["status"] == "review_recorded":
            return self.call("advance", source)
        return result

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


    @unittest.skipUnless(OWNERS_AVAILABLE, "Run with the installed project owner packages")
    def test_real_generator_only_refresh_leaves_science_and_memory_unwritten(self):
        self.load_owners()
        helper = ".agents/skills/ontology/scripts/ontology_wiki.py"
        source = self.direct_commit(helper, (self.root / helper).read_bytes() + b"\n# Generator fixture version.\n")
        status = self.owner_call("ontology", "health", "--scope", "canonical")
        self.assertEqual(status["generated"]["build-wiki"]["status"], "stale")
        self.begin()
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



if __name__ == "__main__":
    unittest.main()

