"""Portable Git evidence for exact follow-ups and final review."""
from __future__ import annotations

from copy import deepcopy
import hashlib
import json
import os
from pathlib import Path
import re
import unicodedata

from project_commit_git import (
    OBJECT_LIMIT, OPERATION_FIELDS, ROW_FIELDS, SCOPE_FIELDS, Hold, SHA256, ScopedCheckpoint,
    checked_reference, decode_json, digest, encode, exact, file_bytes, key_for, path_name,
    record, reference, require, review_identity, safe_file, typed,
)


RECEIPTS = "control_records/project-commit/followups"
MEMORY_JOURNALS = ".sys4ai/memory/maintenance/transactions"
ONTOLOGY_CONTROL = "control_records/ontology"
ARTICLE_RECEIPT = "project-commit-article-followup"
PRODUCTS = {
    "compile": ".sys4ai/ontology/compiled/",
    "build-wiki": "ONTOLOGY/WIKI/",
    "link-memory": ".sys4ai/ontology/links/",
}


def receipt_path(source, review_id=None):
    if review_id is not None:
        require(re.fullmatch(r"research-[0-9a-f]{64}", review_id), "followup_receipt",
                "The publication review handle is invalid.")
    return f"{RECEIPTS}/{source}{'-' + review_id if review_id else ''}.json"


def read_blob(repo, tree, relative):
    return repo.blob(repo.tree_entries(tree, [relative]).get(relative))


def read_object(repo, tree, relative):
    data = repo.blob(repo.tree_entries(tree, [relative]).get(relative), limit=16_000_000)
    require(data is not None, "followup_receipt", "The portable receipt's canonical evidence is missing.", path=relative)
    value = decode_json(data)
    require(isinstance(value, dict), "followup_receipt", "The portable owner evidence must be an object.", path=relative)
    return value


def mode(entry):
    return entry.mode if entry else None


def write_proof(cp, row, selected, parent):
    repo = cp.repo
    packet = row["packet"]
    source = packet["source"]
    review_id = packet.get("review_id")
    path = receipt_path(source, review_id)
    prior = repo.tree_entries(parent, [p["path"] for p in selected])
    chosen = {p["path"] for p in selected}
    actions = []
    changes = {}
    for name, action in sorted(row["actions"].items(), key=lambda item: item[1].get("sequence", 0)):
        deltas = {}
        if action["status"] != "complete":
            continue
        for relative, pair in sorted(action["changes"].items()):
            before, after = pair
            if relative in chosen and before != after:
                deltas[relative] = pair
                previous = changes[relative]["before_sha256"] if relative in changes else before
                changes[relative] = {"before_sha256": previous, "sha256": after,
                                     "before_mode": mode(prior.get(relative)), "mode": "100644" if after else None}
        if deltas:
            owner = action["result"]
            anchor = owner.get("journal") if name.endswith("/memory") else owner.get("receipt")
            actions.append({"name": name, "changes": deltas, "owner_receipt": anchor,
                            "bound_sha256": digest(encode(action["bound"])),
                            "result_sha256": digest(encode(owner))})
    sources = {subject["id"]: subject["ontology"]["sources"] for subject in row["decision"]["subjects"]
               if subject["ontology"]["decision"] == "publish"}
    article = packet.get("article")
    if article:
        sources = {"article": list({encode(ref): ref for finding in row["decision"]["findings"]
                                   if finding["decision"] == "publish" for ref in finding["sources"]}.values())}
    proof = {"schema_version": 1, "kind": "project-commit-followup", "project_id": cp.project,
             "source": source, "source_tree": packet["tree"], "source_parents": packet["parents"], "parent": parent,
             **{k: row[k] for k in ("packet_sha256", "decision_sha256", "native_completion_sha256")},
             "actions": actions, "changes": changes, "primary_sources": sources}
    if article:
        proof.update(kind=ARTICLE_RECEIPT, article_id=article["article_id"])
        article_portable(proof, {p: file_bytes(safe_file(repo.root, p), limit=4_000_000) for p in chosen})
    if review_id is not None:
        proof["review_id"] = review_id
    require(set(changes) == chosen, "followup_scope", "The portable receipt must account for each selected Git path.")
    require(repo.tree_digest(parent, path) is None, "followup_exists", "The selected parent already has a follow-up receipt.")
    target = safe_file(repo.root, path)
    target.parent.mkdir(parents=True, exist_ok=True)
    raw = encode(proof)
    try:
        with os.fdopen(os.open(target, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o644), "wb") as stream:
            stream.write(raw)
            stream.flush()
            os.fsync(stream.fileno())
    except FileExistsError:
        require(file_bytes(target, limit=4_000_000) == raw, "followup_receipt_conflict",
                "The selected receipt path contains another version. Preserve it for review.", path=path)
    return {"path": path, "from": "worktree", "sha256": digest(raw), "mode": "100644"}


def valid_hash(value, *, optional=False):
    return value is None and optional or isinstance(value, str) and SHA256.fullmatch(value)


