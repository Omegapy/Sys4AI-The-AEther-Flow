"""Apply source-bound decisions through the installed knowledge owners."""
from __future__ import annotations

import json
from pathlib import Path
import re
import subprocess
import sys
from contextlib import contextmanager
from contextvars import ContextVar
from time import monotonic

from project_commit_git import Hold, decode_json, digest, encode, file_bytes, load_json, path_name, require, safe_file
from project_commit_flow import ACTOR, hash_value, review_row, text_value, verified_packet


OWNER_SCRIPTS = {
    "memory": ".agents/skills/memory/scripts/memory.py",
    "ontology": ".agents/skills/ontology/scripts/ontology.py",
}
CONTROL = "control_records/ontology"
JOURNALS = ".sys4ai/memory/maintenance/transactions"
PRODUCTS = {
    "compile": ".sys4ai/ontology/compiled/",
    "build-wiki": "ONTOLOGY/WIKI/",
    "link-memory": ".sys4ai/ontology/links/",
}


def canonical(value):
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2, allow_nan=False) + "\n").encode()


def raw(repo, path, *, optional=False):
    return file_bytes(safe_file(repo.root, path), optional=optional, limit=32_000_000)


def current(repo, path):
    return digest(raw(repo, path, optional=True))


def selected_file(repo, value):
    relative = path_name(value)
    require(safe_file(repo.root, relative).is_file(), "owner_input",
            "Select an existing project-relative owner file.", path=relative)
    return relative


def local_json(repo, path):
    return load_json(safe_file(repo.root, path))


_DEADLINE = ContextVar("project_commit_owner_deadline", default=None)


@contextmanager
def owner_budget(seconds):
    token = _DEADLINE.set(monotonic() + seconds)
    try:
        yield
    finally:
        _DEADLINE.reset(token)


def owner_timeout(maximum):
    deadline = _DEADLINE.get()
    remaining = maximum if deadline is None else min(maximum, deadline - monotonic())
    require(remaining > 0, "budget_exhausted", "The current session budget is exhausted. Retain the exact operation.")
    return remaining


def owner(repo, name, *args, accepts_degraded=False):
    script = safe_file(repo.root, OWNER_SCRIPTS[name])
    require(script.is_file(), "owner_unavailable", "The installed project owner is unavailable.", owner=name)
    try:
        proc = subprocess.run([sys.executable, "-B", str(script), "--project-root", str(repo.root), *args],
                              cwd=repo.root, capture_output=True, timeout=owner_timeout(180))
    except subprocess.TimeoutExpired as exc:
        raise Hold("owner_result_unknown", "Reopen the selected owner's exact record before retrying.",
                   owner=name, operation=args[0]) from exc
    return owner_result(proc, name, args[0], accepts_degraded=accepts_degraded)


def owner_result(proc, name, operation, *, accepts_degraded=False):
    try:
        value = json.loads(proc.stdout)
    except (UnicodeError, ValueError) as exc:
        raise Hold("owner_result_unknown", "Reopen the selected owner's exact record before retrying.",
                   owner=name, operation=operation) from exc
    require(isinstance(value, dict), "owner_result_unknown", "The selected owner returned no usable result.", owner=name)
    error = value.get("error", {})
    require((proc.returncode == 0 or accepts_degraded) and not error,
            "owner_pending", "The selected owner held the operation.",
            owner=name, operation=operation, owner_code=error.get("code"), status_detail=value.get("status"))
    return value


def article_ontology_owner(repo, operation, **values):
    """Keep the exact native grant private while calling the installed owner."""
    skill = safe_file(repo.root, ".agents/skills/ontology/scripts/ontology_publication.py")
    require(skill.is_file(), "owner_unavailable", "The installed ontology publication owner is unavailable.")
    runner = """
import json
import sys
from pathlib import Path
sys.path.insert(0, sys.argv[1])
from ontology_core import OntologyError
from ontology_publication import preview, publish, recover
try:
    data = json.load(sys.stdin)
    route = {'preview': preview, 'publish': publish, 'recover': recover}[sys.argv[3]]
    result = route(Path(sys.argv[2]), **data)
except OntologyError as error:
    print(json.dumps({'error': error.as_dict()}))
    sys.exit(2)
print(json.dumps(result))
"""
    try:
        process = subprocess.run([sys.executable, "-I", "-B", "-c", runner, str(skill.parent), str(repo.root), operation],
                                 input=canonical(values), cwd=repo.root, capture_output=True, timeout=owner_timeout(180))
    except subprocess.TimeoutExpired as error:
        raise Hold("owner_result_unknown", "Reopen the exact ontology owner intent after the bounded call.",
                   owner="ontology", operation=operation) from error
    return owner_result(process, "ontology", operation)


def changes_from_rows(rows, *, before="before_sha256", after="sha256"):
    require(isinstance(rows, list) and all(isinstance(row, dict) for row in rows),
            "owner_changes", "Provide exact owner preimages and postimages.")
    changes = {}
    for row in rows:
        path = path_name(row["path"])
        require(path not in changes, "owner_changes", "The owner selected a path more than once.", path=path)
        changes[path] = [hash_value(row[before], before, allow_none=True), hash_value(row[after], after, allow_none=True)]
    return changes


def action_intent(cp, row, key, bound, *, before=None):
    prior = row["actions"].get(key)
    require(not prior or prior["bound"] == bound, "owner_action_changed",
            "The requested operation differs from the recorded intent.", action=key)
    if prior:
        return prior
    operation = {"status": "started", "bound": bound, "before": before, "changes": {}, "result": {}}
    row["actions"][key] = operation
    cp.save()
    return operation


def finish_action(cp, row, key, bound, result, changes=None):
    action = action_intent(cp, row, key, bound)
    action.update(status="complete", result=result, changes=changes or {})
    cp.save()
    return action


def ensure_preimages(cp, row, changes, *, local=False):
    known = collect_changes(row)
    head = None if local else cp.repo.head()[1]
    for path, (before, _) in changes.items():
        # Local article changes already passed their owning preimage checks.
        # Compose prior actions here and defer the Git-tree check to delivery.
        if local and path not in known:
            continue
        expected = known[path][1] if path in known else cp.repo.tree_digest(head, path)
        require(expected == before, "owner_preimage_changed",
                "The operation would include work outside its exact selected preimage.", path=path,
                expected_sha256=expected, observed_sha256=before)


