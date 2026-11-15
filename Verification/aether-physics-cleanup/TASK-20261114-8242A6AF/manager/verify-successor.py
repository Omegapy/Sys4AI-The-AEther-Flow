"""Independently read the selected cleanup edition and retained provenance."""

from pathlib import Path
import ast
import json
import re
import subprocess
import sys
from time import monotonic

ROOT = Path.cwd()
sys.path.insert(0, str(ROOT / "tools/physics"))
import formal_check as formal
import native_delivery as delivery
import native_pdf as pdf
import records_v2 as records
import run_confined as native
from source_records import load_json, reference, retained_scope

MANAGER = Path(__file__).resolve().parent
BOOTSTRAP = MANAGER.parent / "bootstrap"
DOC = ROOT / "docs/sys4ai-runtime.md"
TASK = next((ROOT / "Tasks").glob("*--8242A6AF/task.json"))
BINDING = {"task_path": str(TASK.relative_to(ROOT)), "assignment": "physics-cleanup-manager",
           "actor": "/root/physics_cleanup_manager", "execution": "EXEC-20261114-PHYSICS-CLEANUP",
           "generation": 1}
PREDECESSOR = "control_records/physics/native-delivery-profiles/delivery-final-native-only-g6-v1.json"
PREVIOUS_NATIVE = "e1ae6c35d08df2f579f0d5bbab552ee63aaa3d589f58d907af533fd77adb7ef0"
NEXT_NATIVE = "ef1758043a03c890531f05dd068e5f402347342ee38ae1d41b91656ad52a9dae"
PREVIOUS_PDF = "1c32d4528260206957b7df3ff8f87dc9bbe7ca4535d641ef713a28813c139905"


def observe(reader):
    started = monotonic()
    try:
        return {"result": reader(), "elapsed_seconds": monotonic() - started}
    except (OSError, ValueError, TypeError, KeyError) as error:
        return {"error": str(error), "exception": type(error).__name__,
                "elapsed_seconds": monotonic() - started}


def patch_evidence():
    patch = BOOTSTRAP / "physics-cleanup-watchdog.patch"
    assert delivery.ref(patch)["sha256"] == "fd849c563f7fb6f3b245a321b5c8a727e702e699a6dafb97d35a65be76dba3c1"
    subprocess.run(["git", "apply", "--reverse", "--check", str(patch)],
                   check=True, capture_output=True, timeout=10)
    old = {"run_confined.py": PREVIOUS_NATIVE, "native_pdf.py": PREVIOUS_PDF}
    preimages = {name: delivery.ref(BOOTSTRAP / f"{name}.preimage") for name in old}
    assert all(preimages[name]["sha256"] == expected for name, expected in old.items())
    current = {name: delivery.ref(ROOT / "tools/physics" / name) for name in old}
    assert current["run_confined.py"]["sha256"] == NEXT_NATIVE
    assert pdf.RUNNER == current["run_confined.py"]
    expected_pdf = reference(preimages["native_pdf.py"]).read_bytes().replace(
        PREVIOUS_NATIVE.encode(), NEXT_NATIVE.encode(), 1)
    assert reference(current["native_pdf.py"]).read_bytes() == expected_pdf
    for item in current.values():
        ast.parse(reference(item).read_bytes(), filename=item["path"])
    assert native.NATIVE_CLEANUP_SECONDS == 60
    return {"patch": delivery.ref(patch), "archives": preimages, "live": current,
            "cleanup_seconds": native.NATIVE_CLEANUP_SECONDS, "reverse_patch_check": True}


def successor():
    links = re.findall(r"\[native delivery profile\]\(\.\./([^\)]+)\)", DOC.read_text())
    assert len(links) == 1 and links[0] != PREDECESSOR
    selected = delivery.ref(links[0])
    value = delivery.runtime(selected, binding=BINDING)
    observed = {}
    selected_source = delivery.ref(native.__file__)
    for route, key in (("native", "native_qualification"), ("pdf", "pdf_qualification")):
        qualification = load_json(reference(value[key]))
        assert qualification["status"] == "passed"
        record_files = qualification["checks"]
        outcomes = {}
        for case, ref in record_files.items():
            row = load_json(reference(ref))
            assert row["terminal_reaped"] and row["descendants_terminal"] and not row["remaining_processes"]
            assert row["descendant_inventory_unknown"] is False and not row["errors"]
            outcomes[case] = {"status": row["status"], "terminal_reaped": row["terminal_reaped"],
                              "descendants_terminal": row["descendants_terminal"],
                              "observed_processes": len(row["observed_processes"]),
                              "elapsed_seconds": row["elapsed_seconds"], "record": ref}
        observed[route] = {"profile": value[route + "_profile"], "qualification": value[key],
                           "owner": qualification["owner"], "cases": outcomes}
    prior = load_json(reference(delivery.ref(PREDECESSOR)))
    prior_native = load_json(reference(prior["native_profile"]))
    current_native = load_json(reference(value["native_profile"]))
    prior_pdf = load_json(reference(prior["pdf_profile"]))
    current_pdf = load_json(reference(value["pdf_profile"]))
    assert current_native["runner"] == current_pdf["runner"] == selected_source
    assert current_native["limits"] == prior_native["limits"] and current_pdf["limits"] == prior_pdf["limits"]
    assert current_native["tools"] == prior_native["tools"] and current_pdf["python"] == prior_pdf["python"]
    return {"delivery_runtime": selected, "docs": delivery.ref(DOC), "binding": BINDING,
            "native_limits": current_native["limits"], "pdf_limits": current_pdf["limits"], **observed}


