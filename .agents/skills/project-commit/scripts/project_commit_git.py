"""Git and durable local transaction primitives for the Æther-Flow commit skills."""
from __future__ import annotations

from contextlib import contextmanager
from copy import deepcopy
from dataclasses import dataclass
import fcntl
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import shutil
import stat
import subprocess
import sys
from time import monotonic_ns, sleep
import tempfile
import uuid


OID = re.compile(r"[0-9a-f]{40}|[0-9a-f]{64}")
SHA256 = re.compile(r"[0-9a-f]{64}")
STATE_NAME = "sys4ai-project-commit"
GIT_CONTEXT = {
    "GIT_ALTERNATE_OBJECT_DIRECTORIES", "GIT_COMMON_DIR", "GIT_CONFIG",
    "GIT_CONFIG_PARAMETERS", "GIT_DIR", "GIT_GRAFT_FILE", "GIT_INDEX_FILE",
    "GIT_NAMESPACE", "GIT_OBJECT_DIRECTORY", "GIT_PREFIX",
    "GIT_QUARANTINE_PATH", "GIT_REPLACE_REF_BASE", "GIT_SHALLOW_FILE",
    "GIT_WORK_TREE",
}


class Hold(Exception):
    """Leave completed work intact and report the exact prerequisite."""

    def __init__(self, code, message, **details):
        super().__init__(message)
        self.result = {"status": "pending", "code": code, "message": message, **details}


def require(ok, code, message, **details):
    if not ok:
        raise Hold(code, message, **details)


def digest(raw):
    return hashlib.sha256(raw).hexdigest() if raw is not None else None


def encode(value):
    return (json.dumps(value, ensure_ascii=True, sort_keys=True, indent=2, allow_nan=False) + "\n").encode()


def decode_json(raw):
    def fields(rows):
        result = {}
        for key, value in rows:
            if key in result:
                raise ValueError("duplicate JSON key")
            result[key] = value
        return result

    def invalid_constant(value):
        raise ValueError("nonfinite JSON number")

    return json.loads(raw, object_pairs_hook=fields, parse_constant=invalid_constant)


def path_name(value):
    require(isinstance(value, str) and value and not any(ord(c) < 32 or ord(c) == 127 for c in value),
            "invalid_path", "Select an exact project-relative Git file path.")
    p = PurePosixPath(value)
    require(p.parts and not p.is_absolute() and p.as_posix() == value
            and ".." not in p.parts and all(part.casefold() != ".git" for part in p.parts),
            "invalid_path", "Select a normalized project-relative path outside Git internals.", path=value)
    return value


def safe_file(root, value, *, symlink=False):
    p = root
    parts = PurePosixPath(path_name(value)).parts
    for index, part in enumerate(parts):
        p /= part
        if index == len(parts) - 1 and symlink:
            continue
        require(not p.is_symlink(), "unsafe_path", "A symlink crosses the selected file boundary.", path=value)
    return p


def file_bytes(path, *, optional=False, symbolic=False, limit=None):
    if symbolic and path.is_symlink():
        return os.fsencode(os.readlink(path))
    try:
        fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
    except FileNotFoundError:
        if optional:
            return None
        raise
    with os.fdopen(fd, "rb") as stream:
        before = os.fstat(stream.fileno())
        require(stat.S_ISREG(before.st_mode), "unsafe_file", "Expected a regular file.", path=str(path))
        require(limit is None or before.st_size <= limit, "file_too_large", "The selected file exceeds its read bound.", path=str(path))
        raw = stream.read() if limit is None else stream.read(limit + 1)
        after = os.fstat(stream.fileno())
    current = path.lstat()
    identity = lambda s: (s.st_dev, s.st_ino, s.st_size, s.st_mtime_ns, s.st_ctime_ns)
    require(identity(before) == identity(after) == identity(current) and len(raw) == before.st_size,
            "file_changed", "The selected file changed while being read.", path=str(path))
    return raw


def load_json(path):
    try:
        value = decode_json(file_bytes(path, limit=32_000_000))
    except (UnicodeError, ValueError) as exc:
        raise Hold("invalid_json", "The selected input is not valid JSON.", path=str(path)) from exc
    require(isinstance(value, dict), "invalid_json", "Expected a JSON object.", path=str(path))
    return value


def sync_directory(path):
    with_directory = os.open(path, os.O_RDONLY | os.O_DIRECTORY)
    try:
        os.fsync(with_directory)
    finally:
        os.close(with_directory)


def atomic_bytes(path, data, *, mode=None):
    with tempfile.NamedTemporaryFile(dir=path.parent, prefix=".write-", delete=False) as stream:
        temporary = Path(stream.name)
        try:
            if mode is not None:
                os.fchmod(stream.fileno(), mode)
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())
            os.replace(temporary, path)
            sync_directory(path.parent)
        finally:
            temporary.unlink(missing_ok=True)


@dataclass(frozen=True)
class Entry:
    mode: str
    oid: str


class Repository:
    def __init__(self, root):
        self.root = Path(root).absolute()
        require(self.root.resolve() == self.root and self.root.is_dir(),
                "wrong_root", "Select the resolved project checkout root.")
        top = Path(self.line("rev-parse", "--show-toplevel")).resolve()
        require(top == self.root, "wrong_root", "Select the owning Git worktree root.", observed=str(top))
        require(self.line("rev-parse", "--is-bare-repository") == "false",
                "wrong_root", "The selected repository has no working tree.")
        self.common = Path(self.line("rev-parse", "--path-format=absolute", "--git-common-dir")).resolve()
        self.git_dir = Path(self.line("rev-parse", "--absolute-git-dir")).resolve()
        self.index = Path(self.line("rev-parse", "--path-format=absolute", "--git-path", "index"))
        self.oid_size = 64 if self.line("rev-parse", "--show-object-format") == "sha256" else 40

    def invocation(self, arguments, *, index=None, git_dir=None, configuration=(), literal_pathspecs=True):
        # Caller repository overrides must not redirect the exact selected root.
        env = {k: v for k, v in os.environ.items()
               if k not in GIT_CONTEXT and not k.startswith(("GIT_CONFIG_KEY_", "GIT_CONFIG_VALUE_"))
               and k not in {"GIT_CONFIG_COUNT", "GIT_GLOB_PATHSPECS", "GIT_NOGLOB_PATHSPECS",
                             "GIT_ICASE_PATHSPECS"}}
        env.update(GIT_OPTIONAL_LOCKS="0", GIT_NO_REPLACE_OBJECTS="1", GIT_NO_LAZY_FETCH="1",
                   GIT_LITERAL_PATHSPECS="1", GIT_TERMINAL_PROMPT="0")
        if configuration:
            env["GIT_CONFIG_COUNT"] = str(len(configuration))
            for index_config, (key, value) in enumerate(configuration):
                env[f"GIT_CONFIG_KEY_{index_config}"] = key
                env[f"GIT_CONFIG_VALUE_{index_config}"] = value
        if not literal_pathspecs or arguments[0] == "check-ignore":
            env.pop("GIT_LITERAL_PATHSPECS", None)
        if index is not None:
            env["GIT_INDEX_FILE"] = str(index)
        cmd = ["git", "-C", str(self.root)]
        if git_dir is not None:
            cmd += ["--git-dir", str(git_dir), "--work-tree", str(self.root)]
        return cmd + list(arguments), env

    def run(self, *arguments, index=None, git_dir=None, data=None, timeout=120, configuration=(),
            literal_pathspecs=True):
        cmd, env = self.invocation(arguments, index=index, git_dir=git_dir, configuration=configuration,
                                   literal_pathspecs=literal_pathspecs)
        try:
            return subprocess.run(cmd, input=data, stdout=subprocess.PIPE,
                                  stderr=subprocess.PIPE, env=env, timeout=timeout)
        except subprocess.TimeoutExpired as exc:
            raise Hold("git_timeout", "Git stopped responding. Reopen the recorded operation before retrying.",
                       operation=arguments[0]) from exc

    def git(self, *arguments, **kwargs):
        result = self.run(*arguments, **kwargs)
        require(result.returncode == 0, "git_failed", "Git rejected the selected operation.",
                operation=arguments[0], exit_code=result.returncode)
        return result.stdout

    def line(self, *arguments, **kwargs):
        return os.fsdecode(self.git(*arguments, **kwargs).rstrip(b"\n"))

    def oid(self, value):
        require(isinstance(value, str) and len(value) == self.oid_size and OID.fullmatch(value),
                "invalid_object", "Select an exact full Git object ID.")
        return value

    def ref_oid(self, ref):
        return self.oid(self.line("rev-parse", "--verify", ref + "^{commit}"))

    def tracking_tip(self, ref):
        require(isinstance(ref, str) and ref.startswith("refs/remotes/")
                and self.run("check-ref-format", ref).returncode == 0,
                "research_source_ref", "Select a full, existing Git tracking ref for local research publication.")
        return self.ref_oid(ref)

    def head(self):
        ref = self.run("symbolic-ref", "--quiet", "HEAD")
        require(ref.returncode == 0, "detached_head", "Select a checked-out local branch.")
        branch = os.fsdecode(ref.stdout.rstrip(b"\n"))
        require(branch.startswith("refs/heads/"), "invalid_branch", "HEAD must name a local branch.")
        return branch, self.ref_oid(branch)

    def ancestor(self, before, after):
        self.oid(before)
        self.oid(after)
        result = self.run("merge-base", "--is-ancestor", before, after)
        require(result.returncode in (0, 1), "unknown_history", "The selected ancestry cannot be established.",
                ancestor=before, descendant=after)
        return result.returncode == 0

    def commit_info(self, commit):
        self.oid(commit)
        require(self.ref_oid(commit) == commit, "wrong_object", "The selected object must be a commit.")
        parts = self.line("show", "--no-show-signature", "-s", "--format=%T%n%P", commit).split("\n")
        return {"source": commit, "tree": parts[0], "parents": parts[1].split() if len(parts) > 1 else []}

    def descendants(self, baseline, head):
        self.oid(baseline)
        self.oid(head)
        return self.line("rev-list", "--topo-order", "--reverse", f"{baseline}..{head}").splitlines()

    def diff(self, parent, commit):
        self.oid(commit)
        base = [parent] if parent else ["--root"]
        if parent:
            self.oid(parent)
        raw = self.git("diff-tree", "-r", "--no-commit-id", "--no-renames", "--name-status",
                       "-z", *base, commit)
        fields = raw.split(b"\0")[:-1]
        return [{"status": code.decode("ascii"), "path": os.fsdecode(path)}
                for code, path in zip(fields[::2], fields[1::2], strict=True)]

    def tree_entries(self, tree, paths):
        self.oid(tree)
        if not paths:
            return {}
        raw = self.git("ls-tree", "-r", "-z", "--full-tree", tree, "--", *paths)
        result = {}
        for line in raw.split(b"\0")[:-1]:
            data, name = line.split(b"\t", 1)
            mode, _, oid = data.decode("ascii").split()
            result[os.fsdecode(name)] = Entry(mode, oid)
        return result

    def index_entries(self, paths=(), *, index=None):
        args = ["--", *paths] if paths else []
        raw = self.git("ls-files", "--stage", "-z", *args, index=index)
        result = {}
        for line in raw.split(b"\0")[:-1]:
            data, name = line.split(b"\t", 1)
            mode, oid, stage = data.decode("ascii").split()
            require(stage == "0", "unmerged_index", "Resolve unmerged index entries first.")
            result[os.fsdecode(name)] = Entry(mode, oid)
        return result

    def blob(self, entry, *, limit=None):
        if entry is None:
            return None
        if entry.mode == "160000":
            return entry.oid.encode("ascii")
        oid = self.oid(entry.oid)
        if limit is not None:
            require(int(self.line("cat-file", "-s", oid)) <= limit, "file_too_large",
                    "The committed artifact exceeds the selected read bound.")
        return self.git("cat-file", "blob", oid)

    def tree_digest(self, tree, relative):
        e = self.tree_entries(tree, [relative]).get(relative)
        return digest(self.blob(e))

    def update_index(self, index, entries):
        zero = "0" * self.oid_size
        records = [f"0 {zero}\t".encode() + os.fsencode(path) + b"\0" for path in entries]
        records.extend(f"{entry.mode} {entry.oid}\t".encode() + os.fsencode(path) + b"\0"
                       for path, entry in entries.items() if entry is not None)
        if records:
            self.git("update-index", "-z", "--index-info", index=index, data=b"".join(records))

    def merge_staging(self, directory, relative, base, staged, selected):
        if staged == base or staged == selected:
            return selected
        if selected == base:
            return staged
        # Preserve overlapping-but-identical hunks and independent staged hunks.
        # Structural conflicts or overlapping edits require an explicit new selection.
        entries = (staged, base, selected)
        require(all(e is not None and e.mode in {"100644", "100755"} for e in entries),
                "index_reconciliation_conflict", "Staged and selected file versions conflict.", path=relative)
        if staged.mode == base.mode:
            mode = selected.mode
        else:
            require(selected.mode in {base.mode, staged.mode}, "index_reconciliation_conflict",
                    "The staged file mode conflicts with the selected mode.", path=relative)
            mode = staged.mode
        files = [directory / name for name in ("staged", "base", "selected")]
        for p, e in zip(files, entries, strict=True):
            p.write_bytes(self.blob(e))
        result = self.run("merge-file", "--stdout", *(str(p) for p in files))
        require(result.returncode == 0, "index_reconciliation_conflict",
                "The selected hunks conflict with changes that remain staged.", path=relative)
        oid = self.line("hash-object", "-w", "--stdin", data=result.stdout)
        return Entry(mode, oid)

    def plan_commit(self, directory, selection):
        branch, parent = self.head()
        require((branch, parent) == (selection.get("branch"), selection.get("head")),
                "selection_stale", "The selected branch or parent changed.", branch=branch, head=parent)
        if self.index.exists():
            original = file_bytes(self.index)
        else:
            original = None
        # A normal one-parent commit cannot consume Git's merge state.
        for marker in ("MERGE_HEAD", "CHERRY_PICK_HEAD", "REVERT_HEAD", "rebase-merge", "rebase-apply", "sequencer"):
            require(not (self.git_dir / marker).exists(), "operation_in_progress",
                    "Finish the existing Git operation before making a scoped commit.", marker=marker)
        selected = {}
        for row in selection["entries"]:
            path = path_name(row["path"])
            require(path not in selected, "duplicate_selection", "A path has more than one selection.", path=path)
            require(row["from"] in {"staged", "worktree", "patch"} and
                    (row["sha256"] is None or isinstance(row["sha256"], str) and SHA256.fullmatch(row["sha256"])),
                    "invalid_selection", "Each selection requires a source and exact SHA-256 or deletion.", path=path)
            if "blob_sha256" in row:
                require(isinstance(row["blob_sha256"], str) and SHA256.fullmatch(row["blob_sha256"]),
                        "invalid_selection", "An exact post-filter Git blob requires a SHA-256.", path=path)
            selected[path] = row
        paths = list(selected)
        if not paths:
            return None

        require(not self.git("ls-files", "--unmerged", "-z"), "unmerged_index",
                "Resolve unmerged index entries first.")
        staged = self.index_entries(paths)
        initial = self.tree_entries(parent, paths)
        alternate = directory / "selected-index"
        self.git("read-tree", parent, index=alternate)
        indexed = {}
        working = []
        patched = set()
        for path, row in selected.items():
            source = row["from"]
            if source == "patch":
                patched.add(path)
                continue
            if source == "staged":
                entry = staged.get(path)
                require(digest(self.blob(entry)) == row["sha256"], "selection_stale",
                        "The approved staged blob changed.", path=path)
                indexed[path] = entry
            else:
                raw = file_bytes(safe_file(self.root, path, symlink=True), optional=True, symbolic=True)
                require(digest(raw) == row["sha256"], "selection_stale",
                        "The approved working file changed.", path=path)
                if raw is None:
                    indexed[path] = None
                else:
                    working.append(path)
        self.update_index(alternate, indexed)
        if working:
            # Use Git's normal clean filters, including LFS, in the temporary index.
            self.git("add", "--sparse", "--", *working, index=alternate)
            for path in working:
                raw = file_bytes(safe_file(self.root, path, symlink=True), symbolic=True)
                require(digest(raw) == selected[path]["sha256"], "selection_stale",
                        "The working file changed while Git was recording it.", path=path)
        if patched:
            patch = selection.get("patch")
            require(isinstance(patch, str) and patch, "invalid_patch", "Supply the exact approved Git patch.")
            before = self.line("write-tree", index=alternate)
            self.git("apply", "--cached", "--whitespace=nowarn", "-", index=alternate, data=patch.encode())
            after = self.line("write-tree", index=alternate)
            changed = self.git("diff", "--name-only", "--no-renames", "-z", before, after)
            require({os.fsdecode(p) for p in changed.split(b"\0")[:-1]} == patched, "patch_scope",
                    "The patch does not change exactly its selected paths.")
        else:
            require("patch" not in selection, "invalid_patch", "The patch needs an exact path selection.")

        tree = self.line("write-tree", index=alternate)
        raw_paths = self.git("diff", "--name-only", "--no-renames", "-z", parent, tree)
        changed_paths = [os.fsdecode(p) for p in raw_paths.split(b"\0")[:-1]]
        require(set(changed_paths) <= selected.keys(), "selection_scope",
                "Git's temporary tree changed outside the requested paths.")
        chosen = self.tree_entries(tree, paths)
        for path, row in selected.items():
            actual = chosen[path].mode if path in chosen else None
            prior = initial[path].mode if path in initial else None
            require(actual == row.get("mode", prior if actual is not None else None),
                    "selection_mode_stale", "The Git mode differs from the approved selection.", path=path,
                    observed_mode=actual, expected_mode=row.get("mode", prior))
            if "blob_sha256" in row:
                require(digest(self.blob(chosen.get(path), limit=32_000_000)) == row["blob_sha256"],
                        "selection_blob_stale", "The selected Git blob differs from the accepted bytes.", path=path)
        for path in patched:
            require(digest(self.blob(chosen.get(path))) == selected[path]["sha256"], "selection_stale",
                    "The patch post-image differs from the approved Git blob.", path=path)
        if not changed_paths:
            return None

        reconciled = directory / "real-index-next"
        if original is None:
            self.git("read-tree", parent, index=reconciled)
        else:
            reconciled.write_bytes(original)
        updates = {}
        for path in changed_paths:
            next_entry = self.merge_staging(directory, path, initial.get(path), staged.get(path), chosen.get(path))
            if selection.get("lean_scope") == "project" and path.endswith(".lean"):
                require(next_entry == chosen.get(path), "lean_staged_version_pending",
                        "Reconcile the distinct staged and working Lean changes before a project-wide commit.", path=path)
            if next_entry != staged.get(path):
                updates[path] = next_entry
        self.update_index(reconciled, updates)
        actual = file_bytes(self.index, optional=True)
        require(actual == original and self.head() == (branch, parent), "selection_stale",
                "The branch or real Git index changed during preparation.")
        next_raw = file_bytes(reconciled)
        return {"branch": branch, "parent": parent, "tree": tree, "paths": changed_paths,
                "index_before": digest(original), "index_after": digest(next_raw)}


