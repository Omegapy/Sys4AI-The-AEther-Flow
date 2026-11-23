"""Reopen one original standalone visual review without changing its attribution."""

import hashlib
import json
from pathlib import Path
import sys

import edition_records as edition
import edition_review as review
from source_records import ROOT, admitted_scope, retained_scope


def preserved_pages(package, candidate, reads):
    """Reopen exact stored qualification output without repeating its original run."""
    for member in review._parts(package["candidate"], candidate, reads):
        part_ref = member["candidate"]
        part = edition.read_record(part_ref, "part_candidate", reads)
        assert part["manifest"] == package["manifest"] and part["state"] == "pending_review"
        assert part["part_id"] == member["part_id"]
        first = 1
        for interval in edition.iter_rows(part["page_index"], edition._record_binding(part_ref), reads=reads,
                                          row_kind="coverage_interval", subject=part["declaration"], required=True):
            assert interval["first"] == first
            receipt = edition._read_ref(interval["receipt"], reads)
            assert (receipt["part_id"], receipt["pdf"]) == (part["part_id"], part["pdf"])
            review.reference(receipt["run"], reads)
            result = edition._read_ref(receipt["result"], reads)
            assert (result["pdf"], result["page_count"], result["first_page"], result["returned"]) == (
                part["pdf"], part["page_count"], first, interval["count"])
            assert len(result["pages"]) == interval["count"]
            for item in result["pages"]:
                assert item["page"] == first
                yield part["part_id"], first, part["pdf"], item
                first += 1
        assert first == part["page_count"] + 1


def reopen_layout(item, written_scope, reads):
    package_ref = item["package"]
    package = edition.read_record(package_ref, "review_package", reads)
    candidate = edition.read_record(package["candidate"], "edition_candidate", reads)
    assert candidate["work_id"] == item["work_id"]
    layout_ref = item["layout"]
    layout = edition.inspect_review(layout_ref, "layout", package_ref, package["candidate"], reads)
    assert layout["disposition"] == item["disposition"] and layout["context_isolation"] == item["dispatch"]
    pages = list(edition.iter_rows(layout["coverage"], edition._record_binding(layout_ref), reads=reads,
                                   row_kind="layout", subject=package_ref, required=True))
    assert len(pages) == item["pages"] and [page for page in pages if page["disposition"] != "passed"] == item["defects"]
    for exact, row in edition._joined_rows(preserved_pages(package, candidate, reads),
                                           pages, "retained_layout_page_coverage"):
        part, page, pdf, inspection = exact
        assert (part, page, pdf, inspection["render"]["source"]) == (
            row["part_id"], row["page"], row["pdf"], row["preview"])
        assert Path(row["findings"]["path"]).is_relative_to(written_scope)
        review._authored_note(row["findings"], reads)
    return layout


def main(binding, selected_ref):
    ledger = review._Ledger(binding)
    scope = admitted_scope(binding)
    assert selected_ref in ledger.actor["context"]
    reads = ledger.reads
    selected = edition._read_ref(selected_ref, reads)
    original_ref = selected["original_report"]
    original = edition._read_ref(original_ref, reads)
    historical_actor = selected["legacy_actor"]
    assert original["observer"] == historical_actor and historical_actor["generation"] < binding["generation"]
    assert selected["legacy_receipt"]["result"]["task_name"] == historical_actor["actor"]
    state = ledger.task["orchestration"]
    old_actor = state["assignments"][historical_actor["assignment"]]
    assert old_actor["native_receipt"] == selected["legacy_receipt"] and old_actor["state"] == "revoked"
    assert old_actor["observations"] == selected["legacy_terminal_observations"]
    registered = edition._read_ref(selected["original_registered_report"], reads)
    old_result = state["results"][selected["original_result"]]
    assert (registered["task"], registered["assignment"], registered["generation"]) == (
        ledger.task["task_id"], historical_actor["assignment"], historical_actor["generation"])
    assert registered["changes"] == old_result["changes"]
    assert registered["changes"] == [original["layout_index"], *[row["layout"] for row in original["rows"]]]
    historical_board = edition._read_ref(original["board"], reads)["payload"]
    assert historical_board["generation"] == historical_actor["generation"]
    material = []
    for item in historical_board["selected"]:
        notice = edition._read_ref(item["source"], reads)["payload"]
        assert notice["message_id"] == item["message_id"] and notice["targets"] == item["targets"]
        if notice["material"]:
            material.append(notice["message_id"])
    assert material == original["material_threads"] and historical_board["omitted_visible"] == 0
    trace_ref, = [ref for ref in ledger.actor["context"] if Path(ref["path"]).name == "g3-standalone-prior-finding-trace.json"]
    trace = edition._read_ref(trace_ref, reads)
    row, = [value for value in trace["records"] if value["original"] == original_ref]
    assert trace["later_qualified_recheck"] == selected["later_rechecks"]
    later = edition._read_ref(selected["later_rechecks"], reads)
    preserved = edition._read_ref(selected["current_archive_verification"], reads)
    assert preserved["observer"]["generation"] == historical_actor["generation"]
    assert all(item["disposition"] == "passed" and not item["defects"] for item in preserved["rows"])

    written_scope = selected["legacy_write_scope"]
    verified_rows, original_findings = [], []
    admissions = set()
    for item in original["rows"]:
        layout = reopen_layout(item, written_scope, reads)
        assert layout["reviewer"] == historical_actor and layout["role_reads"] == selected["legacy_role_reads"]
        admission = layout["admission"]
        identity = (admission["path"], admission["sha256"])
        if identity not in admissions:
            assert retained_scope(historical_actor, admission) == ROOT / written_scope
            admissions.add(identity)
        original_findings.extend((item["work_id"], page["findings"], page["page"]) for page in item["defects"])
        verified_rows.append({"work_id": item["work_id"], "package": item["package"], "layout": item["layout"],
                              "pages": item["pages"], "original_disposition": layout["disposition"],
                              "original_admission": admission})
    assert sum(item["pages"] for item in verified_rows) == row["original_pages"]
    assert [(item["work_id"], item["finding"], item["original_page"]) for item in row["findings"]] == original_findings
    all_rechecks = [(group["work_id"], item) for group in later["rows"] for item in group["findings"]]
    for item in row["findings"]:
        assert any(work == item["work_id"] and evidence["prior"] == item["finding"]
                   and evidence["source"] == item["later_note"] and evidence["disposition"] == item["disposition"]
                   and item["later_actual_preview"] in [evidence["preview"], *evidence.get("additional_previews", [])]
                   for work, evidence in all_rechecks)
        review.reference(item["later_actual_preview"], reads)
        review._authored_note(item["later_note"], reads)
    ledger.unchanged()
    receipt = review.builds._keep(scope / "historical-layout-readback.json", {
        "task": ledger.task["task_id"], "revision": ledger.task["revision"],
        "task_sha256": hashlib.sha256(ledger.raw).hexdigest(), "binding": binding,
        "original": original_ref, "original_actor": historical_actor, "original_board": original["board"],
        "original_material_threads": material, "reviewed": verified_rows,
        "later_recorded_observer": preserved["observer"], "later_rechecks": selected["later_rechecks"],
        "later_actual_dispositions": row["findings"], "evidence": selected_ref,
    })
    print(json.dumps({"record": receipt, "works": len(verified_rows), "pages": row["original_pages"],
                      "original_findings": len(original_findings)}), flush=True)


if __name__ == "__main__":
    raw_binding, raw_ref = sys.argv[1:]
    main(json.loads(raw_binding), json.loads(raw_ref))
