"""Coordinate scoped project commits and source-bound knowledge review."""
from __future__ import annotations

import argparse
from contextlib import nullcontext
import json
import os
from pathlib import Path
import re
import sys
import uuid

from project_commit_git import (
    Checkpoint, Hold, Repository, SHA256, decode_json, digest, encode, file_bytes, load_json, path_name, require, safe_file,
)
import project_commit_lean as lean
import project_commit_receipts as receipts


HISTORICAL_SHEAR = "1f444460099ccaa234c45f739df6d6a2e3748886"
ROLE_FILES = ("Roles/knowledge-curator/AGENTS.md", "Roles/knowledge-curator/ROLE.md")
CONTEXT_FILES = (*ROLE_FILES, "Policies/agent-markdown.md", "Policies/physics-research.md",
                 "Policies/physics-publication.md")
SUBJECT_ID = re.compile(r"[a-z0-9][a-z0-9-]{0,79}")
ACTOR = re.compile(r"/root(?:/[a-z0-9_]+)+")


def text_value(value, field, maximum=4000):
    require(isinstance(value, str) and 0 < len(value.strip()) <= maximum and "\0" not in value,
            "invalid_input", "Provide a bounded nonempty string.", field=field)
    return value


def hash_value(value, field, *, allow_none=False):
    require((allow_none and value is None) or isinstance(value, str) and SHA256.fullmatch(value),
            "invalid_input", "Provide an exact SHA-256 value.", field=field)
    return value


def resolve_destination(repo, name, ref):
    require(isinstance(name, str) and re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._/-]*", name),
            "invalid_remote", "Select one named configured remote.")
    require(isinstance(ref, str) and ref.startswith("refs/heads/")
            and repo.run("check-ref-format", ref).returncode == 0,
            "invalid_remote_ref", "Select the exact destination branch ref.")
    mirror = repo.run("config", "--get", "--bool", f"remote.{name}.mirror")
    require(mirror.returncode == 1 or mirror.returncode == 0 and mirror.stdout.strip() == b"false",
            "remote_mirror", "Select a remote without mirror push enabled.")
    raw = repo.line("remote", "get-url", "--push", "--all", name).splitlines()
    require(len(raw) == 1 and raw[0] and not raw[0].startswith("-"),
            "ambiguous_remote", "The selected remote must have one exact push endpoint.")
    return {"remote": name, "ref": ref, "endpoint_sha256": digest(os.fsencode(raw[0]))}, raw[0]


def observe_destination(repo, endpoint, ref):
    observed_url = repo.line("ls-remote", "--get-url", "--", endpoint, timeout=20)
    require(observed_url == endpoint, "remote_rewrite", "The resolved push endpoint would be redirected again.")
    raw = repo.line("ls-remote", "--refs", "--", endpoint, ref, timeout=45)
    if not raw:
        return None
    rows = raw.splitlines()
    require(len(rows) == 1 and rows[0].split("\t")[1:] == [ref],
            "remote_readback", "The selected destination ref could not be identified uniquely.")
    return repo.oid(rows[0].split("\t")[0])


def config_values(repo, key, *location):
    result = repo.run("config", "--null", *location, "--get-all", key)
    require(result.returncode in {0, 1}, "remote_config_unavailable",
            "The selected Git transport configuration could not be read.", setting=key)
    return tuple(os.fsdecode(value) for value in result.stdout.split(b"\0")[:-1])


def lfs_config_values(repo, key):
    path = safe_file(repo.root, ".lfsconfig")
    if path.is_file():
        return config_values(repo, key, "--no-includes", "--file", str(path))
    for blob in (":.lfsconfig", "HEAD:.lfsconfig"):
        if repo.run("cat-file", "-e", blob).returncode == 0:
            return config_values(repo, key, "--no-includes", "--blob", blob)
    return ()


def push_remote(repo, name, endpoint):
    # An explicit pushurl on a named remote suppresses pushInsteadOf. Passing
    # the already selected endpoint as a literal can trigger a second rewrite.
    alias = "sys4ai-project-commit-" + uuid.uuid4().hex
    prefix = f"remote.{alias}."
    configuration = [(prefix + "url", endpoint), (prefix + "pushurl", endpoint)]
    for setting in ("receivepack", "proxy", "proxyAuthMethod", "lfsurl", "lfspushurl"):
        key = f"remote.{name}.{setting}"
        values = config_values(repo, key)
        if setting == "lfsurl" and not values:
            values = lfs_config_values(repo, key)
        configuration.extend((prefix + setting, value) for value in values)
    return alias, configuration


def valid_followup(cp, source):
    from project_commit_proof import verify_followup
    from project_commit_documentation_followup import verify_documentation_followup
    return verify_followup(cp.repo, cp.project, source) or verify_documentation_followup(cp.repo, cp.project, source)


def source_complete(cp, source, head):
    row = cp.state["reviews"].get(source)
    result = row.get("completion") if row else None
    if not result:
        return False
    followup = result["followup"]
    return followup is None or valid_followup(cp, followup) and cp.repo.ancestor(followup, head)


def queued(cp):
    binding = cp.run_binding()
    _, head = cp.repo.head()
    cutoff = cp.state["baseline"]
    require(cp.repo.ancestor(cutoff, head), "baseline_unreachable",
            "The recorded rollout baseline is outside the current branch history.", baseline=cutoff, head=head)
    commits = cp.repo.descendants(cutoff, head)
    if binding.get("replay"):
        replay = binding["replay"]
        require(cp.repo.ancestor(replay, head), "historical_source_unreachable",
                "The selected historical source is outside the current branch history.", source=replay)
        if replay not in commits:
            commits.insert(0, replay)
    ordinary = [commit for commit in commits if not valid_followup(cp, commit)]
    return [*ordinary, *(row["review_id"] for row in research_rows(cp))]


