"""Serial exact senior reconciliation, registration and manager acceptance."""
from operate import *

source = ref(TASKDIR / "artifacts/orchestration/work/G5-CORPUS-SEN/round2/synthesis.json")
assert source["sha256"] == "61369f4c94ad8bee32c2a69633285a400f466a6f263c5ce9bbeb93acaaa7fe5e"
inspection_ref = ref(BASE / "corpus-manager-SEN-round2-inspection.json")
assert inspection_ref["sha256"] == "e695154fd91c43e2292251d318f23af6f73e24bb7dcf423fc4455c3612370a6b"
inspection = json.loads((ROOT / inspection_ref["path"]).read_bytes())
final = json.loads((ROOT / source["path"]).read_bytes())
terminal_ref = ref(BASE / "corpus-SEN-round2-terminal-observation.json")
terminal = json.loads((ROOT / terminal_ref["path"]).read_bytes())
s = state()
o = s["orchestration"]
assert s["revision"] == 1013 and s["status"] == "open" and o["stage"] == "active"
assert o["writer"] == "/root/migration_manager_g5" and o["generation"] == 5
assert inspection["status"] == "passed_for_current_proposal_acceptance_only"
assert inspection["handoff"] == source and inspection["terminal_observation"] == terminal_ref
assert terminal["writer_terminal"]["exit_code"] == 0
assert terminal["process_observation"]["exit_code"] == 1
assert terminal["process_observation"]["stdout"] == ""
a = o["assignments"]["G5-CORPUS-SEN"]
assert a["state"] == "active" and a["round"] == 2
assert a["native_id"] == "/root/migration_manager_g5/corpus_senior"
receipt = terminal["receipt"]
status = next(x["agent_status"] for x in receipt["result"]["agents"] if x["agent_name"] == a["native_id"])
assert isinstance(status, dict) and set(status) == {"completed"}
sys.path.insert(0, str(ROOT / ".agents/skills/agent-task/scripts"))
import orchestration_state as owner

st = owner.current_subtask(o, "CORPUS-INVENTORY", s, ROOT, TASKDIR)
candidates = owner.candidate_set(o, "CORPUS-INVENTORY", s, ROOT, TASKDIR)
reviews = owner.review_set(o, "CORPUS-INVENTORY", candidates, ROOT, TASKDIR)
assert set(candidates) == set(final["candidate_ids"])
assert set(reviews) == set(final["review_ids"])
assert final["baseline"]["sha256"] == st["digest"] and st["round"] == 2
assert [x["criterion"] for x in final["criteria"]] == st["baseline"]["criteria"]
assert not st["active_conflicts"]


def keep(name, value):
    path = BASE / name
    with path.open("x") as stream:
        json.dump(value, stream, indent=2)
        stream.write("\n")
    return ref(path)


policy = TASKDIR / "artifacts/orchestration/G5-POLICY-CORPUS-INVENTORY.json"
prefix = [PYTHON, "-B", "-u", ".agents/skills/collaborate/scripts/collaborate.py",
          "--project-root", str(ROOT), "--task-path", str((TASKDIR / "task.json").relative_to(ROOT)),
          "--assignment", "MANAGER-G5", "--actor", "/root/migration_manager_g5",
          "--execution", "EXEC-LEAN-TYPST-20261010", "--generation", "5",
          "--policy-path", str(policy.relative_to(ROOT)), "--policy-sha256", ref(policy)["sha256"]]


def board(name, suffix):
    result = subprocess.run(prefix + suffix, capture_output=True, text=True)
    rr = keep(name, {"argv": result.args, "returncode": result.returncode,
                     "stdout": result.stdout, "stderr": result.stderr})
    assert result.returncode == 0 and result.stderr == "", rr
    return rr, json.loads(result.stdout)


digest_ref, digest = board("corpus-SEN-round2-final-manager-digest.json",
                           ["digest", "--subtask", "CORPUS-INVENTORY", "--items", "20"])
assert digest["remaining"] == 0 and digest["items"] == []
payload = keep("corpus-SEN-round2-final-snapshot-payload.json",
               {"operation_id": "corpus-senior-r2-acceptance", "selected_ids": []})
snapshot_ref, snapshot = board("corpus-SEN-round2-final-snapshot-receipt.json",
                               ["snapshot", "--payload-file", payload["path"]])
