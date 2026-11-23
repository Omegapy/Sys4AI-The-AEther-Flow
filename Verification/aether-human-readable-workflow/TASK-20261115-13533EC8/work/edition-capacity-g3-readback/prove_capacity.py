"""Reopen the installed, admitted Task readers and exactly bound fixture evidence."""

import json
import stat
import sys
import time
from hashlib import sha256
from inspect import signature
from pathlib import Path

ROOT = Path.cwd()
sys.path[:0] = [str(ROOT / ".agents/skills/collaborate/scripts"), str(ROOT / "tools/physics")]

from collaboration_store import CollaborationError, read_bytes, reference
from collaboration_task import Context, task_read_limit
from edition_review import _Ledger
from source_records import RecordError, admitted_scope

TASK = "TASK-20261115-13533EC8"
EXECUTION = "EXEC-20261115-1065D00E-R2"
ASSIGNMENT = "edition-capacity-g3-readback"
ACTOR = "/root/human_readable_manager_g3/edition_capacity_g3_readback"
SUBTASK = "EDITION-CAPACITY-LAYOUT-LIMIT-STAGE"
RETAINED_SUBTASK = "FAMILY-LAYOUT-STANDALONE-QUALIFIED"
TASK_DIR = Path("Tasks/Task-ther-flow-human-readable-research-workflow-plan-20261115-106-2026-11-15--13533EC8")
TASK_PATH = (TASK_DIR / "task.json").as_posix()
BASELINE = "6b546c96976514e065481d72a6a387cf4ebb898625d2af2bf4210abfecffed62"
BOARD = {
    "path": (TASK_DIR / "artifacts/orchestration" / f"{SUBTASK}-board-g3.json").as_posix(),
    "sha256": "84ee5a41ae47d9ed42bae7818ba68da48bb09040c1b731cc15ee1c3007df4f0b",
}
AREA = Path("Verification/aether-human-readable-workflow") / TASK
HANDOFF = AREA / "director/manager-model-handoff-r1395/g3-live-cutover"
WORK = AREA / "work" / ASSIGNMENT
HISTORICAL = AREA / "work/edition-layout-capacity-limit-stager"
LIMITS = {
    "state_bytes": 11_000_000,
    "intent_bytes": 11_350_000,
    "ordinary_task_bytes": 1_000_000,
    "evidence_bytes": 250_000,
}
APPROVAL = {
    "path": (HANDOFF / "g3-retained-reader-adopted.json").as_posix(),
    "sha256": "29cd2dd85d859fc422eab1f4c57ee292f6e00bf5765550b097c79070b7447cc4",
}
DIRECTOR_CHECK = {
    "path": (HANDOFF / "g3-retained-reader-live-check-r1404.json").as_posix(),
    "sha256": "03b9de158e78bd98d303150fc29e2a6f5eb3426e961067415bfe9acdf1d94b8d",
}
BINDING = {
    "task_path": TASK_PATH, "assignment": ASSIGNMENT, "actor": ACTOR,
    "execution": EXECUTION, "generation": 3,
}


def scoped_ref(ctx, item):
    assert ctx.scope(item["path"]), item["path"]
    return reference(ROOT, item)


def refusal(call, expected, error_type):
    try:
        call()
    except error_type as exc:
        observed = getattr(exc, "code", str(exc))
        assert observed == expected, (observed, expected)
        return observed
    raise AssertionError(f"Owner unexpectedly admitted control {expected}")


