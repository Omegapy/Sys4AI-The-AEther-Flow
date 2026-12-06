"""Register approved research and recover exact sources already in Git history."""
from __future__ import annotations

from contextlib import nullcontext
import os
import re

from project_commit_article import (accepted_article, article_for_handoff, freeze_task_origins, read_article_task,
                                    read_record, result_ids, verified_result_inspection, verified_results,
                                    verify_accepted_article, verify_article_source, VERSIONED_DELIVERY_FILE)
from project_commit_git import Hold, ScopedCheckpoint, decode_json, digest, encode, file_bytes, load_json, path_name, require, safe_file


ITEM_PATH = re.compile(r"(Research/Problems/[a-z0-9][a-z0-9-]{0,79})/(.+)")
PROOF_FILE = re.compile(r"publication-handoff(?:-[a-z0-9-]{1,80})?\.json")
ARTICLE_SHAPED = (".typ", ".pdf", "research-manifest.json", "results.json")
MAX_RECORD = 32_000_000


def route(accepted):
    if "route" in accepted:
        return accepted["route"]
    return "native-v2" if isinstance(accepted["scientific_acceptance"], str) else "native-v3"


def relative_ref(repo, name):
    path = path_name(name)
    return {"path": path, "sha256": digest(file_bytes(safe_file(repo.root, path), limit=MAX_RECORD))}


def committed_record(repo, source, path):
    entry = repo.tree_entries(source, [path]).get(path)
    if not entry:
        return None
    require(entry.mode in {"100644", "100755"}, "research_evidence_path", "Select an ordinary research evidence file.",
            path=path)
    raw = repo.blob(entry, limit=MAX_RECORD)
    value = decode_json(raw)
    require(isinstance(value, dict), "research_evidence_record", "The selected research evidence must be a JSON object.",
            path=path)
    return {"path": path, "sha256": digest(raw)}, value


def accepts_tree(repo, source, accepted):
    files = {ref["path"]: ref["sha256"] for ref in accepted["files"]}
    entries = repo.tree_entries(source, list(files))
    return set(entries) == set(files) and all(
        entry.mode in {"100644", "100755"} and digest(repo.blob(entry, limit=MAX_RECORD)) == files[path]
        for path, entry in entries.items()
    )


def commits_touching(cp, paths, *, tip=None):
    head = tip if tip is not None else cp.repo.head()[1]
    commits = cp.repo.line("log", "--full-history", "-m", "--format=%H",
                           f"{cp.state['baseline']}..{head}", "--", *paths).splitlines()
    return dict.fromkeys(commits)


def find_source(cp, accepted, *, tip=None):
    for source in commits_touching(cp, [ref["path"] for ref in accepted["files"]], tip=tip):
        if accepts_tree(cp.repo, source, accepted):
            return source
    return None


def superseded_here(cp, row, head):
    successor = row.get("superseded_by")
    return bool(successor and cp.repo.ancestor(successor["source"], head)
                and not accepts_tree(cp.repo, head, row["accepted"]))


def retire_replaced_reviews(cp, successor):
    if "review_id" not in successor or not successor["source"]:
        return False
    _, head = cp.repo.head()
    accepted = successor["accepted"]
    current = None
    changed = False
    for prior in cp.state["articles"].values():
        review_id = prior.get("review_id")
        if (not review_id or prior is successor
                or (prior["worktree"], prior["branch"]) != (successor["worktree"], successor["branch"])
                or item_identity(prior["accepted"]["handoff"]) != item_identity(accepted["handoff"])
                or superseded_here(cp, prior, head)):
            continue
        review = cp.state["reviews"].get(review_id, {})
        publication = review.get("article_publication", {})
        if (review.get("completion") or (publication.get("state") == "due" and publication.get("intent"))
                or publication.get("git", {}).get("state") in {"pending", "held"}
                or any(action["status"] == "started" for action in review.get("actions", {}).values())):
            continue
        if prior["source"] and (prior["source"] == successor["source"]
                                or not cp.repo.ancestor(prior["source"], successor["source"])):
            continue
        if current is None:
            current = accepts_tree(cp.repo, head, accepted)
        if current and not accepts_tree(cp.repo, head, prior["accepted"]):
            prior["superseded_by"] = {"review_id": successor["review_id"], "source": successor["source"]}
            changed = True
    return changed