class Checkpoint:
    def __init__(self, repo, project):
        self.repo = repo
        self.project = project
        self.directory = repo.common / STATE_NAME
        self.path = self.directory / "state.json"
        self.goal_intent = None

    def read_view(self, scope=None):
        store = CheckpointStore(self)
        view = store.read()
        if view.version == 2:
            store.family(view)
        require(scope is None, "checkpoint_scope", "Read the registered worktree through its scoped owner.")
        return view

    def read_state(self):
        require(not self.directory.is_symlink(), "unsafe_checkpoint", "The Git checkpoint is a symlink.")
        require(self.path.exists() or not present(self.directory / "successor-enrollment"),
                "checkpoint_identity", "The selected successor anchor is missing. Reopen the original adoption.")
        self.state = load_json(self.path) if self.path.exists() else {
            "schema_version": 1, "project": self.project, "baseline": None, "reviews": {},
            "worktrees": {}, "published_git": [], "git_transaction": None,
        }
        require(self.state.get("schema_version") == 1 and self.state.get("project") == self.project,
                "checkpoint_identity", "The checkpoint belongs to another project or version.")
        self.worktree_key = str(self.repo.git_dir)

    @contextmanager
    def locked(self):
        require(not self.directory.is_symlink(), "unsafe_checkpoint", "The Git checkpoint is a symlink.")
        self.directory.mkdir(mode=0o700, exist_ok=True)
        with os.fdopen(os.open(self.directory / "lock", os.O_RDWR | os.O_CREAT | os.O_NOFOLLOW, 0o600), "rb+") as lock:
            require(stat.S_ISREG(os.fstat(lock.fileno()).st_mode), "unsafe_checkpoint", "Invalid checkpoint lock.")
            try:
                fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
            except BlockingIOError as exc:
                raise Hold("operation_busy", "Another invocation owns the repository checkpoint.") from exc
            self.read_state()
            try:
                yield
            finally:
                fcntl.flock(lock, fcntl.LOCK_UN)

    def save(self):
        atomic_bytes(self.path, encode(self.state))

    def run_binding(self):
        binding = self.state["worktrees"].get(self.worktree_key)
        require(binding, "invocation_missing", "Begin an authorized skill invocation for this worktree.")
        branch, _ = self.repo.head()
        require(branch == binding["branch"], "branch_changed", "The selected worktree is on a different branch.")
        return binding

    def dir_for(self, txn):
        name = txn["directory"]
        require(re.fullmatch(r"commit-[0-9a-f]{32}", name), "checkpoint_corrupt", "Unknown transaction workspace.")
        path = self.directory / name
        require(path.is_dir() and not path.is_symlink(), "checkpoint_corrupt", "Transaction workspace is unavailable.")
        return path

    def commit(self, selection, message, *, kind, source=None, review_id=None):
        require(self.state["git_transaction"] is None, "git_transaction_pending",
                "Reconcile the prior Git transaction first.")
        require(isinstance(message, str) and message.strip(), "missing_message", "Supply an approved commit message.")
        directory = self.directory / ("commit-" + uuid.uuid4().hex)
        directory.mkdir(mode=0o700)
        try:
            plan = self.repo.plan_commit(directory, selection)
        except (OSError, Hold, KeyError, TypeError):
            shutil.rmtree(directory)
            raise
        if plan is None:
            shutil.rmtree(directory)
            return None
        transaction = {
            **plan, "directory": directory.name, "worktree": self.worktree_key, "kind": kind,
            "source": source, "request": digest(encode({"selection": selection, "message": message})),
            "message_sha256": digest(message.encode()), "step": "prepared", "candidate": None,
        }
        if review_id is not None:
            transaction["review_id"] = review_id
        if self.goal_intent is not None:
            transaction["goal_intent"] = self.goal_intent
        atomic_bytes(directory / "message", message.encode())
        self.state["git_transaction"] = transaction
        self.save()
        return self.resume_commit()

    def candidate_worktree(self, directory, txn):
        detached = directory / "detached"
        if not (detached / ".git").is_file():
            require(txn["step"] == "prepared", "commit_uncertain",
                    "The detached commit workspace is unavailable. Reconcile the saved Git transaction.")
            self.repo.git("worktree", "add", "--detach", "--no-checkout", str(detached), txn["parent"])
        raw = file_bytes(detached / ".git", limit=8192).decode().strip()
        require(raw.startswith("gitdir: "), "worktree_identity", "Git did not record the detached worktree.")
        git_dir = Path(raw[len("gitdir: "):]).resolve()
        require(git_dir.parent == self.repo.common / "worktrees", "worktree_identity",
                "The detached worktree is outside the selected Git repository.")
        return detached, git_dir

    @contextmanager
    def index_lock(self, directory):
        # The normal Git index lock remains a real exclusion boundary. A hard-link
        # marker identifies our lock after a crash without stealing another lock.
        marker = directory / "index-lease"
        lock = self.repo.index.with_name(self.repo.index.name + ".lock")
        if not marker.exists():
            atomic_bytes(marker, b"project-commit index lease\n")
        try:
            os.link(marker, lock, follow_symlinks=False)
        except FileExistsError:
            require(not lock.is_symlink() and lock.samefile(marker), "index_busy",
                    "Another writer owns the real Git index.")
        try:
            yield
        finally:
            if lock.exists() and not lock.is_symlink() and lock.samefile(marker):
                lock.unlink()
                sync_directory(lock.parent)

    def run_commit(self, directory, alternate, git_dir):
        return self.repo.run("commit", "-F", str(directory / "message"), index=alternate, git_dir=git_dir)

    def before_ref_effect(self, txn, detached_head):
        pass

    def check_ref_preimage(self, txn, head, detached_head):
        pass

    def mark_committing(self, txn):
        txn["step"] = "committing"
        self.save()

    def resume_commit(self):
        txn = self.state["git_transaction"]
        if txn is None:
            return None
        require(txn["worktree"] == self.worktree_key, "other_worktree",
                "The saved Git transaction belongs to a different worktree.")
        require("goal_intent" not in txn or txn["goal_intent"] == self.goal_intent,
                "goal_recovery_required", "Reconcile this Git transaction under its exact original goal intent.")
        directory = self.dir_for(txn)
        require(file_bytes(directory / "message").decode().strip()
                and digest(file_bytes(directory / "message")) == txn["message_sha256"],
                "checkpoint_corrupt", "The selected commit message changed.")
        detached, git_dir = self.candidate_worktree(directory, txn)
        candidate = self.repo.ref_oid(txn["branch"])
        detached_head = self.repo.line("rev-parse", "--verify", "HEAD", git_dir=git_dir)
        alternate = directory / "selected-index"
        if detached_head == txn["parent"]:
            require(txn["step"] != "committing", "commit_uncertain",
                    "No committed detached candidate is visible. Observe the interrupted Git command before retrying.")
            require(candidate == txn["parent"] and self.repo.head() == (txn["branch"], txn["parent"]),
                    "branch_changed", "The branch moved before the detached candidate was created.")
            require(digest(file_bytes(self.repo.index, optional=True)) == txn["index_before"],
                    "index_changed", "The real index changed before the detached candidate was created.")
            require(self.repo.line("write-tree", index=alternate) == txn["tree"],
                    "candidate_changed", "The temporary Git index differs from the approved tree.")
            self.mark_committing(txn)
            result = self.run_commit(directory, alternate, git_dir)
            detached_head = self.repo.line("rev-parse", "--verify", "HEAD", git_dir=git_dir)
            if result.returncode and detached_head == txn["parent"]:
                txn["step"] = "rejected"
                self.save()
                raise Hold("commit_rejected", "Git rejected the detached commit. The branch and real index remain intact.",
                           exit_code=result.returncode)
        info = self.repo.commit_info(detached_head)
        require(info["parents"] == [txn["parent"]] and info["tree"] == txn["tree"],
                "candidate_changed", "Git or a hook changed the detached commit's parent or tree. The candidate remains available.")
        require(txn["candidate"] in (None, detached_head), "candidate_changed",
                "The detached commit no longer matches the recorded candidate.")
        if txn["kind"] == "followup":
            from project_commit_proof import verify_followup
            require(verify_followup(self.repo, self.project, detached_head), "followup_receipt",
                    "The exact detached follow-up diff could not be verified. The candidate remains available.")
            message = self.repo.line("show", "--no-show-signature", "-s", "--format=%B", detached_head)
            require(f"Project-Knowledge-Source: {txn['source']}" in message.splitlines(),
                    "followup_link_changed", "A commit hook changed the follow-up source link.")
            review_lines = [line for line in message.splitlines() if line.startswith("Project-Knowledge-Review: ")]
            expected = [f"Project-Knowledge-Review: {txn['review_id']}"] if "review_id" in txn else []
            require(review_lines == expected, "followup_link_changed", "A commit hook changed the follow-up review link.")
        txn.update(candidate=detached_head, step="candidate")
        self.save()
        self.before_ref_effect(txn, detached_head)

        index_next = file_bytes(directory / "real-index-next")
        require(digest(index_next) == txn["index_after"], "checkpoint_corrupt", "The reconciled index changed.")
        with self.index_lock(directory):
            branch, head = self.repo.head()
            require(branch == txn["branch"] and head in {txn["parent"], detached_head},
                    "branch_changed", "The branch moved outside the saved Git transaction.")
            current_index = digest(file_bytes(self.repo.index, optional=True))
            allowed_index = {txn["index_before"]} if head == txn["parent"] else {
                txn["index_before"], txn["index_after"],
            }
            require(current_index in allowed_index, "index_changed",
                    "Another writer changed the real index. Its edits remain available.")
            self.check_ref_preimage(txn, head, detached_head)
            if head == txn["parent"]:
                self.repo.git("update-ref", "-m", "project-commit: publish verified candidate",
                              branch, detached_head, txn["parent"])
            require(self.repo.head() == (branch, detached_head), "branch_changed",
                    "The branch changed during the index handoff. Reconcile the recorded candidate.")
            if current_index != txn["index_after"]:
                mode = stat.S_IMODE(self.repo.index.stat().st_mode) if self.repo.index.exists() else None
                atomic_bytes(self.repo.index, index_next, mode=mode)
        return {**info, "branch": branch, "kind": txn["kind"], "linked_source": txn["source"],
                "request": txn["request"], "paths": txn["paths"],
                **({"linked_review": txn["review_id"]} if "review_id" in txn else {}),
                **({"goal_intent": txn["goal_intent"]} if "goal_intent" in txn else {})}

    def finish_commit(self, rendered):
        txn = self.state["git_transaction"]
        require(rendered["source"] == txn["candidate"], "checkpoint_corrupt", "The result changed before recording.")
        directory = self.dir_for(txn)
        self.state["published_git"].append(rendered)
        self.state["git_transaction"] = None
        if rendered["kind"] == "followup":
            source = rendered["linked_source"]
            row = self.state["reviews"][rendered.get("linked_review", source)]
            row["completion"] = {"source": source, "review_sha256": row["decision_sha256"],
                                 "followup": rendered["source"]}
        self.save()
        self.cleanup_commit(directory, rendered)

    def cleanup_commit(self, directory, rendered):
        # Cleanup follows the durable result. Failure can only retain a disposable
        # detached worktree, never reapply a commit or alter the real index.
        result = self.repo.run("worktree", "remove", "--force", str(directory / "detached"))
        if result.returncode == 0:
            shutil.rmtree(directory)
        else:
            rendered["cleanup_pending"] = str(directory / "detached")


