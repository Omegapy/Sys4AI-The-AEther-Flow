"""Prepare exact companion files for the selected migration handoff."""

import ast
import copy
import difflib
import hashlib
import json
from pathlib import Path


STAGE = Path(__file__).resolve().parent
ROOT = STAGE.parents[3]
OPERATION = "ONTGUARD-AETHER-SETTINGS-R1603-G6"
TASK_SKILL = ".agents/skills/agent-task"
COLLABORATION = ".agents/skills/collaborate"
GUARD_CONTROL = "control_records/ontology/guard-bootstrap"
TASK_PROVIDER = TASK_SKILL + "/scripts/task_state.py"
ORCHESTRATION = TASK_SKILL + "/scripts/orchestration_state.py"
POLICY = TASK_SKILL + "/assets/task-capacity-TASK-20261010-66C3AADA.json"
CONTRACT = TASK_SKILL + "/references/task-system-contract.md"
COLLAB_PROVIDER = COLLABORATION + "/scripts/collaboration_task.py"
COLLAB_INSTALL = COLLABORATION + "/scripts/collaboration_install.py"
APP_COMPATIBILITY = ".agents/skills/ontology/assets/project-app/owner-compatibility.json"
ADVANCED = "ontology-advanced.yaml"


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def reference(path):
    return {"path": path.relative_to(ROOT).as_posix(), "sha256": digest(path.read_bytes())}


def encode(value):
    return (json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True) + "\n").encode()


def save(path, raw):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("xb") as handle:
        handle.write(raw)


def add_candidate(relative, raw):
    original = ROOT / relative
    if original.exists():
        save(STAGE / "preimages" / relative, original.read_bytes())
    candidate = STAGE / "candidate" / relative
    save(candidate, raw)
    return {"path": relative, "sha256": digest(raw)}


def replace_pins(relative, changed):
    raw = (ROOT / relative).read_bytes()
    for path in changed:
        before = digest((ROOT / path).read_bytes()).encode()
        after = digest((STAGE / "candidate" / path).read_bytes()).encode()
        assert raw.count(before) == 1, (relative, path)
        raw = raw.replace(before, after)
    return raw


dry_run = json.loads((STAGE / "replacement-dry-run.json").read_bytes())
checks = json.loads((STAGE / "candidate-check-result.json").read_bytes())
assert checks["status"] == "passed_staged_owner_and_dependency_checks"
assert checks["synthetic_fixture_transitions"] == 5 and checks["native_controls_exercised"] == 0
assert reference(ROOT / dry_run["task"]["path"]) == dry_run["task"]
assert reference(ROOT / dry_run["plan"]["path"]) == dry_run["plan"]
provider_changes = (TASK_PROVIDER, ORCHESTRATION, POLICY)
for relative in provider_changes:
    assert (ROOT / relative).read_bytes() == (STAGE / "preimages" / relative).read_bytes()
    assert (ROOT / relative).read_bytes() != (STAGE / "candidate" / relative).read_bytes()

collaboration = replace_pins(COLLAB_PROVIDER, provider_changes)
add_candidate(COLLAB_PROVIDER, collaboration)
tree = ast.parse(collaboration)
declaration = next(node for node in tree.body if isinstance(node, ast.Assign)
                   and any(isinstance(item, ast.Name) and item.id == "OWNER_PROFILES" for item in node.targets))
profiles = ast.literal_eval(declaration.value)
profile_digest = digest(json.dumps(profiles, sort_keys=True, separators=(",", ":")).encode())
original_installer = (ROOT / COLLAB_INSTALL).read_text()
old_profile_digest = next(
    ast.literal_eval(node.value) for node in ast.parse(original_installer).body
    if isinstance(node, ast.Assign)
    and any(isinstance(item, ast.Name) and item.id == "PROFILES_SHA256" for item in node.targets)
)
assert original_installer.count(old_profile_digest) == 1
add_candidate(COLLAB_INSTALL, original_installer.replace(old_profile_digest, profile_digest).encode())
add_candidate(APP_COMPATIBILITY, replace_pins(APP_COMPATIBILITY, provider_changes))

old_contract = (ROOT / CONTRACT).read_text()
section = """### Selected migration settings handoff at revision 1603

The reviewed successor policy retains the original selected Task, exact
ancestry, and 8,000,000-byte state and 9,000,000-byte intent ceilings. It
admits the exact reviewed replacement event and the generation 6 manager
handoff through the existing Task transitions. The original guard,
bootstrap, role, native receipt and lifecycle checks still apply.

The existing verification gate may recheck selected completed subtasks
against the exact frozen predecessor and the live evidence. The recorded
verification remains attributable to the original producer. Changed
baselines, superseding current work and stale evidence require their usual
checks. Current candidate, review and implementation producer gates remain
bound to the current generation.

"""
marker = "Schema version 1 contains these fields in this order:"
assert old_contract.count(marker) == 1
add_candidate(CONTRACT, old_contract.replace(marker, section + marker).encode())

