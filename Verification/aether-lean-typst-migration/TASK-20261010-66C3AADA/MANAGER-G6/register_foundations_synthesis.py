"""Register and accept the inspected Foundations proposal through the Task owner."""

import argparse
import json
import subprocess

from task_operations import ACTOR, ASSIGNMENT, MANAGER, ROOT, TASK, TASK_DIR, artifact, encoded, event, keep, read, ref, state, task_state


SENIOR = "G6-FOUNDATIONS-SEN"
ARTIFACT = "G6-FOUNDATIONS-SEN-R6-SYNTHESIS"
SYNTHESIS = "G6-SYNTHESIS-FOUNDATIONS-R6"
ACCEPTANCE = "G6-ACCEPTANCE-FOUNDATIONS-R6"
SUBTASK = "FOUNDATIONS"


def load(reference):
    return json.loads(read(reference))


def current_inputs(task):
    orch = task["orchestration"]

    def check(current):
        selected = task_state.retained_task_verifications(current, TASK_DIR)
        with task_state.orch.using_retained_verifications(selected):
            candidates = task_state.orch.candidate_set(orch, SUBTASK, current, ROOT, TASK_DIR)
            reviews = task_state.orch.review_set(orch, SUBTASK, candidates, ROOT, TASK_DIR)
            return candidates, reviews

    return task_state.orch.versioned(check)(task)


def dispositions():
    return {
        "retained": [
            "A's corrected mixed and lowered projector normalization, pointwise aligned timelike and positivity arguments, and explicit finite examples.",
            "B's open-domain connection, scalar clock premises and parameter-indexed model interfaces, with explicit bridge duties.",
            "Exact canonical Logic and Decomposition preimages, their separate independent targets, and the original G06/G07 ordered algebra scope.",
        ],
        "omitted": [
            "Duplicate signature, lapse and admissibility encodings as separate canonical homes. Retain their attributable arguments and applicability.",
            "Unavailable source law or source clock, general indefinite connection existence, global preferred frame and formal credit from unapproved support.",
        ],
        "differences": {
            "complementary": "Select B's geometry and parameterized interfaces with A's corrected normalization, pointwise arguments and witnesses.",
            "terminology": "Give the source arena, ordered projector, pointwise Lorentz frame, lapse and model parameters distinct meanings and one shared home each.",
            "scope": "Retain dimension-free ordered results and explicitly scoped four-dimensional, two-timelike, local clock and fixed-parameter claims.",
            "evidence": "Preserve original compile/export/replay/reader observations, the 4 GiB Spacetime and 8 MiB Signature refusals, and exact ownership of pending R13 and other formal checks.",
            "exclusive": "Use open-domain ambient regularity, explicit closed-interval scalar clock hypotheses and a parameter-indexed state correspondence. Retain the competing forms only as attributable comparisons.",
        },
        "assumptions": [
            "The source flow remains untyped. A smooth four-dimensional arena witnesses only the stated arena clause.",
            "The adopted benchmark uses the stated Lorentz signature, time orientation, normalization, ordinary matter, model data and explicit observation rules.",
        ],
        "interfaces": [
            "Use separate Logic theorem and mixed statement targets. Bind independent canonical Logic support only after actual R13 acceptance and the manager's write exclusion.",
            "Keep one home per selected Lean component and the four declared Typst destinations. Preserve the original source and current publication preimages.",
        ],
        "requirements": [
            "Preserve all three original Foundations criteria, 63 selected claims, 41 home-owner assignments, and 21 individually open duties with retained arguments.",
            "Retain all 33 plan requirements, 34 work units, nine papers, later repeated-claim responsibilities and separate family publication.",
        ],
        "risks": [
            "Candidate evidence and finite witnesses alone do not supply current integrated proof, accepted scientific correspondence or physical recovery.",
            "Native output, RSS and raw-line limits constrain individual operations; preserve their original exact refusals and pursue only diagnosed affected work.",
        ],
        "verification": [
            "The manager verified all current candidate and mapped review references, the exact source map, open duties, destination preimages and current ten-page native draft.",
            "Future current target, trust, scientific and nonvacuity checks govern each integrated result; keep individually unresolved duties where the exact evidence is incomplete.",
        ],
        "unresolved": [],
    }