def research_rows(cp):
    from project_commit_research import superseded_here

    branch = cp.run_binding()["branch"]
    _, head = cp.repo.head()
    return [row for row in cp.state.get("articles", {}).values()
            if "review_id" in row and row["source"] and row["worktree"] == cp.worktree_key and row["branch"] == branch
            and not superseded_here(cp, row, head)]


def context_files(repo):
    return {relative: digest(file_bytes(safe_file(repo.root, relative), limit=500_000))
            for relative in CONTEXT_FILES}


def frozen_packet(cp, source):
    from project_commit_article import article_for_source, verify_accepted_article, verify_article_source

    repo = cp.repo
    binding = cp.run_binding()
    article = article_for_source(cp, source)
    commit = article["source"] if article else source
    info = repo.commit_info(commit)
    differences = [{"parent": parent, "changes": repo.diff(parent, commit)}
                   for parent in info["parents"] or [None]]
    scoped = article and "review_id" in article
    if scoped:
        accepted_paths = {ref["path"] for ref in article["accepted"]["files"]}
        for difference in differences:
            difference["changes"] = [row for row in difference["changes"] if row["path"] in accepted_paths]
    paths = sorted({row["path"] for difference in differences for row in difference["changes"]})
    packet = {"schema_version": 1, "project_id": cp.project, "branch": binding["branch"],
              "worktree": cp.worktree_key, "baseline": cp.state["baseline"],
              **info, "differences": differences, "paths": paths, "context_files": context_files(repo)}
    if article:
        verify_article_source(cp, article)
        packet["article"] = verify_accepted_article(cp, article, reopen_delivery=False)
        if scoped:
            packet["review_id"] = source
            if "source_ref" in article:
                packet["source_ref"] = article["source_ref"]
            if article.get("finding_ids"):
                packet["article"] = {**packet["article"], "finding_ids": article["finding_ids"]}
    return packet


def review_row(cp, source):
    from project_commit_article import article_for_source, verify_article_source

    article = article_for_source(cp, source)
    if article:
        verify_article_source(cp, article)
    else:
        cp.repo.oid(source)
        require(source in queued(cp), "source_not_selected", "The source commit is outside the selected review queue.", source=source)
    row = cp.state["reviews"].get(source)
    require(row and row["packet"]["worktree"] == cp.worktree_key,
            "review_missing", "Reserve this source's review in the current worktree first.", source=source)
    return row


def verified_packet(cp, row):
    packet = row["packet"]
    require(digest(encode(packet)) == row["packet_sha256"] and frozen_packet(cp, packet.get("review_id", packet["source"])) == packet,
            "review_stale", "The selected committed packet or role/policy inputs changed.", source=packet["source"])
    return packet


def begin(cp, args, *, admission=nullcontext, selected=None):
    repo = cp.repo
    branch, parent = repo.head()
    repo.oid(args.baseline)
    require(repo.ancestor(args.baseline, parent), "baseline_unreachable",
            "Select the approved reachable rollout baseline.", baseline=args.baseline, head=parent)
    initial = cp.state["baseline"]
    require(initial in (None, args.baseline), "baseline_changed",
            "An existing checkpoint already binds the rollout baseline.", baseline=initial)
    require((args.mode == "push") == bool(args.remote and args.ref)
            and (args.mode == "push" or not (args.remote or args.ref)),
            "push_selection", "The push invocation requires an explicit remote and ref.")
    require(bool(args.selection) == bool(args.message), "invalid_selection",
            "An exact selection and its approved commit message are supplied together.")
    with admission():
        return begin_selected(cp, args, branch, parent, selected)


def begin_selected(cp, args, branch, parent, selected):
    repo = cp.repo
    replay = HISTORICAL_SHEAR if args.replay else None
    previous = cp.state["worktrees"].get(cp.worktree_key)
    transaction = cp.state["git_transaction"]
    if transaction is not None:
        require(previous and previous["branch"] == branch,
                "git_transaction_pending", "Resume the recorded Git operation on its original worktree branch.")
        result = cp.resume_commit()
        cp.finish_commit(result)
        branch, parent = repo.head()
    else:
        result = None
    selection = existing = None
    lean_scope = None
    if args.selection:
        selection = selected if selected is not None else load_json(Path(args.selection))
        require(isinstance(selection.get("entries"), list) and all(isinstance(e, dict) for e in selection["entries"]),
                "invalid_selection", "The selection requires a list of exact file entries.")
        text_value(args.message, "message", 100_000)
        request = digest(encode({"selection": selection, "message": args.message}))
        existing = next((item for item in cp.state["published_git"]
                         if item["kind"] == "source" and item["request"] == request
                         and item["branch"] == branch and repo.ancestor(item["source"], parent)), None)
        lean_scope = selection.get("lean_scope")
        require(lean_scope in (None, "project"), "invalid_selection", "Select a supported Lean coverage scope.")
        if lean_scope and existing is None:
            lean.verify_selection(repo, branch, parent, selection)
    elif cp.goal_intent is None and previous and previous["branch"] == branch:
        lean_scope = previous.get("lean_scope")
    if previous and previous["branch"] == branch and previous.get("replay"):
        prior = cp.state["reviews"].get(previous["replay"], {})
        if not prior.get("completion"):
            replay = previous["replay"]
    if replay:
        require(repo.ancestor(replay, parent), "historical_source_unreachable",
                "The exact historical shear commit is outside this branch.", source=replay)
    destination = resolve_destination(repo, args.remote, args.ref)[0] if args.mode == "push" else None
    binding = {"branch": branch, "mode": args.mode, "replay": replay, "destination": destination}
    if lean_scope:
        binding["lean_scope"] = lean_scope
    if previous and previous.get("destination") == destination and previous["branch"] == branch and previous.get("last_push"):
        binding["last_push"] = previous["last_push"]
    no_source_selection = selection is None or (lean_scope and not selection["entries"])
    reuse_for_goal = cp.goal_intent is not None and no_source_selection
    if reuse_for_goal:
        binding["goal_begin"] = {"goal_intent": cp.goal_intent, "head": parent}
    cp.state["baseline"] = args.baseline
    cp.state["worktrees"][cp.worktree_key] = binding
    if not reuse_for_goal:
        cp.save()
    if selection is not None:
        if existing is None and (selection["entries"] or not lean_scope):
            existing = cp.commit(selection, args.message, kind="source")
            if existing is not None:
                cp.finish_commit(existing)
        result = existing or result
    if lean_scope and no_source_selection:
        lean.verify_committed(repo, repo.head()[1])
    if no_source_selection:
        selection = None
    from project_commit_research import catch_up
    # Save a delegated reuse binding and its complete intake together.
    catch_up(cp, selection, persist_registrations=not reuse_for_goal)
    if lean_scope and not no_source_selection:
        lean.verify_committed(repo, repo.head()[1])
    return {"status": "ready", "source_commit": result, "binding": binding, **overview(cp)}