def article_portable(proof, evidence):
    article_id = proof.get("article_id")
    private = (b"MEMORY/", b".sys4ai/memory/", b"control_records/memory/",
               b".sys4ai/ontology/links/", b"/link-memory.json", b".sys4ai/project-commit/article-owner/")
    require(isinstance(article_id, str) and re.fullmatch(r"[a-z0-9][a-z0-9-]{0,79}", article_id)
            and set(proof["primary_sources"]) == {"article"}
            and all(ref["path"].startswith(f"Research/Problems/{article_id}/") for ref in proof["primary_sources"]["article"])
            and all(action["name"] in {"article/admission", "article/ontology"} for action in proof["actions"])
            and all(path == "ontology.yaml" or path.startswith("ONTOLOGY/modules/project/")
                    or re.fullmatch(r"control_records/ontology/(?:intents|receipts)/ONTOP-article-[a-f0-9]{48}\.json", path)
                    for path in evidence)
            and all(marker not in value for value in [encode(proof), *evidence.values()] for marker in private),
            "article_followup_private", "Portable article proof may include exact public source and canonical ontology deltas only.")


def check_product(repo, commit, op, deltas):
    manifest_path = f".sys4ai/ontology/manifests/{op}.json"
    manifest = read_object(repo, commit, manifest_path)
    require(manifest.get("schema_version") == 1 and manifest.get("operation") == op,
            "followup_receipt", "The generated product manifest does not identify this owner operation.")
    allowed = {**manifest["outputs"], manifest_path: repo.tree_digest(commit, manifest_path)}
    require(all(p in allowed and allowed[p] == after and (p.startswith(PRODUCTS[op]) or p == manifest_path)
                for p, (_, after) in deltas.items()), "followup_receipt",
            "The generated manifest does not account for the exact follow-up delta.", operation=op)


def check_memory(repo, commit, deltas, journal):
    require(isinstance(journal, str) and re.fullmatch(
        re.escape(MEMORY_JOURNALS) + r"/MEMOP-[A-Za-z0-9-]{4,100}\.json", journal
    ) and journal in deltas, "followup_receipt", "The follow-up lacks its selected memory journal.")
    value = read_object(repo, commit, journal)
    receipt = value["receipt"]
    require(value["state"] == receipt["state"] == "complete" and receipt["journal_path"] == journal
            and receipt["operation_id"] == value["operation_id"] == Path(journal).stem,
            "followup_receipt", "The canonical memory journal does not record a complete operation.")
    paths = {row["path"]: [row["expected_sha256"], row["reviewed_record_sha256"]]
             for row in value["payload"]["changes"]}
    records = {row["path"]: row["sha256"] for row in receipt["records"] if row["state"] == "committed"}
    require(set(deltas) == {journal, *paths} and all(p.startswith("MEMORY/") and pair == deltas[p]
            and records.get(p) == pair[1] for p, pair in paths.items()), "followup_receipt",
            "The memory journal does not match the exact changed record bytes.")


def check_ontology(repo, commit, deltas, receipt_path):
    require(isinstance(receipt_path, str) and re.fullmatch(
        re.escape(ONTOLOGY_CONTROL) + r"/receipts/ONTOP-[A-Za-z0-9-]{4,100}\.json", receipt_path
    ) and receipt_path in deltas, "followup_receipt", "The follow-up lacks its canonical ontology receipt.")
    operation = Path(receipt_path).stem
    intent_path = f"{ONTOLOGY_CONTROL}/intents/{operation}.json"
    require(intent_path in deltas, "followup_receipt", "The follow-up lacks its reviewed ontology intent.")
    receipt = read_object(repo, commit, receipt_path)
    intent = read_object(repo, commit, intent_path)
    require(receipt["status"] == "complete" and receipt["operation_id"] == operation
            and intent["proposal"]["operation_id"] == operation and receipt["intent_sha256"] == intent["intent_sha256"]
            and receipt["preview_sha256"] == intent["preview"]["preview_sha256"],
            "followup_receipt", "The ontology receipt differs from the accepted preview and intent.")
    owned = {row["path"]: [row["before_sha256"], row["sha256"]] for row in receipt["files"]
             if row["state"] == "committed"}
    require(owned and all(p.startswith(("ONTOLOGY/modules/project/", "ONTOLOGY/bindings/"))
                         and deltas.get(p) == pair for p, pair in owned.items()),
            "followup_receipt", "The ontology intent does not bind the selected canonical path deltas.")
    generated = {p: pair for p, pair in deltas.items() if p not in {receipt_path, intent_path, *owned}}
    projection = receipt["projection"]
    manifest = projection["manifest"]
    allowed = {**projection["outputs"], manifest["path"]: manifest["sha256"]}
    require(projection["status"] == "complete" and projection["operation"] == "compile"
            and manifest["path"] == ".sys4ai/ontology/manifests/compile.json"
            and all(p in allowed and allowed[p] == after and (p.startswith(PRODUCTS["compile"]) or p == manifest["path"])
                    for p, (_, after) in generated.items()), "followup_receipt",
            "The publication receipt does not verify each exact compiled delta.")
    return intent