def formal_provenance():
    checks = load_json(reference(formal.RETAINED_INVENTORY))
    receipts = {records.identity(case["receipt"]): case["receipt"] for case in checks["calls"]}
    exports = {records.identity(item["export"]): item["export"]
               for case in checks["calls"] for item in case["exports"]}
    for ref in [*receipts.values(), *exports.values()]:
        reference(ref)
    return {"inventory": formal.RETAINED_INVENTORY, "exact_receipts": len(receipts),
            "exact_exports": len(exports),
            "live_transition": observe(formal._transition)}


def archived_family():
    family_path = ROOT / "Research/manuscript-family.json"
    family = load_json(family_path)
    chosen = family["documents"][0]["current_delivery"]
    accepted_at = reference(chosen["record"])
    accepted = delivery._shape(load_json(accepted_at), "record")
    manifest = records.shape(load_json(reference(chosen["manifest"])), "artifact_manifest", artifact=True)
    assert chosen["manifest"] == accepted["manifest"] and accepted["state"] == "accepted"
    assert manifest["owner"] == accepted["owner"] and accepted_at.is_relative_to(
        retained_scope(accepted["owner"], accepted["owner_admission"]))
    candidate = delivery._shape(load_json(reference(accepted["candidate"])), "record")
    assert candidate["state"] == "pending_review"
    assert all(candidate[k] == accepted[k] for k in
               ("documents", "owner", "owner_admission", "manifest", "runtime", "implementation"))
    delivery.validate_review(candidate, load_json(reference(accepted["layout_review"])), accepted["candidate"])
    artifacts = {row["id"]: row for row in accepted["documents"]}
    declarations = {row["id"]: row for row in manifest["documents"]}
    assert len(artifacts) == len(declarations) == len(family["documents"]) == 9
    for document in family["documents"]:
        chosen_doc = document["current_delivery"]
        assert chosen_doc["record"] == chosen["record"] and chosen_doc["manifest"] == chosen["manifest"]
        info = artifacts[document["document_id"]]
        declaration = declarations[document["document_id"]]
        assert {records.identity(r) for r in info["sources"]} == {
            records.identity(r["source"]) for r in declaration["dependencies"]}
        assert chosen_doc["pdf"] in info["outputs"]
        for item in [*info["sources"], *info["outputs"], *info["page_previews"], info["detail"]]:
            reference(item)
        assert delivery.ref(document["pdf_path"])["sha256"] == chosen_doc["pdf"]["sha256"]
    before_path = MANAGER / "predecessor-family-readback.json"
    return {"family": delivery.ref(family_path), "manifest": chosen["manifest"],
            "accepted_record": chosen["record"], "candidate": accepted["candidate"],
            "page_review": accepted["layout_review"], "recorded_runtime": accepted["runtime"],
            "canonical_pdfs_reopened": len(family["documents"]),
            "recorded_review_and_preview_pages_reopened": sum(d["page_count"] for d in accepted["documents"]),
            "predecessor_observation": delivery.ref(before_path) if before_path.stat().st_size else None,
            "live_freshness": delivery.freshness(reference(chosen["manifest"]), accepted["owner"],
                                                 checkpoint="final_delivery", record_path=accepted_at)}


def retained_companion():
    manifest = delivery._RETAINED_REVIEW_MANIFEST
    owner = load_json(reference(manifest))["owner"]
    return delivery.freshness(reference(manifest), owner, record_path=reference(delivery._RETAINED_REVIEW))


def fresh_import(import_path, current):
    file = delivery.ref(import_path)
    native_info = current["native"]
    value = formal._import_qualification(file, {"profile": native_info["profile"],
                                                 "qualification": native_info["qualification"],
                                                 "toolchain": native.NATIVE_SELECTION})
    return {"qualification": file, "checks": {name: value[name] for name in
            ("compilation", "control_run", "export_run", "replay_run")}, "rechecker": value["rechecker"]}


if __name__ == "__main__":
    evidence = {}
    evidence["exact_patch"] = patch_evidence()
    evidence["successor"] = successor()
    evidence["predecessor_runtime"] = observe(lambda: delivery.runtime(delivery.ref(PREDECESSOR)))
    evidence["formal_provenance"] = formal_provenance()
    evidence["archived_family"] = archived_family()
    evidence["retained_companion"] = retained_companion()
    if len(sys.argv) == 2:
        evidence["fresh_lean_import"] = fresh_import(sys.argv[1], evidence["successor"])
    print(json.dumps(evidence, indent=2))
