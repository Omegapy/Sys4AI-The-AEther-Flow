"""Read the author's exact source handoff and report the checks within its lease."""
import json
from pathlib import Path
import os
import re
import stat

import edition_records as ed
import native_delivery as native
import records_v2 as legacy
from source_records import ROOT, reference

work = Path("Verification/aether-human-readable-workflow/TASK-20261115-13533EC8/work/pilot-explanatory-author")
task = Path("Tasks/Task-ther-flow-human-readable-research-workflow-plan-20261115-106-2026-11-15--13533EC8/task.json")
value = json.loads(task.read_bytes())
active = value["orchestration"]["assignments"]["pilot-explanatory-author"]
assert active["state"] == "active" and active["generation"] == 2 and active["round"] == 1
assert active["native_id"] == "/root/human_readable_manager_g2/pilot_explanatory_author"
reads = active["fit"]["reads"]

handoff_path = work / "build-inputs.json"
handoff = native.ref(ROOT / handoff_path)
manifest = json.loads(handoff_path.read_bytes())
required = set(ed.schema("artifact")["edition_manifest"]["required"])
assert set(manifest) == required - {"schema_version", "kind", "owner", "stage_root", "runtime_profile", "schema"}
logical = manifest["logical_composition"]
binding = ed.table_binding(handoff, work)
logical_graph = legacy.composition(logical, reads)
explanation = ed.inspect_explanation(manifest["explanation"], logical, reads, current=binding)
assert explanation["reader_profile"] == manifest["reader_profile"]
dest_root = ed.package_root(manifest["work_kind"], manifest["work_id"], manifest["edition_id"])

retained = ed.read_record(manifest["predecessor_edition"], "retained_edition", reads)
ed._refs(retained, reads)
archive = next(ed.iter_rows(retained["installed_parts"], binding, reads=reads, row_kind="installed_part",
                            subject=retained["source_delivery"], required=True))
ed._check_pdf(archive, reads)
old = ed._read_ref(retained["family_snapshot"], reads)
selected, old_note = old["documents"]
old_comp = legacy.composition(selected["composition"], reads)
old_register = legacy.leaf(old["results"], "register", reads)
assert old_comp["entrypoint"] == selected["entrypoint"]
assert old_comp["entrypoint"]["path"].endswith("/exposition-final.typ")
assert legacy.composition(old_note["composition"], reads)["entrypoint"] == old_note["entrypoint"]
assert old_note["channel"] == "research_draft" and not old_note["formal_evidence"] and not old_note["correspondence"]
assert ed._read_ref(explanation["question"], reads) == old["question"]
for doc in (selected, old_note):
    for key in ("entrypoint", "composition"):
        reference(doc[key], reads)
    for key in ("manifest", "record", "pdf"):
        reference(doc["delivery"][key], reads)
assert selected["delivery"]["record"] == retained["source_delivery"]
assert archive["pdf"]["path"] != retained["legacy_path"]
alias = ROOT / retained["legacy_path"]
assert archive["pdf"]["sha256"] == native.ref(alias)["sha256"] == selected["delivery"]["pdf"]["sha256"]
assert stat.S_IMODE(alias.stat().st_mode) == archive["mode"] == 0o600
prior_build = ed._read_ref(selected["delivery"]["manifest"], reads)
prior_record = ed._read_ref(selected["delivery"]["record"], reads)
assert prior_record["state"] == "accepted" and prior_build["owner"] == prior_record["owner"]
assert [part["outputs"] for part in prior_record["documents"] if part["id"] == manifest["work_id"]] == [[selected["delivery"]["pdf"]]]
assert (ROOT / archive["pdf"]["path"]).is_file() and archive["bytes"] == 64746

matched_content = {row["unit_id"]: row for row in ed.indexed_rows(
    explanation["content_map"], binding, row_kind="content", key="unit_id", subject=logical, reads=reads)}
old_labels = native.label_inventory(selected["composition"])
assert {row["label"] for row in old_labels["labels"]} <= matched_content.keys()
assert "projector-bibliography" in matched_content and len(matched_content) == 28
assert all(row["review"] is None for row in matched_content.values())
candidate_claims = {row["claim_id"] for row in ed.indexed_rows(
    explanation["argument_map"], binding, row_kind="argument", key="claim_id", subject=logical, reads=reads)}
assert {"observer-projector-orthogonal", "observer-projector-idempotent",
        "a02", "d06", "d07", "d07-fundamental-lemma", "d08"} <= candidate_claims

readable = {"guide.md", "reader-prerequisites.md"}
for field in ("guide", "reader_profile"):
    reference(manifest[field], reads)
public_rows = list(ed.iter_rows(manifest["companions"], binding, reads=reads, row_kind="source", subject=logical))
profile = ed.read_record(manifest["reader_profile"], "reader_profile", reads, family="research")
assert len(public_rows) == 1 and public_rows == list(ed.iter_rows(
    profile["prerequisites"], binding, reads=reads, row_kind="source", subject=logical))
assert {Path(row["source"]["path"]).name for row in public_rows} | {Path(manifest["guide"]["path"]).name} == readable

def citation_keys(paths):
    return {key.rstrip(".:") for ref in paths for key in re.findall(
        r"@([A-Za-z][A-Za-z0-9_.:-]*)", Path(ref["path"]).read_text()) if not key.startswith("eq-")}

def dependencies(file):
    text = file.read_text()
    return set(re.findall(r'(?:#import|#?include)\s+"([^"]+)"', text))

