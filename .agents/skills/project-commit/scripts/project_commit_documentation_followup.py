"""Documentation stage delivery: the twin follow-up commit and the proposal route.

The stage commits only derived files on its own authority: the checked twins of one
recorded job and their portable receipt, in one follow-up commit. Every other change
is a proposal. A proposal changes no file until an exact approval names its patch.
The patch is then applied to the working tree, and the change enters through `begin`
as an ordinary source commit.
"""
import html
import os
from pathlib import Path
import subprocess

from project_commit_git import Hold, decode_json, digest, encode, file_bytes, path_name, require, safe_file
import project_commit_documentation as packets
from project_commit_documentation_job import PROPOSAL_ID, job_directory, staged_bytes, stage

KIND = "project-commit-documentation-followup"
TITLE = "Record human-readable documentation for "
TRAILER = "Project-Documentation-Source: "
RECEIPTS = packets.FOLLOWUPS.rstrip("/")
APPROVAL_FIELDS = {"operation", "project_id", "proposal", "decision", "patch_sha256", "paths", "authority_note"}
PATCH_LIMIT = 4_000_000


def receipt_path(source):
    return f"{RECEIPTS}/{source}-documentation.json"


def _mode(entry):
    return entry.mode if entry else None


def _worktree(repo, path):
    return digest(file_bytes(safe_file(repo.root, path, symlink=True), optional=True, symbolic=True))


def _clean(repo, head, paths):
    """True when every path has the same bytes in HEAD, the index and the working tree."""
    committed = repo.tree_entries(head, paths)
    indexed = repo.index_entries(paths)
    return all(committed.get(p) == indexed.get(p) and _worktree(repo, p) == digest(repo.blob(committed.get(p)))
               for p in paths)


def _write(repo, path, data, *, ours=lambda raw: False):
    """Write derived bytes; an existing file must hold the same bytes or an earlier copy of ours."""
    target = safe_file(repo.root, path)
    target.parent.mkdir(parents=True, exist_ok=True)
    existing = file_bytes(target, optional=True)
    require(existing in (None, data) or ours(existing), "documentation_path_changed",
            "A derived path holds other bytes. Preserve them and resolve the path first.", path=path)
    if existing != data:
        temporary = target.with_name(f".{target.name}.{os.getpid()}.tmp")
        temporary.write_bytes(data)
        os.replace(temporary, target)


def _row(cp, source):
    rows = [r for r in stage(cp)["recorded"] if r["source"] == source]
    require(rows, "documentation_unrecorded", "Record the documentation job of this source first.", source=source)
    return rows[-1]


def build_pages(cp, row):
    """Wrap and check each recorded twin at its source commit; skip a twin whose source changed since."""
    repo = cp.repo
    source = row["source"]
    branch, head = repo.head()
    require(row["branch"] == branch and repo.ancestor(source, head), "documentation_branch",
            "Use the documentation result on the branch of its source.", source=source)
    helper = packets._helper(repo.root)
    require(helper is not None, "twin_helper_missing", f"Install {packets.HELPER} first.")
    staging = job_directory(cp, row) / "staging"
    tree, head_tree = repo.commit_info(source)["tree"], repo.commit_info(head)["tree"]
    pages, skipped = [], []
    for twin in row["result"]["twins"]:
        path = twin["source"]
        raw = packets._blob(repo, tree, path, packets.TEXT_LIMIT)
        if raw is None or digest(packets._blob(repo, head_tree, path, packets.TEXT_LIMIT)) != digest(raw):
            skipped.append({"source": path, "reason": "superseded"})
            continue
        try:
            translation = staged_bytes(staging, twin["translation"], twin["sha256"]).decode("utf-8")
            data = helper.page(path, source, raw, translation).encode("utf-8")
        except (helper.TwinError, UnicodeError) as exc:
            raise Hold("twin_rejected", "The translation does not fit its source.", source=path, detail=str(exc)) from exc
        findings = helper.check_twin(repo.root, path, data, current=raw)
        require(not findings, "twin_rejected", "The twin helper rejected a page.", source=path, findings=findings)
        pages.append({"source": path, "twin": helper.twin_path(path), "data": data,
                      "source_sha256": digest(raw), "translation_sha256": twin["sha256"]})
    return helper, pages, skipped


