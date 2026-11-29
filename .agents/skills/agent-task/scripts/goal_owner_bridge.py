"""In-process host binding for the existing delegated owner entrypoints."""

from contextlib import contextmanager
from contextvars import ContextVar
from dataclasses import dataclass
import importlib.util
from pathlib import Path
import sys


class DelegationError(Exception):
    """The supported host or a required current observation is unavailable."""


@dataclass(frozen=True)
class _Binding:
    store: object
    reference: dict
    observe: object
    verify: object
    recovering: bool


_current = ContextVar("goal_owner_binding", default=None)
_skills = Path(__file__).resolve().parents[2]
_skill_scripts = _skills / "pursue-goal" / "scripts"


def _load_module(name, path):
    existing = sys.modules.get(name)
    if existing is not None:
        if Path(existing.__file__).resolve() != path:
            raise DelegationError("Goal owner code comes from a different installation.")
        return existing
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise DelegationError("The installed goal owner is unavailable.")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    try:
        spec.loader.exec_module(module)
    except BaseException:
        sys.modules.pop(name, None)
        raise
    return module


def _load_goal_module(name):
    return _load_module(name, _skill_scripts / (name + ".py"))


def _authority():
    _load_goal_module("goal_state")
    return _load_goal_module("goal_authority")


@contextmanager
def delegated(store, reference, *, observe, verify, recovering=False):
    """Bind a reference with trusted, live host callbacks for one owner call.

    The host enrolls both callbacks in its protected process. No CLI, input
    file or environment variable can enroll callbacks. Keep callbacks read-only.
    """
    state = _load_goal_module("goal_state")
    authority = _authority()
    if (_current.get() is not None or not isinstance(store, state.GoalStore)
            or not callable(observe) or not callable(verify) or type(recovering) is not bool):
        raise DelegationError("A single protected host and both observation callbacks are required.")
    try:
        state.strict_keys(reference, authority.REFERENCE_KEYS, "decision reference")
        state.identifier(reference["goal_id"], "goal identity")
        state.sha_value(reference["operation_id"])
        state.sha_value(reference["decision_sha256"])
    except state.GoalError as exc:
        raise DelegationError(str(exc)) from exc
    token = _current.set(_Binding(store, dict(reference), observe, verify, recovering))
    try:
        yield
    finally:
        _current.reset(token)


def active():
    return _current.get() is not None


def create_call(owner, operation, arguments, catalog):
    state = _load_goal_module("goal_state")
    target = {"id": f"{owner}:{operation}:{state.digest(arguments)}", "path": None,
              "revision": None, "sha256": None}
    return _authority().owner_call(owner, operation, target, arguments, [catalog])


def existing_call(owner, operation, target_id, path, revision, sha256, arguments, *, paths=()):
    target = {"id": target_id, "path": path, "revision": revision, "sha256": sha256}
    return _authority().owner_call(owner, operation, target, arguments, [path, *paths])


def _require_approved_trd(store, details):
    plan = details["after"]
    sources = [source for source in plan["sources"] if source.get("kind") == "trd"]
    if not sources:
        raise DelegationError("The plan needs an exact source from the approved TRD owner.")
    owner = _load_module("goal_trd_owner_reader", _skills / "to-trd/scripts/trd.py")
    state = _load_goal_module("goal_state")
    locators = {}
    for source in sources:
        try:
            locator = Path(source["locator"])
            absolute = locator if locator.is_absolute() else store.root / locator
            relative = absolute.relative_to(store.root)
            if len(relative.parts) != 2 or relative.parts[0] != "TRDs":
                raise ValueError("Select a canonical TRD in this project.")
        except (ValueError, TypeError) as exc:
            raise DelegationError("Select an exact canonical TRD source in this project.") from exc
        locators.setdefault(relative, []).append(source)
    for relative, versions in locators.items():
        try:
            raw = store._read(relative.as_posix())
            current = owner.parse_document(store.root / relative, raw)
        except (OSError, TypeError, ValueError, owner.TrdError) as exc:
            raise DelegationError("Cannot reopen a current approved TRD from its owner.") from exc
        exact = any(source.get("digest") == "sha256:" + current.sha256
                    and source.get("external_id") in (None, current.meta["trd_id"]) for source in versions)
        if (current.meta["schema_version"] != owner.SCHEMA_VERSION or current.meta["status"] != "trd_done"
                or not exact or state.sha256(raw) != current.sha256):
            raise DelegationError("The exact plan source is no longer an approved TRD.")


