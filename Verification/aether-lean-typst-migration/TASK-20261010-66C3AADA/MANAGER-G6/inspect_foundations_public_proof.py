"""Inspect the actual stopped r1693 Foundations public proof return."""

from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import subprocess

from task_operations import MANAGER, ROOT, TASK, encoded, keep, read, ref, state


def load(reference):
    return json.loads(read(reference))


def log_rows(thread):
    folder = Path("/Users/alex.omegapy/.codex/sessions/2026/11/11")
    path, = folder.glob(f"*-{thread}.jsonl")
    with path.open("rb") as stream:
        offset = max(0, path.stat().st_size - (3 << 20))
        stream.seek(offset)
        if offset:
            stream.readline()
        for raw in stream:
            yield json.loads(raw), hashlib.sha256(raw).hexdigest()


def main():
    task = state()
    task_ref = ref(TASK)
    assert task["revision"] == 1693 and task["orchestration"]["stage"] == "active"
    work = MANAGER.parent / "work/G6-FOUNDATIONS-IMPL/public-proof-r1693"
    handoff_ref = ref(work / "PUBLIC-PROOF-HANDOFF.json")
    assert handoff_ref["sha256"] == "d92f1417457bd14a3992e65fd63a6459d63bcce4534d0dc2bb32705aef5271a3"
    handoff = load(handoff_ref)
    final = load(handoff["evidence"])
    release = load(handoff["release"])
    assert final["task"] == handoff["task"] == release["task"] == task_ref
    assert handoff["scope"] == final["current_scope"] == {
        "all_plan_requirements": 33, "all_plan_units": 34, "home_owner_claims": 41,
        "open_owner_duties": 21, "original_plan_unit": "TASK-015", "papers": 9, "selected_claims": 63,
    }
    assert handoff["binding"] == release["binding"] == final["binding"]
    assert final["operation_attempt_count"] == 6 and final["new_native_compile_export_replay_calls"] == 0
    assert handoff["canonical_state_operation_count"] == final["canonical_source_edits"] == 0
    assert final["current_exact_public_evidence_counts"] == handoff["current_exact_public_evidence_counts"] == {
        "decomposition_theorems": 0, "logic_definition_statements": 4, "logic_theorems": 8,
    }
    sources = handoff["current_sources_preserved"]
    assert final["current_sources_preserved"] == sources == release["current_source_preimages"]
    for source in sources:
        read(source)
    assert handoff["preserved_historical_decomposition_refusal"] == final["retained_historical_decomposition_refusal"]
    read(handoff["preserved_historical_decomposition_refusal"])
    duties = final["remaining_individual_duties"]
    assert duties["original_ids"] == list(load(duties["exact_source"])["duties"])
    assert len(duties["original_ids"]) == 21 and set(duties["affected_dispositions"]) == {"OB-F10", "OB-G11"}

    limits = release["limits"]
    operations = final["operations"]
    assert limits == final["limits"]
    assert set(operations) == {"logic-theorems", "decomposition-theorems", *(f"definition-{i}" for i in range(1, 5))}
    pids = set()
    definitions = {}
    logic_ref = ref(MANAGER / "foundations-logic-public-proof-inspection-r1693.json")
    for key, row in operations.items():
        assert row["public_call_started"] and row["peak_rss_bytes"] <= limits["memory_bytes"]
        terminal = load(row["terminal"])
        assert terminal["operation"] == key and terminal["child_joined"]
        assert not terminal["subsequent_process_group_lookup"]["members"]
        assert terminal["diagnostics_within_bound"] and terminal["diagnostic_bytes"] <= limits["diagnostic_bytes"]
        assert terminal["diagnostic_bytes"] == len(read(terminal["stdout"])) + len(read(terminal["stderr"]))
        assert terminal["child_pid"] == load(terminal["launch"])["child_pid"]
        pids.update([terminal["child_pid"], terminal["supervisor_pid"]])
        if key == "decomposition-theorems":
            failure = load(row["failure"])
            assert row["failure"] == terminal["failure"] and terminal["result"] is None
            assert row["observed_exit_code"] == terminal["observed_exit_code"] == 1 and terminal["deadline_expired"]
            assert failure["actual_public_return_before_failure"] is None
            assert failure["detail"] == "wall limit of 300 seconds" and failure["phase"] == "actual_public_call"
            assert failure["retained_unaccepted_attempt"] == row["retained_unaccepted_attempt"]
            assert "in _compare_environment" in failure["traceback"] and "in __getitem__" in failure["traceback"]
            read(row["retained_unaccepted_attempt"])
            continue
        result = load(row["result"])
        assert terminal["result"] == row["result"] and terminal["observed_exit_code"] == 0
        assert not terminal["deadline_expired"] and 0 < result["seconds"] <= terminal["elapsed_seconds"] < limits["total_seconds"]
        assert result["actual_return"] == row["actual_return"] and result["public_call_count"] == 1 and result["new_native_calls"] == 0
        packet = load(result["packet"])
        assert packet["release"] == handoff["release"]
        if key == "logic-theorems":
            logic = load(logic_ref)
            assert logic["result"] == row["result"] and logic["originating_public_check"] == row["actual_return"]
            assert packet["entry_point"] == "formal_check.publish_check"
            continue
        returned = row["actual_return"]
        assert packet["entry_point"] == "formal_check.validate_statement"
        assert returned["status"] == "current" and returned["proof"] == "unverified"
        locator = returned["statement"]
        assert locator == load(packet["input"]) and locator["declaration_kind"] == "definition"
        assert locator["source"] == sources[0]
        assert locator["target"]["sha256"] == "7a350043bf9c10d71e4c5fc1ec662b12cb9d292b8228f481a9d3eb4a940a1c78"
        read(locator["export"])
        read(locator["target"])
        definitions[locator["declaration"]] = row["result"]
    assert sorted(name.rsplit(".", 1)[-1] for name in definitions) == ["Compatible", "Counterexample", "Entails", "Obstruction"]

    writer_ref = handoff["final_handoff_writer_terminal"]
    writer = load(writer_ref)
    assert writer_ref["sha256"] == "72c518ce1c4a0a3a8b6d66057f0dad092152edb3f1a83243c7403a7680063be8"
    assert writer["observed_wait_exit"] == 0 and not writer["actual_stderr"]
    assert json.loads(writer["actual_stdout"]) == handoff["evidence"]
    pids.update([writer["writer_pid"], handoff["final_seal_writer_pid"], handoff["remaining_operation_batch_stopped"]["pid"]])
    assert all(subprocess.run(["ps", "-p", str(pid)], capture_output=True).returncode == 1 for pid in pids)
    assert final["collaboration"]["before_final_handoff"] == handoff["final_collaboration"]
    assert final["collaboration"]["early"] == release["early_collaboration_checkpoints"]
    for checkpoint in ("before_candidate_revision", "before_final_handoff"):
        checkpoint = final["collaboration"][checkpoint]
        assert checkpoint["visible_items"] == 0 and not checkpoint["content_read"]
        for terminal in checkpoint["terminals"]:
            output = load(terminal)
            assert output["exit"] == 0 and output["task"] == task_ref and output["policy"] == release["policy"]
            assert json.loads(output["stdout"])["total"] == 0

    native = handoff["native"]
    native_terminal = None
    for row, digest in log_rows(native["thread_id"]):
        payload = row["payload"]
        item = payload.get("item", {})
        if (row["type"] == "event_msg" and payload.get("turn_id") == native["turn_id"]
                and payload.get("type") == "item_completed" and item.get("type") == "CommandExecution"
                and handoff_ref["sha256"] in item.get("aggregated_output", "")):
            assert item["exit_code"] == 0 and item["status"] == "completed"
            native_terminal = {**{key: item[key] for key in ("id", "process_id", "status", "exit_code", "duration")},
                               "event_sha256": digest, "turn_id": native["turn_id"]}
    assert native_terminal
    call_id = "call_9fd622bd19a64f549a9a69f0a13da055"
    for row, digest in log_rows("01a1cbbd-d550-7bb3-ba1d-9a705137b449"):
        payload = row["payload"]
        if row["type"] == "response_item" and payload.get("type") == "function_call_output" and payload.get("call_id") == call_id:
            assert digest == "7bc5b8f66e1087940a6e1ff252fb3e686d9048f07b62e7cf0aa951da73a12be2"
            roster = json.loads(payload["output"])
            break
    else:
        raise AssertionError("The observed native completion receipt is missing.")
    agents = roster["agents"]
    assert len(agents) == 1 and agents[0]["agent_name"] == native["native_id"]
    assert set(agents[0]["agent_status"]) == {"completed"}
    receipt = {"kind": "status", "tool": "collaboration.list_agents", "native_id": native["native_id"], "result": roster}
    prior_board = load(ref(MANAGER / "foundations-public-proof-manager-board-r1693.json"))
    argv = load(prior_board["process"])["argv"]
    proc = subprocess.run(argv, cwd=ROOT, capture_output=True, text=True, timeout=30)
    assert proc.returncode == 0 and json.loads(proc.stdout) == prior_board["eligible_complete"]
    assert ref(TASK) == task_ref
    observation = keep("foundations-public-proof-native-stop-r1693.json", encoded({
        "actual_native_receipt": receipt, "native_log_event_sha256": digest, "source_call_id": call_id,
        "native_thread": native["thread_id"], "native_turn": native["turn_id"],
        "actual_final_command_terminal": native_terminal, "attributable_final_writer": writer_ref,
        "all_owned_writer_and_process_ids_stopped": sorted(pids), "writes_stopped": True,
    }))
    board = keep("foundations-public-proof-final-manager-board-r1693.json", encoded({
        "task": task_ref, "policy": release["policy"], "argv": argv, "exit": proc.returncode,
        "stdout": proc.stdout, "stderr": proc.stderr, "material_threads": 0,
        "observed_at": datetime.now(timezone.utc).isoformat(),
    }))
    inspection = keep("foundations-public-proof-final-manager-inspection-r1693.json", encoded({
        "status": "inspected_exact_current_scoped_public_proof_results_and_timeout",
        "task": task_ref, "handoff": handoff_ref, "all_six_outcomes": handoff["evidence"],
        "current_logic_theorem_proof": logic_ref, "separate_current_logic_definition_statements": definitions,
        "decomposition_public_refusal": operations["decomposition-theorems"]["failure"],
        "observed_source_preimages": sources, "native_stop": observation, "manager_board": board,
        "original_scope": handoff["scope"], "individual_duties_retained": duties["original_ids"],
    }))
    print(json.dumps({"inspection": inspection, "stop": observation, "board": board}))


if __name__ == "__main__":
    main()
