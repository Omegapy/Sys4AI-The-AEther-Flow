"""Exact delegated decisions and the cooperative goal-owner commit window."""

from contextlib import contextmanager
import re

from goal_state import (
    digest, git_oid, identifier, relative_path, require, sha_value, strict_keys, text, utc_now,
    validate_destination, validate_reference,
)


CALL_KEYS = ("owner", "operation", "target", "arguments_sha256", "paths", "destination")
TARGET_KEYS = ("id", "path", "revision", "sha256")
REFERENCE_KEYS = ("goal_id", "operation_id", "decision_sha256")


def _validate_argument_value(value):
    if isinstance(value, dict):
        require(all(isinstance(key, str) for key in value), "shape",
                "Owner argument JSON object keys must be strings.")
        for child in value.values():
            _validate_argument_value(child)
    elif isinstance(value, list):
        for child in value:
            _validate_argument_value(child)
    else:
        require(value is None or type(value) in {bool, int, float, str}, "shape",
                "Owner arguments must use JSON values.")


def owner_call(owner, operation, target, arguments, paths, destination=None):
    """Normalize the actual owner request without persisting raw arguments."""
    require(isinstance(arguments, dict), "shape", "Owner arguments must be a JSON object.")
    _validate_argument_value(arguments)
    require(isinstance(paths, (list, tuple)), "shape", "Supply the affected project paths.")
    normalized = [relative_path(path) for path in paths]
    value = {"owner": owner, "operation": operation, "target": target,
             "arguments_sha256": digest(arguments), "paths": sorted(set(normalized)),
             "destination": destination}
    _validate_call(value)
    return value


def _validate_call(call):
    strict_keys(call, CALL_KEYS, "owner call")
    identifier(call["owner"], "owner")
    identifier(call["operation"], "operation")
    sha_value(call["arguments_sha256"])
    require(isinstance(call["paths"], list) and bool(call["paths"]),
            "shape", "Select the affected project paths.")
    paths = [relative_path(path) for path in call["paths"]]
    require(paths == sorted(set(paths)), "shape", "Owner paths must be exact and normalized.")
    target = call["target"]
    strict_keys(target, TARGET_KEYS, "owner target")
    text(target["id"], "target identity", 240)
    if target["path"] is not None:
        require(relative_path(target["path"]) in paths, "scope", "The target path is outside this call.")
    revision = target["revision"]
    if revision is not None:
        require(type(revision) is int and revision > 0 or isinstance(revision, str),
                "shape", "Invalid target revision.")
        if isinstance(revision, str):
            text(revision, "target revision", 160)
    if target["sha256"] is not None:
        require(target["path"] is not None, "shape", "A file digest needs its exact path.")
        sha_value(target["sha256"])
    elif target["path"] is not None:
        require(revision is None and call["operation"] in {"create", "new"}, "shape",
                "An existing file target needs its exact digest.")
    if call["destination"] is not None:
        validate_destination(call["destination"])
    if call["operation"] == "push":
        require(call["destination"] is not None, "destination", "A push needs its resolved destination.")
        git_oid(target["revision"])


def _check_call(store, snapshot, call):
    _validate_call(call)
    scope = snapshot.mandate["scope"]
    grants = (entry for entry in scope["grants"] if entry["owner"] == call["owner"]
              and entry["operation"] == call["operation"])
    allowed = [prefix for entry in grants for prefix in entry["paths"]]
    require(all(any(path == prefix or path.startswith(prefix + "/") for prefix in allowed)
                for path in call["paths"]), "scope", "Current mandate lacks this owner, operation or path grant.")
    if call["destination"] is not None:
        require(call["destination"] == scope["destination"], "destination", "Git destination changed.")
    for path in call["paths"]:
        store.check_scope_path(path)
    target = call["target"]
    if target["path"] is not None and target["sha256"] is not None:
        store.check_reference({"path": target["path"], "sha256": target["sha256"]})
    elif target["path"] is not None and target["revision"] is None:
        require(store._missing(target["path"]), "stale_target", "The selected create target already exists.")


def _decision(store, pointer):
    validate_reference(pointer)
    path = pointer["path"]
    pattern = r"GOALS/[A-Za-z0-9][A-Za-z0-9_-]{0,95}/decisions/[0-9a-f]{64}\.json"
    require(re.fullmatch(pattern, path), "scope", "Select an exact goal decision record.")
    record, checksum = store._json(path)
    require(checksum == pointer["sha256"] and path.endswith("/" + checksum + ".json"),
            "stale_decision", "The immutable decision bytes changed.")
    return record


