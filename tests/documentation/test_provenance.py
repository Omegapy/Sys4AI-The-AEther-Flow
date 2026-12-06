"""Verify the page and collection provenance contract without rendering or Git writes."""
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import posixpath
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools/documentation"))
import provenance as p

PROJECT = "sys4ai-the-aether-flow"
SNAPSHOT = "a" * 40
OWNER = "fixture-publication-owner"


def ref(path, raw=b"fixture bytes"):
    return {"path": path, "sha256": sha256(raw).hexdigest()}


def dependency(identity, kind, reference, snapshot, *parents, impact="scientific"):
    return {"id": identity, "kind": kind, "ref": reference, "snapshot": snapshot,
            "depends_on": list(parents), "impact": impact}


def unreviewed():
    return {"state": "unreviewed", "reason": "observation_pending",
            "observed_at": None, "observed_snapshot": None, "dependencies": [], "evidence": []}


def fixture_packet():
    source = ref("Research/Problems/example/note.typ")
    return {
        "schema_version": 1, "document_id": "fixture-source", "snapshot": SNAPSHOT,
        "status": "resolved_with_dispositions", "edition": {
            "channel": "research_draft", "entrypoint": source,
            "composition": ref("Research/Problems/example/composition.json"),
        },
        "research": {
            "manifest": ref("Research/Problems/example/research-manifest.json"),
            "result_register": ref("Research/Problems/example/results.json"),
            "owner": {"admission": ref("Verification/example/saved-owner.json")},
            "question": {
                "source_assumptions": [{"assumption_id": "fixture-assumption", "dependencies": []}],
                "source_to_target": {"structural_premises": []}, "additions": [],
            },
            "results": [{"recorded": {"result_id": "fixture-result",
                                     "outcome": {"kind": "counterexample_to_entailment"}}}],
            "correspondence": [{"recorded": {"claims": [
                {"claim_id": "fixture-source-claim", "result_id": "fixture-result"}
            ]}}],
        },
    }


def base_build(snapshot, owner_ref):
    return {
        "snapshot": snapshot, "audience": {"description": "Æther-Flow fixture readers",
                                            "prerequisites": ["Read the supplied fixture question"],
                                            "reading_outcome": "Trace a claim to its exact source"},
        "owner": {"id": OWNER, "evidence": "scientific-owner"},
        "editorial": ["editorial"], "render": {
            "profile": "fixture-only", "normalization": "exact-bytes-v1",
            "tools": ["tool"], "templates": ["template"],
            "assets": [{"dependency": "figure-input", "license": "fixture-license"}],
            "options": [{"name": "print", "value": True}],
        },
        "dependencies": [
            dependency("scientific-owner", "owner_evidence", owner_ref, snapshot),
            dependency("editorial", "editorial", ref("fixtures/provenance/editorial.md"), None,
                       impact="editorial"),
            dependency("fixture-license", "license", ref("fixtures/provenance/LICENSE"), None,
                       impact="render"),
            dependency("figure-input", "asset", ref("fixtures/provenance/figure.csv"), None,
                       "fixture-license", impact="render"),
            dependency("template", "template", ref("fixtures/provenance/template.html"), None,
                       "figure-input", impact="render"),
            dependency("tool", "renderer", ref("tools/fixtures/render-inputs.json"), None,
                       "template", impact="render"),
        ],
    }


def envelope(kind, identity, build, files, links):
    return {"schema_version": 1, "kind": kind, "project_id": PROJECT, "id": identity,
            "build": build, "outputs": {"entrypoint": files[0]["ref"]["path"], "files": files},
            "links": links, "review": None, "admission": None, "integration": None,
            "freshness": unreviewed()}


