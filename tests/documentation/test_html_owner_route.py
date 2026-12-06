"""Exercise real Task, Git, queue and HTML owner reads in disposable fixture data."""
from copy import deepcopy
from datetime import datetime, timezone
from hashlib import sha256
import json
from pathlib import Path
import shutil
import sys
from types import SimpleNamespace
import unittest

from test_html_build import FIGURE, GUIDE, ROOT, STAGED_FIGURE, build, git, put, request

sys.path[:0] = [
    str(ROOT / ".agents/skills/curate/scripts"),
    str(ROOT / ".agents/skills/agent-task/tests"),
]
import test_orchestration_state as task_fixture
import curator_documentation
from curator import Application
from curator_classification import classify_target
from curator_events import catch_up_signal, commit_signal, make_event
from curator_git import LocalGit
from curator_policy import PolicyError, canonical, digest
from curator_products import next_operation, plan
from curator_queue import DeliveryQueue

CANDIDATE = "documentation.html.candidate"
VALIDATE = "documentation.html.validate"
OWNERSHIP = "document-ownership.json"
RECIPE = "inputs/build-request.json"
STAGE = "work/candidate"
ACTOR = "/root/manager1"
EXPIRY = "2099-01-01T00:00:00Z"


def content_hash(raw):
    return sha256(raw).hexdigest()