def _reference(goal_id, operation_id, row):
    return {"goal_id": goal_id, "operation_id": operation_id, "decision_sha256": row["decision"]["sha256"]}


def _operation(snapshot, call):
    checkpoint = snapshot.state["checkpoint"]
    return digest({"goal_id": snapshot.state["goal_id"], "cycle": checkpoint["cycle"],
                   "stage": checkpoint["stage"], "call": call})


def _binding(snapshot, observation):
    return {"project": snapshot.state["project"], "mandate": snapshot.state["mandate"],
            "mandate_revision": snapshot.mandate["revision"], "actor": observation["actor"],
            "generation": observation["generation"], "session_sha256": observation["session_sha256"]}


def reserve_decision(store, goal_id, expected_revision, expected_sha256, *, actor, call,
                     evidence, rationale, retry_receipt=None):
    """Persist one decision before dispatch and return its exact reference."""
    text(rationale, "delegated decision rationale", 1000)
    with store._locked():
        snapshot = store._expect(goal_id, expected_revision, expected_sha256)
        observation = store._authorize_actor(snapshot, actor)
        _check_call(store, snapshot, call)
        store.check_references(evidence, required=True)
        operation_id = _operation(snapshot, call)
        operations = snapshot.state["operations"]
        existing = operations.get(operation_id)
        pending = snapshot.state["pending_operation"]
        require(pending in {None, operation_id}, "operation_pending", "Reconcile the previous exact intent first.")
        binding = _binding(snapshot, observation)
        history = []
        if existing:
            prior = _decision(store, existing["decision"])
            if existing["status"] == "reserved":
                require(retry_receipt is None, "operation_pending", "The saved intent is still reserved.")
                if prior["binding"] == binding:
                    require(prior["evidence"] == evidence and prior["rationale"] == rationale,
                            "stale_decision", "Use the exact reserved decision and evidence.")
                    return _reference(goal_id, operation_id, existing)
            else:
                require(existing["status"] == "no_effect" and retry_receipt is not None
                        and retry_receipt == existing["result"], "operation_replayed",
                        "The original effect must be reconciled before selecting a retry.")
                store.check_reference(retry_receipt)
            history = [*existing["history"], {"decision": existing["decision"], "result": existing["result"]}]
        else:
            require(retry_receipt is None, "shape", "No earlier intent exists for this retry.")
        checkpoint = snapshot.state["checkpoint"]
        decision = {"schema_version": 1, "goal_id": goal_id, "operation_id": operation_id,
                    "goal_revision": snapshot.revision, "goal_sha256": snapshot.sha256,
                    "cycle": checkpoint["cycle"], "stage": checkpoint["stage"], "binding": binding,
                    "call": call, "evidence": evidence, "rationale": rationale,
                    "actor_observation": {"observed_at": observation["observed_at"],
                                          "evidence": observation["evidence"]},
                    "created_at": utc_now()}
        pointer = store._object(f"{store._goal(goal_id)}/decisions/{digest(decision)}.json", decision)
        row = {"status": "reserved", "decision": pointer, "result": None, "history": history}
        store._updated(snapshot, operations={**operations, operation_id: row}, pending_operation=operation_id)
        return _reference(goal_id, operation_id, row)


@contextmanager
def authorize_commit(store, reference, *, actor, call):
    """Enter the existing owner's actual commit window under the goal lock."""
    strict_keys(reference, REFERENCE_KEYS, "decision reference")
    goal_id = identifier(reference["goal_id"], "goal identity")
    operation_id = sha_value(reference["operation_id"])
    sha_value(reference["decision_sha256"])
    with store._locked():
        snapshot = store.show(goal_id)
        observation = store._authorize_actor(snapshot, actor)
        operations = snapshot.state["operations"]
        row = operations.get(operation_id)
        require(snapshot.state["pending_operation"] == operation_id and row is not None
                and row["status"] == "reserved" and _reference(goal_id, operation_id, row) == reference,
                "operation_replayed", "No current unconsumed decision matches this reference.")
        decision = _decision(store, row["decision"])
        require(decision["goal_id"] == goal_id and decision["operation_id"] == operation_id
                and decision["binding"] == _binding(snapshot, observation),
                "stale_decision", "Decision binds another goal, mandate, generation or session.")
        _check_call(store, snapshot, call)
        require(decision["call"] == call and _operation(snapshot, call) == operation_id,
                "stale_decision", "Exact owner target or arguments changed.")
        store.check_references(decision["evidence"], required=True)
        store._updated(snapshot, projection=False, operations={**operations, operation_id: {
            **row, "status": "committing", "commit_window_opened_at": utc_now(),
        }})
        yield decision
