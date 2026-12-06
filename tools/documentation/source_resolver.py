#!/usr/bin/env python3
"""Read scoped, exact scientific evidence from one committed Git snapshot.

The resolver checks source identity and projects existing owner records. It does
not run an evidence producer or qualify a new scientific result or delivery.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import time

# The physics tools use adjacent modules when invoked as scripts.
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "physics"))
import edition_records
import records_v2
from native_delivery import _shape as native_v1_shape
from source_records import RecordError, _decode_json, require, safe_relative

MAX_REFS = 128
MAX_EMBEDDED_REFS = 512
MAX_REQUEST_BYTES = 131_072
MAX_BLOB_BYTES = 2 * 1024 * 1024
MAX_RECORD_BYTES = 250_000
MAX_TOTAL_BYTES = 8 * 1024 * 1024
MAX_PATH = 512
SHA256 = re.compile(r"[0-9a-f]{64}")

# These retained leaves cannot establish a live qualification for their owner.
HISTORICAL = {"owner_admission", "artifact_manifest", "delivery_record",
              "scientific_acceptance", "formal_projection", "historical"}
RECORDS = {
    "results": "register",
    "composition": "composition",
    "correspondence": "correspondence",
    "artifact_manifest": "artifact_manifest",
    "formal_check": "formal_check",
}
KINDS = HISTORICAL | set(RECORDS) | {
    "research_manifest", "delivery_projection", "published_edition",
    "claim_map", "source", "pdf", "evidence",
}


def exact_ref(value):
    require(type(value) is dict and set(value) == {"path", "sha256"}, "reference_fields")
    path, digest = value["path"], value["sha256"]
    require(isinstance(path, str) and len(path) <= MAX_PATH, "reference_path_length")
    safe_relative(path)
    require(isinstance(digest, str) and SHA256.fullmatch(digest), "reference_digest")
    return path, digest


class GitSnapshot:
    """Read regular blobs by exact tree path with no working-tree fallback."""

    def __init__(self, repo, commit):
        self.repo = Path(repo).resolve(strict=True)
        require(self.repo.is_dir(), "repository_directory_required")
        require(isinstance(commit, str) and re.fullmatch(r"[0-9a-f]{40}|[0-9a-f]{64}", commit),
                "full_commit_required")
        self.commit = commit
        self.deadline = time.monotonic() + 30
        self.remaining = MAX_TOTAL_BYTES
        # Do not inherit caller-provided Git directories, object stores or filters.
        self.env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
        self.env.update(GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull,
                        GIT_NO_LAZY_FETCH="1")
        top = self.git("rev-parse", "--show-toplevel")
        require(Path(os.fsdecode(top.rstrip(b"\n"))).resolve() == self.repo,
                "repository_root_required")
        algorithm = self.git("rev-parse", "--show-object-format").strip()
        widths = {b"sha1": 40, b"sha256": 64}
        require(widths.get(algorithm) == len(commit), "commit_object_format")
        self.algorithm = algorithm.decode("ascii")
        require(self.git("cat-file", "-t", commit).strip() == b"commit", "commit_object_required")

    def git(self, *args, absent=False):
        time_left = self.deadline - time.monotonic()
        require(time_left > 0, "snapshot_deadline")
        command = ["git", "--no-optional-locks", "--no-replace-objects", "--literal-pathspecs",
                   "-c", "protocol.allow=never", "-C", str(self.repo), *args]
        try:
            done = subprocess.run(command, cwd=self.repo, env=self.env, stdin=subprocess.DEVNULL,
                                  capture_output=True, timeout=min(4, time_left), check=False)
        except subprocess.TimeoutExpired as exc:
            raise RecordError("snapshot_deadline") from exc
        if absent and done.returncode:
            return None
        require(done.returncode == 0, "git_read_failed:" + args[0])
        return done.stdout

    def observe(self, kind, ref):
        path, digest = exact_ref(ref)
        row = {"kind": kind, **ref, "state": "unavailable", "reason": "absent_from_commit"}
        entry = self.git("ls-tree", "-lz", "--full-tree", self.commit, "--", path)
        if not entry:
            return row, None
        header, separator, name = entry.partition(b"\t")
        fields = header.split()
        if (not separator or name != path.encode("ascii") + b"\0" or len(fields) != 4
                or fields[:2] not in ([b"100644", b"blob"], [b"100755", b"blob"])):
            row.update(state="unverified", reason="not_exact_regular_blob")
            return row, None
        oid, size = fields[2:]
        row["git_blob"] = oid.decode("ascii")
        if not size.isdigit():
            row["reason"] = "committed_blob_unavailable"
            return row, None
        size = int(size)
        row["bytes"] = size
        if size > MAX_BLOB_BYTES or size > self.remaining:
            row.update(state="unverified", reason="blob_read_budget")
            return row, None
        self.remaining -= size
        raw = self.git("cat-file", "blob", row["git_blob"], absent=True)
        if raw is None:
            row["reason"] = "committed_blob_unavailable"
            return row, None
        blob = hashlib.new(self.algorithm, b"blob " + str(size).encode("ascii") + b"\0")
        blob.update(raw)
        require(len(raw) == size and blob.hexdigest() == row["git_blob"], "git_blob_identity")
        row["observed_sha256"] = hashlib.sha256(raw).hexdigest()
        if row["observed_sha256"] != digest:
            row.update(state="stale", reason="committed_digest_differs")
            return row, None
        row.update(state="historical" if kind in HISTORICAL else "current",
                   reason="exact_retained_record" if kind in HISTORICAL else "exact_selected_snapshot")
        return row, raw


class Evidence:
    """Observe only the declared pairs and keep undispatched references visible."""

    def __init__(self, snapshot, selected):
        self.rows = {}
        self.records = {}
        self.selected = {}
        for item in selected:
            require(type(item) is dict and set(item) == {"kind", "path", "sha256"},
                    "typed_reference_fields")
            kind = item["kind"]
            require(isinstance(kind, str) and kind in KINDS, "reference_kind")
            ref = {k: item[k] for k in ("path", "sha256")}
            pair = exact_ref(ref)
            require(pair not in self.rows, "duplicate_reference")
            self.selected.setdefault(kind, []).append(ref)
            row, raw = snapshot.observe(kind, ref)
            self.rows[pair] = row
            if raw is not None and kind not in {
                    "source", "pdf", "evidence", "historical", "owner_admission"}:
                if len(raw) > MAX_RECORD_BYTES:
                    row.update(state="unverified", reason="bounded_record_size")
                    continue
                try:
                    value = _decode_json(raw)
                except (ValueError, RecursionError):
                    row.update(state="unverified", reason="invalid_record_json")
                    continue
                if type(value) is not dict:
                    row.update(state="unverified", reason="record_object_required")
                    continue
                self.records[pair] = value

    def row(self, ref):
        pair = exact_ref(ref)
        if pair not in self.rows:
            require(len(self.rows) < MAX_EMBEDDED_REFS, "embedded_reference_bound")
            self.rows[pair] = {"kind": "referenced_evidence", **ref, "state": "unverified",
                               "reason": "outside_selected_references"}
        return self.rows[pair]

    def record(self, ref, kind):
        pair = exact_ref(ref)
        if pair not in self.records or self.rows[pair]["kind"] != kind:
            return None
        value = self.records[pair]
        try:
            if kind in RECORDS:
                records_v2.shape(value, RECORDS[kind], artifact=kind == "artifact_manifest")
            elif kind == "published_edition":
                edition_records.shape(value, "published_edition")
            elif kind == "delivery_record":
                native_v1_shape(value, "record")
        except RecordError:
            self.rows[pair].update(state="unverified", reason="invalid_owner_record")
            return None
        return value

    def one(self, kind):
        selected = self.selected.get(kind, [])
        require(len(selected) <= 1, "one_selected_record:" + kind)
        return selected[0] if selected else None

    def states(self, value):
        rows = {exact_ref(ref): self.row(ref) for ref in records_v2.refs(value)}
        return sorted({row["state"] for row in rows.values()}) or ["unverified"]


def _manifest(evidence, ref):
    value = evidence.record(ref, "research_manifest")
    if value is None:
        return None
    version = value.get("schema_version")
    if type(version) is not int or version not in (2, 3):
        evidence.row(ref).update(state="unverified", reason="unsupported_research_manifest_version")
        return None
    try:
        if version == 2:
            records_v2.shape(value, "manifest")
            path, digest = records_v2.SCHEMAS["research"]
            schema = {"path": path, "sha256": digest}
        else:
            edition_records.shape(value, "research_manifest", family="research")
            schema = edition_records.schema_ref("research")
        require(value["schema"] == schema, "research_schema_pin")
    except RecordError:
        evidence.row(ref).update(state="unverified", reason="invalid_research_manifest")
        return None
    return value


def _results(evidence, manifest, doc):
    ref = manifest["results"]
    register = evidence.record(ref, "results")
    if register is None:
        return [], []
    require((register["problem_id"], register["version"]) ==
            (manifest["problem_id"], manifest["version"]), "result_register_identity")
    all_ids = {row["result_id"] for row in register["results"]}
    require(len(all_ids) == len(register["results"]), "duplicate_result_identity")
    rows = [r for r in register["results"] if r["document_id"] == doc["document_id"]]
    ids = {row["result_id"] for row in rows}
    results = [{"recorded": row, "evidence_states": {
                name: evidence.states(status) for name, status in row["statuses"].items()
            }} for row in rows]
    claims = []
    for ref in doc["correspondence"]:
        review = evidence.record(ref, "correspondence")
        if review is None:
            continue
        require(review["document_id"] == doc["document_id"]
                and review["composition"] == doc["composition"], "correspondence_identity")
        require(all(c["result_id"] in ids for c in review["claims"]), "correspondence_result_identity")
        claims.append({"reference": ref, "recorded": review})
    return results, claims


def _legacy_delivery(evidence, ref, manifest, doc, results):
    """Join a retained delivery and its published projection without rechecking a build."""
    delivery = doc.get("delivery")
    if delivery is None:
        return None
    original = evidence.record(delivery["record"], "delivery_record")
    artifact = evidence.record(delivery["manifest"], "artifact_manifest")
    if original is not None:
        original_ref = original["manifest"]
        require(original["state"] == "accepted" and
                all(original_ref[k] == v for k, v in delivery["manifest"].items()),
                "native_acceptance_binding")
        require(artifact is None or original["owner"] == artifact["owner"], "native_owner_binding")
        records = [d for d in original["documents"] if d["id"] == doc["document_id"]]
        require(len(records) == 1 and any(
            all(out.get(k) == v for k, v in delivery["pdf"].items()) for out in records[0]["outputs"]
        ), "native_pdf_binding")
    state = evidence.row(delivery["record"])["state"]
    output = {"record": delivery["record"], "manifest": delivery["manifest"],
              "pdf": delivery["pdf"], "historical_record_state": state,
              "recorded_status": original["state"] if original else None, "projection": None}
    if original is not None:
        output["retained_acceptance"] = {
            key: {k: original[key][k] for k in ("path", "sha256")}
            for key in ("owner_admission", "layout_review")
        }
    projection_ref = evidence.one("delivery_projection")
    projection = evidence.record(projection_ref, "delivery_projection") if projection_ref else None
    if projection is None:
        return output
    require(type(projection.get("schema_version")) is int and projection["schema_version"] == 1
            and projection.get("kind") == "qualified_local_research_delivery",
            "delivery_projection_version")
    require(projection.get("research_manifest") == ref
            and projection.get("results") == manifest["results"]
            and projection.get("record_owner") == manifest["owner"]
            and projection.get("delivery") == delivery
            and projection.get("composition") == doc["composition"], "delivery_projection_binding")
    if projection.get("status") == "accepted_local_research_draft":
        require(doc["channel"] == "research_draft", "delivery_projection_channel")
    pdf = projection.get("pdf")
    exact_ref(pdf)
    require(pdf["sha256"] == delivery["pdf"]["sha256"], "delivery_projection_pdf")
    output.update(recorded_status=projection["status"], projection={
        "reference": projection_ref, "local_pdf": pdf, "scope": projection["scope"],
        "distribution": projection["distribution"],
        "scientific_acceptance": projection.get("scientific_acceptance"),
        "scientific_claim": projection.get("scientific_claim"),
        "scientific_result_reference": projection.get("accepted_scientific_result"),
        "claim_map": projection.get("claim_map"), "edition": projection.get("edition"),
        "formal_records": projection.get("formal_records", {}),
        "finite_result_id": projection.get("finite_result_id"),
    })
    acceptance_ref = evidence.one("scientific_acceptance")
    acceptance = evidence.record(acceptance_ref, "scientific_acceptance") if acceptance_ref else None
    original_ref = projection.get("accepted_scientific_result")
    if acceptance is not None:
        require(original_ref is not None and exact_ref(original_ref)[1] == acceptance_ref["sha256"]
                and acceptance.get("scientific_acceptance") == projection["scientific_acceptance"]
                and acceptance["scientific_result"]["claim"] == projection["scientific_claim"],
                "scientific_acceptance_projection_binding")
        output["scientific_acceptance_projection"] = {
            "reference": acceptance_ref, "original": original_ref,
            "claim": acceptance["scientific_result"]["claim"], "limits": acceptance["scientific_limits"],
        }
    formal_ref = evidence.one("formal_projection")
    formal = evidence.record(formal_ref, "formal_projection") if formal_ref else None
    if formal is not None and results:
        result_id = projection.get("finite_result_id")
        original_formal = projection.get("formal_records", {}).get(result_id)
        matches = [r["recorded"] for r in results if r["recorded"]["result_id"] == result_id]
        require(formal.get("kind") == "integrated_finite_formal_proof_handoff"
                and formal.get("schema_version") == 1 and original_formal is not None
                and formal.get("formal_record") == original_formal and len(matches) == 1
                and matches[0]["statuses"]["formal"]["admission"] == original_formal,
                "formal_projection_binding")
        output["formal_projection"] = {
            "reference": formal_ref, "original": original_formal, "result_id": result_id,
            "recorded_status": formal["status"], "statement": formal["theorem"],
            "formal_scope": formal["formal_scope"], "scientific_scope": formal["scientific_scope"],
        }
    elif formal is not None:
        output["formal_projection"] = {"reference": formal_ref, "state": "unverified",
                                       "reason": "result_register_unavailable"}
    return output


def resolve(repo, request):
    """Return observed source identities and recorded statuses for one document."""
    require(type(request) is dict and set(request) ==
            {"schema_version", "snapshot", "document_id", "refs"}, "source_request_fields")
    require(type(request["schema_version"]) is int and request["schema_version"] == 1,
            "source_request_version")
    identity = request["document_id"]
    require(isinstance(identity, str) and re.fullmatch(r"[A-Za-z0-9_.-]{1,128}", identity),
            "document_identity")
    refs = request["refs"]
    require(isinstance(refs, list) and 1 <= len(refs) <= MAX_REFS, "selected_reference_bound")
    snapshot = GitSnapshot(repo, request["snapshot"])
    evidence = Evidence(snapshot, refs)
    manifest_ref = evidence.one("research_manifest")
    require(manifest_ref is not None, "selected_research_manifest_required")
    manifest = _manifest(evidence, manifest_ref)
    packet = {"schema_version": 1, "snapshot": snapshot.commit, "document_id": identity,
              "research": None, "edition": None, "status": "pending"}
    if manifest is not None:
        docs = [row for row in manifest["documents"] if row["document_id"] == identity]
        require(len(docs) == 1, "document_manifest_identity")
        doc = docs[0]
        composition = evidence.record(doc["composition"], "composition")
        if composition is not None:
            require(composition["document_id"] == identity
                    and composition["entrypoint"] == doc["entrypoint"]
                    and all(f in composition["includes"] for f in doc["fragments"]), "composition_binding")
        results, claims = _results(evidence, manifest, doc)
        packet["research"] = {
            "manifest": manifest_ref, "version": manifest["version"], "problem_id": manifest["problem_id"],
            "question": manifest["question"], "owner": manifest["owner"],
            "results": results, "result_register": manifest["results"], "correspondence": claims,
        }
        packet["edition"] = {
            "channel": doc["channel"], "entrypoint": doc["entrypoint"], "fragments": doc["fragments"],
            "composition": doc["composition"], "composition_record": composition,
            "formal_evidence": doc["formal_evidence"],
            "delivery": _legacy_delivery(evidence, manifest_ref, manifest, doc, results),
        }
        if doc.get("edition") is not None:
            ref = doc["edition"]
            published = evidence.record(ref, "published_edition")
            if published is not None:
                require(published["work_id"] == identity, "published_edition_identity")
            packet["edition"]["published_edition"] = {
                "reference": ref, "recorded": published, "explanation": doc["explanation"],
            }
        claim_ref = evidence.one("claim_map")
        claim_map = evidence.record(claim_ref, "claim_map") if claim_ref else None
        if claim_map is not None:
            delivery = packet["edition"]["delivery"]
            projection = delivery["projection"] if delivery else None
            if projection is None:
                packet["research"]["claim_map"] = {
                    "reference": claim_ref, "state": "unverified",
                    "reason": "delivery_projection_unavailable",
                }
            else:
                require(projection["claim_map"] == claim_ref, "claim_map_projection_binding")
                pdf = projection["local_pdf"]
                require((Path(claim_ref["path"]).parent / safe_relative(claim_map["article"])).as_posix()
                        == pdf["path"] and claim_map.get("article_sha256") == pdf["sha256"],
                        "claim_map_source")
                claim_ids = [row["claim_id"] for row in claim_map["claims"]]
                require(len(claim_ids) == len(set(claim_ids)), "duplicate_claim_map_identity")
                packet["research"]["claim_map"] = {"reference": claim_ref, "recorded": claim_map}
        evidence.states({"research": packet["research"], "edition": packet["edition"],
                         "composition": composition, "predecessors": manifest["update"]["previous"]})
        required = (manifest["results"], doc["composition"], doc["entrypoint"], *doc["fragments"])
        if results and composition is not None and all(
                evidence.row(ref)["state"] == "current" for ref in required):
            packet["status"] = "resolved_with_dispositions"
    packet["evidence"] = sorted(evidence.rows.values(), key=lambda row: (row["path"], row["sha256"]))
    return packet


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, required=True, help="explicit repository root")
    args = parser.parse_args(argv)
    try:
        request = sys.stdin.buffer.read(MAX_REQUEST_BYTES + 1)
        require(len(request) <= MAX_REQUEST_BYTES, "source_request_size")
        packet = resolve(args.repo, _decode_json(request))
    except (OSError, ValueError, KeyError, TypeError, RecursionError) as exc:
        # Do not echo owner record content or paths from malformed input.
        reason = str(exc) if isinstance(exc, RecordError) else "invalid_source_input"
        packet = {"schema_version": 1, "status": "pending", "reason": reason}
        print(json.dumps(packet, sort_keys=True))
        return 2
    print(json.dumps(packet, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
