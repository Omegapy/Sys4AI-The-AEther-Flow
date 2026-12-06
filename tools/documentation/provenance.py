#!/usr/bin/env python3
"""Validate scientific HTML provenance and compute its exact review identity."""
from __future__ import annotations

import argparse
from datetime import datetime
from functools import lru_cache
from hashlib import sha256
import json
from pathlib import Path
import posixpath
import re
import sys
from urllib.parse import urlsplit

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "physics"))
from records_v2 import acyclic
from source_records import RecordError, _decode_json, require, safe_relative
from validate_research import check_shape, schema_preflight

SCHEMAS = Path(__file__).resolve().parent / "schemas"
MAX_RECORD_BYTES = 250_000
MAX_ROWS = 256
SOURCE_KINDS = {"source", "owner_evidence", "resolver_packet"}
BLOCKING_STATES = ("known_inconsistent", "missing", "stale")
SHA256 = re.compile(r"[0-9a-f]{64}")
REASONS = {
    "unreviewed": "observation_pending",
    "stale": "dependency_digest_changed",
    "missing": "dependency_unavailable",
    "known_inconsistent": "evidence_inconsistent",
    "observed_checked": "required_dependencies_checked",
}


@lru_cache(maxsize=2)
def _schema(kind):
    schema = _decode_json((SCHEMAS / f"{kind}-v1.json").read_bytes())
    schema_preflight(schema)
    return schema


def canonical_bytes(value):
    """Canonical UTF-8 JSON with sorted keys, original array order and one LF."""
    return (json.dumps(value, sort_keys=True, ensure_ascii=False, allow_nan=False,
                       separators=(",", ":")) + "\n").encode("utf-8")


def _digest(value):
    return sha256(canonical_bytes(value)).hexdigest()


def read_manifest(raw):
    require(isinstance(raw, bytes) and len(raw) <= MAX_RECORD_BYTES, "manifest_size")
    try:
        return _decode_json(raw)
    except (ValueError, RecursionError) as error:
        raise RecordError("manifest_json") from error


def _path(path):
    require(len(path) <= 512 and all(part.casefold() != ".git" for part in safe_relative(path).parts),
            "manifest_path")
    return path


def _index(rows, key, error):
    require(len(rows) <= MAX_ROWS, "manifest_row_limit")
    index = {row[key]: row for row in rows}
    require(len(index) == len(rows), error)
    return index


def _shape(value):
    require(type(value) is dict and type(value.get("schema_version")) is int
            and value["schema_version"] == 1, "unknown_schema_version")
    require(value.get("kind") in ("page", "collection"), "unknown_manifest_kind")
    require(len(canonical_bytes(value)) <= MAX_RECORD_BYTES, "manifest_size")
    schema = _schema(value["kind"])
    check_shape(value, schema, schema["$defs"])


def _dependencies(build, kind):
    deps = _index(build["dependencies"], "id", "duplicate_dependency_id")
    kinds = {row["kind"] for row in deps.values()}
    require({"editorial", "renderer", "template", "owner_evidence"} <= kinds, "missing_build_inputs")
    if kind == "page":
        scientific = build["page_type"] == "scientific"
        packets = sum(row["kind"] == "resolver_packet" for row in deps.values())
        require("source" in kinds, "missing_committed_page_inputs")
        require(packets == int(scientific), "page_source_packet_required" if scientific
                else "operational_page_source_packet")
        require((build["source_document_id"] is not None) == scientific
                and (build["publication_channel"] is not None) == scientific,
                "page_source_identity")
        require(scientific or not build["assumptions"], "operational_scientific_assumptions")
    hashes = {}
    for row in deps.values():
        ref = row["ref"]
        path = _path(ref["path"])
        require(hashes.setdefault(path, ref["sha256"]) == ref["sha256"], "mixed_dependency_version")
        expected = build["snapshot"] if row["kind"] in SOURCE_KINDS else None
        require(row["snapshot"] == expected, "mixed_input_snapshot")
    acyclic({name: row["depends_on"] for name, row in deps.items()}, "causal_dependency_cycle")
    require(deps.get(build["owner"]["evidence"], {}).get("kind") == "owner_evidence",
            "owner_evidence_binding")
    render = build["render"]
    roles = {"editorial": build["editorial"], "renderer": render["tools"],
             "template": render["templates"]}
    assets = _index(render["assets"], "dependency", "duplicate_render_asset")
    roles["asset"] = assets
    for kind, listed in roles.items():
        require(set(listed) == {name for name, row in deps.items() if row["kind"] == kind},
                "build_role_coverage:" + kind)
    for asset in assets.values():
        require(deps.get(asset["license"], {}).get("kind") == "license", "asset_license_binding")
    _index(render["options"], "name", "duplicate_render_option")
    return deps


