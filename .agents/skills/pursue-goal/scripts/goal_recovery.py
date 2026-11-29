"""Exact owner-lock observations and bounded delegated recovery evidence."""

from contextlib import contextmanager
import ctypes
import fcntl
import json
import os
from pathlib import Path
import socket
import stat
import subprocess
import sys

import goal_authority as authority
from goal_state import GoalError, RUNTIME, canonical_bytes, digest, require, sha256, strict_keys, utc_now


_MAX_LOCK_OWNER_BYTES = 16384
_DIR_FLAGS = os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW
_PROCESS_FIELDS = ("host", "boot", "pid", "start")
_REPAIR_OPERATIONS = frozenset({"recover-lock", "recover-transaction", "recover-projections"})


def _pending_original(store, snapshot, original):
    strict_keys(original, authority.REFERENCE_KEYS, "original owner decision")
    operation_id = snapshot.state["pending_operation"]
    row = snapshot.state["operations"].get(operation_id)
    require(row is not None and row["status"] in {"committing", "partial"}
            and original == authority._reference(snapshot.state["goal_id"], operation_id, row),
            "operation_pending", "Reopen the exact admitted or partially reconciled original decision.")
    return authority._decision(store, row["decision"])


def _repair_path(store, reference):
    strict_keys(reference, authority.REFERENCE_KEYS, "recovery decision")
    authority.sha_value(reference["operation_id"])
    authority.sha_value(reference["decision_sha256"])
    return f'{store._goal(reference["goal_id"])}/decisions/recovery/{reference["operation_id"]}.json'


def reserve_recovery(store, original, expected_revision, expected_sha256, *, actor, call, evidence):
    """Persist one exact recovery instruction without replaying the original call."""
    with store._locked():
        snapshot = store._expect(original["goal_id"], expected_revision, expected_sha256)
        observation = store._authorize_actor(snapshot, actor)
        previous = _pending_original(store, snapshot, original)
        authority._check_call(store, snapshot, call)
        require(call["operation"] in _REPAIR_OPERATIONS and call["owner"] == previous["call"]["owner"],
                "operation_owner", "Recovery belongs to the same exact owner as the original operation.")
        store.check_references(evidence, required=True)
        operation_id = digest({"original": original, "generation": observation["generation"], "call": call})
        decision = {"schema_version": 1, "original": original, "binding": authority._binding(snapshot, observation),
                    "call": call, "evidence": evidence}
        reference = {"goal_id": original["goal_id"], "operation_id": operation_id, "decision_sha256": digest(decision)}
        path = _repair_path(store, reference)
        if not store._missing(path):
            row, _ = store._json(path)
            require(row["status"] == "reserved" and row["decision"] == decision,
                    "operation_replayed", "Review the prior recovery effect before selecting another instruction.")
            return reference
        store._object(path, {"status": "reserved", "decision": decision, "receipt": None})
        return reference


@contextmanager
def authorize_recovery(store, reference, *, actor, call, original):
    """Use the existing owner lock and a bounded second goal-lock window."""
    path = _repair_path(store, reference)
    with store._locked():
        snapshot = store.show(reference["goal_id"])
        observation = store._authorize_actor(snapshot, actor)
        row, _ = store._json(path)
        decision = row["decision"]
        require(row["status"] == "reserved" and digest(decision) == reference["decision_sha256"],
                "operation_replayed", "The selected recovery request is no longer unconsumed.")
        previous = _pending_original(store, snapshot, decision["original"])
        require(original == decision["original"] and call == decision["call"] and call["operation"] in _REPAIR_OPERATIONS
                and call["owner"] == previous["call"]["owner"]
                and decision["binding"] == authority._binding(snapshot, observation),
                "stale_decision", "The recovery request, actual owner or native binding changed.")
        authority._check_call(store, snapshot, call)
        store.check_references(decision["evidence"], required=True)
        store._write(path, canonical_bytes({**row, "status": "committing"}))
        yield decision


def reconcile_recovery(store, reference, *, actor, receipt, disposition):
    """Retain an independently reopened owner receipt on the original lineage."""
    require(disposition in {"committed", "partial", "no_effect"}, "operation_owner", "Select an observed recovery result.")
    path = _repair_path(store, reference)
    with store._locked():
        snapshot = store.show(reference["goal_id"])
        store._authorize_actor(snapshot, actor, active=False)
        row, _ = store._json(path)
        require(row["status"] in {"committing", "partial"} and digest(row["decision"]) == reference["decision_sha256"],
                "operation_owner", "Select the exact admitted recovery instruction.")
        _pending_original(store, snapshot, row["decision"]["original"])
        store.check_reference(receipt)
        previous = row["receipt"]
        require(row["status"] != "partial" or disposition != "no_effect",
                "operation_owner", "Observed recovery effects cannot be erased.")
        readback = {"recovery": reference, "receipt": receipt, "previous": previous,
                    "outcome": disposition, "observed_at": utc_now()}
        retained = store._object(f'{store._goal(reference["goal_id"])}/decisions/recovery/results/{digest(readback)}.json', readback)
        store._write(path, canonical_bytes({**row, "status": disposition, "receipt": retained}))
        return retained


