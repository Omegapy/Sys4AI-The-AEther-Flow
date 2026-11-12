"""Prepare and publish only the affected Foundations PDF input change."""

import argparse
from copy import deepcopy
import json

from task_operations import MANAGER, TASK, artifact, encoded, event, keep, read, ref, state


SID = "FOUNDATIONS"
PDF_SID = "PDF-RUNTIME-REFRESH"
PDF_ARTIFACT = "G6-PDF-RUNTIME-QUALIFICATION"
PREPARED = MANAGER / "foundations-pdf-resume-prepared.json"


def prepare(revision):
    task = state()
    o = task["orchestration"]
    assert (task["revision"], task["status"], o["stage"]) == (revision, "open", "active")
    s = o["subtasks"][SID]
    assert s["round"] == 5 and not s["active_conflicts"]
    assert all(o["assignments"]["G6-FOUNDATIONS-" + k]["state"] == "completed" for k in ("A", "B"))
    verified = o["subtasks"][PDF_SID]["verified"][-1]
    assert verified["result_id"] == "G6-RESULT-PDF-RUNTIME-REFRESH"
    pdf_result = artifact(task, PDF_ARTIFACT)
    pdf = json.loads(read(pdf_result))
    previous = s["baseline"]["inputs"][1]
    original = json.loads(read(previous))
    old_profile = json.loads((MANAGER / "pdf-refresh-inputs-v2.json").read_bytes())
    replacement = {
        "control_records/physics/native-delivery-profiles/delivery-r9.json": pdf["outputs"]["combined_runtime"],
        old_profile["old_pdf_profile"]["path"]: pdf["outputs"]["pdf_profile"],
        old_profile["old_pdf_qualification"]["path"]: pdf["outputs"]["pdf_qualification"],
    }
    archived = [r for r in original["selected_inputs"] if r["path"] in replacement]
    assert {r["path"] for r in archived} == set(replacement)
    disposition = ref(MANAGER / "pdf-material-notice-assessment-r1628.json")
    assert json.loads(read(disposition))["eligible"]
    new_instruction = (
        original["instructions"]
        + "\n## Current PDF qualification\n\n"
        + "Use the new combined runtime declared in this packet for native manuscript delivery. The original confined "
        + "Lean profile and its native qualification carry forward exactly. The new PDF qualification is a separate "
        + "current delivery result. Reopen the full combined runtime through the installed reader with your own actual "
        + "consumer binding before performing your current draft build and PDF inspection.\n\n"
        + "Preserve your own exact sealed round 5 proof attempts, result limits, editable sources and correspondence. "
        + "Rerun affected delivery and every-page checks. Use exact applicability to retain unchanged scientific and formal "
        + "evidence. Keep each incomplete proof or model obligation attributable. The identical common packet and independent "
        + "mapped first assessments remain in force.\n"
    )
    instruction = keep("foundations-instructions-pdf-resume.md", new_instruction.encode("utf-8"))
    replacements = {**replacement, original["instruction_reference"]["path"]: instruction}
    selected = [
        *[replacements.get(r["path"], r) for r in original["selected_inputs"]],
        *pdf["outputs"]["profile_shards"], pdf_result, disposition,
    ]
    by_path = {}
    for r in selected:
        read(r)
        assert r["path"] not in by_path or by_path[r["path"]] == r
        by_path[r["path"]] = r
    current = deepcopy(original)
    current.update(
        selected_inputs=list(by_path.values()), instructions=new_instruction, instruction_reference=instruction,
        previous_common_packet=previous, prior_baseline=artifact(task, "baseline_" + s["digest"]),
        active_pdf_runtime={
            "combined_runtime": pdf["outputs"]["combined_runtime"],
            "pdf_profile": pdf["outputs"]["pdf_profile"],
            "pdf_qualification": pdf["outputs"]["pdf_qualification"],
            "native_profile": pdf["native_provenance"]["prior_profile"],
            "native_qualification": pdf["native_provenance"]["prior_qualification"],
            "qualification_result": pdf_result,
            "qualified_subtask": PDF_SID,
        },
        prior_pdf_runtime_history=archived,
        pdf_transition="Only PDF delivery and current consumer applicability change. Original task, science, native proof profile, memory packet and review duties remain.",
    )
    data = encoded(current)
    assert len(data) <= 250000, len(data)
    assert current["workload_counts"] == original["workload_counts"]
    packet = keep("foundations-common-inputs-pdf-resume.json", data)
    baseline = deepcopy(s["baseline"])
    baseline["inputs"][1] = packet
    baseline["inputs"].append(pdf_result)
    baseline["dependencies"].append(PDF_SID)
    for r in baseline["inputs"]:
        read(r)
    outcome = keep(PREPARED.name, encoded({
        "status": "ready", "task": ref(TASK), "previous_baseline": current["prior_baseline"],
        "previous_common_packet": previous, "common_packet": packet, "baseline": baseline,
        "qualification_artifact": pdf_result, "material_assessment": disposition,
        "selected_refs": len(by_path), "workload_counts": current["workload_counts"],
    }))
    print(json.dumps(outcome))


def revise(revision):
    p = json.loads(PREPARED.read_bytes())
    assert ref(TASK) == p["task"]
    after = event(
        revision, "subtask.revise",
        {"subtask_id": SID, "baseline": p["baseline"],
         "reason": "Bind the actually verified PDF runtime to the current Foundations delivery and consumer phase. Preserve original science, exact native Lean evidence, six logical functions and both stopped sealed round 5 checkpoints."},
        "Revised only the affected Foundations PDF inputs after exact independent qualification.",
        f"The operative common input SHA-256 is {p['common_packet']['sha256']}. Original criteria, 63/41/21 workload and six slots remain.",
        "Send the exact new packet to both reconciled existing solvers, commit input handoffs, then wake each same native owner for current checks.",
    )
    s = after["orchestration"]["subtasks"][SID]
    assert s["round"] == 6 and s["baseline"] == p["baseline"]
    print(json.dumps(artifact(after, "baseline_" + s["digest"])))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("operation", choices=["prepare", "revise"])
    parser.add_argument("--revision", type=int, required=True)
    args = parser.parse_args()
    (prepare if args.operation == "prepare" else revise)(args.revision)