# A v2 root is small enough to compare in one short shared critical section.
# Files reachable from it are immutable. A staged object has no visibility
# until the root that references it is installed.
ROOT_LIMIT = 65_536
OBJECT_LIMIT = 32_000_000
LEAF_LIMIT = 128
INDEX_NAMES = ("worktrees", "bindings", "operations", "requests", "claims",
               "claim_membership", "research", "reviews", "deliveries",
               "evidence", "results", "legacy_rows")
ROOT_FIELDS = {"schema_version", "project", "revision", "epoch", "previous",
               "mode", "family", "baseline", "adoption", "legacy", "indexes"}
V2_MODES = {"research_only", "active", "suspended"}
V1_MAPS = ("worktrees", "reviews", "articles", "article_policy_intents", "article_sessions")
V1_REQUIRED = {"schema_version", "project", "baseline", "reviews", "worktrees",
               "published_git", "git_transaction"}
V1_FIELDS = V1_REQUIRED | set(V1_MAPS) | {"article_review_order"}
MARKER = "sys4ai-worktree-registration-v2.json"


def present(path):
    return path.exists() or path.is_symlink()


def key_for(kind, *parts):
    return digest(encode([2, kind, *parts]))


def typed(kind, **fields):
    return {"schema_version": 2, "kind": kind, **fields}


def exact(value, fields, code="checkpoint_corrupt"):
    require(isinstance(value, dict) and set(value) == set(fields), code,
            "The selected Git checkpoint record has unsupported fields.")
    return value


def is_hash(value):
    return isinstance(value, str) and SHA256.fullmatch(value) is not None


def reference(raw):
    return {"sha256": digest(raw), "bytes": len(raw)}


def checked_reference(value, maximum=OBJECT_LIMIT):
    exact(value, {"sha256", "bytes"})
    require(is_hash(value["sha256"]) and type(value["bytes"]) is int
            and 0 < value["bytes"] <= maximum, "checkpoint_corrupt",
            "The selected Git checkpoint reference is invalid.")
    return value


def record(value, kind, fields):
    exact(value, {"schema_version", "kind", *fields})
    require(type(value["schema_version"]) is int and value["schema_version"] == 2
            and value["kind"] == kind, "checkpoint_corrupt",
            "The selected Git checkpoint record has an unsupported type.")
    return value


def owner_directory(path, *, create=False):
    if create:
        path.mkdir(mode=0o700, exist_ok=True)
    require(path.is_dir() and path.resolve(strict=True) == path, "unsafe_checkpoint",
            "The selected checkpoint directory is missing or redirected.", path=str(path))
    return path


def node(path):
    value = path.lstat()
    require(not stat.S_ISLNK(value.st_mode), "worktree_identity",
            "Git metadata or a registered path was redirected.", path=str(path))
    fs = os.statvfs(path)
    fsid = getattr(fs, "f_fsid", None)
    require(fsid is not None, "physical_identity_unavailable",
            "This host does not expose the selected filesystem identity.")
    birth = (str(round(value.st_birthtime * 1_000_000_000))
             if hasattr(value, "st_birthtime") else None)
    return {"filesystem_id": str(fsid), "device": str(value.st_dev),
            "inode": str(value.st_ino), "birth_ns": birth}


def create_once(path, raw):
    """Install exact immutable bytes without changing a contemporaneous file."""
    if not present(path):
        with tempfile.NamedTemporaryFile(dir=path.parent, prefix=".retain-", delete=False) as stream:
            temporary = Path(stream.name)
            try:
                stream.write(raw)
                stream.flush()
                os.fsync(stream.fileno())
                try:
                    os.link(temporary, path, follow_symlinks=False)
                    sync_directory(path.parent)
                except FileExistsError:
                    pass
            finally:
                temporary.unlink()
    observed = file_bytes(path, limit=OBJECT_LIMIT)
    require(observed == raw, "checkpoint_immutable",
            "An existing private record differs from the exact selected bytes.", path=str(path))


@dataclass(frozen=True)
class CheckpointView:
    raw: bytes | None
    manifest: dict | None

    @property
    def version(self):
        return self.manifest["schema_version"] if self.manifest is not None else 0


class CheckpointIndex:
    """Immutable hexadecimal index with bounded leaves and path-copy writes."""

    def __init__(self, store):
        self.store = store

    def read(self, ref, depth):
        value = self.store.get(ref)
        if value.get("kind") == "index_leaf":
            record(value, "index_leaf", {"entries"})
            items = value["entries"]
            require(isinstance(items, dict) and 0 < len(items) <= LEAF_LIMIT
                    and all(is_hash(key) for key in items), "checkpoint_corrupt",
                    "The selected checkpoint index leaf is invalid.")
        else:
            record(value, "index_branch", {"children"})
            items = value["children"]
            require(depth < 64 and isinstance(items, dict) and 0 < len(items) <= 16
                    and all(key in "0123456789abcdef" and len(key) == 1 for key in items),
                    "checkpoint_corrupt", "The selected checkpoint index branch is invalid.")
        for ref in items.values():
            checked_reference(ref)
        return value

    def lookup(self, ref, key, depth=0):
        if ref is None:
            return None
        value = self.read(ref, depth)
        if value["kind"] == "index_leaf":
            require(all(item.startswith(key[:depth]) for item in value["entries"]),
                    "checkpoint_corrupt", "An index entry does not belong in its referenced bucket.")
            return value["entries"].get(key)
        return self.lookup(value["children"].get(key[depth]), key, depth + 1)

    def walk(self, ref, prefix=""):
        if ref is None:
            return
        value = self.read(ref, len(prefix))
        if value["kind"] == "index_leaf":
            for key, item in value["entries"].items():
                require(key.startswith(prefix), "checkpoint_corrupt",
                        "An index entry does not belong in its referenced bucket.")
                yield key, item
        else:
            for digit, child in value["children"].items():
                yield from self.walk(child, prefix + digit)

    def leaf(self, entries, depth):
        if not entries:
            return None
        if len(entries) <= LEAF_LIMIT:
            return self.store.put(typed("index_leaf", entries=entries))
        require(depth < 64, "checkpoint_corrupt", "The selected index contains conflicting keys.")
        buckets = {}
        for key, ref in entries.items():
            buckets.setdefault(key[depth], {})[key] = ref
        children = {digit: self.leaf(bucket, depth + 1) for digit, bucket in buckets.items()}
        return self.store.put(typed("index_branch", children=children))

    def replace(self, ref, changes, depth=0):
        if not changes:
            return ref
        value = self.read(ref, depth) if ref is not None else typed("index_leaf", entries={})
        if value["kind"] == "index_leaf":
            entries = value["entries"]
            for key, next_ref in changes.items():
                if next_ref is None:
                    entries.pop(key, None)
                else:
                    entries[key] = next_ref
            return self.leaf(entries, depth)
        grouped = {}
        children = value["children"]
        for key, next_ref in changes.items():
            grouped.setdefault(key[depth], {})[key] = next_ref
        for digit, edits in grouped.items():
            child = self.replace(children.get(digit), edits, depth + 1)
            if child is None:
                children.pop(digit, None)
            else:
                children[digit] = child
        return self.store.put(typed("index_branch", children=children)) if children else None


class CheckpointStore:
    """One physical Git common-directory owner for versioned scoped records."""

    def __init__(self, checkpoint):
        self.checkpoint = checkpoint
        self.repo = checkpoint.repo
        self.directory = checkpoint.directory
        self.anchor = checkpoint.path
        self.lock_path = self.directory / "lock"
        self.metrics = []

    def objects(self, *, create=False):
        return owner_directory(self.directory / "objects", create=create)

    def put(self, value):
        return self.put_bytes(encode(value))

    def put_bytes(self, raw):
        ref = checked_reference(reference(raw))
        create_once(self.objects(create=True) / (ref["sha256"] + ".json"), raw)
        return ref

    def get_bytes(self, ref):
        checked_reference(ref)
        raw = file_bytes(self.objects() / (ref["sha256"] + ".json"), limit=ref["bytes"])
        require(reference(raw) == ref, "checkpoint_corrupt",
                "A referenced private record failed its exact readback.")
        return raw

    def get(self, ref):
        value = decode_json(self.get_bytes(ref))
        require(isinstance(value, dict) and type(value.get("schema_version")) is int
                and value["schema_version"] == 2, "checkpoint_corrupt",
                "A referenced private record has an unsupported version.")
        return value

    def read(self, *, enrolling=False):
        if not present(self.directory):
            return CheckpointView(None, None)
        owner_directory(self.directory)
        for _ in range(8):
            try:
                raw = file_bytes(self.anchor, limit=OBJECT_LIMIT, optional=True)
                break
            except Hold as exc:
                if exc.result["code"] != "file_changed":
                    raise
        else:
            raise Hold("operation_busy", "The current Git manifest changed during the bounded read.")
        if raw is None:
            require(enrolling or not present(self.directory / "successor-enrollment"),
                    "checkpoint_identity", "The selected successor anchor is missing. Reopen the exact original adoption.")
            return CheckpointView(None, None)
        value = decode_json(raw)
        require(isinstance(value, dict) and type(value.get("schema_version")) is int
                and value["schema_version"] in (1, 2) and value.get("project") == self.checkpoint.project,
                "checkpoint_identity", "The Git checkpoint belongs to another project or version.")
        if value["schema_version"] == 2:
            self.validate_root(value, raw)
        return CheckpointView(raw, value)

    def validate_root(self, value, raw):
        exact(value, ROOT_FIELDS)
        require(len(raw) <= ROOT_LIMIT and encode(value) == raw
                and type(value["revision"]) is int and value["revision"] >= 1
                and type(value["epoch"]) is int and 1 <= value["epoch"] <= value["revision"]
                and value["mode"] in V2_MODES, "checkpoint_corrupt",
                "The selected successor manifest is not a supported bounded root.")
        exact(value["indexes"], INDEX_NAMES)
        for ref in (value["previous"], *value["indexes"].values()):
            if ref is not None:
                checked_reference(ref)
        for ref in (value["family"], value["adoption"]):
            checked_reference(ref)
        if value["legacy"] is not None:
            checked_reference(value["legacy"])
        require((value["revision"] == 1) == (value["previous"] is None), "checkpoint_corrupt",
                "The selected successor manifest lost its previous version.")
        if value["baseline"] is not None:
            self.repo.oid(value["baseline"])

    def family(self, view):
        result = record(self.get(view.manifest["family"]), "family",
                        {"project", "family_id", "common_path", "common_node",
                         "lock_node", "object_format", "enrollment"})
        require(result["project"] == self.checkpoint.project
                and result["common_path"] == str(self.repo.common)
                and result["common_node"] == node(self.repo.common)
                and result["lock_node"] == node(self.lock_path)
                and result["object_format"] == self.repo.oid_size, "worktree_identity",
                "The current checkout does not join the selected physical Git family and lock.")
        marker = load_json(self.directory / "successor-enrollment")
        require(marker == typed("enrollment_marker", family_id=result["family_id"],
                               enrollment=result["enrollment"]), "checkpoint_identity",
                "The exact family enrollment marker does not match this manifest.")
        return result

    def index(self, name):
        require(name in INDEX_NAMES, "checkpoint_corrupt", "Unknown checkpoint index.")
        return CheckpointIndex(self)

    def lookup(self, view, name, key):
        return self.index(name).lookup(view.manifest["indexes"][name], key)

    def rows(self, view, name):
        for key, ref in self.index(name).walk(view.manifest["indexes"][name]):
            yield key, self.get(ref)

    @contextmanager
    def descriptor(self, path, *, create=True):
        flags = os.O_RDWR | os.O_NOFOLLOW | (os.O_CREAT if create else 0)
        with os.fdopen(os.open(path, flags, 0o600), "rb+") as lock:
            require(stat.S_ISREG(os.fstat(lock.fileno()).st_mode), "unsafe_checkpoint",
                    "The selected checkpoint lock is not a regular file.")
            try:
                fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
            except BlockingIOError as exc:
                raise Hold("operation_busy", "A current owner holds the selected Git checkpoint lock.") from exc
            # A supervisor may inherit this open lock description.
            yield lock

    def publish(self, previous, proposed, lock_node, *, admission=None):
        raw = encode(proposed)
        self.validate_root(proposed, raw)
        with tempfile.NamedTemporaryFile(dir=self.directory, prefix=".manifest-", delete=False) as staged:
            candidate = Path(staged.name)
            try:
                staged.write(raw)
                staged.flush()
                os.fsync(staged.fileno())
                for _ in range(20):
                    try:
                        with self.descriptor(self.lock_path, create=False) as lock:
                            started = monotonic_ns()
                            try:
                                lock_stat = os.fstat(lock.fileno())
                                require(node(self.lock_path) == lock_node
                                        and (str(lock_stat.st_dev), str(lock_stat.st_ino))
                                        == (lock_node["device"], lock_node["inode"]), "worktree_identity",
                                        "The stable Git checkpoint lock changed.")
                                limit = ROOT_LIMIT if previous.version == 2 else OBJECT_LIMIT
                                if file_bytes(self.anchor, optional=True, limit=limit) != previous.raw:
                                    return None
                                if admission is not None:
                                    admission()
                                os.replace(candidate, self.anchor)
                                sync_directory(self.directory)
                                return CheckpointView(raw, proposed)
                            finally:
                                self.metrics.append(monotonic_ns() - started)
                    except Hold as exc:
                        if exc.result["code"] != "operation_busy":
                            raise
                        sleep(0.005)
                raise Hold("operation_busy", "The short Git checkpoint publication remains busy.")
            finally:
                candidate.unlink(missing_ok=True)

    def compare_and_swap(self, view, updates, *, dependencies=(), baseline=None, mode=None):
        """Compare only the affected rows before rebasing a disjoint change."""
        expected = {(name, key): self.lookup(view, name, key)
                    for name, key in set(updates) | set(dependencies)}
        initial = view.manifest
        for _ in range(12):
            current = self.read()
            require(current.version == 2 and all(current.manifest[name] == initial[name]
                    for name in ("family", "epoch", "mode")), "checkpoint_stale",
                    "Checkpoint family, authority generation or operating mode changed.")
            require(current.manifest["baseline"] in (initial["baseline"], baseline)
                    and all(self.lookup(current, name, key) == ref
                            for (name, key), ref in expected.items()), "checkpoint_stale",
                    "A scoped checkpoint record changed since the selected observation.")
            indexes = dict(current.manifest["indexes"])
            for name in {index for index, _ in updates}:
                edits = {key: ref for (index, key), ref in updates.items() if index == name}
                indexes[name] = self.index(name).replace(indexes[name], edits)
            proposed = {**current.manifest, "revision": current.manifest["revision"] + 1,
                        "previous": self.put_bytes(current.raw), "indexes": indexes}
            if baseline is not None:
                proposed["baseline"] = baseline
            if mode is not None:
                proposed.update(mode=mode, epoch=current.manifest["epoch"] + 1)
            outcome = self.publish(current, proposed, self.family(current)["lock_node"])
            if outcome is not None:
                return outcome
        raise Hold("checkpoint_stale", "Too many competing checkpoint transitions. Reopen the exact scoped operation.")


