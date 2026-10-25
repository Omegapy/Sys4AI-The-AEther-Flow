"""Prepare exact final-stage inputs only after real same-RB stop/registration.

No canonical event, native wake, scientific validator or producer is invoked.
Arguments are actual registered RB artifact ID, manager inspection path and
actual terminal-roster evidence path. Fresh capacity/settings remain a separate
pre-event obligation.
"""
from team import *
import argparse
import importlib.util

ap = argparse.ArgumentParser()
ap.add_argument("--review-artifact", required=True)
ap.add_argument("--inspection", required=True)
ap.add_argument("--terminal-evidence", required=True)
args = ap.parse_args()
s = state()
o = s["orchestration"]
st = o["subtasks"]["PROJECTOR"]
assert s["status"] == "open" and o["stage"] == "active"
assert o["writer"] == "/root/migration_manager_g5" and o["generation"] == 5
assert st["round"] == 6
assert st["digest"] == "aaf667d10a3243535aa0c8541ea22d04274d0bbcc4d84960fe377e5e3b9d1347"
rb = o["assignments"]["G5-PROJECTOR-RB"]
a = o["assignments"]["G5-PROJECTOR-IMPL"]
assert rb["state"] == a["state"] == "completed"
assert rb["native_id"] == "/root/migration_manager_g5/projector_rb"
assert a["native_id"] == "/root/migration_manager_g5/projector_impl"
for owner in (rb, a):
    latest = owner["observations"][-1]
    rows = latest["receipt"]["result"]["agents"]
    row = next(x for x in rows if x["agent_name"] == owner["native_id"])
    status = row["agent_status"]
    assert status == "completed" or isinstance(status, dict) and "completed" in status
    for r in latest["changes"]:
        assert ref(r["path"]) == r

sys.path.insert(0, str(ROOT / ".agents/skills/agent-task/scripts"))
sp = importlib.util.spec_from_file_location(
    "current_orch_impl_final_r6", ROOT / ".agents/skills/agent-task/scripts/orchestration_state.py")
ow = importlib.util.module_from_spec(sp)
sys.modules[sp.name] = ow
sp.loader.exec_module(ow)
acceptance = o["acceptances"]["G5-ACCEPTANCE-PROJECTOR-R6"]
ow.synthesis_current(o, acceptance["synthesis_id"], s, ROOT, TASKDIR)
registered = o["artifacts"][args.review_artifact]
assert registered["assignment_id"] == "G5-PROJECTOR-RB"
rr = artifact_ref(args.review_artifact)
review = json.loads((ROOT / rr["path"]).read_bytes())
assert rr in rb["observations"][-1]["changes"] or any(
    r["sha256"] == rr["sha256"] for r in rb["observations"][-1]["changes"])
positive_terminal = artifact_ref("G5-PROJECTOR-IMPL-R6-POSITIVE")
terminal = json.loads((ROOT / positive_terminal["path"]).read_bytes())
pr = terminal["positive_handoff"]
positive = json.loads((ROOT / pr["path"]).read_bytes())
assert positive["acceptance"] == "G5-ACCEPTANCE-PROJECTOR-R6"
assert positive["source"]["sha256"] == "f4d497498c00c2e56772f1a985a9ffaaaab91e86010407d07cd21f6ba7f326da"
assert ref(positive["source"]["path"]) == positive["source"]
reviews = [review["scientific_review"], review["nonvacuity_review"]]
for r in reviews:
    assert ref(r["path"]) == r
    leaf = json.loads((ROOT / r["path"]).read_bytes())
    assert leaf["owner"]["binding"]["assignment"] == "G5-PROJECTOR-RB"
    assert leaf["owner"]["binding"]["actor"] == rb["native_id"]
    assert leaf["decision"] == "approved" and not leaf["recovery_claim"]
    assert leaf["target"] == positive["target"]
    assert leaf["source_model"] == positive["source_model"]
    assert leaf["exports"] == positive["exports"]

def keep(name, value):
    p = BASE / name
    with p.open("x") as f:
        json.dump(value, f, indent=2)
        f.write("\n")
    return ref(p)

cat = json.loads(subprocess.check_output(
    [PYTHON, "-B", ".agents/skills/manage-subagent-roles/scripts/role_catalog.py",
     "--repo-root", ".", "list", "--format", "json"], text=True))
