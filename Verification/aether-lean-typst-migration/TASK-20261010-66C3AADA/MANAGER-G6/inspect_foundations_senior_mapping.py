"""Reconcile the selected Foundations proposal against its original exact packet."""

from collections import Counter
from functools import lru_cache
import hashlib
import json
from pathlib import Path

from task_operations import MANAGER, ROOT, TASK, TASK_DIR, encoded, keep, read, ref, state


PROPOSAL = TASK_DIR / "artifacts/orchestration/work/G6-FOUNDATIONS-SEN/round6/synthesis-v1"


@lru_cache(maxsize=None)
def exact_bytes(path, digest):
    return read({"path": path, "sha256": digest})


def raw(reference):
    return exact_bytes(reference["path"], reference["sha256"])


def obj(reference):
    return json.loads(raw(reference))


def pointer(reference, locator):
    result = obj(reference)
    assert locator.startswith("/")
    for name in locator[1:].split("/"):
        name = name.replace("~1", "/").replace("~0", "~")
        result = result[int(name)] if isinstance(result, list) else result[name]
    return result


def exact_span(row):
    start, end = row["start_line"], row["end_line"]
    lines = raw(row["source"]).splitlines(keepends=True)
    assert 1 <= start <= end <= len(lines)
    assert hashlib.sha256(b"".join(lines[start-1:end])).hexdigest() == row["span_sha256"]