def retire_stale(cp, selected, row):
    """Drop an undecided reservation whose committed packet or role/policy inputs changed.

    A decision binds the exact frozen inputs, so a stale reservation can never record one. Its
    source is reserved again under the current inputs; the old token no longer leases, so the old
    reviewer's result cannot be accepted.
    """
    try:
        verified_packet(cp, row)
        return row
    except Hold as error:
        if error.result.get("code") != "review_stale":
            raise
    cp.state.setdefault("retired_reviews", []).append({
        "source": selected, "token": row["token"], "packet_sha256": row["packet_sha256"],
        "actor": row["native"]["actor"] if row["native"] else None, "reason": "review_stale"})
    del cp.state["reviews"][selected]
    cp.save()
    return None


def next_review(cp, source=None):
    from project_commit_article import article_for_source, verify_article_source

    if source is not None:
        article = article_for_source(cp, source)
        require(article, "article_source_not_selected", "Select an exact accepted article source commit.")
        verify_article_source(cp, article)
    for selected in [source] if source is not None else queued(cp):
        row = cp.state["reviews"].get(selected)
        if row and row.get("decision"):
            if source is not None:
                verified_packet(cp, row)
                return {**source_status(row), "status": "review_recorded", "packet": row["packet"],
                        "token": row["token"], "decision_sha256": row["decision_sha256"]}
            continue
        if row:
            row = retire_stale(cp, selected, row)
        if not row:
            packet = frozen_packet(cp, selected)
            row = {"packet": packet, "packet_sha256": digest(encode(packet)), "token": uuid.uuid4().hex,
                   "native": None, "decision": None, "actions": {}, "completion": None}
            cp.state["reviews"][selected] = row
            cp.save()
        verified_packet(cp, row)
        return {"status": "review_running" if row["native"] else "review_reserved",
                **{k: row[k] for k in ("packet", "packet_sha256", "token", "native")}}
    return {"status": "no_review_needed", **overview(cp)}


def native_file(path, tool):
    return native_value(load_json(Path(path)), tool)


def native_value(value, tool):
    require(value.get("tool") == tool and isinstance(value.get("result"), dict),
            "native_receipt", "Record the actual native tool result for this handoff.", expected_tool=tool)
    return value


def same_runtime(launch, value):
    """Codex receipts carry no runtime; a Claude Code receipt must follow a Claude Code launch."""
    require(launch.get("runtime") == value.get("runtime"), "receipt_runtime",
            "The completion receipt's runtime differs from the recorded launch.")


def review_lease(cp, args):
    row = review_row(cp, args.source)
    verified_packet(cp, row)
    require(row["token"] == args.token, "review_lease", "The supplied token does not select the current review.")
    return row


def reviewer_start(cp, args):
    row = review_lease(cp, args)
    launch = load_json(Path(args.receipt))
    if "runtime" in launch:
        actor = receipts.launch_actor(launch, args.token)
    else:
        launch = native_value(launch, "collaboration.spawn_agent")
        actor = launch["result"].get("task_name")
    require(isinstance(actor, str) and ACTOR.fullmatch(actor) and actor.rsplit("/", 1)[-1] == f"knowledge_{args.token}",
            "native_receipt", "The actual launch must use the reserved knowledge reviewer task name.",
            expected_name=f"knowledge_{args.token}")
    reads = load_json(Path(args.role_reads))
    expected = {p: row["packet"]["context_files"][p] for p in ROLE_FILES}
    require(reads == {"actor": actor, "role_files": expected}, "role_reads",
            "Record the reviewer's actual reads of both frozen role files.")
    observed = {"actor": actor, "launch": launch, "role_reads": reads}
    require(row["native"] in (None, observed), "review_assigned",
            "The reservation already has a different actual native receipt.")
    row["native"] = observed
    cp.save()
    packet = row["packet"]
    return {"status": "review_running", "source": packet["source"], "actor": actor,
            **({"review_id": packet["review_id"]} if "review_id" in packet else {})}


