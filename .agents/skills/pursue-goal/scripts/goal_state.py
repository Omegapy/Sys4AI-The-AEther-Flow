"""Project-local goal state and its immutable, versioned evidence links."""

from __future__ import annotations

import argparse
from contextlib import contextmanager
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import stat
import subprocess
import sys
from uuid import uuid4

import fcntl


RUNTIME = ".sys4ai/pursue-goal"
MAX_BYTES = 1024 * 1024
ID = re.compile(r"[A-Za-z0-9][A-Za-z0-9_-]{0,95}")
SHA = re.compile(r"[0-9a-f]{64}")
ACTOR = re.compile(r"/root(?:/[A-Za-z0-9_][A-Za-z0-9_-]{0,95})*")
SECRET = re.compile(r"(?i)(?:\\b(?:sk-(?:proj-)?[A-Za-z0-9_-]{16,}|gh[pousr]_[A-Za-z0-9]{16,})\\b|"
                    r"-----BEGIN [A-Z ]*PRIVATE KEY-----|\\bBearer\\s+\\S+)")
TERMINAL = {"completed", "cancelled"}
STOPPED = {"paused", "blocked"}
PENDING = {"reserved", "committing", "partial"}
MANDATE_FIELDS = (
    "objective", "criteria", "exclusions", "scientific_scope", "grants", "resource_limits",
    "continuation", "destination",
)
CHECKPOINT_FIELDS = (
    "cycle", "stage", "criterion_id", "next_action", "blocker", "owner_links", "research", "criteria",
    "delivery",
)
STATE_FIELDS = (
    "schema_version", "goal_id", "project", "mandate", "original_mandate", "revision", "status",
    "revoked", "execution", "checkpoint", "checkpoints", "operations", "pending_operation",
    "recommendations", "control", "completion", "created_at", "updated_at",
)


class GoalError(Exception):
    """An unfulfilled goal-owner precondition."""

    def __init__(self, code, message):
        self.code = code
        super().__init__(message)


class ProjectionPending(GoalError):
    def __init__(self, goal_id, sha256):
        super().__init__("projection_pending", "Canonical goal committed. Reopen it and repair projections.")
        self.goal_id = goal_id
        self.sha256 = sha256


def require(condition, code, message):
    if not condition:
        raise GoalError(code, message)


def strict_keys(value, keys, label):
    require(isinstance(value, dict) and set(value) == set(keys), "shape", f"Invalid {label} fields.")


def text(value, label, limit=600):
    require(isinstance(value, str) and 0 < len(value.strip()) <= limit and value == value.strip()
            and not any(ord(c) < 32 or ord(c) == 127 for c in value) and not SECRET.search(value),
            "shape", f"Invalid {label}. Use bounded, credential-free text.")
    return value


def identifier(value, label="identity"):
    require(isinstance(value, str) and ID.fullmatch(value), "shape", f"Invalid {label}.")
    return value


def sha_value(value):
    require(isinstance(value, str) and SHA.fullmatch(value), "shape", "Expected exact SHA-256.")
    return value


def utc_now():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def timestamp(value):
    text(value, "observation timestamp", 64)
    try:
        parsed = datetime.fromisoformat(value)
    except ValueError as exc:
        raise GoalError("shape", "Invalid observation timestamp.") from exc
    require(parsed.utcoffset() is not None, "shape", "Observation timestamp needs a UTC offset.")
    return value


def canonical_bytes(value):
    try:
        return (json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"),
                           allow_nan=False) + "\n").encode("utf-8")
    except (TypeError, ValueError, UnicodeError) as exc:
        raise GoalError("shape", "Expected canonical UTF-8 JSON data.") from exc


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, "shape", "Duplicate JSON key.")
        result[key] = value
    return result


def sha256(raw):
    return hashlib.sha256(raw).hexdigest()


def digest(value):
    return sha256(canonical_bytes(value))


def relative_path(value):
    text(value, "project-relative path", 512)
    path = PurePosixPath(value)
    require(value != "." and path.as_posix() == value and not path.is_absolute()
            and ".." not in path.parts and "\\" not in value, "path", "Path must be project-relative.")
    return value


def validate_reference(value):
    strict_keys(value, ("path", "sha256"), "evidence reference")
    relative_path(value["path"])
    sha_value(value["sha256"])
    return value


def git_oid(value):
    require(isinstance(value, str) and re.fullmatch(r"[0-9a-f]{40}|[0-9a-f]{64}", value),
            "shape", "Expected an immutable Git commit.")
    return value


def validate_destination(value):
    strict_keys(value, ("remote", "ref", "endpoint_sha256"), "Git destination")
    remote = text(value["remote"], "Git remote", 128)
    ref = text(value["ref"], "Git ref", 256)
    require(re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._/-]*", remote)
            and ref.startswith("refs/heads/") and all(p and not p.startswith(".") and
            not p.endswith(".lock") for p in ref.split("/"))
            and not any(c in ref for c in " ~^:?*[\\")
            and ".." not in ref and "@{" not in ref and not ref.endswith("."),
            "shape", "Expected a named remote and full branch ref.")
    sha_value(value["endpoint_sha256"])
    return value