def register(cp, handoff, *, source_ref=None, admission=nullcontext, persist=True):
    require(isinstance(handoff, dict), "research_handoff", "Supply the exact accepted research handoff object.")
    key = digest(encode(handoff))
    row = article_for_handoff(cp, handoff, key)
    branch, _ = cp.repo.head()
    if row:
        require((row["worktree"], row["branch"]) == (cp.worktree_key, branch),
                "research_other_branch", "Continue this exact publication from its original worktree and branch.")
    if row and row["source"]:
        require(source_ref is None or source_ref == row.get("source_ref"),
                "research_source_ref_changed", "Reuse the research handoff's original committed source selection.")
        verify_article_source(cp, row)
        verify_accepted_article(cp, row, reopen_delivery=False)
        with admission():
            if retire_replaced_reviews(cp, row) and persist:
                cp.save()
        return registration_status(row)
    accepted = accepted_article(cp, row["accepted"]["handoff"] if row else handoff,
                                reopen_delivery=False, origins=row.get("task_origins") if row else None)
    if row:
        require(row["accepted"] == accepted, "research_stale", "The exact research evidence changed after intake.")
    tip = None
    if source_ref is not None:
        require(row is None or "review_id" in row, "research_source_ref",
                "Use a research registration for local publication from a tracking ref.")
        tip = cp.repo.tracking_tip(source_ref)
        require(cp.repo.ancestor(cp.state["baseline"], tip), "baseline_unreachable",
                "The selected tracking ref must contain the approved rollout baseline.")
    source = find_source(cp, accepted, tip=tip)
    require(source_ref is None or source is not None, "research_source_unavailable",
            "The selected tracking ref has no commit containing the exact accepted research files.", ref=source_ref)
    new = row is None
    if new:
        # Every first intake retains the existing fresh native delivery gate.
        # The structural read above identifies the exact affected Git source
        # before this gate, so a held owner check stays attributable to it.
        try:
            authoritative = accepted_article(cp, handoff)
        except Hold as exc:
            if source:
                exc.result["source"] = source
            raise
        require(authoritative == accepted, "research_stale", "The accepted research changed during owner validation.")
        row = {"worktree": cp.worktree_key, "branch": branch, "accepted": accepted, "source": None,
               "review_id": "research-" + key, "task_origins": freeze_task_origins(cp.repo, handoff)}
        if "delivery" in handoff and not accepted.get("finding_ids"):
            receipt = read_record(cp.repo, handoff["delivery"])
            row["finding_ids"] = result_ids(cp.repo, receipt["results"], accepted["article_id"])
    with admission():
        if isinstance(cp, ScopedCheckpoint):
            cp.rejoin()
        if new:
            cp.state.setdefault("articles", {})[key] = row
        if source and "review_id" in row:
            row.update(source=source, parents=cp.repo.commit_info(source)["parents"])
            if source_ref is not None:
                row["source_ref"] = source_ref
            retire_replaced_reviews(cp, row)
        if persist:
            cp.save()
    return registration_status(row)


def registration_status(row):
    reply = {"status": "registered", "article_id": row["accepted"]["article_id"], "source": row["source"],
             "route": route(row["accepted"]), "review_id": row.get("review_id", row["source"])}
    if row["source"] is None:
        reply.update(status="awaiting_source_commit", code="research_source_uncommitted",
                     message="Select the accepted source bytes in a normal project commit.")
    return reply