def evidence(cp, packet, ref):
    require(isinstance(ref, dict) and set(ref) == {"revision", "path", "sha256", "locator"},
            "review_evidence", "Supply the exact committed revision, path, SHA-256, and line locator.")
    revision = cp.repo.oid(ref["revision"])
    require(revision in {packet["source"], *packet["parents"]}, "review_evidence",
            "Use the source commit or one of its bound parents.")
    path = path_name(ref["path"])
    entries = cp.repo.tree_entries(revision, [path])
    entry = entries.get(path)
    require(entry and entry.mode in {"100644", "100755"}, "review_evidence",
            "The cited committed file is missing or is not ordinary source.", path=path)
    raw = cp.repo.blob(entry)
    require(digest(raw) == hash_value(ref["sha256"], "evidence.sha256"), "review_evidence",
            "The cited revision bytes differ from the supplied SHA-256.", path=path)
    locator = text_value(ref["locator"], "evidence.locator", 300)
    line = re.fullmatch(r"lines?[: ]([1-9][0-9]*)(?:-([1-9][0-9]*))?", locator)
    if line:
        start, end = int(line[1]), int(line[2] or line[1])
        require(start <= end <= len(raw.splitlines()), "review_evidence",
                "The exact cited lines are unavailable.", path=path)
    elif locator.startswith("section:"):
        require(locator[8:].strip() and locator[8:].strip().encode() in raw, "review_evidence",
                "The exact cited section is unavailable.", path=path)
    elif locator.startswith("json:"):
        value = json.loads(raw)
        for part in locator[5:].strip("/").split("/") if locator[5:].strip("/") else []:
            part = part.replace("~1", "/").replace("~0", "~")
            value = value[int(part)] if isinstance(value, list) and part.isdecimal() else value[part]
    else:
        raise Hold("review_evidence", "Cite an exact line, section or JSON pointer.", path=path)


def decision_shape(cp, packet, decision):
    subjects = decision.get("subjects")
    article = packet.get("article")
    fields = {"source", "packet_sha256", "actor", "subjects"}
    require(set(decision) == fields | ({"findings"} if article else set())
            and isinstance(subjects, list), "review_shape", "Return the actor and individual subject decisions.")
    covered = set()
    ids = set()
    for subject in subjects:
        require(isinstance(subject, dict) and set(subject) == {"id", "scope", "paths", "evidence", "memory", "ontology", "wiki"},
                "review_shape", "Each subject requires scope, changed paths, evidence, and three dispositions.")
        sid = text_value(subject["id"], "subject.id", 80)
        require(SUBJECT_ID.fullmatch(sid) and sid not in ids, "review_shape", "Use a unique subject identifier.")
        ids.add(sid)
        text_value(subject["scope"], "subject.scope")
        paths = subject["paths"]
        require(isinstance(paths, list) and len(paths) == len(set(paths)) and paths
                and set(paths) <= set(packet["paths"]) and not (set(paths) & covered),
                "review_coverage", "Subjects must partition the exact changed paths.", subject=sid)
        covered.update(paths)
        refs = subject["evidence"]
        require(isinstance(refs, list), "review_evidence", "Supply committed evidence or identify why it is unavailable.")
        for ref in refs:
            evidence(cp, packet, ref)
        options = {"memory": {"none", "reuse", "publish", "supersede", "blocked"},
                   "ontology": {"none", "publish", "blocked"}, "wiki": {"none", "refresh", "blocked"}}
        for component, acceptable in options.items():
            value = subject[component]
            require(isinstance(value, dict) and value.get("decision") in acceptable,
                    "review_decision", "Use an explicit supported knowledge disposition.", component=component, subject=sid)
            text_value(value.get("reason"), f"{component}.reason")
        memory = subject["memory"]
        if memory["decision"] in {"publish", "supersede", "reuse"}:
            require(refs, "review_evidence", "A memory result needs exact committed evidence.", subject=sid)
        if memory["decision"] in {"reuse", "supersede"}:
            note = path_name(memory.get("note"))
            require(note.startswith("MEMORY/"), "review_memory", "Select the exact existing memory record.", subject=sid)
            hash_value(memory.get("sha256"), "memory.sha256")
        ontology = subject["ontology"]
        if article:
            require(ontology["decision"] == "none" and subject["wiki"]["decision"] == "none",
                    "article_findings", "Record article publication and rendering in per-finding decisions.")
        if ontology["decision"] == "publish":
            text_value(ontology.get("question"), "ontology.question")
            affected = ontology.get("affected_ids")
            require(isinstance(affected, list) and affected and all(isinstance(value, str) and value for value in affected)
                    and len(set(affected)) == len(affected), "review_ontology", "Select the exact affected ontology IDs.")
            source_refs = ontology.get("sources")
            require(isinstance(source_refs, list) and source_refs, "review_ontology", "Select an exact primary source.")
            for ref in source_refs:
                require(ref in refs and not ref["path"].startswith(("MEMORY/", "ONTOLOGY/WIKI/")),
                        "review_ontology", "Use an admitted primary source from the frozen evidence.")
    require(covered == set(packet["paths"]), "review_coverage", "Review all changed paths in the frozen packet.")
    if article:
        article_findings(cp, packet, decision["findings"])


