"""Conditional original006 completion after genuine current RUNTIME R8 verification."""
from team import *
from track_progress import CMD, PLAN, AUTH
import argparse
import time


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--task-revision", required=True, type=int)
    parser.add_argument("--inspection-path", required=True)
    parser.add_argument("--inspection-sha256", required=True)
    parser.add_argument("--result-id", required=True)
    parser.add_argument("--artifact-id", required=True)
    parser.add_argument("--artifact-sha256", required=True)
    parser.add_argument("--assessment-path", required=True)
    parser.add_argument("--assessment-sha256", required=True)
    args = parser.parse_args()
    current = state()
    orchestration = current["orchestration"]
    assert current["revision"] == args.task_revision
    assert current["status"] == "open" and orchestration["stage"] == "active"
    assert orchestration["writer"] == "/root/migration_manager_g5"
    assert orchestration["generation"] == 5
    assignment = orchestration["assignments"]["G5-RUNTIME"]
    assert assignment["state"] == "completed" and assignment["round"] == 8
    assert assignment["native_id"] == "/root/migration_manager_g5/runtime_revalidation"
    subtask = orchestration["subtasks"]["RUNTIME"]
    assert subtask["round"] == 8
    sys.path.insert(0, str(ROOT / ".agents/skills/agent-task/scripts"))
    import orchestration_state as owner
    verified = owner.verified_current(orchestration, "RUNTIME", current, ROOT, TASKDIR)
    assert verified["round"] == 8 and verified["baseline"] == subtask["digest"]
    assert verified["result_id"] == args.result_id
    result = orchestration["results"][args.result_id]
    assert result["assignment_id"] == "G5-RUNTIME"
    assert args.artifact_id in verified["artifacts"]
    artifact = artifact_ref(args.artifact_id)
    assert artifact["sha256"] == args.artifact_sha256
    inspection_path = (ROOT / args.inspection_path).resolve()
    assert inspection_path.is_relative_to(BASE.resolve())
    inspection = ref(inspection_path)
    assert inspection["sha256"] == args.inspection_sha256
    assert inspection in verified["inspection"]
    assessment_path = (ROOT / args.assessment_path).resolve()
    assert assessment_path.is_relative_to(BASE.resolve())
    assessment_ref = ref(assessment_path)
    assert assessment_ref["sha256"] == args.assessment_sha256
    assessment = json.loads(assessment_path.read_bytes())
    assert assessment["subtask"] == "RUNTIME" and assessment["eligible"] is True
    assert assessment["pending"] == []
    assert all(row["owner"] == "MANAGER-G5" and row["decision_kind"] == "verification"
               and row["decision_id"] == "RUNTIME" for row in assessment["assessments"])
    assessment_payload = BASE / "runtime-r8-plan-current-assessment-payload.json"
    with assessment_payload.open("x") as stream:
        json.dump(dict(subtask="RUNTIME", assessments=assessment["assessments"]), stream, indent=2)
        stream.write("\n")
    policy = artifact_ref("G5-POLICY-RUNTIME")
    assessment_argv = [PYTHON, "-B", ".agents/skills/collaborate/scripts/collaborate.py",
        "--project-root", str(ROOT), "--task-path", str((TASKDIR / "task.json").relative_to(ROOT)),
        "--assignment", "MANAGER-G5", "--actor", "/root/migration_manager_g5",
        "--execution", "EXEC-LEAN-TYPST-20261010", "--generation", "5",
        "--policy-path", policy["path"], "--policy-sha256", policy["sha256"], "assess",
        "--payload-file", str(assessment_payload.relative_to(ROOT))]
    assessment_process = subprocess.run(assessment_argv, capture_output=True, text=True)
    with (BASE / "runtime-r8-plan-current-assessment-return.json").open("x") as stream:
        json.dump(dict(argv=assessment_argv, returncode=assessment_process.returncode,
                       stdout=assessment_process.stdout, stderr=assessment_process.stderr), stream, indent=2)
        stream.write("\n")
    assert assessment_process.returncode == 0
    assert json.loads(assessment_process.stdout) == assessment
    assert len(verified["criteria"]) == len(subtask["baseline"]["criteria"]) == 3
    evidence = {row["criterion"]: row["evidence"] for row in verified["criteria"]}
    assert set(evidence) == set(subtask["baseline"]["criteria"])
    sequence = 0

    def call(label, arguments, payload=None):
        nonlocal sequence
        sequence += 1
        argv = CMD + arguments
        started = time.monotonic()
        process = subprocess.run(
            argv, input=json.dumps(payload) if payload is not None else None,
            capture_output=True, text=True,
        )
        output = BASE / ("runtime-r8-plan-" + str(sequence).zfill(2) + "-" + label + ".json")
        with output.open("x") as stream:
            json.dump(dict(argv=argv, payload=payload, returncode=process.returncode,
                           seconds=time.monotonic() - started, stdout=process.stdout,
                           stderr=process.stderr), stream, indent=2)
            stream.write("\n")
        response = json.loads(process.stdout)
        assert process.returncode == 0 and response["status"] == "ok", ref(output)
        return response

    def update(label, command, target, payload):
        before = call(label + "-before", ["show", PLAN])
        metadata = before["plan"]
        call(label + "-apply", [
            command, PLAN, target, "--expect-revision", str(metadata["revision"]),
            "--expect-sha256", metadata["sha256"], "--input", "-",
        ], dict(payload, authority_basis=AUTH))
        after = call(label + "-after", ["show", PLAN])
        call(label + "-validate", ["validate", PLAN])
        assert after["plan"]["revision"] == metadata["revision"] + 1
        print(json.dumps(dict(operation=command, target=target,
                              revision=after["plan"]["revision"],
                              sha256=after["plan"]["sha256"])), flush=True)
        return after

    initial = call("initial", ["show", PLAN])
    plan = initial["data"]["canonical"]
    assert plan["revision"] == 403 and plan["status"] == "in_progress"
    assert initial["plan"]["sha256"] == "68c914e02414299c6def37ce733a0ddd9522c5945511e69137c9b598394ccd5b"
    units = {row["task_id"]: row for row in plan["tasks"]}
    assert units["TASK-006"]["status"] == "in_progress"
    assert units["TASK-007"]["status"] == "blocked"
    assert units["TASK-006"]["acceptance_criteria"] == subtask["baseline"]["criteria"]
    assert len(units["TASK-006"]["verification_steps"]) == 3
    for index, (criterion, step) in enumerate(zip(
            units["TASK-006"]["acceptance_criteria"],
            units["TASK-006"]["verification_steps"]), 1):
        update("criterion" + str(index), "record-evidence", "TASK-006", dict(
            evidence_type="inspection", result_status="passed",
            description="Criterion: " + criterion + " Planned verification: " + step,
            locator_or_command=artifact["path"] + " SHA256 " + artifact["sha256"] +
                               "; " + inspection["path"] + " SHA256 " + inspection["sha256"] +
                               "; " + assessment_ref["path"] + " SHA256 " + assessment_ref["sha256"],
            observed_result=evidence[criterion], verification_level="runtime_observed",
            observation_source="agent",
            summary="Record original006 criterion " + str(index) +
                    " against current RUNTIME R8 installed four-module closure, actual offline "
                    "compatibility, preservation and manager verification. Subsequent consumer "
                    "qualification and the original solver's complete export remain separate.",
        ))
    update("complete006", "update-task", "TASK-006", dict(
        patch=dict(status="completed", blocker_reason=None),
        summary="All three original runtime criteria are current after the exact installed "
                "four-module additions, genuine offline compatibility, preservation and stopped-owner "
                "verification. The authorized decimal 2,000,000,000-byte native ceiling remains intact.",
    ))
    final = update("activate007", "update-task", "TASK-007", dict(
        patch=dict(status="in_progress", blocker_reason=None),
        summary="Activate original007 for the same native owner to adopt only the current runtime "
                "selection reference and renew genuinely affected qualification while preserving the "
                "human-authorized decimal 2,000,000,000-byte native ceiling and all other protections. "
                "No assignment, native operation or scientific acceptance occurs in this plan event.",
    ))
    final_plan = final["data"]["canonical"]
    assert len(final_plan["requirements"]) == len(plan["requirements"]) == 33
    assert len(final_plan["tasks"]) == len(plan["tasks"]) == 34
    definition_keys = ("task_id", "title", "action", "acceptance_criteria", "dependencies",
                       "design_basis", "parallel_group", "phase_id", "requirement_ids",
                       "risks", "target_artifacts", "verification_steps")
    requirement_keys = ("requirement_id", "title", "outcome", "intent", "dependencies",
                        "acceptance_criteria", "negative_requirements", "source_ids")
    for field, keys in (("tasks", definition_keys), ("requirements", requirement_keys)):
        assert [{key: row[key] for key in keys} for row in final_plan[field]] == [
            {key: row[key] for key in keys} for row in plan[field]]
    assert state()["revision"] == current["revision"]
    print(json.dumps(dict(task_revision=current["revision"],
                          plan_revision=final["plan"]["revision"],
                          next="Observe actual tracker exit before the same native owner's current handoff.")),
          flush=True)


if __name__ == "__main__":
    main()