def check_admission(repo, parent, commit, source_info, sources, deltas, intents, *, article_id=None):
    require("ontology.yaml" in deltas and isinstance(sources, list) and sources,
            "followup_receipt", "The source admission lacks its exact configuration and evidence.")
    before = read_object(repo, parent, "ontology.yaml")
    after = read_object(repo, commit, "ontology.yaml")
    added = set(after["source_allowlist"]) - set(before["source_allowlist"])
    modules = set(after["project_files"]) - set(before["project_files"])
    source_paths = {s["path"] for s in sources
                    if s["revision"] in {source_info["source"], *source_info["parents"]}
                    and repo.tree_digest(s["revision"], path_name(s["path"])) == s["sha256"]}
    article_graph = f"ONTOLOGY/modules/project/articles/{article_id}.jsonld"
    require((added or article_id and modules == {article_graph}) and added <= source_paths
            and (not article_id or not modules or modules == {article_graph})
            and set(deltas) == {"ontology.yaml", *modules}
            and [p for p in after["source_allowlist"] if p not in added] == before["source_allowlist"]
            and [p for p in after["project_files"] if p not in modules] == before["project_files"]
            and {k: v for k, v in before.items() if k not in {"source_allowlist", "project_files"}}
                == {k: v for k, v in after.items() if k not in {"source_allowlist", "project_files"}},
            "followup_receipt", "The exact source admission exceeds its reviewed scope.")
    for p in modules:
        original = next((intent["prior_contents"][p].encode() for intent in intents
                         if intent["prior_contents"].get(p) is not None), None)
        if original is None:
            original = read_blob(repo, commit, p)
        require(p.startswith("ONTOLOGY/modules/project/") and deltas[p] == [None, digest(original)]
                and json.loads(original) == {"@context": after["context"]["path"], "@graph": []},
                "followup_receipt", "The separate project graph admission lacks its verified empty predecessor.", path=p)


def check_actions(repo, proof, source, commit, parent):
    combined = {}
    admitted, intents = [], []
    for action in proof["actions"]:
        name, deltas = action["name"], action["changes"]
        require(deltas and valid_hash(action["bound_sha256"]) and valid_hash(action["result_sha256"]),
                "followup_receipt", "The portable proof lacks exact reviewed action versions.")
        anchor = action["owner_receipt"]
        subject, sep, kind = name.partition("/")
        require(subject and sep and kind, "followup_receipt", "The owner action has no identified scope.")
        if subject == "products" and kind in {"build-wiki", "link-memory"}:
            check_product(repo, commit, kind, deltas)
        elif kind == "memory":
            check_memory(repo, commit, deltas, anchor)
        elif kind == "ontology":
            intents.append(check_ontology(repo, commit, deltas, anchor))
        elif kind == "admission":
            require(isinstance(anchor, dict) and path_name(anchor["path"]) and valid_hash(anchor["sha256"])
                    and valid_hash(anchor["evidence_sha256"]) and anchor["kind"] in {"director", "manager"}
                    and isinstance(anchor["actor"], str) and anchor["actor"].startswith("/root")
                    and isinstance(anchor["operation_id"], str) and anchor["operation_id"],
                    "followup_receipt", "The source admission must bind exact owner evidence.")
            admitted.append((deltas, proof["primary_sources"].get(subject)))
        else:
            raise Hold("followup_receipt", "The portable proof contains an unsupported owner scope.")
        for relative, (before, after) in deltas.items():
            require(path_name(relative) in proof["changes"] and valid_hash(before, optional=True) and before != after
                    and valid_hash(after, optional=True), "followup_receipt", "The action contains an unselected Git path.")
            if relative in combined:
                require(combined[relative][1] == before, "followup_receipt", "Owner action preimages do not compose.")
                before = combined[relative][0]
            combined[relative] = [before, after]
    for deltas, sources in admitted:
        check_admission(repo, parent, commit, source, sources, deltas, intents,
                        article_id=proof.get("article_id") if proof["kind"] == ARTICLE_RECEIPT else None)
    require(combined == {p: [row["before_sha256"], row["sha256"]] for p, row in proof["changes"].items()},
            "followup_receipt", "Reviewed owner actions do not cover the exact complete Git delta.")


def verify_followup(repo, project, commit):
    """Trust an exact observed object and scoped receipts or return ordinary input."""
    try:
        message = repo.line("show", "--no-show-signature", "-s", "--format=%B", commit)
        source_lines = [line for line in message.splitlines() if line.startswith("Project-Knowledge-Source: ")]
        if len(source_lines) != 1:
            return False
        source_id = repo.oid(source_lines[0].split(" ", 1)[1])
        review_lines = [line for line in message.splitlines() if line.startswith("Project-Knowledge-Review: ")]
        if len(review_lines) > 1:
            return False
        review_id = review_lines[0].split(" ", 1)[1] if review_lines else None
        path = receipt_path(source_id, review_id)
        if not repo.tree_entries(commit, [path]):
            return False
        proof = read_object(repo, commit, path)
        info = repo.commit_info(commit)
        source = repo.commit_info(source_id)
        require(len(info["parents"]) == 1, "followup_receipt", "A generated follow-up has exactly one parent.")
        parent = info["parents"][0]
        require(source_id != commit and repo.ancestor(source_id, parent) and proof["parent"] == parent
                and proof["source"] == source_id and proof["source_tree"] == source["tree"]
                and proof["source_parents"] == source["parents"] and proof["project_id"] == project
                and proof["schema_version"] == 1 and proof["kind"] in {"project-commit-followup", ARTICLE_RECEIPT}
                and proof.get("review_id") == review_id and (review_id is None or proof["kind"] == ARTICLE_RECEIPT)
                and all(valid_hash(proof[key]) for key in ("packet_sha256", "decision_sha256", "native_completion_sha256")),
                "followup_receipt", "The reviewed source or parent does not match the follow-up proof.")
        changes = proof["changes"]
        paths = [path, *changes]
        before = repo.tree_entries(parent, paths)
        after = repo.tree_entries(commit, paths)
        require(changes and path not in changes and path not in before and entry_mode(after, path) == "100644"
                and set(paths) == {row["path"] for row in repo.diff(parent, commit)},
                "followup_receipt", "The exact Git diff contains a missing or unreviewed path.")
        for p, row in changes.items():
            require(path_name(p) == p and row ==
                    {"before_sha256": digest(repo.blob(before.get(p))), "sha256": digest(repo.blob(after.get(p))),
                     "before_mode": mode(before.get(p)), "mode": mode(after.get(p))},
                    "followup_receipt", "The reviewed change bytes or Git modes differ.", path=p)
        if proof["kind"] == ARTICLE_RECEIPT:
            article_portable(proof, {p: repo.blob(after[p], limit=4_000_000) for p in changes})
        check_actions(repo, proof, source, commit, parent)
        return True
    except (Hold, OSError, TypeError, KeyError, ValueError, AttributeError):
        return False


