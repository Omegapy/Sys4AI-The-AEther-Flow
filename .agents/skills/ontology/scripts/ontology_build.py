"""Deterministic rebuildable projections with explicit ownership and no ingestion."""
import os
import re
from ontology_core import (load_project, canonical_bytes, sha256, safe_path, read_bytes,
                           require, OntologyError, atomic_write, operation_lock,
                           assert_current, decode_json, directory_fd, DIGEST_RE)
from ontology_validate import validate_project


BUILD_LOCK = ".sys4ai/ontology/build.lock"
WIKI_MANIFEST = ".sys4ai/ontology/manifests/build-wiki.json"
WIKI_INTENT = "control_records/ontology/recovery/build-wiki.json"
OUTPUT_LIMIT = 10_000
INTENT_BYTES_LIMIT = 2_000_000


def _existing_bytes(root, path):
    target = safe_path(root, path, must_exist=False)
    return read_bytes(target) if target.exists() else None


def _digest(data):
    return sha256(data) if data is not None else None


def _old_manifest(manifest_path, raw_manifest):
    old = decode_json(raw_manifest, path=manifest_path) if raw_manifest is not None else {"outputs": {}}
    require(isinstance(old, dict) and isinstance(old.get("outputs"), dict),
            "invalid_manifest", "Existing generated ownership manifest is invalid.", path=manifest_path)
    return old


def _replace_generated(root, outputs, manifest_path, manifest_data, previous, *, before_manifest=None):
    committed = []
    try:
        for path, data in outputs.items():
            atomic_write(root, path, data, _digest(previous[path]))
            committed.append(path)
        if before_manifest is not None:
            before_manifest()
        atomic_write(root, manifest_path, manifest_data, _digest(previous[manifest_path]))
    except (OSError, OntologyError) as exc:
        conflicts = []
        for path in reversed(committed):
            try:
                target = safe_path(root, path)
                expected = sha256(outputs[path])
                require(sha256(target) == expected, "rollback_conflict", "Concurrent changes block rollback.", path=path)
                if previous[path] is None:
                    target.unlink()
                else:
                    atomic_write(root, path, previous[path], expected)
            except (OSError, OntologyError):
                conflicts.append(path)
        if conflicts:
            raise OntologyError("partial_build", "Generated rollback encountered changed files: " + ", ".join(conflicts)) from exc
        raise


def _wiki_intent(root):
    raw = _existing_bytes(root, WIKI_INTENT)
    if raw is None:
        return None, None
    intent = decode_json(raw, path=WIKI_INTENT)
    require(isinstance(intent, dict) and set(intent) == {
                "schema_version", "operation", "snapshot_sha256", "before_manifest_sha256",
                "manifest_sha256", "output_digests", "intent_sha256"},
            "invalid_wiki_intent", "The pending wiki build intent has an invalid shape.", path=WIKI_INTENT)
    recorded_sha = intent.pop("intent_sha256")
    valid_digest = lambda value: isinstance(value, str) and DIGEST_RE.fullmatch(value) is not None
    pairs = intent["output_digests"]
    require(type(intent["schema_version"]) is int and intent["schema_version"] == 1
            and intent["operation"] == "build-wiki"
            and valid_digest(intent["snapshot_sha256"]) and valid_digest(intent["manifest_sha256"])
            and (intent["before_manifest_sha256"] is None or valid_digest(intent["before_manifest_sha256"]))
            and isinstance(pairs, list) and len(pairs) <= OUTPUT_LIMIT
            and all(isinstance(pair, list) and len(pair) == 2
                    and (pair[0] is None or valid_digest(pair[0])) and valid_digest(pair[1]) for pair in pairs)
            and recorded_sha == sha256(canonical_bytes(intent)),
            "invalid_wiki_intent", "The pending wiki build intent does not match its recorded identity.", path=WIKI_INTENT)
    return raw, intent


