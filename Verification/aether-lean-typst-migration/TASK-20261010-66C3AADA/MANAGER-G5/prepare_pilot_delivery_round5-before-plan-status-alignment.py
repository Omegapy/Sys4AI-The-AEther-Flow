"""Conditional evidence-only R5 pilot preparation after actual current R8 verification.

Before execution, align the selected final handoff/result field names with the actual
returned R8 packet. This source creates no authority, invokes no native producer,
and cannot activate or wake the pilot. Fresh role/settings/capacity remain separate.
"""
from team import *
from track_progress import call, PLAN

s = state()
o = s["orchestration"]
st = o["subtasks"]["PILOT-DELIVERY"]
a = o["assignments"]["G5-PILOT-DELIVERY"]
assert st["round"] == 4 and a["state"] == "completed"
assert o["writer"] == "/root/migration_manager_g5" and o["generation"] == 5
assert o["stage"] == "active"
assert a["native_id"] == "/root/migration_manager_g5/pilot_delivery"
assert st["baseline"]["category"] == "generic" and len(st["baseline"]["criteria"]) == 6
assert len(st["baseline"]["writes"]) == 2 and a["fit"]["writes"] == st["baseline"]["writes"]
sys.path.insert(0, str(ROOT / ".agents/skills/agent-task/scripts"))
import orchestration_state as owner

upstream = []
for dep in [*st["baseline"]["dependencies"], "DELIVERY-CHECK"]:
    verified = owner.verified_current(o, dep, s, ROOT, TASKDIR)
    if dep == "PROJECTOR":
        assert verified["round"] == 8 and verified["result_id"] == "G5-RESULT-PROJECTOR-R8"
    upstream.extend(artifact_ref(x) for x in o["results"][verified["result_id"]]["artifact_ids"])
    upstream.extend(verified["inspection"])
plan_show = call(["show", PLAN])
plan = plan_show["data"]["canonical"]
assert plan_show["plan"]["validation_status"] == "valid"
units = [next(t for t in plan["tasks"] if t["task_id"] == x) for x in ("TASK-012", "TASK-013")]
assert units[0]["status"] == "in_progress" and units[1]["status"] in ("blocked", "planned")
assert [c for u in units for c in u["acceptance_criteria"]] == st["baseline"]["criteria"]

def keep(name, value):
    p = BASE / name
    with p.open("x") as f:
        json.dump(value, f, indent=2)
        f.write("\n")
    return ref(p)

plan_ref = keep("pilot-plan-context-round5.json", {
    "plan_id": PLAN, "revision": plan["revision"], "sha256": plan_show["plan"]["sha256"], "units": units,
    "scope": "Actual original012 active after genuine009 verification; original013 remains gated. "
    "Exact six criteria and original verification steps retained, no new plan approval."
})
cat = json.loads(subprocess.check_output([
    PYTHON, "-B", ".agents/skills/manage-subagent-roles/scripts/role_catalog.py",
    "--repo-root", ".", "list", "--format", "json"
], text=True))
assert cat["index_status"] == "current" and not cat["invalid_roles"]
catalog_ref = keep("catalog-G5-PILOT-DELIVERY-round5.json", cat)
x = next(x for x in cat["valid_roles"] if x["name"] == "physics-delivery-engineer")
role = dict(name=x["name"], agents_path=x["agents_file"], role_path=x["role_file"],
            agents_sha256=x["agents_sha256"], role_sha256=x["role_sha256"], catalog=catalog_ref)
assert all(role[k] == a["role"][k] for k in ("name", "agents_sha256", "role_sha256"))
for p, h in (("agents_path", "agents_sha256"), ("role_path", "role_sha256")):
    assert ref(role[p])["sha256"] == role[h]
research = ROOT / "Research/Problems/observer-rest-projector"
preimages = []
for p in sorted(research.rglob("*")):
    assert not p.is_symlink()
    if p.is_file():
        preimages.append(ref(p))