def page_fixture(packet=None, packet_ref=None):
    packet = fixture_packet() if packet is None else packet
    source_id = packet["document_id"]
    packet_ref = ref("fixtures/provenance/resolver-packet.json", p.canonical_bytes(packet)) if (
        packet_ref is None) else packet_ref
    snapshot = packet["snapshot"]
    research, edition = packet["research"], packet["edition"]
    build = base_build(snapshot, research["owner"]["admission"])
    question = research["question"]
    assumptions = [
        {"id": row["assumption_id"], "source": "resolver-packet", "depends_on": row["dependencies"]}
        for row in question["source_assumptions"] + question["source_to_target"]["structural_premises"]
    ] + [
        {"id": row["addition_id"], "source": "resolver-packet", "depends_on": row["dependencies"]}
        for row in question["additions"]
    ]
    correspondence = research["correspondence"][0]["recorded"]["claims"][0]
    result_id = correspondence["result_id"]
    narrative = correspondence.get("narrative", {})
    locator = ({"dependency": "native-text", "kind": "label", "label": narrative["label"]}
               if narrative.get("kind") == "typst_label"
               else {"dependency": "resolver-packet", "kind": "record", "id": correspondence["claim_id"]})
    outcome = next(row["recorded"]["outcome"]["kind"] for row in research["results"]
                   if row["recorded"]["result_id"] == result_id)
    page_path = "docs/human/fixtures/" + source_id + ".html"
    figure_path = "docs/human/fixtures/" + source_id + "-figure.svg"
    build.update(page_type="scientific", source_document_id=source_id, publication_channel=edition["channel"],
                 assumptions=assumptions, claims=[
                     {"id": "fixture-page-claim", "source_claim_id": correspondence["claim_id"],
                      "result_id": result_id, "anchor": "claim", "outcome": outcome,
                      "evidence": ["resolver-packet", "native-text"],
                      "locations": [{"dependency": "resolver-packet", "kind": "record",
                                     "id": correspondence["claim_id"]}],
                      "assumptions": [row["id"] for row in assumptions]}
                 ], figures=[
                     {"id": "model-figure", "anchor": "figure", "output": figure_path,
                      "claims": ["fixture-page-claim"], "locations": [locator]}
                 ], equations=[
                     {"id": "model-equation", "anchor": "equation", "claims": ["fixture-page-claim"],
                      "locations": [locator]}
                 ])
    for name, source in (("manifest", research["manifest"]), ("results", research["result_register"]),
                         ("native-text", edition["entrypoint"]), ("composition", edition["composition"])):
        build["dependencies"].append(dependency(name, "source", source, snapshot))
    build["dependencies"].append(dependency("resolver-packet", "resolver_packet", packet_ref, snapshot,
                                            "manifest", "results", "scientific-owner"))
    html = ref(page_path, b"Synthetic page output bytes for manifest verification.\n")
    figure = ref(figure_path, b"Synthetic figure output bytes for manifest verification.\n")
    files = [{"kind": "html", "ref": html, "anchors": ["claim", "figure", "equation"]},
             {"kind": "asset", "ref": figure, "anchors": []}]
    source = edition["entrypoint"]
    links = [
        {"source": page_path, "kind": "candidate", "href": "#claim", "target": html},
        {"source": page_path, "kind": "asset", "href": Path(figure_path).name, "target": figure},
        {"source": page_path, "kind": "checkout_reference", "target": source,
         "href": posixpath.relpath(source["path"], posixpath.dirname(page_path))},
        {"source": page_path, "kind": "external_reference", "purpose": "pinned_git",
         "dependency": "native-text",
         "href": f"https://example.invalid/repo/blob/{snapshot}/{source['path']}"},
    ]
    return envelope("page", source_id + "-fixture", build, files, links)


def operational_fixture(snapshot, source_ref, owner_ref):
    build = base_build(snapshot, owner_ref)
    build["dependencies"].append(dependency("workflow", "source", source_ref, snapshot))
    build.update(page_type="operational", source_document_id=None, publication_channel=None,
                 assumptions=[], figures=[], equations=[], claims=[
                     {"id": "fixture-operational-claim", "anchor": "claim", "operational_status": "documented",
                      "evidence": ["workflow"], "locations": [{"dependency": "workflow", "kind": "record",
                                                               "id": "workflow"}]}
                 ])
    file_ref = ref("docs/human/fixtures/workflow.html", b"Synthetic operational output bytes.\n")
    files = [{"kind": "html", "ref": file_ref, "anchors": ["claim"]}]
    return envelope("page", "workflow-fixture", build, files, [])


def collection_fixture(pages):
    snapshot = pages[0]["build"]["snapshot"]
    build = base_build(snapshot, ref("Verification/example/collection-owner.json"))
    build["members"] = [
        {"id": page["id"], "snapshot": page["build"]["snapshot"],
         "candidate": ref("docs/human/manifests/" + page["id"] + "-candidate.json",
                          p.candidate_bytes(page)),
         "entrypoint": page["outputs"]["files"][0]["ref"], "anchors": page["outputs"]["files"][0]["anchors"]}
        for page in pages
    ]
    index = "docs/human/fixtures/index.html"
    files = [{"kind": "html", "ref": ref(index, b"Synthetic collection output bytes.\n"), "anchors": []}]
    links = [{"source": index, "kind": "candidate", "href": Path(member["entrypoint"]["path"]).name,
              "target": member["entrypoint"]} for member in build["members"]]
    return envelope("collection", "fixture-collection", build, files, links)