role = copy.deepcopy(a["role"])
row = next(x for x in cat["valid_roles"] if x["name"] == role["name"])
for k in ("agents_sha256", "role_sha256"):
    assert row[k] == role[k]
for p, h in (("agents_path", "agents_sha256"), ("role_path", "role_sha256")):
    assert ref(role[p])["sha256"] == role[h]
role["catalog"] = keep("catalog-projector-implementer-final-round6.json", cat)
prep = BASE / "projector-implementer-final-round6-preparation.md"
paragraphs = prep.read_text().split("\n\n")
assert paragraphs[1].startswith("This is conditional preparation only.")
paragraphs[1] = (
    "The same RB is actually stopped and its exact integrated review is registered as "
    + args.review_artifact + " SHA256 " + rr["sha256"]
    + ". Genuine current scientific/nonvacuity leaves " + reviews[0]["sha256"]
    + " and " + reviews[1]["sha256"]
    + " bind the completed positive typed stage. G5-ACCEPTANCE-PROJECTOR-R6 remains current. "
    "This contract binds actual returned evidence. Material input commitment, fresh reads, "
    "admitted checkpoints and a NEW release still precede work. Preserve all original criteria.")
instructions = "\n\n".join(paragraphs)
ip = BASE / "projector-implementer-final-round6-instructions.md"
with ip.open("x") as f:
    f.write(instructions)
old = json.loads((BASE / "contract-G5-PROJECTOR-IMPL-positive-round6.json").read_bytes())
extras = list(old["additional_context"]) + [
    positive_terminal, pr, positive["typed_successors"], positive["resources"],
    positive["history"], rr, *reviews, ref(args.inspection),
    ref(args.terminal_evidence), ref(ip), ref(prep)]
unique = {}
for r in extras:
    assert ref(r["path"]) == r
    unique[(r["path"], r["sha256"])] = r
extras = list(unique.values())
perspective = (
    "Same distinct implementer performs genuine current formal positive publication and both "
    "causal-negative validations using returned genuine RB leaves and retained native evidence; "
    "preserves historical restorations/resources without new native production or source mutation.")
cp = copy.deepcopy(old)
cp.update(role=role, baseline=baseline_ref("PROJECTOR"),
          inputs=st["baseline"]["inputs"], additional_context=extras,
          instructions=instructions, perspective=perspective,
          criteria=st["baseline"]["criteria"],
          deliverable="Immutable full current original009 result with actual positive acceptance, "
          "both causal semantic rejections, exact restoration/resource applicability, all three "
          "criteria, preservation, participant checkpoints and real terminal receipts.",
          stop="Stop after the complete current final result or a concrete actual owner/reader "
          "failure; every owned process terminal and writes stopped before manager verification.")
cpr = keep("contract-G5-PROJECTOR-IMPL-final-round6.json", cp)
fit = copy.deepcopy(a["fit"])
fit.update(rationale=perspective, deliverable=cp["deliverable"], stop=cp["stop"])
assert fit["writes"] == ["Verification/aether-lean-typst-migration/" + TASK + "/work/G5-PROJECTOR-IMPL"]
observation = keep("native-projector-implementer-final-round6-preparation.json", {
    "same_native": a["native_id"], "retained_impl_terminal": a["observations"][-1],
    "retained_rb_terminal": rb["observations"][-1],
    "actual_supplied_rb_terminal_evidence": ref(args.terminal_evidence),
    "limits": "Preparation only. Fresh actual roster/capacity/settings and role reads are "
    "required before the material input event. No omitted native is invented as present."})
runtime = copy.deepcopy(a["runtime"])
runtime["evidence"] = [observation]
payload = dict(assignment_id=a["assignment_id"], role=role, fit=fit, runtime=runtime,
               context=[baseline_ref("PROJECTOR"), *st["baseline"]["inputs"], *extras, cpr],
               reason="Actual stopped genuine final RB review completes the independent-owner "
               "prerequisite for the same distinct implementer's final current positive and "
               "causal-negative acceptance, with original scope and all criteria preserved.")
pending = keep("inputs-handoff-G5-PROJECTOR-IMPL-final-round6-pending.json", payload)
print(json.dumps({"contract": cpr, "instructions": ref(ip), "pending": pending,
                  "context_count": len(payload["context"]),
                  "limits": "No canonical event, native wake or substantive release performed."}), flush=True)