def collect_changes(row):
    result = {}
    completed = sorted((a for a in row["actions"].values() if a["status"] == "complete"),
                       key=lambda a: a.get("sequence", 0))
    for operation in completed:
        for path, (before, after) in operation["changes"].items():
            if path in result:
                require(result[path][1] == before, "owner_changes_conflict",
                        "Two owner receipts disagree on their shared file boundary.", path=path)
                before = result[path][0]
            result[path] = [before, after]
    return result


def complete(cp, row, key, bound, result, changes=None, *, local=False):
    action = row["actions"].get(key)
    if action is None:
        action = action_intent(cp, row, key, bound)
    if action["status"] == "complete":
        return action
    ensure_preimages(cp, row, changes or {}, local=local)
    action["sequence"] = max((a.get("sequence", 0) for a in row["actions"].values()), default=0) + 1
    return finish_action(cp, row, key, bound, result, changes)


def primary_sources(repo, decision):
    config = local_json(repo, "ontology.yaml")
    sources = []
    unavailable = []
    for source in decision["sources"]:
        path = source["path"]
        observed = current(repo, path)
        if observed != source["sha256"]:
            raise Hold("primary_source_changed", "The exact reviewed primary file is missing or changed.",
                       path=path, expected_sha256=source["sha256"], observed_sha256=observed)
        if path not in config["source_allowlist"]:
            unavailable.append({k: source[k] for k in ("path", "sha256", "locator")})
        locator = source["locator"].replace(" ", ":", 1)
        sources.append({"path": path, "sha256": observed, "locator": locator})
    require(not unavailable, "source_admission_pending",
            "The configuration owner must admit the exact reviewed primary file.",
            sources=unavailable, config_sha256=current(repo, "ontology.yaml"))
    return sources



def admission_receipt(cp, row, request, changes, exact_sources):
    repo = cp.repo
    path = selected_file(repo, request.get("owner_receipt"))
    content = raw(repo, path)
    expected = hash_value(request.get("owner_receipt_sha256"), "owner_receipt_sha256")
    require(digest(content) == expected, "admission_receipt_changed",
            "The configuration owner's receipt differs from the reviewed digest.", path=path)
    value = decode_json(content)
    require(isinstance(value, dict) and value.get("schema_version") == 1 and value.get("kind") == "project-commit-source-admission"
            and value.get("project_id") == cp.project and value.get("source") == row["packet"]["source"]
            and value.get("packet_sha256") == row["packet_sha256"] and value.get("sources") == exact_sources
            and changes_from_rows(value.get("changes")) == changes,
            "admission_receipt_scope", "The configuration owner's receipt differs from the exact review and file delta.")
    owner = value["owner"]
    actor = text_value(owner.get("actor"), "owner.actor", 200)
    require(owner.get("kind") in {"director", "manager"} and (actor == "/root" or ACTOR.fullmatch(actor)),
            "admission_receipt_owner", "Identify the exact configuration owner and its operation.")
    operation = text_value(owner.get("operation_id"), "owner.operation_id", 200)
    evidence = owner["evidence"]
    evidence_path = selected_file(repo, evidence.get("path"))
    evidence_hash = hash_value(evidence.get("sha256"), "owner.evidence.sha256")
    observed_bytes = raw(repo, evidence_path)
    require(path != evidence_path and digest(observed_bytes) == evidence_hash,
            "admission_receipt_changed", "Current owner evidence differs from its selected digest.", path=evidence_path)
    observed = decode_json(observed_bytes)
    require(isinstance(observed, dict) and observed.get("project_id", cp.project) == cp.project,
            "admission_receipt_owner", "The observed setup evidence belongs to another project.")
    bound_to_actor = observed.get("actor_id", observed.get("actor")) == actor
    if observed.get("operation") == "health":
        config = local_json(repo, "ontology.yaml")
        binding = config["publication"].get("binding") or {}
        context = observed.get("context", {}).get("inputs", {})
        bound_to_actor = (owner["kind"] == "director" and binding.get("actor_id") == actor
                          and observed.get("canonical_ready") is True
                          and context.get("ontology.yaml") == changes["ontology.yaml"][1])
    require(bound_to_actor and observed.get("status") not in {"pending", "partial", "invalid", "denied", "failed"},
            "admission_receipt_owner", "Use the exact selected owner operation or canonical setup readback.",
            path=evidence_path)
    return {"path": path, "sha256": expected, "actor": actor, "kind": owner["kind"],
            "operation_id": operation, "evidence_sha256": evidence_hash}


