"""Reconcile the stopped current runtime result without replaying its operations."""
from team import *
from pathlib import Path

work = BASE.parent / "work/G5-RUNTIME/four-module-adoption-v1"
read = lambda path: json.loads(Path(path).read_bytes())
current = state()
orchestration = current["orchestration"]
assignment = orchestration["assignments"]["G5-RUNTIME"]
subtask = orchestration["subtasks"]["RUNTIME"]
assert current["revision"] == 1230 and orchestration["writer"] == "/root/migration_manager_g5"
assert assignment["state"] == "active" and assignment["round"] == subtask["round"] == 8
result = read(work / "result.json")
leaf = read(work / "result-leaf.json")
terminal = read(work / "final-handoff-terminal.json")
assert ref(work / "result.json")["sha256"] == "9982392caf6685621db6c094f34f1cd64b73efa988e85cec499a70c5da7f8b48"
assert ref(work / "result-leaf.json")["sha256"] == "30d9a8c5148a1f6854fc1b40aae96f442e20a58c110b395d1f55fbf8bad11315"
assert ref(work / "final-handoff-terminal.json")["sha256"] == "77173726484edb4b52f493e01e0296a60abcbd1d3c86af79b5371a389db49d7c"
assert result["baseline"]["sha256"] == assignment["baseline"] == subtask["digest"]
assert [row["criterion"] for row in result["criteria"]] == subtask["baseline"]["criteria"]
assert len(result["criteria"]) == 3
assert all(row["status"] == "satisfied_at_current_runtime_owner_scope" for row in result["criteria"])
assert result["native_id"] == assignment["native_id"] == "/root/migration_manager_g5/runtime_revalidation"
native = read(BASE / "runtime-four-module-adoption-r8-native-terminal-observation.json")
agents = native["result"]["agents"]
assert len(agents) == 1 and agents[0]["agent_name"] == assignment["native_id"]
final = agents[0]["agent_status"]["completed"]
assert all(text in final for text in ("93411", "c82ae9", "exit 0",
                                     ref(work / "result.json")["sha256"], ref(work / "final-handoff-terminal.json")["sha256"]))
assert terminal["all_released_operation_children_joined_and_groups_empty"]
assert terminal["no_live_owned_helper_or_session_known"] and not terminal["further_native_or_installed_work"]
packaging = terminal["actual_final_packaging_and_checkpoint_returns"]
assert packaging["terminal"]["exit_code"] == packaging["result_writer"]["exit_code"] == 0
assert "session_id" not in packaging["terminal"]
assert json.loads(packaging["terminal"]["output"])["leaf"] == terminal["leaf"]
assert leaf["result"] == terminal["result"]
applicability = read(ROOT / result["current_applicability"]["path"])
admission = read(ROOT / applicability["current_public_admission"]["path"])
assert applicability["task_revision"] == admission["task_revision"] == 1230
assert applicability["current_input_issues"] == []
assert admission["raw_copy_is_admission"] is False and admission["provider_profile"] == "current"
assert (ROOT / admission["actual_public_snapshot"]["path"]).read_bytes() == (TASKDIR / "task.json").read_bytes()
assert (ROOT / admission["raw_integrity_copy"]["path"]).read_bytes() == (TASKDIR / "task.json").read_bytes()
selected = [{k: row[k] for k in ("path", "sha256")} for row in applicability["selected_inputs_preserved"]]
assert selected == assignment["context"]
assert applicability["python_input_count"] == len(applicability["python_inputs_preserved"]) == 10
assert applicability["native_output_ceiling_preserved"] == 2000000000
adoption = read(ROOT / result["adoption"]["path"])
compatibility = read(ROOT / result["compatibility"]["path"])
assert adoption["passed"] and adoption["coherent_publisher_commit"]
assert compatibility["passed_expected_operation"] and compatibility["input_hashes_preserved"]
assert compatibility["exit_code"] == 0 and compatibility["wait_joined"]
assert compatibility["remaining_before_cleanup"] == compatibility["remaining_after_cleanup"] == []
assert compatibility["cleanup_and_integrity_errors"] == [] and compatibility["cause"] is None
assert compatibility["diagnostics_complete"] and compatibility["formal_or_qualification_evidence"] is False
compat_manifest = read(work / "offline-compatibility-manifest.json")
assert compatibility["manifest_sha256"] == ref(work / "offline-compatibility-manifest.json")["sha256"]
assert compatibility["limits"] == compat_manifest["operations"][0]["limits"]
assert compatibility["argv"] == ["/usr/bin/sandbox-exec", "-f", compat_manifest["operations"][0]["policy"]["path"], *compat_manifest["operations"][0]["argv"]]
for name in ("adoption_outer_terminal", "compatibility_outer_terminal"):
    value = read(ROOT / result[name]["path"])
    assert value["terminal"]["exit_code"] == value["actual_outer_exit"] == 0
    assert "session_id" not in value["terminal"]
    observed = json.loads(value["terminal"]["output"])
    assert observed["passed"]
    if name == "adoption_outer_terminal":
        assert value["terminal"] == value["waits"][-1]
        assert observed["observation"]["sha256"] == result["adoption"]["sha256"]
    else:
        assert observed["sha256"] == result["compatibility"]["sha256"]
        assert (ROOT / value["stdout"]["path"]).read_bytes() == (ROOT / value["stderr"]["path"]).read_bytes() == b""