def _add_target(targets, ref, classification, anchors=()):
    path = _path(ref["path"])
    observed = (ref["sha256"], frozenset(anchors), classification)
    require(targets.setdefault(path, observed) == observed, "ambiguous_link_target")


def _path_aliases(paths):
    exact = {}
    for path in paths:
        parts = path.split("/")
        for end in range(1, len(parts) + 1):
            prefix = "/".join(parts[:end])
            require(exact.setdefault(prefix.casefold(), prefix) == prefix, "path_case_alias")


def _outputs(value, deps):
    outputs = value["outputs"]
    files = {}
    targets = {}
    for row in deps.values():
        _add_target(targets, row["ref"], "asset" if row["kind"] == "asset" else "checkout_reference")
    require(len(outputs["files"]) <= MAX_ROWS, "manifest_row_limit")
    for item in outputs["files"]:
        path = _path(item["ref"]["path"])
        require(path not in targets, "duplicate_output_or_overwritten_input")
        require(item["kind"] == "html" or not item["anchors"], "anchors_require_html_output")
        require(item["kind"] != "html" or path.endswith(".html"), "html_output_path")
        files[path] = item
        _add_target(targets, item["ref"], "candidate" if item["kind"] == "html" else "asset",
                    item["anchors"])
    entry = _path(outputs["entrypoint"])
    require(entry in files and files[entry]["kind"] == "html", "entrypoint_output_required")
    return files, targets


def _locations(locations, deps):
    require(len(locations) <= MAX_ROWS, "manifest_row_limit")
    for point in locations:
        require(deps.get(point["dependency"], {}).get("kind") in SOURCE_KINDS, "locator_source")
        if point["kind"] == "span":
            require(point["start_line"] <= point["end_line"], "reversed_source_span")


def _claims(value, deps, files):
    build = value["build"]
    anchors = set(files[value["outputs"]["entrypoint"]]["anchors"])
    assumptions = _index(build["assumptions"], "id", "duplicate_assumption_id")
    claims = _index(build["claims"], "id", "duplicate_claim_id")
    acyclic({k: a["depends_on"] for k, a in assumptions.items()}, "causal_assumption_cycle")
    for assumption in assumptions.values():
        require(deps.get(assumption["source"], {}).get("kind") in SOURCE_KINDS, "assumption_source")
    for claim in claims.values():
        operational = "operational_status" in claim
        require(operational or build["page_type"] == "scientific", "scientific_claim_requires_source_packet")
        require(claim["anchor"] in anchors, "claim_anchor")
        require(all(key in deps and deps[key]["kind"] in SOURCE_KINDS
                    for key in claim["evidence"]), "claim_evidence_source")
        _locations(claim["locations"], deps)
        if operational:
            continue
        require(set(claim["assumptions"]) <= assumptions.keys(), "unknown_claim_assumption")
        require(claim["outcome"] in ("hypothesis", "teaching_example") or
                (claim["source_claim_id"] and claim["result_id"]), "claim_source_identity")
    for kind in ("figure", "equation"):
        rows = _index(build[kind + "s"], "id", "duplicate_" + kind + "_id")
        for item in rows.values():
            require(item["anchor"] in anchors and set(item["claims"]) <= claims.keys(),
                    kind + "_identity")
            if kind == "figure":
                require(files.get(item["output"], {}).get("kind") == "asset", "figure_output")
            _locations(item["locations"], deps)


def _members(value, targets, pages):
    build = value["build"]
    members = _index(build["members"], "id", "duplicate_collection_member")
    require(value["id"] not in members, "collection_self_member")
    if pages is not None:
        require(type(pages) is dict and pages.keys() == members.keys(), "member_pages_required")
    for member in members.values():
        require(member["snapshot"] == build["snapshot"], "mixed_collection_snapshot")
        path = _path(member["candidate"]["path"])
        entry = _path(member["entrypoint"]["path"])
        require(path not in targets and entry not in targets and path != entry,
                "ambiguous_member_identity")
        _add_target(targets, member["candidate"], "candidate")
        _add_target(targets, member["entrypoint"], "candidate", member["anchors"])
        if pages is not None:
            page = pages[member["id"]]
            require(type(page) is dict and page.get("kind") == "page" and page.get("id") == member["id"]
                    and page.get("project_id") == value["project_id"], "member_page_identity")
            observed = validate_manifest(page)
            require(page["build"]["snapshot"] == build["snapshot"], "mixed_collection_snapshot")
            require(observed["candidate_sha256"] == member["candidate"]["sha256"], "member_candidate_changed")
            entrypoint = page["outputs"]["entrypoint"]
            item = next(row for row in page["outputs"]["files"] if row["ref"]["path"] == entrypoint)
            require(item["ref"] == member["entrypoint"] and item["anchors"] == member["anchors"],
                    "member_entrypoint_changed")


