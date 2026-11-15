"""Reopen exact operative records through the installed readers."""

from concurrent.futures import ProcessPoolExecutor, as_completed
import hashlib
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from time import monotonic
from unittest.mock import patch


ROOT = Path.cwd()
sys.path.insert(0, str(ROOT / "tools/physics"))
import formal_check as formal
import native_delivery as delivery
import native_pdf as pdf
import records_v2 as records
import run_confined as native
import source_records as sources
import validate_delivery as public_delivery


MANAGER = Path(__file__).resolve().parent
EARLIER = Path("Verification/aether-physics-cleanup/TASK-20261114-8242A6AF")
PREIMAGE = MANAGER.parent / "bootstrap"
AUDIT = EARLIER / "manager/successor-readback.json"
PRIOR_SHA = "d4a76d92442393b05d6d84639c9be0a6925a9f748f69e932afcc1d3a25085716"
PROTECTED_RECORDS = (
    {"path": "Tasks/Task-full-lean-4-and-typst-migration-2026-10-10--66C3AADA/task.json",
     "sha256": "7a30450303f6698d39cfcf86c48c7415f850d500e76ac16e46cef5cc1fabebd3"},
    {"path": "Tasks/Task-qualify-60-second-native-physics-runner-cleanup-2026-11-14--8242A6AF/task.json",
     "sha256": "5934cbfea62b15c08d74f351d79c29a9ac49fabf62c28d6fd8dd95011f3a6fa6"},
    {"path": "tools/physics/records_v2.py",
     "sha256": "9213be07fedadc5df3eac42e0400689200ee6cf2f7696d07bfd393e542ddaf59"},
)


def exact(path):
    path = ROOT / path
    return {"path": str(path.relative_to(ROOT)), "sha256": hashlib.sha256(path.read_bytes()).hexdigest()}


prior = sources.load_json(sources.reference({"path": str(AUDIT), "sha256": PRIOR_SHA}))
baseline = sources.load_json(PREIMAGE / "live-reproduction.json")


def failure(function, code=None):
    try:
        function()
    except (sources.RecordError, ValueError, OSError) as error:
        observed = str(error)
        assert code is None or code in observed, observed
        return observed
    raise AssertionError("Invalid input was accepted")


def check_formal_case(case):
    receipt = case["receipt"]
    resolved = sources.load_json(sources.reference(receipt))
    exports = [statement["export"] for statement in case["exports"]]
    if "actual_return" in resolved:
        assert [resolved["actual_return"]["statement"]] == case["exports"]
        observed = formal.validate_statement(case["exports"][0])
        assert observed == resolved["actual_return"], (receipt, observed)
        return "statement", {"receipt": receipt, "observed": observed}, exports
    assert resolved["target"] == case["target"] and resolved["exports"] == exports
    observed = formal.validate_record(receipt)
    assert observed["status"] == "current" and observed["record"] == receipt
    return "proof", {"observed": observed, "exports": exports}, exports


def selected_formal():
    inventory_ref = prior["formal_provenance"]["inventory"]
    inventory = sources.load_json(sources.reference(inventory_ref))
    archived_runner = {"path": str(Path(inventory_ref["path"]).parent / "run_confined.py.original-bytes"),
                       "sha256": inventory["operative_runner"]["sha256"]}
    archived_adapter = {"path": str(Path(inventory_ref["path"]).parent / "formal_check.py.original-bytes"),
                        "sha256": inventory["operative_adapter"]["sha256"]}
    for item in (archived_runner, archived_adapter):
        sources.reference(item)
    outcomes = {}
    with ProcessPoolExecutor(max_workers=4) as pool:
        pending = {pool.submit(check_formal_case, case): i for i, case in enumerate(inventory["calls"])}
        for finished in as_completed(pending):
            index = pending[finished]
            outcomes[index] = finished.result()
            print(f"Verified formal receipt {index + 1} of {len(inventory['calls'])}", file=sys.stderr, flush=True)
    theorem = []
    declarations = []
    export_ids = set()
    for kind, observed, exports in (outcomes[i] for i in sorted(outcomes)):
        export_ids.update((item["path"], item["sha256"]) for item in exports)
        if kind == "proof":
            theorem.append(observed)
        else:
            declarations.append(observed)
    assert len(theorem) == 4 and len(declarations) == 6 and len(export_ids) == 29
    with TemporaryDirectory(dir=MANAGER, prefix="unselected-") as folder:
        duplicate = Path(folder) / "formal-check.json"
        duplicate.write_bytes(sources.reference(inventory["calls"][0]["receipt"]).read_bytes())
        changed_path = exact(duplicate)
        assert changed_path["sha256"] == inventory["calls"][0]["receipt"]["sha256"]
        unselected = failure(lambda: formal.validate_record(changed_path))
    actual_sha = sources.sha
    damaged = ROOT / archived_runner["path"]
    with patch.object(sources, "sha", side_effect=lambda path: "0" * 64 if path == damaged else actual_sha(path)):
        changed = failure(lambda: formal.validate_record(inventory["calls"][0]["receipt"]))
    return {"inventory": inventory_ref, "operative_runner": inventory["operative_runner"],
            "original_runner_bytes": archived_runner, "original_adapter_bytes": archived_adapter,
            "theorem_receipts": theorem, "statement_receipts": declarations, "exports": len(export_ids),
            "rejected_unselected_record": unselected, "rejected_changed_runner_archive": changed}