def _require_executing_plan(binding, details):
    snapshot = binding.store.show(binding.reference["goal_id"])
    row = snapshot.state["operations"].get(binding.reference["operation_id"])
    if row is None or row["decision"]["sha256"] != binding.reference["decision_sha256"]:
        raise DelegationError("Reopen the current owner decision and exact executing plan.")
    decision = _authority()._decision(binding.store, row["decision"])
    selected = [ref for ref in decision["evidence"] if Path(ref["path"]).name == "plan.json"
                and Path(ref["path"]).parts[:1] == ("Implementation_Plans",)]
    if len(selected) != 1:
        raise DelegationError("The Task bootstrap needs one exact executing plan as decision evidence.")
    reference = binding.store.check_reference(selected[0])
    path = binding.store.root / reference["path"]
    if len(Path(reference["path"]).parts) != 3:
        raise DelegationError("Select one canonical project plan.")
    owner = _load_module("goal_plan_owner_reader", _skills / "to-implementation-plan/scripts/plan_state.py")
    try:
        context = owner.resolve_context(str(binding.store.root), "Implementation_Plans")
        record = owner.load_plan_record(context, path.parent)
    except owner.AppError as exc:
        raise DelegationError("Cannot reopen the actual current plan owner state.") from exc
    if record.sha256 != reference["sha256"] or record.plan["status"] != "in_progress" or record.plan["validation"]["status"] != "pass":
        raise DelegationError("The selected Task does not have a currently executable plan baseline.")
    _require_approved_trd(binding.store, {"after": record.plan})
    event = (details or {}).get("event")
    if event is not None and (reference not in event["data"]["source_refs"] or reference not in event["data"]["context"]):
        raise DelegationError("Bind the same executing plan in the Task manager's source and context refs.")


@contextmanager
def commit(project_root, call, *, checks=(), details=None):
    """Reopen current host and prerequisite observations under the owner lock."""
    binding = _current.get()
    if binding is None:
        raise DelegationError("The protected host has supplied no delegated decision.")
    if Path(project_root).absolute() != binding.store.root:
        raise DelegationError("The delegated decision selects a different project root.")
    state = _load_goal_module("goal_state")
    authority = _authority()
    try:
        if call["owner"] == "plan" and "approved_trd" in checks:
            _require_approved_trd(binding.store, details)
        if call["owner"] == "task" and "plan_execution_authority" in checks:
            _require_executing_plan(binding, details)
        if binding.verify(binding.store, dict(binding.reference), call, tuple(checks), details) is not True:
            raise DelegationError("Current independent prerequisite evidence is missing or inconclusive.")
        actor = binding.observe(binding.store, dict(binding.reference), call)
        if not isinstance(actor, state.ActorObservation):
            raise DelegationError("An actual current native actor observation is required.")
        if details and "native_actor" in details and details["native_actor"] != actor.actor:
            raise DelegationError("The owner request selects a different actor than the observed host.")
        if binding.recovering:
            window = recovery_module().authorize_recovery(binding.store, binding.reference, actor=actor, call=call,
                                                           original=(details or {}).get("original"))
        else:
            window = authority.authorize_commit(binding.store, binding.reference, actor=actor, call=call)
        with window as decision:
            yield decision
    except state.GoalError as exc:
        raise DelegationError(str(exc)) from exc


def recovery_module():
    return _load_goal_module("goal_recovery")


def record_owner_lock(lock_path):
    binding = _current.get()
    if binding is None:
        raise DelegationError("An observed goal binding is required to register a delegated lock.")
    try:
        return recovery_module().record_lock(binding.store, lock_path, binding.reference)
    except (_load_goal_module("goal_state").GoalError, OSError, ValueError) as exc:
        raise DelegationError("The delegated lock's exact acquisition could not be recorded.") from exc


@contextmanager
def recover_owner_lock(root, owner, lock_path, lock_id, arguments, *, transaction):
    binding = _current.get()
    if binding is None:
        raise DelegationError("A protected goal binding is required to recover a lock.")
    state = _load_goal_module("goal_state")
    recovery = recovery_module()
    try:
        goal_id = binding.reference["goal_id"]
        expected = arguments["lock_proof"]
        selected = recovery.require_current_lock(binding.store, lock_path, expected=expected,
                                                 transaction=transaction, goal_id=goal_id)
        current = selected["owner"]
        call = existing_call(owner, "recover-lock", lock_id, current["path"], None, current["sha256"],
                             arguments, paths=(lock_path.relative_to(root).as_posix(),))
        details = dict(selected)
        if "actor" in arguments:
            details["native_actor"] = arguments["actor"]
        with commit(root, call, checks=("owner_transaction_disposition", "lock_acquisition_provenance"),
                    details=details):
            recovery.require_current_lock(binding.store, lock_path, expected=expected,
                                          transaction=transaction, goal_id=goal_id)
            yield lambda: recovery.remove_current_lock(binding.store, lock_path, expected=expected,
                                                       transaction=transaction, goal_id=goal_id)
    except (state.GoalError, OSError, ValueError) as exc:
        raise DelegationError(str(exc)) from exc


def _transaction_path(binding, path):
    state = _load_goal_module("goal_state")
    relative = path.relative_to(binding.store.root).as_posix()
    return relative, f"{state.RUNTIME}/owner-transactions/{state.digest(relative)}.json"


def record_transaction(path, checksum):
    binding = _current.get()
    relative, record = _transaction_path(binding, path)
    return binding.store._object(record, {"owner_intent": {"path": relative, "sha256": checksum},
                                         "original": binding.reference})


def transaction_lineage(path, checksum):
    binding = _current.get()
    relative, record = _transaction_path(binding, path)
    try:
        value, _ = binding.store._json(record)
    except OSError as exc:
        raise DelegationError("No exact delegated acquisition record owns this transaction.") from exc
    if value.get("owner_intent") != {"path": relative, "sha256": checksum}:
        raise DelegationError("The exact owner transaction changed after its delegated admission.")
    return value.get("original")