def admission(cp, row, subject, request):
    key = subject["id"] + "/admission"
    repo = cp.repo
    decision = subject["ontology"]
    require(decision["decision"] == "publish", "admission_scope", "The subject has no reviewed primary admission.")
    changes = changes_from_rows(request.get("changes"))
    require("ontology.yaml" in changes, "admission_scope", "Select exact core configuration preimage and current bytes.")
    prior = row["actions"].get(key)
    bound = {"kind": "admission", "changes": changes,
             "owner_receipt": path_name(request.get("owner_receipt")),
             "owner_receipt_sha256": hash_value(request.get("owner_receipt_sha256"), "owner_receipt_sha256")}
    if prior:
        require(prior["bound"] == bound, "owner_action_changed", "The reviewed admission identity changed.")
        return prior
    ensure_preimages(cp, row, changes)
    _, head = repo.head()
    previous = repo.blob(repo.tree_entries(head, ["ontology.yaml"]).get("ontology.yaml"))
    old = json.loads(previous)
    cfg = local_json(repo, "ontology.yaml")
    previous_sources = old["source_allowlist"]
    proposed_sources = cfg["source_allowlist"]
    previous_files = old["project_files"]
    proposed_files = cfg["project_files"]
    new_sources = set(proposed_sources) - set(previous_sources)
    new_files = set(proposed_files) - set(previous_files)
    require(bool(new_sources) and new_sources <= {s["path"] for s in decision["sources"]}
            and len(proposed_sources) == len(set(proposed_sources))
            and [p for p in proposed_sources if p not in new_sources] == previous_sources
            and len(proposed_files) == len(set(proposed_files))
            and [p for p in proposed_files if p not in new_files] == previous_files
            and set(changes) == {"ontology.yaml", *new_files}
            and {k: v for k, v in old.items() if k not in {"source_allowlist", "project_files"}}
                == {k: v for k, v in cfg.items() if k not in {"source_allowlist", "project_files"}},
            "admission_scope", "The configuration change exceeds the exact source and empty project graph selection.")
    for path in new_files:
        require(path.startswith("ONTOLOGY/modules/project/") and path.endswith(".jsonld")
                and changes[path][0] is None
                and local_json(repo, path) == {"@context": cfg["context"]["path"], "@graph": []},
                "admission_scope", "A new setup graph must be selected, empty and project-local.", path=path)
    require(all(current(repo, path) == after for path, (_, after) in changes.items()), "admission_changed",
            "The configuration owner's readback differs from the selected postimages.")
    primary_sources(repo, decision)
    receipt = admission_receipt(cp, row, request, changes, [ref for ref in decision["sources"] if ref["path"] in new_sources])
    health = owner(repo, "ontology", "health", "--scope", "canonical", accepts_degraded=True)
    require(health.get("canonical_ready") is True, "admission_not_ready",
            "The existing ontology owner did not validate the selected configuration.")
    return complete(cp, row, key, bound,
                    {"sources": sorted(new_sources), "project_files": sorted(new_files), "receipt": receipt}, changes)


def memory_record(repo, path, sha, *, successor=None, predecessor=None):
    found = owner(repo, "memory", "read", path)
    return checked_memory_record(found, path, sha, successor=successor, predecessor=predecessor)


def checked_memory_record(found, path, sha, *, successor=None, predecessor=None):
    metadata = found["metadata"]
    state = "superseded" if successor else "active"
    lifecycle = metadata["lifecycle"]
    historical = {"evidence_changed", "file_absent", "claim_unsupported"} if successor else set()
    unresolved = [d["code"] for d in found["diagnostics"]
                  if d.get("severity") in {"error", "warning"} and d["code"] not in historical]
    require(found["sha256"] == sha and metadata["state"] == state and not unresolved
            and (successor is None or lifecycle["superseded_by"] == successor)
            and (predecessor is None or predecessor in lifecycle["supersedes"]),
            "memory_readback", "The installed memory owner could not verify the selected record version and lifecycle.",
            path=path, diagnostics=unresolved)
    return metadata["id"]


def reuse_reference(repo, decision, record_id):
    note = decision["note"]
    require(decision.get("id", record_id) == record_id, "memory_readback", "The reopened memory ID differs.")
    journal_path = decision.get("journal")
    if journal_path:
        require(path_name(journal_path).startswith(JOURNALS + "/"), "memory_readback", "Select the canonical memory journal.")
        journal = local_json(repo, journal_path)
        require(journal["state"] == "complete" and any(
            record["path"] == note and record["sha256"] == decision["sha256"] and record["state"] == "committed"
            for record in journal["receipt"]["records"]), "memory_readback", "The memory journal lacks the exact completed note.")
    return {"note_id": record_id, "path": note, "sha256": decision["sha256"], "journal": journal_path}


def read_memory_reuse(repo, decision):
    return reuse_reference(repo, decision, memory_record(repo, decision["note"], decision["sha256"]))


def memory_reuse(cp, row, subject):
    key = subject["id"] + "/memory"
    existing = row["actions"].get(key)
    if existing:
        return existing
    result = read_memory_reuse(cp.repo, subject["memory"])
    return complete(cp, row, key, {"operation": "reuse"}, {"disposition": "reused", **result})


def memory_payload(repo, subject, request):
    payload = local_json(repo, selected_file(repo, request["payload"]))
    decision = subject["memory"]
    operation = decision["decision"]
    operation_id = payload.get("operation_id")
    require(isinstance(operation_id, str) and re.fullmatch(r"MEMOP-[A-Za-z0-9-]{4,100}", operation_id)
            and payload.get("operation") == operation and operation in {"publish", "supersede"},
            "memory_operation", "Bind the exact reviewed memory owner operation.")
    changes = changes_from_rows(payload.get("changes"), before="expected_sha256", after="reviewed_record_sha256")
    require(all(path.startswith("MEMORY/") for path in changes), "memory_scope", "Select only memory records.")
    require(len(changes) == (2 if operation == "supersede" else 1), "memory_scope",
            "The selected operation carries an unexpected number of memory records.")
    if operation == "supersede":
        require(decision["note"] in changes and changes[decision["note"]][0] == decision["sha256"],
                "memory_predecessor", "The proposed correction does not select the reviewed predecessor.")
    new = next(c for c in payload["changes"] if c["path"] != decision.get("note"))
    content = new["content"]
    frontmatter, delimiter, _ = content[4:].partition("\n---\n")
    require(content.startswith("---\n") and bool(delimiter),
            "memory_evidence", "Supply the reviewed canonical record with exact source evidence.")
    metadata = json.loads(frontmatter)
    reviewed = {(ref["path"], ref["sha256"], ref["locator"].replace(" ", ":", 1)) for ref in subject["evidence"]}
    require(any((source["path"], source["sha256"], source["locator"]) in reviewed for source in metadata["sources"]),
            "memory_evidence", "The new note must cite exact committed evidence from this reviewed subject.")
    require(not decision.get("id") or operation == "supersede" or metadata["id"] == decision["id"],
            "memory_evidence", "The selected memory publication has a different record ID.")
    return payload, changes


def release_unstarted_memory(cp, row, key, bound):
    """Let a corrected reviewed payload replace a held memory intent that the owner never began.

    The memory owner validates a payload before it writes its transaction journal, and it writes no
    record without one. A held intent with no journal and no recorded change started nothing.
    """
    prior = row["actions"].get(key)
    if not prior or prior["bound"] == bound or prior["status"] != "started" or prior["changes"]:
        return
    if raw(cp.repo, f"{JOURNALS}/{prior['bound']['operation_id']}.json", optional=True) is not None:
        return
    row.setdefault("released_actions", []).append({"key": key, "bound": prior["bound"]})
    del row["actions"][key]
    cp.save()