def selected_delivery():
    archived = prior["archived_family"]
    record_ref = archived["accepted_record"]
    manifest_ref = archived["manifest"]
    record_path = sources.reference(record_ref)
    manifest_path = sources.reference(manifest_ref)
    record = sources.load_json(record_path)
    manifest = sources.load_json(manifest_path)
    candidate = sources.load_json(sources.reference(archived["candidate"]))
    review = sources.load_json(sources.reference(archived["page_review"]))
    family = sources.load_json(sources.reference(archived["family"]))

    def read(record_path=None, owner=None):
        return public_delivery.freshness(manifest_path, owner or record["owner"],
                                          checkpoint="final_delivery", record_path=record_path)

    selected = read(record_path)
    pointed = read()
    for observed in (selected, pointed):
        assert observed["status"] == "historical" and observed["record"] == record_ref, observed
        assert observed["current_qualification"] is False and observed["write_lease"] is False
    assert record["candidate"] == archived["candidate"] and record["layout_review"] == archived["page_review"]
    assert delivery.validate_review(candidate, review, record["candidate"])
    outputs = {}
    previews = set()
    for document in record["documents"]:
        item, = document["outputs"]
        outputs[document["id"]] = item
        for ref in (item, *document["page_previews"]):
            sources.reference(ref)
        previews.update((ref["path"], ref["sha256"]) for ref in document["page_previews"])
    assert len(outputs) == len(manifest["documents"]) == 9 and len(previews) == 118
    for member in family["documents"]:
        assert outputs[member["document_id"]] == member["current_delivery"]["pdf"]
        assert exact(member["pdf_path"])["sha256"] == member["current_delivery"]["pdf"]["sha256"]
    pointer = sources.load_json(ROOT / manifest["delivery_root"] / "current.json")
    journal = sources.load_json(sources.reference(pointer["publication"]))
    assert pointer["record"] == record_ref and pointer["manifest"] == manifest_ref
    assert journal["state"] == "published" and journal["record"] == record_ref
    assert {step["path"]: step["candidate_sha256"] for step in journal["steps"]} == {
        member["pdf_path"]: outputs[member["document_id"]]["sha256"] for member in family["documents"]
    }
    assert journal["family"] == archived["family"]

    # Deny production via its ordinary active gates even for the exact selection.
    chosen = family["documents"][0]["current_delivery"]
    active = failure(lambda: records.current_delivery(chosen, []), "document_delivery_not_current")
    no_lease = failure(lambda: sources.admitted_scope(record["owner"]), "scope_lease")
    live_record = failure(lambda: delivery._record(record_path), "delivery_implementation_changed")
    no_runtime = failure(lambda: delivery.runtime(record["runtime"]), "native_owner_changed")
    old_runtime = sources.load_json(sources.reference(record["runtime"]))
    old_runner = sources.load_json(sources.reference(old_runtime["native_profile"]))["runner"]
    old_pdf_profile = sources.load_json(sources.reference(old_runtime["pdf_profile"]))
    assert old_runner == old_pdf_profile["runner"]
    for related in (old_runner, old_pdf_profile["adapter"]):
        assert related in record["implementation"]
        before = prior["exact_patch"]["archives"][Path(related["path"]).name]
        assert before["sha256"] == related["sha256"]
        sources.reference(before)
    old_pdf_rejected = failure(lambda: pdf.profile(old_runtime["pdf_profile"]), "pdf_profile_source_changed")
    bad_owner = read(record_path, dict(record["owner"], actor="/root/unrelated"))
    with TemporaryDirectory(dir=MANAGER, prefix="unselected-") as folder:
        unmapped = Path(folder) / record_path.name
        unmapped.write_bytes(record_path.read_bytes())
        assert exact(unmapped)["sha256"] == record_ref["sha256"]
        bad_selection = read(unmapped)
    actual_sha = sources.sha
    wrong = ROOT / record["documents"][0]["page_previews"][0]["path"]
    with patch.object(sources, "sha", side_effect=lambda path: "0" * 64 if path == wrong else actual_sha(path)):
        bad_preview = read(record_path)
    adapter_path = ROOT / prior["exact_patch"]["archives"]["native_pdf.py"]["path"]
    actual_path = sources.local_path

    def missing(path, *, regular=False):
        if Path(path) == adapter_path:
            raise FileNotFoundError("missing original PDF adapter preimage")
        return actual_path(path, regular=regular)

    with patch.object(sources, "local_path", side_effect=missing):
        bad_archive = read(record_path)
    for observed in (bad_owner, bad_selection, bad_preview, bad_archive):
        assert observed["status"] == "stale_or_blocked", observed

    companion_ref = prior["retained_companion"]["record"]
    companion_summary = sources.load_json(sources.reference(companion_ref))
    companion = public_delivery.freshness(sources.reference(companion_summary["manifest"]),
                                          companion_summary["owner"],
                                          record_path=sources.reference(companion_ref))
    assert companion["status"] == "historical" and companion["documents"] == 3
    return {"archive": archived, "public_read": selected, "pointed_read": pointed,
            "publication": pointer["publication"], "pdfs": outputs, "previews": len(previews),
            "original_runner": old_runner, "original_pdf_adapter": old_pdf_profile["adapter"],
            "current_delivery_refused": active, "write_lease_refused": no_lease, "current_record_refused": live_record,
            "runtime_refused": no_runtime, "pdf_qualification_profile_refused": old_pdf_rejected,
            "wrong_owner_refused": bad_owner, "unselected_copy_refused": bad_selection,
            "altered_archive_preview_refused": bad_preview, "missing_adapter_preimage_refused": bad_archive,
            "existing_companion": companion}