def _external_link(row, deps, snapshot):
    href = row["href"]
    uri = urlsplit(href)
    require(len(href) <= 1024 and "\\" not in href and uri.scheme in ("http", "https")
            and uri.hostname and uri.username is None and uri.password is None,
            "unsafe_external_reference")
    dependency = deps.get(row["dependency"], {})
    if row["purpose"] == "pinned_git":
        repository, marker, selected = uri.path.partition("/blob/")
        require(repository and marker and dependency.get("snapshot") == snapshot
                and selected == snapshot + "/" + dependency["ref"]["path"], "unpinned_git_reference")
    else:
        require(dependency.get("kind") in ("source", "citation"), "external_citation_source")


def _links(rows, files, targets, deps, snapshot):
    require(len(rows) <= MAX_ROWS, "manifest_row_limit")
    seen = set()
    for row in rows:
        source, href = row["source"], row["href"]
        require(source in files and files[source]["kind"] == "html", "link_source_output")
        require((source, href) not in seen, "duplicate_link")
        seen.add((source, href))
        if row["kind"] == "external_reference":
            _external_link(row, deps, snapshot)
            continue
        target = row["target"]
        path = _path(target["path"])
        declared = targets.get(path)
        require(declared is not None and declared[0] == target["sha256"], "stale_or_unknown_link_target")
        require(row["kind"] == declared[2], "link_classification")
        relative, separator, fragment = href.partition("#")
        if relative:
            require(relative == posixpath.relpath(path, posixpath.dirname(source) or "."),
                    "noncanonical_or_escaping_link")
        else:
            require(path == source and separator, "empty_or_wrong_fragment_link")
        if separator:
            require(fragment in declared[1], "stale_or_unknown_link_fragment")


def _candidate_fields(value):
    return {k: value[k] for k in ("schema_version", "kind", "project_id", "id", "build", "outputs", "links")}


def _immutable(value, pages=None):
    _shape(value)
    deps = _dependencies(value["build"], value["kind"])
    files, targets = _outputs(value, deps)
    if value["kind"] == "page":
        require(pages is None, "pages_only_for_collection")
        _claims(value, deps, files)
    else:
        _members(value, targets, pages)
    _path_aliases(targets)
    _links(value["links"], files, targets, deps, value["build"]["snapshot"])
    return deps, targets


def candidate_bytes(value):
    """Exact immutable review payload. Review, integration and freshness are excluded."""
    _immutable(value)
    return canonical_bytes(_candidate_fields(value))


def _integration_git(value, integration, outputs_sha256):
    target, base, final = (integration[k] for k in ("target", "base", "final"))
    branch = _path(target["ref"])
    require(".." not in branch and not branch.endswith(".")
            and all(not part.startswith(".") and not part.endswith(".lock") for part in branch.split("/")),
            "integration_target_ref")
    require(target["project_id"] == value["project_id"], "integration_target_project")
    _path(target["path"])
    width = len(value["build"]["snapshot"])
    require(all(len(x) == width for x in base.values()), "integration_base_object_format")
    require(final["outputs_sha256"] == outputs_sha256, "integration_output_digest")
    require((final["commit"] is None) == (final["tree"] is None), "incomplete_final_git_identity")
    if final["commit"] is None:
        require(not final["parents"], "worktree_final_parents")
    else:
        require(all(len(x) == width for x in (final["commit"], final["tree"], *final["parents"])),
                "integration_final_object_format")
        require(final["commit"] not in final["parents"], "integration_final_commit_cycle")