def git_registration(repo):
    """Observe the selected Git-admin pair and real index slot."""
    branch, _ = repo.head()
    require(repo.index.parent == repo.git_dir and repo.index.name == "index"
            and not repo.index.is_symlink(), "worktree_identity",
            "The selected checkout's effective index is outside its registered Git admin directory.")
    if repo.git_dir == repo.common:
        require(repo.root / ".git" == repo.common, "worktree_identity",
                "Select the original non-redirected primary Git checkout.")
        admin = "."
    else:
        require(repo.git_dir.parent == repo.common / "worktrees", "worktree_identity",
                "The linked checkout is outside the selected Git common directory.")
        admin = repo.git_dir.relative_to(repo.common).as_posix()
        reciprocal = os.fsdecode(file_bytes(repo.git_dir / "gitdir", limit=8192)).strip()
        registration = os.fsdecode(file_bytes(repo.root / ".git", limit=8192)).strip()
        require((repo.git_dir / reciprocal).resolve() == repo.root / ".git"
                and registration.startswith("gitdir: ")
                and (repo.root / registration[8:]).resolve() == repo.git_dir,
                "worktree_identity", "The checkout and Git admin links do not match.")
    fields = repo.git("worktree", "list", "--porcelain", "-z").split(b"\0\0")
    branch_lines = [field.split(b"\0") for field in fields if os.fsencode("branch " + branch) in field.split(b"\0")]
    require(len(branch_lines) == 1 and branch_lines[0][0] == os.fsencode("worktree " + str(repo.root)),
            "worktree_alias", "The selected branch belongs to multiple or redirected Git worktrees.")
    return {"checkout_path": str(repo.root), "checkout_node": node(repo.root), "admin_path": admin,
            "admin_node": node(repo.git_dir), "branch": branch, "index_slot": repo.index.name,
            "index_parent_node": node(repo.index.parent)}


HOOK_NAMES = ("pre-commit", "prepare-commit-msg", "commit-msg", "post-commit", "post-index-change",
              "reference-transaction", "pre-push", "pre-receive", "update", "post-receive",
              "post-update", "proc-receive", "push-to-checkout")


def hooks_profile(repo):
    """Return the exact ordinary executable hooks selected by current Git."""
    rows = {}
    for name in HOOK_NAMES:
        locator = Path(repo.line("rev-parse", "--path-format=absolute", "--git-path", "hooks/" + name))
        if not present(locator):
            continue
        require(locator.resolve(strict=True) == locator and locator.is_file(), "checkpoint_hook_profile",
                "The selected Git hook is redirected or is not an ordinary file.", hook=name)
        mode = stat.S_IMODE(locator.lstat().st_mode)
        if mode & 0o111:
            rows[name] = {"path": str(locator), "sha256": digest(file_bytes(locator, limit=OBJECT_LIMIT)),
                          "mode": mode}
    return rows


def index_preimage(repo):
    raw = file_bytes(repo.index, optional=True, limit=OBJECT_LIMIT)
    mode = stat.S_IMODE(repo.index.lstat().st_mode) if raw is not None else None
    shared = repo.line("rev-parse", "--shared-index-path")
    support = None
    if shared:
        path = repo.root / shared
        require(path.resolve(strict=True) == path and path.parent in (repo.git_dir, repo.common),
                "worktree_identity", "The selected index support is outside this Git family.")
        support = {"path": str(path), "sha256": digest(file_bytes(path, limit=OBJECT_LIMIT))}
    return {"present": raw is not None, "sha256": digest(raw), "mode": mode, "support": support}


def trust_worktree_modes(repo):
    result = repo.run("config", "--type=bool", "--get", "core.filemode")
    require(result.returncode == 1 or result.returncode == 0 and result.stdout.strip() in {b"true", b"false"},
            "selection_mode_stale", "The selected Git filemode setting could not be observed.")
    return result.returncode == 1 or result.stdout.strip() == b"true"


def working_preimage(repo, selected, filemode):
    path = safe_file(repo.root, selected["path"], symlink=True)
    before = path.lstat() if present(path) else None
    raw = file_bytes(path, optional=True, symbolic=True, limit=OBJECT_LIMIT)
    after = path.lstat() if present(path) else None

    def identity(value):
        return None if value is None else (value.st_dev, value.st_ino, value.st_ctime_ns, value.st_mode)

    require(identity(before) == identity(after) and digest(raw) == selected["sha256"],
            "selection_stale", "The approved working file changed.", path=selected["path"])
    mode = after.st_mode if after is not None else None
    return {"path": selected["path"], "sha256": selected["sha256"],
            "type": stat.S_IFMT(mode) if mode is not None else None,
            "executable": bool(mode & stat.S_IXUSR) if mode is not None and stat.S_ISREG(mode) and filemode else None}


def records_for_legacy(value):
    """Preserve each original row locator and its exact archived representation."""
    for name, data in value.items():
        if isinstance(data, dict):
            yield from (([name, key], row) for key, row in data.items())
        elif isinstance(data, list):
            yield from (([name, index], row) for index, row in enumerate(data))
        else:
            yield [name], data


def legacy_reconciled(value, registrations, repo):
    require(isinstance(value, dict) and V1_REQUIRED <= set(value) <= V1_FIELDS
            and all(isinstance(value.get(name, {}), dict) for name in V1_MAPS)
            and isinstance(value["published_git"], list)
            and isinstance(value.get("article_review_order", []), list),
            "checkpoint_legacy_shape", "An unfamiliar legacy checkpoint requires its current owner.")
    require(value["git_transaction"] is None, "checkpoint_legacy_transaction",
            "Reopen the exact original legacy Git operation and its processes before migration.")
    for key, binding in value["worktrees"].items():
        require(isinstance(binding, dict) and key in registrations
                and binding.get("branch") == registrations[key]["branch"], "checkpoint_legacy_worktree",
                "A legacy binding has no exact current registered checkout and branch.")
        delivery = binding.get("last_push")
        require(delivery is None or isinstance(delivery, dict) and delivery.get("status") in {"delivered", "rejected"},
                "checkpoint_legacy_delivery", "Reconcile the exact legacy destination before migration.")
        if delivery and delivery["status"] == "rejected":
            require(delivery.get("exit_code") is not None, "checkpoint_legacy_delivery",
                    "The recorded legacy delivery has an uncertain sender result.")
    for source, row in value["reviews"].items():
        require(isinstance(row, dict) and isinstance(row.get("packet"), dict) and row.get("completion")
                and isinstance(row.get("decision"), dict)
                and row.get("packet_sha256") == digest(encode(row["packet"]))
                and row.get("decision_sha256") == digest(encode(row["decision"]))
                and all(isinstance(action, dict) and action.get("status") == "complete"
                        for action in row.get("actions", {}).values()), "checkpoint_legacy_review",
                "Reconcile the exact legacy reviewer, owner actions and completion before migration.", source=source)
    require(not value.get("article_policy_intents") and all(
                isinstance(row, dict) and isinstance(row.get("outcome"), dict)
                and isinstance(row.get("step"), str) and row.get("source") in value["reviews"]
                and isinstance(row.get("observed_at"), str)
                for row in value.get("article_sessions", {}).values()), "checkpoint_legacy_owner",
            "The original policy or Curator session still has an unreconciled owner effect.")
    for row in value.get("articles", {}).values():
        require(isinstance(row, dict) and row.get("source") and row.get("worktree") in registrations
                and row.get("branch") == registrations[row["worktree"]]["branch"], "checkpoint_legacy_article",
                "The original article needs its exact selected source and current owner before migration.")
        repo.oid(row["source"])
    for row in value["published_git"]:
        require(isinstance(row, dict) and row.get("branch") in {item["branch"] for item in registrations.values()}
                and repo.commit_info(row["source"]) == {field: row[field] for field in ("source", "tree", "parents")},
                "checkpoint_legacy_result", "A prior Git receipt cannot be reopened with its original Git identity.")


def store_json_row(store, kind, key, value, *, scope, operation=None, previous=None):
    return store.put(typed(kind, key=key, scope=scope, operation_id=operation, previous=previous, record=value))


def review_identity(row):
    packet = row["packet"]
    return key_for("review_input", {key: value for key, value in packet.items()
                                    if key not in ("worktree", "branch")})


def binding_record(store, registration, data, authority, revision, delivery=None):
    destination = data["destination"]
    if destination is not None:
        destination = {**destination, "transport_sha256": data.get("transport_sha256")}
    return store.put(typed("binding", worktree_id=registration["worktree_id"], worktree_epoch=registration["epoch"],
                           revision=revision, branch=data["branch"], mode=data["mode"], replay=data["replay"],
                           destination=destination, authority=authority, intake=data.get("research_intake", []),
                           latest_delivery=delivery))


def adoption_result(store, view, selection_ref):
    adoption = record(store.get(view.manifest["adoption"]), "adoption",
                      {"migration_id", "selection", "family", "legacy_archive", "installed_closure",
                       "reader_closure", "reconciliation", "retained_records", "eligible_routes"})
    require(adoption["selection"] == selection_ref and is_hash(adoption["migration_id"]),
            "checkpoint_already_selected", "The selected Git family has another authoritative adoption.")
    receipts = owner_directory(store.directory / "adoptions", create=True)
    path = receipts / (adoption["migration_id"] + ".json")
    retained = file_bytes(path, optional=True, limit=ROOT_LIMIT)
    if retained is not None:
        outcome = decode_json(retained)
        first_raw = store.get_bytes(outcome["manifest"])
        original = CheckpointView(first_raw, decode_json(first_raw))
    else:
        original = view
        # This fallback covers interruption before the derived receipt is written.
        for _ in range(1024):
            if original.manifest["previous"] is None:
                break
            first_raw = store.get_bytes(original.manifest["previous"])
            earlier = CheckpointView(first_raw, decode_json(first_raw))
            require(earlier.manifest["revision"] + 1 == original.manifest["revision"]
                    and earlier.manifest["adoption"] == original.manifest["adoption"],
                    "checkpoint_corrupt", "The exact adoption manifest ancestry is inconsistent.")
            original = earlier
    store.validate_root(original.manifest, original.raw)
    require(original.manifest["revision"] == 1 and original.manifest["adoption"] == view.manifest["adoption"]
            and original.manifest["family"] == adoption["family"] and original.manifest["legacy"] == adoption["legacy_archive"],
            "checkpoint_corrupt", "The derived receipt does not reopen the originally selected manifest.")
    outcome = {"status": "adopted", "migration_id": adoption["migration_id"], "family": adoption["family"],
               "adoption": original.manifest["adoption"], "manifest": store.put_bytes(original.raw),
               "legacy": original.manifest["legacy"], "mode": original.manifest["mode"]}
    create_once(path, encode(outcome))
    return outcome


