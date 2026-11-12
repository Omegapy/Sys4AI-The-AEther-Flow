"""Reopen exact positive Foundations comparison evidence for independent review."""

import argparse
import json
from pathlib import Path
import sys

from reserve_foundations_implementer import OWNER
from task_operations import MANAGER, ROOT, TASK, encoded, keep, read, ref, state

sys.path.insert(0, str(ROOT / "tools/physics"))
import formal_check
import records_v2
from source_records import reference


def load(row):
    return json.loads(read(row))


def inspect(path, digest):
    task = state()
    task_ref = ref(TASK)
    assert task["revision"] == 1681
    implementer = task["orchestration"]["assignments"][OWNER]
    result_ref = ref(path)
    assert result_ref["sha256"] == digest
    assert result_ref["path"].startswith(implementer["fit"]["writes"][0] + "/")
    result = load(result_ref)
    assert result["status"] == "positive_typed_evidence_pending_independent_scientific_and_nonvacuity_review"
    assert result["observed_task_revision"] == 1681
    assert result["binding"]["actor"] == implementer["native_id"] and result["binding"]["assignment"] == OWNER
    assert result["no_new_native_calls"] and result["no_public_acceptance_call"]
    assert result["independent_scientific_and_nonvacuity_approval"] == "pending"
    assert result["complete_candidate_read"] == result["complete_frozen_read"] == result["full_installed_environment_comparison"] == "passed"
    assert result["elapsed_seconds"] < 300 and result["peak_rss_bytes"] <= 4294967296
    assert result["adapter"] == ref("tools/physics/formal_check.py")
    preflight = load(ref(MANAGER / "foundations-first-layer-preimages-r1674.json"))
    assert result["current_source_preimages_preserved"] == preflight["sources"]
    for source in preflight["sources"]:
        reference(source)

    component = result["component"]
    assert component in ("logic", "decomposition")
    decisions = {row["kind"]: row for row in preflight["r2_targets"] if row["component"] == component}
    theorem_target = decisions["theorem"]
    assert result["target"] == theorem_target["target"] and result["model"] == theorem_target["source_model"]
    assert result["environment"] == theorem_target["environment"]
    assert result["current_approvals"] == [row["approval"] for row in decisions.values()]
    target = load(result["target"])
    statement = load(result["statement_target"])
    assert result["statement_target"] == decisions.get("mixed_statement", theorem_target)["target"]
    closure = load(result["input_closure"])
    formal_check._shape(closure, "input_closure")
    assert closure["environment"] == result["environment"] and closure["trusted_export"] == result["trusted_export"]
    original_operations = preflight["original_operations"][component]
    for phase, key in (("compile", "candidate_compile"), ("export", "candidate_export"), ("replay", "replay")):
        assert closure[key] == original_operations[phase]["record"]
        execution = load(closure[key])
        assert execution["sources"] == [result["source"]]
        assert execution["observation"] == original_operations[phase]["observation"]
        assert original_operations[phase]["original_terminal"]["exit_code"] == 0
    assert load(closure["candidate_export"])["output"] == result["candidate_raw_export"]
    assert load(closure["trusted_export"])["output"] == result["trusted_raw_export"]
    for row in (result["candidate_raw_export"], result["trusted_raw_export"]):
        reference(row)
    assert result["axioms"] and set(result["axioms"]) <= formal_check.ALLOWED_AXIOMS
    for kind, gate in result["gate_leaves"].items():
        leaf = load(gate)
        formal_check._shape(leaf, kind)
        assert leaf["target"] == result["target"]
    names = [row["declaration"] for row in target["declarations"]]
    assert names == theorem_target["declarations"]
    assert [locator["declaration"] for locator in result["theorem_locators"]] == names
    assert [locator["export"] for locator in result["theorem_locators"]] == result["theorem_exports"]
    definitions = [row["declaration"] for row in statement["declarations"] if row["declaration_kind"] == "definition"]
    assert [locator["declaration"] for locator in result["definition_locators"]] == definitions
    by_name = {row["declaration"]: row for row in result["declarations"]}
    assert set(by_name) == set(names + definitions) == set(result["owned_declarations"])
    source_lines = read(result["source"]).decode().splitlines()
    for locator in result["theorem_locators"] + result["definition_locators"]:
        name = locator["declaration"]
        is_definition = name in definitions
        selected = statement if is_definition else target
        target_ref = result["statement_target"] if is_definition else result["target"]
        assert locator["target"] == target_ref and locator["source"] == result["source"]
        expected = next(row for row in selected["declarations"] if row["declaration"] == name)
        leaf = load(locator["export"])
        records_v2.shape(locator, "locator")
        records_v2.shape(leaf, "declaration_export")
        for key in ("declaration", "module", "target", "source", "declaration_kind"):
            assert leaf[key] == locator[key]
        assert leaf["elaborated_type"] == expected["elaborated_type"]
        assert leaf["serializer"] == expected["serializer"]
        assert leaf["environment_closure"] == result["environment"] and leaf["run"] == closure["candidate_export"]
        assert leaf["exporter"] == selected["exporter"]
        assert by_name[name]["type_equal"] and by_name[name]["export"] == locator["export"]
        if is_definition:
            assert by_name[name]["definition_body_equal"] is True
        assert name.rsplit(".", 1)[-1] in source_lines[by_name[name]["source_line"] - 1]
        dep = load(leaf["declaration_dependencies"])
        formal_check._shape(dep, "dependencies")
        assert dep["export_run"] == closure["candidate_export"] and dep["trusted_export"] == closure["trusted_export"]
        assert dep["declaration"] == name
    excluded = load(result["write_exclusion"])
    assert excluded["target_approvals"] == result["current_approvals"]
    assert len(excluded["excluded_grants"]) == 4 and excluded["protected"]
    for operation in result["witness_operations"].values():
        assert operation["descendants_terminal"] and operation["exit_code"] == 0
        read(operation["original_observation"])
    assert ref(TASK) == task_ref
    outcome = keep(f"foundations-first-layer-{component}-manager-inspection-r1681.json", encoded({
        "status": "passed_typed_packet_inspection", "task": task_ref, "component": component, "result": result_ref,
        "driver": ref(Path(__file__).resolve()), "source": result["source"], "proof_target": result["target"],
        "statement_target": result["statement_target"], "source_model": result["model"],
        "theorem_exports": result["theorem_exports"], "definition_locators": result["definition_locators"],
        "closure": result["input_closure"], "actual_gates": result["gate_leaves"], "witness_scope": result["witness_scope"],
        "assessment": "Exact current typed packet references, schema, declaration coverage, source locators, retained compile/export/replay bindings, raw bytes and witness terminals independently inspected. Current integrated scientific/nonvacuity reviews and public proof acceptance remain due.",
    }))
    print(json.dumps(outcome))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("result_path")
    parser.add_argument("sha256")
    arguments = parser.parse_args()
    inspect(arguments.result_path, arguments.sha256)