def documentation_followup(cp, args):
    """Wrap and check each recorded twin, then commit them with one receipt."""
    from project_commit_documentation_rules import accepted_ledgers

    repo = cp.repo
    cp.run_binding()
    if cp.state["git_transaction"]:
        cp.finish_commit(cp.resume_commit())
    source = repo.oid(args.source)
    row = _row(cp, source)
    if row["followup"] is not None:
        return {"status": "documentation_followup_done", "source": source, "followup": row["followup"]}
    helper, pages, skipped = build_pages(cp, row)
    leave = set(args.leave_out or ())
    ledgers = (row.get("rulecheck") or {}).get("ledgers", {})
    require(leave <= {p["twin"] for p in pages} and all(ledgers.get(t, {}).get("decision") == "rejected" for t in leave),
            "documentation_leave_out", "Leave out only a twin of this job whose rule ledger was rejected.",
            twins=sorted(leave))
    skipped += [{"source": p["source"], "reason": "rule_check_rejected"} for p in pages if p["twin"] in leave]
    pages = [p for p in pages if p["twin"] not in leave]
    branch, head = repo.head()
    tree = repo.commit_info(source)["tree"]
    before = repo.tree_entries(head, [p["twin"] for p in pages])
    changes = {}
    for page in pages:
        entry = before.get(page["twin"])
        if digest(repo.blob(entry)) == digest(page["data"]):
            continue
        indexed = repo.index_entries([page["twin"]]).get(page["twin"])
        require(indexed == entry and _worktree(repo, page["twin"]) in (digest(repo.blob(entry)), digest(page["data"])),
                "documentation_path_changed", "A twin path has an uncommitted change. Preserve it and resolve it first.",
                path=page["twin"])
        changes[page["twin"]] = {"before_sha256": digest(repo.blob(entry)), "sha256": digest(page["data"]),
                                 "before_mode": _mode(entry), "mode": "100644"}
    if not changes:
        row["followup"] = {"state": "current" if pages else "left_out" if leave else "superseded", "skipped": skipped}
        cp.save()
        return {"status": "documentation_followup_not_needed", "source": source, **row["followup"]}
    ledgers = accepted_ledgers(row, [p for p in pages if p["twin"] in changes], helper)
    receipt = receipt_path(source)
    require(not repo.tree_entries(head, [receipt]), "followup_exists", "This source already has a documentation receipt.")
    proof = {"schema_version": 1, "kind": KIND, "project_id": cp.project, "source": source,
             "source_tree": tree, "base": row["base"], "parent": head,
             "packet_sha256": row["packet_sha256"], "result_sha256": row["result_sha256"],
             "native_completion_sha256": row["native_completion_sha256"],
             "helper_sha256": digest(file_bytes(Path(repo.root) / packets.HELPER)),
             "twins": [{k: p[k] for k in ("source", "twin", "source_sha256", "translation_sha256")}
                       for p in pages if p["twin"] in changes],
             "changes": changes, "skipped": skipped, "rule_ledgers": ledgers}
    raw_proof = encode(proof)

    def earlier_proof(existing):
        try:
            value = decode_json(existing)
        except (ValueError, UnicodeError):
            return False
        return isinstance(value, dict) and value.get("kind") == KIND and value.get("source") == source

    selected = []
    for page in pages:
        if page["twin"] in changes:
            before = changes[page["twin"]]["before_sha256"]
            _write(repo, page["twin"], page["data"], ours=lambda raw, before=before: digest(raw) == before)
            selected.append({"path": page["twin"], "from": "worktree", "sha256": digest(page["data"]), "mode": "100644"})
    _write(repo, receipt, raw_proof, ours=earlier_proof)
    selected.append({"path": receipt, "from": "worktree", "sha256": digest(raw_proof), "mode": "100644"})
    message = f"{TITLE}{source}\n\n{TRAILER}{source}\n"
    result = cp.commit({"branch": branch, "head": head, "entries": selected}, message,
                       kind="documentation", source=source)
    cp.finish_commit(result)
    return {"status": "documentation_followup_recorded", "source": source, "followup": result["source"],
            "paths": sorted(result["paths"]), "skipped": skipped}


def followup_recorded(cp, rendered):
    """Called by the checkpoint when a verified documentation follow-up is published."""
    for row in stage(cp)["recorded"]:
        if row["source"] == rendered["linked_source"] and row["followup"] is None:
            row["followup"] = {"state": "committed", "commit": rendered["source"]}