@contextmanager
def owner_gate(lock_path):
    """Serialize acquisition and recovery through the same owner directory."""
    fd = os.open(lock_path.parent, _DIR_FLAGS)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        yield
    finally:
        os.close(fd)


class _DarwinProcessInfo(ctypes.Structure):
    _fields_ = [(name, ctypes.c_uint32) for name in (
        "flags", "status", "xstatus", "pid", "ppid", "uid", "gid", "ruid", "rgid", "svuid", "svgid", "reserved"
    )] + [("comm", ctypes.c_char * 16), ("name", ctypes.c_char * 32)] + [
        (name, ctypes.c_uint32) for name in ("nfiles", "pgid", "pjobc", "tdev", "tpgid")
    ] + [("nice", ctypes.c_int32), ("start_seconds", ctypes.c_uint64), ("start_microseconds", ctypes.c_uint64)]


def _boot_identity():
    if sys.platform == "darwin":
        response = subprocess.run(["/usr/sbin/sysctl", "-n", "kern.bootsessionuuid"],
                                  capture_output=True, text=True, timeout=3, check=True)
        identity = response.stdout.strip()
    elif sys.platform.startswith("linux"):
        identity = Path("/proc/sys/kernel/random/boot_id").read_text(encoding="ascii").strip()
    else:
        raise GoalError("process_identity", "The boot observation interface is unavailable.")
    require(len(identity) == 36, "process_identity", "The boot identity observation is unavailable.")
    return identity.lower()


def _process_start(pid):
    if sys.platform.startswith("linux"):
        raw = Path(f"/proc/{pid}/stat").read_text(encoding="utf-8")
        return [int(raw.rsplit(")", 1)[1].split()[19])]
    if sys.platform == "darwin":
        info = _DarwinProcessInfo()
        size = ctypes.sizeof(info)
        require(size == 136, "process_identity", "The kernel process identity layout changed.")
        query = ctypes.CDLL("/usr/lib/libproc.dylib").proc_pidinfo
        query.argtypes = [ctypes.c_int, ctypes.c_int, ctypes.c_uint64, ctypes.c_void_p, ctypes.c_int]
        query.restype = ctypes.c_int
        count = query(pid, 3, 0, ctypes.byref(info), size)
        require(count == size and info.pid == pid, "process_identity", "The kernel process start is unavailable.")
        return [info.start_seconds, info.start_microseconds]
    raise GoalError("process_identity", "The kernel process start interface is unavailable.")


def _process_identity(pid):
    try:
        return {"host": socket.gethostname(), "boot": _boot_identity(), "pid": pid, "start": _process_start(pid)}
    except (OSError, subprocess.SubprocessError, UnicodeError, ValueError, IndexError) as exc:
        raise GoalError("process_identity", "The current boot and process start could not be observed.") from exc


def _require_stopped(process):
    strict_keys(process, _PROCESS_FIELDS, "lock process observation")
    pid = process["pid"]
    require(type(pid) is int and 0 < pid < 2**31 and isinstance(process["start"], list)
            and process["start"] and all(type(value) is int and value >= 0 for value in process["start"]),
            "process_identity", "The lock has insufficient kernel process identity evidence.")
    try:
        require(process["host"] == socket.gethostname() and process["boot"] == _boot_identity(),
                "process_identity", "The lock belongs to another host or boot session.")
        os.kill(pid, 0)
    except ProcessLookupError:
        return
    except (OSError, subprocess.SubprocessError, UnicodeError) as exc:
        raise GoalError("process_liveness", "The lock owner's liveness could not be confirmed.") from exc
    raise GoalError("process_liveness", "A process still occupies the lock owner's PID.")


def _identity(info):
    return [info.st_dev, info.st_ino]


@contextmanager
def _open_lock(store, lock_path):
    relative = lock_path.relative_to(store.root).as_posix()
    store.check_scope_path(relative)
    with store._parent(relative) as (parent, name):
        lock = os.open(name, _DIR_FLAGS, dir_fd=parent)
        try:
            yield parent, name, lock, relative
        finally:
            os.close(lock)