def cleanup_runtime():
    for item in [*baseline["protected_runner_pins"], *PROTECTED_RECORDS]:
        sources.reference(item)
    assert native.NATIVE_CLEANUP_SECONDS == 60
    reference = baseline["runtime"]
    protected = prior["successor"]
    selected = delivery.runtime(reference, binding=protected["binding"])
    qualifications = {}
    for name, size in (("native", 8), ("pdf", 4)):
        for key in ("profile", "qualification"):
            assert selected[f"{name}_{key}"] == protected[name][key]
            sources.reference(selected[f"{name}_{key}"])
        leaf = sources.load_json(sources.reference(selected[f"{name}_qualification"]))
        assert leaf["status"] == "passed" and len(leaf["checks"]) == size
        assert all(case["record"] == leaf["checks"][case_name]
                   for case_name, case in protected[name]["cases"].items())
        qualifications[name] = leaf["checks"]
    old_check = prior["fresh_lean_import"]
    current_import = formal._import_qualification(old_check["qualification"],
                                                   {"profile": selected["native_profile"],
                                                    "qualification": selected["native_qualification"],
                                                    "toolchain": native.NATIVE_SELECTION})
    assert {key: current_import[key] for key in old_check["checks"]} == old_check["checks"]
    return {"profile": reference, "qualification": selected, "cases": qualifications,
            "lean_import": old_check, "cleanup_seconds": native.NATIVE_CLEANUP_SECONDS,
            "unchanged_sources": baseline["protected_runner_pins"],
            "unchanged_records": PROTECTED_RECORDS}


SECTIONS = {"current-runtime": cleanup_runtime, "formal": selected_formal, "delivery": selected_delivery}


if __name__ == "__main__":
    section, = sys.argv[1:]
    started = monotonic()
    value = SECTIONS[section]()
    print(json.dumps({"section": section, "seconds": round(monotonic() - started, 3), "result": value}, indent=2))