def verify_documentation_followup(repo, project, commit):
    """Trust a twin follow-up only when its receipt accounts for the exact Git delta."""
    try:
        message = repo.line("show", "--no-show-signature", "-s", "--format=%B", commit)
        lines = [line for line in message.splitlines() if line.startswith(TRAILER)]
        if len(lines) != 1:
            return False
        source = repo.oid(lines[0][len(TRAILER):])
        path = receipt_path(source)
        info = repo.commit_info(commit)
        found = repo.tree_entries(commit, [path])
        if len(info["parents"]) != 1 or path not in found:
            return False
        parent = info["parents"][0]
        proof = decode_json(repo.blob(found[path], limit=packets.JSON_LIMIT))
        origin = repo.commit_info(source)
        changes = proof["changes"]
        require(source != commit and repo.ancestor(source, parent) and proof["schema_version"] == 1
                and proof["kind"] == KIND and proof["project_id"] == project and proof["source"] == source
                and proof["source_tree"] == origin["tree"] and proof["parent"] == parent
                and isinstance(changes, dict) and changes and path not in changes
                and all(path_name(p) == p and p.endswith(".html") for p in changes),
                "documentation_receipt", "The receipt does not match its commit.")
        paths = [path, *changes]
        prior, after = repo.tree_entries(parent, paths), repo.tree_entries(commit, paths)
        require(path not in prior and _mode(after.get(path)) == "100644"
                and set(paths) == {row["path"] for row in repo.diff(parent, commit)},
                "documentation_receipt", "The commit changes a path its receipt does not account for.")
        twins = {t["twin"]: t for t in proof["twins"]}
        require(set(twins) == set(changes) and all(p in packets.twin_paths(t["source"]) for p, t in twins.items()),
                "documentation_receipt", "Each changed page needs its twin row, at the twin path of its source.")
        for p, row in changes.items():
            data = repo.blob(after.get(p), limit=packets.TEXT_LIMIT)
            require(row == {"before_sha256": digest(repo.blob(prior.get(p))), "sha256": digest(data),
                            "before_mode": _mode(prior.get(p)), "mode": _mode(after.get(p))},
                    "documentation_receipt", "The page bytes or modes differ from the receipt.")
            twin = twins[p]
            raw = packets._blob(repo, origin["tree"], twin["source"], packets.TEXT_LIMIT)
            text = data.decode("utf-8")
            require(raw is not None and twin["source_sha256"] == digest(raw) and all(meta in text for meta in (
                f'<meta name="sys4ai-twin-source" content="{html.escape(twin["source"], quote=True)}">',
                f'<meta name="sys4ai-twin-source-sha256" content="{twin["source_sha256"]}">',
                f'<meta name="sys4ai-twin-source-commit" content="{source}">')),
                "documentation_receipt", "A page does not name its exact source.")
        return True
    except (Hold, OSError, TypeError, KeyError, ValueError, AttributeError, UnicodeError):
        return False


def _moved_verified(repo, project, helper, commit, row):
    """True when commit only moved this page out of the former mirror, and the page it moved was verified.

    The move re-bases the page's links and changes nothing else, so it is recomputed here from the
    older page instead of being trusted.
    """
    parents = repo.commit_info(commit)["parents"]
    twin, legacy = row["twin"], packets.twin_paths(row["source"])[1]
    if len(parents) != 1 or not hasattr(helper, "moved"):
        return False
    old = repo.tree_entries(parents[0], [legacy]).get(legacy)
    new = repo.tree_entries(commit, [twin]).get(twin)
    if old is None or new is None or helper.moved(repo.blob(old), legacy, twin) != repo.blob(new):
        return False
    made = repo.line("log", "-1", "--format=%H", parents[0], "--", legacy)
    return bool(made) and verify_documentation_followup(repo, project, made)


def twin_view(cp):
    """Twin state for `status`, or None without a twin scope; reads only, and writes nothing.

    A twin is current only when its source is unchanged, its working-tree bytes are the
    committed ones, and the last commit that changed it is a verified documentation
    follow-up, or only moved such a page beside its source. So a twin changed by hand,
    committed or not, is reported even when the helper's checks still pass.
    """
    repo = cp.repo
    helper = packets._helper(repo.root)
    root = Path(repo.root)
    if helper is None:
        return None
    try:
        report = None if helper.load_scope(root) is None else helper.status(root)
    except (helper.TwinError, ValueError, OSError, UnicodeError) as exc:
        return {"state": "held", "detail": str(exc)[:500]}
    if report is None:
        return None
    _, head = repo.head()
    last, commit = {}, None
    pages = [row["twin"] for row in report["twins"]]
    for line in repo.line("log", "--format=commit %H", "--name-only", head, "--", *pages).splitlines() if pages else ():
        if line.startswith("commit "):
            commit = line[len("commit "):]
        elif line:
            last.setdefault(line, commit)
    verified, groups = {}, {"missing": [], "stale": [], "edited": [], "unverified": [], "other": []}
    current = 0
    for row in report["twins"]:
        twin, state = row["twin"], row["state"]
        if state in ("missing", "stale"):
            groups[state].append(twin)
            continue
        if state != "current":
            groups["other"].append({"twin": twin, "state": state})
            continue
        entry = repo.tree_entries(head, [twin]).get(twin)
        if entry is None or _worktree(repo, twin) != digest(repo.blob(entry)):
            groups["edited"].append(twin)
            continue
        made = last.get(twin)
        if made not in verified:
            verified[made] = made is not None and verify_documentation_followup(repo, cp.project, made)
        if verified[made] or made is not None and _moved_verified(repo, cp.project, helper, made, row):
            current += 1
        else:
            groups["unverified"].append(twin)
    pending = report["orphans"] or any(groups.values())
    return {"state": "pending" if pending else "current", "current": current, **groups, "orphans": report["orphans"]}


