"""Freeze the next Foundations inputs without publishing a Task event."""

from copy import deepcopy
import hashlib
import json
from pathlib import Path
import sys


MANAGER = Path(__file__).resolve().parent
ROOT = MANAGER.parents[3]
PRIOR = MANAGER.parent / "MANAGER-G5"
TASK_DIR = ROOT / "Tasks/Task-full-lean-4-and-typst-migration-2026-10-10--66C3AADA"
TASK = TASK_DIR / "task.json"
PLAN = ROOT / "Implementation_Plans/Plan_aether-flow-full-lean-4-and-typst-migration_2026-10-10_626FC890/plan.json"
SID, AID, ACTOR = "FOUNDATIONS", "MANAGER-G6", "/root/migration_manager_g6"
SLOTS = ("A", "B", "RA", "RB", "SEN", "IMPL")
sys.path[:0] = [
    str(ROOT / ".agents/skills/agent-task/scripts"),
    str(ROOT / ".agents/skills/memory/scripts"),
]
import memory_packet
import task_state


def local(path):
    return Path(path).relative_to(ROOT).as_posix()


def reference(path):
    path = ROOT / path
    return {"path": local(path), "sha256": hashlib.sha256(path.read_bytes()).hexdigest()}


def read_reference(ref):
    path = ROOT / ref["path"]
    assert reference(path) == ref, ref
    return path.read_bytes()


def save(name, value):
    path = MANAGER / name
    data = value.encode("utf-8") if isinstance(value, str) else (
        json.dumps(value, ensure_ascii=False, indent=2) + "\n"
    ).encode("utf-8")
    assert len(data) <= 250000, (name, len(data))
    with path.open("xb") as handle:
        handle.write(data)
    return reference(path)


def instructions(previous):
    edits = (
        ("# Original 015 Foundations current reader round 4", "# Foundations paper migration"),
        (
            "These instructions become executable only after the supported current Foundations definition, same-owner material inputs, required reads, genuine admission/checkpoints and a new substantive release. Preserve the same six logical functions and original native identities.",
            "Work begins after the Task owner records the current generation 6 assignment and exact reads, the participant completes current admission and collaboration checkpoints, and the manager issues a substantive release. New distinct native assignments fill the same six logical functions."
        ),
        (
            "The exact original scientific duties below are retained byte for byte. The current continuation section after them supersedes historical startup, pending-export and prior-version wording from round 3, without changing any claim, criterion, source domain or mathematical premise.",
            "The scientific duties and original criteria carry forward from round 4. The continuation instructions apply to the current team, with the same claims, source domains and mathematical premises."
        ),
        (
            "Retain the original frozen six logical functions and the same originating A/B native identities",
            "Retain the six frozen logical functions and admit new, distinct A/B native assignments"
        ),
        (
            "each may additionally receive only its own exact prior partial-work and revision history.",
            "the accepted round 3 common specification is the shared historical input. Individual generation 5 candidate files and partial histories stay outside both current solver packets."
        ),
        (
            "The same current category sequence is still two full-scope solver candidates, mapped current reviews with immutable first assessments, a current coherent senior synthesis, actual manager acceptance and the distinct original implementer.",
            "The required sequence is two full-scope current solver candidates, mapped reviews with immutable first assessments, a coherent current senior synthesis, manager acceptance and a separate generation 6 implementer."
        ),
        (
            "Both solvers receive the identical current common packet plus only their own exact prior candidate/history and actual stop/read receipts. The shared accepted R3 selection and canonical first-layer sources are explicitly historical/common information, so no pristine-context claim is made. Current R4 sibling arguments, diagnostics, exports, pages and verdicts remain sealed through the complete canonical candidate set and mapped first-assessment boundary.",
            "Both new solvers receive the identical current common packet and their own current assignment contract. The shared accepted round 3 selection and canonical first-layer sources retain their historical attribution. Current sibling arguments, diagnostics, exports, pages and verdicts remain sealed through the complete canonical candidate set and each mapped first assessment."
        ),
    )
    for old, new in edits:
        assert previous.count(old) == 1, old
        previous = previous.replace(old, new)
    return previous