def current_board(task, proposal, attempt):
    revision = task["revision"]
    policy = artifact(task, "G6-POLICY-FOUNDATIONS")
    command = [
        str(ROOT / ".venv/bin/python"), "-B", ".agents/skills/collaborate/scripts/collaborate.py",
        "--project-root", str(ROOT), "--task-path", ref(TASK)["path"], "--assignment", ASSIGNMENT,
        "--actor", ACTOR, "--execution", task["orchestration"]["execution_id"], "--generation", "6",
        "--policy-path", policy["path"], "--policy-sha256", policy["sha256"],
    ]
    label = f"foundations-preacceptance-r{revision}-attempt{attempt}"

    def run(name, arguments):
        result = subprocess.run(command + arguments, cwd=ROOT, capture_output=True, text=True)
        record = keep(f"{label}.{name}.process.json", encoded({
            "argv": result.args, "exit": result.returncode, "stdout": result.stdout, "stderr": result.stderr,
        }))
        assert result.returncode == 0 and not result.stderr, record
        return record, json.loads(result.stdout)

    pages = []
    items = []
    offset = 0
    while True:
        process, current = run(f"digest-{offset}", ["digest", "--subtask", SUBTASK, "--items", "20", "--offset", str(offset)])
        pages.append(process)
        items.extend(current["items"])
        assert current["returned"] == len(current["items"])
        if not current["remaining"]:
            assert len(items) == current["total"]
            break
        assert current["returned"] > 0
        offset += current["returned"]
    assert not [row for row in items if row["message"]["material"]], "Inspect newly eligible material before acceptance."
    selected_ids = [row["message"]["message_id"] for row in items]
    for row in items:
        read(row["source"])
    assessment_request = keep(f"{label}.assessment.request.json", encoded({"subtask": SUBTASK, "assessments": []}))
    assessment_process, assessed = run("assessment", ["assess", "--payload-file", assessment_request["path"]])
    assert assessed["eligible"] and not assessed["pending"]
    snapshot_request = keep(f"{label}.snapshot.request.json", encoded({
        "operation_id": f"preaccept_r{revision}_attempt{attempt}", "selected_ids": selected_ids,
    }))
    snapshot_process, snapshot = run("snapshot", ["snapshot", "--payload-file", snapshot_request["path"]])
    read(snapshot)
    return keep(f"{label}.disposition.json", encoded({
        "task": ref(TASK), "revision": revision, "synthesis": SYNTHESIS, "exact_proposal": proposal,
        "digest_processes": pages, "assessment_process": assessment_process, "assessment": assessed,
        "snapshot_process": snapshot_process, "snapshot": snapshot, "message_sources": [row["source"] for row in items],
        "material_disposition": "All eligible messages were inspected. The retained operational notice has no current material thread. Both original findings, the corrected mapped reviews and senior scope reconciliation remain in the exact proposal lineage.",
    }))