def article_findings(cp, packet, findings):
    require(isinstance(findings, list) and 0 < len(findings) <= 100,
            "article_findings", "Record at least one bounded, reasoned article finding.")
    primary = {ref["path"]: ref["sha256"] for ref in packet["article"]["primary_sources"]}
    finding_ids, claimed_ids = set(), set()
    base = {"id", "decision", "reason"}
    support = {"question", "answer", "assumptions", "limits", "sources", "affected_ids", "prior"}
    for finding in findings:
        require(isinstance(finding, dict), "article_findings", "A finding must be an object.")
        identifier = text_value(finding.get("id"), "finding.id", 80)
        require(SUBJECT_ID.fullmatch(identifier) and identifier not in finding_ids,
                "article_findings", "Give each finding a distinct stable ID.")
        finding_ids.add(identifier)
        text_value(finding.get("reason"), "finding.reason")
        disposition = finding.get("decision")
        require(disposition in {"publish", "none", "blocked"}, "article_findings", "Select a supported disposition.")
        if disposition != "publish" and "review_id" not in packet:
            require(base <= set(finding) <= base | {"question", "prior"}, "article_findings",
                    "Record a precise nonpublication reason without proposed writes.")
            if "question" in finding:
                text_value(finding["question"], "finding.question")
            if "prior" in finding:
                checked_prior(finding["prior"])
            continue
        fields = set(finding)
        if disposition == "blocked":
            require(base | {"question"} <= fields <= base | support, "article_findings",
                    "Record the reader question and missing evidence for the blocked finding.")
        elif disposition == "none":
            require(fields == base | support, "article_findings",
                    "Record the scoped evidence and affected records for the nonpublication disposition.")
        else:
            require(fields == base | support | {"records"}, "article_findings",
                    "Bind the reader question, answer, scope, current source and exact graph delta.")
        check_finding_support(cp, packet, finding, primary)
        if disposition != "publish":
            continue
        question, answer = finding["question"], finding["answer"]
        refs, affected = finding["sources"], finding["affected_ids"]
        records = finding["records"]
        require(affected and not claimed_ids.intersection(affected) and isinstance(records, list)
                and all(isinstance(record, dict) for record in records)
                and [record.get("@id") for record in records] == affected,
                "article_findings", "Return one reviewed record per distinct affected ID in order.")
        claimed_ids.update(affected)
        primary_refs = [{**{k: ref[k] for k in ("path", "sha256")},
                         "locator": ref["locator"].replace(" ", ":", 1)} for ref in refs]
        require(all(isinstance(record.get("sources"), list) and record["sources"]
                    and all(ref in primary_refs for ref in record["sources"]) for record in records),
                "article_findings", "Each reviewed record needs an exact current supporting passage.")
        require(any(record.get("kind") != "relation"
                    and isinstance(record.get("definition"), str)
                    and question in record["definition"] and answer in record["definition"]
                    and all(isinstance(record.get("scope_note"), str) and text in record["scope_note"]
                            for text in [*finding["assumptions"], *finding["limits"]])
                    for record in records),
                "article_findings", "The reader's canonical entry must carry the reviewed answer and qualifications.")

    registered = packet["article"].get("finding_ids", [])
    require(not registered or finding_ids == set(registered), "research_finding_coverage",
            "Record exactly one disposition for every stable result ID in the registered research version.")


def check_finding_support(cp, packet, finding, primary):
    for name in ("question", "answer"):
        if name in finding:
            text_value(finding[name], "finding." + name)
    for name in ("assumptions", "limits"):
        if name in finding:
            values = finding[name]
            require(isinstance(values, list) and 0 < len(values) <= 40, "article_findings",
                    "Record the exact scientific assumptions and limits.", field=name)
            for value in values:
                text_value(value, "finding." + name)
    if "sources" in finding:
        refs = finding["sources"]
        require(isinstance(refs, list) and 0 < len(refs) <= 100,
                "article_findings", "Select the exact supporting primary passages.")
        for ref in refs:
            evidence(cp, packet, ref)
            require(ref["revision"] == packet["source"] and primary.get(ref["path"]) == ref["sha256"],
                    "article_findings", "A finding must cite primary bytes from this exact accepted version.")
    affected = finding.get("affected_ids", [])
    require(isinstance(affected, list) and len(affected) <= 100
            and all(isinstance(identifier, str) and identifier for identifier in affected)
            and len(set(affected)) == len(affected),
            "article_findings", "Record each affected ontology identity once.")
    require(checked_prior(finding.get("prior", [])) <= set(affected),
            "article_findings", "A prior record must be one of the affected identities.")


def checked_prior(prior):
    require(isinstance(prior, list) and len(prior) <= 100, "article_findings",
            "List exact prior identities and record digests for corrections.")
    selected = set()
    for ref in prior:
        require(isinstance(ref, dict) and set(ref) == {"id", "sha256"},
                "article_findings", "Select an exact prior ontology record identity and digest.")
        identifier = text_value(ref["id"], "finding.prior.id", 400)
        hash_value(ref["sha256"], "finding.prior.sha256")
        require(identifier not in selected, "article_findings", "Select each prior identity once.")
        selected.add(identifier)
    return selected


def record_review(cp, args):
    row = review_lease(cp, args)
    require(row["native"], "review_unstarted", "Record the actual native launch and role reads first.")
    result = load_json(Path(args.receipt))
    actor = row["native"]["actor"]
    same_runtime(row["native"]["launch"], result)
    if "runtime" in result:
        observed = [receipts.completion_observation(result, row["native"]["launch"], actor)]
    else:
        result = native_value(result, "collaboration.list_agents")
        agents = result["result"].get("agents")
        observed = [a for a in agents if a.get("agent_name") == actor] if isinstance(agents, list) else []
    require(len(observed) == 1 and isinstance(observed[0].get("agent_status"), dict)
            and "completed" in observed[0]["agent_status"], "review_running",
            "The launched reviewer has no observed native completion.")
    raw_decision = file_bytes(Path(args.decision), limit=32_000_000)
    decision = decode_json(raw_decision)
    require(isinstance(decision, dict), "review_shape", "The delivered decision must be a JSON object.")
    source = row["packet"]["source"]
    require(decision.get("source") == source and decision.get("packet_sha256") == row["packet_sha256"]
            and decision.get("actor") == actor, "review_mismatch", "The decision differs from the assigned actor or frozen source.")
    decision_shape(cp, row["packet"], decision)
    sha = digest(encode(decision))
    raw_sha = digest(raw_decision)
    completion = observed[0]["agent_status"]["completed"]
    require(isinstance(completion, str) and (sha in completion or raw_sha in completion),
            "review_delivery_unbound", "The actual native completion must cite the exact delivered decision SHA-256.")
    supersedes = getattr(args, "supersedes", None)
    previous_file = getattr(args, "previous_decision", None)
    require(previous_file is None or supersedes is not None, "correction_predecessor",
            "Select the sealed predecessor SHA-256 when supplying the original decision file.")
    if supersedes is not None:
        from project_commit_review_correction import correct_memory_reuse
        correct_memory_reuse(cp, row, supersedes, decision, raw_sha, observed[0], digest(encode(result)),
                             previous_file=previous_file)
    require(row["decision"] in (None, decision), "review_already_recorded",
            "The source already has a different accepted review.")
    if row["decision"] is None:
        row.update(decision=decision, decision_sha256=sha, decision_file_sha256=raw_sha,
                   native_completion=observed[0], native_completion_sha256=digest(encode(result)))
        if "findings" in decision:
            from project_commit_article_operations import initial_state
            row["article_publication"] = initial_state(row)
            cp.state.setdefault("article_review_order", []).append(args.source)
            if row["article_publication"]["state"] == "none":
                row["completion"] = {"source": source, "review_sha256": sha, "followup": None}
        cp.save()
    return {"status": "review_recorded", "source": source, "actor": actor,
            "decision_sha256": row["decision_sha256"], "decisions": decision["subjects"],
            **({"review_id": args.source} if "review_id" in row["packet"] else {}),
            **({"findings": decision["findings"]} if "findings" in decision else {})}


