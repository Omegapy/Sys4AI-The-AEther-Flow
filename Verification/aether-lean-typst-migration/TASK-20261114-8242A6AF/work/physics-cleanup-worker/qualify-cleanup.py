"""Apply the selected patch and qualify the actual current runner inside its Task grant."""

import importlib.util
import json
import os
import signal
import stat
import subprocess
import sys
import traceback
from pathlib import Path

ROOT = Path.cwd()
sys.path.insert(0, str(ROOT / "tools/physics"))
import formal_check as formal
import native_delivery as delivery
import native_pdf as pdf
import run_confined as native
from source_records import admitted_scope, load_json, reference, task_record

BINDING = {
    "task_path": "Tasks/Task-qualify-60-second-native-physics-runner-cleanup-2026-11-14--8242A6AF/task.json",
    "assignment": "physics-cleanup-worker",
    "actor": "/root/physics_cleanup_manager/qualify_native_runner",
    "execution": "EXEC-20261114-PHYSICS-CLEANUP",
    "generation": 1,
}
BOOTSTRAP = ROOT / "Verification/aether-physics-cleanup/TASK-20261114-8242A6AF/bootstrap"
OLD_WORK = Path("Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/work")
OLD_QUALIFIER = {"path": str(OLD_WORK.parent / "MANAGER-G6/retired-tex-source-qualification/qualify_native_only_v2.py"),
                 "sha256": "8234dc532d71a42827f63f2f409625c98a11ce383a3b10d91917a19f92f4e5cf"}
FIXTURE_MANIFEST = {"path": str(Path(OLD_QUALIFIER["path"]).with_name("technical-candidate-manifest-v3.json")),
                    "sha256": "57a5aea8fcedecc735d066b23ff76d118686ca03f100a7eb62ff21e95eaf60d4"}
OLD_RECORD = OLD_WORK / "G6-FAMILY-DELIVERY-WORKER/notation-corrected-delivery/editions/9ccec5b0dfac406baae629b1d5855334/accepted.json"
NATIVE_PROFILES = Path("control_records/physics/native-profiles")
DELIVERY_PROFILES = Path("control_records/physics/native-delivery-profiles")
OLD_DELIVERY = {
    "path": str(DELIVERY_PROFILES / "delivery-final-native-only-g6-v1.json"),
    "sha256": "8f79acd1414218e55cf4ffe0a5bbd72c7c8293f2fb1e5d44e395af505ef91fda",
}
DOCS = Path("docs/sys4ai-runtime.md")
RUNNER = Path("tools/physics/run_confined.py")
PDF = Path("tools/physics/native_pdf.py")
COLLAB = [sys.executable, "-B", ".agents/skills/collaborate/scripts/collaborate.py", "--project-root", ".",
          "--task-path", BINDING["task_path"], "--assignment", BINDING["assignment"],
          "--actor", BINDING["actor"], "--execution", BINDING["execution"], "--generation", "1",
          "--policy-path", str(Path(BINDING["task_path"]).parent / "artifacts/orchestration/cleanup-policy-v1.json"),
          "--policy-sha256", "402cc96a5990648b14d403110067e636633105317602afe53d7d0ec27218237f"]