# Proposals ---------------------------------------------------------------------------------------------

def _proposal(cp, key):
    proposals = stage(cp)["proposals"]
    require(key in proposals, "documentation_proposal", "Select a proposal that status lists.", proposal=key)
    proposal = proposals[key]
    require(proposal["state"] == "open", "documentation_proposal_closed", "The proposal is already decided.",
            proposal=key, state=proposal["state"])
    return proposal


def _proposal_patch(proposal):
    raw = file_bytes(Path(proposal["file"]), limit=PATCH_LIMIT)
    require(digest(raw) == proposal["sha256"], "documentation_proposal", "The staged proposal file changed.")
    return raw


def _patched(cp, head, patch):
    """Apply a patch to HEAD in a private index; return the exact changed paths and their entries."""
    repo = cp.repo
    index = cp.directory / f"proposal-index-{os.getpid()}"
    try:
        repo.git("read-tree", head, index=index)
        before = repo.line("write-tree", index=index)
        result = repo.run("apply", "--cached", "--whitespace=nowarn", "-", index=index, data=patch)
        require(result.returncode == 0, "proposal_patch", "The patch does not apply to the current commit.")
        tree = repo.line("write-tree", index=index)
    finally:
        index.unlink(missing_ok=True)
    paths = sorted(os.fsdecode(p) for p in
                   repo.git("diff", "--name-only", "--no-renames", "-z", before, tree).split(b"\0")[:-1])
    require(paths, "proposal_patch", "The patch changes nothing.")
    return paths, repo.tree_entries(tree, paths)


def _git_in(folder, *arguments, data=None):
    result = subprocess.run(["git", "-C", str(folder), *arguments], input=data, capture_output=True)
    require(result.returncode == 0, "curator_worktree", "Git rejected the curator worktree step.",
            operation=arguments[0], detail=result.stderr.decode(errors="replace")[-400:])
    return result.stdout


def documentation_prepare(cp, args):
    """Open a sparse worktree on a curator/<topic> branch with the proposal applied, for testing."""
    repo = cp.repo
    cp.run_binding()
    proposal = _proposal(cp, args.proposal)
    require(proposal.get("prepared") is None, "curator_worktree", "The proposal already has a curator worktree.")
    token, name = args.proposal.split(":", 1)
    require(PROPOSAL_ID.fullmatch(name), "documentation_proposal", "The proposal name is invalid.")
    patterns = sorted({*proposal["paths"], *(path_name(p) for p in args.path or ())})
    _, head = repo.head()
    branch = f"curator/{name}-{token[:8]}"
    require(repo.run("show-ref", "--verify", "--quiet", f"refs/heads/{branch}").returncode == 1,
            "curator_worktree", "The curator branch already exists.", branch=branch)
    folder = cp.directory / f"curator-{token[:8]}-{name}"
    repo.git("worktree", "add", "--no-checkout", "-b", branch, str(folder), head)
    try:
        _git_in(folder, "sparse-checkout", "set", "--no-cone", "--stdin",
                data="".join(f"/{p}\n" for p in patterns).encode())
        _git_in(folder, "checkout")
        _git_in(folder, "apply", "--whitespace=nowarn", "-", data=_proposal_patch(proposal))
    except BaseException:
        repo.run("worktree", "remove", "--force", str(folder))
        repo.run("branch", "-D", branch)
        raise
    proposal["prepared"] = {"worktree": str(folder), "branch": branch, "base": head, "sparse": patterns}
    cp.save()
    return {"status": "curator_worktree_ready", "proposal": args.proposal, **proposal["prepared"]}


