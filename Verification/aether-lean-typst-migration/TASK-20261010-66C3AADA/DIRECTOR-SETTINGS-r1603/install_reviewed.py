"""Install only the separately approved, exact local handoff repair."""

import argparse
from datetime import datetime, timedelta, timezone
import hashlib
import json
import os
from pathlib import Path
import sys
from types import SimpleNamespace


STAGE = Path(__file__).resolve().parent
ROOT = STAGE.parents[3]
STAGE_REL = STAGE.relative_to(ROOT).as_posix()
MANIFEST_SHA256 = "39ea492ab59c5f4a5ce657a9474f3dfa3cae702ed05a985112051d3b1f1d0195"
BUNDLE_CHECK_SHA256 = "47728add10fc39e34c83a969f519c21584cce3282f79ae89753fe9e4f32bb527"
OPERATION = "ONTGUARD-AETHER-SETTINGS-R1603-G6"
CONTROL = "control_records/ontology/guard-bootstrap/" + OPERATION
RENEWAL = "control_records/collaboration-installation.json"
COLLAB = ".agents/skills/collaborate"
ONTOLOGY = ".agents/skills/ontology"
BOOTSTRAP = "/root"
RETAIN_0644 = {
    ".agents/skills/agent-task/assets/task-capacity-TASK-20261010-66C3AADA.json",
    ".agents/skills/agent-task/references/task-system-contract.md",
    COLLAB + "/scripts/collaboration_task.py",
    COLLAB + "/scripts/collaboration_install.py",
    ONTOLOGY + "/assets/project-app/owner-compatibility.json",
}
sys.path.insert(0, str(ROOT / ONTOLOGY / "scripts"))
from ontology_authority import validate_director_binding, validate_native_observation
from ontology_core import atomic_write, load_project, operation_lock, read_bytes, safe_path
from ontology_guard_setup import _validate_bundle


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def encode(value):
    return (json.dumps(value, sort_keys=True, indent=2, ensure_ascii=False) + "\n").encode()


def bound(root, ref, *, max_bytes=9_000_000):
    path = safe_path(root, ref["path"])
    raw = read_bytes(path, max_bytes=max_bytes)
    require(digest(raw) == ref["sha256"], "Reviewed file changed: " + ref["path"])
    return raw


def selected_bytes(root, path):
    target = safe_path(root, path, must_exist=False)
    return read_bytes(target) if target.exists() else None


def prepare_rows(root, manifest):
    changes = []
    for row in manifest["changes"]:
        before = bound(root, row["before"]) if row["before"] is not None else None
        after = bound(root, row["after"])
        require(after != before, "Empty repair change: " + row["path"])
        changes.append((row["path"], before, after))
    return changes


def publish_exact(root, changes, *, before_each):
    """Keep per-file pre/post recovery and the selected companion last."""
    for path, before, after in changes:
        before_each()
        actual = selected_bytes(root, path)
        require(actual in (before, after), "Unknown destination bytes: " + path)
        if actual != after:
            atomic_write(root, path, after, digest(before) if before is not None else None)
        if path in RETAIN_0644:
            descriptor = os.open(safe_path(root, path), os.O_RDONLY | os.O_NOFOLLOW)
            try:
                os.fchmod(descriptor, 0o644)
                os.fsync(descriptor)
            finally:
                os.close(descriptor)
        require(selected_bytes(root, path) == after, "Postimage differs: " + path)


def read_manifest():
    manifest_ref = {"path": STAGE_REL + "/recovery-manifest.json", "sha256": MANIFEST_SHA256}
    manifest = json.loads(bound(ROOT, manifest_ref))
    require(manifest["operation"] == OPERATION and manifest["project_root"] == str(ROOT),
            "Wrong project or operation.")
    checks = json.loads(bound(ROOT, {"path": STAGE_REL + "/bundle-check-result.json", "sha256": BUNDLE_CHECK_SHA256}))
    require(checks["status"] == "passed_exact_guard_preview_and_isolated_provider_checks"
            and checks["manifest_sha256"] == MANIFEST_SHA256, "Missing exact bundle checks.")
    for ref in (manifest["diff"], *manifest["proof"]):
        bound(ROOT, ref)
    return manifest, manifest_ref