def entry_mode(entries, path):
    return mode(entries.get(path))



FINAL_REVIEW = "final_review_evidence"
FINAL_FIELDS = {"project", "git_object_format", "source", "final", "scope", "reviews", "publication"}
GIT_FILE_MODES = (None, "100644", "100755", "120000", "160000")
COMMIT_READ_LIMIT = 1_000_000


def _review_name(value, code):
    require(isinstance(value, str) and re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_./:-]{0,199}", value),
            code, "Select the exact affected review or publication owner.")
    return value


def _scope_paths(paths, code):
    require(isinstance(paths, list), code, "Select the exact path roster.")
    prefixes = {}
    for path in paths:
        path_name(path)
        components = path.split("/")
        for end in range(1, len(components) + 1):
            prefix = "/".join(components[:end])
            folded = unicodedata.normalize("NFC", prefix.casefold())
            require(prefixes.setdefault(folded, prefix) == prefix, code,
                    "The selected paths alias in a receiving checkout.", path=path)
    require(len(paths) == len(set(paths)), code, "The exact path roster has repeated entries.")


def _publication(selection):
    exact(selection, {"owner", "receipt"}, "final_review_acceptance")
    _review_name(selection["owner"], "final_review_acceptance")
    checked_reference(selection["receipt"])
    return selection


def _identity_fields(repo, identity):
    exact(identity, {"source", "tree", "parents"}, "final_review_identity")
    require(isinstance(identity["parents"], list), "final_review_identity",
            "Select the exact ordered Git parents.")
    for oid in (identity["source"], identity["tree"], *identity["parents"]):
        repo.oid(oid)


def _accepted_receipt(cp, selection, reopen_acceptance):
    selection = deepcopy(_publication(selection))
    accepted = deepcopy(reopen_acceptance(deepcopy(selection)))
    exact(accepted, FINAL_FIELDS - {"git_object_format"}, "final_review_acceptance")
    require(accepted["project"] == cp.project and accepted["publication"] == selection,
            "final_review_acceptance", "Reopen the current publication owner's exact outcome.")
    repo = cp.repo
    _identity_fields(repo, accepted["source"])
    _identity_fields(repo, accepted["final"])
    scope = exact(accepted["scope"], {"kind", "basis", "changes", "dependencies"}, "final_review_scope")
    _review_name(scope["kind"], "final_review_scope")
    repo.oid(scope["basis"])
    changes, dependencies = scope["changes"], scope["dependencies"]
    require(isinstance(changes, list) and isinstance(dependencies, list), "final_review_scope",
            "Select the exact changed paths and committed dependencies.")
    for change in changes:
        exact(change, {"path", "before_sha256", "sha256", "before_mode", "mode"}, "final_review_scope")
        for hash_key, mode_key in (("before_sha256", "before_mode"), ("sha256", "mode")):
            require(change[mode_key] in GIT_FILE_MODES
                    and (change[hash_key] is None if change[mode_key] is None else valid_hash(change[hash_key])),
                    "final_review_scope", "Each Git mode and blob digest must bind the same exact version.")
    for dependency in dependencies:
        exact(dependency, {"path", "sha256"}, "final_review_scope")
        require(valid_hash(dependency["sha256"]), "final_review_scope",
                "Select the exact committed source dependency digest.")
    paths = [row["path"] for row in changes]
    dependency_paths = [row["path"] for row in dependencies]
    _scope_paths(paths, "final_review_scope")
    _scope_paths(dependency_paths, "final_review_scope")
    require(dependency_paths == sorted(dependency_paths), "final_review_scope",
            "Select committed source dependencies in path order.")

    reviews = accepted["reviews"]
    require(isinstance(reviews, list) and reviews, "final_review_incomplete",
            "Reopen the complete selected review roster.", scope=scope["kind"])
    keys, covered, context_paths = [], set(), set()
    for row in reviews:
        exact(row, {"kind", "partition", "source", "paths", "input_sha256", "decision_sha256", "context",
                    "evidence"}, "final_review_receipt")
        key = tuple(_review_name(row[name], "final_review_receipt") for name in ("kind", "partition"))
        keys.append(key)
        repo.oid(row["source"])
        _scope_paths(row["paths"], "final_review_scope")
        covered.update(row["paths"])
        require(valid_hash(row["input_sha256"]) and valid_hash(row["decision_sha256"])
                and isinstance(row["context"], dict) and all(valid_hash(value) for value in row["context"].values()),
                "final_review_receipt", "Bind the exact review input, decision and receiving context.",
                review_kind=key[0], partition=key[1])
        context_paths.update(row["context"])
        evidence = row["evidence"]
        if key[0] == "project-commit":
            exact(evidence, {"review_key", "row", "receipt", "result"}, "final_review_receipt")
            require(valid_hash(evidence["review_key"]), "final_review_receipt",
                    "Select the exact original indexed review.")
            for name in ("row", "receipt", "result"):
                checked_reference(evidence[name])
        else:
            # The protected acceptance reader reopens each external owner outcome.
            _publication(evidence)
    require(keys == sorted(set(keys)) and covered == set(paths), "final_review_scope",
            "The complete current review roster must cover the exact affected paths.", scope=scope["kind"])
    _scope_paths(list(set(paths) | set(dependency_paths) | context_paths), "final_review_scope")
    return typed(FINAL_REVIEW, git_object_format={40: "sha1", 64: "sha256"}[repo.oid_size], **accepted)