logical_required = {legacy.identity(item) for field in ed.COMPOSITION_ROLES for item in logical_graph[field]}
covered = set()
part_checks = []
parts = list(ed.iter_rows(manifest["parts"], binding, reads=reads, row_kind="part", subject=logical, required=True))
for part in parts:
    ed._part_identity(part, root=dest_root)
    subject = part["composition"]
    candidate = legacy.composition(subject, reads)
    assert candidate["document_id"] == manifest["work_id"] and candidate["label_inventory"] == part["label_inventory"]
    assert candidate["bibliography"] == old_comp["bibliography"]
    labels = native.label_inventory(subject)
    expected = {legacy.identity(candidate["entrypoint"]): "source"}
    expected.update({legacy.identity(ref): role for field, role in ed.COMPOSITION_ROLES.items() for ref in candidate[field]})
    declared = list(ed.iter_rows(part["inputs"], binding, reads=reads, row_kind="input", subject=subject, required=True))
    syntax = {}
    extra = []
    for item in declared:
        source = reference(item["source"], reads)
        if item["role"] == "formal_evidence":
            extra.append(item["source"])
            continue
        identity = legacy.identity(item["source"])
        assert expected.pop(identity) == item["role"], item
        if source.suffix == ".typ":
            syntax[Path(item["logical_path"])] = dependencies(source)
        covered.add(identity)
    assert not expected and extra == selected["formal_evidence"]
    for consumer, requested in syntax.items():
        for literal in requested:
            required_path = Path(literal[1:]) if literal.startswith("/") else consumer.parent / literal
            assert required_path in syntax, (consumer, literal)
    assert set(syntax) == {Path(i["logical_path"]) for i in declared if i["source"]["path"].endswith(".typ")}
    srcs = [candidate["entrypoint"], *candidate["includes"]]
    keys = citation_keys(srcs)
    assert keys == ({"EllisVanElst1999"} if part["position"] == 1 else {"EllisVanElst1999", "Carroll1997"})
    assert '#references()' in reference(candidate["entrypoint"], reads).read_text()
    ed._content_rows(part["content_map"], binding, reads, subject)
    prereqs = list(ed.iter_rows(part["prerequisites"], binding, reads=reads, row_kind="source", subject=subject))
    assert prereqs == public_rows
    part_checks.append({"part": part["part_id"], "source_dependencies": len(declared),
                        "authored_labels": len(labels["labels"]), "citation_keys": sorted(keys),
                        "pdf": "pending qualified build"})
assert len(parts) == 2 and logical_required <= covered
all_labels = native.label_inventory(logical)
assert len(all_labels["labels"]) == sum(p["authored_labels"] for p in part_checks)
assert len({row["label"] for row in all_labels["labels"]}) == len(all_labels["labels"])

guide_path = reference(manifest["guide"], reads)
guide = guide_path.read_text()
for part in parts:
    destination = os.path.relpath(ROOT / part["destination"], guide_path.parent)
    assert guide.count(destination) == 1
assert manifest["edition_id"] in guide
for filename in ("edition.typ", "part-0001.typ", "part-0002.typ", "reader-prerequisites.md"):
    assert (guide_path.parent / filename).is_file()
    assert f"]({filename})" in guide

history = guide_path.parent / "history"
assert native.ref(history / "research-manifest-v2-snapshot.json")["sha256"] == retained["family_snapshot"]["sha256"]
assert retained["status"] == "stale_or_blocked"
crosswalk = json.loads((work / "release-input-crosswalk.json").read_bytes())
assert crosswalk["problem_version"] == old_register["version"] == old["version"]
assert crosswalk["document"]["composition"] == logical
assert crosswalk["state"] == "private_authoring_input_pending_attributable_correspondence"
assert len(crosswalk["result_rows"]) == len(old_register["results"]) == 2
for a, b in zip(crosswalk["result_rows"], old_register["results"], strict=True):
    assert a["result_id"] == b["result_id"] and a["version"] == b["version"]
    assert a["unchanged_statement"] == b["statement"]
    assert a["unchanged_proof_support"] == [r for r in b["support"] if r["kind"] == "proof"]
    assert a["unchanged_formal_status"] == b["statuses"]["formal"]
    assert a["unchanged_scientific_outcome"] == b["outcome"]
    assert a["proposed_narrative"] == a["reviewer_claim_input"]["narrative"]
    assert a["proposed_narrative"]["label"] == b["narrative"]["label"]
    legacy.locator(a["proposed_narrative"], reads)

for ref in active["context"]:
    reference(ref, reads)
base = Path("Research/manuscript-family.json")
expected_family = work.parent.parent / "manager/g2-task011-preimages/manuscript-family.json"
assert base.read_bytes() == expected_family.read_bytes()
assert not (ROOT / ed.PILOT_ROOT / "research-manifest-v3.json").exists()
assert not (ROOT / dest_root).exists()

readback = {
    "status": "authored_source_graph_static_checks_passed",
    "canonical_assignment_revision_observed": value["revision"],
    "handoff": handoff, "logical_composition": logical,
    "argument_claims": len(candidate_claims), "content_units": len(matched_content),
    "parts": part_checks,
    "public_reader_assets": [manifest["guide"], manifest["reader_profile"], public_rows[0]["source"]],
    "protected_bound_inputs": len(active["context"]),
    "live_family_matches_scoped_preimage": True,
    "archived_predecessor": archive,
    "retained_formal_binding": selected["formal_evidence"],
    "formal_dependency_role": "formal_evidence, excluded from staged render operands",
    "fit_boundary": "Direct builder part admission must reopen scoped records_v2.formal with its own exact legacy scientific and nonvacuity references.",
}
print(json.dumps(readback, indent=2))
