"""Install this project's reviewed capacity fix at the exact frozen transaction.

The regular guard repair preview needs a single old-engine inventory of 10,001
paths. Its 10,000-path ceiling has already rejected that preview. The project
has a retained Director-reviewed native recovery procedure for this bootstrap
condition. This instance binds its three software files, the exact study
writer and original transaction, the unchanged rule set and the actual
standards backend. It never writes a Task, response, plan, or role.
"""
from pathlib import Path
import importlib.util
import json
import subprocess
import sys

ROOT = Path("/Volumes/P-SSD/AngryOwl/Sys4AI/Projects/Sys4AI-The-AEther-Flow")
AREA = Path("Verification/shared-shear-cone/TASK-20261125-983700C7/director/guard-repair")
ENGINE = ".agents/skills/ontology/scripts/ontology_guards.py"
CONFIG = "ontology-advanced.yaml"
CONTROL = "control_records/ontology/guard-bootstrap/"
OP = "ONTGUARD-SHARED-SHEAR-CONE-CAPACITY-983700C7"
BOOT = CONTROL + OP + "-bootstrap.json"
INTENT = CONTROL + OP + "-native-recovery-intent.json"
RECEIPT = CONTROL + OP + "-native-recovery-receipt.json"
TASK_ID = "TASK-20261125-983700C7"
TASK = "Tasks/Task-implement-the-shared-shear-cone-study-2026-11-25--983700C7"
TXN = "TXN-092774421c4145fe99b86dd2b18879b5"
OLD_ENGINE = "a770f310d8e5622a9f5b34e2c3f2805ae71a13eae7ea806431ce68dc636dd628"
NEW_ENGINE = "9e5ddff93e4d8c987131e8effca1486934af424c57642bf7fbf7668aefff9533"
OLD_CONFIG = "5b1f6d9d7d1af461116bdc12599442c88461a5a558eb83aad0ed4428553037f7"
OLD_STATE = "9ee418e977745cc9d6455c6ff5edef4f45b270b39f0904e453836368f2efbe2e"
NEXT_STATE = "2601b2f22c7d8b47ade31e349bfce7d54984fd1a35898c140f8741b25785269b"
OWNER = "/root/shared_cone_manager"
DESTINATIONS = (ENGINE, BOOT, CONFIG)
PLAN = "Implementation_Plans/Plan_aether-flow-shared-shear-cone_2026-11-26_CEF8E228/plan.json"
FROZEN = {
    TASK + "/task.json": OLD_STATE,
    "Tasks/.tmp/" + TXN + ".json": "3786e48a4572aa17facd3d319478aaffdcb733bfefd19338dcd53c696b8bc5ad",
    TASK + "/responses/Task-Response-0029-2026-11-25T21-40-52-07-00.md": "b7f708cf66732eb64216f2d8a35e413b61f87cf0a0bcf0eccf39e39d88414aa0",
    PLAN: "d29a7dd2495d43602a6bacfb7d5e9b856cfd6aa34bd219b5aeb5fa80181437a0",
    "Verification/shared-shear-cone/TASK-20261125-983700C7/manager/guard-candidate-affected-writer-review.json":
        "e5957d0bc507c16f5ecee5466b519aae52862122e6975817ae715d78c66274e0",
}
sys.path[0:0] = [str(ROOT / ".agents/skills/ontology/scripts"), str(ROOT / ".agents/skills/agent-task/scripts")]
import ontology_guard_setup as setup
import ontology_guards as guard
import ontology_authority as authority
import ontology_core as core
import task_state as tasks


def require(condition, message):
    if not condition:
        raise ValueError(message)


def raw(name):
    return core.read_bytes(core.safe_path(ROOT, str(name)))


def digest(name):
    return core.sha256(raw(name))


def current(name):
    path = core.safe_path(ROOT, str(name), must_exist=False)
    return digest(name) if path.exists() else None


def json_file(name):
    return core.decode_json(raw(name), path=str(name))


def ref(name):
    return {"path": str(name), "sha256": digest(name)}


def retain(name, data):
    existing = current(name)
    if existing is None:
        core.atomic_write(ROOT, str(name), data, None)
    else:
        require(existing == core.sha256(data), "Existing retained file differs: " + str(name))