@dataclass(frozen=True, kw_only=True)
class UserInvocation:
    """A normalized observation supplied by the trusted user-facing route."""

    action: str
    goal_id: str
    event_id: str
    message_sha256: str
    request_sha256: str
    observed_at: str


@dataclass(frozen=True, kw_only=True)
class ActorObservation:
    """An actual host observation of a current native actor and session."""

    actor: str
    generation: int
    session: str
    observed_at: str
    evidence: dict


@dataclass(frozen=True)
class Snapshot:
    state: dict
    mandate: dict
    sha256: str

    @property
    def revision(self):
        return self.state["revision"]


def control_request(goal_id, action, expected_revision, expected_sha256, reason):
    """Exact interpretation of a user's control request."""
    return {"goal_id": goal_id, "action": action, "revision": expected_revision,
            "sha256": expected_sha256, "reason": reason}


def _invocation(value, action, goal_id, request):
    require(isinstance(value, UserInvocation) and value.action == action and value.goal_id == goal_id,
            "invocation", "Obtain an actual user invocation for this exact goal and action.")
    text(value.event_id, "user event identifier", 160)
    sha_value(value.message_sha256)
    timestamp(value.observed_at)
    require(value.request_sha256 == digest(request), "invocation", "User observation binds another request.")
    return asdict(value)


def _actor(store, value):
    require(isinstance(value, ActorObservation) and isinstance(value.actor, str)
            and len(value.actor) <= 320 and ACTOR.fullmatch(value.actor)
            and type(value.generation) is int and value.generation > 0,
            "actor", "Supply the independently observed current native actor and generation.")
    text(value.session, "runtime session identity", 160)
    timestamp(value.observed_at)
    store.check_reference(value.evidence)
    require(value.evidence["path"].startswith(RUNTIME + "/"),
            "actor", "Native session evidence must use the private goal runtime path.")
    return {"actor": value.actor, "generation": value.generation,
            "session_sha256": sha256(value.session.encode("utf-8")),
            "observed_at": value.observed_at, "evidence": value.evidence}


def _mandate_input(value):
    fields = MANDATE_FIELDS
    if isinstance(value, dict) and "closeout_required" in value:
        fields += ("closeout_required",)
    strict_keys(value, fields, "mandate")
    closeout = value.get("closeout_required", False)
    require(type(closeout) is bool and (not closeout or value["destination"] is not None),
            "shape", "A required closeout needs a selected Git destination.")
    text(value["objective"], "objective", 1000)
    require(isinstance(value["criteria"], dict) and bool(value["criteria"]),
            "shape", "Supply named original goal criteria.")
    for key, description in value["criteria"].items():
        identifier(key, "criterion identity")
        text(description, "criterion")
    require(isinstance(value["exclusions"], list), "shape", "Supply the applicable exclusions.")
    for item in value["exclusions"]:
        text(item, "exclusion")
    scientific = value["scientific_scope"]
    strict_keys(scientific, ("mode", "protected_premises", "target"), "scientific scope")
    require(scientific["mode"] in ("fixed-assumption-audit", "open-construction"),
            "shape", "Select the scientific research mode.")
    require(isinstance(scientific["protected_premises"], list), "shape", "Supply the protected premises.")
    for item in scientific["protected_premises"]:
        text(item, "protected premise")
    text(scientific["target"], "scientific target")
    require(isinstance(value["grants"], list) and bool(value["grants"]), "shape", "Select explicit grants.")
    for entry in value["grants"]:
        strict_keys(entry, ("owner", "operation", "paths"), "owner grant")
        identifier(entry["owner"], "owner")
        identifier(entry["operation"], "operation")
        require(isinstance(entry["paths"], list) and bool(entry["paths"]),
                "shape", "Select the granted project write paths.")
        for path in entry["paths"]:
            relative_path(path)
    require(isinstance(value["resource_limits"], dict) and bool(value["resource_limits"]),
            "shape", "Record the selected resource limits with units in their keys.")
    for name, limit in value["resource_limits"].items():
        identifier(name, "resource limit")
        require(type(limit) is int and limit > 0, "shape", "Resource limits must be positive integers.")
    require(value["continuation"] == "explicit-resume", "shape", "Select explicit-resume continuation.")
    if value["destination"] is not None:
        validate_destination(value["destination"])