def select_checkpoint(checkpoint, chosen, selection_raw, verify_authority):
    """Adopt through the old pathname after one exact, current owner selection."""
    exact(chosen, {"schema_version", "kind", "project", "project_root", "family_id",
                   "legacy_sha256", "baseline", "worktrees", "authority", "installed_closure",
                   "reader_closure", "reconciliation", "eligible_routes"}
          | ({"receivers"} if "receivers" in chosen else set()))
    require(type(chosen["schema_version"]) is int and chosen["schema_version"] == 2
            and chosen["kind"] == "checkpoint_selection" and chosen["project"] == checkpoint.project
            and chosen["project_root"] == str(checkpoint.repo.root)
            and isinstance(chosen["family_id"], str) and re.fullmatch(r"[0-9a-f]{32}", chosen["family_id"])
            and isinstance(chosen["worktrees"], list) and 0 < len(chosen["worktrees"]) <= 64,
            "checkpoint_selection", "Use the exact approved physical Git checkpoint selection.")
    store = CheckpointStore(checkpoint)
    view = store.read(enrolling=True)
    selection_ref = reference(selection_raw)
    require(verify_authority() is None, "checkpoint_authority", "The selected checkpoint owner grant could not be reopened.")
    if view.version == 2:
        store.family(view)
        return adoption_result(store, view, selection_ref)
    require(digest(view.raw) == chosen["legacy_sha256"], "checkpoint_legacy_changed",
            "The exact original checkpoint bytes changed before adoption.")
    repo = checkpoint.repo
    baseline = repo.oid(chosen["baseline"])
    require(view.version == 0 or view.manifest.get("baseline") in (None, baseline),
            "baseline_changed", "The selected adoption may not replace the existing rollout baseline.")

    # Complete physical observation and legacy reconciliation precede any staging.
    registrations = {}
    worktree_ids = set()
    for item in chosen["worktrees"]:
        exact(item, {"worktree_id", "registration", "hook_profile"}, "checkpoint_selection")
        identity = item["worktree_id"]
        require(isinstance(identity, str) and re.fullmatch(r"[0-9a-f]{32}", identity)
                and identity not in worktree_ids, "checkpoint_selection", "Select distinct exact worktree IDs.")
        worktree_ids.add(identity)
        selected_repo = Repository(item["registration"]["checkout_path"])
        observed = git_registration(selected_repo)
        require(selected_repo.common == repo.common and observed == item["registration"]
                and selected_repo.ancestor(baseline, selected_repo.head()[1]),
                "worktree_identity", "The approved checkout does not match this Git family and baseline.")
        profile = exact(item["hook_profile"], {"containment", "hooks"}, "checkpoint_hook_profile")
        require(profile["containment"] == "process_group"
                and profile["hooks"] == hooks_profile(selected_repo), "checkpoint_hook_profile",
                "The actual Git hooks differ from the exact selected supervisor profile.")
        require(not ({"reference-transaction", "post-index-change"} & profile["hooks"].keys()),
                "checkpoint_hook_profile",
                "This successor profile needs positive observation for hooks that run during index or ref handoff.")
        key = str(selected_repo.git_dir)
        require(key not in registrations, "worktree_alias", "Two registrations select one Git admin directory.")
        registrations[key] = observed
    require(str(repo.git_dir) in registrations, "worktree_identity",
            "The adopting checkout must be included in this physical selection.")
    for field in ("checkout_node", "admin_node", "branch", "index_parent_node"):
        require(len({encode(item[field]) for item in registrations.values()}) == len(registrations),
                "worktree_alias", "Registered checkout, branch and index scopes must be distinct.")
    if view.version == 1:
        legacy_reconciled(view.manifest, registrations, repo)

    owner_directory(store.directory, create=True)
    with store.descriptor(store.lock_path) as file:
        require(file.fileno() >= 0, "unsafe_checkpoint", "The selected common lock is unavailable.")
        lock_node = node(store.lock_path)
    family_id = chosen["family_id"]
    store.put_bytes(selection_raw)
    family = store.put(typed("family", project=checkpoint.project, family_id=family_id,
                             common_path=str(repo.common), common_node=node(repo.common),
                             lock_node=lock_node, object_format=repo.oid_size, enrollment=selection_ref))
    legacy = None
    if view.version == 1:
        legacy = reference(view.raw)
        parent = owner_directory(store.directory / "legacy", create=True)
        archive = owner_directory(parent / "v1", create=True)
        create_once(archive / (legacy["sha256"] + ".json"), view.raw)
    create_once(store.directory / "successor-enrollment",
                encode(typed("enrollment_marker", family_id=family_id, enrollment=selection_ref)))
    indexes = {name: {} for name in INDEX_NAMES}
    by_admin = {}
    owner_directory(store.directory / "lanes", create=True)
    owner_directory(store.directory / "operations", create=True)
    for item in chosen["worktrees"]:
        physical = item["registration"]
        admin = repo.common / physical["admin_path"]
        identity = item["worktree_id"]
        marker = admin / MARKER
        marker_raw = encode(typed("worktree_marker", family_id=family_id, worktree_id=identity,
                                  enrollment_sha256=selection_ref["sha256"]))
        create_once(marker, marker_raw)
        approved = store.put(typed("worktree_enrollment", selection=selection_ref, hook_profile=item["hook_profile"]))
        registration = typed("worktree", family_id=family_id, worktree_id=identity, epoch=1, state="active",
                             **physical, marker=reference(marker_raw), marker_node=node(marker),
                             enrollment=approved, previous=None)
        indexes["worktrees"][key_for("worktree", identity)] = store.put(registration)
        by_admin[str(admin)] = registration

    if legacy is not None:
        for field_path, row in records_for_legacy(view.manifest):
            legacy_row = typed("legacy_row", raw_archive=legacy, field_path=field_path,
                               row_sha256=digest(encode(row)), historical_binding=None,
                               disposition="retained", current_evidence=None)
            indexes["legacy_rows"][key_for("legacy_row", legacy["sha256"], field_path)] = store.put(legacy_row)
        for admin, data in view.manifest["worktrees"].items():
            registration = by_admin[admin]
            lane = registration["worktree_id"]
            last_push = data.get("last_push")
            delivery = None
            if last_push is not None:
                delivery_id = key_for("legacy_delivery", lane, data["destination"])
                delivery = store_json_row(store, "delivery", delivery_id, last_push, scope=lane)
                indexes["deliveries"][delivery_id] = delivery
            indexes["bindings"][key_for("binding", lane, 1)] = binding_record(
                store, registration, data, selection_ref, 1, delivery)
        for source, row in view.manifest["reviews"].items():
            review_key = key_for("review", review_identity(row))
            lane = by_admin[row["packet"]["worktree"]]["worktree_id"]
            indexes["reviews"][review_key] = store_json_row(store, "review", source, row, scope=lane)
        for key, row in view.manifest.get("articles", {}).items():
            lane = by_admin[row["worktree"]]["worktree_id"]
            indexes["research"][key_for("research", lane, 1, row["branch"], key)] = store_json_row(
                store, "research", key, row, scope=lane)
        for offset, row in enumerate(view.manifest["published_git"]):
            lane, = (item["worktree_id"] for item in by_admin.values() if item["branch"] == row["branch"])
            key = key_for("legacy_result", legacy["sha256"], offset)
            indexes["results"][key] = store_json_row(store, "git_result", key, row, scope=lane)
        for admin, registration in by_admin.items():
            lane = registration["worktree_id"]
            review_order = [source for source in view.manifest.get("article_review_order", [])
                            if view.manifest["reviews"][source]["packet"]["worktree"] == admin]
            sessions = {key: row for key, row in view.manifest.get("article_sessions", {}).items()
                        if view.manifest["reviews"][row["source"]]["packet"]["worktree"] == admin}
            if review_order or sessions:
                key = key_for("worktree_owner_rows", lane)
                indexes["research"][key] = store_json_row(store, "worktree_owner_rows", key,
                    {"article_review_order": review_order, "article_policy_intents": {}, "article_sessions": sessions},
                    scope=lane)

    migration_id = key_for("adoption", family_id, chosen["legacy_sha256"], selection_ref["sha256"])
    adoption = store.put(typed("adoption", migration_id=migration_id, selection=selection_ref, family=family,
                              legacy_archive=legacy, installed_closure=chosen["installed_closure"],
                              reader_closure=chosen["reader_closure"], reconciliation=chosen["reconciliation"],
                              retained_records=len(indexes["legacy_rows"]), eligible_routes=chosen["eligible_routes"]))
    proposed = {"schema_version": 2, "project": checkpoint.project, "revision": 1, "epoch": 1, "previous": None,
                "mode": "research_only", "family": family, "baseline": baseline, "adoption": adoption,
                "legacy": legacy, "indexes": {name: store.index(name).leaf(rows, 0) for name, rows in indexes.items()}}
    verify_authority()
    outcome = store.publish(view, proposed, lock_node)
    if outcome is None:
        current = store.read(enrolling=True)
        require(current.version == 2, "checkpoint_legacy_changed",
                "The legacy owner changed before the manifest could be selected.")
        store.family(current)
        return adoption_result(store, current, selection_ref)
    store.family(outcome)
    return adoption_result(store, outcome, selection_ref)


def checkpoint_transition(cp, chosen, selection_raw, verify_authority):
    """Apply an exact compatible restriction or physical relocation."""
    common = {"schema_version", "kind", "project", "project_root", "manifest_sha256", "authority"}
    kind = chosen.get("kind")
    extra = {"mode"} if kind == "checkpoint_mode" else {"worktree_id", "registration", "hook_profile"}
    exact(chosen, common | extra, "checkpoint_selection")
    require(type(chosen["schema_version"]) is int and chosen["schema_version"] == 2
            and chosen["project"] == cp.project and chosen["project_root"] == str(cp.repo.root)
            and is_hash(chosen["manifest_sha256"]) and kind in {"checkpoint_mode", "worktree_relocation"},
            "checkpoint_selection", "Select an exact current Git checkpoint owner transition.")
    verify_authority()
    store = CheckpointStore(cp)
    current = store.read()
    require(current.version == 2, "checkpoint_identity", "The compatible successor checkpoint is required.")
    family = store.family(current)
    operation = key_for(kind, reference(selection_raw)["sha256"], family["family_id"])
    saved = store.lookup(current, "results", operation)
    if saved is not None:
        result = record(store.get(saved), "checkpoint_transition", {"operation_id", "selection", "observed"})
        require(result["selection"] == reference(selection_raw), "checkpoint_corrupt",
                "The original transition receipt differs from the selected bytes.")
        return result["observed"]
    require(digest(current.raw) == chosen["manifest_sha256"], "checkpoint_stale",
            "The authoritative Git checkpoint changed since the exact selection.")
    indexed = {}
    with relocation(store, current, family, chosen, indexed):
        selection = store.put_bytes(selection_raw)
        indexes = dict(current.manifest["indexes"])
        mode = current.manifest["mode"]
        if kind == "checkpoint_mode":
            permitted = {("research_only", "suspended"), ("active", "suspended"), ("suspended", "research_only")}
            require((mode, chosen["mode"]) in permitted, "checkpoint_selection",
                    "Select suspension or compatible return to research-only operation.")
            mode = chosen["mode"]
        result = {"status": "selected", "operation_id": operation, "mode": mode,
                  "revision": current.manifest["revision"] + 1, "selection": selection,
                  **({"worktree_id": chosen["worktree_id"]} if kind == "worktree_relocation" else {})}
        indexed["results", operation] = store.put(typed("checkpoint_transition", operation_id=operation,
                                                       selection=selection, observed=result))
        for name in {index for index, _ in indexed}:
            edits = {key: ref for (index, key), ref in indexed.items() if name == index}
            indexes[name] = store.index(name).replace(indexes[name], edits)
        proposed = {**current.manifest, "revision": result["revision"], "mode": mode,
                    "previous": store.put_bytes(current.raw), "indexes": indexes}
        verify_authority()
        outcome = store.publish(current, proposed, family["lock_node"])
        require(outcome is not None, "checkpoint_stale",
                "The selected Git family advanced before the exact transition.")
    return result


@contextmanager
def relocation(store, current, family, chosen, edits):
    if chosen["kind"] == "checkpoint_mode":
        yield
        return
    identity = chosen["worktree_id"]
    require(isinstance(identity, str) and re.fullmatch(r"[0-9a-f]{32}", identity),
            "worktree_identity", "Select the original registered worktree ID.")
    worktree_key = key_for("worktree", identity)
    ref = store.lookup(current, "worktrees", worktree_key)
    require(ref is not None, "worktree_unregistered", "The original worktree registration is unavailable.")
    old = record(store.get(ref), "worktree", WORKTREE_FIELDS)
    landed = Repository(chosen["registration"]["checkout_path"])
    observed = git_registration(landed)
    require(old["state"] == "active" and old["family_id"] == family["family_id"]
            and landed.common == store.repo.common and observed == chosen["registration"]
            and observed["checkout_path"] != old["checkout_path"]
            and all(old[k] == v for k, v in observed.items() if k != "checkout_path"),
            "worktree_identity", "The selected worktree move has no positive original node continuity.")
    marker = landed.git_dir / MARKER
    require(node(marker) == old["marker_node"] and reference(file_bytes(marker, limit=8192)) == old["marker"]
            and chosen["hook_profile"] == {"containment": "process_group", "hooks": hooks_profile(landed)},
            "worktree_identity", "The moved checkout's marker or qualified hooks changed.")
    lane = owner_directory(store.directory / "lanes") / (identity + ".lock")
    with store.descriptor(lane):
        claim_key = key_for("resource", family["family_id"], {"kind": "worktree", "worktree_id": identity})
        require(store.lookup(current, "claims", claim_key) is None, "checkpoint_operation_pending",
                "Reconcile the exact original worktree lane before changing its registration.")
        transition_ref = store.put(typed("worktree_relocation_observation", selection=chosen))
        new_enrollment = store.put(typed("worktree_enrollment", selection=transition_ref,
                                         hook_profile=chosen["hook_profile"]))
        next_epoch = old["epoch"] + 1
        updates = {**old, **observed, "epoch": next_epoch, "enrollment": new_enrollment, "previous": ref}
        edits["worktrees", worktree_key] = store.put(updates)
        binding = store.lookup(current, "bindings", key_for("binding", identity, old["epoch"]))
        if binding is not None:
            row = store.get(binding)
            edits["bindings", key_for("binding", identity, next_epoch)] = store.put(
                {**row, "worktree_epoch": next_epoch, "revision": row["revision"] + 1})
        yield


def claim_namespace(descriptor):
    if descriptor["kind"] == "owner_scope":
        return descriptor["kind"], descriptor["namespace"]
    if descriptor["kind"] == "destination":
        return descriptor["kind"], descriptor["receiver_identity"] + ":" + descriptor["ref"].casefold()
    if descriptor["kind"] == "branch":
        return descriptor["kind"], descriptor["ref"].casefold()
    if descriptor["kind"] == "index":
        return descriptor["kind"], descriptor["admin_path"].casefold() + ":" + descriptor["index_slot"].casefold()
    if descriptor["kind"] == "review":
        return descriptor["kind"], descriptor["input_key"]
    return descriptor["kind"], descriptor["worktree_id"]