board_ref = keep("corpus-manager-SEN-round2-board-disposition.json", {
    "task_revision": 1013, "synthesis": source, "inspection": inspection_ref,
    "digest": digest_ref, "snapshot_receipt": snapshot_ref, "snapshot": snapshot,
    "current_disposition": "No current eligible board message or pending material thread appears in the complete selected digest. Both disclosed incidents, mapped audit failures/corrections, current first assessments, historical root G05/original A repairs and D02 correction are explicitly retained in the current senior material dispositions and manager inspection.",
    "material_dispositions": final["material_dispositions"],
    "limits": "Empty current board coverage does not erase historical context, certify pristine independence or grant proof credit."
})
dispositions = {
    "retained": [
        "All 138 canonical concepts, 220 source qualifications, both current candidates and mapped passes, original crosswalk/coverage and complete home-owner workloads.",
        "All 452 mirrors, 602 selected packet row bindings, 106 open owner obligations and 16 additional consumer routes.",
        "Original source/GR boundary, corrected G04M/G05T, D02 specification, G48 support and narrow G06/G07 proof scope.",
        "Both distinct context incidents and unknowns, current first assessments, audit failures/corrections and original review/acceptance history."
    ],
    "omitted": ["Duplicate alternative organizational homes only; every associated source-local duty and both exact candidate versions remain attributable."],
    "differences": {
        "complementary": "Preserve the accepted fine concept/home partition and complete B source refinements with exact current two-candidate lineage.",
        "terminology": "Seven dispositions retain their original meanings; G48 is support only, not a third accepted theorem.",
        "scope": "All original later mathematical and specification duties remain real work; inventory and native draft establish no additional scientific outcome.",
        "evidence": "Select A's complete actual current-result dependencies against the Research register, preserving B's narrower prior projection and historical evidence. Reuse genuine successful readers only with exact current applicability.",
        "exclusive": "One coherent current selected inventory and finite map proposal; no unresolved incompatible commitment or parallel writer authority."
    },
    "assumptions": ["Original source assumptions and separately adopted GR benchmark remain distinct.", "Proposed prerequisite graphs remain distinct from actual accepted proof support and executable imports."],
    "interfaces": ["Exact selected index041066d5 and finite22reference implementation against unchanged map a1a65a95.", "Shared changes require actual stop/reconciliation, exact material input refresh, current reads and affected review."],
    "requirements": ["All three exact original014 criteria addressed at proposal scope; all33requirements/34units/nine papers retained."],
    "risks": ["Both exposure unknowns remain disclosed; no pristine-context claim.", "All106 open mathematical/specification obligations and later paper/publication gates remain outstanding."],
    "verification": ["Manager inspected complete current synthesis/dispositions/source, finite deltas and all ten actual native pages; genuine current draft promotion/freshness and actual native/writer completion observed.", "356 exact references/36749903 bytes match; all current inputs/prior files preserved. Manager nullable-key comparison failure retained and corrected without artifact changes.", "Current board digest empty; historical material separately disposed and exact snapshot retained."],
    "unresolved": []
}
artifact_id = "G5-CORPUS-SEN-R2-SYNTHESIS"
inspection_refs = [inspection_ref, terminal_ref, board_ref,
                   ref(BASE / "corpus-manager-SEN-round2-data-checkpoint.json"),
                   ref(BASE / "corpus-manager-SEN-round2-page-observation.json"),
                   final["material_dispositions"], final["implementation_contract"]]
steps = [
    ("observe-SEN-r2", "assignment.observe", {"assignment_id": "G5-CORPUS-SEN", "receipt": receipt,
                                            "changes": [source, inspection_ref, terminal_ref]}),
    ("artifact-SEN-r2", "artifact.register", {"artifact_id": artifact_id, "assignment_id": "G5-CORPUS-SEN", "source_path": source["path"]}),
    ("synthesis-SEN-r2", "synthesis.record", {"synthesis_id": final["synthesis_id"], "assignment_id": "G5-CORPUS-SEN",
       "candidate_ids": candidates, "review_ids": reviews, "baseline": st["digest"], "round": 2,
       "artifact_id": artifact_id, "dispositions": dispositions, "resolved_conflicts": []}),
    ("acceptance-SEN-r2", "acceptance.record", {"acceptance_id": "G5-ACCEPTANCE-CORPUS-R2",
       "synthesis_id": final["synthesis_id"], "inspection": inspection_refs})
]
assert state()["revision"] == 1013
for label, kind, data in steps:
    before = state()["revision"]
    spec = {"label": label, "kind": kind, "data": data,
            "summary": "Reconcile and accept the exact current corpus round2 senior synthesis.",
            "evidence": ["Exact final synthesis, all three criteria, complete current material dispositions, source/data/native/all-page/freshness and actual stopped owner inspected.",
                         "Manager inspection " + inspection_ref["path"] + " SHA256 " + inspection_ref["sha256"],
                         "Both exposure incidents and preserved failures remain attributable. No map implementation, new proof or full-plan completion inferred."],
            "next_step": "After actual acceptance helper terminal, prepare same separate implementer material inputs and fresh admission for the finite map integration; original014 verification and all later scope remain."}
    request = keep("corpus-" + label + "-request.json", spec)
    result = subprocess.run([PYTHON, "-B", "-u", str(BASE / "corpus_event.py"), request["path"]],
                            capture_output=True, text=True)
    raw = keep("corpus-" + label + "-wrapper-return.json",
               {"argv": result.args, "returncode": result.returncode,
                "stdout": result.stdout, "stderr": result.stderr})
    print(result.stdout, result.stderr, flush=True)
    assert result.returncode == 0, raw
    assert state()["revision"] == before + 1
print(json.dumps({"revision": state()["revision"], "acceptance": "G5-ACCEPTANCE-CORPUS-R2",
                  "scope": "Proposal accepted only; same implementer remains unawakened."}), flush=True)