def validate_bundle(changes):
    require(len(changes) == 10 and len({path for path, _, _ in changes}) == 10,
            "Unexpected exact repair scope.")
    require(changes[-1][0] == "ontology-advanced.yaml", "The guard companion must be last.")
    rows = [
        {"path": path, "expected_sha256": digest(before) if before is not None else None,
         "sha256": digest(after), "content": after.decode()}
        for path, before, after in changes
    ]
    _validate_bundle(ROOT, {"payload": {"changes": rows}})


def checkpoint_boundary(manifest):
    for ref in (manifest["task"], manifest["plan"], manifest["checkpoint"]):
        bound(ROOT, ref)
    for ref in manifest["preserved"]:
        if ref["path"] != RENEWAL:
            bound(ROOT, ref)
    for relative in ("Tasks/.locks", "Tasks/.tmp"):
        path = safe_path(ROOT, relative, must_exist=False)
        require(not path.exists() or not any(path.iterdir()), "A Task transaction needs reconciliation: " + relative)


def check_approval(ref, manifest):
    approval = json.loads(bound(ROOT, ref))
    require(approval["operation"] == OPERATION and approval["decision"] == "approved_exact_one_time_recovery"
            and approval["manifest_sha256"] == MANIFEST_SHA256
            and approval["installer_sha256"] == digest(read_bytes(Path(__file__).resolve()))
            and approval["user_message"].strip(), "Exact human approval is required.")
    selected_settings = json.loads(read_bytes(STAGE / "current-turn-settings.json"))
    require(approval["current_settings"] == {k: selected_settings[k] for k in ("model", "effort")},
            "The user's current model or reasoning level changed.")
    observed = datetime.fromisoformat(approval["observed_at"])
    native = approval["current_native_roster"]
    validate_native_observation({
        "actor_kind": "director", "actor_id": BOOTSTRAP, "observed_at": observed.isoformat(),
        "expires_at": (observed + timedelta(seconds=300)).isoformat(), "native_receipt": native,
    }, now=datetime.now(timezone.utc))
    require(all(row["agent_name"] == BOOTSTRAP or row["agent_status"] in ("completed", "interrupted", "failed")
                for row in native["result"]["agents"]), "A native owner is still active or uncertain.")
    saved = json.loads(bound(ROOT, manifest["checkpoint"]))
    poll = approval["saved_manager_observation"]
    require(poll["thread"]["id"] == saved["authority"]["native_thread_id"]
            and poll["thread"]["status"]["type"] == "notLoaded"
            and poll["latestTurn"]["id"] == "01a1a787-389d-7120-8e91-ae2353afc3a6"
            and poll["latestTurn"]["status"] == "completed", "The saved manager has a different native state.")


def renewal_request(manifest, manifest_ref, changes):
    preimage = STAGE / "collaboration-installation-preimage.json"
    original = read_bytes(preimage)
    expected = next(ref["sha256"] for ref in manifest["preserved"] if ref["path"] == RENEWAL)
    require(digest(original) == expected, "Collaboration installation preimage differs.")
    previous = json.loads(original)
    inventory = dict(previous["package_inventory"])
    for path, _, after in changes:
        if path.startswith(COLLAB + "/"):
            require(path in inventory, "Unexpected collaboration package path.")
            inventory[path] = digest(after)
    request = {
        "schema_version": 1,
        "project_root": str(ROOT),
        "actor": BOOTSTRAP,
        "authority": "Exact separately approved local migration handoff recovery.",
        "previous_inventory": previous["package_inventory"],
        "package_inventory": inventory,
        "source_refs": {ref["path"]: ref["sha256"] for ref in (manifest_ref, manifest["diff"])},
        "preserved_inventory": {ref["path"]: ref["sha256"] for ref in (manifest["task"], manifest["plan"], manifest["checkpoint"])},
    }
    after = encode({**request, "status": "completed", "owner_profile": "current", "supersedes_sha256": expected})
    require(selected_bytes(ROOT, RENEWAL) in (original, after), "Unknown collaboration installation bytes.")
    return original, after, request