def _readbacks(value, targets, candidate_sha256, outputs_sha256, owner_receipt_bytes):
    review, admission, integration = (value[k] for k in ("review", "admission", "integration"))
    paths = set(targets)
    owner = value["build"]["owner"]["id"]
    if review is not None:
        require(review["candidate_sha256"] == candidate_sha256, "stale_review_candidate")
        path = _path(review["receipt"]["path"])
        require(path not in paths, "review_receipt_is_candidate_input")
        paths.add(path)
    if admission is not None:
        require(review is not None and review["decision"] == "accepted", "admission_requires_review")
        require(admission["candidate_sha256"] == candidate_sha256 and admission["owner"] == owner
                and admission["review_receipt"] == review["receipt"], "stale_admission_binding")
        path = _path(admission["receipt"]["path"])
        require(path not in paths, "admission_receipt_cycle")
        paths.add(path)
    if integration is None:
        require(owner_receipt_bytes is None, "unbound_owner_receipt_bytes")
        _path_aliases(paths)
        return "absent"
    require(admission is not None, "integration_requires_admission")
    require(integration["candidate_sha256"] == candidate_sha256 and integration["owner"] == owner
            and integration["review_receipt"] == review["receipt"]
            and integration["admission_receipt"] == admission["receipt"], "stale_integration_binding")
    _integration_git(value, integration, outputs_sha256)
    owner_receipt = integration["owner_receipt"]
    require(_path(owner_receipt["path"]) not in paths, "owner_receipt_cycle")
    _path_aliases(paths | {owner_receipt["path"]})
    if owner_receipt_bytes is None:
        return "unavailable"
    require(isinstance(owner_receipt_bytes, bytes) and sha256(owner_receipt_bytes).hexdigest()
            == owner_receipt["sha256"], "owner_receipt_digest")
    return "exact"


def _freshness(value, deps):
    stamp = value["freshness"]
    state = stamp["state"]
    require(stamp["reason"] == REASONS[state], "observation_reason")
    rows = _index(stamp["dependencies"], "dependency", "duplicate_observed_dependency")
    if state == "unreviewed":
        require(stamp["observed_at"] is None and stamp["observed_snapshot"] is None
                and not rows and not stamp["evidence"], "unreviewed_observation_fields")
        return state
    require(stamp["observed_at"] is not None and stamp["observed_snapshot"] is not None
            and rows and stamp["evidence"], "observation_evidence_required")
    require(len(stamp["observed_snapshot"]) == len(value["build"]["snapshot"]),
            "observation_object_format")
    try:
        datetime.strptime(stamp["observed_at"], "%Y-%m-%dT%H:%M:%SZ")
    except ValueError as error:
        raise RecordError("observation_timestamp") from error
    for ref in stamp["evidence"]:
        _path(ref["path"])
    require(rows.keys() <= deps.keys(), "unknown_observed_dependency")
    for name, row in rows.items():
        digest = row["observed_sha256"]
        expected = deps[name]["ref"]["sha256"]
        if row["state"] == "observed_checked":
            require(digest == expected, "checked_digest_changed")
        elif row["state"] == "stale":
            require(digest is not None and digest != expected, "stale_digest_unproved")
        elif row["state"] == "missing":
            require(digest is None, "missing_digest_present")
        else:
            require(digest is not None, "inconsistent_source_unobserved")
    observed = {row["state"] for row in rows.values()}
    blocking = next((label for label in BLOCKING_STATES if label in observed), None)
    require(state == (blocking or "observed_checked"), "observation_summary_mismatch")
    if state == "observed_checked":
        require(rows.keys() == deps.keys(), "incomplete_checked_observation")
    return state


def _source_packet(value, deps, packet_bytes):
    scientific = value["kind"] == "page" and value["build"]["page_type"] == "scientific"
    if packet_bytes is None:
        return "unavailable" if scientific else None
    require(scientific, "source_packet_only_for_scientific_page")
    selected = next(row["ref"] for row in deps.values() if row["kind"] == "resolver_packet")
    require(isinstance(packet_bytes, bytes) and len(packet_bytes) <= MAX_RECORD_BYTES
            and sha256(packet_bytes).hexdigest() == selected["sha256"], "source_packet_digest")
    packet = read_manifest(packet_bytes)
    build = value["build"]
    require(type(packet) is dict and type(packet.get("schema_version")) is int and packet["schema_version"] == 1
            and packet["status"] == "resolved_with_dispositions"
            and packet["snapshot"] == build["snapshot"]
            and packet["document_id"] == build["source_document_id"]
            and packet["edition"]["channel"] == build["publication_channel"], "source_packet_binding")
    research = packet["research"]
    source_refs = [row["ref"] for row in deps.values() if row["kind"] == "source"]
    require(all(ref in source_refs for ref in (
        research["manifest"], research["result_register"],
        packet["edition"]["entrypoint"], packet["edition"]["composition"])), "source_packet_references")
    require(any(row["kind"] == "owner_evidence" and row["ref"] == research["owner"]["admission"]
                for row in deps.values()), "source_packet_owner")
    question = research["question"]
    assumptions = {
        row["assumption_id"]: row["dependencies"]
        for row in question["source_assumptions"] + question["source_to_target"]["structural_premises"]
    }
    assumptions.update({row["addition_id"]: row["dependencies"] for row in question["additions"]})
    results = {row["recorded"]["result_id"]: row["recorded"]["outcome"]["kind"]
               for row in research["results"]}
    claims = {(row["claim_id"], row["result_id"]) for item in research["correspondence"]
              for row in item["recorded"]["claims"]}
    for row in build["assumptions"]:
        require(assumptions.get(row["id"]) == row["depends_on"], "source_assumption_binding")
    for row in build["claims"]:
        if "operational_status" in row:
            continue
        claim, result_id, outcome = row["source_claim_id"], row["result_id"], row["outcome"]
        if result_id is not None:
            require(result_id in results, "source_result_identity")
        if claim is not None:
            require((claim, result_id) in claims, "source_claim_binding")
        if outcome not in ("hypothesis", "teaching_example"):
            require(results.get(result_id) == outcome, "source_claim_outcome")
    return "exact"


