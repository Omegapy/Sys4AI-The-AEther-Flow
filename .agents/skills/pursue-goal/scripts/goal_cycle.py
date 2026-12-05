"""Advance an explicit goal through its current owners in one Codex turn."""

from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath
import sys

import goal_authority as authority
import goal_delivery as delivery
import goal_recommendations as recommendations
import goal_recovery as recovery
from goal_native_host import CodexHost, NATIVE_DISPATCH
from goal_state import GoalError, RUNTIME, control_request, digest, identifier, require, strict_keys, text, utc_now


STEPS = (
    "recommendation", "trd", "plan", "task", "science", "research-intake", "source-commit",
    "review", "publication", "delivery", "owner-closeout", "evaluation",
)
NEXT = dict(zip(STEPS, STEPS[1:]))
ACTIONS = {
    "recommendation": "Select one independently formulated study for an unmet criterion.",
    "trd": "Create and approve the exact study TRD through its owner.",
    "plan": "Create, approve and authorize execution of the exact linked plan.",
    "task": "Bootstrap one distinct native Task manager through the Task owner.",
    "science": "Reopen current scientific evidence and the actual Task manager's acceptance.",
    "research-intake": "Register accepted research through its current owner.",
    "source-commit": "Reuse verified source commits or commit exact sources needed for a current owner gate.",
    "review": "Obtain the required current source and registered research reviews.",
    "publication": "Reopen eligible local publication and any separately selected Git follow-up.",
    "delivery": "Give the Task manager the local results, reopen the completed Task, then run project-commit-push.",
    "owner-closeout": "Return distinct publication and delivery evidence to the Task and plan owners.",
    "evaluation": "Compare the supported outcome with each original criterion.",
    "closeout": "Deliver the one selected final closeout commit.",
    "assessment": "Obtain a distinct independent assessment of the exact current goal.",
}
_DOCUMENT_CALLS = {"create", "set-status", "update"}
_PLAN_CALLS = _DOCUMENT_CALLS | {"update-phase", "update-task", "record-evidence"}
_TASK_BOOTSTRAP = {"new", "manager-reserve", "manager-receipt", "manager-activate"}
_GIT_CALLS = {
    "research-intake": {"register-research"},
    "source-commit": {"begin"},
    "publication": {"article-policy-adopt", "article-followup"},
    "delivery": {"begin", "push"},
    "closeout": {"begin", "push"},
}
_RESOURCE_KEYS = {"time_seconds", "cycles", "owner_operations"}
_OUTCOMES = {"verified-derivation", "counterexample", "scoped-obstruction", "unresolved"}


def _bridge():
    scripts = Path(__file__).resolve().parents[2] / "agent-task" / "scripts"
    if str(scripts) not in sys.path:
        sys.path.insert(0, str(scripts))
    import goal_owner_bridge

    require(Path(goal_owner_bridge.__file__).resolve() == scripts / "goal_owner_bridge.py",
            "owner", "Use the goal bridge from this installed project package.")
    return goal_owner_bridge


def inspect(store, goal_id):
    """Read status without entering a host, repairing projections or dispatching."""
    snapshot = store.show(goal_id)
    state = snapshot.state
    return {"goal_id": goal_id, "revision": snapshot.revision, "sha256": snapshot.sha256,
            "status": state["status"], "revoked": state["revoked"],
            "pending_operation": state["pending_operation"], **state["checkpoint"]}


def _resource_keys(scope):
    require(set(scope.get("resource_limits", ())) <= _RESOURCE_KEYS, "resource",
            "Select supported resource bounds with units for this host.")


def _limit(snapshot, *, next_cycle=False, new_operation=False):
    limits = snapshot.mandate["scope"]["resource_limits"]
    _resource_keys(snapshot.mandate["scope"])
    if "time_seconds" in limits:
        elapsed = datetime.now(timezone.utc) - datetime.fromisoformat(snapshot.state["created_at"])
        if elapsed.total_seconds() >= limits["time_seconds"]:
            return "The mandate's elapsed time limit is exhausted."
    if next_cycle and "cycles" in limits and snapshot.state["checkpoint"]["cycle"] >= limits["cycles"]:
        return "The mandate's selected cycle limit is exhausted with criteria still unmet."
    if new_operation and "owner_operations" in limits:
        operations = snapshot.state["operations"]
        attempted = sum(len({item["decision"]["sha256"] for item in [row, *row["history"]]})
                        for row in operations.values())
        if attempted >= limits["owner_operations"]:
            return "The mandate's owner operation limit is exhausted."
    return None