def register(operation, attempt):
    task = state()
    revision = {"observe": 1674, "artifact": 1675, "synthesis": 1676, "accept": 1677}[operation]
    assert task["revision"] == revision and task["status"] == "open"
    orch = task["orchestration"]
    assert orch["stage"] == "active"
    inspected_ref = ref(MANAGER / "foundations-senior-manager-inspection-r1674.json")
    inspection = load(inspected_ref)
    assert inspection["task_revision"] == 1674 and inspection["status"] == "passed_exact_proposal_scope"
    proposal = inspection["handoff"]
    returned = load(proposal)
    candidates, reviews = current_inputs(task)
    assert candidates == returned["current_candidates"] == inspection["candidate_ids"]
    assert reviews == returned["current_mapped_reviews"] == inspection["review_ids"]
    assert orch["subtasks"][SUBTASK]["digest"] == inspection["baseline"]["sha256"]
    senior = orch["assignments"][SENIOR]

    if operation == "observe":
        assert senior["state"] == "active" and ref(TASK) == inspection["task"]
        terminal = load(inspection["native_terminal"])
        assert terminal["source"] == proposal and terminal["writes_stopped"]
        assert terminal["actual_final_writer_terminal"]["exit_code"] == 0
        outcome = event(revision, "assignment.observe", {
            "assignment_id": SENIOR, "receipt": terminal["actual_receipt"],
            "changes": [proposal, inspected_ref, inspection["native_terminal"]],
        }, "Observed the distinct Foundations senior completed and the exact proposal writer exited.",
            f"The actual native receipt, reaped jobs and final writer record are bound by {inspection['native_terminal']['sha256']}.",
            "Register the exact selected senior proposal.", attempt=attempt)
        assert outcome["orchestration"]["assignments"][SENIOR]["state"] == "completed"
        return

    assert senior["state"] == "completed"
    if operation == "artifact":
        result = event(revision, "artifact.register", {
            "artifact_id": ARTIFACT, "assignment_id": SENIOR, "source_path": proposal["path"],
        }, "Registered the exact stopped senior's Foundations proposal.",
            f"Independent source and scope inspection, the complete ten-page native draft and current mapped passes bind {proposal['sha256']}.",
            "Record the coherent synthesis against both current candidates and mapped reviews.", attempt=attempt)
        assert read(artifact(result, ARTIFACT)) == read(proposal)
        return

    canonical = artifact(task, ARTIFACT)
    assert read(canonical) == read(proposal)
    if operation == "synthesis":
        data = {
            "synthesis_id": SYNTHESIS, "assignment_id": SENIOR, "candidate_ids": candidates, "review_ids": reviews,
            "baseline": inspection["baseline"]["sha256"], "round": 6, "artifact_id": ARTIFACT,
            "dispositions": dispositions(), "resolved_conflicts": [],
        }
        result = event(revision, "synthesis.record", data,
            "Recorded the coherent Foundations synthesis for both exact corrected candidates and current passed reviews.",
            f"The actual criterion, mathematical, scope and native draft inspection has SHA-256 {inspected_ref['sha256']}.",
            "Reopen the complete current collaboration board and accept the exact proposal if the material evidence remains current.", attempt=attempt)
        assert result["orchestration"]["syntheses"][SYNTHESIS] == data
        return

    assert orch["syntheses"][SYNTHESIS]["dispositions"] == dispositions()
    board = current_board(task, canonical, attempt)
    exact = [inspected_ref, board, inspection["native_terminal"], inspection["source_mapping"],
             inspection["scope_reconciliation"], inspection["independent_visual_and_freshness"],
             returned["material_dispositions"], inspection["selected_contract"]]
    for reference in exact:
        read(reference)
    assert ref(TASK) == load(board)["task"]
    result = event(revision, "acceptance.record", {
        "acceptance_id": ACCEPTANCE, "synthesis_id": SYNTHESIS, "inspection": exact,
    }, "Accepted the current Foundations implementation proposal after direct inspection.",
        "The exact current candidate and review set, 63 claim dispositions, 21 open duties, original preimages, native draft and current eligible board were verified. The proposal leaves integrated implementation and proof acceptance pending.",
        "Reserve the separate original implementer. Start with the exact current Logic and Decomposition acceptance preparation and preserve both existing canonical sources.",
        [{"path": canonical["path"], "note": "Accepted exact Foundations proposal and selected source boundaries."}], attempt=attempt)
    assert result["orchestration"]["acceptances"][ACCEPTANCE]["inspection"] == exact


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("operation", choices=["observe", "artifact", "synthesis", "accept"])
    parser.add_argument("--attempt", type=int, default=1)
    arguments = parser.parse_args()
    register(arguments.operation, arguments.attempt)