def _observed_outputs(value, output_bytes):
    if output_bytes is None:
        return "unavailable"
    outputs = {row["ref"]["path"]: row["ref"]["sha256"] for row in value["outputs"]["files"]}
    require(type(output_bytes) is dict and output_bytes.keys() == outputs.keys(), "output_readback_coverage")
    for path, raw in output_bytes.items():
        require(isinstance(raw, bytes) and sha256(raw).hexdigest() == outputs[path], "output_digest_changed")
    return "exact"


def validate_manifest(value, *, pages=None, source_packet_bytes=None, owner_receipt_bytes=None,
                      output_bytes=None):
    """Validate content bindings and report whether the named receipt bytes were seen.

    Supply the exact resolver packet for page source checks or the ID-keyed
    page records for collection membership. Receipt bytes are compared by
    digest. The registered owner controls admission and live authority.
    """
    deps, targets = _immutable(value, pages)
    candidate = _digest(_candidate_fields(value))
    outputs = _digest(value["outputs"])
    receipt = _readbacks(value, targets, candidate, outputs, owner_receipt_bytes)
    freshness = _freshness(value, deps)
    source = _source_packet(value, deps, source_packet_bytes)
    output = _observed_outputs(value, output_bytes)
    members = pages is not None if value["kind"] == "collection" else None
    pending = [reason for active, reason in (
        (freshness != "observed_checked", value["freshness"]["reason"]),
        (source == "unavailable", "source_packet_unavailable"),
        (members is False, "member_candidates_unavailable"),
        (output == "unavailable", "output_readback_unavailable"),
        (receipt != "exact", "owner_receipt_unavailable"),
    ) if active]
    return {
        "kind": value["kind"], "id": value["id"],
        "status": "pending" if pending else "checked_at_observation",
        "pending_reasons": pending, "build_sha256": _digest({
            k: value[k] for k in ("schema_version", "kind", "project_id", "id", "build")
        }),
        "candidate_sha256": candidate, "outputs_sha256": outputs, "freshness": freshness,
        "observed_at": value["freshness"]["observed_at"],
        "observed_snapshot": value["freshness"]["observed_snapshot"],
        "owner_receipt_observation": receipt, "source_packet_observation": source,
        "output_observation": output, "members_verified": members,
    }


def dependency_changes(value, observed):
    """Classify exact observed path changes and their declared downstream closure."""
    deps, _ = _immutable(value)
    require(type(observed) is dict and len(observed) <= MAX_ROWS, "observed_dependency_fields")
    for path, digest in observed.items():
        require(isinstance(path, str), "observed_path")
        _path(path)
        require(digest is None or (isinstance(digest, str) and SHA256.fullmatch(digest)),
                "observed_digest")
    changed = {key for key, row in deps.items() if row["ref"]["path"] in observed
               and observed[row["ref"]["path"]] != row["ref"]["sha256"]}
    affected = set(changed)
    while True:
        downstream = {key for key, row in deps.items() if affected.intersection(row["depends_on"])}
        if downstream <= affected:
            break
        affected.update(downstream)
    return {"changed": sorted(changed), "affected": sorted(affected),
            "impacts": sorted({deps[key]["impact"] for key in affected})}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--candidate-bytes", action="store_true", help="emit the exact review payload")
    args = parser.parse_args(argv)
    try:
        value = read_manifest(sys.stdin.buffer.read(MAX_RECORD_BYTES + 1))
        result = validate_manifest(value)
        sys.stdout.buffer.write(candidate_bytes(value) if args.candidate_bytes else canonical_bytes(result))
    except (OSError, ValueError, KeyError, TypeError, RecursionError) as error:
        reason = str(error) if isinstance(error, RecordError) else "invalid_manifest"
        sys.stdout.buffer.write(canonical_bytes({"status": "pending", "reason": reason}))
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