checks = read(work / "final-handoff-checkpoints.json")
assert checks["coverage"]["remaining"] == 0 and checks["coverage"]["total"] == 4
assert checks["coverage"]["inbound_new_material_objection"] is False
assert checks["all_subprocesses_terminal"]
for item in [checks["final_digest"], checks["pending"], *checks["earlier_checkpoints"].values()]:
    value = read(ROOT / item["path"])
    assert value["returncode"] == 0 and value["stderr"] == ""
    if "communicate_joined" in value:
        assert value["communicate_joined"] is True and value["terminal_observed"] is True
    else:
        assert value["joined"] is True
    if "timed_out" in value:
        assert value["timed_out"] is False
    payload = json.loads(value["stdout"])
    if "remaining" in payload:
        assert payload["remaining"] == 0
assert len(checks["pending_summary"]["requests"]) == 1
assert checks["pending_summary"]["requests"][0]["message_id"] == "G5-RUNTIME.runtime_r8_complete_handoff"
board = read(BASE / "runtime-four-module-adoption-r8-manager-final-board.json")
assert board["digest"]["remaining"] == 0 and len(board["digest"]["items"]) == 4
changes = read(ROOT / result["installed_changes"]["path"])
data = read(ROOT / changes["data"]["path"])
assert changes["record_additions"] == [dict(path=row["destination"], sha256=row["sha256"], bytes=row["bytes"],
    publication_kind=row["publication_kind"]) for row in data["record_additions"]]
assert changes["new_directories"] == data["new_directories"]
assert changes["cache_additions"]["count"] == len(data["cache_additions"]) == 4410
assert changes["full_observed_inventory"]["count"] == 72319
assert changes["full_observed_inventory"]["all_prior_files_preserved"] == 67909
assert changes["preserved_original_traces"] == 74
refs = {}


def collect(value):
    if isinstance(value, dict):
        if isinstance(value.get("path"), str) and isinstance(value.get("sha256"), str) and len(value["sha256"]) == 64:
            refs[(value["path"], value["sha256"])] = value
        for nested in value.values():
            collect(nested)
    elif isinstance(value, list):
        for nested in value:
            collect(nested)


for value in (result, leaf, terminal, applicability, admission, changes, checks,
              read(ROOT / result["large_data"]["path"]), read(ROOT / result["learning_proposals"]["path"]), board):
    collect(value)
for name in ("runtime-four-module-adoption-r8-apply-inspection.json",
             "runtime-four-module-adoption-r8-installed-inspection.json",
             "runtime-four-module-adoption-r8-compatibility-inspection.json",
             "runtime-four-module-adoption-r8-native-terminal-observation.json"):
    collect(ref(BASE / name))