def main():
    task_ref, plan_ref = reference(TASK), reference(PLAN)
    task, raw = task_state.read_task_json(TASK_DIR)
    assert not task_state.validate_state_shape(task, TASK_DIR, raw)
    o = task["orchestration"]
    assert (task["revision"], task["status"], o["stage"], o["generation"], o["writer"]) == (
        1608, "open", "active", 6, ACTOR
    )
    current = o["subtasks"][SID]
    before = current["baseline"]
    assert current["round"] == 4 and before["category"] == "extra-complex"
    assert not current["active_conflicts"]
    assert [slot["slot"] for slot in before["slots"]] == list(SLOTS)
    old_assignments = [a for a in o["assignments"].values() if a["subtask_id"] == SID]
    assert len(old_assignments) == 6
    assert all(a["state"] == "revoked" and a["observations"] for a in old_assignments)
    plan = json.loads(read_reference(plan_ref))
    unit = next(row for row in plan["tasks"] if row["task_id"] == "TASK-015")
    assert (plan["revision"], plan["status"], unit["status"]) == (480, "in_progress", "in_progress")
    assert len(plan["requirements"]) == 33 and len(plan["tasks"]) == 34
    assert (unit["action"], unit["requirement_ids"], unit["acceptance_criteria"]) == (
        before["objective"], before["requirements"], before["criteria"]
    )

    previous_ref = reference(PRIOR / "inputs-G5-FOUNDATIONS-reader-round4.json")
    assert previous_ref["sha256"] == "05cadfa30caf44bc09b9909d77e3ca16f1daf9d0fb804416e6d90a023cf8df52"
    previous = json.loads(read_reference(previous_ref))
    historical_baseline = reference(TASK_DIR / "artifacts/orchestration" / ("baseline_" + current["digest"] + ".json"))
    assert historical_baseline["sha256"] == current["digest"]
    paper = json.loads(read_reference(previous["paper_packet"]))
    counts = {
        "selected_claims": len(paper["claims"]),
        "home_owner_claims": len(paper["home_owner_claims"]),
        "open_owner_obligations": len(paper["owned_obligations"]),
    }
    assert counts == previous["workload_counts"] == {
        "selected_claims": 63, "home_owner_claims": 41, "open_owner_obligations": 21,
    }
    def verify(current_task):
        with task_state.orch.using_retained_verifications(task_state.retained_task_verifications(current_task, TASK_DIR)):
            return {
                key: task_state.orch.verified_current(o, key, current_task, ROOT, TASK_DIR)
                for key in previous["current_prerequisite_verifications"]
            }
    verifications = task_state.orch.versioned(verify)(task)
    assert verifications == previous["current_prerequisite_verifications"]
    for ref in previous["selected_inputs"]:
        read_reference(ref)
    assert len(previous["selected_inputs"]) == 210
    assert len(previous["prior_input_dispositions"]) == 155

    old_instruction_ref = previous["instruction_reference"]
    prior_instruction = read_reference(old_instruction_ref).decode("utf-8")
    assert previous["instructions"] == prior_instruction
    guidance = instructions(prior_instruction)
    instruction_ref = save("foundations-instructions.md", guidance)
    plan_context = save("foundations-plan-context.json", {
        "plan": plan_ref,
        "plan_id": plan["plan_id"],
        "revision": plan["revision"],
        "unit": unit,
        "requirements": [r for r in plan["requirements"] if r["requirement_id"] in unit["requirement_ids"]],
        "scope": plan["scope"],
    })
    common = deepcopy(previous)
    common.update(
        original_unit=unit,
        selected_inputs=[instruction_ref if r == old_instruction_ref else r for r in previous["selected_inputs"]],
        plan_context=plan_context,
        current_prerequisite_verifications=verifications,
        instructions=guidance,
        instruction_reference=instruction_ref,
        prior_baseline=historical_baseline,
        independence=(
            "Identical current common packet and shared accepted generation 5 round 3 specification. "
            "New distinct generation 6 solvers receive no individual predecessor candidate history. "
            "Current sibling proposals and reviewer findings remain sealed through the complete candidate set and mapped first assessments."
        ),
        generation_transition={
            "previous_frozen_packet": previous_ref,
            "previous_frozen_instruction": old_instruction_ref,
            "reason": "Replace generation-bound admission and role directions after the reviewed settings handoff.",
            "preserved": "Original scientific criteria, accepted common specification, claim inventory and exact historical result attribution.",
        },
    )
    assert len(common["selected_inputs"]) == 210 and instruction_ref in common["selected_inputs"]
    assert not any(any(f"/work/G{n}-FOUNDATIONS-{slot}/" in r["path"] for n in (5, 6) for slot in ("A", "B")) for r in common["selected_inputs"])
    packet = save("foundations-common-inputs.json", common)

    old_memory = ROOT / next(r["path"] for r in before["inputs"] if r["path"].endswith("/G5-FOUNDATIONS-MEMORY.json"))
    assert json.loads(old_memory.read_bytes())["empty"]
    # No accepted project note supplies a new scientific input for this unit.
    memory = memory_packet.build_packet(
        ROOT, task_path=local(TASK), execution_id=o["execution_id"], generation=6,
        actor=ACTOR, record_ids=[], max_records=0, subtask_id=SID,
        revision_reason="Earlier generation solver ownership was reconciled and revoked before the current independent dispatch.",
    )
    frozen_memory = memory_packet.freeze_packet(ROOT, memory, local(MANAGER / "foundations-memory.json"), actor=ACTOR)
    old_policy = next(r for r in before["inputs"] if r["path"].endswith("/G5-POLICY-FOUNDATIONS.json"))
    policy = json.loads(read_reference(old_policy))
    policy.update(generation=6, manager=AID)
    policy["participants"] = {
        AID: {"namespace": local(MANAGER / "boards/FOUNDATIONS/collaboration"), "subtask_id": None},
    }
    for slot in SLOTS:
        assignment = "G6-FOUNDATIONS-" + slot
        namespace = (
            MANAGER.parent / "work" / assignment if slot == "IMPL"
            else TASK_DIR / "artifacts/orchestration/work" / assignment
        )
        policy["participants"][assignment] = {"namespace": local(namespace / "collaboration"), "subtask_id": SID}
    policy["subtasks"][SID]["audience"] = list(policy["participants"])
    policy_source = save("foundations-collaboration-policy.json", policy)

    next_baseline = deepcopy(before)
    old_work = local(MANAGER.parent / "work/G5-FOUNDATIONS-IMPL")
    new_work = local(MANAGER.parent / "work/G6-FOUNDATIONS-IMPL")
    assert next_baseline["writes"][-1] == old_work
    next_baseline["writes"][-1] = new_work
    next_baseline["inputs"] = [
        policy_source, packet, frozen_memory, plan_context,
        next(r for r in before["inputs"] if r["path"].endswith("/G5-SEQUENCING-ADOPTION.json")),
    ]
    assert {k: v for k, v in before.items() if k not in {"inputs", "writes"}} == {
        k: v for k, v in next_baseline.items() if k not in {"inputs", "writes"}
    }
    for ref in next_baseline["inputs"]:
        read_reference(ref)
    task_state.orch.baseline(next_baseline, ROOT)
    assert reference(TASK) == task_ref and reference(PLAN) == plan_ref
    prepared = save("foundations-prepared.json", {
        "status": "prepared",
        "task": task_ref,
        "plan": plan_ref,
        "previous_baseline": historical_baseline,
        "baseline_template": next_baseline,
        "policy_source": policy_source,
        "memory_source": frozen_memory,
        "common_packet": packet,
        "plan_context": plan_context,
        "workload": counts,
        "selection": {"inspected_prior_inputs": 210, "prior_dispositions": 155, "current_prerequisites": len(verifications)},
        "publication": "Replace policy and memory source references with their Task-registered copies before subtask.revise.",
        "canonical_events": 0,
        "native_dispatches": 0,
    })
    print(json.dumps(prepared))


if __name__ == "__main__":
    main()
