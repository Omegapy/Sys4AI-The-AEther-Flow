"""Seal the already-inspected one-apply release; no installed invocation."""
from team import *
from pathlib import Path
import os

r8 = ROOT / "Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/work/G5-RUNTIME/four-module-adoption-v1"
mr = ref(r8 / "adoption-operation-manifest.json")
assert mr["sha256"] == "117978514ba40ac8aab215873fe6baa64559424879d0653daf14463aa7dbe717"
m = json.loads((ROOT / mr["path"]).read_bytes())
s = state()
assert s["revision"] == 1230 and ref(TASKDIR / "task.json")["sha256"] == m["task_sha256"]
assert s["orchestration"]["writer"] == "/root/migration_manager_g5"
assert s["orchestration"]["stage"] == "active" and s["status"] == "open"
a = s["orchestration"]["assignments"]["G5-RUNTIME"]
assert a["state"] == "active" and a["round"] == 8 and a["native_id"] == m["binding"]["actor"]
assert a["baseline"] == s["orchestration"]["subtasks"]["RUNTIME"]["digest"]
inspection = ref(BASE / "runtime-four-module-adoption-r8-apply-inspection.json")
assert inspection["sha256"] == "f45fc29988f7bd88d031e0cb4582d251389a9993ccbf916abb7b63393bfa0d80"
board = ref(BASE / "runtime-r8-apply-current-board-receipts.json")
assert board["sha256"] == "8da60bf91f60a0183d37906319edc73c20d5b5c433b38fb67487024b020eb3af"
digest = json.loads((ROOT / board["path"]).read_bytes())["current_unread_digest"]
assert digest["items"] == [] and digest["remaining"] == 0
assert not os.path.lexists(ROOT / m["output_root"])
destination = Path(m["release_path"])
assert destination.parent == BASE and not destination.exists()
failure_path = BASE / "runtime-r8-apply-release-caller-shape-failure.json"
with failure_path.open("x") as stream:
    json.dump(dict(actual_chunk="6e7b47", actual_exit=1,
        error="KeyError input_baseline in optional release metadata construction",
        observed_actual_field="baseline", bounded_recovery_read="d88fca",
        boundary="Before release serialization/write; no owner/installed operation.",
        correction="Use actual current assignment.baseline, checked against current subtask digest."),
        stream, indent=2)
    stream.write("\n")
release = dict(schema_version=1, kind="exact_current_owner_runtime_installed_apply_release",
    operation_id="apply", operation_manifest=mr, manifest=m["publisher_manifest"],
    installed_mutation_authorized=True, manager_native="/root/migration_manager_g5",
    binding=m["binding"], task_sha256=m["task_sha256"], task_revision=1230,
    baseline=a["baseline"], round=8, inspection=inspection,
    preparation_packet=ref(r8 / "apply-preparation-packet.json"),
    preparation_outer_terminal=ref(r8 / "apply-preparation-outer-terminal.json"),
    source=m["supervisor"], policy=m["policy"], publisher=m["publisher"],
    publisher_data=m["publisher_data"], board=board,
    actual_manager_receipt_terminal=dict(session=63949, chunk_id="ec1e5b", exit_code=0),
    actual_inspection_terminal=dict(session=72399, chunk_id="9cf6bf", exit_code=0),
    actual_authoring_terminal=dict(session=33408, chunk_id="bd5b6f", exit_code=0),
    actual_submission_writer_terminal=dict(session=18657, chunk_id="a20c66", exit_code=0),
    preserved_caller_shape_failure=ref(failure_path), limits=m["limits"],
    closed_destinations=4569, scope_envelopes=482, cache_additions=4410,
    record_additions=69, new_directories=87, human_authorized_native_output_bytes_preserved=2000000000,
    authorization="Existing explicit user full local migration resumption, same sole manager and exact current R8 installed scope. This releases one bound apply only.",
    instructions="Execute the exact current manifest once through the reviewed supervisor and unchanged publisher. Keep Task1230 stable; report launch, actual child and outer terminals, journal/pointer/inventory outcomes and any failure. Preserve all partials; no automatic retry, recovery, manual pointer changes or new grant. Separate offline four-import compatibility remains unreleased. No package/native/proof/PDF/network or qualification operation is authorized by this release.",
    notice_disposition="Current runtime_r8_apply_prepared exact version was received/read and both targets reviewed in the linked inspection. The preparation request is answered by this one-apply release; no installed or final criterion acceptance is inferred.",
    unchanged_evidence="R7 acquisition/extraction/full preservation and retained publisher fixtures remain exact; no replay requested. Actual publisher current pre/post preservation remains mandatory.")
raw = (json.dumps(release, indent=2) + "\n").encode()
assert len(raw) < 250000
with destination.open("xb") as stream:
    stream.write(raw)
print(json.dumps(dict(release=ref(destination), bytes=len(raw), task_revision=s["revision"],
                      operation="one exact installed apply", compatibility_released=False)), flush=True)