def capture(cp, row, subject, request):
    decision = subject["memory"]
    key = subject["id"] + "/memory"
    existing = row["actions"].get(key)
    if existing and existing["status"] == "complete":
        return existing
    repo = cp.repo
    preference = owner(repo, "memory", "capture-status")
    if not preference["automatic_capture"] and not existing:
        return complete(cp, row, key, {"operation": "automatic"},
                        {"disposition": "automatic_capture_off", "config_sha256": preference["config_sha256"]})
    require(request, "memory_owner_pending", "Supply the exact reviewed memory payload and current owner grant.",
            subject=subject["id"], decision=decision["decision"])
    payload, changes = memory_payload(repo, subject, request)
    operation_id = payload["operation_id"]
    trigger = request.get("trigger")
    require(trigger in preference["triggers"] and trigger != "task-completed"
            and trigger == decision.get("trigger", "work-completed"), "memory_trigger",
            "Use the reviewed event label. Completed Task memory belongs to its active manager.")
    grant = selected_file(repo, request["grant_file"])
    actor = text_value(request.get("actor"), "actor", 200)
    bound = {"operation": payload["operation"], "operation_id": operation_id,
             "payload_sha256": digest(canonical(payload)), "trigger": trigger}
    ensure_preimages(cp, row, changes)
    release_unstarted_memory(cp, row, key, bound)
    existing = action_intent(cp, row, key, bound)
    journal_path = f"{JOURNALS}/{operation_id}.json"
    before = raw(repo, journal_path, optional=True)
    journal = json.loads(before) if before else None
    if journal:
        require(journal.get("payload_sha256") == bound["payload_sha256"] and journal.get("payload") == payload,
                "memory_identity", "The existing memory transaction differs from the reviewed payload.")
        if journal["state"] != "complete":
            owner(repo, "memory", "recover", journal_path, "--grant-file", grant, "--actor", actor)
    else:
        value = owner(repo, "memory", "capture", request["payload"], "--grant-file", grant, "--actor", actor,
                      "--trigger", trigger)
        if value.get("status") == "skipped":
            return complete(cp, row, key, bound, {"disposition": "automatic_capture_off"})
    journal = local_json(repo, journal_path)
    receipt = journal["receipt"]
    require(journal["state"] == "complete" and journal["payload_sha256"] == bound["payload_sha256"]
            and receipt["operation_id"] == operation_id and receipt["journal_path"] == journal_path
            and receipt["state"] == "complete"
            and {r["path"]: r["sha256"] for r in receipt["records"] if r["state"] == "committed"}
                == {p: after for p, (_, after) in changes.items()},
            "memory_readback", "The owner has not completed the exact reviewed memory transaction.")
    predecessor = decision.get("note") if payload["operation"] == "supersede" else None
    successor = next(path for path in changes if path != predecessor)
    ids = {successor: memory_record(repo, successor, changes[successor][1],
                                    predecessor=Path(predecessor).stem if predecessor else None)}
    if predecessor:
        ids[predecessor] = memory_record(repo, predecessor, changes[predecessor][1],
                                         successor=ids[successor])
    changes[journal_path] = [None, current(repo, journal_path)]
    return complete(cp, row, key, bound, {"disposition": payload["operation"], "operation_id": operation_id,
                                          "note_ids": ids, "journal": journal_path}, changes)


def graph_records(data):
    value = json.loads(data)
    rows = value.get("@graph")
    require(isinstance(rows, list) and all(isinstance(row, dict) and "@id" in row for row in rows),
            "ontology_proposal_scope", "Select canonical JSON-LD graph records for an ordinary commit review.")
    records = {record["@id"]: record for record in rows}
    require(len(records) == len(rows), "ontology_proposal_scope", "The proposal contains a repeated canonical ID.")
    return value, records


def graph_delta(repo, proposal, decision, sources, prior):
    identifiers = set()
    retained = set()
    changes = changes_from_rows(proposal["changes"], before="expected_sha256")
    for item in proposal["changes"]:
        path = item["path"]
        expected_digest, proposed_digest = changes[path]
        before = prior.get(path) if prior is not None else raw(repo, path, optional=True)
        after = item["content"].encode()
        require(digest(before) == expected_digest and digest(after) == proposed_digest,
                "ontology_proposal_scope", "The proposal's exact preimage or postimage changed.", path=path)
        new_graph, new_records = graph_records(after)
        old_graph, old_records = graph_records(before) if before else (new_graph, {})
        require({k: v for k, v in old_graph.items() if k != "@graph"}
                == {k: v for k, v in new_graph.items() if k != "@graph"},
                "ontology_proposal_scope", "An ordinary review changes only reviewed canonical records.", path=path)
        touched = {identifier for identifier in old_records.keys() | new_records.keys()
                   if old_records.get(identifier) != new_records.get(identifier)}
        require(touched and not touched & identifiers, "ontology_proposal_scope",
                "Each target must select a distinct reviewed record change.", path=path)
        identifiers.update(touched)
        for identifier in touched:
            record = new_records.get(identifier)
            if record:
                retained.add(identifier)
                require(any(source in record.get("sources", []) for source in sources),
                        "ontology_proposal_scope", "A changed record must cite the exact reviewed primary source.",
                        ontology_id=identifier)
    require(identifiers == set(decision["affected_ids"]), "ontology_proposal_scope",
            "The owner payload must change exactly the reviewed ontology IDs.", observed_ids=sorted(identifiers))
    return changes, retained


def product_manifest(repo, operation, *, optional=False):
    path = f".sys4ai/ontology/manifests/{operation}.json"
    content = raw(repo, path, optional=optional)
    if content is None:
        return path, None, {}
    data = json.loads(content)
    require(data.get("operation") == operation and data.get("schema_version") == 1
            and isinstance(data.get("outputs"), dict)
            and all(path_name(p).startswith(PRODUCTS[operation]) and hash_value(v, "outputs.sha256")
                    for p, v in data["outputs"].items()), "product_manifest",
            "The selected owner manifest has an unexpected scope.", path=path)
    return path, digest(content), data


