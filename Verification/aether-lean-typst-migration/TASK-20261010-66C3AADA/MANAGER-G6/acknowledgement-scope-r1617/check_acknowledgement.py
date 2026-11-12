"""Exercise the real acknowledgement command on an isolated Task fixture."""

from contextlib import redirect_stdout
import hashlib
import importlib.util
import io
import json
from pathlib import Path
import shutil
import sys
from unittest.mock import patch


STAGE = Path(__file__).resolve().parent
ROOT = STAGE.parents[4]
PACKAGE = ROOT / ".agents/skills/collaborate"
TASK = Path("Tasks/Task-full-lean-4-and-typst-migration-2026-10-10--66C3AADA/task.json")
sys.path[:0] = [str(PACKAGE / "scripts"), str(PACKAGE / "tests")]
mode = sys.argv[1]
assert mode in {"preimage", "candidate"}
source = STAGE / ("collaboration_task.preimage.py" if mode == "preimage" else "collaboration_task.py")
spec = importlib.util.spec_from_file_location("collaboration_task", source)
adapter = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = adapter
spec.loader.exec_module(adapter)

from collaboration_store import CollaborationError, record
from test_collaboration_acceptance import cli_main, existing, fixture, message


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def refusal(function, expected):
    try:
        function()
    except CollaborationError as e:
        assert str(e) == expected, str(e)
        return str(e)
    raise AssertionError("Expected " + expected)


def live_path_check():
    policy = TASK.parent / "artifacts/orchestration/G6-POLICY-FOUNDATIONS.json"
    context = adapter.Context(
        ROOT, TASK.as_posix(), "G6-FOUNDATIONS-B", "/root/migration_manager_g6/foundations_b",
        "EXEC-LEAN-TYPST-20261010", 6, {"path": policy.as_posix(), "sha256": sha(ROOT / policy)},
    )
    assert context.task["revision"] == 1617
    receipt = context.namespace + "/receipts/scope-check-fixture.json"
    assert not (ROOT / receipt).exists()
    if mode == "preimage":
        own = refusal(lambda: context.writable(receipt), "COLLAB_SCOPE")
    else:
        context.writable(receipt)
        own = "authorized"
    assert not (ROOT / receipt).exists()
    sibling = context.namespace.replace("G6-FOUNDATIONS-B", "G6-FOUNDATIONS-A") + "/receipts/scope-check-fixture.json"
    for path in (TASK.as_posix(), "Tasks/INDEX.md", sibling, context.namespace + "-sibling/receipt.json"):
        refusal(lambda: context.writable(path), "COLLAB_SCOPE")
    return {"own_exact_board": own, "canonical_sibling_and_non_board": "rejected", "writes": 0}


def isolated_ack(narrow):
    original_base = existing.OrchestrationTests.base

    def protected_base(self, *args, **kwargs):
        b = original_base(self, *args, **kwargs)
        b["protected"].append("Tasks")
        if narrow:
            path = self.folder.relative_to(self.root) / "artifacts/orchestration/work/solver1/collaboration/receipts"
            b["protected"].append(path.as_posix())
        return b

    with patch.object(existing.OrchestrationTests, "base", protected_base):
        f = fixture("extra-complex")
    try:
        for raw, expected in adapter.OWNER_PROFILE.items():
            path = f.root / raw
            if not path.exists():
                path.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(ROOT / raw, path)
            assert sha(path) == expected
        manager = f.board()
        solver = f.board("solver1")
        notice = manager.post(message(manager, kind="blocker", visibility="operational", recipients=["solver1"]))
        assert solver.query(unread=True)["returned"] == 1
        task_file = f.folder / "task.json"
        before = task_file.read_bytes()
        payload = Path(solver.c.namespace).parent / "acknowledgement-request.json"
        request = f.root / payload
        request.parent.mkdir(parents=True, exist_ok=True)
        request.write_text(json.dumps({
            "operation_id": "observed1", "mid": notice["message_id"],
            "state": "acknowledged", "evidence": "Exact fixture notice read.",
        }))
        argv = [
            "--project-root", str(f.root), "--task-path", solver.c.task_path,
            "--assignment", solver.c.assignment, "--actor", solver.c.actor,
            "--execution", solver.c.o["execution_id"], "--generation", str(solver.c.o["generation"]),
            "--policy-path", f.policy_ref["path"], "--policy-sha256", f.policy_ref["sha256"],
            "acknowledge", "--payload-file", payload.as_posix(),
        ]
        output = io.StringIO()
        with redirect_stdout(output):
            exit_code = cli_main(argv)
        observed = json.loads(output.getvalue())
        assert task_file.read_bytes() == before
        receipt = solver.c.namespace + "/receipts/observed1.json"
        if narrow or mode == "preimage":
            assert (exit_code, observed) == (2, {"error": "COLLAB_SCOPE"})
            assert not (f.root / receipt).exists() and f.board("solver1").query(unread=True)["returned"] == 1
            return "COLLAB_SCOPE"
        assert exit_code == 0 and observed["path"] == receipt
        payload_value, _ = record(f.root, receipt)
        assert payload_value["message_sha256"] == notice["source"]["sha256"]
        assert payload_value["state"] == "acknowledged" and payload_value["recipient"] == "solver1"
        assert f.board("solver1").query(unread=True)["returned"] == 0
        return "acknowledged"
    finally:
        f.tearDown()


live = ROOT / PACKAGE.relative_to(ROOT) / "scripts/collaboration_task.py"
before = {p.as_posix(): sha(p) for p in (ROOT / TASK, live)}
checks = {
    "live_current_scope_read_only": live_path_check(),
    "actual_isolated_ack_with_aggregate_protection": isolated_ack(narrow=False),
    "actual_isolated_ack_with_narrower_protection": isolated_ack(narrow=True),
}
assert before == {p.as_posix(): sha(p) for p in (ROOT / TASK, live)}
print(json.dumps({"status": "passed", "mode": mode, "source_sha256": sha(source), "checks": checks, "live_canonical_writes": 0}, indent=2))