def load_module(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def assignment_inputs():
    a = task_record(BINDING)["orchestration"]["assignments"][BINDING["assignment"]]
    return {ref["path"]: reference(ref) for ref in a["context"]}, a["fit"]["writes"]


def checkpoint(work, name):
    read = subprocess.run([*COLLAB, "list", "--unread", "--items", "20"],
                          capture_output=True, check=True, timeout=25)
    assert not json.loads(read.stdout)["remaining"]
    return delivery.durable(work / f"collaboration-{name}.json", read.stdout)


def read_result(check):
    try:
        return {"status": "passed", "record": check()}
    except (OSError, ValueError, TypeError, KeyError) as exc:
        return {"status": "rejected", "code": str(exc)}


def predecessor_reads():
    prior = load_json(reference(OLD_DELIVERY))
    retained = [OLD_DELIVERY, *[prior[k] for k in (
        "native_profile", "native_qualification", "pdf_profile", "pdf_qualification")],
        formal.RETAINED_INVENTORY, delivery._RETAINED_REVIEW, delivery._RETAINED_REVIEW_MANIFEST]
    for item in retained:
        reference(item)
    old_record_ref = delivery.ref(ROOT / OLD_RECORD)
    old_record = load_json(reference(old_record_ref))
    assert old_record["runtime"] == OLD_DELIVERY and old_record["state"] == "accepted"
    retained.extend([old_record_ref, old_record["layout_review"], old_record["manifest"]])
    for item in retained[-2:]:
        reference(item)
    companion = load_json(reference(delivery._RETAINED_REVIEW))
    return {
        "retained_references": retained,
        "native_profile_read": read_result(lambda: native.native_profile(prior["native_profile"])["runner"]),
        "pdf_profile_read": read_result(lambda: pdf.profile(prior["pdf_profile"])["runner"]),
        "prior_v2_delivery_record_reader": read_result(lambda: delivery._record(ROOT / OLD_RECORD)[0]["state"]),
        "prior_formal_transition": read_result(lambda: formal._transition()[0]),
        "retained_companion_reader": delivery.freshness(
            reference(delivery._RETAINED_REVIEW_MANIFEST), companion["owner"],
            record_path=reference(delivery._RETAINED_REVIEW),
        ),
    }


def fixture_clock(work, *, updated):
    client = load_module(Path(__file__).with_name("verify-cleanup-clock.py"), "cleanup_clock")
    fixture = load_json(BOOTSTRAP / "physics-cleanup-deadline-fixture.json")
    delayed = client.run_case(native, work, 45)
    key = "candidate_reaps_after_45_seconds" if updated else "existing_runner_reaps_after_45_seconds"
    assert delayed == fixture[key], (delayed, fixture[key])
    results = {key: delayed}
    if updated:
        assert native.NATIVE_CLEANUP_SECONDS == 60
        never = client.run_case(native, work, None)
        key = "candidate_never_reaps"
        assert never == fixture[key], (never, fixture[key])
        results[key] = never
    return {"fixture_only": True, "clock": "simulated owned process and monotonic clock", "cases": results}


def prepare(work, prior_driver):
    inputs, writes = assignment_inputs()
    before = predecessor_reads()
    assert before["native_profile_read"]["status"] == "passed", before
    assert before["pdf_profile_read"]["status"] == "passed", before
    assert before["prior_formal_transition"]["status"] == "passed", before
    snapshot = delivery.save(work / "predecessor-before.json", before)
    prior_clock = delivery.save(work / "clock-before.json", fixture_clock(work, updated=False))
    source_stage = work / "postimage"
    source_stage.mkdir()
    rows = []
    for path in (RUNNER, PDF):
        assert str(path) in writes
        preimage = inputs[str((BOOTSTRAP / f"{path.name}.preimage").relative_to(ROOT))]
        old = delivery.ref(preimage)
        assert (ROOT / path).read_bytes() == preimage.read_bytes()
        mode = stat.S_IMODE((ROOT / path).stat().st_mode)
        staged = source_stage / path
        staged.parent.mkdir(parents=True, exist_ok=True)
        staged.write_bytes(preimage.read_bytes())
        rows.append({"path": str(path), "preimage": old, "mode": mode})
    patch_file = inputs[str((BOOTSTRAP / "physics-cleanup-watchdog.patch").relative_to(ROOT))]
    patch = subprocess.run(["/usr/bin/patch", "--batch", "--forward", "--fuzz=0", "-p1",
                            "-d", str(source_stage), "-i", str(patch_file)],
                           text=True, capture_output=True, timeout=15)
    print(patch.stdout.strip(), flush=True)
    if patch.returncode:
        raise RuntimeError(patch.stderr)
    for row in rows:
        row["postimage"] = delivery.ref(source_stage / row["path"])
    assert rows[0]["postimage"]["sha256"] == "ef1758043a03c890531f05dd068e5f402347342ee38ae1d41b91656ad52a9dae"
    old = (ROOT / DOCS).read_bytes()
    docs_preimage = delivery.durable(work / "sys4ai-runtime.md.preimage", old)
    return {"sources": rows, "docs": {"path": str(DOCS), "preimage": docs_preimage,
                                      "mode": stat.S_IMODE((ROOT / DOCS).stat().st_mode)},
            "predecessor_reads": snapshot, "predecessor_clock_fixture": prior_clock,
            "patch": delivery.ref(patch_file)}


def qualify(work, prior_driver):
    selected = load_json(reference(OLD_DELIVERY))
    old_native = load_json(reference(selected["native_profile"]))
    native_profile = native.create_native_profile(ROOT / NATIVE_PROFILES / "cleanup-60s-v1.json", BINDING,
                                                  limits=old_native["limits"])
    profile = native.native_profile(native_profile)
    assert all(profile[k] == old_native[k] for k in profile if k != "runner")
    print("Exact updated native profile created. Authenticating prepared runtime inventory.", flush=True)
    session = native.NativeSession(native_profile, binding=BINDING)
    inputs = load_json(reference(FIXTURE_MANIFEST))
    subdir = prior_driver.stage(work, "qualification-v1")
    fixtures = {name: prior_driver.marker(subdir / "fixtures", name, reference(source).read_bytes())
                for name, source in inputs["fixtures"].items()}
    native_qualification = prior_driver.boundary(
        subdir, BINDING, native_profile, session, fixtures, reference(inputs["ungranted_sentinel"]),
    )
    import_qualification = prior_driver.imports(subdir, BINDING, native_profile, session, fixtures, native_qualification)
    print(json.dumps({"case": "lean-trusted-import/export/leanchecker", "record": import_qualification}), flush=True)
    pdf_profile = pdf.prepare_profile(ROOT / DELIVERY_PROFILES / "pdf-cleanup-60s-v1.json", BINDING)
    pdf_qualification, rendered = prior_driver.qualify_pdf(subdir, BINDING, pdf_profile, inputs["pdf_fixture"])
    print(json.dumps({"case": "pdf-boundary/timeout/cancel/inspect", "record": pdf_qualification}), flush=True)

    # A fixture compiled by the new Typst runner and inspected by the new PDF runner.
    sample = prior_driver.marker(subdir, "typeset-check.typ",
                                 b"= Runtime qualification\nSingle synthetic page.\n")
    typeset = prior_driver.observed(
        session, subdir, "typeset", "typst",
        ["compile", "--root", str(ROOT), str(reference(sample)), str(subdir / "typeset" / "fixture.pdf")],
        inputs=[sample], expected="passed", timeout=15,
    )
    typst_pdf = delivery.ref(subdir / "typeset" / "fixture.pdf")
    inspect_stage = prior_driver.stage(subdir, "typeset-pdf-inspect")
    inspector = pdf.PDFSession(pdf_profile, binding=BINDING)
    row = inspector.run({"operation": "inspect", "pdf": str(reference(typst_pdf)),
                         "protected_read": "", "protected_write": ""},
                        inputs=[typst_pdf], staging=inspect_stage)
    inspected = pdf.inspect_result(inspect_stage, row)
    assert inspected["page_count"] == 1 and inspected["pdf_sha256"] == typst_pdf["sha256"]
    inspect = delivery.save(subdir / "typeset-pdf-inspect-run.json", row)
    combined = delivery.prepare_runtime(ROOT / DELIVERY_PROFILES / "delivery-cleanup-60s-v1.json",
                                        BINDING, native_profile, native_qualification,
                                        pdf_profile, pdf_qualification)
    result = {"native_profile": native_profile, "native_qualification": native_qualification,
              "import_qualification": import_qualification, "pdf_profile": pdf_profile,
              "pdf_qualification": pdf_qualification, "delivery_profile": combined,
              "formal_owner_qualification_checks": ["compile", "ordinary import control",
                                                     "trusted export", "leanchecker fresh replay"],
              "fixture_pdfs": [{"input": inputs["pdf_fixture"], "rendered": rendered},
                               {"input": sample, "typeset": typeset, "pdf": typst_pdf,
                                "inspect": inspect, "rendered": [delivery.ref(inspect_stage / item["file"])
                                                                  for item in inspected["pages"]]}]}
    delivery.save(work / "qualification-result.json", result)


def readback(work):
    result = load_json(work / "qualification-result.json")
    integrated = delivery.runtime(result["delivery_profile"])
    native_checks = native.validate_native_qualification(result["native_qualification"], result["native_profile"])["checks"]
    pdf_checks = pdf.qualification(result["pdf_qualification"], result["pdf_profile"])["checks"]
    assert integrated["native_qualification"] == result["native_qualification"]
    assert integrated["pdf_qualification"] == result["pdf_qualification"]
    history = predecessor_reads()
    before = load_json(work / "predecessor-before.json")
    assert history["retained_references"] == before["retained_references"]
    assert history["retained_companion_reader"]["status"] == "historical"
    assert history["native_profile_read"] == {"status": "rejected", "code": "native_owner_changed"}
    assert history["pdf_profile_read"] == {"status": "rejected", "code": "pdf_profile_source_changed"}
    clock = delivery.save(work / "clock-after.json", fixture_clock(work, updated=True))
    history_ref = delivery.save(work / "predecessor-after.json", history)
    delivery.save(work / "owner-readback.json", {"status": "passed", "integrated": integrated,
                                                "native_checks": native_checks, "pdf_checks": pdf_checks,
                                                "clock": clock, "history": history_ref,
                                                "runner": delivery.ref(ROOT / RUNNER), "pdf_adapter": delivery.ref(ROOT / PDF)})


def child(action, work):
    subprocess.run([sys.executable, "-B", __file__, action, str(work)], check=True)


def rollback(work, transaction, prior_driver):
    rows = [*transaction["sources"]]
    docs_postimage = work / "sys4ai-runtime.md.postimage"
    if docs_postimage.exists():
        docs = {**transaction["docs"], "postimage": delivery.ref(docs_postimage)}
        rows.insert(0, docs)
    swapped = [{**r, "preimage": r["postimage"], "postimage": r["preimage"]} for r in rows]
    restored = prior_driver.install_owned_sources(BINDING, {"sources": swapped})
    assert restored == [r["preimage"] | {"path": r["path"]} for r in rows]
    old = load_json(reference(OLD_DELIVERY))
    native.native_profile(old["native_profile"])
    pdf.profile(old["pdf_profile"])
    return restored


def apply(work, prior_driver):
    transaction = prepare(work, prior_driver)
    checkpoint(work, "before-candidate-revision")
    delivery.save(work / "transaction-prepared.json", transaction)
    try:
        prior_driver.install_owned_sources(BINDING, transaction)
        print("Installed both exact scoped patch postimages. Starting actual qualification.", flush=True)
        child("qualify", work)
        child("readback", work)
        evidence = load_json(work / "qualification-result.json")
        old = reference(transaction["docs"]["preimage"]).read_bytes()
        previous_name = Path(OLD_DELIVERY["path"]).name.encode()
        assert old.count(previous_name) == 1
        current_name = Path(evidence["delivery_profile"]["path"]).name.encode()
        new = old.replace(previous_name, current_name).replace(
            b"binds native compilation and PDF qualification. Its Lean proof path",
            b"binds native compilation and PDF qualification. The shared supervisor allows up to 60 seconds "
            b"for cleanup after signaling a subprocess. Its Lean proof path",
        )
        transaction["docs"]["postimage"] = delivery.durable(work / "sys4ai-runtime.md.postimage", new)
        prior_driver.install_owned_sources(BINDING, {"sources": [transaction["docs"]]})
        live = (ROOT / DOCS).read_bytes()
        assert live == new and current_name in live
        reference(evidence["delivery_profile"])
        terminal = checkpoint(work, "final-handoff")
        pdf_runtime = load_json(reference(evidence["pdf_profile"]))
        changes = [delivery.ref(ROOT / path) for path in (RUNNER, PDF, DOCS)]
        changes += [evidence[key] for key in ("native_profile", "pdf_profile", "delivery_profile")]
        changes += [shard for group in pdf_runtime["runtime"] for shard in group["shards"]]
        evidence_files = ["transaction-prepared.json", "predecessor-before.json", "predecessor-after.json",
                          "clock-before.json", "clock-after.json", "owner-readback.json", "qualification-result.json",
                          "collaboration-start.json", "collaboration-shared-interface.json",
                          "collaboration-before-candidate-revision.json"]
        checks = [delivery.ref(work / path) for path in evidence_files]
        checks += [terminal, evidence["native_qualification"], evidence["import_qualification"],
                   evidence["pdf_qualification"]]
        handoff = {"status": "committed", "binding": BINDING, "changes": changes, "checks": checks,
                   "qualified": evidence, "prior_runtime": OLD_DELIVERY,
                   "historical_disposition": load_json(work / "predecessor-after.json")}
        delivery.save(work / "HANDOFF.json", handoff)
        print(json.dumps({"status": "committed", "handoff": delivery.ref(work / "HANDOFF.json")}), flush=True)
    except BaseException as exc:
        try:
            restored = rollback(work, transaction, prior_driver)
            status = "rolled_back"
        except BaseException as rollback_exc:
            restored = []
            status = "recovery_required"
            exc.add_note(str(rollback_exc))
        log = "".join(traceback.format_exception(exc))[-16000:]
        delivery.save(work / "transaction-failure.json", {"status": status, "restored": restored,
                                                        "failure": log, "binding": BINDING})
        raise


def interrupted(signum, _frame):
    raise InterruptedError(f"Received signal {signum}")


if __name__ == "__main__":
    action = sys.argv[1]
    scope = admitted_scope(BINDING)
    prior_driver = load_module(reference(OLD_QUALIFIER), "approved_previous_qualification")
    signal.signal(signal.SIGINT, interrupted)
    signal.signal(signal.SIGTERM, interrupted)
    if action == "apply":
        apply(scope, prior_driver)
    elif action in ("qualify", "readback"):
        work = Path(sys.argv[2])
        assert work.is_relative_to(scope) and work == scope
        if action == "qualify":
            qualify(work, prior_driver)
        else:
            readback(work)
    else:
        raise ValueError(action)