def _raw_commit_info(repo, oid, object_format):
    repo.oid(oid)
    kind = repo.line("cat-file", "-t", oid)
    require(kind == "commit", "final_review_identity", "Select an actual full Git commit object.")
    size = int(repo.line("cat-file", "-s", oid))
    require(size <= COMMIT_READ_LIMIT, "final_review_history", "The exact Git commit exceeds the supported read bound.")
    raw = repo.git("cat-file", "commit", oid)
    header, sep, _ = raw.partition(b"\n\n")
    lines = header.splitlines()
    prefix = ("commit " + str(len(raw)) + "\0").encode()
    require(len(raw) == size and sep and lines and lines[0].startswith(b"tree ")
            and hashlib.new(object_format, prefix + raw).hexdigest() == oid,
            "final_review_identity", "The actual Git commit header or object digest changed.")
    tree = repo.oid(lines[0][5:].decode("ascii"))
    parents = [repo.oid(line[7:].decode("ascii")) for line in lines[1:] if line.startswith(b"parent ")]
    result = {"source": oid, "tree": tree, "parents": parents}
    objects = [f"{tree} tree", *(f"{parent} commit" for parent in parents)]
    kinds = repo.git("cat-file", "--batch-check=%(objectname) %(objecttype)",
                     data=("\n".join(item.split()[0] for item in objects) + "\n").encode())
    require(kinds.decode("ascii").splitlines() == objects and repo.commit_info(oid) == result,
            "final_review_history", "The current graph omits or changes the exact Git tree or ordered parents.")
    return result


def _open_final_objects(repo, receipt, observed_final):
    scope = receipt["scope"]
    selected_final = receipt["final"]
    require(repo.oid(observed_final) == selected_final["source"], "final_review_identity",
            "Reopen acceptance for the independently observed final Git object.", scope=scope["kind"])
    require(not os.path.lexists(repo.common / "info/grafts"), "final_review_history",
            "Reopen the actual commit graph without grafted ancestry.", scope=scope["kind"])
    selected = {scope["basis"], observed_final, receipt["source"]["source"],
                *(row["source"] for row in receipt["reviews"])}
    try:
        objects = {oid: _raw_commit_info(repo, oid, receipt["git_object_format"]) for oid in sorted(selected)}
        reachable = all(oid == observed_final or repo.ancestor(oid, observed_final) for oid in objects)
    except Hold as exc:
        if exc.result["code"] in {"final_review_identity", "invalid_object"}:
            raise
        raise Hold("final_review_history", "Reopen the exact Git history needed for this review.",
                   scope=scope["kind"], cause=exc.result["code"]) from exc
    require(reachable, "final_review_history", "The accepted sources and basis must reach the exact final object.",
            scope=scope["kind"])
    require(all(objects[receipt[name]["source"]] == receipt[name] for name in ("source", "final")),
            "final_review_identity", "The exact reviewed commit, tree or ordered parents changed.",
            scope=scope["kind"])
    return objects


def _check_final_delta(repo, receipt):
    scope = receipt["scope"]
    basis, final = scope["basis"], receipt["final"]["source"]
    changes = {row["path"]: row for row in scope["changes"]}
    actual = {row["path"] for row in repo.diff(basis, final)}
    require(actual == changes.keys(), "final_review_scope", "Reopen the complete exact final delta.",
            scope=scope["kind"], missing=sorted(changes.keys() - actual)[:20],
            unreviewed=sorted(actual - changes.keys())[:20])
    paths = list(changes)
    before, after = repo.tree_entries(basis, paths), repo.tree_entries(final, paths)
    for path, row in changes.items():
        require(all(row[mode_key] == mode(entries.get(path))
                    and row[hash_key] == digest(repo.blob(entries.get(path), limit=OBJECT_LIMIT))
                    for entries, mode_key, hash_key in ((before, "before_mode", "before_sha256"),
                                                       (after, "mode", "sha256"))),
                "final_review_scope", "The affected mode or blob changed.", scope=scope["kind"], path=path)
    dependencies = {row["path"]: row["sha256"] for row in scope["dependencies"]}
    for oid in {receipt["source"]["source"], final}:
        entries = repo.tree_entries(oid, list(dependencies))
        for path, expected in dependencies.items():
            require(digest(repo.blob(entries.get(path), limit=OBJECT_LIMIT)) == expected,
                    "final_review_scope", "Reopen the affected exact source dependency.",
                    scope=scope["kind"], path=path)