def source_status(row):
    if not row:
        return {"status": "review_pending"}
    publication = row.get("article_publication")
    return {"status": "complete" if row.get("completion") else "reviewed" if row["decision"] else
            "review_running" if row["native"] else "review_reserved",
            "packet_sha256": row["packet_sha256"], "actor": row["native"]["actor"] if row["native"] else None,
            **({"review_id": row["packet"]["review_id"]} if "review_id" in row["packet"] else {}),
            "decisions": row["decision"]["subjects"] if row["decision"] else [],
            "actions": {key: {k: v for k, v in action.items() if k in ("status", "result", "changes")}
                        for key, action in row["actions"].items()},
            "completion": row["completion"],
            **({"article_publication": {k: publication[k] for k in ("state", "local", "git", "memory")}}
               if publication else {}),
            **({"findings": row["decision"]["findings"]} if row["decision"] and "findings" in row["decision"] else {})}


def overview(cp):
    from project_commit_research import superseded_here

    branch, head = cp.repo.head()
    research = {row["review_id"]: row["source"] for row in research_rows(cp)}
    sources = []
    for key in queued(cp):
        row = {"source": research.get(key, key), **source_status(cp.state["reviews"].get(key))}
        if key in research:
            row["review_id"] = key
        if row["status"] == "complete" and not source_complete(cp, key, head):
            row["status"] = "followup_unreachable"
        sources.append(row)
    selected = cp.run_binding().get("research_intake", [])
    superseded = sorted(({"review_id": row["review_id"], "source": row["source"],
                          "successor": row["superseded_by"]}
                         for row in cp.state.get("articles", {}).values()
                         if (row["worktree"], row["branch"]) == (cp.worktree_key, branch)
                         and superseded_here(cp, row, head)),
                        key=lambda row: row["review_id"])
    from project_commit_documentation_job import status as documentation_status
    documentation = documentation_status(cp)
    return {"branch": branch, "head": head, "baseline": cp.state["baseline"], "sources": sources,
            **({"documentation": documentation} if documentation is not None else {}),
            **({"research_intake": selected} if selected else {}),
            **({"superseded_research": superseded} if superseded else {}),
            "ready": all(r["status"] == "complete" for r in sources)
            and not any(item["status"] != "registered" for item in selected)}


def delivery_context(cp, *, selected_destination=None):
    binding = cp.run_binding()
    require(binding["mode"] == "push", "push_not_requested", "Use a selected push skill invocation to deliver work.")
    branch, head = cp.repo.head()
    destination = binding["destination"]
    require(selected_destination is None or destination == selected_destination,
            "push_selection_changed", "The selected destination differs from the authorized destination.")
    require(not cp.state["git_transaction"], "git_transaction_pending", "Reconcile the saved Git operation before pushing.")
    try:
        resolved, endpoint = resolve_destination(cp.repo, destination["remote"], destination["ref"])
        require(resolved == destination, "remote_changed", "The configured push endpoint changed after selection.")
        alias, configuration = push_remote(cp.repo, destination["remote"], endpoint)
        before = observe_destination(cp.repo, endpoint, destination["ref"])
    except Hold as exc:
        raise Hold("push_readback_pending", "The push destination could not be observed. Local commits remain available.",
                   head=head, destination=destination, cause=exc.result["code"]) from exc
    if before is not None:
        result = cp.repo.run("cat-file", "-e", before + "^{commit}")
        require(result.returncode == 0 and cp.repo.ancestor(before, head), "push_non_fast_forward",
                "The destination is outside the local reviewed ancestry. Local commits remain available.",
                head=head, observed=before, destination=destination)
        outgoing = cp.repo.descendants(before, head)
    else:
        outgoing = cp.repo.line("rev-list", "--topo-order", "--reverse", head).splitlines()
    return {"branch": branch, "head": head, "destination": destination, "before": before,
            "outgoing": outgoing}, endpoint, alias, configuration