verified = []
for (name, digest), item in sorted(refs.items()):
    path = Path(name)
    path = path if path.is_absolute() else ROOT / path
    actual = hashlib.sha256()
    size = 0
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1048576), b""):
            actual.update(block); size += len(block)
    assert actual.hexdigest() == digest, name
    assert "bytes" not in item or item["bytes"] == size
    verified.append(dict(path=name, sha256=digest, bytes=size))
assert ref(ROOT / "tools/runtime/runtime-inputs.json")["sha256"] == "39d7482c429e466205c304f5e1e9e99b9315d87d6cabe4b390bd156bbf8daf1c"
assert ref(ROOT / "tools/physics/run_confined.py")["sha256"] == "e720f6208c94694c849551772ace5b7cfdf476b65e247a3ae82c007e64d063fe"
assert state()["revision"] == 1230
dispositions = []
for item in board["digest"]["items"]:
    message = item["message"]
    for target in message["targets"]:
        dispositions.append(dict(message_id=message["message_id"], source=item["source"], target=target,
            disposition="evidence_addressed_pending_current_canonical_verification_assessment",
            owner="MANAGER-G5", evidence=[ref(work / "result.json"), ref(work / "installed-change-manifest.json"),
                ref(BASE / "runtime-four-module-adoption-r8-installed-inspection.json"), result["compatibility"]],
            reason="Exact staged/adoption/compatibility/final target remains preserved and is supported by actual installed result, separate four-import success and the original three criteria. Supported canonical verification-based assessment follows current result registration before Plan006 completion; no communication receipt substitutes for it."))
report = dict(status="passed_current_runtime_three_criteria_pending_canonical_registration",
    task_revision=1230, result=ref(work / "result.json"), leaf=ref(work / "result-leaf.json"),
    terminal=ref(work / "final-handoff-terminal.json"),
    native_observation=ref(BASE / "runtime-four-module-adoption-r8-native-terminal-observation.json"),
    current_applicability=result["current_applicability"], criteria=result["criteria"],
    selected_snapshot=board["selected_snapshot"], material_target_dispositions=dispositions,
    references=verified, reference_count=len(verified), reference_bytes=sum(row["bytes"] for row in verified), mismatches=[],
    actual_terminals=dict(apply="18509 /006947 exit0", compatibility="31798 /807b69 exit0",
        applicability="70479 /f4e813 exit0", result="93286 /fbfdbb exit0",
        checkpoint="20916 /c88907 exit0", final_writer="93411 /c82ae9 exit0 in actual completed native receipt"),
    substantive_reads=["a970f4 full result", "860d73 all nonarray applicability fields",
        "f63836 full remaining substantive provenance/Python/tool/declaration fields and report; exact change arrays programmatically compared",
        "d7fe84 full final admission and operational/applicability terminals",
        "dd5d82 full leaf/checkpoint/notice", "5970f1 full final terminal receipt", "022cf7 full learning/large-data bindings"],
    limitations=["No full installed6GB traversal, native/proof or qualification replay. Actual publisher complete inventory and actual compatibility pre/post input checks remain attributable.",
        "Selected official-source and version history are preserved exact current bindings, not new version executions or a new release search.",
        "All three runtime criteria are supported within this owner scope; canonical verification and current material assessment remain the next serial manager steps.",
        "Affected native/PDF/target/scientific renewals, original solver COMPLETE export, all33requirements/34units/ninepapers remain.",
        "One evidence-backed support-library integrity lesson remains an own-scope proposal for the existing later completion workflow; no shared/global memory publication."])
path = BASE / "runtime-four-module-adoption-r8-final-manager-inspection.json"
with path.open("x") as stream:
    json.dump(report, stream, indent=2); stream.write("\n")
assert path.stat().st_size < 250000
print(json.dumps(dict(inspection=ref(path), references=len(verified), bytes=report["reference_bytes"],
                      material_targets=len(dispositions), canonical_mutations=0)), flush=True)