def _retire_wiki_intent(root, raw):
    path = safe_path(root, WIKI_INTENT)
    fd = directory_fd(path.parent)
    try:
        opened, current = os.fstat(fd), path.parent.stat(follow_symlinks=False)
        require(read_bytes(path) == raw and (opened.st_dev, opened.st_ino) == (current.st_dev, current.st_ino),
                "wiki_intent_changed", "The pending wiki build intent changed before retirement.", path=WIKI_INTENT)
        os.unlink(path.name, dir_fd=fd)
        os.fsync(fd)
    finally:
        os.close(fd)


def _write_wiki(project, outputs, hashes, manifest_data, snapshot):
    root = project.root
    manifest_sha = sha256(manifest_data)
    with operation_lock(root, BUILD_LOCK):
        assert_current(project)
        raw_intent, intent = _wiki_intent(root)
        raw_manifest = _existing_bytes(root, WIKI_MANIFEST)
        previous_manifest = _digest(raw_manifest)
        prior_manifest = _old_manifest(WIKI_MANIFEST, raw_manifest)
        old = prior_manifest["outputs"]

        if intent is not None and previous_manifest == intent["manifest_sha256"]:
            # The manifest is written last. Verify its complete output set
            # before retiring an intent that survived the manifest write.
            context = prior_manifest.get("context")
            require(isinstance(context, dict) and context.get("snapshot_sha256") == intent["snapshot_sha256"]
                    and all(path.startswith("ONTOLOGY/WIKI/") for path in old)
                    and [old[path] for path in sorted(old)] == [pair[1] for pair in intent["output_digests"]],
                    "invalid_wiki_intent", "The wiki receipt differs from the pending build intent.", path=WIKI_INTENT)
            incomplete = next((path for path, expected in old.items()
                               if _digest(_existing_bytes(root, path)) != expected), None)
            if incomplete is None:
                _retire_wiki_intent(root, raw_intent)
                raw_intent, intent = None, None
            else:
                require(previous_manifest == intent["before_manifest_sha256"], "generated_conflict",
                        "The wiki manifest exists but a completed output has changed.", path=incomplete)

        if intent is not None:
            require(intent["snapshot_sha256"] == snapshot and intent["manifest_sha256"] == manifest_sha,
                    "wiki_inputs_changed", "The pending wiki build belongs to different inputs. Preserve its exact selection for recovery.",
                    path=WIKI_INTENT)
            require(previous_manifest == intent["before_manifest_sha256"], "wiki_manifest_conflict",
                    "The previous wiki manifest changed during the pending build.", path=WIKI_MANIFEST)
            require(len(intent["output_digests"]) == len(hashes), "invalid_wiki_intent",
                    "The pending wiki build output count differs from the accepted manifest.", path=WIKI_INTENT)
            before = {}
            for (path, expected), (preimage, postimage) in zip(hashes.items(), intent["output_digests"]):
                require(postimage == expected and (preimage is None or preimage == old.get(path)),
                        "invalid_wiki_intent", "A pending wiki output is outside its recorded preimage or postimage.", path=path)
                before[path] = preimage
        else:
            before = old

        previous = {WIKI_MANIFEST: raw_manifest}
        pending = {}
        for path, expected in hashes.items():
            data = _existing_bytes(root, path)
            observed = _digest(data)
            allowed = {before.get(path), expected} if intent is not None else {None, before.get(path)}
            require(observed in allowed, "generated_conflict",
                    "Existing output is unknown or edited; preserve it and resolve the conflict.", path=path)
            if observed != expected:
                previous[path] = data
                pending[path] = outputs[path]
        if previous_manifest == manifest_sha and not pending:
            return

        if intent is None:
            # The target manifest binds paths. Both hashes are recorded in its
            # sorted output order to keep the intent within the existing read bound.
            pairs = [[_digest(previous[path]) if path in pending else expected, expected]
                     for path, expected in hashes.items()]
            intent = {"schema_version": 1, "operation": "build-wiki", "snapshot_sha256": snapshot,
                      "before_manifest_sha256": previous_manifest, "manifest_sha256": manifest_sha,
                      "output_digests": pairs}
            raw_intent = canonical_bytes({**intent, "intent_sha256": sha256(canonical_bytes(intent))})
            require(len(raw_intent) <= INTENT_BYTES_LIMIT, "wiki_intent_too_large",
                    "The wiki build exceeds the bounded recovery intent size.", path=WIKI_INTENT)
            atomic_write(root, WIKI_INTENT, raw_intent, None)

        def verify_outputs():
            assert_current(project)
            for path, expected in hashes.items():
                require(_digest(_existing_bytes(root, path)) == expected, "generated_conflict",
                        "A wiki output differs from the selected manifest.", path=path)

        _replace_generated(root, pending, WIKI_MANIFEST, manifest_data, previous, before_manifest=verify_outputs)
        verify_outputs()
        require(_existing_bytes(root, WIKI_MANIFEST) == manifest_data, "wiki_manifest_conflict",
                "The published wiki manifest differs from the selected version.", path=WIKI_MANIFEST)
        _retire_wiki_intent(root, raw_intent)