def push(cp, *, admission=nullcontext, expected=None):
    binding = cp.run_binding()
    context, endpoint, alias, configuration = delivery_context(
        cp, selected_destination=expected["destination"] if expected else None)
    require(expected is None or expected == context, "push_selection_changed",
            "The selected branch, destination or actual outgoing range changed before delivery.")
    head, destination, before, outgoing = (context[k] for k in ("head", "destination", "before", "outgoing"))
    cutoff = cp.state["baseline"]
    # The authorized rollout cutoff covers predecessors and any side history already
    # reachable through it. Each outgoing post-cutoff object needs exact evidence.
    post_cutoff = set(cp.repo.descendants(cutoff, head))
    replay = binding.get("replay")
    needed = [commit for commit in outgoing if (commit in post_cutoff or commit == replay) and not valid_followup(cp, commit)]
    if replay and replay not in needed:
        needed.append(replay)
    pending = [commit for commit in needed if not source_complete(cp, commit, head)]
    selected = binding.get("research_intake", [])
    review_ids = {item["review_id"] for item in selected
                  if item["status"] == "registered" and item.get("selected", True)}
    pending.extend(row["review_id"] for row in research_rows(cp)
                   if (row["source"] in outgoing or row["review_id"] in review_ids)
                   and not source_complete(cp, row["review_id"], head))
    outgoing_set = set(outgoing)
    held = [item for item in selected if item["status"] != "registered"
            and (item.get("source") in outgoing_set or outgoing_set.intersection(item.get("related_sources", [])))]
    require(not held, "push_research_intake_pending", "Resolve the exact owner gate for each affected outgoing research item.",
            pending=held, head=head, destination=destination)
    require(not pending, "push_review_pending", "Complete the required review and knowledge steps for the outgoing range.",
            pending=pending, head=head, destination=destination)
    with admission():
        if expected is not None:
            current, current_endpoint, alias, configuration = delivery_context(
                cp, selected_destination=destination)
            require(current == context and current_endpoint == endpoint, "push_selection_changed",
                    "The selected branch, destination or actual outgoing range changed at admission.")
        if binding.get("lean_scope") == "project":
            lean.verify_committed(cp.repo, head)
        return publish_delivery(cp, binding, context, endpoint, alias, configuration)


def publish_delivery(cp, binding, context, endpoint, alias, configuration):
    head, destination, before, outgoing = (context[k] for k in ("head", "destination", "before", "outgoing"))
    goal_link = {"goal_intent": cp.goal_intent} if cp.goal_intent is not None else {}
    if before == head:
        result = {"status": "delivered", "destination": destination, "observed_commit": head, "outgoing": [],
                  **goal_link}
        binding["last_push"] = result
        cp.save()
        return result
    require(cp.repo.head() == (binding["branch"], head), "branch_changed", "The selected branch moved before pushing.")
    require(os.environ.get("GIT_LFS_SKIP_PUSH", "").lower() not in {"1", "true", "yes", "on"},
            "push_hooks_disabled", "Restore the normal Git LFS push hook environment before delivering this range.")
    journal = {"status": "started", "head": head, "before": before, "destination": destination, "outgoing": outgoing,
               **goal_link}
    binding["last_push"] = journal
    cp.save()
    exit_code = None
    try:
        result = cp.repo.run("push", "--porcelain", "--no-follow-tags", "--",
                             alias, f"{head}:{destination['ref']}", timeout=180, configuration=configuration)
        exit_code = result.returncode
    except Hold as exc:
        journal["push_error"] = exc.result["code"]
        cp.save()
    try:
        observed = observe_destination(cp.repo, endpoint, destination["ref"])
    except Hold as exc:
        journal.update(status="readback_pending", exit_code=exit_code, readback_error=exc.result["code"])
        cp.save()
        raise Hold("push_readback_pending", "The destination readback is unavailable. Local commits remain available.",
                   **{k: v for k, v in journal.items() if k != "status"}) from exc
    journal.update(status="delivered" if observed == head else "rejected", exit_code=exit_code, observed_commit=observed)
    cp.save()
    if observed != head:
        raise Hold("push_rejected", "The selected commit is absent at the destination. Local commits remain available.",
                   **{k: v for k, v in journal.items() if k != "status"})
    return journal


def arguments(argv):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project-root", required=True)
    commands = parser.add_subparsers(dest="command", required=True)
    command = commands.add_parser("begin")
    command.add_argument("--mode", choices=("local", "push"), required=True)
    command.add_argument("--baseline", required=True)
    command.add_argument("--selection")
    command.add_argument("--message")
    command.add_argument("--replay", choices=("shared-shear-cone",))
    command.add_argument("--remote")
    command.add_argument("--ref")
    command = commands.add_parser("lean-selection")
    command.add_argument("--selection", help="Extend these exact selected changes with all current project Lean sources.")
    command = commands.add_parser("begin-article")
    command.add_argument("--baseline", required=True)
    command.add_argument("--handoff", required=True)
    command = commands.add_parser("register-research")
    command.add_argument("--baseline", required=True)
    command.add_argument("--handoff", required=True)
    command.add_argument("--source-ref", help="Use an existing Git tracking ref for local publication recovery.")
    commands.add_parser("status")
    command = commands.add_parser("next-review")
    command.add_argument("--source")
    for name in ("reviewer-start", "record-review"):
        command = commands.add_parser(name)
        command.add_argument("source")
        command.add_argument("--token", required=True)
        command.add_argument("--receipt", required=True)
        command.add_argument("--role-reads" if name == "reviewer-start" else "--decision", required=True)
        if name == "record-review":
            command.add_argument("--supersedes", metavar="DECISION_SHA256",
                                 help="Select the sealed predecessor of a historical-role memory reuse correction.")
            command.add_argument("--previous-decision", metavar="FILE",
                                 help="Reopen original bytes cited by a legacy reviewer's native completion.")
    command = commands.add_parser("advance")
    command.add_argument("source")
    command.add_argument("--action")
    command.add_argument("--article-authority")
    for name in ("article-policy-adopt", "article-followup"):
        command = commands.add_parser(name)
        command.add_argument("--policy" if name == "article-policy-adopt" else "source",
                             **({"required": True} if name == "article-policy-adopt" else {}))
        command.add_argument("--approval", required=True)
        command.add_argument("--approval-sha256", required=True)
        command.add_argument("--authority", required=True)
    command = commands.add_parser("next-documentation")
    command.add_argument("--source")
    for name in ("documentation-start", "record-documentation"):
        command = commands.add_parser(name)
        command.add_argument("source")
        command.add_argument("--token", required=True)
        command.add_argument("--receipt", required=True)
        command.add_argument("--role-reads" if name == "documentation-start" else "--result", required=True)
    command = commands.add_parser("documentation-abandon")
    command.add_argument("source")
    command.add_argument("--token", required=True)
    command = commands.add_parser("documentation-followup")
    command.add_argument("source")
    command.add_argument("--leave-out", action="append")
    command = commands.add_parser("documentation-prepare")
    command.add_argument("proposal")
    command.add_argument("--path", action="append")
    command = commands.add_parser("documentation-proposal")
    command.add_argument("proposal")
    command.add_argument("--approval", required=True)
    command.add_argument("--approval-sha256", required=True)
    command.add_argument("--patch")
    command = commands.add_parser("documentation-rulecheck")
    command.add_argument("source")
    command.add_argument("--again", action="store_true")
    for name in ("rulecheck-start", "record-rulecheck"):
        command = commands.add_parser(name)
        command.add_argument("source")
        command.add_argument("--token", required=True)
        command.add_argument("--receipt", required=True)
        command.add_argument("--role-reads" if name == "rulecheck-start" else "--result", required=True)
    command = commands.add_parser("documentation-ledger")
    command.add_argument("source")
    command.add_argument("--ledger", required=True)
    commands.add_parser("push")
    return parser.parse_args(argv)


