"""Compare unchanged snapshot semantics and measure staged ancestry lookup."""

import copy
import hashlib
import importlib.util
import json
from pathlib import Path
import shutil
import statistics
import sys
import tempfile
import time


STAGE = Path(__file__).resolve().parent
ROOT = STAGE.parents[4]
ONTOLOGY = ROOT / ".agents/skills/ontology/scripts"
TASK_SKILL = ROOT / ".agents/skills/agent-task"
sys.path[:0] = [str(ONTOLOGY), str(TASK_SKILL / "scripts")]
import ontology_guards as current
import task_state as owner


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


spec = importlib.util.spec_from_file_location("aether_guard_ancestry_candidate", STAGE / "ontology_guards.py")
candidate = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = candidate
spec.loader.exec_module(candidate)

folder = ROOT / "Tasks" / owner.MIGRATION_CAPACITY_TASK_FOLDER
canonical = folder / "task.json"
before = canonical.read_bytes()
assert digest(before) == "190dd3a1eee55ce3f46a9bca0f28c3955f16c9aba52bebde5d79a257f1dfa508"
assert (ONTOLOGY / "ontology_guards.py").read_bytes() == (STAGE / "ontology_guards.preimage.py").read_bytes()
task = json.loads(before)
timings = {"current": [], "candidate": []}
for iteration in range(3):
    observed = {}
    modules = [("current", current), ("candidate", candidate)]
    if iteration == 1:
        modules.reverse()
    for label, module in modules:
        start = time.monotonic()
        observed[label] = module._snapshot(ROOT, ["Tasks"], task_store=True)
        timings[label].append(round(time.monotonic() - start, 4))
    assert observed["current"] == observed["candidate"]
snapshot_count = len(observed["current"])


def outcome(module, root):
    try:
        return "accepted", module._snapshot(root, ["Tasks"], task_store=True)
    except module.GuardError as exc:
        return exc.code, str(exc)


with tempfile.TemporaryDirectory(prefix="aether-guard-ancestry-") as directory:
    mirror = Path(directory).resolve()
    fake = mirror / folder.relative_to(ROOT)
    fake.mkdir(parents=True)
    (mirror / "project.json").write_bytes((ROOT / "project.json").read_bytes())
    for part in ("scripts", "assets"):
        target = mirror / TASK_SKILL.relative_to(ROOT) / part
        target.mkdir(parents=True)
        names = ("task_state.py", "orchestration_state.py", "native_observations.py") if part == "scripts" else (
            "task-capacity-TASK-20261010-66C3AADA.json",
        )
        for name in names:
            shutil.copyfile(TASK_SKILL / part / name, target / name)
    worker = "G5-FOUNDATIONS-A"
    work = fake / "artifacts/orchestration/work"
    (work / worker).mkdir(parents=True)
    (work / (worker + "-sibling")).mkdir()
    cases = {}
    for case, relative, expected in (
        ("registered_sibling", f"artifacts/orchestration/work/{worker}-sibling/leaf.json", "accepted"),
        ("registered_outside_work", "artifacts/orchestration/fixture.json", "accepted"),
        ("registered_producer_root", f"artifacts/orchestration/work/{worker}", "guard_scope"),
        ("registered_under_producer", f"artifacts/orchestration/work/{worker}/nested/leaf.json", "guard_scope"),
        ("registered_symlink", "artifacts/orchestration/alias.json", "guard_scope"),
    ):
        if case == "registered_symlink":
            (fake / relative).symlink_to(fake / "task.json")
        fixture = copy.deepcopy(task)
        fixture["orchestration"]["artifacts"]["FIXTURE-WORK-ANCESTRY"] = {
            "path": relative, "sha256": "0" * 64, "size": 0, "assignment_id": worker, "generation": 5,
        }
        (fake / "task.json").write_text(owner.task_json_text(owner.canonical_state(fixture), fake))
        old, new = outcome(current, mirror), outcome(candidate, mirror)
        assert old == new and old[0] == expected, (case, old[0], new[0])
        cases[case] = new[0]
        if case == "registered_symlink":
            (fake / relative).unlink()

assert canonical.read_bytes() == before
assert (ONTOLOGY / "ontology_guards.py").read_bytes() == (STAGE / "ontology_guards.preimage.py").read_bytes()
result = {
    "status": "passed_exact_snapshot_and_boundary_equivalence",
    "candidate_sha256": digest((STAGE / "ontology_guards.py").read_bytes()),
    "installed_preimage_sha256": digest((STAGE / "ontology_guards.preimage.py").read_bytes()),
    "task_sha256": digest(before),
    "live_snapshot_entries": snapshot_count,
    "exact_live_pairs": 3,
    "seconds": timings,
    "median_seconds": {label: statistics.median(values) for label, values in timings.items()},
    "fixture_cases": cases,
    "canonical_writes": 0,
    "owner_dispatch": 0,
    "scope": "Paired complete snapshot reads and boundary fixtures. No staged engine was used for a live owner action.",
}
with (STAGE / "ancestry-check-result.json").open("x") as handle:
    json.dump(result, handle, indent=2)
    handle.write("\n")
print(json.dumps(result, indent=2))
