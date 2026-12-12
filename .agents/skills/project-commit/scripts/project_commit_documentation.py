"""Deterministic work packet for the documentation stage of the commit workflow.

The packet is built from committed objects only: the changed paths of the pending
source commits and, at the newest of them, `document-ownership.json`, `curator.yaml`
and the stage's scope files. No working-tree or index file is read as input; the
installed twin helper supplies only the twin path mapping and page parser. No model
call, network request or write. The same commits, committed files and helper give
byte-identical packets.
"""
import argparse
import fnmatch
import importlib.util
import json
import os
from pathlib import Path
import posixpath
import re
import sys

from project_commit_git import Hold, Repository, decode_json, digest, encode, require

KIND = "project-commit-documentation-packet"
CONFIG = "curator.yaml"
OWNERSHIP = "document-ownership.json"
# One mirror folder held every twin before each moved beside its source; older receipts name pages there.
LEGACY_MIRROR = "HUMAN/"
FOLLOWUPS = "control_records/project-commit/followups/"
FOLLOWUP_KINDS = ("project-commit-followup", "project-commit-documentation-followup")
HELPER = "tools/human_html.py"
JSON_LIMIT = 1_000_000
TEXT_LIMIT = 4_000_000
LINK = re.compile(r"\]\(\s*<?([^()\s<>]+)")
CLASSES = ("work", "empty", "generated", "disabled", "unconfigured")


def _blob(repo, tree, path, limit):
    entry = repo.tree_entries(tree, [path]).get(path)
    if entry is None or entry.mode not in ("100644", "100755"):
        return None
    return repo.blob(entry, limit=limit)


def _json(repo, tree, path):
    raw = _blob(repo, tree, path, JSON_LIMIT)
    if raw is None:
        return None
    try:
        value = decode_json(raw)
    except (ValueError, UnicodeError) as exc:
        raise Hold("documentation_input", "A committed documentation stage input is not strict JSON.", path=path) from exc
    require(isinstance(value, dict), "documentation_input", "A committed documentation stage input must be an object.", path=path)
    return value


def _relative_json(value):
    return (isinstance(value, str) and value.endswith(".json") and not value.startswith("/")
            and ".." not in value.split("/") and value.strip() == value and value != "")


def stage_settings(repo, tree):
    """Read the committed schema 2 stage settings; anything else leaves the stage unconfigured."""
    config = _json(repo, tree, CONFIG)
    stage = config.get("documentation_stage") if config and config.get("schema_version") == 2 else None
    if not isinstance(stage, dict) or config.get("trigger") != "project-commit":
        return {"state": "unconfigured"}
    require(type(stage.get("enabled")) is bool and _relative_json(stage.get("twin_scope"))
            and _relative_json(stage.get("density_budgets")),
            "documentation_settings", "The committed documentation stage settings are invalid.")
    return {"state": "enabled" if stage["enabled"] else "disabled",
            "twin_scope": stage["twin_scope"], "density_budgets": stage["density_budgets"]}


def twin_paths(source):
    """Where a source's twin can be: beside the source, or in the former mirror for a record made before the move."""
    rel = source[len(".agents/"):] if source.startswith(".agents/") else source
    return source[:-3] + ".html", LEGACY_MIRROR + rel[:-3] + ".html"


def generated_commit(repo, commit, parents, rows):
    """A twin record or a knowledge follow-up, both with one parent.

    Each adds exactly one receipt under FOLLOWUPS, and the receipt's `changes` list every
    other path the commit changes. For a twin record those paths are its twins.
    """
    paths = {row["path"] for row in rows}
    if len(parents) != 1 or not paths:
        return False
    added = [row["path"] for row in rows if row["status"] == "A" and row["path"].startswith(FOLLOWUPS)]
    if len(added) != 1:
        return False
    tree = repo.commit_info(commit)["tree"]
    try:
        receipt = _json(repo, tree, added[0])
    except Hold:
        return False
    changes = receipt.get("changes") if receipt and receipt.get("kind") in FOLLOWUP_KINDS else None
    return isinstance(changes, dict) and paths - {added[0]} <= set(changes)


