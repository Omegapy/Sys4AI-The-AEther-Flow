"""Reopen one scoped project-owned guidance adoption and its original dependencies."""
from collections import Counter
from pathlib import Path
import hashlib
import json
import os
import re
import stat
import subprocess
import sys

ROOT = Path.cwd()
WORK = Path(__file__).resolve().parent.relative_to(ROOT)
TASK = Path("Tasks/Task-ther-flow-human-readable-research-workflow-plan-20261115-106-2026-11-15--13533EC8")
BINDING = TASK / "task.json"
BASELINE_HASH = "797b56a627dbbf4747976980d330c2cf04ef1ab147f3953bdf88ad7dd0bf05bc"
BASELINE = TASK / "artifacts/orchestration" / f"baseline_{BASELINE_HASH}.json"
EXECUTION = "EXEC-20261115-1065D00E-R2"
ACTOR = "/root/human_readable_manager_g2/writing_guidance"
MANAGER = "/root/human_readable_manager_g2"
TASK_ID = "TASK-20261115-13533EC8"
ASSIGNMENT = "guidance-worker"
SCOPE_FILE = WORK.parent.parent / "manager/g2-guidance-approved-design-scope.json"
REFERENCE = Path(".agents/skills/communication-physics-writing/references")
GUIDE = REFERENCE / "human-readable-v2.md"
PACKETS = REFERENCE / "human-readable-packets-v2.md"
ADAPTER = REFERENCE / "lean-typst-publication.md"
PARENT = Path(".agents/skills/communication/SKILL.md")
SKILL = REFERENCE.parent / "SKILL.md"
PROFILE = Path("Templates/physics/profiles.json")
POLICY = Path("Policies/physics-publication.md")
SPECS = Path("SPECS.md")
WORKFLOW = Path("docs/physics-workflow.md")
HISTORIC = Path("Verification/aether-initialization/governance")
LEGACY_ADOPTION = Path("Verification/aether-lean-typst-migration/TASK-20261010-66C3AADA/MANAGER-G3/policy-adoption-receipt.json")
ROUTE = Path("Tasks/Task-full-lean-4-and-typst-migration-2026-10-10--66C3AADA/artifacts/orchestration/work/G5-IF-SEN/owner-adoption-map.json")
ORIGINAL_DIGEST = "867498867ad42e02ae520b18b49b58834ca4c301fdb35920347987d92e777c87"
HISTORICAL_ADAPTER_DIGEST = "6f6b86430d2aaf1718f521007f85ecd907df32ed26dc9291438ee1a02b66522a"
CATALOG = Path(".agents/skills/manage-subagent-roles/scripts/role_catalog.py")
READ_CHECKS = {
    PARENT: "254c44865e4fca303c0810846b6b90a5de85fd406c045feba809cc1c0861a43e",
    SKILL: ORIGINAL_DIGEST,
    HISTORIC / "writing-adoption-result.json": "d22be38208cd6a3df03d69d851e5320af43de0ca4dc4a0c3d5964e9f7e692fab",
    ROUTE: "8dbe3e6b1b6cc3fbcd447b49b20616e7d3a47aa8e773bd05537d97fb8af66048",
}
SOURCE_ROOT = Path("aether-flow-ontology/lean/AEtherFlow/GRBenchmark")
SCIENCE = [SOURCE_ROOT / f"{name}.lean" for name in
           ("RestProjectorModel", "RestSpace", "Action", "MetricVariation", "EinsteinEquation")]
SCIENCE.extend([Path("Research/Problems/observer-rest-projector/migration-v2/exposition-final.typ"),
                Path("aether-flow-ontology/publication/aether_flow_dynamics.typ")])

def digest(data):
    return hashlib.sha256(data).hexdigest()

def ref(path):
    return {"path": path.as_posix(), "sha256": digest(path.read_bytes())}

