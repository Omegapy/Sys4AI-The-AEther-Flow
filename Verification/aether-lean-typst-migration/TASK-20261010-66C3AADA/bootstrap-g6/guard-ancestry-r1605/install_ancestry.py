"""Apply only the separately approved three-file r1605 guard repair."""

import argparse
from datetime import datetime, timedelta, timezone
import hashlib
import json
from pathlib import Path
import subprocess
import sys


STAGE = Path(__file__).resolve().parent
ROOT = STAGE.parents[4]
RELATIVE = STAGE.relative_to(ROOT).as_posix()
MANIFEST_SHA256 = "991509b6f6810075f50fa1a52155134ad2452c71d06650dda056d27719e0fcf6"
OPERATION = "ONTGUARD-AETHER-ANCESTRY-R1605-G6"
CONTROL = "control_records/ontology/guard-bootstrap/" + OPERATION
PRIOR = STAGE.parent.parent / "DIRECTOR-SETTINGS-r1603"
prior_installer = PRIOR / "install_reviewed.py"
assert hashlib.sha256(prior_installer.read_bytes()).hexdigest() == "36dde2fad837e4df9849d059cb80e9ad7f079c9fe0238abe7c895bd1ec532982"
sys.path.insert(0, str(PRIOR))
from install_reviewed import bound, digest, encode, prepare_rows, publish_exact, require, selected_bytes
from ontology_authority import validate_director_binding, validate_native_observation
from ontology_core import atomic_write, load_project, operation_lock, read_bytes, safe_path
from ontology_guard_setup import _validate_bundle


def boundary(manifest):
    for ref in (manifest["task"], manifest["plan"], *manifest["unchanged_inputs"]):
        bound(ROOT, ref)
    for name in ("Tasks/.locks", "Tasks/.tmp"):
        path = safe_path(ROOT, name, must_exist=False)
        require(not path.exists() or not any(path.iterdir()), "Pending Task transaction: " + name)


def approve(ref):
    approval = json.loads(bound(ROOT, ref))
    require(approval["decision"] == "approved_exact_ancestry_repair_r1605"
            and approval["manifest_sha256"] == MANIFEST_SHA256
            and approval["installer_sha256"] == digest(read_bytes(Path(__file__).resolve()))
            and approval["user_message"].strip(), "Exact separate human approval is required.")
    require(approval["current_settings"] == {"model": "gpt-6.1-sol", "effort": "max"},
            "The selected native settings differ.")
    observed = datetime.fromisoformat(approval["observed_at"])
    native = approval["native_roster"]
    validate_native_observation({
        "actor_kind": "director", "actor_id": "/root", "native_receipt": native,
        "observed_at": observed.isoformat(), "expires_at": (observed + timedelta(seconds=300)).isoformat(),
    })
    names = {row["agent_name"] for row in native["result"]["agents"]}
    require(names == {"/root", "/root/migration_manager_g6"}, "The exact bootstrap roster changed.")
    hold = json.loads(bound(ROOT, approval["manager_hold"]))
    require(hold["native_id"] == "/root/migration_manager_g6" and hold["thread_id"] == "01a1cbbd-d550-7bb3-ba1d-9a705137b449"
            and hold["task_revision"] == 1605 and hold["no_writes_or_dispatch"] is True,
            "The exact reserved manager did not acknowledge the hold.")
    verifier = STAGE / "verify_installed.py"
    require(digest(read_bytes(verifier)) == approval["verifier_sha256"], "The approved verifier changed.")


def install(approval_ref, manifest, manifest_ref, changes):
    approve(approval_ref)
    validate_director_binding(load_project(ROOT, validate=False), "/root")

    def verify():
        approve(approval_ref)
        boundary(manifest)

    intent_path = CONTROL + "-recovery-intent.json"
    receipt_path = CONTROL + "-recovery-receipt.json"
    selected = {"operation": OPERATION, "manifest": manifest_ref, "task": manifest["task"], "plan": manifest["plan"]}
    with operation_lock(ROOT, "control_records/ontology/publication.lock"):
        verify()
        existing = selected_bytes(ROOT, intent_path)
        if existing is None:
            require(selected_bytes(ROOT, receipt_path) is None, "Unexpected previous receipt.")
            require(all(selected_bytes(ROOT, path) == before for path, before, _ in changes), "Reviewed preimage changed.")
            first_approval = approval_ref
            atomic_write(ROOT, intent_path, encode({**selected, "initial_approval": first_approval}), None)
        else:
            actual = json.loads(existing)
            first_approval = actual.pop("initial_approval")
            require(actual == selected, "Different immutable recovery intent.")
            bound(ROOT, first_approval)
        publish_exact(ROOT, changes, before_each=verify)
        check = subprocess.run([sys.executable, "-B", str(STAGE / "verify_installed.py")], cwd=ROOT, capture_output=True)
        if check.returncode:
            sys.stderr.buffer.write(check.stderr)
            raise RuntimeError("Fresh installed guard check failed. Retain the exact accepted pre/post recovery.")
        result = json.loads(check.stdout)
        require(result["status"] == "conformant" and result["owner_dispatch"] == 0, "Fresh guard decision is not conformant.")
        verify()
        receipt = {
            **selected, "initial_approval": first_approval, "status": "complete",
            "postimages": [{"path": path, "sha256": digest(after)} for path, _, after in changes],
            "installed_guard_budget_seconds": result["budget_seconds"],
        }
        existing = selected_bytes(ROOT, receipt_path)
        if existing is None:
            atomic_write(ROOT, receipt_path, encode(receipt), None)
        else:
            require(existing == encode(receipt), "A different completion receipt exists.")
    return {**receipt, "actual_read_only_guard_seconds": result["seconds"]}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--approval-file")
    parser.add_argument("--approval-sha256")
    args = parser.parse_args()
    ref = {"path": RELATIVE + "/repair-manifest.json", "sha256": MANIFEST_SHA256}
    manifest = json.loads(bound(ROOT, ref))
    require(manifest["operation"] == OPERATION and manifest["project_root"] == str(ROOT), "Wrong review boundary.")
    for proof in (manifest["diff"], *manifest["proof"]):
        bound(ROOT, proof)
    boundary(manifest)
    rows = prepare_rows(ROOT, manifest)
    require(len(rows) == 3 and rows[-1][0] == "ontology-advanced.yaml", "Unexpected destination set or ordering.")
    _validate_bundle(ROOT, {"payload": {"changes": [
        {"path": path, "expected_sha256": digest(before) if before is not None else None,
         "sha256": digest(after), "content": after.decode()}
        for path, before, after in rows
    ]}})
    if args.approval_file is None and args.approval_sha256 is None:
        require(all(selected_bytes(ROOT, path) == before for path, before, _ in rows), "Live preimages changed.")
        print(json.dumps({"status": "read_only_preflight_passed", "changes": 3}))
        return
    require(args.approval_file and args.approval_sha256, "Supply exact approval path and digest.")
    result = install({"path": args.approval_file, "sha256": args.approval_sha256}, manifest, ref, rows)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