def historical_proof(ctx, baseline):
    result_ref = next(item for item in baseline["inputs"]
                      if item["path"] == (HISTORICAL / "result.json").as_posix())
    result = json.loads(scoped_ref(ctx, result_ref))
    original = ctx.o["assignments"][result["assignment"]]
    assert result["task"] == TASK
    assert (result["generation"], result["baseline"], result["round"]) == (
        original["generation"], original["baseline"], original["round"])
    assert original["subtask_id"] == SUBTASK and original["state"] == "revoked"
    assert original["native_id"] == "/root/human_readable_manager_g2/edition_layout_capacity_limit_stager"
    assert original["native_receipt"]["result"]["task_name"] == original["native_id"]
    assert result_ref in original["observations"][-1]["changes"]
    exact = {
        Path(item["path"]).name: item for item in result["checks"]
        if Path(item["path"]).parent == HISTORICAL
        and Path(item["path"]).name in ("staged-adoption.json", "owner-run01.json")
    }
    assert len(exact) == 2
    staged = json.loads(scoped_ref(ctx, exact["staged-adoption.json"]))
    run = json.loads(scoped_ref(ctx, exact["owner-run01.json"]))
    assert run["status"] == "isolated_owner_checks_passed"
    assert run["native_observations"] == "Synthetic fixture only."
    assert run["boundary"]["known_live_task_open_denied"] is True
    assert staged["limits"] == run["capacity"]["limits"] == {**LIMITS, "app_raw_result_bytes": 2_000_000}
    assert staged["task_snapshot"] == run["fixture_task"]
    assert staged["bound_budget"]["selected"] in baseline["inputs"]
    assert len(staged["postimages"]) == 6
    for target, fingerprint in staged["postimages"].items():
        assert {"path": (HISTORICAL / "postimages" / target).as_posix(),
                "sha256": fingerprint["sha256"]} in result["changes"]
    assert len(staged["verified_lineage"]) == 6
    assert set(staged["verified_lineage"]) == set(run["continuity"]["dependency_versions"])
    for sid, lineage in staged["verified_lineage"].items():
        assert lineage["verification_sha256"] == run["continuity"]["dependency_versions"][sid]
    assert len(run["continuity"]["active_and_completed_proof"]["originals"]) == 5
    assert len(run["retained_admissions"]) == len(staged["retained_admissions"]) == 9
    assert len(run["negative_controls"]) == 60
    recovery = run["recovery"]
    assert recovery["exact_state_bytes"] == LIMITS["state_bytes"]
    assert recovery["exact_intent_bytes"] == LIMITS["intent_bytes"]
    for field, code in {
        "state_read_plus_one": "JSON_TOO_LARGE", "intent_read_plus_one": "JSON_TOO_LARGE",
        "state_write_plus_one": "ORCH_STATE_LIMIT", "intent_write_plus_one": "ORCH_INTENT_LIMIT",
    }.items():
        assert recovery[field]["code"] == code
    assert run["capacity"]["refusals"]["direct_evidence_plus_one"]["code"] == "ORCH_FILE"
    combined = recovery["combined"]
    assert combined["intent_bytes"] == 11_338_441 and combined["state_bytes"] == 10_996_757
    assert combined["intent_bytes"] - combined["state_bytes"] == combined["intent_overhead"] == 341_684
    assert combined["embedded_artifact_bytes"] == 249_000
    assert combined["recovery_status"] == "transaction_reconciled"
    assert combined["recovery_retry"] == "already_reconciled"
    assert combined["published_state"] == run["recovered_state"]
    for raw, fingerprint in staged["preserved_capacity_assets"].items():
        data = scoped_ref(ctx, {"path": raw, "sha256": fingerprint["sha256"]})
        assert len(data) == fingerprint["bytes"]
        assert stat.S_IMODE((ROOT / raw).stat().st_mode) == fingerprint["mode"]
    assert ctx.scope(staged["expected_absent"]) and not (ROOT / staged["expected_absent"]).exists()
    return {
        "original_boundaries": [recovery["exact_state_bytes"], recovery["exact_intent_bytes"]],
        "combined_recovered": [combined["state_bytes"], combined["intent_bytes"], combined["embedded_artifact_bytes"]],
        "recovery_retry": combined["recovery_retry"],
        "historical_negative_count": 60, "historical_admissions": 9,
        "historical_original_lineages_and_delivery_adapter": len(staged["verified_lineage"]),
        "scoped_policy_predecessors_rehashed": len(staged["preserved_capacity_assets"]),
        "historical_refs": [result_ref, *exact.values()],
        "native_observations": run["native_observations"],
    }


