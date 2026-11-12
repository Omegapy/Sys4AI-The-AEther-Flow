"""Adopt exact independently refreshed Foundations Logic targets after inspection."""

import argparse
from copy import deepcopy
from datetime import datetime, timezone
import json

import formal_check as formal
import records_v2 as records
from source_records import task_record
from task_operations import MANAGER, ROOT, TASK, encoded, keep, read, ref, state


WORKER = "G6-FOUNDATIONS-INTEGRATION-TARGETS"
TARGET_SUBTASK = "FOUNDATIONS-INTEGRATION-TARGETS"
PHASE = "foundations-logic-target-adoption-r1726-v2"
NATIVE_RESULT = {
    "path": str((MANAGER.parent / f"work/{WORKER}/refresh-r1726/native-result.json").relative_to(ROOT)),
    "sha256": "2ae48bf74ba5e72afa3ccc65cfbdfb973f9d447ab1d3fcc5e45c93bd2adfe243",
}
PACKET = {
    "path": str((MANAGER / "native-proof-memory-r1697/foundations-independent-logic-packet.json").relative_to(ROOT)),
    "sha256": "283865550c68b64d712a4cf3e0a41d6dae521c1e0f4e88dc4bcd889212928fd6",
}


def load(reference):
    return json.loads(read(reference))


def native_inputs(native, packet):
    profile = packet["native_profile"]
    boundary = packet["native_boundary"]
    assert native["profile"] == profile and native["qualification"] == boundary
    assert len(native["phases"]) == 8
    for phase in native["phases"].values():
        assert phase["exit_code"] == 0 and phase["terminal_reaped"] and phase["descendants_terminal"]
    template, witness, canonical = (native[key] for key in ("template", "witness", "canonical"))
    assert template["source"] == packet["independent_template"]
    assert witness["source"] == packet["independent_bool_witness"]
    assert canonical["source"] == packet["exact_canonical_logic_source"]

    template_exec, template_header, template_rows = formal._raw_export(template["export"])
    witness_exec, witness_header, witness_rows = formal._raw_export(witness["export"])
    canonical_exec, canonical_header, canonical_rows = formal._raw_export(canonical["export"])
    for compiled, execution in ((template, template_exec), (witness, witness_exec), (canonical, canonical_exec)):
        assert execution["compile"] == compiled["compile"] and execution["sources"] == [compiled["source"]]
        assert execution["profile"] == profile and execution["qualification"] == boundary
        assert execution["owner"]["binding"]["assignment"] == WORKER
        if "replay" in compiled:
            replay, _, _ = formal._execution(compiled["replay"])
            assert replay["compile"] == compiled["compile"] and replay["objects"] == execution["objects"]
            assert replay["sources"] == execution["sources"] and replay["profile"] == profile
    assert not template_exec["imports"] and not canonical_exec["imports"]
    assert witness_exec["imports"] == [template["compile"]]
    assert template_header["selected"] == packet["template_prior_export_query"]
    assert witness_header["selected"] == packet["witness_prior_exact_export_query"]
    prior_template = load(packet["prior_immutable_template_export"])
    prior_witness = load(packet["witness_prior_complete_export"])
    assert template_exec["output"]["sha256"] == prior_template["output"]["sha256"]
    assert witness_exec["output"]["sha256"] == prior_witness["output"]["sha256"]
    selected_theorems = {entry["declaration"] for entry in packet["original_target_declaration_scope"]}
    formal._compare_environment(canonical_header, canonical_rows, template_header, template_rows, selected_theorems)
    assert all(not row["unsafe"] and not row["partial"] for row in witness_rows.values())
    assert all(row["kind"] != "axiom" for row in witness_rows.values())
    assert {name for name, row in canonical_rows.items() if row["kind"] == "axiom"} <= formal.ALLOWED_AXIOMS
    return template, witness, canonical, template_rows, canonical_rows


