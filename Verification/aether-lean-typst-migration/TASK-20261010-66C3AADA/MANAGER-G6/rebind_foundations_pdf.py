"""Prepare and commit a same-native Foundations PDF input handoff."""

import argparse
from copy import deepcopy
import json
import subprocess
import sys

from task_operations import ACTOR, MANAGER, ROOT, artifact, encoded, event, keep, read, ref, state


NATIVE_TOOLS = ["spawn_agent", "list_agents", "send_message", "followup_task", "interrupt_agent"]


def prepare(slot, revision, roster):
    t = state()
    assert t["revision"] == revision
    o = t["orchestration"]
    aid = "G6-FOUNDATIONS-" + slot
    a = o["assignments"][aid]
    assert a["state"] == "completed" and a["round"] == 5
    assert roster["tool"] == "collaboration.list_agents"
    running = [r["agent_name"] for r in roster["result"]["agents"] if r["agent_status"] == "running"]
    assert ACTOR in running and a["native_id"] not in running
    available = 4 - len(running)
    assert available > 0
    s = o["subtasks"]["FOUNDATIONS"]
    assert s["round"] == 6 and s["baseline"]["dependencies"][-1] == "PDF-RUNTIME-REFRESH"
    baseline = artifact(t, "baseline_" + s["digest"])
    common = s["baseline"]["inputs"][1]
    common_value = json.loads(read(common))
    own_checkpoint = a["observations"][-1]["changes"][0]
    read(own_checkpoint)
    assert own_checkpoint["path"].startswith(a["fit"]["writes"][0] + "/")
    old_contract = ref(MANAGER / (aid + "-contract.json"))
    c = json.loads(read(old_contract))

    raw_catalog = subprocess.check_output([
        str(ROOT / ".venv/bin/python"), "-B",
        str(ROOT / ".agents/skills/manage-subagent-roles/scripts/role_catalog.py"),
        "--repo-root", str(ROOT), "list", "--format", "json",
    ], cwd=ROOT)
    catalog = json.loads(raw_catalog)
    assert catalog["index_status"] == "current" and not catalog["invalid_roles"]
    catalog_ref = keep(f"{aid}-pdf-catalog-r{revision}.json", raw_catalog)
    selected = next(r for r in catalog["valid_roles"] if r["name"] == a["role"]["name"])
    role = deepcopy(a["role"])
    role["catalog"] = catalog_ref
    assert (role["agents_path"], role["role_path"], role["agents_sha256"], role["role_sha256"]) == (
        selected["agents_file"], selected["role_file"], selected["agents_sha256"], selected["role_sha256"],
    )
    assert ref(role["agents_path"])["sha256"] == role["agents_sha256"]
    assert ref(role["role_path"])["sha256"] == role["role_sha256"]

    contract_name = aid + "-pdf-resume-contract.json"
    fit = deepcopy(a["fit"])
    paths = [
        baseline["path"], common["path"], catalog_ref["path"], own_checkpoint["path"],
        (MANAGER / contract_name).relative_to(ROOT).as_posix(),
        *[r["path"] for r in s["baseline"]["inputs"] + common_value["selected_inputs"]],
    ]
    for path in paths:
        if not any(path == r or path.startswith(r.rstrip("/") + "/") for r in fit["reads"]):
            fit["reads"].append(path)
    assert fit["writes"] == c["writes"] and fit["objective"] == s["baseline"]["objective"]
    c.update(
        role=role, baseline=baseline, inputs=s["baseline"]["inputs"], common_packet=common,
        previous_contract=old_contract, own_sealed_science=own_checkpoint,
        active_pdf_runtime=common_value["active_pdf_runtime"], reads=fit["reads"],
        bootstrap="Read-only wake after the actual same-ID input handoff. Verify the exact new packet and send current acknowledgement. Wait for committed reads, fresh actual admission/consumer/checkpoints and separate substantive release.",
    )
    contract = keep(contract_name, encoded(c))
    context = [baseline, *s["baseline"]["inputs"], own_checkpoint, contract]
    runtime = keep(f"{aid}-pdf-roster-r{revision}.json", encoded({
        "roster": roster, "available_slots": available, "depth": 2, "tools": NATIVE_TOOLS,
        "binding": a["native_id"], "selection": "Same exact previously observed native worker and selected gpt-6.1-sol/max.",
    }))
    prepared = keep(f"{aid}-pdf-rebind-prepared.json", encoded({
        "task_revision": revision, "assignment": aid, "native_id": a["native_id"],
        "role": role, "fit": fit, "runtime": {"tools": NATIVE_TOOLS, "depth": 2, "available_slots": available, "evidence": [runtime]},
        "context": context, "contract": contract, "previous_checkpoint": own_checkpoint,
    }))
    print(json.dumps({"prepared": prepared, "native_id": a["native_id"], "context": context, "contract": contract}))


def commit(slot, revision, observation):
    t = state()
    assert t["revision"] == revision
    aid = "G6-FOUNDATIONS-" + slot
    p = json.loads((MANAGER / (aid + "-pdf-rebind-prepared.json")).read_bytes())
    a = t["orchestration"]["assignments"][aid]
    assert a["state"] == "completed" and a["native_id"] == p["native_id"]
    assert observation["tool"] == "collaboration.send_message" and observation["native_id"] == a["native_id"]
    assert observation["context"] == p["context"] and observation["prepared_revision"] == p["task_revision"]
    current_baseline = t["orchestration"]["subtasks"]["FOUNDATIONS"]["digest"]
    assert current_baseline == p["context"][0]["sha256"]
    witnessed = keep(aid + "-pdf-input-delivery.json", encoded(observation))
    data = {
        "assignment_id": aid, "role": p["role"], "fit": p["fit"], "runtime": p["runtime"], "context": p["context"],
        "receipt": {
            "tool": observation["tool"], "native_id": p["native_id"], "artifact_sha256s": [r["sha256"] for r in p["context"]],
            "evidence": f"Actual non-waking native send_message for the exact same-ID packet. Sender outcome and full digest set retained at {witnessed['path']} SHA-256 {witnessed['sha256']}. Recipient observation is a separate gate.",
        },
        "reason": "Bind the separately verified current PDF runtime and this solver's own sealed science while preserving exact unchanged science, role and write scope.",
    }
    after = event(
        revision, "assignment.inputs", data,
        f"Committed the exact PDF-only input handoff to the existing Foundations solver {slot}.",
        f"Actual same-ID send and exact current packet are bound by SHA-256 {witnessed['sha256']}.",
        "Wake the exact existing solver to verify current reads, admission, separate runtime consumer checks and collaboration.",
    )
    a = after["orchestration"]["assignments"][aid]
    assert a["native_id"] == p["native_id"] and a["round"] == 6 and a["state"] == "active"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("operation", choices=["prepare", "commit"])
    parser.add_argument("slot", choices=["A", "B"])
    parser.add_argument("--revision", required=True, type=int)
    args = parser.parse_args()
    (prepare if args.operation == "prepare" else commit)(args.slot, args.revision, json.load(sys.stdin))
