"""Read-only guard preview and isolated provider checks for the exact bundle."""

import hashlib
import json
from pathlib import Path
import shutil
import sys
import tempfile
import time
from types import SimpleNamespace


STAGE = Path(__file__).resolve().parent
ROOT = STAGE.parents[3]
MANIFEST = STAGE / "recovery-manifest.json"
COLLABORATION = ".agents/skills/collaborate"
INSTALLATION = "control_records/collaboration-installation.json"
APP = ".agents/skills/ontology"
APP_MANIFEST = APP + "/assets/project-app/owner-compatibility.json"
sys.path.insert(0, str(ROOT / APP / "scripts"))
from ontology_guard_setup import _validate_bundle, preview_repair
from project_app_work import compatibility


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def bound(ref):
    path = ROOT / ref["path"]
    assert not path.is_symlink() and digest(path.read_bytes()) == ref["sha256"], ref["path"]
    return path


def save(name, value):
    with (STAGE / name).open("x") as handle:
        json.dump(value, handle, indent=2, sort_keys=True)
        handle.write("\n")


start = time.monotonic()
manifest = json.loads(MANIFEST.read_bytes())
changes = {row["path"]: row for row in manifest["changes"]}
selected = []
for relative, row in changes.items():
    before = bound(row["before"]) if row["before"] else None
    target = ROOT / relative
    if before is None:
        assert not target.exists() and not target.is_symlink()
    else:
        assert target.read_bytes() == before.read_bytes()
    candidate = bound(row["after"])
    selected.append({
        "path": relative,
        "expected_sha256": row["before"]["sha256"] if before else None,
        "sha256": row["after"]["sha256"],
        "content": candidate.read_text(),
    })
_validate_bundle(ROOT, {"payload": {"changes": selected}})

guard_changes = [
    row for row in selected
    if row["path"].startswith((".agents/skills/agent-task/scripts/", "control_records/ontology/guard-bootstrap/"))
    or row["path"] == "ontology-advanced.yaml"
]
preview_path = STAGE / "guard-preview.json"
if preview_path.exists():
    preview = json.loads(preview_path.read_bytes())
    assert preview["old_config_sha256"] == digest((ROOT / "ontology-advanced.yaml").read_bytes())
    assert preview["payload"]["operation_id"] == manifest["operation"]
else:
    preview = preview_repair(ROOT, operation_id=manifest["operation"], changes=guard_changes)
    save("guard-preview.json", preview)
assert len(guard_changes) == 5
assert preview["payload"]["changes"] == guard_changes

with tempfile.TemporaryDirectory(prefix="aether-settings-provider-") as temporary:
    mirror = Path(temporary).resolve()
    copied = set()

    def install(relative):
        if relative in copied:
            return
        copied.add(relative)
        source = bound(changes[relative]["after"]) if relative in changes else ROOT / relative
        path = mirror / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, path)

    for file in sorted((ROOT / COLLABORATION).rglob("*")):
        assert not file.is_symlink()
        if file.is_file() and "__pycache__" not in file.parts:
            install(file.relative_to(ROOT).as_posix())
    for relative in ("project.json", ".agents/skills/task/SKILL.md", ".agents/skills/agent-task/SKILL.md",
                     manifest["task"]["path"], APP_MANIFEST):
        install(relative)
    sys.path.insert(0, str(mirror / COLLABORATION / "scripts"))
    import collaboration_install as installer
    import collaboration_task as provider
    profiles = installer.owner_profiles((mirror / COLLABORATION / "scripts/collaboration_task.py").read_bytes())
    for relative in profiles["current"]["files"]:
        install(relative)
    inventory = {
        relative: digest((mirror / relative).read_bytes())
        for relative in sorted(copied) if relative.startswith(COLLABORATION + "/")
    }
    assessment = installer.assess_project(mirror, expected_inventory=inventory)
    assert assessment["ready"] and assessment["owner_profile"] == "current", assessment
    assert provider.provider_profile(mirror)[0] == "current"
    owner = provider.task_module(mirror)
    folder = (mirror / manifest["task"]["path"]).parent
    state, raw = owner.read_task_json(folder)
    assert digest(raw.encode()) == manifest["task"]["sha256"]
    assert owner.validate_state_shape(state, folder, raw) == []
    app_manifest = json.loads((mirror / APP_MANIFEST).read_bytes())
    for relative in app_manifest["owners"]["task"]["files"]:
        install(relative)
    selected_owner, bodies = compatibility(SimpleNamespace(package_root=mirror / APP, root=mirror), "task")
    assert digest(bodies[selected_owner["entry"]]) == changes[selected_owner["entry"]]["after"]["sha256"]

    # Exercise the supported inventory renewal in a disposable project.
    old = json.loads((ROOT / INSTALLATION).read_bytes())
    old["project_root"] = str(mirror)
    record = mirror / INSTALLATION
    record.parent.mkdir(parents=True)
    record.write_text(json.dumps(old, indent=2, sort_keys=True) + "\n")
    previous = record.read_bytes()
    project_sha = digest((mirror / "project.json").read_bytes())
    result = installer.renew_installation(mirror, {
        "schema_version": 1,
        "project_root": str(mirror),
        "actor": "/root",
        "authority": "Synthetic isolated inventory renewal check.",
        "previous_inventory": old["package_inventory"],
        "package_inventory": inventory,
        "source_refs": {"project.json": project_sha},
        "preserved_inventory": {"project.json": project_sha},
    }, expected_record_sha256=digest(previous))
    assert result["ready"]
    historical = record.parent / "collaboration-installation-history" / (digest(previous) + ".json")
    assert historical.read_bytes() == previous

for ref in [manifest["task"], manifest["plan"], manifest["checkpoint"], *manifest["preserved"]]:
    bound(ref)
output = {
    "status": "passed_exact_guard_preview_and_isolated_provider_checks",
    "manifest_sha256": digest(MANIFEST.read_bytes()),
    "guard_preview_sha256": preview["preview_sha256"],
    "guard_rules_and_budget_unchanged": True,
    "actual_guard_repair_authorization": "held by stopped manager; no apply attempted",
    "isolated_collaboration_provider": "current",
    "isolated_collaboration_renewal": "passed",
    "isolated_project_app_owner": "passed",
    "canonical_writes": 0,
    "native_dispatch": 0,
    "seconds": round(time.monotonic() - start, 3),
}
save("bundle-check-result.json", output)
print(json.dumps(output, indent=2))