def _git(root, *args):
    env = dict(os.environ, GIT_OPTIONAL_LOCKS="0")
    for name in ("GIT_DIR", "GIT_WORK_TREE", "GIT_COMMON_DIR", "GIT_INDEX_FILE", "GIT_NAMESPACE"):
        env.pop(name, None)
    try:
        result = subprocess.run(["git", "-C", str(root), *args], capture_output=True, check=True,
                                env=env, timeout=10)
        return os.fsdecode(result.stdout.rstrip(b"\n"))
    except (OSError, subprocess.SubprocessError) as exc:
        raise GoalError("repository", "Current Git worktree and branch could not be verified.") from exc


class GoalStore:
    """Read exact goal records and serialize cooperative local writes."""

    def __init__(self, root):
        self.root = Path(root)
        require(self.root.is_absolute() and self.root.is_dir() and self.root == self.root.resolve(),
                "project", "Select the exact resolved project root.")
        project, _ = self._json("project.json", canonical=False)
        self.project_id = identifier(project.get("project_id"), "project identity")

    @contextmanager
    def _parent(self, path, create=False):
        parts = PurePosixPath(relative_path(path)).parts
        flags = os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW
        fd = os.open(self.root, flags)
        try:
            for name in parts[:-1]:
                if create:
                    try:
                        os.mkdir(name, mode=0o755, dir_fd=fd)
                    except FileExistsError:
                        pass
                    else:
                        os.fsync(fd)
                child = os.open(name, flags, dir_fd=fd)
                os.close(fd)
                fd = child
            yield fd, parts[-1]
        finally:
            os.close(fd)

    def _read(self, path, limit=MAX_BYTES):
        with self._parent(path) as (parent, name):
            fd = os.open(name, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK, dir_fd=parent)
            with os.fdopen(fd, "rb") as stream:
                st = os.fstat(stream.fileno())
                require(stat.S_ISREG(st.st_mode) and st.st_nlink == 1 and st.st_size <= limit,
                        "path", "Expected one bounded regular file.")
                raw = stream.read(limit + 1)
                require(len(raw) <= limit, "resource_limit", "The record exceeds its read budget.")
                return raw

    def _missing(self, path):
        try:
            with self._parent(path) as (parent, name):
                os.stat(name, dir_fd=parent, follow_symlinks=False)
        except FileNotFoundError:
            return True
        return False

    def _json(self, path, canonical=True):
        raw = self._read(path)
        try:
            value = json.loads(raw, object_pairs_hook=unique_object)
        except (ValueError, UnicodeError) as exc:
            raise GoalError("shape", "Cannot read the selected JSON record.") from exc
        require(isinstance(value, dict) and (not canonical or raw == canonical_bytes(value)),
                "shape", "Invalid canonical JSON record.")
        return value, sha256(raw)

    def _write(self, path, raw, *, immutable=False):
        require(len(raw) <= MAX_BYTES, "resource_limit", "The record exceeds its write budget.")
        with self._parent(path, create=True) as (parent, name):
            try:
                existing = os.stat(name, dir_fd=parent, follow_symlinks=False)
            except FileNotFoundError:
                existing = None
            if existing is not None:
                require(stat.S_ISREG(existing.st_mode) and existing.st_nlink == 1,
                        "path", "An unsafe file already occupies the requested path.")
                if immutable:
                    require(self._read(path) == raw, "immutable", "The immutable record already differs.")
                    return
            temporary = f".write-{uuid4().hex}"
            fd = os.open(temporary, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW,
                         0o600, dir_fd=parent)
            try:
                with os.fdopen(fd, "wb") as stream:
                    stream.write(raw)
                    stream.flush()
                    os.fsync(stream.fileno())
                if immutable:
                    os.link(temporary, name, src_dir_fd=parent, dst_dir_fd=parent,
                            follow_symlinks=False)
                else:
                    os.replace(temporary, name, src_dir_fd=parent, dst_dir_fd=parent)
            finally:
                try:
                    os.unlink(temporary, dir_fd=parent)
                except FileNotFoundError:
                    pass
            os.fsync(parent)

    @contextmanager
    def _locked(self):
        with self._parent(f"{RUNTIME}/store.lock", create=True) as (parent, name):
            fd = os.open(name, os.O_RDWR | os.O_CREAT | os.O_NOFOLLOW | os.O_NONBLOCK,
                         0o600, dir_fd=parent)
            try:
                st = os.fstat(fd)
                require(stat.S_ISREG(st.st_mode) and st.st_nlink == 1,
                        "path", "Expected the regular goal owner lock.")
                fcntl.flock(fd, fcntl.LOCK_EX)
                yield
            finally:
                os.close(fd)

    def check_scope_path(self, path):
        try:
            with self._parent(path) as (parent, name):
                entry = os.stat(name, dir_fd=parent, follow_symlinks=False)
        except FileNotFoundError:
            return
        except OSError as exc:
            raise GoalError("path", "The selected owner path crosses an unsafe ancestor.") from exc
        require(stat.S_ISDIR(entry.st_mode) or stat.S_ISREG(entry.st_mode) and entry.st_nlink == 1,
                "path", "The selected owner path crosses an unsafe entry.")

    def check_reference(self, value):
        validate_reference(value)
        try:
            observed = sha256(self._read(value["path"]))
        except OSError as exc:
            raise GoalError("stale_evidence", "The selected evidence cannot be reopened.") from exc
        require(observed == value["sha256"], "stale_evidence", "The selected evidence bytes changed.")
        return value

    def check_references(self, values, *, required=False):
        require(isinstance(values, list) and (not required or bool(values)),
                "shape", "Supply the applicable exact evidence references.")
        for value in values:
            self.check_reference(value)

    def _object(self, path, value):
        raw = canonical_bytes(value)
        self._write(path, raw, immutable=True)
        return {"path": path, "sha256": sha256(raw)}

    def _repository(self):
        root = _git(self.root, "rev-parse", "--show-toplevel")
        require(Path(root) == self.root, "repository", "The selected project is not this Git worktree root.")
        git_dir = _git(self.root, "rev-parse", "--absolute-git-dir")
        common_dir = _git(self.root, "rev-parse", "--path-format=absolute", "--git-common-dir")
        branch = _git(self.root, "symbolic-ref", "HEAD")
        require(branch.startswith("refs/heads/"), "repository", "Select a named local Git branch.")
        return {"project_id": self.project_id, "root": str(self.root),
                "git_dir": str(Path(git_dir).resolve()), "git_common_dir": str(Path(common_dir).resolve()),
                "branch": branch}

    @staticmethod
    def _goal(goal_id):
        return f"GOALS/{identifier(goal_id, 'goal identity')}"

    def _mandate(self, goal_id, reference):
        validate_reference(reference)
        prefix = self._goal(goal_id)
        require(reference["path"] == f"{prefix}/mandate.json"
                or re.fullmatch(re.escape(prefix) + r"/mandates/[0-9a-f]{64}\.json", reference["path"]),
                "shape", "The mandate reference is outside this goal's owner paths.")
        value, sha = self._json(reference["path"])
        strict_keys(value, ("schema_version", "goal_id", "revision", "project",
                            "invocation", "scope", "previous"), "mandate version")
        require(reference["path"].endswith("/mandate.json") or
                reference["path"].endswith(f"/{sha}.json"), "stale_mandate", "Mandate filename changed.")
        require(sha == reference["sha256"] and value.get("goal_id") == goal_id
                and value.get("schema_version") == 1 and type(value.get("revision")) is int
                and value["revision"] > 0, "stale_mandate", "The bound mandate changed.")
        _mandate_input(value.get("scope"))
        return value

    def show(self, goal_id):
        """Pure canonical inspection, including both current and original mandate."""
        state, sha = self._json(self._goal(goal_id) + "/goal.json")
        strict_keys(state, STATE_FIELDS, "goal state")
        origin = self._mandate(goal_id, state["original_mandate"])
        mandate = self._mandate(goal_id, state["mandate"])
        require(state["schema_version"] == 1 and state["goal_id"] == goal_id
                and type(state["revision"]) is int and state["revision"] > 0
                and state["project"] == origin["project"] == mandate["project"]
                and state["project"]["project_id"] == self.project_id
                and state["project"]["root"] == str(self.root), "project", "Goal project binding differs.")
        require(state["status"] in {"active", *TERMINAL, *STOPPED} and type(state["revoked"]) is bool
                and isinstance(state["operations"], dict) and isinstance(state["recommendations"], dict),
                "shape", "Invalid goal lifecycle state.")
        strict_keys(state["checkpoint"], CHECKPOINT_FIELDS, "checkpoint")
        require(state["pending_operation"] is None or
                state["operations"].get(state["pending_operation"], {}).get("status") in PENDING,
                "shape", "Invalid pending operation link.")
        return Snapshot(state, mandate, sha)

    def _expect(self, goal_id, expected_revision, expected_sha256):
        snapshot = self.show(goal_id)
        require(type(expected_revision) is int and expected_revision == snapshot.revision
                and expected_sha256 == snapshot.sha256, "stale_goal", "Reopen the exact goal revision.")
        return snapshot

    def _authorize_actor(self, snapshot, actor, *, active=True):
        observed = _actor(self, actor)
        if active:
            require(snapshot.state["status"] == "active" and not snapshot.state["revoked"],
                    "goal_inactive", "The goal has no authority for new work.")
        binding = snapshot.state["execution"]
        self.check_reference(binding["evidence"])
        require(all(observed[key] == binding[key] for key in ("actor", "generation", "session_sha256")),
                "actor", "The observed actor or session differs from the current goal binding.")
        require(self._repository() == snapshot.state["project"], "repository", "Goal worktree binding changed.")
        return observed

    def _goal_ids(self):
        if self._missing("GOALS"):
            return []
        self.check_scope_path("GOALS")
        return [path.name for path in sorted((self.root / "GOALS").iterdir())
                if ID.fullmatch(path.name) and not self._missing(f"GOALS/{path.name}/goal.json")]

    def _project(self, state):
        checkpoint = state["checkpoint"]
        goal_id = state["goal_id"]
        goal_page = (
            f"# {goal_id}\n\nState: {state['status']}\n\n"
            f"Cycle: {checkpoint['cycle']}\n\nStage: {checkpoint['stage']}\n\n"
            f"Criterion: {checkpoint['criterion_id'] or 'None selected'}\n\n"
            f"Next action: {checkpoint['next_action'] or 'None'}\n\n"
            f"Blocker: {checkpoint['blocker'] or 'None'}\n\n"
            f"Pending operation: {state['pending_operation'] or 'None'}\n\n"
            "See [canonical state](goal.json) for exact owner links and criteria.\n"
        )
        self._write(self._goal(goal_id) + "/GOAL.md", goal_page.encode("utf-8"))
        links = [f"- [{name}](./{name}/GOAL.md)" for name in self._goal_ids()]
        self._write("GOALS/INDEX.md", ("# Goals\n\n" + "\n".join(links) + "\n").encode("utf-8"))

    def _publish(self, state, *, project=True):
        raw = canonical_bytes(state)
        goal_id = state["goal_id"]
        self._write(self._goal(goal_id) + "/goal.json", raw)
        checksum = sha256(raw)
        if project:
            try:
                self._project(state)
            except (OSError, GoalError) as exc:
                raise ProjectionPending(goal_id, checksum) from exc
        return checksum

    def _updated(self, snapshot, *, projection=True, **changes):
        state = {**snapshot.state, **changes, "revision": snapshot.revision + 1, "updated_at": utc_now()}
        self._publish(state, project=projection)
        return self.show(state["goal_id"])

    def create(self, goal_id, scope, *, invocation, actor):
        prefix = self._goal(goal_id)
        _mandate_input(scope)
        provenance = _invocation(invocation, "start", goal_id, scope)
        with self._locked():
            if not self._missing(f"{prefix}/goal.json"):
                current = self.show(goal_id)
                initial = self._mandate(goal_id, current.state["original_mandate"])
                require(initial["invocation"] == provenance and initial["scope"] == scope,
                        "goal_exists", "An exact goal already uses this identity.")
                return current
            for other in self._goal_ids():
                snapshot = self.show(other)
                initial = self._mandate(other, snapshot.state["original_mandate"])["invocation"]
                require(initial["event_id"] != provenance["event_id"], "invocation",
                        "The observed user invocation already opened another goal.")
            execution = _actor(self, actor)
            require(execution["generation"] == 1, "actor", "A new goal starts at generation one.")
            project = self._repository()
            payload = {"schema_version": 1, "goal_id": goal_id, "revision": 1, "project": project,
                       "invocation": provenance, "scope": scope, "previous": None}
            original = self._object(f"{prefix}/mandate.json", payload)
            checkpoint = {"cycle": 1, "stage": "recommendation", "criterion_id": next(iter(scope["criteria"])),
                          "next_action": "Select the next bounded recommendation.", "blocker": None,
                          "owner_links": [], "research": [], "delivery": None,
                          "criteria": {key: {"status": "unmet", "evidence": []}
                                       for key in scope["criteria"]}}
            state = {"schema_version": 1, "goal_id": goal_id, "project": project, "mandate": original,
                     "original_mandate": original, "revision": 1, "status": "active", "revoked": False,
                     "execution": execution, "checkpoint": checkpoint, "checkpoints": [], "operations": {},
                     "pending_operation": None, "recommendations": {}, "control": provenance,
                     "completion": None, "created_at": provenance["observed_at"], "updated_at": utc_now()}
            self._publish(state)
            return self.show(goal_id)

    def repair_projections(self, goal_id, expected_revision, expected_sha256):
        with self._locked():
            snapshot = self._expect(goal_id, expected_revision, expected_sha256)
            self._project(snapshot.state)
            return snapshot

    def control(self, goal_id, expected_revision, expected_sha256, *, action, reason, invocation):
        text(reason, "control reason")
        require(action in {"pause", "cancel", "revoke"}, "lifecycle", "Select a supported stop action.")
        request = control_request(goal_id, action, expected_revision, expected_sha256, reason)
        observed = _invocation(invocation, action, goal_id, request)
        with self._locked():
            snapshot = self._expect(goal_id, expected_revision, expected_sha256)
            require(snapshot.state["status"] not in TERMINAL, "lifecycle", "The goal is terminal.")
            status = "cancelled" if action == "cancel" else "paused"
            return self._updated(snapshot, status=status, revoked=action == "revoke" or
                                 snapshot.state["revoked"], control={**observed, "reason": reason})

    def block(self, goal_id, expected_revision, expected_sha256, *, actor, reason):
        text(reason, "current blocker")
        with self._locked():
            snapshot = self._expect(goal_id, expected_revision, expected_sha256)
            self._authorize_actor(snapshot, actor)
            return self._updated(snapshot, status="blocked",
                                 checkpoint={**snapshot.state["checkpoint"], "blocker": reason})

    def resume(self, goal_id, expected_revision, expected_sha256, *, invocation, actor, reason,
               ownership_evidence):
        text(reason, "resume reason")
        request = control_request(goal_id, "resume", expected_revision, expected_sha256, reason)
        observed = _invocation(invocation, "resume", goal_id, request)
        with self._locked():
            snapshot = self._expect(goal_id, expected_revision, expected_sha256)
            require(not snapshot.state["revoked"] and snapshot.state["status"] not in TERMINAL,
                    "lifecycle", "The saved goal cannot resume under this mandate.")
            require(self._repository() == snapshot.state["project"], "repository", "Goal worktree binding changed.")
            self.check_references(ownership_evidence, required=True)
            execution = _actor(self, actor)
            prior = snapshot.state["execution"]
            if snapshot.state["status"] == "active":
                require(execution["session_sha256"] != prior["session_sha256"],
                        "actor", "An active goal needs a fresh session after observed owner reconciliation.")
            require(execution["generation"] == prior["generation"] + 1,
                    "actor", "Resume needs the next observed generation after owner reconciliation.")
            return self._updated(snapshot, status="active", execution=execution,
                                 control={**observed, "reason": reason, "ownership": ownership_evidence},
                                 checkpoint={**snapshot.state["checkpoint"], "blocker": None})

    def amend_mandate(self, goal_id, expected_revision, expected_sha256, scope, *, invocation):
        _mandate_input(scope)
        request = {"revision": expected_revision, "sha256": expected_sha256, "scope": scope}
        observed = _invocation(invocation, "amend", goal_id, request)
        with self._locked():
            snapshot = self._expect(goal_id, expected_revision, expected_sha256)
            require(snapshot.state["status"] in STOPPED and snapshot.state["pending_operation"] is None,
                    "lifecycle", "Stop and reconcile the current work before changing the mandate.")
            origin = self._mandate(goal_id, snapshot.state["original_mandate"])
            require(all(scope["criteria"].get(key) == criterion
                        for key, criterion in origin["scope"]["criteria"].items()),
                    "criteria", "Original criteria remain bound to this goal. Select a new goal for replacement.")
            payload = {**snapshot.mandate, "scope": scope, "revision": snapshot.mandate["revision"] + 1,
                       "invocation": observed, "previous": snapshot.state["mandate"]}
            mandate = self._object(f"{self._goal(goal_id)}/mandates/{digest(payload)}.json", payload)
            prior_scope = snapshot.mandate["scope"]
            checkpoint = dict(snapshot.state["checkpoint"])
            research_changed = any(scope[key] != prior_scope[key]
                                   for key in ("objective", "scientific_scope", "exclusions"))
            if research_changed:
                checkpoint["criteria"] = {}
            checkpoint["criteria"] = {key: checkpoint["criteria"].get(key, {"status": "unmet", "evidence": []})
                                      for key in scope["criteria"]}
            if checkpoint["criterion_id"] not in checkpoint["criteria"]:
                checkpoint["criterion_id"] = None
            if research_changed or scope["destination"] != prior_scope["destination"]:
                checkpoint["delivery"] = None
            archive = self._archive_checkpoint(snapshot)
            return self._updated(snapshot, mandate=mandate, revoked=False, status="paused",
                                 checkpoint=checkpoint, control=observed,
                                 checkpoints=[*snapshot.state["checkpoints"], archive])

    def checkpoint(self, goal_id, expected_revision, expected_sha256, *, actor, checkpoint):
        with self._locked():
            snapshot = self._expect(goal_id, expected_revision, expected_sha256)
            self._authorize_actor(snapshot, actor)
            require(snapshot.state["pending_operation"] is None, "operation_pending",
                    "Reconcile the current owner operation before advancing the checkpoint.")
            self._check_checkpoint(checkpoint, snapshot)
            archive = self._archive_checkpoint(snapshot)
            return self._updated(snapshot, checkpoint=checkpoint,
                                 checkpoints=[*snapshot.state["checkpoints"], archive])

    def _archive_checkpoint(self, snapshot):
        previous = {"revision": snapshot.revision, "checkpoint": snapshot.state["checkpoint"]}
        return self._object(f"{self._goal(snapshot.state['goal_id'])}/cycles/{digest(previous)}.json", previous)

    def _check_checkpoint(self, checkpoint, snapshot):
        strict_keys(checkpoint, CHECKPOINT_FIELDS, "checkpoint")
        cycle = snapshot.state["checkpoint"]["cycle"]
        require(type(checkpoint["cycle"]) is int and checkpoint["cycle"] in {cycle, cycle + 1},
                "shape", "Use the current or next cycle after owner reconciliation.")
        identifier(checkpoint["stage"], "goal stage")
        for name in ("next_action", "blocker"):
            if checkpoint[name] is not None:
                text(checkpoint[name], name)
        strict_keys(checkpoint["criteria"], snapshot.mandate["scope"]["criteria"], "criterion statuses")
        require(checkpoint["criterion_id"] is None or checkpoint["criterion_id"] in checkpoint["criteria"],
                "shape", "Select a criterion from this mandate.")
        for value in checkpoint["criteria"].values():
            strict_keys(value, ("status", "evidence"), "criterion observation")
            require(value["status"] in {"unmet", "met", "blocked"}, "shape", "Invalid criterion status.")
            self.check_references(value["evidence"], required=value["status"] == "met")
        require(isinstance(checkpoint["owner_links"], list) and isinstance(checkpoint["research"], list),
                "shape", "Expected thin owner and research links.")
        for link in checkpoint["owner_links"]:
            self._owner_observation(link)
        identities = set()
        for item in checkpoint["research"]:
            strict_keys(item, ("handoff", "review_id", "source", "pending_gate", "receipts"), "research link")
            self.check_reference(item["handoff"])
            if item["review_id"] is not None:
                text(item["review_id"], "coordinator review identity", 160)
            if item["source"] is not None:
                git_oid(item["source"])
                require(item["review_id"] is not None, "shape",
                        "A committed research link needs its coordinator review identity.")
            if item["pending_gate"] is not None:
                text(item["pending_gate"], "coordinator pending gate", 160)
            self.check_references(item["receipts"], required=True)
            identity = item["review_id"] or item["handoff"]["sha256"]
            require(identity not in identities, "shape", "Duplicate research link.")
            identities.add(identity)
        if checkpoint["delivery"] is not None:
            self._delivery_observation(snapshot, checkpoint, required=True)

    def _delivery_observation(self, snapshot, checkpoint, *, required=False, final=False):
        link = checkpoint["delivery"]
        destination = snapshot.mandate["scope"]["destination"]
        if link is None:
            require(not required, "delivery", "Attach the selected current-cycle delivery.")
            return
        strict_keys(link, ("operation_id", "observed_commit", "receipt", "observed_at"), "delivery link")
        observed_commit = git_oid(link["observed_commit"])
        timestamp(link["observed_at"])
        row = snapshot.state["operations"].get(sha_value(link["operation_id"]))
        require(row is not None and row["status"] == "committed", "delivery",
                "Select the observed committed delivery.")
        from goal_authority import _decision
        decision = _decision(self, row["decision"])
        require(destination is not None and decision["cycle"] == checkpoint["cycle"]
                and decision["call"]["operation"] == "push" and decision["call"]["destination"] == destination
                and decision["call"]["target"]["revision"] == observed_commit,
                "delivery", "The immutable decision binds a different cycle, head or destination.")
        if final and snapshot.mandate["scope"].get("closeout_required", False):
            require(decision["stage"] == "closeout", "delivery", "The required closeout has no observed delivery.")
        self.check_reference(row["result"])
        result, _ = self._json(row["result"]["path"])
        observation = result["observation"]
        require(observation["receipt"] == link["receipt"] and observation["observed_at"] == link["observed_at"]
                and observation["operation_id"] == link["operation_id"], "delivery",
                "The checkpoint points to a different owner readback.")
        self.check_reference(link["receipt"])
        readback, _ = self._json(link["receipt"]["path"], canonical=False)
        require(readback.get("status") == "delivered" and readback.get("destination") == destination
                and readback.get("observed_commit") == observed_commit, "delivery",
                "The coordinator receipt has no matching delivered commit.")

    def _owner_observation(self, value):
        strict_keys(value, ("owner", "target_id", "revision", "observed_at", "receipt"), "owner observation")
        identifier(value["owner"], "owner")
        text(value["target_id"], "owner target", 240)
        require(type(value["revision"]) is int and value["revision"] > 0 or
                isinstance(value["revision"], str), "shape", "Supply the observed owner revision.")
        if isinstance(value["revision"], str):
            text(value["revision"], "owner revision", 160)
        timestamp(value["observed_at"])
        self.check_reference(value["receipt"])

    def reconcile_operation(self, goal_id, expected_revision, expected_sha256, *, actor, operation_id,
                            outcome, observation):
        require(outcome in {"committed", "partial", "no_effect"}, "shape",
                "Attach an observed owner result. Leave an uncertain operation pending.")
        sha_value(operation_id)
        with self._locked():
            snapshot = self._expect(goal_id, expected_revision, expected_sha256)
            self._authorize_actor(snapshot, actor, active=False)
            row = snapshot.state["operations"].get(operation_id)
            require(operation_id == snapshot.state["pending_operation"] and row is not None
                    and row["status"] in PENDING, "operation_pending", "Select the exact unreconciled intent.")
            from goal_authority import _decision
            decision = _decision(self, row["decision"])
            fields = ("owner", "target_id", "revision", "observed_at", "receipt", "operation_id")
            if isinstance(observation, dict) and "create_readback" in observation:
                fields += ("create_readback",)
            strict_keys(observation, fields, "operation observation")
            require(observation["operation_id"] == operation_id, "operation_owner",
                    "The receipt observation belongs to another operation.")
            self._owner_observation({key: value for key, value in observation.items()
                                     if key not in {"operation_id", "create_readback"}})
            if row["status"] == "reserved":
                require(outcome == "no_effect", "operation_owner", "The commit window never opened.")
            if row["status"] == "partial":
                require(outcome != "no_effect", "operation_owner", "This operation already has an observed effect.")
            require(observation["owner"] == decision["call"]["owner"],
                    "operation_owner", "The receipt is from another owner.")
            target = decision["call"]["target"]
            if observation["target_id"] != target["id"]:
                require(outcome != "no_effect" and decision["call"]["operation"] in {"create", "new"}
                        and target["revision"] is None and target["sha256"] is None
                        and "create_readback" in observation, "operation_owner",
                        "The receipt is for another target without linked create readback.")
                readback = self.check_reference(observation["create_readback"])
                value, _ = self._json(readback["path"], canonical=False)
                expected = {"schema_version": 1, "owner": observation["owner"], "goal_id": goal_id,
                            "operation_id": operation_id, "decision_sha256": row["decision"]["sha256"],
                            "create_identity": target["id"], "target_id": observation["target_id"],
                            "receipt": observation["receipt"]}
                require(value == expected, "operation_owner", "Create readback binds another exact intent.")
            result = {"schema_version": 1, "decision": row["decision"], "outcome": outcome,
                      "observation": observation}
            receipt = self._object(f"{self._goal(goal_id)}/decisions/results/{digest(result)}.json", result)
            history = row["history"]
            if row["result"] is not None:
                history = [*history, {"decision": row["decision"], "result": row["result"]}]
            operations = {**snapshot.state["operations"], operation_id: {
                **row, "status": outcome, "result": receipt, "history": history,
            }}
            return self._updated(snapshot, operations=operations,
                                 pending_operation=operation_id if outcome == "partial" else None)

    def complete(self, goal_id, expected_revision, expected_sha256, *, actor, assessment,
                 delivery_operation_id=None):
        """Close only an evidenced goal after independent assessment and required delivery."""
        with self._locked():
            snapshot = self._expect(goal_id, expected_revision, expected_sha256)
            observed = self._authorize_actor(snapshot, actor)
            require(snapshot.state["pending_operation"] is None, "operation_pending",
                    "Reconcile current owner effects before completion.")
            checkpoint = snapshot.state["checkpoint"]
            self._check_checkpoint(checkpoint, snapshot)
            require(checkpoint["blocker"] is None and all(value["status"] == "met"
                    for value in checkpoint["criteria"].values()), "criteria",
                    "Every goal criterion needs current support before completion.")
            strict_keys(assessment, ("actor", "assignment_id", "goal_revision", "goal_sha256", "evidence"),
                        "independent assessment")
            require(isinstance(assessment["actor"], str) and ACTOR.fullmatch(assessment["actor"])
                    and assessment["actor"] != observed["actor"]
                    and assessment["goal_revision"] == snapshot.revision
                    and assessment["goal_sha256"] == snapshot.sha256, "criteria",
                    "Reopen the current independent goal assessment.")
            identifier(assessment["assignment_id"], "assessment assignment")
            self.check_references(assessment["evidence"], required=True)
            destination = snapshot.mandate["scope"]["destination"]
            if destination is not None:
                self._delivery_observation(snapshot, checkpoint, required=True, final=True)
                require(delivery_operation_id == checkpoint["delivery"]["operation_id"], "delivery",
                        "Complete against the exact linked delivery operation.")
            else:
                require(delivery_operation_id is None, "delivery", "No Git destination is selected.")
            completion = {"actor": observed["actor"], "generation": observed["generation"],
                          "assessment": assessment, "delivery_operation_id": delivery_operation_id,
                          "observed_at": utc_now()}
            return self._updated(snapshot, status="completed", completion=completion,
                                 checkpoint={**checkpoint, "next_action": None})


def main(argv=None):
    parser = argparse.ArgumentParser(description="Read one exact canonical goal.")
    parser.add_argument("--project-root", required=True)
    parser.add_argument("action", choices=["show"])
    parser.add_argument("goal_id")
    args = parser.parse_args(argv)
    try:
        result = GoalStore(Path(args.project_root)).show(args.goal_id)
    except (GoalError, OSError) as exc:
        print(json.dumps({"status": "held", "code": getattr(exc, "code", "filesystem"),
                          "message": str(exc) if isinstance(exc, GoalError) else "Goal storage is unavailable."}))
        return 2
    print(json.dumps({"sha256": result.sha256, "state": result.state, "mandate": result.mandate}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