def candidate_module():
    path = AREA / "candidate/ontology_guards.py"
    require(digest(path) == NEW_ENGINE, "Unreviewed capacity candidate")
    spec = importlib.util.spec_from_file_location("shared_cone_verified_inventory", ROOT / path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def shape_bundle():
    require(digest(AREA / "preimages/ontology_guards.py") == OLD_ENGINE, "Old engine preimage differs")
    require(digest(AREA / "preimages/ontology-advanced.yaml") == OLD_CONFIG, "Old configuration preimage differs")
    old_config = json_file(AREA / "preimages/ontology-advanced.yaml")
    selected = old_config["profiles"]["guards"]
    old_boot = json.loads(guard.read_bound(ROOT, selected["bootstrap"]))
    verification = json_file(AREA / "verification.json")
    require(verification["status"] == "passed" and verification["candidate_sha256"] == NEW_ENGINE
            and verification["live_inventory"]["original_two_scan_union_identical"], "Capacity qualification unavailable")
    require(old_boot["engine"] == {"path": ENGINE, "sha256": OLD_ENGINE}, "Old engine pin differs")
    new_boot = {**old_boot, "operation_id": OP, "verification": ref(AREA / "verification.json"),
                "engine": {"path": ENGINE, "sha256": NEW_ENGINE}}
    new_boot_bytes = core.canonical_bytes(new_boot)
    old_config["profiles"]["guards"] = {**selected, "bootstrap": {"path": BOOT, "sha256": core.sha256(new_boot_bytes)}}
    new_config = core.canonical_bytes(old_config)
    restored = json.loads(new_config)
    restored["profiles"]["guards"] = selected
    require(core.sha256(core.canonical_bytes(restored)) == OLD_CONFIG, "Unrelated companion byte change")
    new_files = {ENGINE: raw(AREA / "candidate/ontology_guards.py"), BOOT: new_boot_bytes, CONFIG: new_config}
    expected = {ENGINE: OLD_ENGINE, BOOT: None, CONFIG: OLD_CONFIG}
    payload = {"operation_id": OP, "operation": "guard-repair", "schema_version": 1,
               "reason": "Validate the complete growing Task inventory and the actual Task reconciliation request.",
               "changes": [{"path": name, "expected_sha256": expected[name], "sha256": core.sha256(data),
                            "content": data.decode()} for name, data in new_files.items()]}
    repair = json.loads(guard.read_bound(ROOT, old_boot["repair"]))
    setup._validate_changes(ROOT, payload, repair)
    setup._validate_bundle(ROOT, {"payload": payload})
    definitions = json.loads(guard.read_bound(ROOT, old_boot["contract"]))
    shapes = guard.read_bound(ROOT, definitions["shapes"]).decode()
    return selected, payload, shapes


def catalog():
    for name, expected in FROZEN.items():
        require(digest(name) == expected, "Frozen study input changed: " + name)
    scan = tasks.scan_catalog(ROOT / "Tasks")
    expected_errors = {("ORPHAN_RESPONSE", TASK_ID, (29,), None),
                       ("ORPHAN_RESPONSE_TRANSACTION", TASK_ID, (), TXN)}
    actual_errors = {(r["code"], r.get("task_id"), tuple(r.get("sequences", [])), r.get("operation_id"))
                     for r in scan["errors"]}
    require(actual_errors == expected_errors and len(scan["errors"]) == 2 and not scan["warnings"],
            "Additional Task integrity finding or changed recovery boundary")
    require(list((ROOT / "Tasks/.tmp").glob("TXN-*.json")) == [ROOT / ("Tasks/.tmp/" + TXN + ".json")],
            "The recovery transaction set changed")
    state = scan["states"][TASK_ID]
    org = state["orchestration"]
    require(state["revision"] == 29 and org["writer"] == OWNER and org["generation"] == 1
            and org["manager_id"] == "MGR-SHARED-CONE" and org["execution_id"] == "EXEC-SHARED-SHEAR-CONE",
            "Study writer or execution changed")
    txn = json_file("Tasks/.tmp/" + TXN + ".json")
    planned = txn["planned_state"]
    folder = ROOT / TASK
    post = tasks.task_json_text(planned, folder)
    require(core.sha256(post.encode()) == NEXT_STATE and txn["post_state_sha256"] == NEXT_STATE
            and txn["pre_state_sha256"] == OLD_STATE and txn["actor"] == OWNER
            and not tasks.validate_state_shape(planned, folder, post), "Saved poststate failed Task-owner validation")
    require(planned["orchestration"]["events"][:-1] == org["events"] and
            planned["orchestration"]["events"][-1]["event_id"] == "candidate-energy"
            and planned["revision"] == 30, "Unexpected planned event")
    require(digest(TASK + "/" + txn["response_path"]) == txn["response_sha256"]
            == core.sha256(txn["response_content"].encode()), "Saved response differs")
    for item in scan["states"].values():
        orchestration = item.get("orchestration", {})
        if orchestration.get("stage") in (None, "unassigned", "finished"):
            continue
        for assignment in orchestration["assignments"].values():
            if assignment["state"] == "revoked":
                continue
            for path in assignment["fit"]["writes"]:
                require(all(not authority.within(p, path) and not authority.within(path, p)
                            for p in (*DESTINATIONS, INTENT, RECEIPT)), "Overlapping Task write authority")
    return len(scan["states"])


def stable_context(snapshot, selected):
    ignored = {ENGINE, CONFIG, BOOT, selected["bootstrap"]["path"]}
    return guard.digest({name:value for name,value in snapshot.items() if name not in ignored})


def prepare():
    selected, payload, shapes = shape_bundle()
    require(current(ENGINE) == OLD_ENGINE and current(CONFIG) == OLD_CONFIG and current(BOOT) is None,
            "Unexpected software baseline")
    try:
        setup.preview_repair(ROOT, operation_id=OP, changes=payload["changes"])
    except guard.GuardError as exc:
        require(exc.code == "guard_resource_limit", "Ordinary repair preview failed for another reason")
        ordinary = {"route":"ontology_guard_setup.preview_repair","status":exc.code,"detail":str(exc)}
    else:
        raise ValueError("Use ordinary repair publication; the exceptional bootstrap condition is absent")
    count = catalog()
    candidate = candidate_module()
    _, _, snapshot = candidate._context(ROOT, selected, {})
    require(candidate.digest(snapshot) == json_file(AREA / "verification.json")["live_inventory"]["combined_digest"],
            "Inventory changed after candidate qualification")
    backend = setup._backend(ROOT, shapes, payload)
    manifest = {"operation_id":OP, "kind":"exceptional_native_guard_recovery", "actor":"/root",
                "project":str(ROOT), "installed_source_digests":FROZEN,
                "authorization":"Current user authorized local integrity-checker repair, recovery of the saved transaction and completion of the study.",
                "ordinary_preview":ordinary, "software_changes":[{k:r[k] for k in ("path","sha256","expected_sha256")} for r in payload["changes"]],
                "reviewed_tests":ref(AREA / "check_candidate.py"), "checks":ref(AREA / "verification.json"),
                "publisher":ref(AREA / "recover_guard.py"), "context_baseline":candidate.digest(snapshot),
                "unaffected_context":stable_context(snapshot, selected), "catalog_count":count,
                "retained_rules":selected["contract"], "old_bootstrap":selected["bootstrap"],
                "standards_backend": {"status":backend["status"],"complete":backend["complete"]},
                "prior_setup_record":ref("control_records/project-setup.json")}
    retain(AREA / "manifest-v2.json", core.canonical_bytes(manifest))
    print(json.dumps({"status":"review_ready", "manifest":ref(AREA / "manifest-v2.json"),
                      "ordinary_preview":ordinary, "backend":manifest["standards_backend"]}))


def fresh_verify():
    manifest = json_file(AREA / "manifest-v2.json")
    old, payload, _ = shape_bundle()
    require(guard.ENGINE_SOURCE_SHA256 == NEW_ENGINE, "Fresh helper did not load the installed engine")
    selected = guard.profile(ROOT)
    require(selected["enabled"] and selected["bootstrap"]["path"] == BOOT, "New enabled bootstrap absent")
    _, _, snapshot = guard._context(ROOT, selected, {})
    require(stable_context(snapshot, old) == manifest["unaffected_context"], "Unrelated authority context changed")
    for row in payload["changes"]:
        require(digest(row["path"]) == row["sha256"], "Installed bytes differ: " + row["path"])
    # Exercise the public repair-preview owner on the actual newly pinned engine.
    row = payload["changes"][0].copy()
    row["expected_sha256"] = row["sha256"]
    repair_preview = setup.preview_repair(ROOT, operation_id=OP+"-VERIFY", changes=[row])
    return {"status":"passed", "full_context_entries":len(snapshot), "unaffected_context":stable_context(snapshot, old),
            "ordinary_repair_preview":repair_preview["preview_sha256"], "enabled":True,
            "installed":[ref(name) for name in DESTINATIONS], "study_prestate":ref(TASK+"/task.json")}


def installed_prefix(rows, observed):
    """Return the number of committed members in the prescribed write order."""
    require(len(rows) == len(observed), "Incomplete member observation")
    prefix = 0
    for index, (row, checksum) in enumerate(zip(rows, observed)):
        if checksum == row["sha256"]:
            require(index == prefix, "Out-of-order installed file")
            prefix += 1
        else:
            require(checksum == row["expected_sha256"], "Unexpected installed image")
    return prefix


def apply(grant_path):
    selected, payload, shapes = shape_bundle()
    manifest = json_file(AREA / "manifest-v2.json")
    manifest_ref = ref(AREA / "manifest-v2.json")
    grant = json_file(grant_path)
    require(grant["manifest"] == manifest_ref and manifest["publisher"] == ref(AREA / "recover_guard.py")
            and manifest["checks"] == ref(AREA / "verification.json"), "Unreviewed package or grant")
    require(grant["scope"] == [*DESTINATIONS, INTENT, RECEIPT] and grant["actor_id"] == "/root"
            and grant["actor_kind"] == "director" and grant["operation"] == OP, "Wrong repair grant")
    require(grant["technical_review"] == ref(AREA / "technical-review.json")
            and json_file(AREA / "technical-review.json")["manifest"] == manifest_ref, "Missing exact technical review")
    rows = payload["changes"]
    require(manifest["software_changes"] == [{k:r[k] for k in ("path","sha256","expected_sha256")} for r in rows],
            "Exact destination set changed")
    def authorize():
        authority.validate_native_observation(grant)
        authority.validate_director_binding(core.load_project(ROOT, validate=False), "/root")
        require(digest(AREA / "manifest-v2.json") == manifest_ref["sha256"], "Manifest changed")
        for name, expected in FROZEN.items():
            require(digest(name) == expected, "Frozen study boundary changed: " + name)
        require(manifest["reviewed_tests"] == ref(AREA / "check_candidate.py"), "Reviewed test bytes changed")
        require(manifest["prior_setup_record"] == ref("control_records/project-setup.json"), "Historical setup receipt changed")
        prefix = installed_prefix(rows, [current(row["path"]) for row in rows])
        require(current(RECEIPT) is None or prefix == len(rows), "Receipt with incomplete installation")
    with core.operation_lock(ROOT, "control_records/ontology/publication.lock"):
        authorize()
        catalog()
        backend = setup._backend(ROOT, shapes, payload)
        if current(INTENT) is None:
            require(current(RECEIPT) is None, "Orphan maintenance receipt")
            require(all(current(r["path"]) == r["expected_sha256"] for r in rows), "Unexpected prior installation")
            _, _, baseline = candidate_module()._context(ROOT, selected, {})
            require(guard.digest(baseline) == manifest["context_baseline"], "Reviewed live authority changed")
            intent = {"kind":"exceptional_native_recovery_intent","operation_id":OP,"manifest":manifest_ref,
                      "grant":grant,"preimages":[ref(AREA/"preimages/ontology_guards.py"),ref(AREA/"preimages/ontology-advanced.yaml")],
                      "study_transaction":ref("Tasks/.tmp/"+TXN+".json"),"retained_rule_check":backend["status"]}
            retain(INTENT, core.canonical_bytes(intent))
        else:
            intent = json_file(INTENT)
            require(intent["kind"] == "exceptional_native_recovery_intent" and intent["operation_id"] == OP
                    and intent["manifest"] == manifest_ref and intent["study_transaction"] == ref("Tasks/.tmp/"+TXN+".json"),
                    "Different maintenance transaction")
        for row in rows:
            authorize()
            if current(row["path"]) != row["sha256"]:
                core.atomic_write(ROOT, row["path"], row["content"].encode(), row["expected_sha256"])
            require(digest(row["path"]) == row["sha256"], "Unverified installation")
        authorize()
        result = subprocess.run([sys.executable,"-B",str(AREA/"recover_guard.py"),"verify"],cwd=ROOT,
                                capture_output=True,text=True,timeout=120)
        require(result.returncode==0, "Fresh verification failed: "+result.stderr[-1200:])
        check = json.loads(result.stdout)
        require(check["status"] == "passed" and check["study_prestate"]["sha256"] == OLD_STATE,
                "Missing fresh complete verification")
        authorize()
        receipt = {"kind":"exceptional_native_recovery_receipt","operation_id":OP,"actor":"/root",
                   "manifest":manifest_ref,"intent":ref(INTENT),"verification":check,
                   "status":"complete","prior_setup_preserved":manifest["prior_setup_record"]}
        retain(RECEIPT, core.canonical_bytes(receipt))
        print(json.dumps({"status":"complete","receipt":ref(RECEIPT),"verification":check}))


if __name__ == "__main__":
    require(Path.cwd()==ROOT and Path(__file__).resolve()==ROOT/AREA/"recover_guard.py","Incorrect project or publisher")
    mode = sys.argv[1:]
    if mode == ["prepare"]:
        prepare()
    elif mode == ["verify"]:
        print(json.dumps(fresh_verify()))
    elif len(mode)==2 and mode[0]=="apply":
        apply(mode[1])
    else:
        raise SystemExit("Use prepare, verify or apply with the current Director grant.")
