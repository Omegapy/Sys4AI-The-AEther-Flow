"""Reopen the installed enabled guard in a fresh process without dispatch."""

import hashlib
import json
from pathlib import Path
import sys


STAGE = Path(__file__).resolve().parent
ROOT = STAGE.parents[4]
sys.path[:0] = [str(ROOT / ".agents/skills/ontology/scripts"), str(ROOT / ".agents/skills/agent-task/scripts")]
import ontology_guards as guard
import task_state as owner

manifest = json.loads((STAGE / "repair-manifest.json").read_bytes())
for row in manifest["changes"]:
    assert hashlib.sha256((ROOT / row["path"]).read_bytes()).hexdigest() == row["after"]["sha256"]
assert guard.ENGINE_SOURCE_SHA256 == manifest["changes"][0]["after"]["sha256"]
task = ROOT / manifest["task"]["path"]
before = task.read_bytes()
assert hashlib.sha256(before).hexdigest() == manifest["task"]["sha256"]
arguments = {
    "command": "orchestrate", "project_root": ROOT, "tasks_root": ROOT / "Tasks",
    "selector": "TASK-20261010-66C3AADA", "expected_revision": 1605,
    "raw_payload": json.loads((STAGE.parent / "receipt-request-r1605-retained.json").read_bytes()),
}
facts = guard.schema_check(vars(owner), "task", "response_transaction", ROOT, arguments)
decision = guard.begin_action(ROOT, "task", "response_transaction", arguments, ["Tasks"], _observed=facts)
guard.require_adapter(decision, owner.__file__)
assert decision.selected and decision.evaluation_budget_seconds == 5
assert decision.evaluation_seconds < 5 and task.read_bytes() == before
print(json.dumps({"status": "conformant", "budget_seconds": 5, "seconds": decision.evaluation_seconds,
                  "installed_engine_sha256": guard.ENGINE_SOURCE_SHA256, "owner_dispatch": 0}))