def overlaps(left, right):
    if claim_namespace(left) != claim_namespace(right):
        return False
    kind = left["kind"]
    if kind in {"branch", "destination"}:
        return left["ref"].casefold() == right["ref"].casefold()
    if kind == "index":
        return (left["admin_path"].casefold(), left["index_slot"].casefold()) == (
            right["admin_path"].casefold(), right["index_slot"].casefold())
    if kind != "owner_scope":
        return left == right
    if "whole" in (left["coverage"], right["coverage"]):
        return True
    def contains(base, path, coverage):
        return base == path or coverage == "prefix" and path.startswith(base.rstrip("/") + "/")
    return any(contains(a.casefold(), b.casefold(), left["coverage"])
               or contains(b.casefold(), a.casefold(), right["coverage"])
               for a in left["paths"] for b in right["paths"])


WORKTREE_FIELDS = {"family_id", "worktree_id", "epoch", "state", "checkout_path", "checkout_node",
                   "admin_path", "admin_node", "marker", "marker_node", "branch", "index_slot",
                   "index_parent_node", "enrollment", "previous"}
OPERATION_FIELDS = {"id", "request_key", "revision", "previous", "family_epoch", "scope",
                    "original_authority", "grant", "intent", "preimages", "resources", "phase",
                    "held_at", "attempt_sequence", "attempt", "candidate", "effect", "result_id"}
ROW_FIELDS = {"key", "scope", "operation_id", "previous", "record"}
PHASES = {"reserved", "prepared", "committing", "candidate", "effect_pending",
          "effect_observed", "complete", "held", "superseded"}
SCOPE_FIELDS = {"worktree_id", "worktree_epoch", "binding_revision", "branch", "index_slot"}