def _release(cp, proposal):
    """Remove a proposal's curator worktree; keep its branch if it gained commits."""
    prepared = proposal.get("prepared")
    if not prepared:
        return None
    repo = cp.repo
    repo.run("worktree", "remove", "--force", prepared["worktree"])
    tip = repo.run("rev-parse", "--verify", "--quiet", f"refs/heads/{prepared['branch']}").stdout.decode().strip()
    kept = bool(tip) and tip != prepared["base"]
    if tip and not kept:
        repo.run("branch", "-D", prepared["branch"])
    prepared["released"] = {"worktree_removed": not Path(prepared["worktree"]).exists(), "branch_kept": kept}
    return prepared["released"]


def documentation_proposal(cp, args):
    """Record the user's exact decision on one proposal; an approval applies its patch to the working tree."""
    repo = cp.repo
    cp.run_binding()
    proposal = _proposal(cp, args.proposal)
    raw = file_bytes(Path(args.approval), limit=64_000)
    require(digest(raw) == args.approval_sha256, "documentation_approval",
            "The approval file differs from its named SHA-256.")
    try:
        approval = decode_json(raw)
    except (ValueError, UnicodeError) as exc:
        raise Hold("documentation_approval", "The approval must be strict JSON.") from exc
    require(isinstance(approval, dict) and set(approval) == APPROVAL_FIELDS
            and approval["operation"] == "documentation-proposal" and approval["project_id"] == cp.project
            and approval["proposal"] == args.proposal and approval["decision"] in ("approve", "decline")
            and isinstance(approval["authority_note"], str) and 0 < len(approval["authority_note"].strip()) <= 2000
            and isinstance(approval["paths"], list), "documentation_approval",
            "Record the user's exact decision on this proposal.")
    bound = {"path": str(Path(args.approval).resolve()), "sha256": args.approval_sha256}
    if approval["decision"] == "decline":
        require(approval["patch_sha256"] is None and approval["paths"] == [] and args.patch is None,
                "documentation_approval", "A decline names no patch.")
        proposal.update(state="declined", decision=bound)
        released = _release(cp, proposal)
        cp.save()
        return {"status": "documentation_proposal_declined", "proposal": args.proposal, "released": released}
    patch = file_bytes(Path(args.patch), limit=PATCH_LIMIT) if args.patch else _proposal_patch(proposal)
    require(digest(patch) == approval["patch_sha256"], "documentation_approval",
            "The approval names other patch bytes.")
    branch, head = repo.head()
    paths, entries = _patched(cp, head, patch)
    require(paths == sorted(approval["paths"]), "documentation_approval",
            "The approval must name exactly the paths the patch changes.", paths=paths)
    require(_clean(repo, head, paths), "proposal_paths_changed",
            "A proposal path has an uncommitted change. Preserve it and resolve it first.")
    applied = repo.run("apply", "--whitespace=nowarn", "-", data=patch)
    require(applied.returncode == 0, "proposal_patch", "Git could not apply the approved patch to the working tree.")
    selection = {"branch": branch, "head": head, "entries": [
        {"path": p, "from": "worktree", "sha256": digest(repo.blob(entries.get(p))), "mode": _mode(entries.get(p))}
        for p in paths]}
    require(all(_worktree(repo, e["path"]) == e["sha256"] for e in selection["entries"]), "proposal_patch",
            "The working tree differs from the approved patch result.")
    proposal.update(state="approved", decision=bound, patch_sha256=approval["patch_sha256"], applied=selection)
    released = _release(cp, proposal)
    cp.save()
    return {"status": "documentation_proposal_approved", "proposal": args.proposal, "selection": selection,
            "message": f"Apply documentation proposal {args.proposal.split(':', 1)[1]}", "released": released}


def prepared_view(proposal):
    prepared = proposal.get("prepared")
    return {k: prepared[k] for k in ("worktree", "branch")} if prepared and "released" not in prepared else None


def proposals_view(state):
    return [{"id": key, **{k: v for k, v in p.items() if k in ("source", "kind", "paths", "summary", "file")},
             "prepared": prepared_view(p)} for key, p in sorted(state["proposals"].items()) if p["state"] == "open"]


def approved_view(repo, state):
    """Approved proposals whose applied bytes are not yet committed on the current branch."""
    _, head = repo.head()
    pending = []
    for key, p in sorted(state["proposals"].items()):
        if p["state"] != "approved":
            continue
        entries = p["applied"]["entries"]
        committed = repo.tree_entries(head, [e["path"] for e in entries])
        if any(digest(repo.blob(committed.get(e["path"]))) != e["sha256"] for e in entries):
            pending.append({"id": key, "selection": p["applied"]})
    return pending