def _snapshot_lock(lock_fd, relative):
    require(sorted(os.listdir(lock_fd)) == ["owner.json"], "owner_lock",
            "The selected lock has missing or unexpected contents.")
    owner_fd = os.open("owner.json", os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK, dir_fd=lock_fd)
    with os.fdopen(owner_fd, "rb") as handle:
        owner_info = os.fstat(handle.fileno())
        require(stat.S_ISREG(owner_info.st_mode) and owner_info.st_nlink == 1,
                "owner_lock", "Expected one regular owner metadata file.")
        raw = handle.read(_MAX_LOCK_OWNER_BYTES + 1)
    require(0 < len(raw) <= _MAX_LOCK_OWNER_BYTES, "owner_lock", "Lock metadata is outside its read budget.")
    try:
        owner = json.loads(raw)
    except (UnicodeError, ValueError) as exc:
        raise GoalError("owner_lock", "Lock metadata is unreadable.") from exc
    require(isinstance(owner, dict), "owner_lock", "Lock metadata is not an object.")
    reference = {"path": relative + "/owner.json", "sha256": sha256(raw)}
    return {"directory": _identity(os.fstat(lock_fd)), "owner": reference}, owner


def _marker_path(lock):
    return f"{RUNTIME}/owner-locks/{digest(lock)}.json"


def record_lock(store, lock_path, reference):
    """Persist a locked acquisition's own kernel identity and exact owner bytes."""
    with _open_lock(store, lock_path) as (_parent, _name, fd, relative):
        lock, owner = _snapshot_lock(fd, relative)
    pid = owner.get("process_id", owner.get("pid"))
    require(type(pid) is int and pid == os.getpid(), "process_identity", "The calling process did not acquire this lock.")
    value = {"schema_version": 1, "lock": lock, "project": str(store.root),
             "process": _process_identity(pid), "reference": dict(reference), "observed_at": utc_now()}
    return store._object(_marker_path(lock), value)


def inspect_lock(store, lock_path, *, transaction):
    """Return current read-only proof for the owning helper's transaction view."""
    with _open_lock(store, lock_path) as (_parent, _name, fd, relative):
        lock, owner = _snapshot_lock(fd, relative)
    try:
        marker, checksum = store._json(_marker_path(lock))
    except FileNotFoundError as exc:
        raise GoalError("owner_lock", "The current lock has no qualified acquisition record.") from exc
    require(marker.get("schema_version") == 1 and marker.get("lock") == lock
            and marker.get("project") == str(store.root) and isinstance(marker.get("reference"), dict),
            "owner_lock", "The acquisition evidence is for a different lock or project.")
    process = marker.get("process")
    strict_keys(process, _PROCESS_FIELDS, "lock process observation")
    require(process["pid"] == owner.get("process_id", owner.get("pid")),
            "process_identity", "The lock owner and recorded kernel process differ.")
    _require_stopped(process)
    return {"owner": lock["owner"], "acquisition": {"path": _marker_path(lock), "sha256": checksum},
            "original": marker["reference"], "transaction": transaction}


def require_current_lock(store, lock_path, *, expected, transaction, goal_id):
    current = inspect_lock(store, lock_path, transaction=transaction)
    require(current == expected, "stale_lock", "The lock or the owner's transaction disposition changed.")
    require(current["original"].get("goal_id") == goal_id, "owner_lock", "The lock belongs to a different goal.")
    return current


def remove_current_lock(store, lock_path, *, expected, transaction, goal_id):
    """Release only the exact current lock while the existing owner gate is held."""
    current = require_current_lock(store, lock_path, expected=expected, transaction=transaction, goal_id=goal_id)
    marker, _ = store._json(current["acquisition"]["path"])
    with _open_lock(store, lock_path) as (parent, name, fd, relative):
        lock, _ = _snapshot_lock(fd, relative)
        require(lock == marker["lock"] and _identity(os.stat(name, dir_fd=parent, follow_symlinks=False))
                == lock["directory"], "stale_lock", "The lock changed before release.")
        released = f".{name}.released-{digest(lock)}"
        try:
            os.stat(released, dir_fd=parent, follow_symlinks=False)
        except FileNotFoundError:
            pass
        else:
            raise GoalError("stale_lock", "The exact retained lock destination already exists.")
        os.rename(name, released, src_dir_fd=parent, dst_dir_fd=parent)
        retained = (lock_path.parent / released).relative_to(store.root).as_posix()
        status = "lock_removed"
        try:
            os.fsync(parent)
        except OSError:
            status = "release_sync_pending"
        return {"status": status, "retained_owner": {"path": f"{retained}/owner.json", "sha256": lock["owner"]["sha256"]},
                "acquisition": current["acquisition"]}