def integrate_fixture(page, owner_receipt):
    observed = p.validate_manifest(page)
    digest = observed["candidate_sha256"]
    page["review"] = {"candidate_sha256": digest, "decision": "accepted", "reviewer": "fixture-reviewer",
                      "receipt": ref("Evidence/fixtures/provenance/review.json")}
    page["admission"] = {"candidate_sha256": digest, "owner": OWNER,
                         "review_receipt": page["review"]["receipt"],
                         "receipt": ref("Evidence/fixtures/provenance/admission.json")}
    page["integration"] = {
        "candidate_sha256": digest, "owner": OWNER, "review_receipt": page["review"]["receipt"],
        "admission_receipt": page["admission"]["receipt"],
        "owner_receipt": ref("Evidence/fixtures/provenance/integration.json", owner_receipt),
        "target": {"project_id": PROJECT, "destination": "registered-fixture",
                   "ref": "refs/heads/codex/fixture-documentation", "path": "docs/human/fixtures"},
        "base": {"commit": SNAPSHOT, "tree": "d" * 40},
        "final": {"outputs_sha256": observed["outputs_sha256"],
                  "commit": "e" * 40, "tree": "f" * 40, "parents": [SNAPSHOT]},
    }


def freshness_fixture(record, state, changed_id=None):
    deps = record["build"]["dependencies"]
    stamps = [{"dependency": row["id"], "state": "observed_checked", "observed_sha256": row["ref"]["sha256"]}
              for row in deps]
    if changed_id:
        row = next(x for x in stamps if x["dependency"] == changed_id)
        row["state"] = state
        if state == "stale":
            row["observed_sha256"] = "1" * 64
        if state == "missing":
            row["observed_sha256"] = None
    return {"state": state, "reason": p.REASONS[state], "observed_at": "2026-12-02T08:00:00Z",
            "observed_snapshot": "b" * 40, "dependencies": stamps,
            "evidence": [ref("Evidence/fixtures/provenance/check.json")]}


