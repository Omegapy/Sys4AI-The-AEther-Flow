"""Finite source/record comparisons; no public scientific or native validator."""
from pathlib import Path
import json
import hashlib
from datetime import datetime, timezone

BASE = Path(__file__).resolve().parent
ROOT = Path.cwd()
WORK = Path("Tasks/Task-full-lean-4-and-typst-migration-2026-10-10--66C3AADA/artifacts/orchestration/work")
checked = {}
mismatches = []


def ref(p):
    p = Path(p)
    if p.is_absolute():
        p = p.relative_to(ROOT)
    b = p.read_bytes()
    return {"path": str(p), "sha256": hashlib.sha256(b).hexdigest(), "bytes": len(b)}


def verify(r):
    a = ref(r["path"])
    checked[(a["path"], a["sha256"])] = a
    if a["sha256"] != r["sha256"] or ("bytes" in r and a["bytes"] != r["bytes"]):
        mismatches.append({"expected": r, "actual": a})


def refs(x):
    if isinstance(x, dict):
        if "path" in x and "sha256" in x:
            verify(x)
        for v in x.values():
            refs(v)
    elif isinstance(x, list):
        for v in x:
            refs(v)


def load(p):
    p = Path(p)
    verify(ref(p))
    return json.loads(p.read_text())


def diff(a, b, p=""):
    if type(a) is not type(b):
        return [{"pointer": p, "before": a, "after": b}]
    if isinstance(a, dict):
        return ([{"pointer": p + "/" + k, "before": a.get(k), "after": b.get(k)} for k in sorted(a.keys() ^ b.keys())] +
                [x for k in sorted(a.keys() & b.keys()) for x in diff(a[k], b[k], p + "/" + k)])
    if isinstance(a, list):
        if len(a) != len(b):
            return [{"pointer": p, "before": a, "after": b}]
        return [x for i, (aa, bb) in enumerate(zip(a, b)) for x in diff(aa, bb, p + "/" + str(i))]
    return [] if a == b else [{"pointer": p, "before": a, "after": b}]


