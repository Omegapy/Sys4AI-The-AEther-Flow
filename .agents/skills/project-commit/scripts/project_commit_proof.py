"""Portable identity for a generated follow-up's exact Git and owner deltas."""
from __future__ import annotations

import json
import os
from pathlib import Path
import re

from project_commit_git import Hold, SHA256, decode_json, digest, encode, file_bytes, path_name, require, safe_file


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

