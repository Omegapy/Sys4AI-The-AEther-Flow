"""Git and durable local transaction primitives for the Æther-Flow commit skills."""
from __future__ import annotations

from contextlib import contextmanager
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

    def run(self, *arguments, index=None, git_dir=None, data=None, timeout=120, configuration=(),
            literal_pathspecs=True):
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
        try:
            return subprocess.run(cmd + list(arguments), input=data, stdout=subprocess.PIPE,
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

    def read_state(self):
        require(not self.directory.is_symlink(), "unsafe_checkpoint", "The Git checkpoint is a symlink.")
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
            txn["step"] = "committing"
            self.save()
            result = self.repo.run("commit", "-F", str(directory / "message"),
                                   index=alternate, git_dir=git_dir)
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
        if txn["kind"] == "documentation":
            from project_commit_documentation_followup import TRAILER, verify_documentation_followup
            require(verify_documentation_followup(self.repo, self.project, detached_head), "documentation_receipt",
                    "The exact detached documentation follow-up could not be verified. The candidate remains available.")
            message = self.repo.line("show", "--no-show-signature", "-s", "--format=%B", detached_head)
            require(f"{TRAILER}{txn['source']}" in message.splitlines(), "followup_link_changed",
                    "A commit hook changed the documentation follow-up source link.")
        txn.update(candidate=detached_head, step="candidate")
        self.save()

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
        elif rendered["kind"] == "documentation":
            from project_commit_documentation_followup import followup_recorded
            followup_recorded(self, rendered)
        self.save()
        # Cleanup follows the durable result. Failure can only retain a disposable
        # detached worktree, never reapply a commit or alter the real index.
        result = self.repo.run("worktree", "remove", "--force", str(directory / "detached"))
        if result.returncode == 0:
            shutil.rmtree(directory)
        else:
            rendered["cleanup_pending"] = str(directory / "detached")

