"""Five serial existing-owner events for the actually stopped RUNTIME R8 result."""
from team import *


def keep(name, value):
    path = BASE / name
    with path.open("x") as stream:
        json.dump(value, stream, indent=2); stream.write("\n")
    return ref(path)


assert state()["revision"] == 1232
work = BASE.parent / "work/G5-RUNTIME/four-module-adoption-v1"
result = json.loads((work / "result.json").read_bytes())
assert ref(work / "result.json")["sha256"] == "9982392caf6685621db6c094f34f1cd64b73efa988e85cec499a70c5da7f8b48"
inspection = ref(BASE / "runtime-four-module-adoption-r8-final-manager-inspection.json")
assert inspection["sha256"] == "90a288ff7055f6b4d666256901d4a199a0f80a7a634c53f5c326a7154d9210d6"
observed = json.loads((ROOT / inspection["path"]).read_bytes())
assert observed["mismatches"] == [] and observed["reference_count"] == 246
native_path = BASE / "runtime-four-module-adoption-r8-native-terminal-observation.json"
native = json.loads(native_path.read_bytes())
agents = native["result"]["agents"]
assert len(agents) == 1 and agents[0]["agent_name"] == "/root/migration_manager_g5/runtime_revalidation"
assert all(text in agents[0]["agent_status"]["completed"] for text in ("93411", "c82ae9", "exit 0"))
board = json.loads((BASE / "runtime-four-module-adoption-r8-manager-final-board.json").read_bytes())
snapshot = board["selected_snapshot"]
assert snapshot["sha256"] == "35ea4421d4096209bf3a14805cede7984cdf1d006bd332cb3e6df024b77cce00"
assert board["digest"]["remaining"] == 0 and len(board["digest"]["items"]) == 4
baseline = state()["orchestration"]["subtasks"]["RUNTIME"]["digest"]
assert baseline == result["baseline"]["sha256"] == "18a38e91a2bc7d53b73c4c2aede8dd3384859634b39de8c9ce43460da4801f01"
assert [row["criterion"] for row in result["criteria"]] == state()["orchestration"]["subtasks"]["RUNTIME"]["baseline"]["criteria"]
changes = [ref(work / "installed-change-manifest.json"), ref(work / "result-leaf.json")]
checks = [inspection, ref(native_path), ref(work / "final-handoff-terminal.json"), ref(work / "result.json"),
          result["adoption"], result["adoption_outer_terminal"], result["compatibility"],
          result["compatibility_outer_terminal"], result["current_applicability"],
          result["applicability_outer_terminal"], snapshot]
assert all((ROOT / row["path"]).stat().st_size <= 250000 for row in changes + checks)
criteria = [dict(criterion=row["criterion"], evidence=row["finding"] +
    " Manager inspected the exact current result and substantive evidence, checked246 selected references without mismatch and observed actual native/final-writer completion. Actual publisher complete inventory and separate four-import pre/post integrity are retained without native or whole-runtime replay. Exact material target evidence is addressed in the manager inspection; supported current verification-based assessment precedes Plan006 completion.") for row in result["criteria"]]
limitations = [
    "Current installed runtime adoption and four offline imports are verified at the runtime boundary; originating native/PDF owners retain affected qualifications and bindings.",
    "The human-authorized decimal2,000,000,000-byte native output ceiling is unchanged. The original Foundations solver's representative COMPLETE export remains pending lawful current inputs.",
    "Prepared selection pending-history strings are immutable provenance; current adoption/compatibility receipts supply actual runtime evidence externally. No old native pass is relabeled.",
    "No full6GB runtime traversal or successful provisioning/fixture/native campaign was repeated for manager bookkeeping. Actual original operation integrity remains attributable.",
    "All33 requirements,34 units,nine papers,six logical Foundations functions and original scientific claim meanings/individual unresolved obligations remain in scope.",
    "All four material notices and five exact targets are preserved in selected snapshot/current manager evidence; supported assessment will reference this actual verification before plan completion.",
    "Own support-library integrity lesson is a pending scoped proposal; no shared or global knowledge publication.",
]
events = [
    ("runtime-r8-stop", "assignment.observe", dict(assignment_id="G5-RUNTIME", receipt=native, changes=changes)),
    ("runtime-r8-artifact", "artifact.register", dict(artifact_id="G5-RUNTIME-R8-RESULT",
        assignment_id="G5-RUNTIME", source_path=str((work / "result-leaf.json").relative_to(ROOT)))),
    ("runtime-r8-snapshot", "artifact.register", dict(artifact_id="G5-RUNTIME-R8-REVIEW-SNAPSHOT",
        assignment_id="MANAGER-G5", source_path=snapshot["path"])),
    ("runtime-r8-result", "result.record", dict(result_id="G5-RESULT-RUNTIME-R8",
        assignment_id="G5-RUNTIME", acceptance_id=None, baseline=baseline, round=8,
        artifact_ids=["G5-RUNTIME-R8-RESULT"], changes=changes, checks=checks, limitations=limitations)),
    ("runtime-r8-verify", "subtask.verify", dict(subtask_id="RUNTIME", baseline=baseline, round=8,
        result_id="G5-RESULT-RUNTIME-R8", acceptance_id=None,
        artifacts=["G5-RUNTIME-R8-RESULT", "G5-RUNTIME-R8-REVIEW-SNAPSHOT"], criteria=criteria,
        inspection=[inspection, snapshot, ref(work / "result.json"), ref(work / "final-handoff-terminal.json")])),
]
receipts = []
for label, kind, data in events[2:]:
    before = state()["revision"]
    request = keep(label + "-request.json", dict(label=label, kind=kind, data=data,
        summary="Record the actual stopped four-module runtime successor and current three-criterion evidence through its original owner.",
        evidence=[inspection["path"] + " SHA256 " + inspection["sha256"],
            "Exact installed closure and all four required offline imports passed; pinned provenance, exclusions and Python preservation remain current at this runtime boundary."],
        current_summary="Runtime installed adoption and separate four-import compatibility are complete; canonical runtime verification is being recorded. Affected native/PDF/scientific owners and full33/34/nine-paper scope remain.",
        next_step="After actual integration terminal, finish supported current material assessment, complete original006 plan tracking and activate original007 for the same originating native owner."))
    process = subprocess.run([PYTHON, "-B", "-u", str(BASE / "native_reader_event.py"), request["path"]],
                             capture_output=True, text=True)
    receipt = keep(label + "-wrapper-return.json", dict(returncode=process.returncode, stdout=process.stdout,
        stderr=process.stderr, revision_before=before, revision_after=state()["revision"]))
    print(json.dumps(dict(event=kind, returncode=process.returncode, revision=state()["revision"], receipt=receipt)), flush=True)
    assert process.returncode == 0, receipt
    assert state()["revision"] == before + 1
    receipts.append(receipt)
print(json.dumps(dict(status="verified_runtime_round8", revision=state()["revision"], receipts=receipts)), flush=True)
