"""Exact metadata checks and attributed reuse of unchanged guard families."""
from pathlib import Path
import hashlib
import importlib.util
import json
import shutil
import sys

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[3]
STAGE = OUT / "isolated-delivery"
H = lambda raw: hashlib.sha256(raw).hexdigest()
sys.dont_write_bytecode = True
sys.path.insert(0, str(STAGE / ".agents/skills/ontology/scripts"))
from ontology_guards import digest
from ontology_guard_setup import coverage_manifest, _verify_evidence


def save(name, data):
    path = OUT / name
    path.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n")
    return {"path": str(path.relative_to(ROOT)), "sha256": H(path.read_bytes())}


def ref(path):
    return {"path": str(path.relative_to(ROOT)), "sha256": H(path.read_bytes())}


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


manifest = json.loads((OUT / "candidate-manifest.json").read_text())
for row in manifest["changes"]:
    assert H((ROOT / row["path"]).read_bytes()) == row["expected_sha256"]
    assert H((ROOT / row["candidate"]).read_bytes()) == row["sha256"]
    shutil.copyfile(ROOT / row["candidate"], STAGE / row["path"])
shutil.copytree(ROOT / ".agents/skills/task", STAGE / ".agents/skills/task", dirs_exist_ok=True)
metadata = load(STAGE / ".agents/skills/collaborate/scripts/collaboration_install.py", "candidate_install")
old = load(ROOT / ".agents/skills/collaborate/scripts/collaboration_install.py", "previous_install")
raw = (STAGE / ".agents/skills/collaborate/scripts/collaboration_task.py").read_bytes()
try:
    old.owner_profiles(raw)
except ValueError as exc:
    assert str(exc) == "owner-profiles-not-reviewed"
else:
    raise AssertionError("Old profile declaration unexpectedly accepted candidate")
profiles = metadata.owner_profiles(raw)
assert profiles["current"]["files"][".agents/skills/agent-task/scripts/task_state.py"] == manifest["changes"][1]["sha256"]
changed = raw.replace(manifest["changes"][1]["sha256"].encode(), b"0" * 64)
try:
    metadata.owner_profiles(changed)
except ValueError as exc:
    assert str(exc) == "owner-profiles-not-reviewed"
else:
    raise AssertionError("Unreviewed profile declaration accepted")
inventory = {str(p.relative_to(STAGE)): H(p.read_bytes()) for p in (STAGE / ".agents/skills/collaborate").rglob("*")
             if p.is_file() and "__pycache__" not in p.parts}
before = {str(p.relative_to(STAGE)): (H(p.read_bytes()), p.stat().st_mtime_ns) for p in STAGE.rglob("*") if p.is_file()}
assessment = metadata.assess_project(STAGE, expected_inventory=inventory)
assert assessment["ready"], assessment
after = {str(p.relative_to(STAGE)): (H(p.read_bytes()), p.stat().st_mtime_ns) for p in STAGE.rglob("*") if p.is_file()}
assert before == after
save("metadata-checks.json", {"status": "passed", "profile_declaration_sha256": metadata.PROFILES_SHA256,
     "old_metadata_rejects_new_profile": True, "changed_profile_rejected": True,
     "candidate_health": assessment, "assessment_preserved_bytes_and_mtimes": True,
     "scope": "Explicit reviewed inventory in isolated candidate delivery; no live renewal or publication."})

config = json.loads((ROOT / "ontology-advanced.yaml").read_text())
old_adapter_ref = config["profiles"]["guards"]["adapters"]
old_adapters = json.loads((ROOT / old_adapter_ref["path"]).read_text())
assert H((ROOT / old_adapter_ref["path"]).read_bytes()) == old_adapter_ref["sha256"]
contract_path = ROOT / config["profiles"]["guards"]["contract"]["path"]
candidate_adapters = coverage_manifest(STAGE, json.loads(contract_path.read_text()))
candidate_adapter_ref = save("candidate-adapters.json", candidate_adapters)
old_evidence_path = ROOT / "Verification/aether-complete-initialization/manager/g2/guard-family-evidence-final.json"
old_evidence = json.loads(old_evidence_path.read_text())
assert old_evidence["adapters_sha256"] == digest(old_adapters)
actual_path = OUT / "affected-family-evidence.json"
actual = json.loads(actual_path.read_text())
assert actual["status"] == "passed" and len(actual["observations"]) == 12
affected = {"memory", "task"}
for row in actual["observations"]:
    if row["case"] == "positive": assert row["adapters_sha256"] == digest(candidate_adapters)
reused = []
for family in sorted(set(candidate_adapters["families"]) - affected):
    assert candidate_adapters["families"][family] == old_adapters["families"][family]
    rows = [row for row in old_evidence["observations"] if row["family"] == family]
    assert len(rows) == 6
    reused.extend(rows)
combined = {"schema_version": 1, "status": "passed", "backend": "actual-selected-standards",
    "native_identity": "Synthetic isolated fixture receipts; no production actor authority inferred.",
    "adapters_sha256": digest(candidate_adapters), "observations": reused + actual["observations"],
    "qualification": {"fresh_families": sorted(affected), "fresh_case_count": 12,
        "unchanged_families": sorted(set(candidate_adapters["families"]) - affected), "reused_case_count": 36,
        "fresh_evidence": ref(actual_path), "reused_evidence": ref(old_evidence_path),
        "old_adapters": old_adapter_ref, "candidate_adapters": candidate_adapter_ref,
        "reuse_basis": "Each reused family retains its exact adapter path/hash/operation set. Original observations, whole-inventory digests and backend contexts remain unchanged. Guard engine, setup code, action contract and standards worker bytes are unchanged; fresh memory and Task cases cover the changed families. This is an attributed evidence composition, not a claim that the other six families reran."},
    "uncovered": old_evidence.get("uncovered", [])}
assert len(combined["observations"]) == 48
combined_ref = save("guard-family-evidence-candidate.json", combined)
# Verify through the unmodified existing owner. This is evidence validation,
# not an enabled-root repair preview or publication.
_verify_evidence(ROOT, combined_ref, candidate_adapters)
save("coverage-validation.json", {"status": "passed", "verification": combined_ref,
     "candidate_adapters": candidate_adapter_ref, "fresh_cases": 12, "reused_unchanged_cases": 36,
     "owner_validator": ref(ROOT / ".agents/skills/ontology/scripts/ontology_guard_setup.py"),
     "changed_families": sorted(affected), "no_root_mutation": True})
print("Metadata and attributed guard coverage passed.")