def regular(path):
    resolved = path.resolve(strict=True)
    return ROOT / path == resolved and path.is_file() and not path.is_symlink()

def current():
    record = json.loads(BINDING.read_bytes())
    orchestration = record["orchestration"]
    assignment = orchestration["assignments"][ASSIGNMENT]
    assert record["task_id"] == TASK_ID and record["status"] == "open"
    assert orchestration["stage"] == "active" and orchestration["writer"] == MANAGER
    assert orchestration["manager_id"] == "HUMAN-READABLE-MANAGER-G2"
    assert orchestration["execution_id"] == EXECUTION and orchestration["generation"] == 2
    assert assignment["native_id"] == ACTOR and assignment["state"] == "active"
    assert assignment["generation"] == 2 and assignment["round"] == 1
    assert assignment["subtask_id"] == "WRITING-GUIDANCE"
    assert assignment["baseline"] == BASELINE_HASH == ref(BASELINE)["sha256"]
    baseline = json.loads(BASELINE.read_bytes())
    assert orchestration["subtasks"]["WRITING-GUIDANCE"]["baseline"] == baseline
    scope = json.loads(SCOPE_FILE.read_bytes())
    assert baseline["writes"] == [WORK.as_posix(), *scope["active_guidance_paths"]]
    assert assignment["fit"]["writes"] == baseline["writes"]
    for source in baseline["inputs"]:
        assert ref(Path(source["path"])) == source, source
    for name, filename in (("agents_sha256", "AGENTS.md"), ("role_sha256", "ROLE.md")):
        assert assignment["role_reads"][name] == ref(Path("Roles/physics-delivery-engineer") / filename)["sha256"]
    return record, assignment, baseline, scope

def entries(scope):
    rows = []
    for path in map(Path, scope["active_guidance_paths"]):
        staged = WORK / "staged" / path
        previous = WORK / "preimages" / path
        assert regular(staged), staged
        if path in (GUIDE, PACKETS):
            assert not os.path.lexists(previous)
            saved = None
            mode = None
        else:
            assert regular(previous)
            saved = ref(previous)
            mode = stat.S_IMODE(previous.stat().st_mode)
        staged_mode = stat.S_IMODE(staged.stat().st_mode)
        assert staged_mode == (mode if mode is not None else 0o644)
        rows.append({"live_path": path.as_posix(), "staged": ref(staged), "preimage": saved,
                     "expected": "present" if saved is not None else "absent",
                     "preimage_mode": mode, "target_mode": staged_mode})
    return rows

def check_rows(rows, live):
    for row in rows:
        path = Path(row["live_path"])
        assert path.parent.resolve(strict=True) == ROOT / path.parent and path.parent.is_dir()
        pair = row["staged"] if live else row["preimage"]
        if pair is None:
            assert not os.path.lexists(path), path
            continue
        assert regular(path), path
        mode = row["target_mode"] if live else row["preimage_mode"]
        assert ref(path)["sha256"] == pair["sha256"] and stat.S_IMODE(path.stat().st_mode) == mode, path