def register_explicit(cp, args, *, admission=nullcontext, handoff=None):
    branch, head = cp.repo.head()
    baseline = cp.repo.oid(args.baseline)
    require(cp.repo.ancestor(baseline, head) and cp.state["baseline"] in (None, baseline),
            "baseline_unreachable", "Select the reachable authorized rollout baseline.")
    previous = cp.state["worktrees"].get(cp.worktree_key)
    require(not previous or previous["branch"] == branch, "branch_changed",
            "Reopen the original selected worktree branch.")
    require(cp.state["git_transaction"] is None, "git_transaction_pending",
            "Reconcile the pending Git transaction before registering research.")
    cp.state["baseline"] = baseline
    cp.state["worktrees"].setdefault(cp.worktree_key,
                                   {"branch": branch, "mode": "local", "replay": None, "destination": None})
    if handoff is None:
        handoff = load_json(safe_file(cp.repo.root, args.handoff))
    return register(cp, handoff, source_ref=args.source_ref, admission=admission)


def article_candidate(cp, root, receipt_pair):
    evidence, value = receipt_pair
    repo = cp.repo
    identity = root.split("/")[-1]
    if value.get("schema_version") == 3 and value.get("kind") == "research_manifest":
        document = next((d for d in value.get("documents", []) if d.get("document_id") == identity), {})
        require(document.get("channel") == "accepted_result", "research_approval",
                "The current edition is awaiting scientific and final delivery approval.")
        return {"schema_version": 1, "project_id": cp.project, "article_id": identity,
                "task": relative_ref(repo, value["owner"]["binding"]["task_path"]), "delivery": evidence,
                "primary_sources": [document["entrypoint"], value["results"]]}
    require(value.get("kind") == "qualified_local_research_delivery"
            and value.get("status") == "accepted_local_research_draft",
            "research_approval", "The article is awaiting a qualified final delivery receipt.")
    if VERSIONED_DELIVERY_FILE.fullmatch(evidence["path"][len(root) + 1:]):
        raise Hold("research_separate_science_owner",
                   "Register the exact separate scientific Task and any required independent editorial review.",
                   path=evidence["path"])
    return {"schema_version": 1, "project_id": cp.project, "article_id": identity,
            "task": relative_ref(repo, value["binding"]["task_path"]), "delivery": evidence,
            "primary_sources": [value["entrypoint"], value["results"]]}


def item_identity(handoff):
    return handoff.get("article_id"), handoff.get("finding_id")


def selected_article(cp, root, pair):
    exact_delivery, _ = pair
    identity = root.split("/")[-1]
    for row in cp.state.get("articles", {}).values():
        prior = row["accepted"]["handoff"]
        if prior.get("delivery") == exact_delivery and prior["article_id"] == identity:
            return prior
    return article_candidate(cp, root, pair)


def standalone_candidate(cp, head, root):
    manifest = committed_record(cp.repo, head, root + "/research-manifest.json")
    require(manifest, "research_approval", "Register the standalone finding and exact approving Task.")
    task_ref = relative_ref(cp.repo, manifest[1]["owner"]["binding"]["task_path"])
    task = read_article_task(cp.repo, task_ref, None)
    orchestra = task["orchestration"]
    finding = relative_ref(cp.repo, root + "/scientific-finding.md")
    results = [result for result in verified_results(orchestra, current=True) if finding in result["changes"]]
    require(len(results) == 1, "research_approval", "The standalone finding needs its exact verified scientific result.")
    result = results[0]
    inspection = verified_result_inspection(orchestra, result)
    require(inspection, "research_approval", "The standalone result has no exact owner approval inspection.")
    return {"schema_version": 1, "kind": "scientific-finding", "project_id": cp.project,
            "article_id": root.split("/")[-1], "finding_id": root.split("/")[-1],
            "task": task_ref, "result_id": result["result_id"], "approval": inspection[0],
            "primary_sources": [finding]}


def selected_paths(cp, selection):
    selected = {path_name(entry["path"]) for entry in selection["entries"]} if selection is not None else set()
    if selection is not None and cp.run_binding()["mode"] != "push":
        return selected
    _, head = cp.repo.head()
    raw = cp.repo.git("diff", "--name-only", "-z", "--no-renames", cp.state["baseline"], head,
                      "--", "Research/Problems/")
    # Use the reachable reviewed window. The eventual push independently
    # observes its destination and intersects holds with the exact outgoing range.
    return selected | {os.fsdecode(path) for path in raw.split(b"\0") if path}