def _indexed_record(cp, view, dependencies, index, key, kind, fields, expected=None):
    ref = cp.store.lookup(view, index, key)
    require(ref is not None and (expected is None or ref == expected), "final_review_origin",
            "The current exact indexed origin evidence is unavailable.")
    raw = cp.store.get_bytes(ref)
    value = record(decode_json(raw), kind, fields)
    require(encode(value) == raw, "final_review_origin", "The original checkpoint record is not canonical.")
    dependencies.add((index, key))
    return ref, value


def _original_review_result(cp, view, dependencies, stored, packet, row, expected):
    operation_id = stored["operation_id"]
    require(valid_hash(operation_id), "final_review_origin",
            "Reopen a review with an attributable original operation.")
    op_ref, op = _indexed_record(cp, view, dependencies, "operations", operation_id,
                                "operation", OPERATION_FIELDS)
    scope = exact(op["scope"], SCOPE_FIELDS, "final_review_origin")
    require(op["id"] == operation_id and scope["worktree_id"] == stored["scope"]
            and scope["branch"] == packet["branch"], "final_review_origin",
            "The exact Git operation belongs to a different review scope.")
    require(op["phase"] == "complete" and op["result_id"] == key_for("result", operation_id),
            "final_review_incomplete", "Reconcile the original review operation before reusing its result.",
            operation_id=operation_id)
    _, request_row = _indexed_record(cp, view, dependencies, "requests", op["request_key"], "request",
                                     {"operation_id", "intent"})
    require(request_row == typed("request", operation_id=operation_id, intent=op["intent"]),
            "final_review_origin", "The exact historical request does not join the review operation.")
    intent = record(cp.store.get(op["intent"]), "intent",
                    {"operation_kind", "exact_request_sha256", "legacy_request_sha256", "request", "inputs", "payload"})
    request = exact(intent["request"], {"kind", "arguments", "inputs", "basis"}, "final_review_origin")
    method = request["kind"]
    require(intent["operation_kind"] == method and intent["payload"] == request["arguments"]
            and intent["inputs"] == request["inputs"] and intent["exact_request_sha256"] == digest(encode(request))
            and request["arguments"].get("source") == stored["key"]
            and op["request_key"] == key_for("request", cp.family["family_id"], op["family_epoch"],
                stored["scope"], scope["worktree_epoch"], scope["branch"], scope["index_slot"],
                method, op["intent"]["sha256"], op["original_authority"]["sha256"]),
            "final_review_origin", "The historical owner request does not identify the exact reviewed source.")
    author = record(cp.store.get(op["original_authority"]), "authority",
                    {"route", "owner", "immutable_selection", "policy_context", "effect_scope",
                     "goal_intent", "task_binding", "grant_generation", "actor", "grant", "observation"})
    grant = reference(encode({name: request[name] for name in ("arguments", "inputs")}))
    require(author["route"] == method and author["owner"] == cp.project and author["effect_scope"] == stored["scope"]
            and author["grant"] == grant, "final_review_origin",
            "The exact original authorization does not bind the reviewed owner request.")
    _, result = _indexed_record(cp, view, dependencies, "results", op["result_id"], "result",
                                {"result_id", "operation_id", "operation", "request_key", "original_authority",
                                 "observed", "owner_receipts", "legacy_row"}, expected)
    require(result["result_id"] == op["result_id"] and result["operation"] == op_ref
            and result["operation_id"] == operation_id and result["request_key"] == op["request_key"]
            and result["original_authority"] == op["original_authority"], "final_review_origin",
            "The original terminal result does not join its exact operation and authorization.")
    observed = result["observed"]
    if method == "session_article":
        require(observed.get("state") == "complete", "final_review_incomplete",
                "Reopen the exact completed article session outcome.")
        observed = observed["outcome"]
    require(observed.get("source") == packet["source"] and observed.get("review_id") == packet.get("review_id"),
            "final_review_origin", "The original terminal result identifies different review evidence.")
    article = "article" in packet
    if method == "record-review":
        completed = (article and row["article_publication"]["state"] == "none"
                     and observed.get("status") == "review_recorded"
                     and observed.get("actor") == row["decision"]["actor"]
                     and observed.get("decision_sha256") == row["decision_sha256"])
    else:
        completed = (method in ("advance", "session_article", "article-followup")
                     and observed.get("status") == "complete"
                     and (observed.get("review_sha256") == row["decision_sha256"]
                          and observed.get("git") == row["article_publication"]["git"] if article
                          else observed.get("completion") == row["completion"]))
    require(completed, "final_review_incomplete",
            "The exact original operation lacks a matching passing terminal result.")