old_path = WORK / "G5-CORPUS-SEN/r1v2/data/inventory-index.json"
old = load(old_path)
assert ref(old_path)["sha256"] == "319dc6fce6fc804f293cbfdfd5e04beddd3c9b40e9d3fc64a9e6c9abf7e5ada5"
report = {}
for short in ("A", "B"):
    own = WORK / ("G5-CORPUS-" + short) / "round2"
    candidate = load(own / "candidate.json")
    refs(candidate)
    idx = load(own / "data/inventory-index.json")
    refs(idx)
    lineage = load(own / "evidence-lineage.json")
    refs(lineage)
    claims = {}
    old_claims = {}
    changes = []
    for group in ("claims", "source_requirements", "crosswalk", "coverage", "packets"):
        assert len(idx[group]) == len(old[group])
        for prior, selected in zip(old[group], idx[group]):
            if group == "packets":
                assert prior["unit"] == selected["unit"]
                prior, selected = prior["packet"], selected["packet"]
            verify(prior)
            verify(selected)
            a, b = load(prior["path"]), load(selected["path"])
            refs(b)
            d = diff(a, b)
            if d:
                changes.append({"group": group, "predecessor": prior, "selected": selected, "deltas": d})
            if group == "claims":
                for x in a["claims"]:
                    old_claims[x["claim_id"]] = x
                for x in b["claims"]:
                    claims[x["claim_id"]] = x
    assert len(claims) == len(old_claims) == 138
    assert claims.keys() == old_claims.keys()
    changed_claims = {}
    for key, row in claims.items():
        delta = diff(old_claims[key], row)
        if delta:
            changed_claims[key] = delta
    assert set(changed_claims) == {"G06", "G07", "G48"}
    allowed = {"evidence", "current_result", "inventory_version", "producer_assignment", "evidence_successor_of", "refresh_scope"}
    assert all(d["pointer"].split("/")[1] in allowed for rows in changed_claims.values() for d in rows)
    assert idx["sources"] == old["sources"]
    assert idx["shared_homes"] == old["shared_homes"]
    assert idx["alternative_home_crosswalk"] == old["alternative_home_crosswalk"]
    assert idx["A_line_coverage_sources"] == old["A_line_coverage_sources"]
    assert idx["A_presentation_map"] == old["A_presentation_map"]
    for r in idx["sources"]:
        verify(r)
    for r in idx["A_line_coverage_sources"]:
        verify(r)
    mirror_count = 0
    mirror_errors = []
    for entry in idx["packets"]:
        packet_ref = entry["packet"]
        packet = load(packet_ref["path"])
        for pos, row in enumerate(packet["dependency_reuse"]):
            mirror_count += 1
            claim = claims[row["claim_id"]]
            for row_key, claim_key in (("disposition", "disposition"), ("home", "proposed_home"), ("responsible_unit", "responsible_later_unit")):
                if row[row_key] != claim[claim_key]:
                    mirror_errors.append({"packet": packet_ref, "position": pos, "field": row_key})
    assert mirror_count == 452 and not mirror_errors
    semantic_name = "semantic-assessment.json"
    validation_name = "inventory-validation.json" if short == "A" else "inventory-validation-v2.json"
    for filename in (semantic_name, validation_name, "layout-review.json"):
        refs(load(own / filename))
    # Inspect the exact selected native candidate and its document/inspection
    # records, without recursively reopening arbitrary historical evidence JSON.
    attempt = "6abc140e85fd43dca295555c1d934855" if short == "A" else "9f38f2b28dec47288230b6f80e0badc1"
    attempt_root = own / "delivery/attempts" / attempt
    native = load(attempt_root / "record.json")
    refs(native)
    for p in sorted((attempt_root / "documents").glob("*/document.json")):
        detail = load(p)
        refs(detail)
    page_refs = [ref(p) for p in sorted((attempt_root / "documents").glob("*/pages/*.png"))]
    pdf_refs = [ref(p) for p in sorted((attempt_root / "documents").glob("*/document.pdf"))]
    assert len(page_refs) == (6 if short == "A" else 5)
    report[short] = {
        "candidate": ref(own / "candidate.json"), "index": ref(own / "data/inventory-index.json"),
        "exact_predecessor": ref(old_path),
        "changed_claims": changed_claims, "data_leaf_changes": changes,
        "claim_count": len(claims), "unchanged_claims": 135,
        "source_lists_shared_homes_coverage_sources_exact": True,
        "mirrors_checked": mirror_count, "mirror_errors": mirror_errors,
        "index_deltas": diff(old, idx),
        "pages": page_refs, "pdfs": pdf_refs,
        "visual_observation": "Manager directly viewed every selected existing PNG after both reviewer launches and before releasing comparative feedback. Text, equations, scope and page numbering were readable without material clipping or missing glyph. Title-page revision/copyright/name/AngryOwl credit was directly legible. No re-render or source edit.",
        "semantic_observation": "Full current narrative source read; ordered bilinear identities remain bounded, G04M/G05T/D02 and later mathematical duties remain explicit. This affected comparison supplements prior accepted coverage and the actual mapped review; it is not a new proof or corpus publication."
    }
out = {
    "kind": "manager_current_corpus_affected_comparison", "created_at": datetime.now(timezone.utc).isoformat(),
    "task_revision_at_inspection": 1005, "predecessor": ref(old_path),
    "candidates": report, "checked_references": list(checked.values()), "reference_count": len(checked),
    "reference_bytes": sum(x["bytes"] for x in checked.values()), "mismatches": mismatches,
    "prior_read_only_probe_failures": [
        {"chunk": "73038d", "exit_code": 1, "cause": "Inspection probe attempted JSON parsing of a TeX source; no artifact changed."},
        {"chunk": "df57e7", "exit_code": 1, "cause": "Inspection probe treated the result support list as a dictionary; no artifact changed."},
        {"chunk": "27daa0", "exit_code": 1, "cause": "Inspection probe treated the packet wrapper as a direct reference. Actual wrapper and dependency-row schemas were then inspected in b3dba7 and ba1220 before this driver was run."}
    ],
    "limits": "No public scientific or native validator invoked; no candidate, canonical, source or runtime mutation. Exact historical reference mismatches, if any, require individual preimage/successor disposition before an inspection pass."
}
p = BASE / "corpus-round2-affected-comparison-raw.json"
with p.open("x") as f:
    f.write(json.dumps(out, indent=2) + "\n")
print(json.dumps({"report": ref(p), "refs": len(checked), "bytes": out["reference_bytes"], "mismatches": mismatches,
                  "changes": {s: {"leaves": len(x["data_leaf_changes"]), "claims": list(x["changed_claims"]), "mirrors": x["mirrors_checked"]} for s, x in report.items()}}), flush=True)