def checkpoint(project_root):
    repo = Repository(project_root)
    identity = load_json(safe_file(repo.root, "project.json"))
    return Checkpoint(repo, text_value(identity.get("project_id"), "project_id", 200))


def execute_locked(cp, args, *, admission=nullcontext, expected_push=None, inputs=None):
    inputs = inputs or {}
    if args.command == "begin":
        return begin(cp, args, admission=admission, selected=inputs.get("selection"))
    if args.command == "lean-selection":
        return lean.make_selection(cp.repo, load_json(Path(args.selection)) if args.selection else None)
    if args.command == "begin-article":
        from project_commit_article import begin_article
        return begin_article(cp, args)
    if args.command == "register-research":
        from project_commit_research import register_explicit
        return register_explicit(cp, args, admission=admission, handoff=inputs.get("handoff"))
    if args.command == "status":
        from project_commit_documentation_followup import twin_view
        twins = twin_view(cp)
        return {"status": "ok", **overview(cp), "git_transaction": cp.state["git_transaction"],
                **({"twins": twins} if twins is not None else {})}
    if args.command == "next-review":
        return next_review(cp, args.source)
    if args.command in ("next-documentation", "documentation-start", "record-documentation", "documentation-abandon"):
        import project_commit_documentation_job as documentation
        if args.command == "next-documentation":
            return documentation.next_documentation(cp, args.source)
        if args.command == "documentation-start":
            return documentation.documentation_start(cp, args)
        if args.command == "documentation-abandon":
            return documentation.documentation_abandon(cp, args)
        return documentation.record_documentation(cp, args)
    if args.command in ("documentation-followup", "documentation-prepare", "documentation-proposal"):
        import project_commit_documentation_followup as delivery
        return {"documentation-followup": delivery.documentation_followup,
                "documentation-prepare": delivery.documentation_prepare,
                "documentation-proposal": delivery.documentation_proposal}[args.command](cp, args)
    if args.command in ("documentation-rulecheck", "rulecheck-start", "record-rulecheck", "documentation-ledger"):
        import project_commit_documentation_rules as rules
        return {"documentation-rulecheck": rules.documentation_rulecheck, "rulecheck-start": rules.rulecheck_start,
                "record-rulecheck": rules.record_rulecheck,
                "documentation-ledger": rules.documentation_ledger}[args.command](cp, args)
    if args.command == "reviewer-start":
        return reviewer_start(cp, args)
    if args.command == "record-review":
        return record_review(cp, args)
    if args.command == "advance":
        from project_commit_article import article_for_source
        if article_for_source(cp, args.source):
            from project_commit_article_operations import advance
            return advance(cp, args.source, args.article_authority, memory_request=args.action)
        require(args.article_authority is None, "article_source_not_selected", "Select an exact accepted article source.")
        from project_commit_owners import advance
        return advance(cp, args)
    if args.command in ("article-policy-adopt", "article-followup"):
        from project_commit_article_operations import adopt, followup, OntologyError
        try:
            owner = adopt if args.command == "article-policy-adopt" else followup
            return owner(cp, args, admission=admission)
        except OntologyError as error:
            raise Hold(error.code, error.message) from error
    return push(cp, admission=admission, expected=expected_push)


def main(argv=None):
    args = arguments(argv)
    try:
        cp = checkpoint(args.project_root)
        if args.command == "lean-selection":
            value = execute_locked(cp, args)
        else:
            with cp.locked():
                value = execute_locked(cp, args)
    except Hold as exc:
        value = exc.result
    except (AttributeError, IndexError, KeyError, ValueError, TypeError, UnicodeError, OSError) as exc:
        value = {"status": "pending", "code": "invalid_or_unavailable_input",
                 "message": "A required input is malformed or unavailable. Inspect the selected files and checkpoint.",
                 "error_type": type(exc).__name__}
    print(json.dumps(value, ensure_ascii=True, sort_keys=True))
    return 1 if value.get("status") == "pending" else 0


if __name__ == "__main__":
    raise SystemExit(main())