def check_reads(scope, rows, live):
    paths = {Path(row["live_path"]): Path(row["live_path"] if live else row["staged"]["path"]) for row in rows}
    def destination(path):
        return paths.get(path, path)
    def writing(path):
        return destination(path).read_text()
    guide = ref(destination(GUIDE))
    packet = ref(destination(PACKETS))
    links_checked = {}
    links = re.compile(r"\[[^\]\n]+\]\(([^\s)]+)\)")
    for row in rows:
        path = Path(row["live_path"])
        if path == PROFILE:
            continue
        previous = Path(row["preimage"]["path"]).read_text() if row["preimage"] else ""
        new_links = Counter(links.findall(writing(path))) - Counter(links.findall(previous))
        for link in new_links:
            target, _, anchor = link.partition("#")
            selected = Path(os.path.normpath(path.parent / target)) if target else path
            out = destination(selected)
            assert not re.match(r"[a-z]+:", link), link
            assert out.is_file() or out.is_dir(), (path, link, out)
            if anchor:
                headings = re.findall(r"^#+ (.+)$", out.read_text(), re.MULTILINE)
                anchors = [re.sub(r"[^-a-z0-9 ]", "", heading.lower()).replace(" ", "-") for heading in headings]
                assert anchor in anchors, (path, link, anchors)
        links_checked[path.as_posix()] = sum(new_links.values())
    for path in (ADAPTER, POLICY, SPECS, WORKFLOW, PROFILE):
        assert GUIDE.name in writing(path) and guide["sha256"] in writing(path), path
        assert PACKETS.name in writing(path), path
    for path in (ADAPTER, PROFILE):
        assert packet["sha256"] in writing(path), path
    adapter = writing(ADAPTER)
    order = ("../../communication/SKILL.md", "../SKILL.md), verifying its pin", "3. This project adapter.",
             "](human-readable-v2.md)", "](human-readable-packets-v2.md)", "6. The exact current assignment")
    assert [adapter.index(a) for a in order] == sorted(adapter.index(a) for a in order)
    assert ORIGINAL_DIGEST in adapter and ORIGINAL_DIGEST in writing(POLICY)
    assert "standalone LaTeX" in adapter and "PLAN-20261010-626FC890" in adapter
    assert "sha256" in scope["protected_core"] and ref(SKILL) == scope["protected_core"]
    assert ref(WORK / "preimages" / ADAPTER)["sha256"] == HISTORICAL_ADAPTER_DIGEST
    for path, expected in READ_CHECKS.items():
        assert ref(path)["sha256"] == expected, path
    receipt = json.loads((HISTORIC / "writing-adoption-result.json").read_bytes())
    past_policy = json.loads(LEGACY_ADOPTION.read_bytes())
    assert receipt["installed_skill"]["sha256"] == receipt["source"]["sha256"] == ORIGINAL_DIGEST
    assert any(entry["path"] == ADAPTER.as_posix() and entry["sha256"] == HISTORICAL_ADAPTER_DIGEST
               for entry in past_policy["outputs"])
    past_files = [ref(Path(item["path"]).relative_to("Projects/Sys4AI-The-AEther-Flow")) for item in receipt["evidence"]]
    assert [item["sha256"] for item in past_files] == [item["sha256"] for item in receipt["evidence"]]
    archived_source = Path(receipt["source"]["path"])
    source_present = archived_source.is_file()
    if source_present:
        assert ref(archived_source)["sha256"] == ORIGINAL_DIGEST
    route = json.loads(ROUTE.read_bytes())
    assert any(item["id"] == "policy-and-writing-adapter" and item["status"] == "authorized_scoped_project_authorship"
               for item in route["routes"])

    previous_profile = json.loads((WORK / "preimages" / PROFILE).read_bytes())
    selected = json.loads(writing(PROFILE))
    assert previous_profile.keys() == selected.keys()
    assert all(type(value) is type(selected[key]) for key, value in previous_profile.items())
    for key in ("schema_version", "modes", "outcomes", "status_dimensions", "preservation", "classification"):
        assert selected[key] == previous_profile[key], key
    assert selected["composition"].keys() == previous_profile["composition"].keys()
    assert selected["information_needs"][:len(previous_profile["information_needs"])] == previous_profile["information_needs"]
    assert ref(WORK / "preimages" / PROFILE)["sha256"] == scope["prior_profile"]["sha256"]
    assert "research-manifest-v2.json" in selected["records"] and "artifact-manifest-v2.json" in selected["records"]

    pack_bytes = destination(PACKETS).read_bytes()
    packet_lines = pack_bytes.splitlines(keepends=True)
    reconstruction_start = packet_lines.index(b"## Independent reconstruction\n")
    fidelity_start = packet_lines.index(b"## Technical fidelity\n")
    examples_start = packet_lines.index(b"## Worked authoring examples\n")
    selected_reader = b"".join(packet_lines[reconstruction_start:fidelity_start])
    assert reconstruction_start < fidelity_start < examples_start
    worked_markers = ("Observer rest-space projector", "Dynamics pointwise coefficient", "g(u,P(v))")
    assert all(marker not in writing(GUIDE) and marker.encode() not in selected_reader for marker in worked_markers)
    assert all(marker in writing(PACKETS) for marker in worked_markers)
    assert b"declared prerequisite" in selected_reader and b"reviewer supplied" in selected_reader
    assert "bound" in adapter and "section span and delivered bytes" in writing(GUIDE)
    for label in ("Authoring packet", "Independent reconstruction", "Technical fidelity", "Layout and current handoff"):
        assert label in writing(GUIDE), label
    for marker in (r"$c^2\ne0$", r"$\pi_{\mathrm{arg}}\ne0$", r"$G_{\mu\nu},g_{\mu\nu},T_{\mu\nu}$"):
        assert marker in writing(PACKETS), marker

    catalog_command = [".venv/bin/python", "-B", str(CATALOG), "--repo-root", ".", "validate", "--format", "json"]
    catalog_now = subprocess.check_output(catalog_command)
    saved_catalog = WORK / "role-catalog-before.json"
    assert catalog_now == saved_catalog.read_bytes()
    catalog_data = json.loads(catalog_now)
    assert not catalog_data["invalid_roles"] and catalog_data["index_status"] == "current"
    role_links = []
    for role in sorted(Path("Roles").glob("physics*/ROLE.md")):
        contents = role.read_text()
        claim_refs = [link for link in links.findall(contents) if link.endswith(ADAPTER.name)]
        assert len(claim_refs) == 1 and Path(os.path.normpath(role.parent / claim_refs[0])) == ADAPTER
        assert ORIGINAL_DIGEST in contents
        role_links.append({"role": ref(role), "agents": ref(role.parent / "AGENTS.md"),
                           "active_adapter": ref(destination(ADAPTER)), "original_skill": ref(SKILL)})
    assert len(role_links) == 5
    return {
        "exact_active_read_chain": [ref(PARENT), ref(SKILL), ref(destination(ADAPTER)), guide, packet],
        "role_catalog": ref(saved_catalog),
        "role_catalog_fingerprint": catalog_data["fingerprint"],
        "role_index": ref(Path("Roles/INDEX.md")),
        "affected_role_paths": role_links,
        "links_checked": links_checked,
        "legacy_route": ref(ROUTE),
        "legacy_adoption": ref(LEGACY_ADOPTION),
        "original_adoption": ref(HISTORIC / "writing-adoption-result.json"),
        "original_adoption_evidence": past_files,
        "archived_source_operand": {"path": archived_source.as_posix(), "present": source_present,
                                    "adopted_digest_reopened": ORIGINAL_DIGEST},
        "authority_inputs": json.loads(BASELINE.read_bytes())["inputs"],
        "original_adapter": ref(WORK / "preimages" / ADAPTER),
        "historical_profile": ref(WORK / "preimages" / PROFILE),
        "reader_rubric": {"pinned_file": packet, "start_line": reconstruction_start + 1,
                         "end_line": fidelity_start, "section_sha256": digest(selected_reader),
                         "worked_authoring_section_line": examples_start + 1},
        "example_sources": [ref(path) for path in SCIENCE],
    }

def main():
    live = sys.argv[1:] == ["live"]
    assert live or sys.argv[1:] == ["staged"]
    record, assignment, baseline, scope = current()
    rows = entries(scope)
    check_rows(rows, live)
    check = check_reads(scope, rows, live)
    check["validated_task_revision"] = record["revision"]
    check["state"] = "live" if live else "staged"
    print(json.dumps(check, indent=2, ensure_ascii=False))

if __name__ == "__main__":
    main()
