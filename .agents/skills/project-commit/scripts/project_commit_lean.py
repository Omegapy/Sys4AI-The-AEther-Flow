"""Select and verify project Lean source files using ordinary Git scope."""

import hashlib
import os
import stat

from project_commit_git import digest, file_bytes, require, safe_file


def pending_lean_entries(repo, head):
    """Find working or index-only Lean source versions absent from the commit."""
    listing = repo.git("ls-files", "-z", "--cached", "--others", "--exclude-standard", "--",
                       ":(glob)**/*.lean", literal_pathspecs=False)
    paths = sorted({os.fsdecode(path) for path in listing.split(b"\0") if path})
    if not paths:
        return []
    committed = repo.tree_entries(head, paths)
    staged = repo.index_entries(paths)
    filemode = repo.run("config", "--type=bool", "--get", "core.filemode")
    trust_mode = filemode.stdout.strip() != b"false"
    algorithm = "sha256" if repo.oid_size == 64 else "sha1"
    pending = []
    for path in paths:
        file = safe_file(repo.root, path)
        raw = file_bytes(file, optional=True)
        prior = committed.get(path)
        indexed = staged.get(path)
        if raw is None:
            if indexed is not None and indexed != prior:
                require(indexed.mode in {"100644", "100755"}, "unsafe_file",
                        "An index-only Lean source must be a regular file.", path=path)
                pending.append({"path": path, "from": "staged", "mode": indexed.mode,
                                "sha256": digest(repo.blob(indexed))})
            continue
        mode = "100755" if trust_mode and file.stat().st_mode & stat.S_IXUSR else "100644"
        if prior:
            mode = mode if trust_mode else prior.mode
            if prior.mode == mode:
                blob = hashlib.new(algorithm, f"blob {len(raw)}\0".encode())
                blob.update(raw)
                if blob.hexdigest() == prior.oid or repo.line(
                        "hash-object", "--path", path, "--stdin", data=raw) == prior.oid:
                    require(indexed is None or indexed == prior, "lean_staged_version_pending",
                            "The index holds a different Lean version. Reconcile the staged and working versions.",
                            path=path)
                    continue
        pending.append({"path": path, "from": "worktree", "mode": mode, "sha256": digest(raw)})
    return pending


def matches_entry(selected, required):
    return selected is not None and all(selected.get(key) == value for key, value in required.items())


def make_selection(repo, existing=None):
    branch, head = repo.head()
    if existing is None:
        existing = {"branch": branch, "head": head, "entries": []}
    require((existing.get("branch"), existing.get("head")) == (branch, head),
            "selection_stale", "Reopen the exact current branch and parent before selecting Lean sources.")
    entries = list(existing["entries"])
    selected = {entry["path"]: entry for entry in entries}
    for required in pending_lean_entries(repo, head):
        path = required["path"]
        if path in selected:
            require(matches_entry(selected[path], required), "lean_selection_conflict",
                    "Use the exact Lean source version or keep the explicitly narrower selection.",
                    path=path)
        else:
            entries.append(required)
    return {**existing, "entries": entries, "lean_scope": "project"}


def verify_selection(repo, branch, head, selection):
    require((selection.get("branch"), selection.get("head")) == (branch, head),
            "selection_stale", "Reopen the exact current branch and parent before committing Lean sources.")
    selected = {entry["path"]: entry for entry in selection["entries"]}
    missing = [entry["path"] for entry in pending_lean_entries(repo, head)
               if not matches_entry(selected.get(entry["path"]), entry)]
    require(not missing, "lean_selection_incomplete",
            "Regenerate the project Lean selection to include each current source version.", paths=missing)


def verify_committed(repo, head):
    pending = [entry["path"] for entry in pending_lean_entries(repo, head)]
    require(not pending, "lean_sources_pending",
            "Commit the remaining project Lean source versions and review them before delivery.",
            head=head, paths=pending)