def intake_result(cp, item, action, *, related_sources=(), persist=True):
    try:
        result = register(cp, action(), persist=persist)
        if result["status"] != "registered":
            result["related_sources"] = list(related_sources)
        return {"item": item, **result}
    except (Hold, OSError, KeyError, AttributeError, TypeError, ValueError) as exc:
        return held_result(item, exc, related_sources)


def held_result(item, exc, related_sources):
    if isinstance(exc, Hold):
        result = exc.result
    else:
        result = {"status": "pending", "code": "research_evidence_unavailable",
                  "message": "The selected item requires current exact research owner evidence.",
                  "error_type": type(exc).__name__}
    return {"item": item, "related_sources": list(related_sources), **result}


def registered_standalone_archive(cp, known, root, head, current_tree, selected):
    current = {path: entry for path, entry in current_tree.items() if path.endswith(ARTICLE_SHAPED)}
    ordinary = selected <= current.keys() and all(entry.mode in {"100644", "100755"} for entry in current.values())
    deleted = set()
    for row in known:
        accepted = row["accepted"]
        if (not row["source"] or not row.get("review_id") or accepted.get("route") != "standalone-v1"
                or accepted["scope"] != root + "/" or accepted["handoff"]["project_id"] != cp.project):
            continue
        try:
            if not cp.repo.ancestor(row["source"], head):
                continue
            verify_article_source(cp, row)
            archive = {path: entry for path, entry in cp.repo.tree_entries(row["source"], [root]).items()
                       if path.endswith(ARTICLE_SHAPED)}
            if ordinary and archive == current and accepts_tree(cp.repo, head, accepted):
                return True, set()
        except (Hold, OSError, KeyError, TypeError, ValueError):
            # The registration reopening below still reports its actual owner result.
            continue
        deleted.update(archive.keys() - current.keys())
    return False, deleted