def write(folder, filename, value, *, formal_kind=None, record_kind=None):
    if formal_kind is not None:
        formal._shape(value, formal_kind)
    else:
        records.shape(value, record_kind)
    return formal._write_once(folder / filename, value)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("revision", type=int)
    parser.add_argument("inspection_path")
    parser.add_argument("inspection_sha256")
    args = parser.parse_args()
    inspection_ref = {"path": args.inspection_path, "sha256": args.inspection_sha256}
    inspection = load(inspection_ref)
    assert inspection["status"] == "passed_exact_stopped_independent_logic_inspection"
    assert inspection["native_result"] == NATIVE_RESULT
    assert inspection["assignment"] == WORKER and inspection["all_owned_processes_stopped"]

    task = state()
    assert task["revision"] == args.revision
    o = task["orchestration"]
    assert o["assignments"][WORKER]["state"] == "completed" and o["subtasks"][TARGET_SUBTASK]["verified"]
    assert inspection_ref in o["subtasks"][TARGET_SUBTASK]["verified"][-1]["inspection"]
    task_ref = ref(TASK)
    packet, native = load(PACKET), load(NATIVE_RESULT)
    template, witness, canonical, template_rows, canonical_rows = native_inputs(native, packet)
    old_theorems = records.target(packet["prior_theorem_target"])
    old_mixed = records.target(packet["prior_mixed_target"])
    declarations = old_mixed["declarations"]
    assert len(declarations) == 12
    assert [row for row in declarations if row["declaration_kind"] == "theorem"] == old_theorems["declarations"]
    assert len(old_theorems["declarations"]) == 8
    for entry in declarations:
        leaf = formal._leaf(entry["elaborated_type"], "elaborated_type")
        assert leaf["serializer"] == entry["serializer"] == packet["serializer"]
        assert entry["target_specification_source"] == template["source"]
        for actual in (template_rows[entry["declaration"]], canonical_rows[entry["declaration"]]):
            assert actual["kind"] == entry["declaration_kind"] and actual["origin"] == entry["module"]
            assert actual["type"] == leaf["expression"] and actual["universes"] == leaf["universes"]

    manager = o["assignments"][o["manager_id"]]
    assert manager["native_id"] == o["writer"] and manager["state"] == "active"
    binding = {"task_path": task_ref["path"], "assignment": o["manager_id"], "actor": o["writer"],
               "execution": o["execution_id"], "generation": o["generation"]}
    assert task_record(binding) == task
    snapshot_name = f"{PHASE}-manager-admission-{task_ref['sha256']}.json"
    if (MANAGER / snapshot_name).exists():
        snapshot = ref(MANAGER / snapshot_name)
        assert read(snapshot) == read(task_ref)
    else:
        snapshot = keep(snapshot_name, read(task_ref))
    owner = {"binding": binding, "admission": snapshot, "baseline": manager["baseline"]}
    records.manager_owner(owner)
    folder = MANAGER / PHASE
    folder.mkdir(exist_ok=True)

    environment = load(packet["prior_trusted_environment"])
    assert environment["serializer"] == packet["serializer"] and environment["additional_imports"] == []
    environment.update(profile=packet["native_profile"], qualification=packet["native_boundary"],
                       import_qualification=packet["native_import_qualification"], trusted_module=template["compile"])
    environment_ref = write(folder, "environment.json", environment, formal_kind="environment")
    formal._environment(environment_ref)

    model = load(packet["original_logical_source_model"])
    admissibility = load(packet["witness_prior_model_admission"])
    admissibility.update(compilation=witness["compile"], complete_export=witness["export"], replay=witness["replay"])
    admissibility_ref = formal._write_once(folder / "admissibility.json", admissibility)
    model["admissibility"] = [admissibility_ref]
    model_ref = write(folder, "source-model.json", model, formal_kind="source_model")
    assert old_theorems["question"] == old_mixed["question"]
    question = load(old_theorems["question"])
    assert question["admissible_models"]["evidence"] == [packet["witness_prior_model_admission"]]
    question["admissible_models"]["evidence"] = [admissibility_ref]
    records.question(question)
    question_ref = write(folder, "question.json", question, record_kind="question")

    policy = load(old_theorems["trust_policy"])
    inventory = load(policy["native_mechanism_inventory"])
    runner_path = "tools/physics/run_confined.py"
    assert sum(r["path"] == runner_path for r in inventory["sources"]) == 1
    inventory["sources"] = [ref(runner_path) if r["path"] == runner_path else r for r in inventory["sources"]]
    inventory["limitations"] = inventory["limitations"][:2] + [
        "The current qualified profile selects 8 GiB observed RSS and 300 seconds. The Logic scope is independent of other components' separately recorded resource limits."
    ]
    inventory_ref = write(folder, "native-mechanisms.json", inventory, formal_kind="native_inventory")
    review = load(policy["review"])
    limits = [
        "Approval fixes the exact independent abstract Logic types and bound environment. The eight carrier theorem bodies contribute no proof.",
        "The finite Bool witness covers the named compatible and counterexample cases in an abstract interpretation. No physical source or GR reconstruction is supplied.",
        "The four definitions use a separate statement comparison target. Operative canonical Logic support for ModelIdentity requires the originating current proof.",
        "The pinned kernel replay and structural read remain distinct from independent scientific and nonvacuity judgments.",
    ]
    review.update(owner=owner, decision="approved", environment=environment_ref, native_inventory=inventory_ref, limitations=limits)
    review_ref = write(folder, "trust-review.json", review, formal_kind="trust_review")
    records.manager_owner(owner, record=review_ref)
    assert set(policy["permitted"]) == formal.ALLOWED_AXIOMS and policy["forbidden"] == ["sorryAx"]
    assert policy["native_trust"] == "forbidden"
    policy.update(policy_id="foundations-logic-axioms-g6-8gib", trusted_execution_closure=environment_ref,
                  native_mechanism_inventory=inventory_ref, review=review_ref)
    policy_ref = write(folder, "axiom-policy.json", policy, record_kind="axiom_policy")

    actual_grants = [a["fit"]["writes"] for a in o["assignments"].values()
                     if a["subtask_id"] == "FOUNDATIONS" and a["function"] in ("solver", "implementer")]
    grants = [o["subtasks"]["FOUNDATIONS"]["baseline"]["writes"], *actual_grants]
    seeds = [environment_ref, model_ref, admissibility_ref, inventory_ref, template["export"]]
    decisions = {}
    for name, older in (("theorems", old_theorems), ("statements", old_mixed)):
        target = deepcopy(older)
        target.update(target_id=f"foundations-logic-{name}-g6-8gib", environment_closure=environment_ref,
                      source_model=model_ref, trust_policy=policy_ref, question=question_ref)
        target_ref = write(folder, f"{name}-target.json", target, record_kind="frozen_target")
        records.target(target_ref)
        protected = formal._trusted_references([target_ref, review_ref, *seeds])
        for writes in grants:
            formal._exclude_trusted_writes({"fit": {"writes": writes}}, protected)
        approval = {"schema_version": 2, "target": target_ref, "owner": owner,
                    "decision": "approved", "evidence": seeds, "limitations": limits}
        approval_ref = write(folder, f"{name}-approval.json", approval, record_kind="target_approval")
        records.manager_owner(owner, record=approval_ref)
        trusted = formal._trusted_references([target_ref, approval_ref, review_ref, inventory_ref])
        for writes in grants:
            formal._exclude_trusted_writes({"fit": {"writes": writes}}, trusted)
        decisions[name] = {"target": target_ref, "approval": approval_ref, "trusted_references": trusted}

    assert ref(TASK) == task_ref
    prior_terminal = ref(MANAGER / "native-proof-memory-r1697/manager-logic-adoption-python-terminal-r1730.json")
    assert prior_terminal["sha256"] == "afbd05a8d5333537c8c59543e48c1cb439e571157cf9981411f9a3fafe57edba"
    result = keep(f"{PHASE}/adoption.json", encoded({
        "status": "exact_independent_logic_targets_adopted",
        "at": datetime.now(timezone.utc).isoformat(),
        "task": task_ref, "revision": args.revision, "manager_owner": owner,
        "worker_stopped_inspection": inspection_ref, "independent_native_result": NATIVE_RESULT,
        "environment": environment_ref, "source_model": model_ref, "question": question_ref, "admissibility": admissibility_ref,
        "trust_review": review_ref, "axiom_policy": policy_ref, "decisions": decisions,
        "trusted_complete_export": template["export"], "independent_canonical_support": canonical,
        "proof_target_count": 8, "separate_definition_count": 4, "limitations": limits,
        "prior_assembly_refusal": prior_terminal,
        "question_rebinding": "The exact historical model-evidence link now points to the current independent Bool witness. All statements, premises, locators and model scope retain their original bytes.",
    }))
    print(json.dumps(result))


if __name__ == "__main__":
    main()