class ScopedCheckpoint(Checkpoint):
    """Selected checkout lane and compatibility projection for installed owners."""

    def __init__(self, checkpoint, view):
        super().__init__(checkpoint.repo, checkpoint.project)
        self.store = CheckpointStore(self)
        self.view = view
        self.family = self.store.family(view)
        self.worktree_key = str(self.repo.git_dir)
        self.goal_intent = checkpoint.goal_intent
        self.lock_file = None
        self.operation = None
        self.attempt = None
        self.worktree = self.registration(view)
        self.lane_id = self.worktree["worktree_id"]
        self.lane_key = key_for("worktree", self.lane_id)
        self.binding_key = key_for("binding", self.lane_id, self.worktree["epoch"])
        self.open_projection(view)

    def registration(self, view):
        require(view.version == 2 and self.store.family(view) == self.family,
                "checkpoint_identity", "The selected physical Git family changed.")
        marker_path = self.repo.git_dir / MARKER
        marker_raw = file_bytes(marker_path, optional=True, limit=8192)
        require(marker_raw is not None, "worktree_unregistered", "Select a current registered Git worktree.")
        marker = record(decode_json(marker_raw), "worktree_marker", {"family_id", "worktree_id", "enrollment_sha256"})
        require(marker["family_id"] == self.family["family_id"] and isinstance(marker["worktree_id"], str)
                and re.fullmatch(r"[0-9a-f]{32}", marker["worktree_id"]), "worktree_identity",
                "The worktree marker does not match the selected Git family.")
        ref = self.store.lookup(view, "worktrees", key_for("worktree", marker["worktree_id"]))
        require(ref is not None, "worktree_unregistered", "The worktree marker does not join an active registration.")
        value = record(self.store.get(ref), "worktree", WORKTREE_FIELDS)
        observed = git_registration(self.repo)
        require(value["state"] == "active" and marker["worktree_id"] == value["worktree_id"]
                and value["family_id"] == self.family["family_id"]
                and all(value[key] == data for key, data in observed.items())
                and value["marker"] == reference(marker_raw) and value["marker_node"] == node(marker_path),
                "worktree_identity", "The registered checkout, branch, index or original Git metadata changed.")
        return value

    def read_state(self):
        # A selected caller can reopen readback without ever creating a lock.
        require(self.lock_file is None, "checkpoint_scope", "Use the current scoped view during an existing effect.")
        fresh = self.store.read()
        require(self.registration(fresh) == self.worktree, "worktree_identity",
                "The selected checkout's registration changed.")
        self.open_projection(fresh)

    def read_view(self, scope=None):
        current = self.store.read()
        require(scope is None or scope == self.lane_id, "checkpoint_scope",
                "The selected checkpoint view is for another worktree.")
        require(self.registration(current) == self.worktree, "worktree_identity",
                "The selected checkout's registration changed.")
        return current

    def binding_at(self, view):
        ref = self.store.lookup(view, "bindings", self.binding_key)
        if ref is None:
            return 0, None
        row = record(self.store.get(ref), "binding", {"worktree_id", "worktree_epoch", "revision",
                    "branch", "mode", "replay", "destination", "authority", "intake", "latest_delivery"})
        require(row["worktree_id"] == self.lane_id and row["worktree_epoch"] == self.worktree["epoch"]
                and row["branch"] == self.worktree["branch"] and row["mode"] in {"local", "push"}
                and type(row["revision"]) is int and row["revision"] >= 1
                and isinstance(row["intake"], list), "checkpoint_corrupt",
                "The versioned invocation binding does not match the worktree.")
        binding = {key: row[key] for key in ("branch", "mode", "replay", "destination")}
        if binding["destination"] is not None:
            destination = binding["destination"]
            binding["destination"] = {k: v for k, v in destination.items() if k != "transport_sha256"}
            if destination.get("transport_sha256") is not None:
                binding["transport_sha256"] = destination["transport_sha256"]
        if row["intake"]:
            binding["research_intake"] = row["intake"]
        if row["latest_delivery"] is not None:
            delivery = record(self.store.get(row["latest_delivery"]), "delivery", ROW_FIELDS)
            require(delivery["scope"] == self.lane_id, "checkpoint_corrupt",
                    "A delivery record does not belong to this exact worktree binding.")
            binding["last_push"] = delivery["record"]
        return row["revision"], binding

    def opener(self, view, operation_id):
        ref = self.store.lookup(view, "operations", operation_id)
        require(ref is not None, "checkpoint_operation", "Select a recorded exact Git operation.")
        value = record(self.store.get(ref), "operation", OPERATION_FIELDS)
        exact(value["scope"], SCOPE_FIELDS)
        require(value["id"] == operation_id and is_hash(value["request_key"])
                and type(value["revision"]) is int and value["revision"] >= 1
                and value["phase"] in PHASES and value["scope"]["worktree_id"] == self.lane_id
                and value["scope"]["worktree_epoch"] == self.worktree["epoch"]
                and value["scope"]["branch"] == self.worktree["branch"]
                and value["scope"]["index_slot"] == self.worktree["index_slot"],
                "checkpoint_operation", "The selected operation's exact physical worktree scope changed.")
        return ref, value

    def reopen_operation(self, view, *, operation_id=None, request_key=None):
        require((operation_id is None) != (request_key is None), "checkpoint_operation",
                "Select either the original operation or original request.")
        if request_key is not None:
            ref = self.store.lookup(view, "requests", request_key)
            require(ref is not None, "checkpoint_operation", "The exact request is unavailable.")
            lookup = record(self.store.get(ref), "request", {"operation_id", "intent"})
            operation_id = lookup["operation_id"]
        _, operation = self.opener(view, operation_id)
        if request_key is not None:
            require(operation["request_key"] == request_key and operation["intent"] == lookup["intent"],
                    "checkpoint_corrupt", "The exact request does not join its operation.")
        return operation

    def claim_key(self, descriptor):
        return key_for("resource", self.family["family_id"], descriptor)

    def member_key(self, descriptor):
        return key_for("membership", self.family["family_id"], *claim_namespace(descriptor))

    def worktree_claim(self):
        return {"kind": "worktree", "worktree_id": self.lane_id}

    def active_at(self, view):
        ref = self.store.lookup(view, "claims", self.claim_key(self.worktree_claim()))
        if ref is None:
            return None
        claim = record(self.store.get(ref), "claim", {"key", "descriptor", "operation_id",
                       "grant_generation", "scope_epoch", "state", "previous", "protected_lease"})
        require(claim["descriptor"] == self.worktree_claim() and claim["scope_epoch"] == self.worktree["epoch"],
                "checkpoint_corrupt", "The active worktree claim is inconsistent.")
        return self.opener(view, claim["operation_id"])[1]

    def get_effect(self, operation):
        if operation is None or operation["effect"] is None:
            return {}
        row = record(self.store.get(operation["effect"]), "effect", {"operation_id", "transaction", "observation"})
        require(row["operation_id"] == operation["id"], "checkpoint_corrupt",
                "The original effect does not join its current operation.")
        return row

    def open_projection(self, view):
        self.view = view
        self.binding_revision, binding = self.binding_at(view)
        active = self.active_at(view)
        state = {"schema_version": 1, "project": self.project, "baseline": view.manifest["baseline"],
                 "reviews": {}, "worktrees": {self.worktree_key: binding} if binding is not None else {},
                 "published_git": [], "articles": {}, "article_review_order": [],
                 "article_policy_intents": {}, "article_sessions": {},
                 "git_transaction": self.get_effect(active).get("transaction")}
        self.review_refs = {}
        self.review_rows = {}
        for key, record_ref in self.store.index("reviews").walk(view.manifest["indexes"]["reviews"]):
            value = record(self.store.get(record_ref), "review", ROW_FIELDS)
            source, row = value["key"], value["record"]
            if source in state["reviews"] and self.review_rows[source]["scope"] == self.lane_id:
                continue
            if value["scope"] != self.lane_id and (source in state["reviews"]
                    or row["packet"].get("review_id") or row["packet"]["context_files"] != self.context_hashes()):
                continue
            state["reviews"][source], self.review_rows[source], self.review_refs[source] = row, value, (key, record_ref)
        for _, value in self.store.rows(view, "research"):
            if value.get("scope") != self.lane_id:
                continue
            kind = value["kind"]
            if kind == "worktree_owner_rows":
                state.update(exact(record(value, kind, ROW_FIELDS)["record"],
                                   {"article_policy_intents", "article_sessions", "article_review_order"}))
            else:
                record(value, "research", ROW_FIELDS)
                state["articles"][value["key"]] = value["record"]
        for _, value in self.store.rows(view, "results"):
            if value.get("scope") == self.lane_id and value["kind"] == "git_result":
                state["published_git"].append(record(value, "git_result", ROW_FIELDS)["record"])
        self.state = state
        self.saved = deepcopy(state)

    def context_hashes(self):
        if getattr(self, "_context_hashes", None) is None:
            from project_commit_flow import context_files
            self._context_hashes = context_files(self.repo)
        return self._context_hashes

    @contextmanager
    def lane(self, scope=None):
        require(scope is None or scope == self.lane_id, "checkpoint_scope", "Select the exact current worktree lane.")
        require(self.lock_file is None, "checkpoint_scope", "Reuse the already-held scoped checkpoint lane.")
        path = owner_directory(self.directory / "lanes") / (self.lane_id + ".lock")
        with self.store.descriptor(path) as lock:
            self.lock_file = lock
            self._context_hashes = None
            try:
                current = self.read_view()
                self.open_projection(current)
                yield self
            finally:
                self.lock_file = None
                self.operation = None
                self.attempt = None

    def claim_update(self, view, operation, *, remove=False):
        updates, memberships = {}, {}
        for descriptor in operation["resources"]:
            key = self.claim_key(descriptor)
            member_key = self.member_key(descriptor)
            if member_key not in memberships:
                current = self.store.lookup(view, "claim_membership", member_key)
                value = record(self.store.get(current), "claim_membership",
                               {"resource_domain", "namespace", "revision", "claim_keys"}) if current else None
                memberships[member_key] = (value, set(value["claim_keys"]) if value else set())
            _, members = memberships[member_key]
            previous = self.store.lookup(view, "claims", key)
            if remove:
                require(previous is not None and self.store.get(previous)["operation_id"] == operation["id"],
                        "checkpoint_stale", "The recorded operation no longer owns its exact claim.")
                members.remove(key)
                updates["claims", key] = None
                continue
            for existing in members:
                old_ref = self.store.lookup(view, "claims", existing)
                old = self.store.get(old_ref) if old_ref is not None else None
                if old is None and ("claims", existing) in updates:
                    old = self.store.get(updates["claims", existing])
                require(old is not None, "checkpoint_corrupt", "A declared claim has no current exact owner row.")
                require(old["operation_id"] == operation["id"] or not overlaps(descriptor, old["descriptor"]),
                        "checkpoint_resource_busy", "A pending operation owns an overlapping Git or publication scope.",
                        resource=descriptor["kind"])
            members.add(key)
            updates["claims", key] = self.store.put(typed("claim", key=key, descriptor=descriptor,
                operation_id=operation["id"], grant_generation=1, scope_epoch=self.worktree["epoch"],
                state="active", previous=previous, protected_lease=None))
        for member_key, (previous, members) in memberships.items():
            kind, namespace = next(claim_namespace(item) for item in operation["resources"]
                                   if self.member_key(item) == member_key)
            updates["claim_membership", member_key] = self.store.put(typed("claim_membership",
                resource_domain=kind, namespace=namespace, revision=(0 if previous is None else previous["revision"]) + 1,
                claim_keys=sorted(members)))
        return updates

    def scope(self):
        return {"worktree_id": self.lane_id, "worktree_epoch": self.worktree["epoch"],
                "binding_revision": self.binding_revision, "branch": self.worktree["branch"],
                "index_slot": self.worktree["index_slot"]}

    def record_authority(self, name, request):
        adoption = self.store.get(self.view.manifest["adoption"])
        require(name in adoption["eligible_routes"], "checkpoint_route_unselected",
                "The exact selected successor owner does not cover this operation.", route=name)
        if self.view.manifest["mode"] == "suspended":
            require(self.active_at(self.view) is not None, "checkpoint_suspended",
                    "The selected checkpoint admits only exact original recovery while suspended.")
        return self.store.put(typed("authority", route=name, owner=self.project,
            immutable_selection=self.view.manifest["adoption"], policy_context=adoption["selection"],
            effect_scope=self.lane_id, goal_intent=self.goal_intent, task_binding=None,
            grant_generation=1, actor=("protected-goal" if self.goal_intent is not None else "selected-project-owner"),
            grant=reference(encode(request)), observation=None))

    def reserve(self, view, scope, intent, grant, preimages, resources):
        require(self.lock_file is not None and scope == self.scope(), "checkpoint_scope",
                "An exact current worktree lane is required to reserve a mutation.")
        active = self.active_at(view)
        self.replayed = None
        if active is not None:
            original = self.store.get(active["intent"])
            require({key: original["request"][key] for key in ("kind", "arguments", "inputs")}
                    == {key: intent[key] for key in ("kind", "arguments", "inputs")}
                    and active["original_authority"] == grant,
                    "checkpoint_operation_pending", "Reopen the exact original operation and authorization.",
                    operation_id=active["id"])
            self.operation = active
            return False
        intent_ref = self.store.put(typed("intent", operation_kind=intent["kind"],
                                        exact_request_sha256=digest(encode(intent)), legacy_request_sha256=None,
                                        request=intent, inputs=intent["inputs"], payload=intent["arguments"]))
        preimage_ref = self.store.put(typed("preimages", **preimages))
        request_key = key_for("request", self.family["family_id"], view.manifest["epoch"], self.lane_id,
                              scope["worktree_epoch"], scope["branch"], scope["index_slot"],
                              intent["kind"], intent_ref["sha256"], grant["sha256"])
        operation_id = key_for("operation", request_key, preimage_ref["sha256"], digest(encode(resources)))
        existing = self.store.lookup(view, "requests", request_key)
        if existing is not None:
            observed = self.reopen_operation(view, request_key=request_key)
            if observed["phase"] == "held" and observed["result_id"] is None:
                current_ref = self.store.lookup(view, "operations", observed["id"])
                require(observed["effect"] is None and observed["attempt"] is None
                        and observed["preimages"] == preimage_ref, "checkpoint_operation_pending",
                        "Reconcile the retained exact operation and its initial preimages.")
                active = {**observed, "phase": "reserved", "held_at": None,
                          "revision": observed["revision"] + 1, "previous": current_ref}
                updated = self.claim_update(view, active)
                updated["operations", active["id"]] = self.store.put(active)
                self.view = self.store.compare_and_swap(view, updated,
                    dependencies=(("worktrees", self.lane_key), ("bindings", self.binding_key)))
                self.operation = active
                return False
            require(observed["phase"] == "complete" and observed["result_id"] is not None,
                    "checkpoint_operation", "An exact current request has an unresolved recorded operation.")
            result_ref = self.store.lookup(view, "results", observed["result_id"])
            result = self.store.get(result_ref)
            require(result["operation_id"] == observed["id"] and result["operation"] ==
                    self.store.lookup(view, "operations", observed["id"]),
                    "checkpoint_corrupt", "The exact original result does not join its completed operation.")
            self.replayed = result["observed"]
            return False
        operation = typed("operation", id=operation_id, request_key=request_key, revision=1, previous=None,
            family_epoch=view.manifest["epoch"], scope=scope, original_authority=grant, grant=grant,
            intent=intent_ref, preimages=preimage_ref, resources=resources, phase="reserved", held_at=None,
            attempt_sequence=0, attempt=None, candidate=None, effect=None, result_id=None)
        updates = self.claim_update(view, operation)
        updates.update({("operations", operation_id): self.store.put(operation),
                        ("requests", request_key): self.store.put(typed("request", operation_id=operation_id,
                                                                       intent=intent_ref))})
        self.view = self.store.compare_and_swap(view, updates,
                                               dependencies=(("worktrees", self.lane_key), ("bindings", self.binding_key)))
        self.operation = operation
        return True

    def transition(self, handle, *, expected_revision, expected_generation, phase, observation,
                   delta=None, effect=None, candidate=None, finish=False, release=False, resources=None, baseline=None):
        require(self.lock_file is not None and self.operation == handle
                and handle["revision"] == expected_revision and expected_generation == 1
                and phase in PHASES, "checkpoint_stale", "The original scoped Git operation generation or revision changed.")
        prior, active = self.opener(self.view, handle["id"])
        require(active == handle, "checkpoint_stale", "The exact active Git operation changed.")
        changes = dict(delta or {})
        next_row = {**handle, "revision": expected_revision + 1, "previous": prior,
                    "phase": phase, "held_at": observation if phase == "held" else None}
        if effect is not None:
            next_row["effect"] = effect
        if candidate is not None:
            require(handle["candidate"] in (None, candidate), "candidate_changed",
                    "The exact bound Git candidate record changed.")
            next_row["candidate"] = candidate
        if resources is not None:
            next_row["resources"] = resources
            changes.update(self.claim_update(self.view, next_row))
        if finish:
            next_row["result_id"] = key_for("result", handle["id"])
        if finish or release:
            changes.update(self.claim_update(self.view, next_row, remove=True))
        if self.attempt is not None:
            next_row["attempt_sequence"] = self.attempt["sequence"]
            next_row["attempt"] = self.store.put(self.attempt)
        row_ref = self.store.put(next_row)
        changes["operations", handle["id"]] = row_ref
        if finish:
            proof = typed("result", result_id=next_row["result_id"], operation_id=handle["id"], operation=row_ref,
                          request_key=handle["request_key"], original_authority=handle["original_authority"],
                          observed=observation, owner_receipts=[], legacy_row=None)
            changes["results", next_row["result_id"]] = self.store.put(proof)
        self.view = self.store.compare_and_swap(self.view, changes, baseline=baseline,
            dependencies=(("worktrees", self.lane_key), ("bindings", self.binding_key)))
        self.operation = next_row
        return next_row

    def rejoin(self):
        current = self.read_view()
        _, active = self.opener(current, self.operation["id"])
        require(active == self.operation and self.active_at(current) == active
                and current.manifest["epoch"] == active["family_epoch"]
                and self.store.lookup(current, "bindings", self.binding_key)
                    == self.store.lookup(self.view, "bindings", self.binding_key),
                "checkpoint_stale", "Reopen the exact current worktree effect owner and invocation before mutating.")
        for descriptor in active["resources"]:
            key = self.claim_key(descriptor)
            ref = self.store.lookup(current, "claims", key)
            require(ref is not None and self.store.get(ref)["operation_id"] == active["id"],
                    "checkpoint_stale", "The selected operation lost a required effect claim.")

    def guard_owner(self, owner, paths=(), *, authority=None):
        if authority is not None:
            require(authority.get("actor_kind") == "director", "checkpoint_owner_interlock",
                    "This shared publication effect needs the selected manager generation interlock.", owner=owner)
        names = sorted({path_name(path) for path in paths})
        descriptor = {"kind": "owner_scope", "owner": owner,
                      "namespace": self.project + ":" + owner,
                      "coverage": "exact" if names else "whole", "paths": names,
                      "scope_sha256": digest(encode([owner, names]))}
        self.add_claim(descriptor)

    def add_claim(self, descriptor):
        if descriptor in self.operation["resources"]:
            self.rejoin()
            return
        handle = self.operation
        self.transition(handle, expected_revision=handle["revision"], expected_generation=1,
                        phase=handle["phase"], observation=None, resources=[*handle["resources"], descriptor])
        self.rejoin()

    def phase(self, phase, observation=None):
        active = self.operation
        self.transition(active, expected_revision=active["revision"], expected_generation=1,
                        phase=phase, observation=observation)

    def finish_route(self, result):
        self.save()
        active = self.operation
        self.transition(active, expected_revision=active["revision"], expected_generation=1, phase="complete",
                        observation=result, finish=True)

    def retain_route(self, result, *, release=False):
        self.save()
        active = self.operation
        self.transition(active, expected_revision=active["revision"], expected_generation=1,
                        phase="held", observation=result, release=release)

    def next_state_delta(self):
        updates = {}
        data = self.state["worktrees"].get(self.worktree_key)
        before = self.saved["worktrees"].get(self.worktree_key)
        require(set(self.state["worktrees"]) <= {self.worktree_key}, "checkpoint_scope",
                "A scoped owner cannot change another worktree binding.")
        if data != before:
            require(data is not None and data["branch"] == self.worktree["branch"],
                    "checkpoint_scope", "Reopen the exact recorded local branch.")
            last = data.get("last_push")
            latest = None
            if last is not None:
                old_binding = self.store.lookup(self.view, "bindings", self.binding_key)
                old_delivery = self.store.get(old_binding)["latest_delivery"] if old_binding is not None else None
                if before and last == before.get("last_push"):
                    latest = old_delivery
                else:
                    delivery_id = self.operation["id"]
                    previous = self.store.lookup(self.view, "deliveries", delivery_id)
                    latest = store_json_row(self.store, "delivery", delivery_id, last, scope=self.lane_id,
                                            operation=delivery_id, previous=previous)
                    updates["deliveries", delivery_id] = latest
            updates["bindings", self.binding_key] = binding_record(
                self.store, self.worktree, data, self.operation["grant"], self.binding_revision + 1, latest)
        for source, row in self.state["reviews"].items():
            if row == self.saved["reviews"].get(source):
                continue
            require(row["packet"]["worktree"] == self.worktree_key, "review_missing",
                    "Only the original scoped reviewer owner can advance this review.", source=source)
            key = key_for("review", review_identity(row))
            previous = self.store.lookup(self.view, "reviews", key)
            if previous is not None:
                prior = self.store.get(previous)
                require(prior["scope"] == self.lane_id and prior["key"] == source,
                        "checkpoint_resource_busy", "The exact current review belongs to another registered lane.")
            updates["reviews", key] = store_json_row(self.store, "review", source, row, scope=self.lane_id,
                                                     operation=self.operation["id"], previous=previous)
            if row.get("completion"):
                input_key = review_identity(row)
                evidence_id = key_for("review_evidence", input_key, row["packet_sha256"], row["completion"])
                proof = typed("review_evidence", evidence_id=evidence_id, review_input=input_key, packet=row["packet"],
                              decision=row["decision"], native_completion=row.get("native_completion"),
                              final_identity={key: row["packet"][key] for key in ("source", "tree", "parents")},
                              owner_receipts=row["actions"], completion=row["completion"])
                updates["evidence", evidence_id] = self.store.put(proof)
        for key, row in self.state["articles"].items():
            if row == self.saved["articles"].get(key):
                continue
            require(row["worktree"] == self.worktree_key and row["branch"] == self.worktree["branch"],
                    "checkpoint_scope", "The accepted research source belongs to another registered lane.")
            index = key_for("research", self.lane_id, self.worktree["epoch"], row["branch"], key)
            updates["research", index] = store_json_row(self.store, "research", key, row, scope=self.lane_id,
                operation=self.operation["id"], previous=self.store.lookup(self.view, "research", index))
        owner_fields = ("article_policy_intents", "article_sessions", "article_review_order")
        if any(self.state[field] != self.saved[field] for field in owner_fields):
            index = key_for("worktree_owner_rows", self.lane_id)
            updates["research", index] = store_json_row(self.store, "worktree_owner_rows", index,
                {field: self.state[field] for field in owner_fields}, scope=self.lane_id,
                operation=self.operation["id"], previous=self.store.lookup(self.view, "research", index))
        published, old = self.state["published_git"], self.saved["published_git"]
        require(published[:len(old)] == old, "checkpoint_immutable",
                "Published Git receipts cannot be rewritten.")
        for row in published[len(old):]:
            key = key_for("git_result", self.lane_id, row["source"], row["request"], row["kind"])
            updates["results", key] = store_json_row(self.store, "git_result", key, row,
                                                      scope=self.lane_id, operation=self.operation["id"])
        return updates, data != before

    def save(self):
        require(self.lock_file is not None and self.operation is not None, "checkpoint_scope",
                "A current scoped mutation must own its exact operation before saving.")
        updates, binding_changed = self.next_state_delta()
        txn = self.state["git_transaction"]
        txn_changed = txn != self.saved["git_transaction"]
        baseline = self.state["baseline"]
        require(self.view.manifest["baseline"] in (None, baseline), "baseline_changed",
                "A scoped operation may not replace the selected rollout baseline.")
        if not updates and not txn_changed and baseline == self.view.manifest["baseline"]:
            return
        active = self.operation
        effect = candidate = None
        phase = txn["step"] if txn is not None else "effect_observed"
        if phase == "rejected":
            phase = "held"
        if txn_changed:
            effect = self.store.put(typed("effect", operation_id=active["id"], transaction=txn, observation=None))
        if txn is not None and txn["candidate"] and active["candidate"] is None:
            candidate = self.retain_candidate(txn)
        self.transition(active, expected_revision=active["revision"], expected_generation=1, phase=phase,
                        observation=None, delta=updates, effect=effect, candidate=candidate, baseline=baseline)
        self.saved = deepcopy(self.state)
        if binding_changed:
            self.binding_revision += 1

    def input_bytes(self, file, *, limit=OBJECT_LIMIT):
        path = Path(file)
        relative = (self.repo.root / path).relative_to(self.repo.root).as_posix()
        raw = file_bytes(safe_file(self.repo.root, relative), limit=limit)
        refs = [ref for ref in getattr(self, "selected_input_rows", {}).values() if ref["path"] == relative]
        require(not refs or all({k: ref[k] for k in ("sha256", "bytes")} == reference(raw) for ref in refs),
                "checkpoint_input_changed", "A selected file changed after operation reservation.", path=relative)
        return raw

    def workspace(self):
        root = owner_directory(self.directory / "operations")
        require(self.operation is not None and is_hash(self.operation["id"]), "checkpoint_scope",
                "Select the original recorded operation before opening its private workspace.")
        return owner_directory(root / self.operation["id"], create=True)

    def dir_for(self, txn):
        directory = txn["directory"]
        require(isinstance(directory, str) and re.fullmatch(r"commit-[0-9a-f]{32}", directory),
                "checkpoint_corrupt", "The exact prepared Git workspace is invalid.")
        return owner_directory(self.workspace() / directory)

    def commit(self, selection, message, *, kind, source=None, review_id=None):
        require(self.state["git_transaction"] is None, "git_transaction_pending",
                "Reconcile the original Git transaction first.")
        require(isinstance(message, str) and message.strip(), "missing_message", "Supply the approved commit message.")
        self.rejoin()
        self.hook_profile()
        directory = self.workspace() / ("commit-" + uuid.uuid4().hex)
        owner_directory(directory, create=True)
        original = index_preimage(self.repo)
        filemode = trust_worktree_modes(self.repo)
        working = [row for row in selection["entries"] if row["from"] == "worktree"]
        preimages = [working_preimage(self.repo, row, filemode) for row in working]
        plan = self.repo.plan_commit(directory, selection)
        if plan is None:
            shutil.rmtree(directory)
            return None
        require(original == index_preimage(self.repo), "index_changed",
                "The exact real Git index or its support changed during preparation.")
        require(filemode == trust_worktree_modes(self.repo)
                and preimages == [working_preimage(self.repo, row, filemode) for row in working],
                "selection_mode_stale", "The selected working file type, executable bit or mode policy changed.")
        txn = {**plan, "directory": directory.name, "workspace_node": node(directory),
               "worktree": self.worktree_key, "kind": kind, "source": source,
               "request": digest(encode({"selection": selection, "message": message})),
               "message_sha256": digest(message.encode()), "step": "prepared", "candidate": None,
               "selected_index": digest(file_bytes(directory / "selected-index", limit=OBJECT_LIMIT)),
               "index_preimage": original, "filemode": filemode,
               "worktree_preimages": preimages}
        if review_id is not None:
            txn["review_id"] = review_id
        if self.goal_intent is not None:
            txn["goal_intent"] = self.goal_intent
        atomic_bytes(directory / "message", message.encode())
        self.state["git_transaction"] = txn
        self.save()
        return self.resume_commit()

    def retain_candidate(self, txn):
        self.reopen_attempt(effect="commit")
        directory = self.dir_for(txn)
        detached, admin = self.candidate_worktree(directory, txn)
        info = self.repo.commit_info(txn["candidate"])
        require(self.repo.line("rev-parse", "--verify", "HEAD", git_dir=admin) == info["source"]
                and info["parents"] == [txn["parent"]] and info["tree"] == txn["tree"]
                and (admin / os.fsdecode(file_bytes(admin / "gitdir", limit=8192)).strip()).resolve()
                    == detached / ".git",
                "candidate_changed", "The selected candidate and its original Git metadata no longer join.")
        def retain_file(name, expected=None):
            data = file_bytes(directory / name, limit=OBJECT_LIMIT)
            require(expected is None or digest(data) == expected, "candidate_changed",
                    "The selected index or message changed.", file=name)
            return self.store.put_bytes(data)
        return self.store.put(typed("candidate", operation_id=self.operation["id"],
            workspace=str(directory), workspace_node=node(directory), detached_admin=str(admin), detached_node=node(admin),
            commit=info["source"], tree=info["tree"], parents=info["parents"],
            selected_index=retain_file("selected-index"), index_next=retain_file("real-index-next", txn["index_after"]),
            message=retain_file("message", txn["message_sha256"]), hook_quiescence=self.attempt["observation"],
            proof=txn.get("review_id")))

    def verify_candidate(self, txn, commit):
        candidate = record(self.store.get(self.operation["candidate"]), "candidate", {
            "operation_id", "workspace", "workspace_node", "detached_admin", "detached_node",
            "commit", "tree", "parents", "selected_index", "index_next", "message", "hook_quiescence", "proof"})
        directory = self.dir_for(txn)
        require(candidate["operation_id"] == self.operation["id"] and candidate["workspace"] == str(directory)
                and candidate["workspace_node"] == node(directory)
                and candidate["commit"] == commit and candidate["tree"] == txn["tree"]
                and candidate["parents"] == [txn["parent"]]
                and candidate["hook_quiescence"] == self.attempt["observation"],
                "candidate_changed", "The exact bound candidate no longer matches the selected Git operation.")
        _, admin = self.candidate_worktree(directory, txn)
        require(str(admin) == candidate["detached_admin"] and node(admin) == candidate["detached_node"],
                "candidate_changed", "The original detached Git metadata changed.")
        for name, field in (("selected-index", "selected_index"), ("real-index-next", "index_next"), ("message", "message")):
            require(file_bytes(directory / name, limit=OBJECT_LIMIT) == self.store.get_bytes(candidate[field]),
                    "candidate_changed", "The selected Git workspace bytes changed.", file=name)

    def hook_profile(self):
        enrollment = record(self.store.get(self.worktree["enrollment"]), "worktree_enrollment",
                            {"selection", "hook_profile"})
        profile = enrollment["hook_profile"]
        require(profile["containment"] == "process_group" and profile["hooks"] == hooks_profile(self.repo)
                and not ({"reference-transaction", "post-index-change"} & profile["hooks"].keys()),
                "checkpoint_hook_profile", "The current Git hooks do not match the qualified process scope.")
        return profile

    def mark_committing(self, txn):
        # The scoped launcher installs the phase together with its start barrier.
        require(txn["step"] in {"prepared", "rejected"}, "checkpoint_operation",
                "Reopen the original prepared commit before arming Git.")

    def run_commit(self, directory, alternate, git_dir):
        return self.run_effect("commit", "-F", str(directory / "message"), index=alternate, git_dir=git_dir)

    def reopen_attempt(self, *, effect):
        active = self.operation
        require(active["attempt"] is not None, "checkpoint_effect_unknown",
                "The original Git process has no bound positive observation.")
        attempt = record(self.store.get(active["attempt"]), "attempt",
                         {"operation_id", "sequence", "grant_generation", "actor", "phase",
                          "previous", "launch", "observation", "disposition"})
        launch = attempt["launch"]
        path = self.workspace() / ("attempt-" + str(attempt["sequence"]) + ".json")
        raw = file_bytes(path, optional=True, limit=8192)
        require(raw is not None, "checkpoint_effect_active",
                "The original Git effect has no positive terminal hook observation.",
                operation_id=active["id"], attempt=attempt["sequence"])
        observed = record(decode_json(raw), "process_observation",
            {"operation_id", "sequence", "token", "boot", "pid", "pgid", "birth", "command",
             "state", "exit_code"})
        require(attempt["operation_id"] == active["id"] and attempt["disposition"] == effect
                and all(observed[key] == value for key, value in launch.items())
                and observed["state"] in {"quiescent", "unstarted"}
                and observed["boot"] == boot_identity()
                and type(observed["exit_code"]) is int, "checkpoint_effect_unknown",
                "The original Git effect observation is missing, unqualified or differently bound.")
        proof = self.store.put_bytes(raw)
        require(attempt["observation"] in (None, proof), "checkpoint_corrupt",
                "The original terminal Git process observation changed.")
        self.attempt = {**attempt, "phase": "quiescent", "observation": proof}
        return observed

    def resume_commit(self):
        txn = self.state["git_transaction"]
        if txn is None:
            return None
        if txn["step"] in {"committing", "candidate"}:
            observation = self.reopen_attempt(effect="commit")
            if txn["step"] == "committing" and observation["state"] == "unstarted":
                txn["step"] = "prepared"
                self.save()
            elif txn["step"] == "committing" and observation["exit_code"]:
                _, metadata = self.candidate_worktree(self.dir_for(txn), txn)
                if self.repo.line("rev-parse", "--verify", "HEAD", git_dir=metadata) == txn["parent"]:
                    txn["step"] = "rejected"
                    self.save()
        self.rejoin()
        directory = self.dir_for(txn)
        require(node(directory) == txn["workspace_node"], "checkpoint_corrupt",
                "The original prepared Git workspace changed physical identity.")
        if txn["step"] in {"prepared", "rejected"}:
            require(digest(file_bytes(directory / "selected-index", limit=OBJECT_LIMIT)) == txn["selected_index"],
                    "checkpoint_corrupt", "The approved prepared index bytes changed.")
            require(index_preimage(self.repo) == txn["index_preimage"], "index_changed",
                    "The real index differs from the captured operation preimage.")
            self.hook_profile()
        return super().resume_commit()

    def before_ref_effect(self, txn, detached_head):
        self.reopen_attempt(effect="commit")
        self.verify_candidate(txn, detached_head)
        self.rejoin()
        index = index_preimage(self.repo)
        branch, head = self.repo.head()
        expected = txn["index_preimage"]
        require(branch == txn["branch"] and index["support"] == expected["support"]
                and (index == expected or head == detached_head and index["sha256"] == txn["index_after"]
                     and index["mode"] == (expected["mode"] if expected["present"] else 0o600)), "index_changed",
                "The real index, its mode or index support changed before publication.")
        self.check_selected_preimages(txn, head)
        self.hook_profile()

    def check_selected_preimages(self, txn, head):
        if head != txn["parent"]:
            return
        filemode = trust_worktree_modes(self.repo)
        require(filemode == txn["filemode"], "selection_mode_stale",
                "The selected Git filemode setting changed during the pending operation.")
        for row in txn["worktree_preimages"]:
            require(working_preimage(self.repo, row, filemode) == row, "selection_mode_stale",
                    "The selected working type or executable bit changed at publication.", path=row["path"])

    def check_ref_preimage(self, txn, head, detached_head):
        self.check_selected_preimages(txn, head)
        index = index_preimage(self.repo)
        expected = txn["index_preimage"]
        require(index == expected or head == detached_head and index["sha256"] == txn["index_after"]
                and index["mode"] == (expected["mode"] if expected["present"] else 0o600)
                and index["support"] == expected["support"], "index_changed",
                "The selected index preimage changed at the real Git lock.")

    def cleanup_commit(self, directory, rendered):
        self.reopen_attempt(effect="commit")
        self.rejoin()
        super().cleanup_commit(directory, rendered)

    def run_effect(self, effect, *args, index=None, git_dir=None, timeout=120, configuration=()):
        require(self.lock_file is not None and self.operation is not None, "checkpoint_scope",
                "The current effect needs its original scoped Git owner.")
        self.rejoin()
        profile = self.hook_profile()
        if self.operation["attempt"] is not None:
            previous = self.store.get(self.operation["attempt"])
            self.reopen_attempt(effect=previous["disposition"])
        else:
            previous = None
        sequence = self.operation["attempt_sequence"] + 1
        cmd, env = self.repo.invocation((effect, *args), index=index, git_dir=git_dir, configuration=configuration)
        core = {"operation_id": self.operation["id"], "sequence": sequence, "token": uuid.uuid4().hex,
                "boot": boot_identity(), "command": digest(encode([cmd, list(configuration), profile]))}
        lane_fd = self.lock_file.fileno()
        receipt = self.workspace() / ("attempt-" + str(sequence) + ".json")
        launch = subprocess.Popen([sys.executable, "-B", str(Path(__file__).resolve()), "--supervise-git",
                                   str(lane_fd), str(receipt), encode(core).decode()],
                                  cwd=self.repo.root, env=env, start_new_session=True, pass_fds=(lane_fd,),
                                  stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        try:
            birth = process_birth(launch.pid)
            full = {**core, "pid": launch.pid, "pgid": launch.pid, "birth": birth}
            self.attempt = typed("attempt", operation_id=self.operation["id"], sequence=sequence,
                grant_generation=1, actor="git-supervisor", phase="armed",
                previous=self.operation["attempt"], launch=full, observation=None, disposition=effect)
            if effect == "commit":
                self.state["git_transaction"]["step"] = "committing"
                self.save()
            else:
                self.phase("effect_pending")
            self.rejoin()
            launch.communicate(encode({"launch": full, "argv": cmd,
                                       "context": [list(configuration), profile]}), timeout=timeout)
        except subprocess.TimeoutExpired as exc:
            raise Hold("checkpoint_effect_active", "The original Git effect remains under its supervisor.",
                       operation_id=self.operation["id"], attempt=sequence) from exc
        finally:
            if launch.stdin and not launch.stdin.closed:
                launch.stdin.close()
        observed = self.reopen_attempt(effect=effect)
        require(observed["state"] == "quiescent", "checkpoint_effect_unknown",
                "The exact selected Git effect did not start.")
        self.phase("effect_observed")
        return subprocess.CompletedProcess(cmd, observed["exit_code"], b"", b"")


def boot_identity():
    if sys.platform == "darwin":
        output = subprocess.check_output(["/usr/sbin/sysctl", "-n", "kern.bootsessionuuid"], timeout=5)
    elif sys.platform.startswith("linux"):
        output = file_bytes(Path("/proc/sys/kernel/random/boot_id"), limit=100)
    else:
        raise Hold("checkpoint_process_profile", "This host has no qualified positive Git process observation.")
    result = output.decode("ascii").strip().lower()
    require(re.fullmatch(r"[0-9a-f-]{36}", result), "checkpoint_process_profile",
            "The current process observer did not supply a verifiable boot identity.")
    return result


def process_birth(pid):
    explanation = subprocess.check_output(["/bin/ps", "-p", str(pid), "-o", "lstart=,pgid="], timeout=5)
    raw = explanation.decode("ascii").strip()
    birth, group = raw.rsplit(maxsplit=1)
    require(int(group) == pid and birth, "checkpoint_process_profile",
            "The Git supervisor is not the observed process group leader.")
    return birth


def group_quiescent(pid):
    output = subprocess.check_output(["/bin/ps", "-ax", "-o", "pid=,pgid="],
                                     timeout=5, start_new_session=True)
    return all(int(group) != pid or int(member) == pid
               for member, group in (line.split() for line in output.splitlines()))


def supervise_git(lane_fd, target, core):
    """Run only after the owning controller durably opens the start barrier."""
    target = Path(target)
    require(target.resolve() == target and os.getpid() == os.getpgrp()
            and stat.S_ISREG(os.fstat(lane_fd).st_mode), "checkpoint_process_profile",
            "The exact Git supervisor scope could not be opened.")
    actual = {**core, "pid": os.getpid(), "pgid": os.getpgrp(), "birth": process_birth(os.getpid())}
    raw = sys.stdin.buffer.read(OBJECT_LIMIT + 1)
    if not raw:
        create_once(target, encode(typed("process_observation", **actual, state="unstarted", exit_code=0)))
        return
    barrier = exact(decode_json(raw), {"launch", "argv", "context"}, "checkpoint_process_profile")
    require(barrier["launch"] == actual and core["boot"] == boot_identity()
            and isinstance(barrier["argv"], list)
            and barrier["argv"][:3] == ["git", "-C", str(Path.cwd())]
            and digest(encode([barrier["argv"], *barrier["context"]])) == core["command"],
            "checkpoint_process_profile", "The original Git start barrier did not match.")
    with subprocess.Popen(barrier["argv"], stdin=subprocess.DEVNULL,
                          stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, pass_fds=(lane_fd,)) as git:
        code = git.wait()
    while not group_quiescent(os.getpid()):
        sleep(0.02)
    create_once(target, encode(typed("process_observation", **actual, state="quiescent", exit_code=code)))


if __name__ == "__main__":
    if len(sys.argv) == 5 and sys.argv[1] == "--supervise-git":
        supervise_git(int(sys.argv[2]), sys.argv[3], decode_json(sys.argv[4]))
    else:
        raise SystemExit("Use the selected project commit owner.")
