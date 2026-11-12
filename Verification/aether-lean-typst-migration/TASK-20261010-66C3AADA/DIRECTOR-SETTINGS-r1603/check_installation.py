"""Check the exact file publisher and preserved evidence in a disposable mirror."""

import copy
import hashlib
import json
from pathlib import Path
import stat
import sys
import tempfile
import time

from install_reviewed import (
    ROOT, STAGE, RETAIN_0644, checkpoint_boundary, prepare_rows, publish_exact,
    read_manifest, selected_bytes,
)


sys.path.insert(0, str(STAGE / "candidate/.agents/skills/agent-task/scripts"))
import task_state as owner


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def put(root, relative, raw):
    path = root / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(raw)


start = time.monotonic()
manifest, manifest_ref = read_manifest()
changes = prepare_rows(ROOT, manifest)
checkpoint_boundary(manifest)
folder = (ROOT / manifest["task"]["path"]).parent
task, _ = owner.read_task_json(folder)
entry = owner.capacity_policy(folder)
selected = entry["successor"]
evidence_paths = set()
read_evidence = owner.orch.evidence
read_artifact = owner.orch.evidence_current


def trace_evidence(ref, root=None):
    if root is not None:
        evidence_paths.add(ref["path"])
    return read_evidence(ref, root)


def trace_artifact(orchestration, identity, folder):
    artifact = read_artifact(orchestration, identity, folder)
    evidence_paths.add((folder / artifact["path"]).relative_to(ROOT).as_posix())
    return artifact


owner.orch.evidence = trace_evidence
owner.orch.evidence_current = trace_artifact
try:
    hashes = {}
    for sid in selected["retained_subtasks"]:
        verified = owner.orch.verified_current(task["orchestration"], sid, task, ROOT, folder)
        hashes[sid] = owner.orch.hash_json(verified)
finally:
    owner.orch.evidence = read_evidence
    owner.orch.evidence_current = read_artifact

changed_paths = {path for path, _, _ in changes}
assert not changed_paths & evidence_paths, sorted(changed_paths & evidence_paths)

with tempfile.TemporaryDirectory(prefix="aether-handoff-installation-") as temporary:
    mirror = Path(temporary).resolve()
    for path, before, _ in changes:
        if before is not None:
            put(mirror, path, before)
    calls = 0

    def interrupt():
        global calls
        calls += 1
        if calls == 4:
            raise RuntimeError("fixture interruption")

    try:
        publish_exact(mirror, changes, before_each=interrupt)
    except RuntimeError as error:
        assert str(error) == "fixture interruption"
    else:
        raise AssertionError("Expected interrupted fixture publication")
    for index, (path, before, after) in enumerate(changes):
        assert selected_bytes(mirror, path) == (after if index < 3 else before)
    assert selected_bytes(mirror, "ontology-advanced.yaml") == changes[-1][1]
    publish_exact(mirror, changes, before_each=lambda: None)
    for path, _, after in changes:
        assert selected_bytes(mirror, path) == after
        if path in RETAIN_0644:
            assert stat.S_IMODE((mirror / path).stat().st_mode) == 0o644
    publish_exact(mirror, changes, before_each=lambda: None)

    first = changes[0][0]
    put(mirror, first, b"unrecognized bytes")
    try:
        publish_exact(mirror, changes, before_each=lambda: None)
    except RuntimeError as error:
        assert str(error) == "Unknown destination bytes: " + first
    else:
        raise AssertionError("Unknown post-crash bytes were accepted")
    assert selected_bytes(mirror, first) == b"unrecognized bytes"
    put(mirror, first, changes[0][2])

    for relative in sorted(evidence_paths):
        put(mirror, relative, (ROOT / relative).read_bytes())
    put(mirror, "project.json", (ROOT / "project.json").read_bytes())
    source = selected["predecessor"]["path"]
    put(mirror, source, (ROOT / source).read_bytes())
    updated = copy.deepcopy(task)
    dry_run = json.loads((STAGE / "replacement-dry-run.json").read_bytes())
    updated["orchestration"], _ = owner.orch.apply(task, dry_run["event_fixture"], ROOT, folder)
    updated["revision"] += 1
    mirror_folder = mirror / folder.relative_to(ROOT)
    predecessor = owner.retained_task_verifications(updated, mirror_folder)
    with owner.orch.using_retained_verifications(predecessor):
        for sid, expected in hashes.items():
            value = owner.orch.verified_current(updated["orchestration"], sid, updated, mirror, mirror_folder)
            assert owner.orch.hash_json(value) == expected

    ref = updated["orchestration"]["subtasks"]["BASELINE"]["verified"][-1]["inspection"][0]
    put(mirror, ref["path"], b"changed live evidence in disposable mirror")
    with owner.orch.using_retained_verifications(predecessor):
        try:
            owner.orch.verified_current(updated["orchestration"], "BASELINE", updated, mirror, mirror_folder)
        except owner.orch.OrchestrationError as error:
            assert error.code == "ORCH_EVIDENCE_CHANGED"
        else:
            raise AssertionError("Modified evidence was accepted through the handoff")

checkpoint_boundary(manifest)
assert all(selected_bytes(ROOT, path) == before for path, before, _ in changes)
result = {
    "status": "passed_exact_mirror_publication_and_live_evidence_checks",
    "manifest": manifest_ref,
    "installer_sha256": digest((STAGE / "install_reviewed.py").read_bytes()),
    "checks": ["partial_recovery", "unknown_bytes_rejected", "postimage_idempotence", "permissions_retained",
               "retained_evidence_after_overlay", "changed_evidence_rejected"],
    "selected_prior_subtasks": len(hashes),
    "verified_evidence_files": len(evidence_paths),
    "installed_files": 0,
    "canonical_writes": 0,
    "native_dispatch": 0,
    "seconds": round(time.monotonic() - start, 3),
}
with (STAGE / "installation-check-result.json").open("x") as handle:
    json.dump(result, handle, indent=2, sort_keys=True)
    handle.write("\n")
print(json.dumps(result, indent=2))