def product_changes(repo, operation, old_hashes, receipt=None):
    path, manifest_hash, after = product_manifest(repo, operation)
    if receipt is not None:
        require(receipt.get("status") == "complete" and receipt.get("operation") == operation
                and receipt["manifest"] == {"path": path, "sha256": manifest_hash}
                and receipt["outputs"] == after["outputs"] and receipt["context"] == after["context"],
                "product_readback", "The owner result does not match the generated manifest.", path=path)
    outputs = {**after["outputs"], path: manifest_hash}
    for p, sha in outputs.items():
        require(current(repo, p) == sha, "product_readback", "A generated owner output differs from its manifest.", path=p)
    return {p: [old_hashes.get(p), sha] for p, sha in outputs.items() if old_hashes.get(p) != sha}


def product_preimages(repo, operation):
    path, sha, manifest = product_manifest(repo, operation, optional=True)
    return {path: sha, **manifest.get("outputs", {})}


def delivered_ontology(cp, row, key, decision, sources, request, operation_id, preview_sha):
    """Accept a reviewed publication that a later commit on this branch already delivered.

    A catch-up review can run after the owner published the reviewed change and a commit delivered
    it. Later commits may change the same files again, so the current files cannot match the
    receipt. Verify the intent and receipt exactly as that commit holds them, and require both to
    be unchanged since. A delivering commit can also compose other operations into the same files,
    so check each record the operation changed rather than whole files. The follow-up then commits
    nothing for this subject.
    """
    repo = cp.repo
    _, head = repo.head()
    source = row["packet"]["source"]
    commit = repo.oid(request.get("commit"))
    require(commit != source and repo.ancestor(source, commit) and repo.ancestor(commit, head), "ontology_delivery",
            "Select the exact later commit on this branch that delivered the owner receipt.", commit=commit)
    journal_path = f"{CONTROL}/intents/{operation_id}.json"
    receipt_path = f"{CONTROL}/receipts/{operation_id}.json"
    records = repo.tree_entries(commit, [journal_path, receipt_path])
    require(journal_path in records and receipt_path in records, "ontology_delivery",
            "The selected commit holds no owner intent and receipt for this operation.", commit=commit)
    intent_raw, receipt_raw = repo.blob(records[journal_path]), repo.blob(records[receipt_path])
    require(current(repo, journal_path) == digest(intent_raw) and current(repo, receipt_path) == digest(receipt_raw),
            "ontology_delivery", "The delivered owner intent or receipt changed after delivery.")
    intent, receipt = json.loads(intent_raw), json.loads(receipt_raw)
    proposal, pre = intent["proposal"], intent["preview"]
    require(proposal["operation_id"] == operation_id and proposal["schema_version"] == 1, "ontology_operation",
            "Select the current ordinary canonical ontology publication or its actual receipt.")
    changes, retained = graph_delta(repo, proposal, decision, sources,
                                    {p: c.encode() if c is not None else None for p, c in intent["prior_contents"].items()})
    require(intent["intent_sha256"] == digest(canonical({k: v for k, v in intent.items() if k != "intent_sha256"}))
            and pre["valid"] is True and pre["preview_sha256"] == preview_sha ==
            digest(canonical({k: v for k, v in pre.items() if k != "preview_sha256"}))
            and pre["payload_sha256"] == digest(canonical(proposal))
            and receipt["operation_id"] == operation_id and receipt["status"] == "complete"
            and receipt["intent_sha256"] == intent["intent_sha256"] and receipt["preview_sha256"] == preview_sha
            and receipt["payload_sha256"] == pre["payload_sha256"] and receipt["publisher"] == intent["publisher"]
            and changes_from_rows(receipt["files"]) == changes
            and all(f["state"] == "committed" for f in receipt["files"]), "ontology_readback",
            "The delivered owner receipt does not match the exact reviewed ontology intent.")
    delivered = repo.tree_entries(commit, list(changes))
    owned, found = {}, {}
    for item in proposal["changes"]:
        graph, records = graph_records(item["content"].encode())
        entry = delivered.get(item["path"])
        require(entry is not None, "ontology_readback", "The delivering commit lacks a published file.", path=item["path"])
        held, present = graph_records(repo.blob(entry))
        require({k: v for k, v in graph.items() if k != "@graph"} == {k: v for k, v in held.items() if k != "@graph"},
                "ontology_readback", "The delivered graph header differs from the owner's result.", path=item["path"])
        owned.update(records)
        found.update(present)
    differing = sorted(i for i in decision["affected_ids"] if owned.get(i) != found.get(i))
    require(not differing, "ontology_readback", "The delivering commit lacks a record exactly as the owner published it.",
            ontology_ids=differing[:20])
    bound = {"operation_id": operation_id, "preview_sha256": preview_sha, "delivered_in": commit}
    return complete(cp, row, key, bound, {"operation_id": operation_id, "receipt": receipt_path,
                                          "receipt_sha256": digest(receipt_raw), "delivered_in": commit,
                                          "lookup_ids": sorted(retained)})


