"""Check current live reads and stale-publication controls in isolated fixtures."""

from contextlib import redirect_stdout
from copy import deepcopy
import hashlib
import importlib.util
import io
import json
from pathlib import Path
import shutil
import sys


STAGE = Path(__file__).resolve().parent
ROOT = STAGE.parents[4]
PACKAGE = ROOT / ".agents/skills/collaborate"
TASK = Path("Tasks/Task-full-lean-4-and-typst-migration-2026-10-10--66C3AADA/task.json")
sys.path[:0] = [str(PACKAGE / "scripts"), str(PACKAGE / "tests")]
mode = sys.argv[1]
assert mode in {"preimage", "candidate"}
source = STAGE / ("collaboration_read.preimage.py" if mode == "preimage" else "collaboration_read.py")
spec = importlib.util.spec_from_file_location("collaboration_read", source)
reader = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = reader
spec.loader.exec_module(reader)

from collaborate import main as cli_main
from collaboration_store import CollaborationError
from collaboration_task import OWNER_PROFILE
from test_collaboration_acceptance import fixture, message


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def refusal(function, expected):
    try:
        function()
    except CollaborationError as error:
        assert str(error) == expected, str(error)
        return str(error)
    raise AssertionError("Expected " + expected)


def call(args):
    output = io.StringIO()
    with redirect_stdout(output):
        code = cli_main(args)
    return code, json.loads(output.getvalue())


def live():
    canonical = ROOT / TASK
    assert json.loads(canonical.read_bytes())["revision"] == 1633
    policy = TASK.parent / "artifacts/orchestration/G6-POLICY-FOUNDATIONS.json"
    notice = "MANAGER-G6.notice1617"
    notice_sha = "0890570ddfaf7364ee5f14872596438f2d91bd2940f29c4f951ac7f63a9cfae5"
    actors = {
        "MANAGER-G6": "/root/migration_manager_g6",
        "G6-FOUNDATIONS-A": "/root/migration_manager_g6/foundations_a",
        "G6-FOUNDATIONS-B": "/root/migration_manager_g6/foundations_b",
    }
    observations = {}
    for aid, actor in actors.items():
        args = [
            "--project-root", str(ROOT), "--task-path", TASK.as_posix(),
            "--assignment", aid, "--actor", actor, "--execution", "EXEC-LEAN-TYPST-20261010",
            "--generation", "6", "--policy-path", policy.as_posix(), "--policy-sha256", sha(ROOT / policy),
            "digest", "--subtask", "FOUNDATIONS",
        ]
        code, output = call(args)
        if mode == "preimage":
            assert (code, output) == (2, {"error": "COLLAB_OPERATIONAL"})
            observations[aid] = "COLLAB_OPERATIONAL"
        else:
            assert code == 0
            found = [x for x in output["items"] if x["message"]["message_id"] == notice]
            assert len(found) == 1 and found[0]["source"]["sha256"] == notice_sha
            if aid != "MANAGER-G6":
                assert found[0]["reported_reading"]
                unread_code, unread = call(args + ["--unread"])
                assert unread_code == 0 and unread["total"] == unread["remaining"] == 0
            observations[aid] = "preserved notice, current view passed"
    return observations


def isolated():
    f = fixture("extra-complex")
    try:
        for raw, expected in OWNER_PROFILE.items():
            path = f.root / raw
            if not path.exists():
                path.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(ROOT / raw, path)
            assert sha(path) == expected
        manager = f.board()
        old_ref = f.ev
        old = message(manager, visibility="operational", target=old_ref, recipients=["solver2"])
        saved = manager.post(old)
        f.board("solver2").receipt("priorRead", saved["message_id"], "acknowledged")
        assert f.board("solver2").query(unread=True)["returned"] == 0
        f.observe("solver1")
        f.observe("solver2")
        new_path = (f.folder.relative_to(f.root) / "artifacts/orchestration/manager/current-input.json").as_posix()
        (f.root / new_path).write_text('{"selection":"current"}\n')
        new_ref = f.ref(new_path)
        baseline = deepcopy(f.state["orchestration"]["subtasks"]["subtask1"]["baseline"])
        assert old_ref in baseline["inputs"] and f.policy_ref in baseline["inputs"]
        baseline["inputs"] = [new_ref if r == old_ref else r for r in baseline["inputs"]]
        f.event("subtask.revise", {"subtask_id": "subtask1", "baseline": baseline, "reason": "Exact fixture input revision."})
        f.context = baseline["inputs"]
        for aid in ("solver1", "solver2"):
            f.rebind(aid)
        board = f.board()
        peer = f.board("solver2")
        # Both editions keep new publication strictly current.
        stale = {**old, "operation_id": "notice2"}
        refusal(lambda: board.post(stale), "COLLAB_OPERATIONAL")
        current = {**stale, "targets": [new_ref]}
        assert board.post(current)["message_id"] == "manager1.notice2"
        if mode == "preimage":
            refusal(peer.query, "COLLAB_OPERATIONAL")
            return {"historic_read": "rejected before repair", "new_stale_post": "rejected", "new_current_post": "accepted"}

        view = peer.find(saved["message_id"])
        assert view["source"] == saved["source"]
        assert next(x for x in peer.query()["items"] if x["source"] == saved["source"])["reported_reading"]
        raw = view["message"]
        for bad in (
            {**raw, "evidence": [new_ref]},
            {**raw, "policy_sha256": "0" * 64},
            {**raw, "generation": raw["generation"] + 1},
            {**raw, "execution": "anotherExecution"},
        ):
            refusal(lambda: board._shape(bad, raw["assignment"], persisted=True), "COLLAB_OPERATIONAL")
        current_version = board.c.o["subtasks"]["subtask1"]["versions"][-1]
        previous_inputs = current_version["baseline"]["inputs"]
        current_version["baseline"]["inputs"] = [r for r in previous_inputs if r != f.policy_ref]
        try:
            refusal(lambda: board._shape(raw, raw["assignment"], persisted=True), "COLLAB_OPERATIONAL")
        finally:
            current_version["baseline"]["inputs"] = previous_inputs
        author = f.board("solver1")
        private = author.post(message(author, op="privateFinding", kind="finding", recipients=["solver2"],
                                      body="Private fixture candidate content"))
        assert private["message_id"] not in {x["message"]["message_id"] for x in peer.query()["items"]}
        refusal(lambda: peer.find(private["message_id"]), "COLLAB_REFERENCE")
        return {
            "historic_read": "preserved with exact acknowledgement", "new_stale_post": "rejected", "new_current_post": "accepted",
            "mixed_reference_wrong_binding_or_prior_policy": "rejected", "substantive_candidate": "sealed",
        }
    finally:
        f.tearDown()


watch = (ROOT / TASK, PACKAGE / "scripts/collaboration_read.py")
before = {str(p): sha(p) for p in watch}
result = {"live": live(), "isolated": isolated()}
assert before == {str(p): sha(p) for p in watch}
print(json.dumps({"status": "passed", "mode": mode, "source_sha256": sha(source), "checks": result, "live_canonical_writes": 0}, indent=2))