def catch_up(cp, selection, *, persist_registrations=True):
    branch, head = cp.repo.head()
    known = [row for row in cp.state.get("articles", {}).values()
             if "review_id" in row and (row["worktree"], row["branch"]) == (cp.worktree_key, branch)]
    requested = {entry["path"] for entry in selection["entries"]} if selection is not None else None
    selected_roots = {match[1] for path in requested if (match := ITEM_PATH.fullmatch(path))} if requested is not None else None
    grouped = {}
    for path in selected_paths(cp, selection):
        match = ITEM_PATH.fullmatch(path)
        if match:
            grouped.setdefault(match[1], set()).add(match[2])
    results = []
    prior_markers = {}
    for root, paths in sorted(grouped.items()):
        identity = root.rsplit("/", 1)[-1]
        explicit_deliveries = set()
        explicit_current_standalone = False
        tree = cp.repo.tree_entries(head, [root])
        markers = [name for name in tree if PROOF_FILE.fullmatch(name[len(root) + 1:])]
        default_source = root + "/scientific-finding.md"
        default_sha = digest(cp.repo.blob(tree.get(default_source), limit=MAX_RECORD))
        accepted_default = {"path": default_source, "sha256": default_sha}
        standalone_registered = any(
            row["accepted"].get("route") == "standalone-v1"
            and accepted_default in row["accepted"]["primary_sources"] for row in known)
        awaiting_source = any(not row["source"] and row["accepted"]["scope"] == root + "/" for row in known)
        for name in sorted(markers):

            def selected_handoff():
                pair = committed_record(cp.repo, head, name)
                require(pair, "research_handoff_missing", "Restore the selected exact research handoff.", path=name)
                handoff = pair[1]
                require(all(ref["path"].startswith(root + "/") for ref in handoff["primary_sources"]),
                        "research_handoff_scope", "Select a handoff for this research folder.", path=name)
                original = cp.state.get("articles", {}).get(digest(encode(handoff)))
                if original:
                    prior_markers[name] = original
                if "delivery" in handoff:
                    explicit_deliveries.add(encode(handoff["delivery"]))
                return handoff

            item = intake_result(cp, name, selected_handoff, related_sources=commits_touching(cp, [name]),
                                 persist=persist_registrations)
            if item["status"] == "registered" and item["route"] == "standalone-v1":
                explicit_current_standalone = explicit_current_standalone or any(
                    row.get("review_id") == item["review_id"]
                    and item_identity(row["accepted"]["handoff"]) == (identity, identity)
                    and accepted_default in row["accepted"]["primary_sources"] for row in cp.state["articles"].values())
            results.append(item)

        related = commits_touching(cp, [root + "/" + path for path in sorted(paths)])
        has_article = False
        canonical = ("research-manifest-v3.json", "migration-v2/research-manifest-v3.json", "delivery.json")
        versioned = sorted(path for path in paths if VERSIONED_DELIVERY_FILE.fullmatch(path))
        preferred = next((name for name in canonical if root + "/" + name in tree), None)
        for name in [*([preferred] if preferred else []), *versioned]:
            try:
                pair = committed_record(cp.repo, head, root + "/" + name)
            except (Hold, ValueError, OSError) as exc:
                has_article = True
                results.append(held_result(root + "/" + name, exc, related))
                continue
            if pair:
                has_article = True
                if encode(pair[0]) not in explicit_deliveries:
                    results.append(intake_result(cp, root + "/" + name,
                                                 lambda: selected_article(cp, root, pair),
                                                 related_sources=related, persist=persist_registrations))
        has_default_owner = root + "/research-manifest.json" in tree
        if "scientific-finding.md" in paths and (has_default_owner or not (explicit_current_standalone or standalone_registered)):
            results.append(intake_result(cp, default_source,
                                         lambda: standalone_candidate(cp, head, root), related_sources=related,
                                         persist=persist_registrations))
        if not has_article and not markers and not awaiting_source and "scientific-finding.md" not in paths:
            article_paths = {root + "/" + path for path in paths if path.endswith(ARTICLE_SHAPED)}
            if article_paths:
                archived, deleted = registered_standalone_archive(cp, known, root, head, tree, article_paths)
                if not archived:
                    # A later deletion can be absent from the net baseline-to-HEAD diff.
                    if missing_from_diff := deleted - {root + "/" + path for path in paths}:
                        related.update(commits_touching(cp, sorted(missing_from_diff)))
                    results.append({"item": root, "status": "pending", "code": "research_approval",
                                    "related_sources": list(related),
                                    "message": "The selected research awaits scientific approval and final article delivery evidence."})

    # Reopen a registered handoff in the selected scope and attach its source
    # if the owner registered before committing the accepted version.
    for row in known:
        scope = row["accepted"]["scope"].rstrip("/")
        if (scope in grouped and not superseded_here(cp, row, head)
                and (not row["source"] or accepts_tree(cp.repo, head, row["accepted"])) and not any(
                existing.get("review_id") == row["review_id"] for existing in results)):
            related = [row["source"]] if row["source"] else commits_touching(
                cp, [scope + "/" + path for path in sorted(grouped[scope])])
            result = intake_result(cp, scope, lambda: row["accepted"]["handoff"], related_sources=related,
                                   persist=persist_registrations)
            result["review_id"] = row["review_id"]
            results.append(result)
    unique = []
    seen = set()
    for result in results:
        original = prior_markers.get(result["item"])
        if original and (requested is None or result["item"] not in requested) and superseded_here(cp, original, head):
            continue
        scope = "/".join(result["item"].split("/")[:3])
        result["selected"] = selected_roots is None or scope in selected_roots
        key = (result.get("review_id", result["item"]), result["status"])
        if key not in seen:
            seen.add(key)
            unique.append(result)
    cp.run_binding()["research_intake"] = unique
    cp.save()