class HtmlOwnerRoute(unittest.TestCase):
    def setUp(self):
        # This stock Task fixture exercises real Task transactions with synthetic native observations.
        task = task_fixture.OrchestrationTests("test_legacy_and_v2_read_only_and_strict_keys")
        task.setUp()
        self.addCleanup(task.tearDown)
        self.task = task
        self.root = task.root
        input_root = self.root.with_name("renderer-inputs")
        self.recipe = request(input_root)
        for path in input_root.iterdir():
            path.rename(self.root / path.name)
        input_root.rmdir()
        put(self.root, RECIPE, canonical(self.recipe) + b"\n")
        put(self.root, OWNERSHIP, (ROOT / OWNERSHIP).read_bytes())
        git(self.root, "branch", "-M", "main")
        git_executable = Path(shutil.which("git")).resolve(strict=True)
        self.git_ref = {"path": str(git_executable), "sha256": content_hash(git_executable.read_bytes())}
        self.git_owner = LocalGit(self.root, self.git_ref["path"], self.git_ref["sha256"])
        self.head = self.git_owner.head()
        self.paths = ["curator.yaml", OWNERSHIP, "inputs", "sources", "tools/documentation",
                      "docs/human", "LICENSE-CODE", "work", "control_records/curator/events"]
        self.cost = {"model_calls": 0, "work_seconds": 30, "candidate_bytes": 1_000_000, "concurrent_agents": 0}
        self.authority = {"id": "fixture-authority", "sha256": "b" * 64}
        self.policy = {
            "schema_version": 1, "module_id": "project-curator", "module_version": "1.0.0",
            "project": {"id": "fixture-research", "repository_id": self.git_owner.repository_id,
                        "coordination_root": str(self.root)},
            "branches": [self.head["branch"]],
            "controller": {"kind": "curator", "charter": {"path": "CURATOR.md", "sha256": "d" * 64}},
            "runtime": {"backend": "codex-app-server-v2", "executable": self.git_ref["path"],
                        "sha256": "a" * 64, "schema_sha256": "a" * 64, "profile_sha256": "a" * 64,
                        "model": "test admission data", "effort": "test admission data"},
            "accepted_policy": {"id": "fixture-policy", "edition": "one", "sha256": "c" * 64, "expires_at": EXPIRY},
            "entitlements": [self.authority], "autonomous_write": False,
            "schedule": {"enabled": False, "debounce_seconds": 0, "catch_up_seconds": 0,
                         "dependency_cadence_seconds": 0},
            "bounds": self.cost,
            "trusted_sources": [build.reference("tools/documentation/html_build.py",
                                                (ROOT / "tools/documentation/html_build.py").read_bytes())],
            "tools": [CANDIDATE, VALIDATE], "network": [], "notifications": {"enabled": False, "destinations": []},
            "service_installed": False, "hook_installed": False, "capabilities": [],
        }
        self.policy_path = self.root / "curator.yaml"
        self.write_policy()
        self.queue = DeliveryQueue(self.root, "fixture-research", self.git_owner.repository_id)
        self.wake = self.enqueue()
        files, receipt = build.build_bundle(self.root, self.recipe)
        (self.root / STAGE).parent.mkdir()
        build.write_stage(self.root, self.root / STAGE, files, receipt)

    def write_policy(self):
        self.policy_path.write_bytes(canonical(self.policy) + b"\n")

    def event_context(self, **changes):
        return {"project_id": "fixture-research", "repository_id": self.git_owner.repository_id,
                "coordination_root": str(self.root), "branch": self.head["branch"], "snapshot": "e" * 64,
                "policy_sha256": digest(self.policy), "source_sha256": "f" * 64, **changes}

    def enqueue(self, *, previous=None, branch=None):
        now = datetime.now(timezone.utc).isoformat()
        context = self.event_context() if branch is None else self.event_context(branch=branch)
        if previous is None:
            event = commit_signal(context, self.head["commit"], created_at=now)
        else:
            event = catch_up_signal(context, previous, self.head["commit"], created_at=now)
        receipt = self.queue.enqueue(event)
        return {key: receipt[key] for key in ("event_id", "sha256")}

    def file_ref(self, name):
        return build.reference(name, (self.root / name).read_bytes())

    def selection(self, tool, *, wake=None):
        payload = {"schema_version": 1, "candidate_id": "reading-fixture"}
        envelope = {"operation_id": "fixture-operation", "payload": payload, "payload_sha256": digest(payload)}
        arguments = {"root": str(self.root), "candidate_id": payload["candidate_id"], "recipe": self.file_ref(RECIPE),
                     "ownership_sha256": self.file_ref(OWNERSHIP)["sha256"], "event": wake or self.wake,
                     "git": self.git_ref}
        if tool == VALIDATE:
            arguments["bundle"] = self.file_ref(STAGE + "/bundle-result.json")
        identity = {"project_id": "fixture-research", "repository_id": self.git_owner.repository_id,
                    "coordination_root": str(self.root)}
        operation = {**identity, "branch": self.head["branch"], "class": "documentation", "paths": list(self.paths),
                     "tools": [tool], "network": [], "payload_sha256": envelope["payload_sha256"],
                     "automatic": False, "cost": self.cost}
        entitlement = {**identity, **self.authority, "policy_sha256": "c" * 64, "branches": [self.head["branch"]],
                       "permissions": ["documentation"], "paths": list(self.paths), "tools": [CANDIDATE, VALIDATE],
                       "network": [], "expires_at": EXPIRY}
        state = self.task.state
        binding = {"task_id": state["task_id"], "revision": state["revision"],
                   "execution_id": state["orchestration"]["execution_id"],
                   "generation": state["orchestration"]["generation"]}
        policy_hash = digest(self.policy)
        selected = {"schema_version": 1, "tool": tool, "enabled": True, "actor": ACTOR, "automatic": False,
                    "policy_sha256": policy_hash, "payload_sha256": envelope["payload_sha256"],
                    "owner_arguments_sha256": digest(arguments), "operation": operation, "entitlement": entitlement,
                    "task_binding": binding,
                    "observation": {"root_available": True, "runtime_available": True, "proof_current": True,
                                    "supported_bounds": self.cost, "policy_sha256": policy_hash}}
        return envelope, selected, arguments

    def application(self, selected, arguments, *, use_renderer=True):
        modules = {"curator_documentation": curator_documentation}
        if use_renderer:
            modules["html_build"] = build
        indexed_args = {} if arguments is None else {"fixture-operation": arguments}
        return Application(None, policy_path=self.policy_path, accepted_operations={"fixture-operation": selected},
                           task_owner=task_fixture.task_state, task_folder=self.task.folder,
                           operation_owners=modules, operation_arguments=indexed_args)

    def files(self):
        return {path.relative_to(self.root).as_posix(): content_hash(path.read_bytes())
                for path in self.root.rglob("*") if path.is_file() and not path.is_symlink()}

    def hold(self, code, fixture, *, origin="manual", actor=ACTOR, context=None, use_renderer=True):
        envelope, selected, arguments = fixture
        before = self.files()
        with self.assertRaises(PolicyError) as raised:
            self.application(selected, arguments, use_renderer=use_renderer).run(
                "update", envelope, actor=actor, context=context, origin=origin)
        self.assertEqual(raised.exception.code, code)
        self.assertEqual(before, self.files())

    def test_commit_and_catch_up_use_actual_owner_and_leave_delivery_pending(self):
        envelope, selected, arguments = self.selection(CANDIDATE)
        before = self.files()
        candidate = self.application(selected, arguments).run("update", envelope, actor=ACTOR)
        self.assertEqual(candidate["state"], "pending_review")
        self.assertEqual(candidate["wake"]["kind"], "commit")
        self.assertEqual(before, self.files())
        targets = {row["path"]: row["sha256"] for row in candidate["targets"]}
        expected = {build.LANDING, build.STYLE, GUIDE, build.COLLECTION, STAGED_FIGURE}
        expected.update(build.manifest_path(identity, candidate)
                        for identity in ("guide", "reading") for candidate in (False, True))
        self.assertEqual(targets.keys(), expected)
        self.assertEqual(targets[GUIDE], self.file_ref(STAGE + "/" + GUIDE)["sha256"])
        self.assertEqual(targets[STAGED_FIGURE], self.file_ref(STAGE + "/" + STAGED_FIGURE)["sha256"])
        self.assertNotIn("sources/measurement.txt", targets)
        self.assertEqual(len(set(targets.values())), len(targets))

        prior = self.head["commit"]
        git(self.root, "commit", "--allow-empty", "-qm", "An unrelated descendant")
        self.head = self.git_owner.head()
        self.hold("html_head_changed", self.selection(VALIDATE))
        envelope, selected, arguments = self.selection(VALIDATE, wake=self.enqueue(previous=prior))
        before = self.files()
        validated = self.application(selected, arguments).run("update", envelope, actor=ACTOR)
        self.assertEqual(validated["state"], "validated")
        self.assertEqual(validated["review_state"], "pending_review")
        self.assertEqual(validated["wake"]["kind"], "catch_up")
        self.assertEqual(validated["head"], self.head)
        self.assertEqual(validated["project_id"], "fixture-research")
        self.assertEqual(validated["stage_receipt"], arguments["bundle"])
        self.assertEqual(validated["content_snapshots"], candidate["content_snapshots"])
        self.assertEqual({row["snapshot"] for row in validated["content_snapshots"]}, {prior})
        self.assertNotEqual(validated["head"]["commit"], prior)
        self.assertEqual(validated["bundle_sha256"], candidate["bundle_sha256"])
        self.assertEqual(validated["files"], candidate["files"])
        self.assertEqual((validated["model_calls"], validated["canonical_writes"]), (0, 0))
        self.assertEqual(before, self.files())
        self.assertTrue(all(row["status"] == "pending" for row in self.queue.status()))

    def test_exact_selection_and_current_authority(self):
        cases = [
            ("operation_unaccepted", lambda r, s, a: s.update(tool="documentation.html.publish")),
            ("html_disabled", lambda r, s, a: s.update(enabled=False)),
            ("html_version", lambda r, s, a: s.update(schema_version=True)),
            ("task_changed", lambda r, s, a: s["task_binding"].update(revision=1)),
            ("operation_actor", lambda r, s, a: s.update(actor="/root/unselected")),
            ("operation_changed", lambda r, s, a: r["payload"].update(candidate_id="changed")),
            ("operation_arguments_changed", lambda r, s, a: a["recipe"].update(sha256="0" * 64)),
            ("policy_changed", lambda r, s, a: s.update(policy_sha256="0" * 64)),
            ("runtime_proof_required", lambda r, s, a: s["observation"].update(proof_current=False)),
            ("permission_denied", lambda r, s, a: s["entitlement"].update(permissions=["analysis"])),
            ("entitlement_expired", lambda r, s, a: s["entitlement"].update(expires_at="2000-01-01T00:00:00Z")),
            ("entitlement_scope", lambda r, s, a: s["entitlement"]["paths"].remove("sources")),
            ("owner_permission", lambda r, s, a: s["operation"].update(network=["internet"])),
            ("html_scope", lambda r, s, a: s["operation"]["paths"].remove("sources")),
            ("html_scope", lambda r, s, a: s["operation"]["paths"].remove("control_records/curator/events")),
        ]
        for code, mutate in cases:
            with self.subTest(code=code):
                envelope, selected, arguments = fixture = self.selection(CANDIDATE)
                mutate(envelope, selected, arguments)
                self.hold(code, fixture)
        envelope, selected, arguments = self.selection(CANDIDATE)
        arguments["root"] = str(self.root.parent)
        selected["owner_arguments_sha256"] = digest(arguments)
        self.hold("html_root", (envelope, selected, arguments))
        self.hold("operation_owner_unavailable", self.selection(CANDIDATE), use_renderer=False)
        self.hold("operation_owner_unavailable", (envelope, selected, None))
        self.hold("operation_actor", self.selection(CANDIDATE), context=SimpleNamespace(thread_id="/root/other"))

    def test_selected_automatic_operation_uses_the_same_read_only_owner(self):
        self.policy["schedule"]["enabled"] = True
        self.policy["autonomous_write"] = True
        self.write_policy()
        envelope, selected, arguments = self.selection(CANDIDATE, wake=self.enqueue())
        selected["automatic"] = selected["operation"]["automatic"] = True
        before = self.files()
        result = self.application(selected, arguments).run("update", envelope, actor=ACTOR, origin="automatic")
        self.assertEqual(result["state"], "pending_review")
        self.assertEqual(result["canonical_writes"], 0)
        self.assertEqual(before, self.files())
        self.assertTrue(all(row["status"] == "pending" for row in self.queue.status()))

    def test_unknown_and_stale_deliveries_and_disabled_automatic_request(self):
        path = self.file_ref(RECIPE)
        wrong_kind = make_event(self.event_context(), "manual_correction", "fixture-correction",
                                {"request": {"owner": "project", **path}}, created_at="2026-12-02T00:00:00Z")
        wrong = self.queue.enqueue(wrong_kind)
        wake = {key: wrong[key] for key in ("event_id", "sha256")}
        self.hold("documentation_wake_kind", self.selection(CANDIDATE, wake=wake))
        self.hold("documentation_wake_scope", self.selection(CANDIDATE, wake=self.enqueue(branch="refs/heads/other")))
        self.hold("documentation_wake_identity", self.selection(CANDIDATE, wake={**self.wake, "sha256": "5" * 64}))
        envelope, selected, arguments = self.selection(CANDIDATE)
        selected["automatic"] = selected["operation"]["automatic"] = True
        self.hold("html_disabled", (envelope, selected, arguments), origin="automatic")

    def test_stage_membership_bytes_and_compatibility_boundaries(self):
        fixture = self.selection(VALIDATE)
        root = self.root / STAGE
        extra = root / "unsigned.html"
        extra.write_text("Unsigned fixture")
        self.hold("html_stage_membership", fixture)
        extra.unlink()
        guide = root / GUIDE
        original = guide.read_bytes()
        guide.write_bytes(b" " * len(original))
        self.hold("html_stage_changed", fixture)
        guide.write_bytes(original)
        guide.unlink()
        guide.symlink_to((root / build.COLLECTION).resolve())
        self.hold("file_open_held", fixture)
        guide.unlink()
        guide.write_bytes(original)
        receipt = root / "bundle-result.json"
        receipt.write_bytes(receipt.read_bytes() + b" ")
        self.hold("html_source_changed", fixture)
        self.hold("html_candidate_changed", self.selection(VALIDATE))

    def test_offline_profile_validation_and_required_product_independence(self):
        kinds = ["canonical", "recertify", "memory.reindex", "ontology.compile", "ontology.wiki"]
        products = [dict(id=f"required-{i}", route=route, required=True, enabled=True,
                         present=True, current=True, input_sha256="a" * 64, dependencies=[])
                    for i, route in enumerate(kinds)]
        snapshot = "b" * 64
        baseline = plan(products, snapshot)
        inputs = {row["id"]: row["input_sha256"] for row in products}
        self.assertEqual(next_operation(baseline, current_snapshot=snapshot, inputs=inputs)["state"], "current")
        variants = (
            ("inputs/guide.json", b"#evidence", b"#missing-link"),
            (build.STYLE, b"/* fixture */", b"@import 'https://example.invalid/style.css';"),
            (FIGURE, b"<title>", b"<script></script><title>"),
            ("inputs/guide.json", b"<mi>x</mi>", b"<annotation>x</annotation>"),
        )
        for name, present, replacement in variants:
            with self.subTest(path=name, replacement=replacement):
                raw = (self.root / name).read_bytes()
                bad = raw.replace(present, replacement) if present in raw else raw + b"\n" + replacement
                self.assertNotEqual(raw, bad)
                put(self.root, name, bad)
                recipe = deepcopy(self.recipe)
                for entry in [*recipe["pages"], recipe["collection"]]:
                    for dependency in entry["build"]["dependencies"]:
                        if dependency["ref"]["path"] == name:
                            dependency["ref"] = self.file_ref(name)
                put(self.root, RECIPE, canonical(recipe) + b"\n")
                self.hold("html_build_held", self.selection(CANDIDATE))
                self.assertEqual(plan(products, snapshot), baseline)
                self.assertEqual(next_operation(baseline, current_snapshot=snapshot, inputs=inputs)["state"], "current")
                put(self.root, name, raw)
        stale_graph = {**products[0], "id": "optional-html", "required": False, "route": CANDIDATE,
                       "present": False, "current": False}
        with self.assertRaises(PolicyError) as raised:
            plan(products + [stale_graph], snapshot)
        self.assertEqual(raised.exception.code, "product_identity")
        self.assertEqual(plan(products, snapshot), baseline)

    def test_selected_recipe_must_join_the_authorized_project(self):
        foreign = deepcopy(self.recipe)
        for entry in [*foreign["pages"], foreign["collection"]]:
            entry["project_id"] = "foreign-project"
        build.build_bundle(self.root, foreign)
        put(self.root, RECIPE, canonical(foreign) + b"\n")
        self.hold("html_project", self.selection(CANDIDATE))
        self.hold("html_project", self.selection(VALIDATE))

    def test_generated_registration_never_grants_generic_source_edits(self):
        content = (self.root / STAGE / GUIDE).read_bytes()
        ownership = json.loads((self.root / OWNERSHIP).read_bytes())
        result = classify_target(ownership, {"id": "html-reading-collection", "path": GUIDE,
                                              "sha256": content_hash(content)}, [[0, len(content)]], {GUIDE: content})
        self.assertEqual(result, {"state": "held", "code": "source_changed"})
        entry = next(item for item in ownership["entries"] if item["id"] == "html-reading-collection")
        entry["path"] = "docs/human/*"
        put(self.root, OWNERSHIP, canonical(ownership) + b"\n")
        self.hold("html_ownership", self.selection(CANDIDATE))


if __name__ == "__main__":
    unittest.main()