preimage_ref = keep("pilot-research-preimages-round5.json", {
    "root": str(research.relative_to(ROOT)), "files": preimages, "count": len(preimages),
    "scope": "Exact current Research preimages; preserve immutable copies before necessary updates."
})
old_result = artifact_ref("G5-PILOT-DELIVERY-R4-RESULT")
terminal_ref = artifact_ref("G5-PROJECTOR-IMPL-R8-RESULT")
terminal = json.loads((ROOT / terminal_ref["path"]).read_bytes())
result = json.loads((ROOT / terminal["result"]["path"]).read_bytes())
positive = json.loads((ROOT / result["positive_stage"]["path"]).read_bytes())
assert terminal["positive_formal"] == result["positive_formal"]
assert ref(result["positive_formal"]["path"]) == result["positive_formal"]
assert len(plan["requirements"]) == 33 and len(plan["tasks"]) == 34
assert o["assignments"]["G5-PROJECTOR-IMPL"]["state"] == "completed"
assert o["assignments"]["G5-PROJECTOR-RB"]["state"] == "completed"
sources = [
    *upstream, artifact_ref("G5-PROJECTOR-SEN-R8-SYNTHESIS"),
    artifact_ref("G5-PROJECTOR-RB-R8-INTEGRATED-REVIEW"), terminal_ref,
    terminal["result"], result["positive_formal"], result["final_positive_reopen"],
    result["independent_scientific_review"], result["independent_nonvacuity_review"],
    *positive["exports"], positive["target"], positive["target_approval"],
    positive["environment"], positive["source_model"], result["resources"],
    result["restoration_and_preservation"], *result["negatives"],
    old_result, preimage_ref, plan_ref
]
vroot = ROOT / "Verification/aether-lean-typst-migration" / TASK
sources += [ref(p) for p in [
    vroot / "work/G5-PROJECTOR-TARGETS/four-module-r10/question.json",
    vroot / "work/G5-PROJECTOR-TARGETS/four-module-r10/admissibility.json",
    ROOT / "aether-flow-ontology/lean/AEtherFlow/GRBenchmark/RestSpace.lean",
    ROOT / "aether-flow-ontology/lean/AEtherFlow/GRBenchmark/RestProjectorModel.lean",
    *[ROOT / "aether-flow-ontology/publication/shared" / n for n in
      ("paper.typ", "notation.typ", "bibliography.yml", "pins.json", "README.md")],
    ROOT / "control_records/physics/native-delivery-profiles/delivery-r9.json",
    *[ROOT / "tools/physics" / n for n in
      ("build.py", "native_delivery.py", "native_pdf.py", "records_v2.py",
       "source_records.py", "formal_check.py", "run_confined.py",
       "schema/research-manifest-v2.json", "schema/artifact-manifest-v2.json",
       "schema/native-delivery-v1.json")],
    ROOT / "docs/physics-research-records.md", ROOT / "docs/physics-builds-and-recovery.md",
    BASE / "projector-final-four-module-r8-manager-assessment.json",
    BASE / "pilot-delivery-round5-conditional-instructions.md"
]]
sources = list({(r["path"], r["sha256"]): r for r in sources}.values())
for r in sources:
    assert ref(r["path"]) == r
    assert (ROOT / r["path"]).stat().st_size <= 250000
paragraphs = (BASE / "pilot-delivery-round5-conditional-instructions.md").read_text().split("\n\n")
assert paragraphs[1].startswith("This is conditional preparation only.")
paragraphs[1] = (
    f"Original PROJECTOR round8 is genuinely verified at Task{s['revision']} and the supported plan "
    f"transition{plan['revision']} activates originalTASK-012. This exact contract binds their current owner "
    "evidence. Continue only SAME G5-PILOT-DELIVERY after normal material input/read/checkpoint/"
    "NEW release gates. Preserve the original generic category, accountable owner, two existing "
    "write roots and all six criteria; no new science or independent self-correspondence claim."
)
instructions = "\n\n".join(paragraphs)
bl = copy.deepcopy(st["baseline"])
contract = dict(task_id=TASK, execution_id="EXEC-LEAN-TYPST-20261010", generation=5,
                assignment_id=a["assignment_id"], native_id=a["native_id"], subtask="PILOT-DELIVERY",
                round=5, role=role, objective=bl["objective"], category=bl["category"],
                criteria=bl["criteria"], reads=bl["reads"], writes=bl["writes"],
                protected=bl["protected"], sources=sources, instructions=instructions,
                deliverable=bl["deliverable"], stop=bl["stop"],
                required_reads=["SOUL.md", "ROLE.md", "SPECS.md", "README.md",
                                role["agents_path"], role["role_path"],
                                ".agents/skills/communication/SKILL.md",
                                ".agents/skills/communication-physics-writing/SKILL.md",
                                ".agents/skills/communication-physics-writing/references/lean-typst-publication.md",
                                ".agents/skills/collaborate/SKILL.md",
                                "Policies/physics-research.md", "Policies/physics-publication.md"])
cp = keep("contract-G5-PILOT-DELIVERY-round5.json", contract)
memory = next(r for r in bl["inputs"] if r["path"].endswith("pilot-memory-context.json"))
bl["inputs"] = [artifact_ref("G5-POLICY-PILOT-DELIVERY"), cp, memory, plan_ref,
                artifact_ref("G5-SEQUENCING-ADOPTION")]
fit = copy.deepcopy(a["fit"])
fit.update(rationale="Same original accountable delivery owner refreshes affected exact formal/result/"
           "correspondence/delivery bindings after genuine current original009 verification. "
           "No new scientific choice, team reduction or independent self-review claim.",
           reads=bl["reads"], writes=bl["writes"], deliverable=bl["deliverable"], stop=bl["stop"])
prepared = keep("pilot-delivery-round5-prepared.json", {
    "baseline": bl, "role": role, "fit": fit, "contract": cp, "native_id": a["native_id"],
    "research_preimages": preimage_ref, "original_completed_result": old_result,
    "scope": "Evidence-only preparation; no canonical mutation/native wake. Actual same-owner revise, "
    "material message/input, fresh role/settings/capacity, reads/checkpoints and new release required."
})
print(json.dumps({"prepared": prepared, "contract": cp, "sources": len(sources),
                  "preimages": len(preimages), "criteria": len(bl["criteria"]),
                  "writes": bl["writes"]}), flush=True)