class GoalCycle:
    """Session actions over the existing GoalStore and owner contracts."""

    def __init__(self, store, host, *, verify):
        require(isinstance(host, CodexHost) and host.store is store and callable(verify),
                "native_session", "Select the actual Codex host and current owner inspection callback.")
        self.store = store
        self.host = host
        self.verify = verify

    def _check(self, name, snapshot, **observations):
        require(self.verify(name, snapshot, observations) is True, name,
                f"The current owner did not establish {name.replace('_', ' ')}.")

    def _post_task_delivery(self, actor):
        ref = self.store.check_reference(actor.evidence)
        observed, _ = self.store._json(ref["path"])
        return observed.get("post_task_delivery") or (observed.get("codex_goal") or {}).get("post_task_delivery")

    def _active(self, goal_id, *, resource=False, new_operation=False):
        snapshot = self.store.show(goal_id)
        actor = self.host.bound(snapshot)
        if resource and (limit := _limit(snapshot, new_operation=new_operation)):
            self.store.block(goal_id, snapshot.revision, snapshot.sha256, actor=actor, reason=limit)
            raise GoalError("resource", limit)
        return snapshot, actor

    def start(self, goal_id, scope):
        _resource_keys(scope)
        invocation = self.host.invocation("start", goal_id, scope)
        if not self.store._missing(f"{self.store._goal(goal_id)}/goal.json"):
            existing = self.store.show(goal_id)
            self.host.bound(existing, active=False)
        return self.store.create(goal_id, scope, invocation=invocation, actor=self.host.actor(1))

    def resume(self, goal_id, reason, *, ownership_evidence):
        snapshot = self.store.show(goal_id)
        request = control_request(goal_id, "resume", snapshot.revision, snapshot.sha256, reason)
        invocation = self.host.invocation("resume", goal_id, request)
        require(not snapshot.state["revoked"] and snapshot.state["status"] not in {"cancelled", "completed"},
                "lifecycle", "The saved goal cannot resume under its current mandate.")
        self.store.check_references(ownership_evidence, required=True)
        self._check("resume_ownership_and_effects", snapshot, evidence=ownership_evidence)
        # A fresh turn with a pending owner effect reconnects for reconciliation first.
        stop = self.host.prior_stop(snapshot)
        return self.store.resume(goal_id, snapshot.revision, snapshot.sha256, invocation=invocation,
                                 actor=self.host.actor(snapshot.state["execution"]["generation"] + 1),
                                 reason=reason, ownership_evidence=[stop, *ownership_evidence])

    def control(self, goal_id, action, reason):
        snapshot = self.store.show(goal_id)
        request = control_request(goal_id, action, snapshot.revision, snapshot.sha256, reason)
        invocation = self.host.invocation(action, goal_id, request)
        return self.store.control(goal_id, snapshot.revision, snapshot.sha256, action=action,
                                  reason=reason, invocation=invocation)

    def hold(self, goal_id, reason):
        snapshot, actor = self._active(goal_id)
        return self.store.block(goal_id, snapshot.revision, snapshot.sha256, actor=actor, reason=reason)

    def amend(self, goal_id, scope):
        _resource_keys(scope)
        snapshot = self.store.show(goal_id)
        request = {"revision": snapshot.revision, "sha256": snapshot.sha256, "scope": scope}
        invocation = self.host.invocation("amend", goal_id, request)
        self._check("stopped_scope_amendment", snapshot, scope=scope)
        return self.store.amend_mandate(goal_id, snapshot.revision, snapshot.sha256, scope, invocation=invocation)

    def _stage_call(self, snapshot, call):
        stage = snapshot.state["checkpoint"]["stage"]
        owner, operation = call["owner"], call["operation"]
        allowed = (
            (stage == "trd" and owner == "trd" and operation in _DOCUMENT_CALLS)
            or (stage in {"plan", "owner-closeout"} and owner == "plan" and operation in _PLAN_CALLS
                and (stage != "owner-closeout" or operation != "create"))
            or (stage == "task" and owner == "task" and operation in _TASK_BOOTSTRAP)
            or (owner == "project-commit" and operation in _GIT_CALLS.get(stage, ()))
            or (owner == "native" and operation == "spawn"
                and stage in {"recommendation", "trd", "plan", "task", "review", "assessment"})
        )
        require(allowed, "cycle_stage", "The exact owner operation is outside the current cycle stage.")
        if owner == "project-commit" and call["destination"] is not None:
            return self._completed_task_link(snapshot.state["checkpoint"]["owner_links"])["receipt"]
        if owner == "project-commit" and operation == "begin" and stage in {"delivery", "closeout"}:
            require(snapshot.mandate["scope"]["destination"] is None, "push_workflow",
                    "Use project-commit-push in push mode for the selected delivery.")

    def reserve(self, goal_id, call, *, evidence, rationale, retry_receipt=None, native_arguments=None):
        snapshot, actor = self._active(goal_id, resource=True, new_operation=True)
        completion = self._stage_call(snapshot, call)
        if completion is not None and completion not in evidence:
            evidence = [*evidence, completion]
        if call["owner"] == "native":
            dispatch = self.host.prepare_launch(native_arguments)
            target = {"id": f"/root/{dispatch['binding']['task_name']}", "path": None, "revision": None, "sha256": None}
            require(call == authority.owner_call("native", "spawn", target, native_arguments,
                                                 [self.store._goal(goal_id)]), "native_tools",
                    "Use the exact role-bound native call, actor and goal path.")
            authority._check_call(self.store, snapshot, call)
            self.store.check_references(evidence, required=True)
            require(not any(ref["path"].startswith(f"{NATIVE_DISPATCH}/") for ref in evidence),
                    "native_tools", "Use the current native adapter to bind the dispatch evidence.")
            self._check("native_dispatch_readiness", snapshot, call=call, evidence=evidence, dispatch=dispatch)
            binding = self.store._object(f"{NATIVE_DISPATCH}/{digest(dispatch)}.json", dispatch)
            evidence = [*evidence, binding]
        if retry_receipt is not None:
            self.store.check_reference(retry_receipt)
            operation_id = authority._operation(snapshot, call)
            old = snapshot.state["operations"].get(operation_id)
            require(old and old["status"] == "no_effect" and old["result"] == retry_receipt,
                    "operation_pending", "Reopen the same exact confirmed no-effect operation before retry.")
            previous = authority._decision(self.store, old["decision"])
            content = {ref["sha256"] for ref in evidence}
            previous_content = {ref["sha256"] for ref in previous["evidence"]}
            if content == previous_content:
                retries = [item for item in old["history"]
                           if {ref["sha256"] for ref in authority._decision(self.store, item["decision"])["evidence"]}
                           == content]
                require(not retries, "retry_hold", "A repeated unchanged failure needs materially new evidence or scope.")
                value, _ = self.store._json(retry_receipt["path"])
                observed_at = datetime.fromisoformat(value["observation"]["observed_at"])
                require((datetime.now(timezone.utc) - observed_at).total_seconds() >= 2, "retry_backoff",
                        "Wait for the bounded two-second delay before this exact transient retry.")
            self._check("retry_after_no_effect", snapshot, call=call, receipt=retry_receipt, evidence=evidence)
        return authority.reserve_decision(self.store, goal_id, snapshot.revision, snapshot.sha256, actor=actor,
                                          call=call, evidence=evidence, rationale=rationale,
                                          retry_receipt=retry_receipt)

    def _verify_owner(self, store, reference, call, checks, details):
        snapshot = store.show(reference["goal_id"])
        self.host.bound(snapshot)
        if call["operation"] not in {"recover-projections", "recover-transaction", "recover-lock"}:
            self._stage_call(snapshot, call)
        for check in checks:
            self._check(check, snapshot, reference=reference, call=call, owner_details=details)
        return True

    @contextmanager
    def delegated(self, reference, *, recovering=False):
        """Wrap the current owner call. The owner still checks its own arguments and lock."""
        with _bridge().delegated(self.store, reference, observe=self.host.observe,
                                 verify=self._verify_owner, recovering=recovering):
            yield

    def git_call(self, goal_id, argv, *, paths=(), original=None):
        snapshot = self.store.show(goal_id)
        return delivery.prepare(self.store.root, argv, paths=paths, original=original,
                                destination=snapshot.mandate["scope"]["destination"])

    def run_git(self, argv, reference, *, paths=(), original=None):
        return delivery.run(self.store.root, argv, store=self.store, reference=reference, paths=paths,
                            original=original, observe=self.host.observe, verify=self._verify_owner)

    def reserve_recovery(self, original, call, *, evidence):
        snapshot, actor = self._active(original["goal_id"], resource=True)
        return recovery.reserve_recovery(self.store, original, snapshot.revision, snapshot.sha256,
                                         actor=actor, call=call, evidence=evidence)

    def reconcile_recovery(self, reference, *, receipt, disposition):
        snapshot = self.store.show(reference["goal_id"])
        self.store.check_reference(receipt)
        self._check("recovery_readback", snapshot, reference=reference, receipt=receipt, disposition=disposition)
        return recovery.reconcile_recovery(self.store, reference, actor=self.host.bound(snapshot, active=False),
                                           receipt=receipt, disposition=disposition)

    def _decision(self, snapshot, reference):
        row = snapshot.state["operations"].get(reference["operation_id"])
        require(row and reference == authority._reference(snapshot.state["goal_id"], reference["operation_id"], row),
                "operation_owner", "Reopen the exact current goal decision reference.")
        return row, authority._decision(self.store, row["decision"])

    def reconcile(self, reference, *, outcome, observation):
        snapshot = self.store.show(reference["goal_id"])
        self._decision(snapshot, reference)
        self.store.check_reference(observation["receipt"])
        self._check("owner_readback", snapshot, reference=reference, outcome=outcome, observation=observation)
        return self.store.reconcile_operation(reference["goal_id"], snapshot.revision, snapshot.sha256,
                                              actor=self.host.bound(snapshot, active=False),
                                              operation_id=reference["operation_id"], outcome=outcome,
                                              observation=observation)

    def observe_git(self, reference):
        """Observe the original admitted Git effect. This never repeats a commit or push."""
        snapshot = self.store.show(reference["goal_id"])
        row, intent = self._decision(snapshot, reference)
        call = intent["call"]
        reads = {"push": delivery.observe_delivery, "begin": delivery.observe_begin,
                 "article-followup": delivery.observe_commit, "article-policy-adopt": delivery.observe_policy}
        operation = call["operation"]
        require(call["owner"] == "project-commit" and operation in reads, "operation_owner",
                "Use the coordinator's applicable owner observation.")
        readback = reads[operation](self.store.root, call, reference=reference)
        expected = {"push": "delivered", "article-policy-adopt": "adopted"}.get(operation, "committed")
        if operation == "begin" and call["target"]["path"] is None:
            expected = "ready"
        if readback.get("status") != expected:
            raise GoalError(readback.get("code", "git_readback"), "The selected coordinator effect is still unobserved.")
        if row["status"] == "committed":
            self.store.check_reference(row["result"])
            value, _ = self.store._json(row["result"]["path"])
            return value["observation"]
        if operation == "push":
            payload = {key: readback[key] for key in ("status", "observed_commit", "destination", "observed_at")}
            revision = readback["observed_commit"]
        elif operation == "article-policy-adopt":
            payload = {key: readback[key] for key in ("status", "policy", "receipt", "observed_at")}
            revision = readback["policy"]["sha256"]
        elif expected == "ready":
            payload = {key: readback[key] for key in ("status", "head", "destination", "observed_at")}
            revision = readback["head"]
        else:
            payload = {"status": expected, "source": readback["result"]["source"],
                       "observed_at": readback["observed_at"]}
            revision = payload["source"]
        payload["decision"] = reference
        receipt = self.store._object(f"{RUNTIME}/owner-observations/{digest(payload)}.json", payload)
        observation = {"owner": call["owner"], "target_id": call["target"]["id"], "revision": revision,
                       "observed_at": payload["observed_at"], "receipt": receipt,
                       "operation_id": reference["operation_id"]}
        self.reconcile(reference, outcome="committed", observation=observation)
        return observation

    def admit_native(self, goal_id, arguments, *, evidence, rationale, retry_receipt=None):
        name = identifier(arguments.get("task_name"), "native assignment name")
        require(set(arguments) <= {"task_name", "message", "fork_turns"}
                and arguments.get("fork_turns", "all") == "all" and isinstance(arguments.get("message"), str),
                "native_settings", "Use an exact, full-history child call without settings overrides.")
        target = {"id": f"/root/{name}", "path": None, "revision": None, "sha256": None}
        call = authority.owner_call("native", "spawn", target, arguments, [self.store._goal(goal_id)])
        reference = self.reserve(goal_id, call, evidence=evidence, rationale=rationale,
                                 retry_receipt=retry_receipt, native_arguments=arguments)
        snapshot, actor = self._active(goal_id)
        with authority.authorize_commit(self.store, reference, actor=actor, call=call):
            pass
        return reference

    def observe_native(self, reference):
        snapshot = self.store.show(reference["goal_id"])
        _, intent = self._decision(snapshot, reference)
        call = intent["call"]
        require((call["owner"], call["operation"]) == ("native", "spawn"), "operation_owner",
                "Use the exact admitted native launch.")
        bindings = [ref for ref in intent["evidence"] if ref["path"].startswith(f"{NATIVE_DISPATCH}/")]
        require(len(bindings) <= 1, "native_tools", "The saved native launch binding is ambiguous.")
        dispatch = None
        if bindings:
            binding = self.store.check_reference(bindings[0])
            require(binding["path"] == f"{NATIVE_DISPATCH}/{binding['sha256']}.json", "native_tools",
                    "Reopen the exact immutable native launch binding.")
            dispatch, _ = self.store._json(binding["path"])
        observed = self.host.launch(call["target"]["id"], arguments_sha256=call["arguments_sha256"],
                                    origin=intent["actor_observation"]["evidence"], dispatch=dispatch)
        receipt = self.store._object(f"{RUNTIME}/owner-observations/{digest(observed)}.json", observed)
        observation = {"owner": "native", "target_id": call["target"]["id"], "revision": observed["call_id"],
                       "observed_at": observed["observed_at"], "receipt": receipt,
                       "operation_id": reference["operation_id"]}
        return self.reconcile(reference, outcome="committed", observation=observation)

    def recommendation(self, goal_id, *, author, assignment_id, submitted, reads, status, rationale):
        snapshot, actor = self._active(goal_id, resource=True)
        require(snapshot.state["checkpoint"]["stage"] == "recommendation" and
                snapshot.state["pending_operation"] is None, "cycle_stage",
                "Reconcile the exact recommendation assignment before its selection.")
        self.store.check_reference(submitted)
        proof = self._native_child(snapshot, author, role="recommendations-formulator", reads=reads,
                                   returned=submitted, assignment_id=assignment_id)
        document, _ = self.store._json(submitted["path"], canonical=False)
        strict_keys(document, ("goal_id", "goal_revision", "goal_sha256", "cycle", "assignment_id",
                               "recommendation_id", "proposal", "supersedes"), "recommendation handoff")
        require((document["goal_id"], document["goal_revision"], document["goal_sha256"],
                 document["cycle"], document["assignment_id"]) ==
                (goal_id, snapshot.revision, snapshot.sha256, snapshot.state["checkpoint"]["cycle"], assignment_id),
                "stale_recommendation", "Use the actual child's exact current goal and cycle submission.")
        self._check("recommendation_scope", snapshot, document=document, native=proof)
        author_observation = self.host.actor(snapshot.state["execution"]["generation"], actor=author, native=proof)
        assignment = recommendations.RecommendationAssignment(
            assignment_id=assignment_id, role="recommendations-formulator", author=author, goal_id=goal_id,
            goal_revision=snapshot.revision, goal_sha256=snapshot.sha256, cycle=document["cycle"],
            evidence=author_observation.evidence, observed_at=author_observation.observed_at,
        )
        try:
            pointer = recommendations.submit_recommendation(
                self.store, goal_id, snapshot.revision, snapshot.sha256,
                recommendation_id=document["recommendation_id"], assignment=assignment, actor=author_observation,
                proposal=document["proposal"], supersedes=document["supersedes"],
            )
        except recommendations.RecommendationProjectionPending as exc:
            recommendations.rebuild_recommendation_indexes(self.store, goal_id, snapshot.revision, snapshot.sha256)
            pointer = exc.reference
        return recommendations.record_disposition(
            self.store, goal_id, snapshot.revision, snapshot.sha256, actor=actor, recommendation=pointer,
            status=status, rationale=rationale, evidence=[submitted, author_observation.evidence],
        )

    def _native_child(self, snapshot, actor, *, role, reads, returned, assignment_id):
        launches = [(call, result) for call, result in self._effects(
            snapshot, "native", stage=snapshot.state["checkpoint"]["stage"])
            if call["target"]["id"] == actor == result["target_id"]]
        require(len(launches) == 1, "native_tools",
                "The observed child has no unique reconciled launch in the current stage.")
        call, result = launches[0]
        receipt = self.store.check_reference(result["receipt"])
        launch, _ = self.store._json(receipt["path"])
        require(launch.get("actor") == actor and launch.get("call_id") == result["revision"]
                and launch.get("arguments_sha256") == call["arguments_sha256"], "native_tools",
                "The current child differs from the reconciled native launch.")
        legacy_origin = None
        if "dispatch" not in launch:
            row = snapshot.state["operations"][result["operation_id"]]
            legacy_origin = authority._decision(self.store, row["decision"])["actor_observation"]["evidence"]
        return self.host.child(actor, role=role, reads=reads, returned=returned, assignment_id=assignment_id,
                               launch=launch, legacy_origin=legacy_origin)

    def _effects(self, snapshot, owner, *, stage=None):
        for row in snapshot.state["operations"].values():
            if row["status"] != "committed":
                continue
            intent = authority._decision(self.store, row["decision"])
            call = intent["call"]
            if (call["owner"] == owner and intent["cycle"] == snapshot.state["checkpoint"]["cycle"]
                    and (stage is None or intent["stage"] == stage)):
                self.store.check_reference(row["result"])
                value, _ = self.store._json(row["result"]["path"])
                yield call, value["observation"]

    def _need_operations(self, snapshot, owner, *operations, target_id=None):
        observed = [call["operation"] for call, result in self._effects(snapshot, owner)
                    if target_id is None or result["target_id"] == target_id]
        require(all(observed.count(operation) >= operations.count(operation) for operation in operations),
                "owner_pending", f"Reopen the required {owner} operations for this cycle.")

    def _current_document(self, links, owner, *, closed=False):
        candidates = [link for link in links if link["owner"] == owner]
        require(len(candidates) == 1, "owner_pending", f"Select one current canonical {owner} document link.")
        link = candidates[0]
        ref = self.store.check_reference(link["receipt"])
        rel = PurePosixPath(ref["path"])
        files = self.store.root / ".agents" / "skills"
        load = _bridge()._load_module
        try:
            if owner == "trd":
                require(len(rel.parts) == 2 and rel.parts[0] == "TRDs" and rel.suffix == ".md",
                        "owner_pending", "Select an exact managed TRD.")
                helper = load("goal_trd_owner_reader", files / "to-trd/scripts/trd.py")
                result = helper.parse_document(self.store.root / rel, self.store._read(ref["path"]))
                require(result.meta["schema_version"] == 2, "owner_pending", "The goal requires a current schema-2 TRD.")
                record, found = result.meta, result.sha256
                identity, status = "trd_id", "trd_done"
            elif owner == "plan":
                require(len(rel.parts) == 3 and rel.parts[0] == "Implementation_Plans" and rel.name == "plan.json",
                        "owner_pending", "Select the exact canonical plan record.")
                helper = load("goal_plan_owner_reader", files / "to-implementation-plan/scripts/plan_state.py")
                context = helper.resolve_context(str(self.store.root), "Implementation_Plans")
                result = helper.load_plan_record(context, (self.store.root / rel).parent)
                record, found = result.plan, result.sha256
                identity, status = "plan_id", "completed" if closed else "in_progress"
            else:
                require(len(rel.parts) == 3 and rel.parts[0] == "Tasks" and rel.name == "task.json",
                        "owner_pending", "Select the exact canonical Task record.")
                helper = load("goal_task_owner_reader", files / "agent-task/scripts/task_state.py")
                record, faults, _ = helper.validate_task_folder((self.store.root / rel).parent)
                require(record and not faults and record["schema_version"] == 2, "owner_pending",
                        "The Task owner has not reopened a valid current native Task.")
                orchestration = record["orchestration"]
                manager = orchestration["assignments"][orchestration["manager_id"]]
                require(manager.get("native_id") == orchestration["writer"] != "/root" and
                        manager.get("generation") == orchestration["generation"] and manager.get("role_reads"),
                        "owner_pending", "Reopen the distinct Task manager's confirmed native ownership.")
                if closed is False:
                    require(orchestration["stage"] == "active" and manager["state"] == "active",
                            "owner_pending", "Reopen the current active Task manager.")
                # The Task helper reopens the same bytes independently. Recheck the bound reference after it returns.
                found = self.store.check_reference(ref)["sha256"]
                identity, status = "task_id", "completed" if closed else "open"
                if closed is None and record["status"] == "completed":
                    status = "completed"
            require((record[identity], record["revision"], record["status"], found) ==
                    (link["target_id"], link["revision"], status, ref["sha256"]),
                    "owner_pending", f"The canonical {owner} state or exact version differs.")
        except GoalError:
            raise
        except (AttributeError, KeyError, OSError, TypeError, ValueError) as exc:
            raise GoalError("owner_pending", f"The exact canonical {owner} result could not be reopened.") from exc
        return record

    def _completed_task_link(self, links):
        tasks = [link for link in links if link["owner"] == "task"]
        require(len(tasks) == 1, "owner_pending", "Select the current Task before entering push mode.")
        link = tasks[0]
        path = link["receipt"]["path"]
        try:
            record, checksum = self.store._json(path, canonical=False)
        except OSError as exc:
            raise GoalError("owner_pending", "Reopen the current Task before entering push mode.") from exc
        revision = record.get("revision")
        ref = {"path": path, "sha256": checksum}
        require(type(revision) is int and type(link["revision"]) is int
                and (revision > link["revision"] or (revision == link["revision"] and ref == link["receipt"])),
                "owner_pending", "The current Task version differs from its linked owner history.")
        current = {**link, "revision": revision, "receipt": ref}
        self._current_document([current], "task", closed=True)
        return {**current, "observed_at": utc_now()}

    def _selected_recommendation(self, snapshot):
        selected = [row["recommendation"] for row in snapshot.state["recommendations"].values()
                    if row["status"] == "accepted" and row["cycle"] == snapshot.state["checkpoint"]["cycle"]]
        require(len(selected) == 1, "recommendation", "Select one current accepted recommendation.")
        return selected[0], recommendations.read_recommendation(self.store, snapshot.state["goal_id"], selected[0])

    def _research(self, previous, supplied):
        versions = {item["handoff"]["sha256"]: item for item in previous}
        for item in supplied:
            strict_keys(item, ("handoff", "receipts"), "selected research handoff")
            versions[item["handoff"]["sha256"]] = item
        return [delivery.research_checkpoint(self.store.root, item["handoff"], receipts=item["receipts"])
                for item in versions.values()]

    def _delivery(self, snapshot, *, stage):
        checkpoint = snapshot.state["checkpoint"]
        if snapshot.mandate["scope"]["destination"] is None:
            return None
        linked = []
        for operation_id, row in snapshot.state["operations"].items():
            if row["status"] != "committed":
                continue
            intent = authority._decision(self.store, row["decision"])
            call = intent["call"]
            if intent["cycle"] != checkpoint["cycle"] or intent["stage"] != stage or call["operation"] != "push":
                continue
            self.store.check_reference(row["result"])
            result, _ = self.store._json(row["result"]["path"])
            ref = authority._reference(snapshot.state["goal_id"], operation_id, row)
            actual = delivery.observe_delivery(self.store.root, call, reference=ref)
            if actual.get("status") == "delivered":
                observation = result["observation"]
                linked.append({"operation_id": operation_id, "observed_commit": actual["observed_commit"],
                               "receipt": observation["receipt"], "observed_at": observation["observed_at"]})
        require(len(linked) == 1, "delivery_pending",
                "The selected current-cycle commit or final closeout has no exact verified destination readback.")
        return linked[0]

    def advance(self, goal_id, *, links=(), evidence=(), handoffs=()):
        snapshot, actor = self._active(goal_id, resource=True)
        checkpoint = dict(snapshot.state["checkpoint"])
        stage = checkpoint["stage"]
        require(snapshot.state["pending_operation"] is None and stage in {*NEXT, "closeout"},
                "cycle_stage", "Reconcile the current owner intent or use the selected evaluation action.")
        directive = self._post_task_delivery(actor) if stage in {"publication", "delivery", "owner-closeout"} else None
        delivery_selected = snapshot.mandate["scope"]["destination"] is not None or directive is not None
        self.store.check_references(list(evidence), required=True)
        exact = {(link["owner"], link["target_id"]): link for link in checkpoint["owner_links"]}
        for link in links:
            self.store._owner_observation(link)
            exact[(link["owner"], link["target_id"])] = link
        checkpoint["owner_links"] = list(exact.values())
        if stage == "recommendation":
            _, record = self._selected_recommendation(snapshot)
            checkpoint["criterion_id"] = record["proposal"]["criterion_id"]
        if stage == "trd":
            document = self._current_document(checkpoint["owner_links"], "trd")
            self._need_operations(snapshot, "trd", "create", "set-status", target_id=document["trd_id"])
        elif stage == "plan":
            self._current_document(checkpoint["owner_links"], "trd")
            document = self._current_document(checkpoint["owner_links"], "plan")
            self._need_operations(snapshot, "plan", "create", "set-status", "set-status", target_id=document["plan_id"])
        elif stage == "task":
            document = self._current_document(checkpoint["owner_links"], "task")
            self._need_operations(snapshot, "task", *_TASK_BOOTSTRAP, target_id=document["task_id"])
        elif stage == "science":
            self._current_document(checkpoint["owner_links"], "task", closed=None)
        elif stage == "owner-closeout":
            for owner in ("task", "plan"):
                self._current_document(checkpoint["owner_links"], owner, closed=True)
        if stage in {"research-intake", "source-commit", "review", "publication", "delivery"}:
            require(stage == "research-intake" or not handoffs, "research_intake",
                    "New selected research handoffs enter during research intake.")
            checkpoint["research"] = self._research(checkpoint["research"], handoffs)
            if stage != "research-intake":
                require(all(item["source"] is not None and item["review_id"] is not None
                            for item in checkpoint["research"]), "research_intake",
                        "Reopen each selected registration after its source is committed.")
            if stage in {"publication", "delivery"}:
                require(all(item["pending_gate"] is None for item in checkpoint["research"]), "research_intake",
                        "Finish the selected registrations' review and required local publication.")
        if stage == "delivery" and delivery_selected:
            completed = self._completed_task_link(checkpoint["owner_links"])
            exact[("task", completed["target_id"])] = completed
            checkpoint["owner_links"] = list(exact.values())
        if stage in {"delivery", "closeout"}:
            checkpoint["delivery"] = self._delivery(snapshot, stage=stage)
        self._check(f"stage_{stage.replace('-', '_')}", snapshot, links=list(links), evidence=list(evidence),
                    research=checkpoint["research"], delivery=checkpoint["delivery"])
        checkpoint["stage"] = NEXT[stage] if stage in NEXT else "assessment"
        checkpoint["next_action"] = ACTIONS[checkpoint["stage"]]
        if checkpoint["stage"] == "delivery" and not delivery_selected:
            checkpoint["next_action"] = "Reopen the local publication evidence and advance to owner closeout."
        if stage == "owner-closeout" and directive:
            checkpoint["next_action"] = (
                "Reopen the selected post-Task delivery or run project-commit-push if it is still pending. "
                "Retain any held delivery and evaluate the scientific outcome against the original criteria."
            )
        return self.store.checkpoint(goal_id, snapshot.revision, snapshot.sha256, actor=actor, checkpoint=checkpoint)

    def evaluate(self, goal_id, *, criteria, claim, next_basis=None):
        snapshot, actor = self._active(goal_id)
        checkpoint = dict(snapshot.state["checkpoint"])
        require(checkpoint["stage"] == "evaluation" and snapshot.state["pending_operation"] is None,
                "cycle_stage", "Evaluate after completing the current owner gates.")
        strict_keys(criteria, checkpoint["criteria"], "original criterion assessments")
        strict_keys(claim, ("outcome", "summary", "evidence"), "scientific outcome")
        require(claim["outcome"] in _OUTCOMES, "science", "Retain the applicable research outcome.")
        text(claim["summary"], "scientific outcome and scope")
        self.store.check_references(claim["evidence"], required=True)
        selected_status = criteria[checkpoint["criterion_id"]]["status"]
        require(claim["outcome"] != "unresolved" or selected_status != "met", "science",
                "An unresolved search cannot establish the studied criterion.")
        if selected_status == "met" and claim["outcome"] in {"counterexample", "scoped-obstruction"}:
            self._check("negative_outcome_matches_original_criterion", snapshot, claim=claim, criteria=criteria)
        self._check("original_criteria_and_claim_scope", snapshot, criteria=criteria, claim=claim)
        # Retain a bounded exact reference to the reviewed claim in the original criterion evidence.
        outcome = {key: {**value, "evidence": list(value["evidence"])} for key, value in criteria.items()}
        selected = outcome[checkpoint["criterion_id"]]
        extra = [ref for ref in claim["evidence"] if ref not in selected["evidence"]]
        selected["evidence"].extend(extra)
        checkpoint["criteria"] = outcome
        if all(value["status"] == "met" for value in outcome.values()):
            checkpoint["stage"] = "closeout" if snapshot.mandate["scope"].get("closeout_required") else "assessment"
        else:
            reason = _limit(snapshot, next_cycle=True)
            if next_basis is None or reason:
                checkpoint["next_action"] = "Reopen the evidence for a justified next study."
                updated = self.store.checkpoint(goal_id, snapshot.revision, snapshot.sha256, actor=actor,
                                                checkpoint=checkpoint)
                return self.store.block(goal_id, updated.revision, updated.sha256, actor=actor,
                                        reason=reason or "No justified next study was established for the remaining criteria.")
            self.store.check_references(next_basis, required=True)
            self._check("justified_next_study", snapshot, criteria=criteria, evidence=next_basis)
            checkpoint.update(stage="recommendation", cycle=checkpoint["cycle"] + 1,
                              criterion_id=next(k for k, v in outcome.items() if v["status"] != "met"),
                              owner_links=[], research=[], delivery=None)
        checkpoint["next_action"] = ACTIONS[checkpoint["stage"]]
        return self.store.checkpoint(goal_id, snapshot.revision, snapshot.sha256, actor=actor, checkpoint=checkpoint)

    def failed_science(self, goal_id, *, evidence, reason, replacement_basis=None):
        snapshot, actor = self._active(goal_id)
        checkpoint = dict(snapshot.state["checkpoint"])
        require(checkpoint["stage"] == "science" and snapshot.state["pending_operation"] is None,
                "cycle_stage", "Record the exact failed scientific gate before selecting a successor.")
        self.store.check_references(evidence, required=True)
        self._check("failed_scientific_gate", snapshot, evidence=evidence, reason=reason)
        selected, _ = self._selected_recommendation(snapshot)
        updated = recommendations.record_disposition(
            self.store, goal_id, snapshot.revision, snapshot.sha256, actor=actor, recommendation=selected,
            status="failed", rationale=reason, evidence=evidence,
        )
        criterion = checkpoint["criterion_id"]
        checkpoint["criteria"] = {**checkpoint["criteria"], criterion: {"status": "unmet", "evidence": evidence}}
        limit = _limit(updated, next_cycle=True)
        if replacement_basis is not None and not limit:
            self.store.check_references(replacement_basis, required=True)
            self._check("justified_next_study", updated, criteria=checkpoint["criteria"], evidence=replacement_basis)
            checkpoint.update(stage="recommendation", cycle=checkpoint["cycle"] + 1,
                              owner_links=[], research=[], delivery=None, next_action=ACTIONS["recommendation"])
            return self.store.checkpoint(goal_id, updated.revision, updated.sha256, actor=actor, checkpoint=checkpoint)
        checkpoint["next_action"] = "Reopen the affected scientific gate with current evidence."
        updated = self.store.checkpoint(goal_id, updated.revision, updated.sha256, actor=actor, checkpoint=checkpoint)
        return self.store.block(goal_id, updated.revision, updated.sha256, actor=actor, reason=limit or reason)

    def complete(self, goal_id, *, author, role, reads, assignment_id, assessment):
        snapshot, actor = self._active(goal_id)
        require(snapshot.state["checkpoint"]["stage"] == "assessment"
                and snapshot.state["pending_operation"] is None, "cycle_stage",
                "Complete after all current goal, owner and delivery checks and independent assessment.")
        proof = self._native_child(snapshot, author, role=role, reads=reads, returned=assessment,
                                   assignment_id=assignment_id)
        report, _ = self.store._json(assessment["path"], canonical=False)
        strict_keys(report, ("goal_id", "goal_revision", "goal_sha256", "assignment_id", "verdict", "criteria"),
                    "independent goal verdict")
        require((report["goal_id"], report["goal_revision"], report["goal_sha256"], report["assignment_id"]) ==
                (goal_id, snapshot.revision, snapshot.sha256, assignment_id)
                and report["verdict"] == "pass" and report["criteria"] == snapshot.state["checkpoint"]["criteria"],
                "independent_verdict", "Require an actual passing assessment of every exact original criterion.")
        self._check("independent_final_assessment", snapshot, native=proof, assessment=assessment)
        delivery_checks = {"assessment": assessment}
        if directive := self._post_task_delivery(actor):
            delivery_checks["post_task_delivery"] = directive
        self._check("all_required_delivery_readbacks", snapshot, **delivery_checks)
        delivery_stage = "closeout" if snapshot.mandate["scope"].get("closeout_required") else "delivery"
        observed = self._delivery(snapshot, stage=delivery_stage)
        require(observed == snapshot.state["checkpoint"]["delivery"], "delivery_pending",
                "The current delivery differs from the exact saved goal checkpoint.")
        attestation = self.store._object(f"{RUNTIME}/native/{digest(proof)}.json", proof)
        return self.store.complete(
            goal_id, snapshot.revision, snapshot.sha256, actor=actor,
            assessment={"actor": author, "assignment_id": assignment_id, "goal_revision": snapshot.revision,
                        "goal_sha256": snapshot.sha256, "evidence": [assessment, attestation]},
            delivery_operation_id=observed["operation_id"] if observed is not None else None,
        )