def apply_ontology(cp, row, subject, request, *, local=False):
    repo = cp.repo
    decision = subject["ontology"]
    key = subject["id"] + "/ontology"
    existing = row["actions"].get(key)
    if existing and existing["status"] == "complete":
        return existing
    sources = primary_sources(repo, decision)
    require(request, "ontology_owner_pending", "Supply the ontology owner's reviewed preview, grant or actual receipt.",
            subject=subject["id"], sources=sources, affected_ids=decision["affected_ids"])
    operation_id = request.get("operation_id")
    require(isinstance(operation_id, str) and re.fullmatch(r"ONTOP-[A-Za-z0-9-]{4,100}", operation_id),
            "ontology_operation", "Select the exact stable ontology operation ID.")
    preview_sha = hash_value(request.get("preview_sha256"), "preview_sha256")
    if request["kind"] == "ontology-delivered":
        return delivered_ontology(cp, row, key, decision, sources, request, operation_id, preview_sha)
    journal_path = f"{CONTROL}/intents/{operation_id}.json"
    receipt_path = f"{CONTROL}/receipts/{operation_id}.json"
    intent_raw = raw(repo, journal_path, optional=True)
    intent = json.loads(intent_raw) if intent_raw else None
    bound = {"operation_id": operation_id, "preview_sha256": preview_sha}
    if request["kind"] == "ontology":
        proposal = request["proposal"] if local else local_json(repo, selected_file(repo, request["proposal"]))
        require(proposal["operation_id"] == operation_id and proposal["operation"] == "publish",
                "ontology_operation", "The proposal does not select the reviewed publication.")
        require(not intent or intent["proposal"] == proposal, "ontology_operation",
                "The approved proposal differs from the accepted owner intent.")
    else:
        require(intent, "ontology_receipt_pending", "The selected canonical owner intent is unavailable.")
        proposal = intent["proposal"]
    require(proposal["operation_id"] == operation_id and proposal["schema_version"] == 1,
            "ontology_operation", "Select the current ordinary canonical ontology publication or its actual receipt.")
    changes, retained = graph_delta(repo, proposal, decision, sources,
                                    {p: c.encode() if c is not None else None
                                     for p, c in intent["prior_contents"].items()} if intent else None)
    ensure_preimages(cp, row, changes, local=local)
    old_compile = product_preimages(repo, "compile") if not intent else None
    # A prepared action names the original owned output preimages. An already
    # completed external owner may contribute only files in its exact compile receipt.
    held = action_intent(cp, row, key, bound, before=old_compile)
    if not raw(repo, receipt_path, optional=True):
        require(request["kind"] == "ontology", "ontology_receipt_pending",
                "The selected ontology owner receipt is unavailable; finish exact recovery with its owner.")
        grant = request["grant"] if local else selected_file(repo, request["grant_file"])
        if intent:
            require(intent["preview"]["preview_sha256"] == preview_sha, "ontology_preview_changed",
                    "The accepted ontology review differs from the selected digest.")
            if local:
                article_ontology_owner(repo, "recover", operation_id=operation_id, grant=grant)
            else:
                owner(repo, "ontology", "recover", operation_id, "--grant-file", grant)
        else:
            if local:
                article_ontology_owner(repo, "publish", proposal=proposal, grant=grant, expected_preview_sha256=preview_sha)
            else:
                preview = owner(repo, "ontology", "preview", request["proposal"])
                require(preview.get("valid") is True and preview["preview_sha256"] == preview_sha,
                        "ontology_preview_changed", "The installed owner preview differs from the selected review.")
                owner(repo, "ontology", "publish", request["proposal"], "--grant-file", grant,
                      "--expected-preview-sha256", preview_sha)
    require(raw(repo, receipt_path, optional=True), "ontology_receipt_pending",
            "The ontology operation has no complete canonical receipt. Resume its exact owner recovery.",
            operation_id=operation_id)
    intent = local_json(repo, journal_path)
    receipt = local_json(repo, receipt_path)
    pre = intent["preview"]
    require(intent["proposal"] == proposal and intent["intent_sha256"] ==
            digest(canonical({k: v for k, v in intent.items() if k != "intent_sha256"}))
            and pre["valid"] is True and pre["preview_sha256"] == preview_sha ==
            digest(canonical({k: v for k, v in pre.items() if k != "preview_sha256"}))
            and pre["payload_sha256"] == digest(canonical(proposal))
            and receipt["operation_id"] == operation_id and receipt["status"] == "complete"
            and receipt["intent_sha256"] == intent["intent_sha256"] and receipt["preview_sha256"] == preview_sha
            and receipt["payload_sha256"] == pre["payload_sha256"] and receipt["publisher"] == intent["publisher"]
            and changes_from_rows(receipt["files"]) == changes
            and all(f["state"] == "committed" and current(repo, f["path"]) == f["sha256"]
                    for f in receipt["files"]), "ontology_readback",
            "The actual canonical files and receipt do not match the exact reviewed ontology intent.")
    require(receipt["projection"]["context"] == receipt["context"], "ontology_readback",
            "The publication's graph compilation context differs from its receipt.")
    if held["before"] is None:
        _, head = repo.head()
        paths = [receipt["projection"]["manifest"]["path"], *receipt["projection"]["outputs"]]
        prior_changes = collect_changes(row)
        old_compile = {path_name(p): prior_changes[p][1] if p in prior_changes else repo.tree_digest(head, p)
                       for p in paths}
    else:
        old_compile = held["before"]
    changes.update(product_changes(repo, "compile", old_compile, receipt["projection"]))
    changes.update({journal_path: [None, current(repo, journal_path)], receipt_path: [None, current(repo, receipt_path)]})
    return complete(cp, row, key, bound, {"operation_id": operation_id, "receipt": receipt_path,
                                          "receipt_sha256": current(repo, receipt_path),
                                          "compile_reused": True, "lookup_ids": sorted(retained)}, changes, local=local)


def canonical_record(repo, identifier):
    """Return one record from the canonical project and binding files, with its source digests checked."""
    config = local_json(repo, "ontology.yaml")
    found = [record for path in [*config["project_files"], *config["binding_files"]]
             for record in local_json(repo, path).get("@graph", []) if record.get("@id") == identifier]
    require(len(found) == 1, "ontology_lookup_pending", "The exact approved ontology ID could not be reopened.",
            ontology_id=identifier)
    record = dict(found[0])
    record["source_status"] = [{**source, "status": "current" if current(repo, source["path"]) == source["sha256"] else "stale"}
                               for source in record.get("sources", [])]
    return record