def install(approval_ref, manifest, manifest_ref, changes):
    check_approval(approval_ref, manifest)
    validate_director_binding(load_project(ROOT, validate=False), BOOTSTRAP)
    original, renewed, request = renewal_request(manifest, manifest_ref, changes)
    intent = {"operation": OPERATION, "manifest": manifest_ref, "task": manifest["task"], "plan": manifest["plan"]}
    intent_path = CONTROL + "-recovery-intent.json"
    receipt_path = CONTROL + "-recovery-receipt.json"

    def verify():
        check_approval(approval_ref, manifest)
        checkpoint_boundary(manifest)

    with operation_lock(ROOT, "control_records/ontology/publication.lock"):
        verify()
        existing = selected_bytes(ROOT, intent_path)
        if existing is None:
            require(selected_bytes(ROOT, receipt_path) is None, "Unexpected recovery receipt.")
            require(all(selected_bytes(ROOT, path) == before for path, before, _ in changes),
                    "A target differs from its exact preimage.")
            initial_approval = approval_ref
            atomic_write(ROOT, intent_path, encode({**intent, "initial_approval": initial_approval}), None)
        else:
            original_intent = json.loads(existing)
            initial_approval = original_intent.pop("initial_approval")
            require(original_intent == intent, "A different accepted recovery intent exists.")
            bound(ROOT, initial_approval)
        publish_exact(ROOT, changes, before_each=verify)

        from ontology_guards import _context, profile
        _context(ROOT, profile(ROOT), {})
        sys.path.insert(0, str(ROOT / COLLAB / "scripts"))
        from collaboration_install import assess_project, renew_installation
        if selected_bytes(ROOT, RENEWAL) == original:
            result = renew_installation(ROOT, request, expected_record_sha256=digest(original))
            require(result["ready"], "Collaboration renewal did not pass.")
        require(selected_bytes(ROOT, RENEWAL) == renewed and assess_project(ROOT)["ready"],
                "Collaboration owner record differs from the reviewed renewal.")
        from collaboration_task import task_module
        owner = task_module(ROOT)
        folder = (ROOT / manifest["task"]["path"]).parent
        state, raw = owner.read_task_json(folder)
        require(owner.validate_state_shape(state, folder, raw) == [], "Task owner postcheck failed.")
        from project_app_work import compatibility
        compatibility(SimpleNamespace(package_root=ROOT / ONTOLOGY, root=ROOT), "task")
        verify()
        result = {
            "operation": OPERATION, "manifest": manifest_ref, "status": "complete",
            "initial_approval": initial_approval,
            "installed": [{"path": path, "sha256": digest(after)} for path, _, after in changes],
            "collaboration_installation_sha256": digest(renewed),
            "task_preserved": manifest["task"], "plan_preserved": manifest["plan"],
        }
        existing = selected_bytes(ROOT, receipt_path)
        if existing is None:
            atomic_write(ROOT, receipt_path, encode(result), None)
        else:
            require(existing == encode(result), "Recovery receipt differs.")
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--approval-file")
    parser.add_argument("--approval-sha256")
    arguments = parser.parse_args()
    manifest, manifest_ref = read_manifest()
    changes = prepare_rows(ROOT, manifest)
    validate_bundle(changes)
    checkpoint_boundary(manifest)
    if arguments.approval_file is None and arguments.approval_sha256 is None:
        require(all(selected_bytes(ROOT, path) == before for path, before, _ in changes),
                "Live source differs from the reviewed preimages.")
        renewal_request(manifest, manifest_ref, changes)
        print(json.dumps({"status": "read_only_preflight_passed", "changes": len(changes)}))
        return
    require(arguments.approval_file is not None and arguments.approval_sha256 is not None,
            "Both exact approval path and digest are required.")
    approval = {"path": arguments.approval_file, "sha256": arguments.approval_sha256}
    print(json.dumps(install(approval, manifest, manifest_ref, changes), indent=2))


if __name__ == "__main__":
    main()