def pending(repo, source, base):
    """Return (source commits, generated commits) from base (exclusive) to source, parents first."""
    repo.oid(source)
    require(repo.commit_info(source)["source"] == source, "wrong_object", "Select a commit.")
    if base is None:
        commits = [source]
    else:
        require(repo.ancestor(base, source) and base != source, "documentation_range",
                "The pending documentation range must start at an ancestor of the source.", base=base)
        commits = repo.descendants(base, source)
    sources, generated, changed = [], [], {}
    for commit in commits:
        parents = repo.commit_info(commit)["parents"]
        rows = repo.diff(parents[0] if parents else None, commit)
        if generated_commit(repo, commit, parents, rows):
            generated.append(commit)
            continue
        sources.append(commit)
        for row in rows:
            changed[row["path"]] = row["status"]
    return sources, generated, changed


def _matches(path, pattern):
    pattern = pattern.rstrip("/")
    return path == pattern or path.startswith(pattern + "/") or fnmatch.fnmatchcase(path, pattern)


def _entry_matches(path, entry):
    return fnmatch.fnmatchcase(path, entry["path"]) if entry.get("pattern") else path == entry["path"]


def _helper(root):
    """Load the project's twin helper, or return None when it is not installed."""
    path = Path(root) / HELPER
    if not path.is_file() or path.is_symlink():
        return None
    loaded = sys.modules.get("human_html")
    if loaded is not None and Path(loaded.__file__).resolve() == path.resolve():
        return loaded
    spec = importlib.util.spec_from_file_location("human_html_documentation_packet", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _twins(repo, tree, scope_path, changed, helper):
    scope = _json(repo, tree, scope_path)
    if scope is None:
        return "unconfigured", [], []
    if scope.get("schema_version") == 2:
        # Path patterns of the governance Markdown that gets twins, expanded over the committed tree.
        if helper is None or not hasattr(helper, "match_scope"):
            return "helper_unavailable", [], []
        try:
            patterns = helper.scope_patterns(scope)
        except helper.TwinError as exc:
            raise Hold("documentation_input", "The committed twin scope is invalid.", path=scope_path) from exc
        paths = os.fsdecode(repo.git("ls-tree", "-r", "-z", "--name-only", "--full-tree", tree)).split("\0")
        sources = helper.match_scope(patterns, [p for p in paths if p])
    else:
        sources = scope.get("sources")
        require(scope.get("schema_version") == 1 and isinstance(sources, list)
                and all(isinstance(s, str) and s for s in sources) and len(set(sources)) == len(sources),
                "documentation_input", "The committed twin scope is invalid.", path=scope_path)
        if helper is None:
            return "helper_unavailable", sorted(sources), []
    rows = []
    for source in sorted(sources):
        if source not in changed and scope_path not in changed:
            continue
        twin = helper.twin_path(source)
        raw = _blob(repo, tree, source, TEXT_LIMIT)
        page = _blob(repo, tree, twin, TEXT_LIMIT)
        if raw is None:
            state = "source_missing"
        elif page is None:
            state = "missing"
        else:
            meta = helper.parse_twin(page).meta
            state = ("wrong_source" if meta.get("source") != source
                     else "current" if meta.get("source-sha256") == digest(raw) else "stale")
        if state != "current":
            rows.append({"source": source, "twin": twin, "state": state})
    return "configured", sorted(sources), rows


def _budgeted(repo, tree, budgets_path):
    budgets = _json(repo, tree, budgets_path)
    files = budgets.get("files") if budgets else None
    if budgets is None:
        return "unconfigured", []
    require(budgets.get("schema_version") == 1 and isinstance(files, dict), "documentation_input",
            "The committed density budget file is invalid.", path=budgets_path)
    return "configured", sorted(files)


def _views(ownership, changed):
    rows = []
    for entry in ownership.get("entries", []):
        if entry.get("class") != "generated" or not entry.get("sources"):
            continue
        hits = sorted(p for p in changed if any(_matches(p, s) for s in entry["sources"]))
        if hits and not any(_entry_matches(p, entry) for p in changed):
            rows.append({"id": entry["id"], "path": entry["path"], "generator": entry.get("generator"),
                         "changed_sources": hits})
    return sorted(rows, key=lambda row: row["id"])


def _references(text, document, changed):
    targets = set()
    for target in LINK.findall(text):
        target = target.split("#", 1)[0].split("?", 1)[0]
        if not target or ":" in target or target.startswith("/"):
            continue
        targets.add(posixpath.normpath(posixpath.join(posixpath.dirname(document), target)))
    return sorted(p for p in changed if p in targets
                  or re.search(r"(?<![\w./-])" + re.escape(p) + r"(?![\w/-]|\.\w)", text))


def _documentation(repo, tree, ownership, changed, pages):
    candidates = {"README.md"}
    candidates |= {e["path"] for e in ownership.get("entries", [])
                   if e.get("class") == "documentation" and not e.get("pattern")}
    candidates |= {p for p in repo.tree_entries(tree, ["docs"]) if p.endswith(".md")}
    referable = sorted(p for p in changed if not p.startswith(FOLLOWUPS) and p not in pages)
    rows = []
    for document in sorted(candidates - set(changed)):
        raw = _blob(repo, tree, document, TEXT_LIMIT)
        if raw is None:
            continue
        hits = _references(raw.decode("utf-8", errors="replace"), document, referable)
        if hits:
            rows.append({"path": document, "references": hits})
    return rows


def build_packet(repo, source, base=None):
    """Build the work packet of the pending range (base, source]; base None means source alone."""
    sources, generated, changed = pending(repo, source, base)
    tree = repo.commit_info(source)["tree"]
    ownership_raw = _blob(repo, tree, OWNERSHIP, JSON_LIMIT)
    packet = {"schema_version": 1, "kind": KIND, "source": source, "base": base,
              "commits": sources, "generated_commits": generated,
              "ownership_sha256": digest(ownership_raw), "settings": {"state": "unconfigured"},
              "scope": {}, "agent_markdown": [], "twins": [], "generated_views": [], "documentation": [],
              "model_calls": 0}
    settings = stage_settings(repo, tree)
    packet["settings"] = settings
    if not sources:
        packet["class"] = "generated"
    elif settings["state"] != "enabled":
        packet["class"] = settings["state"]
    else:
        ownership = _json(repo, tree, OWNERSHIP) or {"entries": []}
        require(isinstance(ownership.get("entries"), list), "documentation_input",
                "The committed ownership map is invalid.", path=OWNERSHIP)
        helper = _helper(repo.root)
        twin_state, twin_scope, twins = _twins(repo, tree, settings["twin_scope"], changed, helper)
        pages = {helper.twin_path(s) for s in twin_scope} if helper is not None else set()
        budget_state, budgeted = _budgeted(repo, tree, settings["density_budgets"])
        scope = set(twin_scope) | set(budgeted)
        packet["scope"] = {"twins": twin_state, "density_budgets": budget_state}
        packet["agent_markdown"] = [
            {"path": p, "status": "deleted" if changed[p] == "D" else "changed",
             "sha256": digest(_blob(repo, tree, p, TEXT_LIMIT)) if changed[p] != "D" else None}
            for p in sorted(changed) if p in scope and p.endswith(".md")]
        packet["twins"] = twins
        packet["generated_views"] = _views(ownership, changed)
        packet["documentation"] = _documentation(repo, tree, ownership, changed, pages)
        items = ("agent_markdown", "twins", "generated_views", "documentation")
        packet["class"] = "work" if any(packet[name] for name in items) else "empty"
    data = encode(packet)
    return {"packet": packet, "packet_sha256": digest(data), "bytes": len(data)}


def main(argv=None):
    parser = argparse.ArgumentParser(description="Print the documentation work packet of committed sources.")
    parser.add_argument("--project-root", required=True)
    commands = parser.add_subparsers(dest="command", required=True)
    command = commands.add_parser("packet")
    command.add_argument("source")
    command.add_argument("--base")
    args = parser.parse_args(argv)
    try:
        result = build_packet(Repository(args.project_root), args.source, args.base)
        print(json.dumps({"status": "ok", **result}, sort_keys=True))
        return 0
    except Hold as exc:
        print(json.dumps(exc.result, sort_keys=True))
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