def _check_indexed_review(cp, view, dependencies, requested, info, final):
    repo, pinned = cp.repo, requested["evidence"]
    key = pinned["review_key"]
    _, stored = _indexed_record(cp, view, dependencies, "reviews", key, "review", ROW_FIELDS, pinned["row"])
    row = stored["record"]
    packet, decision, completed = row["packet"], row["decision"], row["completion"]
    require(isinstance(completed, dict) and isinstance(decision, dict) and bool(row.get("native_completion")),
            "final_review_incomplete", "Complete the original reviewer and owner work.")
    input_key = review_identity(row)
    packet_sha = digest(encode(packet))
    decision_sha = digest(encode(decision))
    actor = decision["actor"]
    native = row["native_completion"]
    require(key == key_for("review", input_key) and packet_sha == row["packet_sha256"]
            and decision_sha == row["decision_sha256"] == requested["decision_sha256"] == completed["review_sha256"]
            and decision["packet_sha256"] == packet_sha and input_key == requested["input_sha256"]
            and packet["source"] == completed["source"] == decision["source"] == requested["source"]
            and stored["key"] == packet.get("review_id", packet["source"])
            and actor == row["native"]["actor"] == native["agent_name"]
            and valid_hash(row["native_completion_sha256"])
            and isinstance(native["agent_status"].get("completed"), str) and native["agent_status"]["completed"],
            "final_review_origin", "The selected original packet, native completion and exact decision disagree.")
    require(all(subject[component]["decision"] != "blocked" for subject in decision["subjects"]
                for component in ("memory", "ontology", "wiki"))
            and all(finding["decision"] != "blocked" for finding in decision.get("findings", [])),
            "final_review_incomplete", "Resolve the original blocked review before reuse.")

    evidence_key = key_for("review_evidence", input_key, packet_sha, completed)
    evidence = typed("review_evidence", evidence_id=evidence_key, review_input=input_key, packet=packet,
                     decision=decision, native_completion=native, final_identity=info,
                     owner_receipts=row["actions"], completion=completed)
    _, observed_evidence = _indexed_record(cp, view, dependencies, "evidence", evidence_key, "review_evidence",
              set(evidence) - {"schema_version", "kind"}, pinned["receipt"])
    require(observed_evidence == evidence, "final_review_origin",
            "The original immutable evidence does not match the current review.")
    _original_review_result(cp, view, dependencies, stored, packet, row, pinned["result"])

    published_paths = set()
    followup = completed["followup"]
    if "article" in packet:
        article_git = row["article_publication"]["git"]
        if article_git["state"] == "committed":
            followup = article_git["commit"]
    if followup is not None:
        require(verify_followup(repo, cp.project, repo.oid(followup)) and repo.ancestor(followup, final),
                "final_review_origin", "The exact original owner follow-up is unavailable in final history.")
        selected_receipt = read_object(repo, followup, receipt_path(packet["source"], packet.get("review_id")))
        require(all(selected_receipt[name] == row[name]
                    for name in ("packet_sha256", "decision_sha256", "native_completion_sha256")),
                "final_review_origin", "The committed owner follow-up belongs to different review evidence.")
        published_paths = {change["path"] for change in repo.diff(repo.commit_info(followup)["parents"][0], followup)}
    require(packet["project_id"] == cp.project and packet["baseline"] == view.manifest["baseline"]
            and {name: packet[name] for name in info} == info
            and all(requested["context"].get(path) == sha for path, sha in packet["context_files"].items()),
            "final_review_origin", "The stock review's exact source or applicability inputs changed.")
    selected = {item["path"] for item in packet["article"]["files"]} if "review_id" in packet else None
    differences = [{"parent": parent, "changes": [item for item in repo.diff(parent, info["source"])
                    if selected is None or item["path"] in selected]} for parent in info["parents"] or [None]]
    require(packet["differences"] == differences
            and set(packet["paths"]) == {item["path"] for diff in differences for item in diff["changes"]}
            and set(requested["paths"]) <= set(packet["paths"]) | published_paths,
            "final_review_origin", "The original committed review does not cover the exact affected paths.")
    paths = set(requested["paths"])
    accepted = repo.tree_entries(info["source"], sorted(paths - published_paths))
    if paths & published_paths:
        accepted.update(repo.tree_entries(followup, sorted(paths & published_paths)))
    require(accepted == repo.tree_entries(final, sorted(paths)), "final_review_scope",
            "Reopen the reviewed partition for changed final bytes or modes.")


def _verify_final_context(repo, receipt):
    current_context = {}
    for row in receipt["reviews"]:
        affected = {"scope": receipt["scope"]["kind"], "review_kind": row["kind"], "partition": row["partition"]}
        for path, expected in row["context"].items():
            try:
                if path not in current_context:
                    current_context[path] = digest(file_bytes(safe_file(repo.root, path), limit=OBJECT_LIMIT))
            except (OSError, Hold) as exc:
                raise Hold("final_review_context", "Reopen the missing or unavailable receiving context.",
                           path=path, **affected) from exc
            require(current_context[path] == expected, "final_review_context",
                    "Reopen the affected review after a receiving context change.", path=path, **affected)