def write_generated(project, outputs, *, operation):
    require(re.fullmatch(r"[a-z][a-z0-9-]{0,49}", operation), "invalid_operation", "Expected a bounded generated operation name.")
    result = validate_project(project, require_current=True)
    require(result["valid"], "invalid_graph", "Generated publication requires valid current canonical inputs.")
    require(isinstance(outputs, dict) and len(outputs) <= OUTPUT_LIMIT, "invalid_outputs", "Expected a bounded generated output mapping.")
    ownership_path = f".sys4ai/ontology/manifests/{operation}.json"
    for path, data in outputs.items():
        safe_path(project.root, path, must_exist=False)
        require(path.startswith((".sys4ai/ontology/", "ONTOLOGY/WIKI/")) and not path.startswith(".sys4ai/ontology/manifests/") and not path.endswith(".lock") and isinstance(data, bytes), "generated_scope", "Output is outside the declared rebuildable destinations.", path=path)
        if operation == "build-wiki":
            require(path.startswith("ONTOLOGY/WIKI/"), "generated_scope", "A wiki build owns only its wiki outputs.", path=path)
    hashes = {path: sha256(data) for path, data in sorted(outputs.items())}
    context = project.context()
    manifest_data = canonical_bytes({"schema_version": 1, "operation": operation, "outputs": hashes, "context": context})
    if operation == "build-wiki":
        _write_wiki(project, outputs, hashes, manifest_data, context["snapshot_sha256"])
    else:
        raw_manifest = _existing_bytes(project.root, ownership_path)
        old = _old_manifest(ownership_path, raw_manifest)["outputs"]
        previous = {ownership_path: raw_manifest}
        for path in outputs:
            data = _existing_bytes(project.root, path)
            if data is not None:
                require(_digest(data) == old.get(path), "generated_conflict",
                        "Existing output is unknown or edited; preserve it and resolve the conflict.", path=path)
            previous[path] = data
        # Obsolete managed outputs remain available.
        with operation_lock(project.root, BUILD_LOCK):
            assert_current(project)
            _replace_generated(project.root, outputs, ownership_path, manifest_data, previous)
    return {"status": "complete", "operation": operation, "outputs": hashes,
            "manifest": {"path": ownership_path, "sha256": sha256(manifest_data)}, "context": context}


def compile_project(project_or_root):
    project = project_or_root if hasattr(project_or_root, "records") else load_project(project_or_root)
    graph = {"schema_version": 1, "generated": True, "records": project.records, "context": project.context()}
    index = {"schema_version": 1, "generated": True, "entries": [{"id": r["@id"], "label": r.get("label"), "aliases": r.get("aliases", []), "kind": r["kind"], "lifecycle": r.get("lifecycle"), "fact_kind": r.get("fact_kind"), "canonical": project.locations[r["@id"]]} for r in project.records], "context": project.context()}
    return write_generated(project, {".sys4ai/ontology/compiled/graph.json": canonical_bytes(graph), ".sys4ai/ontology/compiled/index.json": canonical_bytes(index)}, operation="compile")