def wiki_page(repo, identifier):
    found = owner(repo, "ontology", "read", identifier)
    matches = found.get("results", [])
    cut = found.get("truncation", {})
    if found.get("status") == "ok" and not matches and cut.get("truncated") and cut.get("available_results") == 1:
        # The owner caps read output at 32,000 bytes, and a record with many relationships can exceed it.
        record = canonical_record(repo, identifier)
    else:
        require(found.get("status") == "ok" and len(matches) == 1 and matches[0]["@id"] == identifier,
                "ontology_lookup_pending", "The exact approved ontology ID could not be reopened.", ontology_id=identifier)
        record = matches[0]
    slug = re.sub(r"[^A-Za-z0-9_-]", "-", identifier.rsplit(":", 1)[-1])[:60] or "entity"
    path = f"ONTOLOGY/WIKI/{slug}-{digest(identifier.encode())[:12]}.md"
    data = raw(repo, path).decode()
    required = [identifier, record["definition"], *([record["scope_note"]] if record.get("scope_note") else [])]
    for source in record.get("source_status", []):
        require(source["status"] == "current", "wiki_source_pending", "A rendered citation is stale.", path=source["path"])
        required.extend([source["path"], source["locator"], source["sha256"]])
    require(all(text in data for text in required), "wiki_readback", "The rendered page omits the verified claim, limits or source.",
            path=path)
    return path, data


def wiki_links(repo):
    script = safe_file(repo.root, OWNER_SCRIPTS["ontology"])
    code = ("import json,sys\nfrom pathlib import Path\nsys.path.insert(0,sys.argv[1])\n"
            "from ontology_wiki import validate_links\n"
            "from ontology_core import read_json, safe_path, read_bytes\n"
            "root=Path(sys.argv[2])\n"
            "manifest=read_json(safe_path(root,'.sys4ai/ontology/manifests/build-wiki.json'))\n"
            "outputs={p:read_bytes(safe_path(root,p)) for p in manifest['outputs']}\n"
            "print(json.dumps(validate_links(root,outputs)))")
    try:
        result = subprocess.run([sys.executable, "-I", "-B", "-c", code, str(script.parent), str(repo.root)],
                                cwd=repo.root, capture_output=True, timeout=owner_timeout(45))
        value = json.loads(result.stdout)
    except (subprocess.TimeoutExpired, UnicodeError, ValueError) as exc:
        raise Hold("wiki_links_pending", "The installed generated link check could not be observed.") from exc
    require(result.returncode == 0 and value.get("valid") is True, "wiki_links_pending",
            "The installed wiki link checker found an unresolved target.", diagnostics=value.get("diagnostics"))


def generated(cp, row, operation, health, args=(), *, local=False):
    repo = cp.repo
    key = f"products/{operation}"
    existing = row["actions"].get(key)
    if existing and existing["status"] == "complete":
        return existing
    products = health["generated"]
    snapshot = health["context"]["snapshot_sha256"]
    bound = {"operation": operation, "snapshot_sha256": snapshot}
    if args:
        bound["selection"] = list(args)
    status = products[operation]["status"]
    if status == "current" and not existing:
        return complete(cp, row, key, bound, {"disposition": "already_current"}, local=local)
    state = existing or action_intent(cp, row, key, bound, before=product_preimages(repo, operation))
    require(state["bound"] == bound, "product_inputs_changed", "The selected generator inputs or selection changed.")
    result = None
    if status != "current":
        # The installed builder owns the preimage checks, write lock and rollback.
        result = owner(repo, "ontology", operation, *args)
        status = owner(repo, "ontology", "health", "--scope", "selected", accepts_degraded=True)["generated"][operation]["status"]
    require(status == "current", "product_pending", "The selected generated product remains stale.", operation=operation)
    changes = product_changes(repo, operation, state["before"], result)
    return complete(cp, row, key, bound, {"disposition": "rebuilt" if result else "recovered", "operation": operation},
                    changes, local=local)


def reindex(cp, row, request):
    repo = cp.repo
    key = "products/memory-index"
    prior = row["actions"].get(key)
    if prior and prior["status"] == "complete":
        return prior
    health = owner(repo, "memory", "health", "--scope", "selected", accepts_degraded=True)
    pending = [name for name in ("projection", "index", "backend")
               if health.get("components", {}).get(name, {}).get("ready") is False]
    if not pending:
        bound = prior["bound"] if prior else {"operation": "reindex"}
        return complete(cp, row, key, bound, {"disposition": "current"})
    require(request, "memory_index_pending", "The memory owner needs a current exact reindex grant.", components=pending)
    actor = text_value(request.get("actor"), "actor", 200)
    grant = selected_file(repo, request["grant_file"])
    payload = hash_value(request.get("payload_sha256"), "payload_sha256")
    bound = {"operation": "reindex", "payload_sha256": payload}
    if prior:
        require(request.get("operation_id"), "memory_index_recovery",
                "Observe the existing owner reindex operation before retrying.")
        result = owner(repo, "memory", "backend-recover", "--operation-id", request["operation_id"],
                       "--grant-file", grant, "--actor", actor)
    else:
        action_intent(cp, row, key, bound)
        result = owner(repo, "memory", "reindex", "--expected-payload-sha256", payload, "--grant-file", grant, "--actor", actor)
    require(result.get("ready") is True or result.get("status") in {"reindexed", "complete"},
            "memory_index_pending", "Current memory products still need owner verification.")
    return complete(cp, row, key, bound, {"disposition": "reindexed", "operation_id": result.get("operation_id")})


def link_args(request):
    require(request and request.get("selection") in {"project-default", "explicit"}, "memory_links_selection",
            "Provide the selected link-memory inputs, preserving the existing sidecar selection.")
    records = request.get("records", [])
    concepts = request.get("concepts", [])
    require(isinstance(records, list) and isinstance(concepts, list)
            and (request["selection"] == "explicit") == bool(records or concepts),
            "memory_links_selection", "Select the exact prior record and concept scope.")
    return [p for record in records for p in ("--record", path_name(record))] + [
        p for concept in concepts for p in ("--concept", text_value(concept, "concept", 300))]