def main():
    task = state()
    assert task["revision"] == 1674
    task_ref = ref(TASK)
    selected = {name: ref(PROPOSAL / name) for name in (
        "claim-selection.json", "implementation-specification.json", "material-dispositions.json",
        "open-owner-duties.json", "composition.json", "label-inventory.json",
    )}
    selection = obj(selected["claim-selection.json"])
    specification = obj(selected["implementation-specification.json"])
    material = obj(selected["material-dispositions.json"])
    duties = obj(selected["open-owner-duties.json"])["duties"]
    packet = obj(selection["packet"])
    labels = {item["label"]: item["span"] for item in obj(selected["label-inventory.json"])["labels"]}
    assert len(labels) == 33 and len(packet["source"]) == 2 and len(packet["source_occurrence_claims"]) == 44
    assert selection["ordered_claims"] == packet["claims"] and len(packet["claims"]) == 63
    assert selection["ordered_home_owner_claims"] == packet["home_owner_claims"] and len(packet["home_owner_claims"]) == 41
    assert selection["later_and_retained_owner_rows"] == packet["dependency_reuse"] and len(packet["dependency_reuse"]) == 22
    assert set(duties) == set(packet["owned_obligations"]) and len(duties) == 21
    assert selection["only_retained_checked_claims"] == ["G06", "G07"] and selection["new_checked_credit"] == []
    assert len(selection["claim_shards"]) == 4 and len(selection["source_qualification_refs"]) == 134
    claims = {}
    for shard in selection["claim_shards"]:
        rows = obj(shard)["claims"]
        assert not set(rows).intersection(claims)
        claims.update(rows)
    assert set(claims) == set(packet["claims"])

    occurrences = Counter()
    qualifications = Counter()
    for claim_id, row in claims.items():
        binding = packet["claim_leaf_bindings"][claim_id]
        assert row["source_claim"] == binding
        frozen = pointer(binding["leaf"], binding["json_pointer"])
        assert row["id"] == claim_id == frozen["claim_id"]
        assert row["home_owner"] == (claim_id in packet["home_owner_claims"])
        assert row["home"] == frozen["proposed_home"]
        assert row["exact_statement"] == frozen["statement"]
        assert row["premises_and_scope"] == frozen["domain_and_assumptions"]
        assert row["precision"] == frozen["precision_and_scope"]
        assert row["claim_dependencies"] == frozen["dependencies"]
        assert row["argument"].strip() and row["remaining"].strip()
        locator = row["source_occurrences"]
        assert len(frozen["occurrences"]) == locator["count"]
        assert pointer(locator["leaf"], locator["json_pointer"]) == frozen["occurrences"]
        for occurrence in frozen["occurrences"]:
            exact_span(occurrence)
            occurrences[occurrence["document_id"]] += 1
        locator = row["source_requirements"]
        assert pointer(locator["leaf"], locator["json_pointer"]) == frozen["source_requirement_refs"]
        assert locator["ids"] == [q["id"] for q in frozen["source_requirement_refs"]]
        for qualification in frozen["source_requirement_refs"]:
            qualifications[qualification["id"]] += 1
            assert selection["source_qualification_refs"][qualification["id"]] == qualification
        native = row["native"]
        assert native["composition"] == selected["composition.json"] and native["document_id"] == packet["document_id"]
        assert native["span"] == labels[native["label"]]
        exact_span(native["span"])
        evidence = row["evidence"]
        a = pointer(evidence["A"]["artifact"], evidence["A"]["json_pointer"])
        b = pointer(evidence["B"]["artifact"], evidence["B"]["json_pointer"])
        assert a["source_row"] == binding == b["exact_frozen_claim"] and b["claim_id"] == claim_id
        assert (row["disposition"] == "retained_checked_exact_scope") == (claim_id in ("G06", "G07"))

    assert set(qualifications) == set(selection["source_qualification_refs"])
    unique_qualification_spans = 0
    linked_qualification_spans = 0
    for qualification in selection["source_qualification_refs"].values():
        found = pointer(qualification["leaf"], qualification["json_pointer"])
        assert found["requirement_id"] == qualification["id"]
        for span in found["source_spans"]:
            exact_span(span)
            unique_qualification_spans += 1
            linked_qualification_spans += qualifications[qualification["id"]]
    assert (sum(occurrences.values()), occurrences[packet["document_id"]], len(occurrences)) == (1008, 83, 12)
    assert (unique_qualification_spans, linked_qualification_spans) == (260, 727)

    original_duties = {r["obligation"]["id"]: r for r in packet["owned_obligation_resolution"]}
    for duty_id, row in duties.items():
        original = original_duties[duty_id]
        claim = claims[row["claim_id"]]
        assert row["id"] == duty_id and row["claim_id"] == original["claim_id"]
        assert row["frozen_claim"] == original["row"] == claim["source_claim"]
        assert row["exact_original_target"] == original["obligation"]["target"]
        assert row["original_missing"] == original["obligation"]["missing"]
        assert row["retained_argument"] == claim["argument"] and row["current_individual_duty"] == claim["remaining"]
        assert row["native"] == claim["native"] and row["evidence"] == claim["evidence"]
        evidence = row["retained_candidate_B_obligation"]
        assert pointer(evidence["artifact"], evidence["json_pointer"])["claim_id"] == row["claim_id"]
        assert row["status"] == "open_at_integrated_acceptance_or_source_specification"

    original_material = obj(ref(MANAGER / "foundations-senior-materials-r1671.json"))
    for key in ("candidate_ids", "review_ids", "candidates", "reviews"):
        assert material[key] == original_material["current_" + key]
    assert material["prior_rejected_reviews"] == original_material["prior_reviews"]
    for key in ("first_assessments", "board_assessment", "board_snapshot"):
        assert material[key] == original_material[key]
    assert material["pending_material_board_threads"] == [] and material["unresolved_incompatible_commitments"] == []
    assert "A_current_correction" in claims["G05T"]["evidence"] and claims["G05T"]["responsible_unit"] == "TASK-016"
    assert all("B_current_correction" in claims[claim]["evidence"] for claim in ("D01", "D17", "D29"))

    lean = specification["ordered_lean_homes"]
    typst = specification["ordered_typst_ports"]
    prior_components = set()
    for row in lean:
        assert set(row["component_dependencies"]) <= prior_components
        assert row["owned_claims"] and set(row["owned_claims"]) <= set(packet["home_owner_claims"])
        assert row["selection"].strip() and row["exit_evidence"].strip()
        for reference in row["current_donor_refs"]:
            raw(reference)
        prior_components.add(row["component"])
    assert len(lean) == 11 and len(typst) == 4
    assert {row["destination"] for row in lean + typst} == set(packet["proposed_exclusive_writes"])
    preimages = specification["proposed_homes_exact"]
    assert {row["path"] for row in preimages} == set(packet["proposed_exclusive_writes"])
    assert {row["path"] for row in preimages if row["sha256"]} == {row["destination"] for row in lean[:2]}
    for row in preimages:
        path = ROOT / row["path"]
        if row["sha256"] is None:
            assert not path.exists() and not path.is_symlink()
        else:
            raw(row)
    for row in typst:
        raw(row["staged"])
        assert row["exact_preimage_sha256_or_absent"] is None
    targets = specification["prepared_independent_target_evidence"]
    assert targets["frozen_target_adoption"] == original_material["prepared_targets"]
    decisions = obj(targets["frozen_target_adoption"])["decisions"]
    assert len(targets["approvals_in_exact_order"]) == len(decisions) == 3
    for projected, original in zip(targets["approvals_in_exact_order"], decisions):
        expected = {key: value for key, value in original.items() if key not in ("trusted_closure", "trusted_closure_refs")}
        expected["preserved_trusted_closure_entries"] = original["trusted_closure_refs"]
        assert projected == expected
    for claim in ("G06", "G07"):
        assert specification["protected_actual_projector"] == claims[claim]["evidence"]["retained_checked_sources_and_result"]
    for reference in specification["protected_actual_projector"]:
        raw(reference)
    assert ref(TASK) == task_ref
    outcome = keep("foundations-senior-source-mapping-r1674.json", encoded({
        "status": "independent_machine_read_passed", "revision": 1674, "task": task_ref,
        "driver": ref(Path(__file__).resolve()), "selected_artifacts": selected,
        "frozen_paper_packet": selection["packet"], "claim_shards": selection["claim_shards"],
        "exact_claim_rows": 63, "exact_home_owner_claims": 41, "exact_individually_open_duties": 21,
        "exact_later_or_retained_owners": 22, "exact_occurrences_by_document": dict(occurrences),
        "exact_source_qualifications": len(qualifications), "distinct_qualification_span_rows": unique_qualification_spans,
        "claim_linked_qualification_span_checks": linked_qualification_spans,
        "actual_owner_provenance": material["candidates"] + material["reviews"],
        "actual_scope": "Exact frozen statements, premises, A/B source pointers, selected correction lineage, label spans, duties and destination preimages or absence checked. The manager read the 21 individual arguments and duties. The selected dependency order was checked against the proposal. Actual integrated imports remain due.",
        "caller_corrections": [
            "The initial read counted distinct qualification spans against the claim-linked count. This run verifies both counts.",
            "The initial caller expected full approval rows. The selected proposal projects each exact approval and count while preserving the complete independent closure at its unchanged source.",
        ],
        "limits": "This observes proposal source mapping. Formal and scientific acceptance, actual final native terminal, and current material and board inspection remain separate."
    }))
    print(json.dumps(outcome))


if __name__ == "__main__":
    main()