config = json.loads((ROOT / ADVANCED).read_bytes())
current = config["profiles"]["guards"]
old_adapters = current["adapters"]
old_bootstrap = current["bootstrap"]
assert reference(ROOT / old_adapters["path"]) == old_adapters
assert reference(ROOT / old_bootstrap["path"]) == old_bootstrap
adapters = json.loads((ROOT / old_adapters["path"]).read_bytes())
updated_paths = []
for group in adapters["families"].values():
    for row in group:
        relative = row["path"]
        if relative in provider_changes:
            assert row["sha256"] == digest((ROOT / relative).read_bytes())
            row["sha256"] = digest((STAGE / "candidate" / relative).read_bytes())
            updated_paths.append(relative)
assert TASK_PROVIDER in updated_paths
new_adapters = add_candidate(GUARD_CONTROL + "/" + OPERATION + "-adapters.json", encode(adapters))
bootstrap = json.loads((ROOT / old_bootstrap["path"]).read_bytes())
assert bootstrap["contract"] == current["contract"] and bootstrap["adapters"] == old_adapters
bootstrap.update(
    operation_id=OPERATION,
    adapters=new_adapters,
    verification=reference(STAGE / "candidate-check-result.json"),
)
new_bootstrap = add_candidate(GUARD_CONTROL + "/" + OPERATION + "-bootstrap.json", encode(bootstrap))
successor = copy.deepcopy(config)
successor["profiles"]["guards"].update(adapters=new_adapters, bootstrap=new_bootstrap)
add_candidate(ADVANCED, encode(successor))

rows = []
diff = []
paths = [
    *provider_changes, COLLAB_PROVIDER, COLLAB_INSTALL, APP_COMPATIBILITY, CONTRACT,
    new_adapters["path"], new_bootstrap["path"], ADVANCED,
]
for relative in paths:
    candidate = STAGE / "candidate" / relative
    original = ROOT / relative
    retained = STAGE / "preimages" / relative
    before = retained.read_bytes() if retained.exists() else b""
    assert (original.read_bytes() if original.exists() else b"") == before
    after = candidate.read_bytes()
    diff.extend(difflib.unified_diff(
        before.decode().splitlines(keepends=True),
        after.decode().splitlines(keepends=True),
        fromfile="a/" + relative if retained.exists() else "/dev/null",
        tofile="b/" + relative,
    ))
    rows.append({
        "path": relative,
        "before": reference(retained) if retained.exists() else None,
        "after": reference(candidate),
    })
save(STAGE / "changes.diff", "".join(diff).encode())
preserved_paths = (
    "AGENTS.md", "ROLE.md", "SOUL.md", "SPECS.md", "project.json", "ontology.yaml", "memory.yaml",
    ".agents/skills/ontology/scripts/ontology_guards.py",
    ".agents/skills/ontology/scripts/ontology_guard_setup.py",
    ".agents/skills/ontology/scripts/ontology_limits.py",
    ".agents/skills/agent-task/scripts/native_observations.py",
    "control_records/collaboration-installation.json",
    old_adapters["path"], old_bootstrap["path"], current["contract"]["path"],
)
bundle = {
    "operation": OPERATION,
    "project_root": str(ROOT),
    "task": dry_run["task"],
    "plan": dry_run["plan"],
    "checkpoint": dry_run["handoff"],
    "preserved": [reference(ROOT / relative) for relative in preserved_paths],
    "changes": rows,
    "diff": reference(STAGE / "changes.diff"),
    "proof": [reference(STAGE / name) for name in (
        "replacement-dry-run.json", "dependency-reuse-audit.json",
        "normal-repair-authorization-block.json", "candidate-check-result.json",
        "check_candidate.py", "current-turn-settings.json", "saved-native-completion.json",
    )],
    "scope": "Staged only. Existing Task and Plan stay paused. Later approval and exact owner recovery are required.",
}
save(STAGE / "recovery-manifest.json", encode(bundle))
print(json.dumps({
    "manifest": reference(STAGE / "recovery-manifest.json"),
    "diff": reference(STAGE / "changes.diff"),
    "changes": len(rows),
    "guard_adapter_changes": updated_paths,
}, indent=2))
