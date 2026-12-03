"""Isolated owner-entry checks. Host and native receipts are deterministic fixtures."""

import argparse
from dataclasses import replace
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

SKILLS = Path(__file__).resolve().parents[2]
OWNER_PATHS = [SKILLS / name / "scripts" for name in (
    "pursue-goal", "agent-task", "to-trd", "to-implementation-plan",
)]
sys.path[:0] = [str(path) for path in OWNER_PATHS]

import goal_owner_bridge as bridge
import goal_recovery as recovery
import plan_state as plan
import task_state as task
import trd
from goal_authority import reserve_decision
from goal_state import ActorObservation, GoalError, GoalStore, UserInvocation, digest, sha256, utc_now


class OwnerIntegrationTests(unittest.TestCase):
    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name).resolve()
        subprocess.run(["git", "init", "--quiet", "--initial-branch=fixture", str(self.root)], check=True)
        self.file("project.json", {"project_id": "goal-fixture"})
        self.evidence = self.file("fixture-evidence.json", {"purpose": "deterministic owner tests"})
        native = self.file(".sys4ai/pursue-goal/native-fixture.json", {"purpose": "synthetic observation"})
        self.actor = ActorObservation(actor="/root", generation=1, session="fixture-session",
                                      observed_at=utc_now(), evidence=native)
        self.store = GoalStore(self.root)
        self.trds = trd.Store(self.root, "UTC")
        self.plans = plan.resolve_context(str(self.root), "Implementation_Plans")
        self.tasks = self.root / "Tasks"
        self.tasks.mkdir()
        (self.tasks / "INDEX.md").write_text(task.render_index_markdown([], task.now_local()))
        self.payload = json.loads((SKILLS / "to-trd/assets/example-input.json").read_bytes())
        scope = {"objective": "Run the bounded deterministic owner fixture.", "criteria": {"owner": "Reopen owner effects."},
                 "scientific_scope": {"mode": "fixed-assumption-audit", "protected_premises": ["Exact owner gates"],
                                      "target": "Local validation"},
                 "exclusions": ["Actual native or external work"], "resource_limits": {"time_seconds": 120},
                 "continuation": "explicit-resume", "destination": None,
                 "grants": [{"owner": owner, "operation": operation, "paths": [path]}
                            for owner, operations, path in (
                                ("trd", ("create", "set-status", "recover-lock", "recover-projections"), "TRDs"),
                                ("plan", ("create", "set-status", "recover-lock", "recover-projections"), "Implementation_Plans"),
                                ("task", ("new", "manager-reserve", "recover-lock", "recover-transaction"), "Tasks"),
                            ) for operation in operations]}
        invocation = UserInvocation(action="start", goal_id="fixture", event_id="case-start", message_sha256="a" * 64,
                                    observed_at=utc_now(), request_sha256=digest(scope))
        self.store.create("fixture", scope, invocation=invocation, actor=self.actor)

    def file(self, name, value):
        file = self.root / name
        file.parent.mkdir(parents=True, exist_ok=True)
        raw = (json.dumps(value, sort_keys=True) + "\n").encode()
        file.write_bytes(raw)
        return {"path": name, "sha256": sha256(raw)}

    def reserve(self, call, evidence=None):
        current = self.store.show("fixture")
        return reserve_decision(self.store, "fixture", current.revision, current.sha256,
                                actor=self.actor, call=call, evidence=evidence or [self.evidence],
                                rationale="Deterministic exact owner test request.")

    def host(self, reference, *, observe=None, verify=None, recovering=False):
        return bridge.delegated(self.store, reference, recovering=recovering,
                                observe=observe or (lambda *_: self.actor), verify=verify or (lambda *_: True))

    def current(self, reference):
        return self.store.show("fixture").state["operations"][reference["operation_id"]]["status"]

    def result(self, reference, call, target_id, revision, receipt):
        current = self.store.show("fixture")
        owner = call["owner"]
        observation = {"owner": owner, "target_id": target_id, "revision": revision, "observed_at": utc_now(),
                       "receipt": receipt, "operation_id": reference["operation_id"]}
        if target_id != call["target"]["id"]:
            observation["create_readback"] = self.file("create-readback.json", {
                "schema_version": 1, "owner": owner, **reference, "receipt": receipt,
                "target_id": target_id, "create_identity": call["target"]["id"],
            })
        return self.store.reconcile_operation("fixture", current.revision, current.sha256, actor=self.actor,
                                              operation_id=reference["operation_id"], outcome="committed",
                                              observation=observation)

    def approved_trd(self):
        draft = self.trds.create(self.payload)["document"]
        return self.trds.set_status(draft["trd_id"], draft["sha256"], "trd_done", "Reviewed the fixture baseline.", True)["document"]

    def plan_input(self, source):
        payload = json.loads((SKILLS / "to-implementation-plan/assets/example-input.json").read_bytes())
        payload["sources"][0].update(kind="trd", locator=source["path"], digest="sha256:" + source["sha256"],
                                      external_id=source["trd_id"], provenance_mode="agent_inspected",
                                      inspection_method="direct_text")
        self.file("plan-input.json", payload)
        return payload, argparse.Namespace(input=str(self.root / "plan-input.json"))

    def status_args(self, current, status, confirmed=False):
        return argparse.Namespace(selector=current.plan["plan_id"], expect_revision=current.plan["revision"],
                                  expect_sha256=current.sha256, status_value=status,
                                  reason="Recorded the exact fixture decision.", confirmed=confirmed)

    def plan_record(self):
        return plan.discover_managed_plans(self.plans)[0][0]

    def plan_call(self, record, status, reason):
        return bridge.existing_call("plan", "set-status", record.plan["plan_id"],
                                    record.canonical_path.relative_to(self.root).as_posix(), record.plan["revision"],
                                    record.sha256, {"status": status, "reason": reason},
                                    paths=(record.path.relative_to(self.root).as_posix(), "Implementation_Plans/INDEX.md"))

    def test_trd_requires_actual_actor_and_exact_call(self):
        call = bridge.create_call("trd", "create", self.payload, "TRDs")
        reference = self.reserve(call)
        with self.host(reference, observe=lambda *_: {"actor": "/root"}), self.assertRaisesRegex(trd.TrdError, "native actor"):
            self.trds.create(self.payload)
        with self.host(reference, observe=lambda *_: replace(self.actor, generation=2)), self.assertRaisesRegex(trd.TrdError, "session differs"):
            self.trds.create(self.payload)
        with self.host(reference), self.assertRaisesRegex(trd.TrdError, "arguments changed"):
            self.trds.create(dict(self.payload, title="Changed fixture title"))
        self.assertEqual(self.current(reference), "reserved")
        self.assertEqual(list(self.trds.folder.glob("trd_*.md")), [])
        with self.host(reference):
            receipt = self.trds.create(self.payload)["document"]
        self.assertEqual(self.current(reference), "committing")
        records, _ = self.trds.read()
        readback = records[0].summary()
        self.assertEqual(readback["sha256"], receipt["sha256"])
        self.result(reference, call, readback["trd_id"], 1, {"path": readback["path"], "sha256": readback["sha256"]})

    def test_plan_requires_current_approved_source_and_separate_execution(self):
        source = self.approved_trd()
        payload, args = self.plan_input(source)
        create_call = bridge.create_call("plan", "create", payload, "Implementation_Plans")
        reference = self.reserve(create_call)
        with self.host(reference):
            plan.handle_create(self.plans, args)
        created = self.plan_record()
        self.result(reference, create_call, created.plan["plan_id"], 1,
                    {"path": created.canonical_path.relative_to(self.root).as_posix(), "sha256": created.sha256})
        args = self.status_args(created, "ready")
        ready_call = self.plan_call(created, "ready", args.reason)
        reference = self.reserve(ready_call)
        with self.host(reference, verify=lambda *_: False), self.assertRaisesRegex(plan.AppError, "prerequisite"):
            plan.handle_set_status(self.plans, args)
        self.assertEqual(self.plan_record().plan["status"], "draft")
        with self.host(reference):
            plan.handle_set_status(self.plans, args)
        ready = self.plan_record()
        self.assertEqual(ready.plan["status"], "ready")
        with self.assertRaisesRegex(plan.AppError, "confirmed"):
            plan.handle_set_status(self.plans, self.status_args(ready, "in_progress"))

    def test_task_creation_requires_exact_executing_plan(self):
        payload, args = self.plan_input(self.approved_trd())
        plan.handle_create(self.plans, args)
        plan.handle_set_status(self.plans, self.status_args(self.plan_record(), "ready", confirmed=True))
        ready = self.plan_record()
        new = {"name": "Owner fixture", "description": "Reopen the isolated Task owner result.",
               "definition_of_done": ["Observe the current result."], "orchestration_enabled": True}
        task_call = bridge.create_call("task", "new", new, "Tasks")
        ready_ref = {"path": ready.canonical_path.relative_to(self.root).as_posix(), "sha256": ready.sha256}
        decision = self.reserve(task_call, evidence=[ready_ref])
        with self.host(decision), self.assertRaisesRegex(task.TaskError, "executable plan"):
            task.command_new(self.root, self.tasks, new)
        self.assertEqual(self.current(decision), "reserved")
        self.assertEqual(list(self.tasks.glob("Task-*")), [])

    def test_task_creation_reopens_in_progress_plan_and_publishes_schema_two(self):
        _payload, args = self.plan_input(self.approved_trd())
        plan.handle_create(self.plans, args)
        for status in ("ready", "in_progress"):
            plan.handle_set_status(self.plans, self.status_args(self.plan_record(), status, confirmed=True))
        executing = self.plan_record()
        exact_plan = {"path": executing.canonical_path.relative_to(self.root).as_posix(), "sha256": executing.sha256}
        new = {"name": "Exact Task fixture", "description": "Read the plan before admitting a native Task.",
               "definition_of_done": ["Observe the exact Task result."], "orchestration_enabled": True}
        call = bridge.create_call("task", "new", new, "Tasks")
        reference = self.reserve(call, evidence=[exact_plan])
        with self.host(reference):
            receipt = task.command_new(self.root, self.tasks, new)
        self.assertEqual(self.current(reference), "committing")
        readback = task.command_show(self.root, self.tasks, receipt["task_id"])
        self.assertEqual(readback["task"]["schema_version"], 2)
        self.assertEqual(readback["task"]["orchestration"]["stage"], "unassigned")

    def test_trd_projection_repair_preserves_committed_preimage(self):
        call = bridge.create_call("trd", "create", self.payload, "TRDs")
        original = self.reserve(call)
        atomic_write = self.trds.atomic_write

        def fail_index(path, *args, **kwargs):
            if path.name == "INDEX.md":
                raise OSError("projection fixture fault")
            atomic_write(path, *args, **kwargs)

        with self.host(original), patch.object(self.trds, "atomic_write", side_effect=fail_index):
            with self.assertRaisesRegex(trd.TrdError, "but INDEX.md"):
                self.trds.create(self.payload)
        before = self.trds.read()[0][0]
        arguments = {"original": original, "document_id": before.meta["trd_id"],
                     "document_sha256": before.sha256, "index_sha256": None}
        repair = bridge.existing_call("trd", "recover-projections", before.meta["trd_id"],
                                      before.path.relative_to(self.root).as_posix(), 1, before.sha256, arguments,
                                      paths=("TRDs/INDEX.md",))
        pending = self.store.show("fixture")
        instruction = recovery.reserve_recovery(self.store, original, pending.revision, pending.sha256,
                                                actor=self.actor, call=repair, evidence=[self.evidence])
        with self.host(instruction, recovering=True):
            self.assertTrue(self.trds.reindex(recovery=arguments)["index_updated"])
        after, warnings = self.trds.read()
        self.assertEqual(warnings, [])
        self.assertEqual(after[0].sha256, before.sha256)
        self.assertEqual(after[0].meta["revision"], 1)

    def test_collaboration_successor_preserves_protected_versioned_owner(self):
        sys.path.insert(0, str(SKILLS / "collaborate/scripts"))
        self.addCleanup(sys.path.pop, 0)
        from collaboration_install import owner_profiles
        from collaboration_store import CollaborationError
        from collaboration_task import OWNER_PROFILES, _CurrentTaskRead, provider_profile, task_module

        declared = owner_profiles((SKILLS / "collaborate/scripts/collaboration_task.py").read_bytes())
        self.assertEqual(declared, OWNER_PROFILES)
        profile, _ = provider_profile(SKILLS.parents[1])
        self.assertIn(profile, {"current-goal", "current-goal-capacity", "current-goal-capacity-manager",
                                "current-vacuum-clock-capacity", "current-publication-read-v2",
                                "current-approved-research-pdf-v1"})
        self.assertEqual(declared[profile]["versions"], [1, 2])
        for path, checksum in declared[profile]["files"].items():
            source = SKILLS.parents[1] / path
            target = self.root / path
            target.parent.mkdir(parents=True, exist_ok=True)
            self.assertEqual(sha256(source.read_bytes()), checksum)
            shutil.copyfile(source, target)
        owner = task_module(self.root)
        self.assertIsInstance(owner, _CurrentTaskRead)
        self.assertEqual(owner._collaboration_profile, profile)
        self.assertEqual(owner.orch.versioned(lambda _: owner.orch._native_version.get())({"version": 2}), 2)
        bridge_bytes = self.root / ".agents/skills/agent-task/scripts/goal_owner_bridge.py"
        bridge_bytes.write_bytes(bridge_bytes.read_bytes() + b"\n# invalid unreviewed change\n")
        with self.assertRaisesRegex(CollaborationError, "COLLAB_OWNER_UNSUPPORTED"):
            task_module(self.root)

    def test_interrupted_typed_task_transaction_reconciles_original_event(self):
        _payload, args = self.plan_input(self.approved_trd())
        plan.handle_create(self.plans, args)
        for status in ("ready", "in_progress"):
            plan.handle_set_status(self.plans, self.status_args(self.plan_record(), status, confirmed=True))
        executing = self.plan_record()
        exact_plan = {"path": executing.canonical_path.relative_to(self.root).as_posix(), "sha256": executing.sha256}
        role_skill = ".agents/skills/manage-subagent-roles"
        shutil.copytree(SKILLS / "manage-subagent-roles", self.root / role_skill, ignore=shutil.ignore_patterns("__pycache__"))
        role_name = "fixture-role"
        role_folder = self.root / "Roles" / role_name
        role_folder.mkdir(parents=True)
        for name in ("AGENTS.md", "ROLE.md", "SOUL.md"):
            (self.root / name).write_text("# Deterministic fixture guidance\n")
        (role_folder / "AGENTS.md").write_bytes((self.root / role_skill / "assets/role-bundle/AGENTS.md.template").read_bytes())
        headings = ("Purpose", "Suitable tasks", "Capabilities", "Tasks outside the role", "Required Codex skills",
                    "Expected inputs", "Expected outputs", "Working method", "Validation responsibilities",
                    "Authority limits", "Escalation and stopping conditions", "Result-reporting contract")
        sections = "\n".join(f"## {heading}\n\nUse only the exact fixture scope.\n" for heading in headings)
        (role_folder / "ROLE.md").write_text(
            "---\nname: fixture-role\ndescription: Bounded deterministic test role only.\n---\n\n# Fixture role\n\n" + sections)
        role_cmd = [sys.executable, "-B", str(self.root / role_skill / "scripts/role_catalog.py"), "--repo-root", str(self.root)]
        result = subprocess.run([*role_cmd, "reindex"], capture_output=True, text=True, timeout=10)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        catalog = subprocess.check_output([*role_cmd, "list", "--format", "json"], timeout=10)
        (self.root / "role-catalog.json").write_bytes(catalog)
        role = {"name": role_name, "catalog": {"path": "role-catalog.json", "sha256": sha256(catalog)}}
        for field, file in (("agents", "AGENTS.md"), ("role", "ROLE.md")):
            role[field + "_path"] = (role_folder / file).relative_to(self.root).as_posix()
            role[field + "_sha256"] = sha256((role_folder / file).read_bytes())
        receipt = task.command_new(self.root, self.tasks, {
            "name": "Typed event fixture", "description": "Exercise Task response recovery after interrupted publication.",
            "definition_of_done": ["Reconcile the exact original event."], "orchestration_enabled": True,
        })
        task_id = receipt["task_id"]
        folder = Path(receipt["task_folder"])
        path = folder / "task.json"
        grant = {"objective": "Run fixture", "capabilities": ["owner tests"], "reads": [self.evidence["path"]],
                 "writes": [], "deliverable": "Owner receipts", "tools": ["native collaboration"], "skills": [],
                 "authority": "Deterministic fixture", "risk": "Disposable test", "stop": "On owner readback",
                 "rationale": "Exercise the existing manager bootstrap owner."}
        settings = {"mode": "verified_inheritance", "model": None, "effort": None, "evidence": [self.evidence]}
        runtime = {"tools": ["spawn_agent", "list_agents", "send_message", "followup_task", "interrupt_agent"],
                   "depth": 2, "available_slots": 2, "evidence": [self.evidence]}
        roster = {"tool": "collaboration.list_agents", "result": {"agents": [{"agent_name": "/root", "agent_status": "running"}]}}
        event = {"event_id": "event-reserve-fixture", "kind": "manager.reserve", "actor": "/root",
                 "execution_id": "test-execution", "generation": 1, "data": {
                     "role": role, "assignment_id": "test-manager", "fit": grant, "settings": settings,
                     "runtime": runtime, "context": [exact_plan], "source_refs": [exact_plan],
                     "authority": "Deterministic local fixture", "bootstrap_receipt": roster,
                 }}
        response = {"work_completed": ["Record the actual fixture route."], "verification_evidence": ["Read current fixture evidence."],
                    "user_response_summary": "Record the observed disposition.", "current_summary": "Fixture manager reservation.",
                    "next_step": "Reopen the exact event.", "blockers": [], "open_questions": [], "relevant_files": []}
        operands = {"event": event, "response": response}

        def task_call(operation, arguments):
            return bridge.existing_call("task", operation, task_id, path.relative_to(self.root).as_posix(),
                                        1, sha256(path.read_bytes()), arguments,
                                        paths=(folder.relative_to(self.root).as_posix(), "Tasks/INDEX.md"))

        original = self.reserve(task_call("manager-reserve", operands), evidence=[exact_plan])
        with self.host(original), patch.dict(os.environ, {"TASK_STATE_FAULT": "after_response_publish"}):
            with self.assertRaisesRegex(task.TaskError, "explicit validation") as caught:
                task.response_transaction("orchestrate", self.root, self.tasks, task_id, 1, operands)
        transaction_id = caught.exception.details["operation_id"]
        journal = self.tasks / ".tmp" / (transaction_id + ".json")
        self.assertTrue(journal.is_file())
        self.assertEqual(self.current(original), "committing")
        repair_args = {"repair_type": "transaction", "operation_id": transaction_id,
                       "intent_sha256": sha256(journal.read_bytes()), "actor": "/root",
                       "execution_id": "test-execution", "generation": 1}
        pending = self.store.show("fixture")
        instruction = recovery.reserve_recovery(self.store, original, pending.revision, pending.sha256,
                                                actor=self.actor, call=task_call("recover-transaction", repair_args), evidence=[self.evidence])
        with self.host(instruction, recovering=True):
            repaired = task.command_reconcile(self.root, self.tasks, task_id, 1, repair_args)
        self.assertEqual(repaired["status"], "transaction_reconciled")
        self.assertEqual(self.current(original), "committing")
        self.assertFalse(journal.exists())
        current = json.loads(path.read_bytes())
        self.assertEqual(current["revision"], 2)
        self.assertEqual(current["orchestration"]["stage"], "reserved")
        self.assertEqual([entry["event_id"] for entry in current["orchestration"]["events"]], [event["event_id"]])

    def test_dead_owner_exact_recovery_retains_bytes_and_blocks_race(self):
        call = bridge.create_call("trd", "create", self.payload, "TRDs")
        original = self.reserve(call)
        child_code = '''
import json, os, sys
from pathlib import Path
import goal_owner_bridge as bridge
import trd
from goal_state import GoalStore, ActorObservation
root, raw_reference, raw_call, raw_actor = sys.argv[1:]
store = GoalStore(Path(root))
reference, call, actor = map(json.loads, (raw_reference, raw_call, raw_actor))
trds = trd.Store(root, 'UTC')
with bridge.delegated(store, reference, observe=lambda *_: ActorObservation(**actor), verify=lambda *_: True):
    with trds.locked(initialize=True, command='create'):
        with bridge.commit(Path(root), call):
            os._exit(0)
'''
        env = dict(os.environ, PYTHONPATH=os.pathsep.join(str(path) for path in OWNER_PATHS))
        subprocess.run([sys.executable, "-B", "-c", child_code, str(self.root), json.dumps(original),
                        json.dumps(call), json.dumps(vars(self.actor))], env=env, check=True, timeout=15)
        self.assertEqual(self.current(original), "committing")
        lock = self.trds.lock_path
        transaction = self.trds.goal_lock_transaction()
        proof = recovery.inspect_lock(self.store, lock, transaction=transaction)
        with self.assertRaisesRegex(GoalError, "disposition changed"):
            recovery.require_current_lock(self.store, lock, expected=proof, transaction={}, goal_id="fixture")
        args = {"lock_proof": proof}
        target = proof["owner"]
        repair_call = bridge.existing_call("trd", "recover-lock", "trd-catalog-lock", target["path"], None,
                                          target["sha256"], args, paths=(lock.relative_to(self.root).as_posix(),))
        pending = self.store.show("fixture")
        instruction = recovery.reserve_recovery(self.store, original, pending.revision, pending.sha256,
                                                actor=self.actor, call=repair_call, evidence=[self.evidence])
        with recovery.owner_gate(lock), self.host(instruction, recovering=True):
            with self.assertRaisesRegex(trd.TrdError, "progress"):
                self.trds.reindex(recovery=args)
            with self.assertRaisesRegex(trd.TrdError, "progress"):
                with self.trds.locked():
                    self.fail("Ordinary acquisition crossed the delegated recovery gate.")
        with self.host(instruction, recovering=True):
            receipt = self.trds.reindex(recovery=args)
        self.assertFalse(lock.exists())
        self.assertEqual(receipt["status"], "lock_removed")
        self.assertEqual(receipt["retained_owner"]["sha256"], target["sha256"])
        self.store.check_reference(receipt["retained_owner"])
        self.store.check_reference(receipt["acquisition"])
        self.assertEqual(self.current(original), "committing")
        recovery.reconcile_recovery(self.store, instruction, actor=self.actor, receipt=receipt["retained_owner"],
                                    disposition="committed")

    def test_live_and_legacy_lock_hold(self):
        reference = self.reserve(bridge.create_call("trd", "create", self.payload, "TRDs"))
        with self.host(reference), self.trds.locked(initialize=True, command="create"):
            with self.assertRaisesRegex(GoalError, "still occupies"):
                recovery.inspect_lock(self.store, self.trds.lock_path, transaction=self.trds.goal_lock_transaction())
        with self.trds.locked(command="create"):
            with self.assertRaisesRegex(GoalError, "no qualified acquisition"):
                recovery.inspect_lock(self.store, self.trds.lock_path, transaction=self.trds.goal_lock_transaction())
