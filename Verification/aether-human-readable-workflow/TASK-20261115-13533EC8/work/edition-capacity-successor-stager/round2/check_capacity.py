"""Check the staged Task owner and consumers in a disposable project copy."""
from base64 import b64decode
import copy
import importlib.util
import json
from pathlib import Path
import re
import shutil
import sys
import tempfile
from types import SimpleNamespace


WORK = Path(__file__).resolve().parent
PROJECT = WORK.parents[5]
PRECEDENT = WORK.parents[1] / "edition-capacity-stager/check_capacity.py"
PRECEDENT_SHA256 = "1392551649191da49cf83e93897a0876409354cdc47cd47cedcb49ee7aae1a0d"
TICKET_PATH = WORK.parents[2] / "manager/g2-capacity-successor-inputs/selected-task-r2.json"
TICKET_SHA256 = "c1f024bbc4405373b0fb272e0de6313fdca12e0ed47420e23e25529a84c2d34e"
PILOT = "pilot-native-builder"


def load_precedent():
    from hashlib import sha256

    assert sha256(PRECEDENT.read_bytes()).hexdigest() == PRECEDENT_SHA256
    spec = importlib.util.spec_from_file_location("prior_capacity_controls", PRECEDENT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    module.STAGED = WORK / "postimages"
    return module


sys.dont_write_bytecode = True
prior = load_precedent()
sha, compact = prior.sha, prior.compact
clone, put, ref, rejects = prior.clone, prior.put, prior.ref, prior.rejects
command, append = prior.command, prior.append
assert sha(TICKET_PATH.read_bytes()) == TICKET_SHA256
TICKET = json.loads(TICKET_PATH.read_bytes())
TASK_PATH = Path(TICKET["task_path"])
TASK_ID = TICKET["task"]
POLICY_PATH = Path(TICKET["expected_new_asset"])
PREDECESSOR = TICKET["previous_selected_asset"]["path"]
TASK_SCRIPT, APP, APP_MANIFEST, COLLAB = prior.TASK_SCRIPT, prior.APP, prior.APP_MANIFEST, prior.COLLAB
MANAGER, ACTOR = TICKET["manager"], TICKET["writer"]
EXECUTION, GENERATION = TICKET["execution"], TICKET["generation"]


def exact_ref(value):
    raw = (PROJECT / value["path"]).read_bytes()
    assert sha(raw) == value["sha256"], value["path"]
    return raw


BUDGET = json.loads(exact_ref(TICKET["selected_budget"]))
STATE_MAX, INTENT_MAX = BUDGET["chosen_state_bytes"], BUDGET["chosen_intent_bytes"]
assert (STATE_MAX, INTENT_MAX) == (2_600_000, 2_750_000)
ANCHOR = exact_ref(TICKET["retained_exact_anchor"])
FROZEN = exact_ref(TICKET["canonical_preimage"]["retained"])
HISTORICAL = {
    row["revision"]: (row, exact_ref(row["record"]))
    for row in TICKET["independently_reopened_retained_wide_admissions"]
}


def prepare(root):
    app = json.loads((prior.STAGED / APP_MANIFEST).read_bytes())
    assert app["budgets"]["output_bytes"] == 2_000_000
    for name in ("task", "memory", "roles"):
        for path, digest in app["owners"][name]["files"].items():
            clone(root, path)
            assert sha((root / path).read_bytes()) == digest, path
    for path in ("AGENTS.md", "SOUL.md", "ROLE.md", "project.json", APP_MANIFEST,
                 APP / "scripts/project_app_work.py", APP / "scripts/project_app_sources.py",
                 ".agents/skills/task/SKILL.md", ".agents/skills/agent-task/SKILL.md"):
        clone(root, path)
    for tree in (COLLAB, Path("Roles")):
        for path in (PROJECT / tree).rglob("*"):
            if path.is_file() and "__pycache__" not in path.parts:
                clone(root, path.relative_to(PROJECT))

    for snapshot in (HISTORICAL[204][1], HISTORICAL[223][1], FROZEN):
        saved = json.loads(snapshot)["orchestration"]
        for aid in (PILOT, MANAGER):
            catalog = saved["assignments"][aid]["role"]["catalog"]
            exact_ref(catalog)
            clone(root, catalog["path"])
        builder = saved["assignments"][PILOT]
        for item in builder["context"]:
            if item["path"].endswith("/plan.json") or "/edition-asset-policy-" in item["path"]:
                exact_ref(item)
                clone(root, item["path"])
    for row, raw in HISTORICAL.values():
        assert len(raw) == row["bytes"]
        clone(root, row["record"]["path"])
        assert (root / row["record"]["path"]).read_bytes() == raw


def install_snapshot(root, raw):
    """Open one snapshot with exactly its original response history."""
    task = json.loads(raw)
    dest = root / TASK_PATH
    put(dest, raw)
    dest.chmod(0o600)
    responses = dest.parent / "responses"
    if responses.exists():
        shutil.rmtree(responses)
    for path in (PROJECT / TASK_PATH.parent / "responses").glob("Task-Response-*.md"):
        match = re.fullmatch(r"Task-Response-(\d+)-.+\.md", path.name)
        assert match is not None
        if int(match[1]) <= task["response_count"]:
            clone(root, path.relative_to(PROJECT))
    return task


def builder_evidence(root, owner, task, purpose):
    o = task["orchestration"]
    a = o["assignments"][PILOT]
    folder = root / TASK_PATH.parent
    policy = owner.orch._edition_policy_ref(o, a, root, folder)
    assert policy is not None
    return owner.orch._EditionAssetEvidence(task, o, a, root, folder, policy, purpose)


def board_event(root, task, suffix):
    """Register a real fixture board without changing the saved builder input."""
    owner_scope = Path(task["orchestration"]["assignments"][MANAGER]["fit"]["writes"][1])
    board = owner_scope / f"fixture-capacity-board-{suffix}.json"
    put(root / board, compact({
        "version": 1, "project": str(root), "task": TASK_ID, "execution": EXECUTION,
        "generation": GENERATION, "manager": MANAGER, "topology": "common-store-cooperative",
        "participants": {
            MANAGER: {"namespace": str(owner_scope / "collaboration"), "subtask_id": None},
        },
        "subtasks": {}, "bounds": {"record_bytes": 65536, "output_bytes": 32768, "page_items": 20},
    }))
    artifact = f"fixture-capacity-board-{suffix}"
    result = append(root, task["revision"], "artifact.register", f"Capacity-Board-{suffix}",
                    {"artifact_id": artifact, "assignment_id": MANAGER, "source_path": str(board)})
    current = json.loads((root / TASK_PATH).read_bytes())
    assert result["revision_after"] == current["revision"] == task["revision"] + 1
    registered = root / TASK_PATH.parent / current["orchestration"]["artifacts"][artifact]["path"]
    return current, ref(root, registered)


def check_historical(root, owner):
    records = {}
    row204, raw204 = HISTORICAL[204]
    base = install_snapshot(root, raw204)
    current, _ = board_event(root, base, "OriginalRound3")
    round3 = builder_evidence(root, owner, current, "write")
    assert round3.assignment["round"] == row204["original_round"] == 3
    assert round3.admission(row204["record"], round3.binding, current_worker=True) == round3.scope
    round3.current()
    records["r204"] = {
        "bytes": len(raw204), "sha256": sha(raw204), "original_round": 3,
        "reopened_as_retained_against_fixture_revision": current["revision"],
    }

    row223, raw223 = HISTORICAL[223]
    base = install_snapshot(root, FROZEN)
    round6 = builder_evidence(root, owner, base, "result")
    assert round6.assignment["round"] == row223["original_round"] == 6
    assert round6.admission(row223["record"], round6.binding, current_worker=False) == round6.scope
    round6.current()
    with rejects(owner.orch.OrchestrationError, "ORCH_EDITION_ASSET"):
        round6.admission(row204["record"], round6.binding, current_worker=False)
    with rejects(owner.orch.OrchestrationError, "ORCH_EDITION_ASSET"):
        builder_evidence(root, owner, json.loads(raw223), "result")
    records["r223"] = {
        "bytes": len(raw223), "sha256": sha(raw223), "original_round": 6,
        "reopened_as_retained_against_frozen_revision": base["revision"],
    }
    records["negative"] = {
        "r204_substituted_for_round6": "ORCH_EDITION_ASSET",
        "r223_substituted_for_current_r228": "ORCH_EDITION_ASSET",
    }
    return records, base


def padded_state(owner, original, target):
    """Use only valid project-neutral thread references to size a fixture."""
    state = copy.deepcopy(original)
    stamp = state["created_at"]
    template = {"thread_id": "fixture-000000", "title": "x" * 120,
                "first_seen_at": stamp, "last_seen_at": stamp}
    gap = target - len(compact(state))
    count, remaining = divmod(gap, len(compact(template)))
    assert count > 1 and len(state["thread_refs"]) > 0
    rows = [dict(template, thread_id=f"fixture-{i:06}") for i in range(count)]
    for row in rows:
        extra = min(500 - len(row["title"]), remaining)
        row["title"] += "x" * extra
        remaining -= extra
        if remaining == 0:
            break
    assert remaining == 0
    state["thread_refs"].extend(rows)
    state = owner.canonical_state(state)
    assert len(compact(state)) == target
    return state


def check_intent_and_recovery(root, owner, base):
    folder = root / TASK_PATH.parent
    task_file = root / TASK_PATH
    assert task_file.read_bytes() == FROZEN
    fixture = prior.large_definition(9, 115, 19_000)
    rejected = append(root, base["revision"], "subtask.define", "Capacity-Wrong-Owner", fixture,
                      actor="/fixture/wrong-owner", code=2)
    assert rejected["errors"][0]["code"] == "ORCH_WRITER"
    assert task_file.read_bytes() == FROZEN
    interrupted = append(root, base["revision"], "subtask.define", "Capacity-Interrupted-Successor",
                         fixture, fault="after_response_publish", code=9)
    assert interrupted["errors"][0]["code"] == "TRANSACTION_INCOMPLETE"
    intent_path, = (root / "Tasks/.tmp").glob("TXN-*.json")
    intent, intent_text = owner.read_transaction_intent(intent_path, root / "Tasks")
    preimage = intent_text.encode()
    planned = owner.task_json_text(intent["planned_state"], folder).encode()
    assert 1_600_000 < len(planned) < STATE_MAX
    assert 1_800_000 < len(preimage) < INTENT_MAX
    assert intent["pre_state_sha256"] == sha(FROZEN) and intent["post_state_sha256"] == sha(planned)
    assert task_file.read_bytes() == FROZEN
    assert sha(intent["response_content"].encode()) == intent["response_sha256"]
    assert intent["artifacts"]
    for row in intent["artifacts"]:
        assert sha(b64decode(row["content_base64"], validate=True)) == row["sha256"]

    # Keep the genuine captured response, staged artifacts and envelope. Use a
    # structurally valid padded post-state and rebind its exact digest to probe
    # the byte threshold. Actual recovery below uses the original exact bytes.
    boundary = copy.deepcopy(intent)
    extra = len(preimage) - len(planned)
    target_state = INTENT_MAX - extra
    boundary["planned_state"] = padded_state(owner, intent["planned_state"], target_state)
    bounded_state = owner.task_json_text(boundary["planned_state"], folder).encode()
    assert owner.validate_state_shape(boundary["planned_state"], folder, bounded_state.decode()) == []
    boundary["post_state_sha256"] = sha(bounded_state)
    exact = owner.transaction_intent_text(boundary, folder).encode()
    assert len(exact) == INTENT_MAX
    put(intent_path, exact)
    assert owner.read_transaction_intent(intent_path, root / "Tasks")[0] == boundary
    put(intent_path, exact + b" ")
    with rejects(owner.TaskError, "JSON_TOO_LARGE"):
        owner.read_transaction_intent(intent_path, root / "Tasks")
    boundary["response_content"] += "x"
    boundary["response_sha256"] = sha(boundary["response_content"].encode())
    with rejects(owner.TaskError, "ORCH_INTENT_LIMIT"):
        owner.transaction_intent_text(boundary, folder)
    for label, wrong in (("actor", "/fixture/wrong-owner"), ("generation", 1),
                         ("post_state_sha256", "0" * 64), ("execution_id", "OTHER")):
        with rejects(owner.TaskError, "TASK_CAPACITY_INTENT"):
            owner.transaction_intent_text(dict(intent, **{label: wrong}), folder)
    put(intent_path, compact(dict(intent, task_id="TASK-20261115-AAAAAAAA")))
    with rejects(owner.TaskError, "JSON_TOO_LARGE"):
        owner.read_transaction_intent(intent_path, root / "Tasks")
    put(intent_path, preimage)
    payload = {"repair_type": "transaction", "operation_id": intent_path.stem, "actor": ACTOR,
               "execution_id": EXECUTION, "generation": GENERATION}
    command(root, "reconcile", TASK_ID, "--expected-revision", str(base["revision"]), payload=payload)
    assert not intent_path.exists() and task_file.read_bytes() == planned
    published = folder / intent["response_path"]
    assert sha(published.read_bytes()) == intent["response_sha256"]
    for row in intent["artifacts"]:
        assert sha((folder / row["path"]).read_bytes()) == row["sha256"]
    return {
        "pre_revision": base["revision"], "post_revision": base["revision"] + 1,
        "interruption": "after_response_publish", "actual_intent_bytes": len(preimage),
        "actual_embedded_state_bytes": len(planned), "actual_intent_extra_bytes": extra,
        "actual_committed_state_sha256": sha(planned), "intent_boundary_bytes": len(exact),
        "intent_boundary_state_bytes": len(bounded_state), "read_at_plus_one": "JSON_TOO_LARGE",
        "write_at_plus_one": "ORCH_INTENT_LIMIT", "wrong_writer": "ORCH_WRITER",
        "wrong_intent_actor_generation_post_digest_execution": "TASK_CAPACITY_INTENT",
        "wrong_task_with_selected_size": "JSON_TOO_LARGE", "exact_fixture_reconciled": True,
    }


def check_selected_bounds(root, owner, task):
    folder = root / TASK_PATH.parent
    task_file = root / TASK_PATH
    exact = padded_state(owner, task, STATE_MAX)
    raw = owner.task_json_text(exact, folder).encode()
    assert len(raw) == STATE_MAX
    assert owner.validate_state_shape(exact, folder, raw.decode()) == []
    put(task_file, raw)
    assert owner.read_task_json(folder)[1].encode() == raw

    with rejects(owner.TaskError, "ORCH_STATE_LIMIT"):
        owner.task_json_text(padded_state(owner, task, STATE_MAX + 1), folder)
    put(task_file, raw + b" ")
    with rejects(owner.TaskError, "JSON_TOO_LARGE"):
        owner.read_task_json(folder)
    with rejects(owner.orch.OrchestrationError, "ORCH_EDITION_ASSET"):
        builder_evidence(root, owner, exact, "result")
    put(task_file, raw)

    wrong = copy.deepcopy(exact)
    wrong["orchestration"]["events"][0]["revision"] += 1
    with rejects(owner.TaskError, "TASK_CAPACITY_ANCESTRY"):
        owner.state_capacity(wrong, folder)
    wrong = copy.deepcopy(exact)
    wrong["orchestration"]["writer"] = "/fixture/wrong-owner"
    with rejects(owner.TaskError, "TASK_CAPACITY_ANCESTRY"):
        owner.state_capacity(wrong, folder)
    unrelated = root / "Outside" / folder.name
    assert owner.state_capacity(exact, unrelated) == 1_000_000
    with rejects(owner.TaskError, "ORCH_STATE_LIMIT"):
        owner.task_json_text(exact, unrelated)
    identity = root / "project.json"
    original_identity = identity.read_bytes()
    put(identity, compact({"project_id": "fixture-other"}))
    with rejects(owner.TaskError, "TASK_CAPACITY_IDENTITY"):
        owner.read_task_json(folder)
    put(identity, original_identity)

    check = builder_evidence(root, owner, exact, "result")
    check.current()
    historical = json.loads(HISTORICAL[223][1])
    historical_boundary = padded_state(owner, historical, STATE_MAX)
    retained = root / check.scope / "fixture-exact-wide-owner-admission.json"
    put(retained, compact(historical_boundary))
    retained_bytes = retained.read_bytes()
    assert check.admission(ref(root, retained), check.binding, current_worker=False) == check.scope
    with rejects(owner.orch.OrchestrationError, "ORCH_EDITION_ASSET"):
        check.owned_json(ref(root, retained))
    put(retained, retained_bytes + b" ")
    with rejects(owner.orch.OrchestrationError, "ORCH_EDITION_ASSET"):
        check.admission(ref(root, retained), check.binding, current_worker=False)
    put(retained, retained_bytes)
    check.current()

    policy = root / POLICY_PATH
    policy_bytes = policy.read_bytes()
    policy.unlink()
    assert (root / PREDECESSOR).is_file() and owner.capacity_policy(folder) is None
    with rejects(owner.TaskError, "JSON_TOO_LARGE"):
        owner.read_task_json(folder)
    put(policy, policy_bytes + b" ")
    with rejects(owner.TaskError, "TASK_CAPACITY_POLICY"):
        owner.read_task_json(folder)
    put(policy, policy_bytes)
    assert task_file.read_bytes() == raw
    return {
        "state_boundary_bytes": len(raw), "read_at_plus_one": "JSON_TOO_LARGE",
        "write_at_plus_one": "ORCH_STATE_LIMIT", "wrong_folder": "ORCH_STATE_LIMIT",
        "wrong_project": "TASK_CAPACITY_IDENTITY",
        "detached_prefix_and_wrong_writer": "TASK_CAPACITY_ANCESTRY",
        "missing_successor_leaves_ordinary_limit": True, "altered_successor": "TASK_CAPACITY_POLICY",
        "exact_current_and_retained_edition_bytes": len(retained_bytes),
        "edition_current_and_retained_at_plus_one": "ORCH_EDITION_ASSET",
        "regular_metadata_path_remains_bounded": True,
    }


def check_readers(root, owner, board):
    sys.path.insert(0, str(root / COLLAB / "scripts"))
    from collaboration_install import assess_project
    from collaboration_task import CollaborationError, Context, provider_profile

    inventory = {path.relative_to(root).as_posix(): sha(path.read_bytes())
                 for path in (root / COLLAB).rglob("*") if path.is_file() and "__pycache__" not in path.parts}
    report = assess_project(root, expected_inventory=inventory)
    assert report["ready"] and report["owner_profile"] == "current", report["diagnostics"]
    profile, files = provider_profile(root)
    assert profile == "current" and len(files) == 8
    ctx = Context(root, str(TASK_PATH), MANAGER, ACTOR, EXECUTION, GENERATION, board)
    ctx.current()
    live = root / TASK_PATH
    raw = live.read_bytes()
    assert len(raw) == STATE_MAX and ctx.task_sha256 == sha(raw)

    sys.path.insert(0, str(root / APP / "scripts"))
    from project_app_sources import AppError
    from project_app_work import compatibility, detail, owner_read

    class FixtureReader(SimpleNamespace):
        def reference(self, owner, identifier, title, **fields):
            return {"owner": owner, "id": identifier, "title": title, **fields}

    reader = FixtureReader(root=root, package_root=root / APP, project_id=prior.PROJECT_ID)
    task_row, task_closure = compatibility(reader, "task")
    _, memory_closure = compatibility(reader, "memory")
    assert task_row["commands"] == ["status", "list", "show", "continue"]
    for asset in (POLICY_PATH, Path(PREDECESSOR)):
        assert str(asset) in task_closure and str(asset) in memory_closure
    projected = owner_read(reader, "task", "continue", TASK_ID)
    assert projected["mutated"] is False
    packet = projected["continuation"]
    assert packet["sha256"] == sha(raw) and packet["canonical_bytes"] == len(raw)
    assert "orchestration" not in packet and "task" not in projected
    projected_size = len(compact(projected))
    assert projected_size < 32768
    detail_result = detail(reader, TASK_ID)
    assert detail_result["status"] == "ready"
    displayed = detail_result["item"]
    assert displayed["revision"] == packet["revision"] and displayed["source"]["sha256"] == sha(raw)
    shown, show_bytes = command(root, "show", TASK_ID)
    assert shown["task"] == ctx.task and show_bytes > 2_000_000
    with rejects(AppError, "owner_output_limit"):
        owner_read(reader, "task", "show", TASK_ID)
    assert check_memory_origin(root, reader, owner_read) == []

    policy = root / POLICY_PATH
    policy_bytes = policy.read_bytes()
    put(policy, policy_bytes + b" ")
    with rejects(CollaborationError, "COLLAB_OWNER_UNSUPPORTED"):
        provider_profile(root)
    for name in ("task", "memory"):
        with rejects(AppError, "owner_incompatible"):
            compatibility(reader, name)
    put(policy, policy_bytes)
    ctx.current()
    assert live.read_bytes() == raw
    return {
        "canonical_bytes": len(raw), "canonical_sha256": sha(raw), "revision": packet["revision"],
        "collaboration_profile": profile, "collaboration_provider_files": len(files),
        "collaboration_context_read_bounded": True,
        "task_and_memory_closure_reopened": True, "app_task_detail_opened": True,
        "app_memory_reopened_wide_task_origin": True,
        "app_continue_compact_result_bytes": projected_size,
        "direct_cli_show_output_bytes": show_bytes, "app_raw_output_limit_bytes": 2_000_000,
        "app_show_refusal": "owner_output_limit", "task_bytes_unchanged_by_readers": True,
    }


def check_memory_origin(root, reader, owner_read):
    sys.path.insert(0, str(root / ".agents/skills/memory/scripts"))
    from memory_core import default_config

    put(root / "memory.yaml", compact(default_config(prior.PROJECT_ID, "Capacity fixture")))
    source = b"# Capacity fixture\nAn isolated reference for the owner check.\n"
    put(root / "README.md", source)
    stamp = "2026-11-15T00:00:00Z"
    identifier = "MEM-20261115-CAFE0001"
    path = f"MEMORY/{identifier}.md"
    metadata = {
        "schema_version": 1, "id": identifier, "project_id": prior.PROJECT_ID, "type": "lesson",
        "title": "Isolated capacity evidence", "state": "active", "created": stamp, "modified": stamp,
        "claim": {"level": "historical_context", "summary": "This fixture checks the exact Task origin."},
        "applicability": ["Isolated owner read"], "limitations": [], "confidence": "high",
        "sources": [{"path": "README.md", "sha256": sha(source), "kind": "source",
                     "locator": "section:Capacity fixture"}],
        "origin": {"task_id": TASK_ID, "task_path": str(TASK_PATH), "execution_id": EXECUTION,
                   "generation": GENERATION, "role": None},
        "lifecycle": {"supersedes": [], "superseded_by": None, "reason": None},
        "publication": {"actor_id": "/fixture", "actor_kind": "director",
                        "operation_id": "fixture-capacity-read", "approved_at": stamp},
    }
    put(root / path, b"---\n" + compact(metadata) + b"---\nCapacity fixture.\n")
    observed = owner_read(reader, "memory", "read", path)
    assert observed["metadata"]["id"] == identifier
    return observed["evidence"]["diagnostics"]


def main():
    # App runner mirrors must also stay inside the granted evidence directory.
    tempfile.tempdir = str(WORK)
    with tempfile.TemporaryDirectory(prefix="isolated-", dir=WORK) as scratch:
        root = Path(scratch).resolve()
        prepare(root)
        owner = prior.load("successor_capacity_task_owner", root / TASK_SCRIPT)
        folder = root / TASK_PATH.parent
        put(root / TASK_PATH, ANCHOR)
        a, text = owner.read_task_json(folder)
        assert a["revision"] == 128 and text.encode() == ANCHOR
        assert owner.task_json_text(owner.canonical_state(a), folder).encode() == ANCHOR
        active = owner.capacity_policy(folder)
        old = json.loads(exact_ref(TICKET["previous_selected_asset"]["retained"]))["exceptions"][0]
        assert {field for field in active if active[field] != old[field]} == {"state_max_bytes", "intent_max_bytes"}
        for row, name, expected in zip(
            TICKET["protected_policy_inputs"],
            (owner.CAPACITY_TASK_FOLDER, owner.MIGRATION_CAPACITY_TASK_FOLDER),
            ((2_000_000, 2_000_000), (24_000_000, 25_000_000)), strict=True,
        ):
            assert (root / row["path"]).read_bytes() == exact_ref(row)
            selected = owner.capacity_policy(root / "Tasks" / name)
            assert (selected["state_max_bytes"], selected["intent_max_bytes"]) == expected
        assert owner.MAX_JSON_BYTES == owner.MAX_PAYLOAD_BYTES == owner.TASK_ENCODING_CUTOVER_BYTES == 1_000_000
        assert owner.MAX_RESPONSE_BYTES == owner.orch._EDITION_METADATA_BYTES == 250_000
        assert owner.orch._EDITION_TASK_BYTES == STATE_MAX
        assert (owner.orch._EDITION_JOB_BYTES, owner.orch._EDITION_JOB_SECONDS,
                owner.orch._EDITION_WINDOW, owner.orch._EDITION_WINDOW_BYTES,
                owner.orch._EDITION_NODE_ITEMS, owner.orch._EDITION_NODE_READS) == (
                    128 * 1024 * 1024, 300, 20, 32768, 32, 256)

        history, frozen = check_historical(root, owner)
        recovery = check_intent_and_recovery(root, owner, frozen)
        recovered = json.loads((root / TASK_PATH).read_bytes())
        current, board = board_event(root, recovered, "WideSuccessor")
        boundary = check_selected_bounds(root, owner, current)
        readers = check_readers(root, owner, board)
        print(json.dumps({
            "schema_version": 1, "status": "passed", "r128_anchor_sha256": sha(ANCHOR),
            "r228_frozen_sha256": sha(FROZEN), "historical_admissions": history,
            "scope_bounds": boundary, "interrupted_recovery_and_intent_bounds": recovery,
            "consuming_readers": readers, "ordinary_and_historical_limits_match": True,
            "untouched_edition_job_and_table_limits_match": True, "service_started": False,
        }, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