def complete_source(cp, row, source):
    repo = cp.repo
    review_id = row["packet"].get("review_id")
    prior = next((g for g in cp.state["published_git"] if g["kind"] == "followup"
                  and g["linked_source"] == source and g.get("linked_review") == review_id), None)
    branch, head = repo.head()
    if prior:
        require(repo.ancestor(prior["source"], head), "followup_unreachable",
                "The recorded follow-up is outside this branch. Preserve it for reconciliation.", followup=prior["source"])
        followup = prior["source"]
    else:
        selected = []
        for path, (before, after) in sorted(collect_changes(row).items()):
            if before == after:
                continue
            require(current(repo, path) == after, "owner_delta_changed",
                    "An owner result changed before the follow-up commit.", path=path)
            require(repo.tree_digest(head, path) == before, "owner_preimage_changed",
                    "An intervening commit changed the selected follow-up path.", path=path)
            if before is None:
                ignored = repo.run("check-ignore", "--quiet", "--", path)
                require(ignored.returncode in {0, 1}, "ignore_check_failed",
                        "Git could not classify the owner result.", path=path)
                if ignored.returncode == 0:
                    continue
            selected.append({"path": path, "from": "worktree", "sha256": after,
                             "mode": "100644" if after is not None else None})
        result = None
        if selected:
            from project_commit_proof import write_proof
            selected.append(write_proof(cp, row, selected, head))
            message = f"Record project knowledge for {source[:12]}\n\nProject-Knowledge-Source: {source}\n"
            if review_id is not None:
                message += f"Project-Knowledge-Review: {review_id}\n"
            result = cp.commit({"branch": branch, "head": head, "entries": selected},
                               message, kind="followup", source=source, review_id=review_id)
            if result:
                cp.finish_commit(result)
        followup = result["source"] if result else None
    row["completion"] = {"source": source, "review_sha256": row["decision_sha256"], "followup": followup}
    cp.save()
    return row["completion"]


def advance(cp, args):
    from project_commit_flow import source_status
    if cp.state["git_transaction"]:
        result = cp.resume_commit()
        cp.finish_commit(result)
    row = review_row(cp, args.source)
    if row.get("completion"):
        return {"source": args.source, **source_status(row)}
    verified_packet(cp, row)
    require(row.get("decision"), "review_missing", "Complete the actual native source review first.")
    request = load_json(Path(args.action)) if args.action else None
    if request:
        require(request.get("kind") in {"admission", "memory", "ontology", "ontology-receipt", "ontology-delivered",
                                        "reindex", "link-memory"},
                "invalid_action", "Select an exact supported owner action.")
        if request["kind"] not in {"reindex", "link-memory"}:
            require(request.get("subject") in {s["id"] for s in row["decision"]["subjects"]},
                    "invalid_action", "Select a reviewed subject in this committed packet.")
    pending = []
    wiki = False
    lookup = set()
    expectations = []
    memory_changed = False
    ontology_changed = False
    for subject in row["decision"]["subjects"]:
        memory, ontology, render = [subject[key] for key in ("memory", "ontology", "wiki")]
        scoped = request if request and request.get("subject") == subject["id"] else None
        try:
            if memory["decision"] == "reuse":
                memory_reuse(cp, row, subject)
            elif memory["decision"] in {"publish", "supersede"}:
                saved = capture(cp, row, subject, scoped if scoped and scoped["kind"] == "memory" else None)
                memory_changed = memory_changed or bool(saved["changes"])
            elif memory["decision"] == "blocked":
                raise Hold("memory_review_blocked", memory["reason"])
        except Hold as error:
            pending.append({"subject": subject["id"], "component": "memory", **error.result})
        try:
            if ontology["decision"] == "publish":
                if scoped and scoped["kind"] == "admission":
                    admission(cp, row, subject, scoped)
                saved = apply_ontology(cp, row, subject, scoped if scoped and scoped["kind"] in {
                    "ontology", "ontology-receipt", "ontology-delivered"} else None)
                ontology_changed = ontology_changed or bool(saved["changes"])
                lookup.update(saved["result"]["lookup_ids"])
            elif ontology["decision"] == "blocked":
                raise Hold("ontology_review_blocked", ontology["reason"])
        except Hold as error:
            pending.append({"subject": subject["id"], "component": "ontology", **error.result})
        if render["decision"] == "blocked":
            pending.append({"subject": subject["id"], "component": "wiki", "code": "wiki_review_blocked", "message": render["reason"]})
        wiki = wiki or render["decision"] == "refresh"
        expectations.extend(render.get("expect", []))
    pending_memory = any(p["component"] == "memory" for p in pending)
    pending_ontology = any(p["component"] == "ontology" for p in pending)
    if memory_changed and not pending_memory:
        try:
            reindex(cp, row, request if request and request["kind"] == "reindex" else None)
        except Hold as error:
            pending.append({"component": "memory-index", **error.result})
    if wiki or ontology_changed or memory_changed:
        try:
            health = owner(cp.repo, "ontology", "health", "--scope", "selected", accepts_degraded=True)
            require(health.get("canonical_ready") is True, "ontology_not_ready",
                    "The installed ontology owner has unresolved canonical validation.")
            if (ontology_changed or wiki) and not pending_ontology:
                generated(cp, row, "build-wiki", health)
                wiki_links(cp.repo)
                for identifier in lookup | {text_value(item["id"], "expect.id", 300) for item in expectations}:
                    path, data = wiki_page(cp.repo, identifier)
                    for expectation in expectations:
                        if expectation["id"] == identifier:
                            require(all(text_value(text, "expect.contains") in data for text in expectation["contains"]),
                                    "wiki_readback", "The page does not answer the exact reviewed reader question.", path=path)
            links = health.get("assessment", {}).get("components", {}).get("link-memory", {})
            if (ontology_changed or memory_changed) and not (pending_ontology or pending_memory) and (
                    health["generated"]["link-memory"]["status"] != "current" and (
                        links.get("required") or health["generated"]["link-memory"]["status"] != "missing")):
                scoped_links = request if request and request["kind"] == "link-memory" else None
                prior = row["actions"].get("products/link-memory")
                args_link = prior["bound"].get("selection", []) if prior and not scoped_links else link_args(scoped_links)
                generated(cp, row, "link-memory", health, tuple(args_link))
        except Hold as error:
            pending.append({"component": "ontology-products", **error.result})
    if pending:
        return {**source_status(row), "status": "pending", "source": args.source, "pending": pending}
    complete_source(cp, row, args.source)
    return {"source": args.source, **source_status(row)}