def _verify_final_record(cp, view, receipt, observed_final, dependencies):
    objects = _open_final_objects(cp.repo, receipt, observed_final)
    _check_final_delta(cp.repo, receipt)
    for row in receipt["reviews"]:
        affected = {"scope": receipt["scope"]["kind"], "review_kind": row["kind"], "partition": row["partition"]}
        if row["kind"] == "project-commit":
            try:
                _check_indexed_review(cp, view, dependencies, row, objects[row["source"]], observed_final)
            except Hold as exc:
                exc.result.update(affected)
                raise
            except (KeyError, TypeError, ValueError, OSError) as exc:
                raise Hold("final_review_origin", "Reopen the affected original indexed review evidence.",
                           **affected) from exc


def _final_review_key(receipt):
    return key_for(FINAL_REVIEW, receipt["project"], receipt["final"]["source"],
                   key_for("final_review_scope", receipt["scope"]), receipt["publication"]["receipt"]["sha256"])


def _recheck_final_acceptance(cp, selection, reopen_acceptance, receipt):
    scope = receipt["scope"]["kind"]
    try:
        current = _accepted_receipt(cp, selection, reopen_acceptance)
    except Hold as exc:
        exc.result.setdefault("scope", scope)
        raise
    require(current == receipt, "final_review_acceptance",
            "Reopen the current publication outcome after verification.", scope=scope)


def _check_final_view(cp, view, dependencies):
    current = cp.read_view()
    require(all(current.manifest[name] == view.manifest[name] for name in ("family", "epoch", "mode", "baseline"))
            and all(cp.store.lookup(current, *key) == cp.store.lookup(view, *key) for key in dependencies),
            "final_review_changed", "Reopen the exact current affected evidence before continuing.")


def issue_final_review(cp, accepted, *, observed_final, reopen_acceptance):
    """Publish proof in the selected v2 owner operation and return its exact selection.

    The trusted reader takes the publication owner and receipt reference. It
    returns the exact current accepted material fields, with domain review
    evidence independently reopened. The active operation supplies authority.
    """
    require(isinstance(cp, ScopedCheckpoint) and cp.lock_file is not None and cp.operation is not None,
            "checkpoint_scope", "Use the existing exact selected owner operation to issue final review evidence.")
    cp.rejoin()
    view = cp.read_view()
    receipt = _accepted_receipt(cp, accepted, reopen_acceptance)
    raw = encode(receipt)
    ref = checked_reference(reference(raw))
    key = _final_review_key(receipt)
    dependencies = {("operations", cp.operation["id"]), ("worktrees", cp.lane_key), ("bindings", cp.binding_key)}
    dependencies.update(("claims", cp.claim_key(item)) for item in cp.operation["resources"])
    _verify_final_record(cp, view, receipt, observed_final, dependencies)
    _recheck_final_acceptance(cp, accepted, reopen_acceptance, receipt)
    _verify_final_context(cp.repo, receipt)
    cp.rejoin()
    existing = cp.store.lookup(view, "evidence", key)
    if existing is None:
        require(cp.store.put_bytes(raw) == ref, "final_review_receipt", "The stored review proof digest changed.")
        cp.view = cp.store.compare_and_swap(view, {("evidence", key): ref}, dependencies=dependencies)
    else:
        require(existing == ref and cp.store.get_bytes(ref) == raw, "final_review_conflict",
                "A different receipt occupies this exact final review key.", scope=receipt["scope"]["kind"])
        _check_final_view(cp, view, dependencies | {("evidence", key)})
    return {"key": key, "receipt": ref, "publication": receipt["publication"]}


def verify_final_review(cp, selection, *, observed_final, reopen_acceptance):
    """Read the exact portable review in a registered receiving checkout.

    The selected reference and final OID come from the protected effect owner.
    The trusted reader reopens acceptance and each required domain review
    independently of the proof bytes. This read supplies review evidence.
    """
    require(isinstance(cp, ScopedCheckpoint), "checkpoint_scope", "Use a current registered receiving checkout.")
    exact(selection, {"key", "receipt", "publication"}, "final_review_receipt")
    view = cp.read_view()
    receipt = _accepted_receipt(cp, selection["publication"], reopen_acceptance)
    scope = receipt["scope"]["kind"]
    require(cp.repo.oid(observed_final) == receipt["final"]["source"], "final_review_identity",
            "Reopen acceptance for the independently observed final Git object.", scope=scope)
    key, ref = _final_review_key(receipt), checked_reference(selection["receipt"])
    require(selection["key"] == key and cp.store.lookup(view, "evidence", key) == ref,
            "final_review_receipt", "Reopen the exact policy-selected indexed proof.", scope=scope)
    try:
        raw = cp.store.get_bytes(ref)
        value = record(decode_json(raw), FINAL_REVIEW, FINAL_FIELDS)
        require(raw == encode(value) and value == receipt, "final_review_receipt",
                "The exact canonical proof differs from current accepted evidence.")
    except (OSError, ValueError, Hold) as exc:
        raise Hold("final_review_receipt", "Reopen the exact current supported final review receipt.",
                   scope=scope) from exc
    dependencies = {("evidence", key), ("worktrees", cp.lane_key), ("bindings", cp.binding_key)}
    _verify_final_record(cp, view, receipt, observed_final, dependencies)
    _recheck_final_acceptance(cp, selection["publication"], reopen_acceptance, receipt)
    _verify_final_context(cp.repo, receipt)
    _check_final_view(cp, view, dependencies)
    return {"key": key, "receipt": ref, "final": receipt["final"], "scope": receipt["scope"]}