class Provenance(unittest.TestCase):
    def setUp(self):
        self.page = page_fixture()

    def test_closed_shapes_and_portable_canonical_review_bytes(self):
        original = p.candidate_bytes(self.page)
        copy = p.read_manifest(json.dumps(self.page, indent=2, ensure_ascii=True).encode("ascii"))
        self.assertEqual(p.candidate_bytes(copy), original)
        self.assertIn("Æther".encode(), original)
        self.assertEqual(original.count(b"\n"), 1)
        self.assertEqual(p.validate_manifest(copy)["candidate_sha256"], sha256(original).hexdigest())
        for key in ("review", "admission", "integration", "freshness"):
            self.assertNotIn(key, json.loads(original))
        unknown = deepcopy(self.page)
        unknown["build"]["figures"][0]["unknown"] = "unsafe extension"
        with self.assertRaises(p.RecordError):
            p.validate_manifest(unknown)
        for bad in (2, True, None):
            with self.assertRaisesRegex(p.RecordError, "unknown_schema_version"):
                p.validate_manifest({**self.page, "schema_version": bad})
        with self.assertRaises(p.RecordError):
            p.validate_manifest({**self.page, "freshness": {**unreviewed(), "state": "current"}})
        with self.assertRaisesRegex(p.RecordError, "manifest_json"):
            p.read_manifest(b'{"schema_version":1,"schema_version":2}')

    def test_receipt_and_later_freshness_leave_review_identity_fixed(self):
        original = p.candidate_bytes(self.page)
        output = {
            self.page["outputs"]["files"][0]["ref"]["path"]: b"Synthetic page output bytes for manifest verification.\n",
            self.page["outputs"]["files"][1]["ref"]["path"]: b"Synthetic figure output bytes for manifest verification.\n",
        }
        self.assertEqual(p.validate_manifest(self.page, output_bytes=output)["output_observation"], "exact")
        changed_output = {**output, self.page["outputs"]["entrypoint"]: b"changed output bytes"}
        with self.assertRaisesRegex(p.RecordError, "output_digest_changed"):
            p.validate_manifest(self.page, output_bytes=changed_output)
        receipt = b"Synthetic receipt for a fixture operation, not a live authorization.\n"
        integrate_fixture(self.page, receipt)
        self.assertEqual(p.validate_manifest(self.page)["owner_receipt_observation"], "unavailable")
        self.assertEqual(p.validate_manifest(self.page, owner_receipt_bytes=receipt)["owner_receipt_observation"],
                         "exact")
        with self.assertRaisesRegex(p.RecordError, "owner_receipt_digest"):
            p.validate_manifest(self.page, owner_receipt_bytes=b"different fixture receipt")
        other = deepcopy(self.page)
        other["integration"]["target"]["project_id"] = "unrelated-project"
        with self.assertRaisesRegex(p.RecordError, "integration_target_project"):
            p.validate_manifest(other)
        other = deepcopy(self.page)
        other["integration"]["final"]["parents"] = [other["integration"]["final"]["commit"]]
        with self.assertRaisesRegex(p.RecordError, "integration_final_commit_cycle"):
            p.validate_manifest(other)
        for state in ("observed_checked", "stale", "missing", "known_inconsistent"):
            with self.subTest(state=state):
                self.page["freshness"] = freshness_fixture(
                    self.page, state, None if state == "observed_checked" else "scientific-owner"
                )
                validated = p.validate_manifest(
                    self.page, source_packet_bytes=p.canonical_bytes(fixture_packet()),
                    owner_receipt_bytes=receipt, output_bytes=output
                )
                self.assertEqual(validated["freshness"], state)
                self.assertEqual(validated["status"], "checked_at_observation" if state == "observed_checked"
                                 else "pending")
                self.assertEqual(validated["observed_at"], "2026-12-02T08:00:00Z")
                self.assertEqual(p.candidate_bytes(self.page), original)
        self.page["freshness"]["reason"] = "required_dependencies_checked"
        with self.assertRaisesRegex(p.RecordError, "observation_reason"):
            p.validate_manifest(self.page)

    def test_exact_packet_joins_owner_claim_scope_and_source_snapshot(self):
        packet = p.canonical_bytes(fixture_packet())
        self.assertEqual(p.validate_manifest(self.page, source_packet_bytes=packet)["source_packet_observation"],
                         "exact")
        detached = p.validate_manifest(self.page)
        self.assertEqual(detached["status"], "pending")
        self.assertIn("source_packet_unavailable", detached["pending_reasons"])
        for key, value in (("source_claim_id", "other-claim"), ("result_id", "other-result"),
                           ("outcome", "verified_derivation")):
            with self.subTest(key=key):
                wrong = deepcopy(self.page)
                wrong["build"]["claims"][0][key] = value
                with self.assertRaises(p.RecordError):
                    p.validate_manifest(wrong, source_packet_bytes=packet)
        wrong = deepcopy(self.page)
        wrong["build"]["dependencies"][0]["snapshot"] = "c" * 40
        with self.assertRaisesRegex(p.RecordError, "mixed_input_snapshot"):
            p.validate_manifest(wrong)
        wrong = deepcopy(self.page)
        wrong["build"]["dependencies"][0]["ref"] = ref("Verification/unselected/owner.json")
        with self.assertRaisesRegex(p.RecordError, "source_packet_owner"):
            p.validate_manifest(wrong, source_packet_bytes=packet)

    def test_operational_page_binds_committed_evidence_and_cannot_assert_scientific_result(self):
        page = operational_fixture(SNAPSHOT, ref("docs/physics-workflow.md"), ref("AGENTS.md"))
        self.assertIsNone(p.validate_manifest(page)["source_packet_observation"])
        claim = deepcopy(self.page["build"]["claims"][0])
        claim.update(evidence=["workflow"], assumptions=[], locations=[
            {"dependency": "workflow", "kind": "record", "id": "workflow"}
        ])
        page["build"]["claims"] = [claim]
        with self.assertRaisesRegex(p.RecordError, "scientific_claim_requires_source_packet"):
            p.validate_manifest(page)

    def test_owner_and_links_deny_case_aliases_stale_targets_and_path_escape(self):
        for path in ("/tmp/output.html", "../output.html", ".git/config", ".GIT/config", "docs/.GiT/index"):
            with self.subTest(path=path):
                bad = deepcopy(self.page)
                bad["build"]["dependencies"][0]["ref"]["path"] = path
                with self.assertRaises(p.RecordError):
                    p.validate_manifest(bad)
        bad = deepcopy(self.page)
        repeated = deepcopy(bad["build"]["dependencies"][0])
        repeated["id"] = "same-exact-evidence"
        bad["build"]["dependencies"].append(repeated)
        p.validate_manifest(bad)
        repeated["ref"]["path"] = repeated["ref"]["path"].lower()
        with self.assertRaisesRegex(p.RecordError, "path_case_alias"):
            p.validate_manifest(bad)
        bad = deepcopy(self.page)
        bad["outputs"]["files"].append({
            "kind": "html", "ref": ref(bad["outputs"]["entrypoint"].upper().replace(".HTML", ".html")),
            "anchors": [],
        })
        with self.assertRaisesRegex(p.RecordError, "path_case_alias"):
            p.validate_manifest(bad)
        for index, key, trial in ((0, "href", "#removed"), (1, "href", "../../../../figure.svg"),
                                  (3, "href", "javascript:alert(1)")):
            with self.subTest(trial=trial):
                bad = deepcopy(self.page)
                bad["links"][index][key] = trial
                with self.assertRaises(p.RecordError):
                    p.validate_manifest(bad)
        bad = deepcopy(self.page)
        bad["links"][2]["target"] = {**bad["links"][2]["target"], "sha256": "0" * 64}
        with self.assertRaisesRegex(p.RecordError, "stale_or_unknown_link_target"):
            p.validate_manifest(bad)

    def test_non_document_asset_changes_reach_only_declared_dependents(self):
        observations = {"fixtures/provenance/figure.csv": "1" * 64, "README.md": "2" * 64}
        self.assertEqual(p.dependency_changes(self.page, observations), {
            "changed": ["figure-input"], "affected": ["figure-input", "template", "tool"],
            "impacts": ["render"],
        })
        self.assertEqual(p.dependency_changes(self.page, {"README.md": "2" * 64}),
                         {"changed": [], "affected": [], "impacts": []})
        before = p.validate_manifest(self.page)
        self.page["outputs"]["files"][1]["ref"]["sha256"] = "3" * 64
        self.page["links"][1]["target"]["sha256"] = "3" * 64
        after = p.validate_manifest(self.page)
        self.assertEqual(before["build_sha256"], after["build_sha256"])
        self.assertNotEqual(before["candidate_sha256"], after["candidate_sha256"])
        self.assertNotEqual(before["outputs_sha256"], after["outputs_sha256"])
        bad = deepcopy(self.page)
        bad["build"]["dependencies"][1]["depends_on"] = ["template"]
        next(row for row in bad["build"]["dependencies"] if row["id"] == "template")["depends_on"] = ["editorial"]
        with self.assertRaisesRegex(p.RecordError, "causal_dependency_cycle"):
            p.validate_manifest(bad)

    def test_collection_binds_exact_member_candidate_with_independent_status(self):
        collection = collection_fixture([self.page])
        pages = {self.page["id"]: self.page}
        current = p.validate_manifest(collection, pages=pages)
        self.assertTrue(current["members_verified"])
        self.assertFalse(p.validate_manifest(collection)["members_verified"])
        integrate_fixture(self.page, b"independent receipt")
        self.assertEqual(current, p.validate_manifest(collection, pages=pages))
        bad = deepcopy(collection)
        bad["build"]["members"][0]["snapshot"] = "c" * 40
        with self.assertRaisesRegex(p.RecordError, "mixed_collection_snapshot"):
            p.validate_manifest(bad, pages=pages)
        self.page["build"]["render"]["options"][0]["value"] = False
        self.page["review"] = self.page["admission"] = self.page["integration"] = None
        with self.assertRaisesRegex(p.RecordError, "member_candidate_changed"):
            p.validate_manifest(collection, pages=pages)

    def test_cli_preserves_pending_unknown_version_without_authorizing_anything(self):
        completed = subprocess.run([sys.executable, "-IB", str(ROOT / "tools/documentation/provenance.py")],
                                   cwd=ROOT, input=b'{"schema_version":27}', capture_output=True, timeout=5)
        self.assertEqual(completed.returncode, 2)
        self.assertEqual(json.loads(completed.stdout),
                         {"status": "pending", "reason": "unknown_schema_version"})


if __name__ == "__main__":
    unittest.main()