def live_proof(ctx, baseline):
    owner = ctx.owner
    policy = owner.capacity_policy(ctx.folder)
    assert ctx.profile == "current"
    assert ctx.o["writer"] == "/root/human_readable_manager_g3"
    assert ctx.task["status"] == "open" and ctx.o["stage"] == "active" and ctx.o["generation"] == 3
    assert ctx.a["state"] == "active" and ctx.a["baseline"] == BASELINE and ctx.a["round"] == 2
    assert ctx.a["fit"]["writes"] == baseline["writes"] == [WORK.as_posix()]
    assert ctx.a["role_reads"]["agents_sha256"] == "8805e75917354bc6b0c5a034f340bd95d10b446b4d71fb4cfad90b1589c404d1"
    assert ctx.a["role_reads"]["role_sha256"] == "6ee3620b8d3f1eba006d11aca44f1f2f672263cf247711031d1c78806d066547"
    assert owner.state_capacity(ctx.task, ctx.folder) == task_read_limit(owner, ctx.folder) == LIMITS["state_bytes"]
    assert policy["intent_max_bytes"] == LIMITS["intent_bytes"]
    assert owner.MAX_JSON_BYTES == owner.MAX_PAYLOAD_BYTES == LIMITS["ordinary_task_bytes"]
    assert signature(read_bytes).parameters["limit"].default == LIMITS["evidence_bytes"]
    assert admitted_scope(BINDING) == ROOT / WORK
    adopted = json.loads(scoped_ref(ctx, APPROVAL))
    director = json.loads(scoped_ref(ctx, DIRECTOR_CHECK))
    assert director["related_adoption"] == APPROVAL and adopted["adopted"] == director["live_active_adapter"]
    assert adopted["static_owner_profile"] == "current" and adopted["static_status"] == "enabled"
    scoped_ref(ctx, adopted["adopted"])
    protected = [raw for raw in adopted["protected_inventory"] if ctx.scope(raw)]
    for raw in protected:
        scoped_ref(ctx, {"path": raw, "sha256": adopted["protected_inventory"][raw]})
    freeze_ref = next(item for item in baseline["inputs"] if item["path"].endswith("/predecessor-freeze.json"))
    freeze = json.loads(scoped_ref(ctx, freeze_ref))
    selected = owner.retained_task_verifications(ctx.task, ctx.folder)
    assert selected[0]["revision"] == freeze["active_predecessor"]["revision"] == 1386
    assert set(selected[1]) == set(freeze["verified_subtasks"]) and len(selected[1]) == 88
    ledger = _Ledger(BINDING)
    assert sha256(ledger.raw).hexdigest() == ctx.task_sha256, "Canonical Task advanced between bound reads"
    start = time.monotonic()
    layout = ledger.state("verified_current", RETAINED_SUBTASK, ledger.task, ROOT, ledger.folder)
    assert layout == ctx.o["subtasks"][RETAINED_SUBTASK]["verified"][-1]
    assert layout["result_id"] == director["physics_ledger"]["result_id"]
    physics_seconds = round(time.monotonic() - start, 2)
    previous = ctx.o["assignments"]["edition-layout-capacity-limit-stager"]
    wrong_folder = ctx.folder.with_name("unselected-capacity-folder-control")
    controls = {
        "wrong_task": refusal(
            lambda: owner.state_capacity({**ctx.task, "task_id": "TASK-20261115-FFFFFFFF"}, ctx.folder),
            "TASK_CAPACITY_ANCESTRY", owner.TaskError),
        "ordinary_unselected_folder_bytes": owner.state_capacity(ctx.task, wrong_folder),
        "oversized_generic_live_evidence": refusal(
            lambda: ctx.orch.evidence({"path": TASK_PATH, "sha256": ctx.task_sha256}, ROOT),
            "ORCH_FILE", ctx.orch.OrchestrationError),
        "revoked_producer": refusal(
            lambda: ctx.call("producer", previous["assignment_id"]), "COLLAB_GATE", CollaborationError),
        "historical_physics_member": refusal(
            lambda: ledger.member({**BINDING, "generation": 2, "assignment": previous["assignment_id"],
                                  "actor": previous["native_id"]}), "edition_review_execution", RecordError),
        "protected_canonical_write_scope": refusal(
            lambda: ctx.writable(TASK_PATH), "COLLAB_SCOPE", CollaborationError),
    }
    assert controls["ordinary_unselected_folder_bytes"] == LIMITS["ordinary_task_bytes"]
    ledger.unchanged()
    return {
        "task_revision": ctx.task["revision"], "task_sha256": ctx.task_sha256,
        "native_actor": ctx.a["native_id"], "generation": ctx.o["generation"],
        "limits": LIMITS, "selected_retained_subtasks": len(selected[1]),
        "original_results_retained": sum(
            ctx.o["assignments"][item["assignment_id"]]["generation"] == 2 for item in ctx.o["results"].values()),
        "collaboration_profile": ctx.profile, "physics_retained_result": layout["result_id"],
        "physics_retained_baseline": layout["baseline"], "physics_read_seconds": physics_seconds,
        "current_scope": WORK.as_posix(), "controls": controls,
        "directly_checked_adoption_protection": protected,
        "director_protected_inventory_recorded_paths": len(adopted["protected_inventory"]),
        "adoption_refs": [APPROVAL, DIRECTOR_CHECK],
    }


def main():
    ctx = Context(ROOT, TASK_PATH, ASSIGNMENT, ACTOR, EXECUTION, 3, BOARD)
    raw = TASK_DIR / "artifacts/orchestration" / f"baseline_{BASELINE}.json"
    baseline = json.loads(scoped_ref(ctx, {"path": raw.as_posix(), "sha256": BASELINE}))
    for item in baseline["inputs"]:
        scoped_ref(ctx, item)
    historical = historical_proof(ctx, baseline)
    print(json.dumps({"historical": historical}, sort_keys=True), flush=True)
    live = live_proof(ctx, baseline)
    assert live["original_results_retained"] == 112
    print(json.dumps({"live": live}, sort_keys=True), flush=True)


if __name__ == "__main__":
    main()
