"""Exercise the staged owner against the exact r128 preimage in disposable copies."""
from contextlib import contextmanager
import copy
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
from types import SimpleNamespace

WORK = Path(__file__).resolve().parent
PROJECT = WORK.parents[4]
SELECTION_PATH = WORK.parent.parent / "manager/g2-capacity-stage-inputs/selected-task.json"
SELECTION = json.loads(SELECTION_PATH.read_bytes())
STAGED = WORK / "postimages"
TASK_PATH = Path(SELECTION["task_path"])
TASK_ID = SELECTION["task"]
TASK_SCRIPT = Path(".agents/skills/agent-task/scripts/task_state.py")
APP = Path(".agents/skills/ontology")
APP_MANIFEST = APP / "assets/project-app/owner-compatibility.json"
COLLAB = Path(".agents/skills/collaborate")
POLICY_PATH = Path(SELECTION["expected_new_asset"])
PROJECT_ID = "sys4ai-the-aether-flow"
STATE_MAX = SELECTION["stage_ceiling_bytes"]["state"]
INTENT_MAX = SELECTION["stage_ceiling_bytes"]["intent"]
GENERIC_MAX = SELECTION["ordinary_ceiling_bytes"]
MANAGER = SELECTION["manager"]
MANAGER_ACTOR = SELECTION["writer"]
WORKER = "edition-continuation-worker"
EXECUTION = SELECTION["execution"]
GENERATION = SELECTION["generation"]


def sha(data):
    return hashlib.sha256(data).hexdigest()


def compact(value):
    return (json.dumps(value, ensure_ascii=False, separators=(",", ":")) + "\n").encode()


def put(path, raw):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(raw)


def ref(root, path):
    return {"path": path.relative_to(root).as_posix(), "sha256": sha(path.read_bytes())}


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def clone(root, raw):
    path = Path(raw)
    source = STAGED / path
    if not source.is_file():
        source = PROJECT / path
    assert source.is_file() and not source.is_symlink()
    target = root / path
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(source, target)


@contextmanager
def rejects(error, code):
    try:
        yield
    except error as exc:
        assert exc.code == code, (code, exc.code, str(exc))
    else:
        raise AssertionError(f"Expected {code}")


def command(root, operation, *arguments, payload=None, fault=None, code=0):
    env = dict(os.environ)
    env.pop("TASK_STATE_FAULT", None)
    if fault:
        env["TASK_STATE_FAULT"] = fault
    proc = subprocess.run(
        [sys.executable, "-B", str(root / TASK_SCRIPT), "--project-root", str(root),
         operation, *arguments],
        input=compact(payload) if payload is not None else None,
        capture_output=True, env=env, timeout=25,
    )
    assert proc.returncode == code, (operation, proc.returncode, proc.stdout[:2000], proc.stderr[:1000])
    return json.loads(proc.stdout), len(proc.stdout)


def append(root, current, kind, name, data, *, actor=MANAGER_ACTOR, fault=None, code=0):
    event = dict(event_id=name, actor=actor, execution_id=EXECUTION, generation=GENERATION,
                 kind=kind, data=data)
    response = dict(
        work_completed=["Exercised a bounded isolated capacity fixture."],
        verification_evidence=["Measured the actual staged owner's canonical bytes in a disposable copy."],
        user_response_summary="Capacity fixture only.",
        current_summary="The isolated capacity fixture retains its exact original event prefix.",
        next_step="Inspect the bounded fixture outputs.",
        blockers=[], open_questions=[], relevant_files=[],
    )
    return command(root, "orchestrate", TASK_ID, "--expected-revision", str(current),
                   payload={"event": event, "response": response}, fault=fault, code=code)[0]


def large_definition(n, item_length, text_length):
    indexed = lambda prefix: [f"{prefix}-{i:04d} " + "x" * item_length for i in range(500)]
    text = "x" * text_length
    return {
        "subtask_id": f"FIXTURE-CAPACITY-{n}",
        "baseline": {
            "objective": "Isolated same-lineage capacity event " + text,
            "requirements": indexed("requirement"), "inputs": [], "dependencies": [],
            "criteria": indexed("criterion"), "category": "generic", "rationale": text,
            "reads": [], "writes": [f"FixtureEvidence/worker-{n}"], "protected": ["Tasks"],
            "authority": text, "implementation_required": False, "deliverable": text,
            "stop": text, "slots": [
                {"slot": "worker", "function": "worker", "perspective": text, "solver_slot": None},
            ],
        },
    }


def prepare(root):
    app = json.loads((STAGED / APP_MANIFEST).read_bytes())
    for name in ("task", "memory", "roles"):
        for path, expected in app["owners"][name]["files"].items():
            clone(root, path)
            assert sha((root / path).read_bytes()) == expected, path
    for item in ("AGENTS.md", "SOUL.md", "ROLE.md", "project.json", APP_MANIFEST,
                 APP / "scripts/project_app_work.py", APP / "scripts/project_app_sources.py",
                 ".agents/skills/task/SKILL.md", ".agents/skills/agent-task/SKILL.md"):
        clone(root, item)
    for path in (PROJECT / COLLAB).rglob("*"):
        if path.is_file() and "__pycache__" not in path.parts:
            clone(root, path.relative_to(PROJECT))
    raw = (PROJECT / SELECTION["canonical_preimage"]["path"]).read_bytes()
    assert sha(raw) == SELECTION["canonical_preimage"]["sha256"]
    first = json.loads(raw)
    put(root / TASK_PATH, raw)
    responses = TASK_PATH.parent / "responses"
    for response in sorted((PROJECT / responses).iterdir()):
        match = re.fullmatch(r"Task-Response-(\d+)-.+\.md", response.name)
        if match and int(match[1]) <= first["response_count"]:
            clone(root, response.relative_to(PROJECT))
    return first, raw


def test_lineage_and_transactions(root, owner, first, raw):
    folder = root / TASK_PATH.parent
    state, text = owner.read_task_json(folder)
    assert state == first and text.encode() == raw and len(raw) == 772432
    assert len(compact(state)) == 582528
    assert len(state["orchestration"]["events"]) == 127
    assert owner.validate_state_shape(state, folder, text) == []
    assert owner.task_json_text(owner.canonical_state(state), folder).encode() == raw
    assert owner.TASK_ENCODING_CUTOVER_BYTES == GENERIC_MAX
    same_revision = copy.deepcopy(state)
    same_revision["current_summary"] += " Different bytes."
    with rejects(owner.TaskError, "TASK_CAPACITY_PREIMAGE"):
        owner.state_capacity(same_revision, folder)

    definition = large_definition(1, 115, 19_000)
    report = append(root, 128, "subtask.define", "Capacity-Wrong-Writer", definition,
                    actor="/fixture/unauthorized", code=2)
    assert report["errors"][0]["code"] == "ORCH_WRITER"
    assert (root / TASK_PATH).read_bytes() == raw

    report = append(root, 128, "subtask.define", "Capacity-First-Append", definition,
                    fault="after_response_publish", code=9)
    assert report["errors"][0]["code"] == "TRANSACTION_INCOMPLETE"
    tasks = root / "Tasks"
    paths = list((tasks / ".tmp").glob("TXN-*.json"))
    assert len(paths) == 1
    path = paths[0]
    intent, text = owner.read_transaction_intent(path, tasks)
    intent_bytes = len(text.encode())
    assert GENERIC_MAX < intent_bytes <= INTENT_MAX
    planned = intent["planned_state"]
    encoded = owner.task_json_text(planned, folder).encode()
    assert GENERIC_MAX < len(encoded) < STATE_MAX
    assert encoded == compact(planned) and sha(encoded) == intent["post_state_sha256"]
    assert intent["pre_state_sha256"] == sha(raw)
    assert (root / TASK_PATH).read_bytes() == raw
    assert owner.validate_state_shape(planned, folder, encoded.decode()) == []
    with rejects(owner.TaskError, "ORCH_STATE_LIMIT"):
        owner.task_json_text(planned, root / "Tasks/unrelated")

    recover = dict(repair_type="transaction", operation_id=path.stem, actor=MANAGER_ACTOR,
                   execution_id=EXECUTION, generation=GENERATION)
    command(root, "reconcile", TASK_ID, "--expected-revision", "128", payload=recover)
    assert not path.exists() and (root / TASK_PATH).read_bytes() == encoded
    retained = json.loads(encoded)
    report = append(root, 129, "subtask.define", "Capacity-Intent-Overflow",
                    large_definition(2, 94, 17_000), code=2)
    assert report["errors"][0]["code"] == "ORCH_INTENT_LIMIT"
    assert (root / TASK_PATH).read_bytes() == encoded and not list((tasks / ".tmp").glob("TXN-*.json"))
    second = append(root, 129, "subtask.define", "Capacity-Second-Append", large_definition(2, 72, 15_000))
    assert second["revision_after"] == 130
    updated = (root / TASK_PATH).read_bytes()
    current = json.loads(updated)
    assert GENERIC_MAX < len(updated) <= STATE_MAX
    assert updated == compact(current)
    assert current["orchestration"]["events"][:127] == first["orchestration"]["events"]
    assert current["orchestration"]["history"] == first["orchestration"]["history"]
    assert current["orchestration"]["events"][-1]["event_id"] == "Capacity-Second-Append"
    report = append(root, 130, "subtask.define", "Capacity-Over-Cap-Append", large_definition(3, 115, 19_000), code=2)
    assert report["errors"][0]["code"] == "ORCH_STATE_LIMIT"
    assert (root / TASK_PATH).read_bytes() == updated and not list((tasks / ".tmp").glob("TXN-*.json"))
    print(f"r128 exact 772432 pretty and 582528 compact bytes, with 127 original events. "
          f"Accepted compact r129 {len(encoded)} bytes, exact recovered intent {intent_bytes} bytes, "
          f"and r130 {len(updated)} bytes. Wrong writer and both state and intent overflow preserved the prior bytes.")
    return retained, current, intent, path


def exact_state(owner, current):
    state = copy.deepcopy(current)
    stamp = state["created_at"]
    original_threads = state["thread_refs"]
    example = dict(thread_id="fixture-00000", title="x" * 120, first_seen_at=stamp, last_seen_at=stamp)
    count = (STATE_MAX - len(compact(state))) // (len(compact(example)))
    new = [dict(example, thread_id=f"fixture-{index:05}") for index in range(count)]
    assert new
    state["thread_refs"] = original_threads + new
    remaining = STATE_MAX - len(compact(state))
    for row in new:
        extra = min(500 - len(row["title"]), remaining)
        row["title"] += "x" * extra
        remaining -= extra
        if remaining == 0:
            break
    assert remaining == 0
    return owner.canonical_state(state)


def test_exact_bounds(root, owner, current, intent, intent_path):
    folder = root / TASK_PATH.parent
    exact = exact_state(owner, current)
    raw = owner.task_json_text(exact, folder).encode()
    current_path = root / TASK_PATH
    prior = current_path.read_bytes()
    assert len(raw) == STATE_MAX
    assert owner.validate_state_shape(exact, folder, raw.decode()) == []
    put(current_path, raw)
    assert owner.read_task_json(folder)[1].encode() == raw
    put(current_path, raw + b" ")
    with rejects(owner.TaskError, "JSON_TOO_LARGE"):
        owner.read_task_json(folder)
    put(current_path, prior)
    for field, value in [("writer", "/fixture/other"), ("generation", 1), ("manager_id", "different"),
                         ("execution_id", "OTHER"), ("history", [{"detached": True}])]:
        other = copy.deepcopy(current)
        other["orchestration"][field] = value
        with rejects(owner.TaskError, "TASK_CAPACITY_ANCESTRY"):
            owner.state_capacity(other, folder)
    other = copy.deepcopy(current)
    other["orchestration"]["events"][0]["revision"] += 1
    with rejects(owner.TaskError, "TASK_CAPACITY_ANCESTRY"):
        owner.state_capacity(other, folder)
    assert owner.state_capacity(current, root / "Outside" / folder.name) == GENERIC_MAX

    # The actual durable intent/reconcile above supplied a complete operation.
    # This padded copy exercises only the independent raw byte admission limit.
    bounded = copy.deepcopy(intent)
    size = len(owner.transaction_intent_text(bounded, folder).encode())
    bounded["response_content"] += "x" * (INTENT_MAX - size)
    raw_intent = owner.transaction_intent_text(bounded, folder).encode()
    assert len(raw_intent) == INTENT_MAX
    put(intent_path, raw_intent)
    assert owner.read_transaction_intent(intent_path, root / "Tasks")[0] == bounded
    put(intent_path, raw_intent + b" ")
    with rejects(owner.TaskError, "JSON_TOO_LARGE"):
        owner.read_transaction_intent(intent_path, root / "Tasks")
    bounded["response_content"] += "x"
    with rejects(owner.TaskError, "ORCH_INTENT_LIMIT"):
        owner.transaction_intent_text(bounded, folder)
    for field, value in [("actor", "/fixture/other"), ("generation", 1), ("pre_state_sha256", "0" * 64),
                         ("post_state_sha256", "0" * 64), ("execution_id", "OTHER")]:
        changed = dict(intent, **{field: value})
        with rejects(owner.TaskError, "TASK_CAPACITY_INTENT"):
            owner.transaction_intent_text(changed, folder)
    put(intent_path, compact(dict(intent, task_id="TASK-20261115-AAAAAAAA")))
    with rejects(owner.TaskError, "JSON_TOO_LARGE"):
        owner.read_transaction_intent(intent_path, root / "Tasks")
    intent_path.unlink()

    policy_path = root / POLICY_PATH
    policy_raw = policy_path.read_bytes()
    policy_path.unlink()
    assert owner.capacity_policy(folder) is None
    with rejects(owner.TaskError, "JSON_TOO_LARGE"):
        owner.read_task_json(folder)
    put(policy_path, policy_raw + b" ")
    with rejects(owner.TaskError, "TASK_CAPACITY_POLICY"):
        owner.read_task_json(folder)
    put(policy_path, policy_raw)
    other_project = root / "project.json"
    original_project = other_project.read_bytes()
    put(other_project, compact({"project_id": "fixture-other"}))
    with rejects(owner.TaskError, "TASK_CAPACITY_IDENTITY"):
        owner.read_task_json(folder)
    put(other_project, original_project)
    print(f"Exact {STATE_MAX}-byte state and {INTENT_MAX}-byte intent admitted, +1 rejected. "
          "Wrong identity, changed or missing policy, detached prefix/history, wrong owner, wrong intent digest, "
          "and over-default unrelated intent keep their existing rejection behavior.")
    return exact


def test_earlier_policies(root, owner):
    previous = [
        (owner.CAPACITY_TASK_FOLDER, (2_000_000, 2_000_000)),
        (owner.MIGRATION_CAPACITY_TASK_FOLDER, (24_000_000, 25_000_000)),
    ]
    for (folder_name, expected), policy in zip(previous, SELECTION["protected_policies"], strict=True):
        assert sha((root / policy["path"]).read_bytes()) == policy["sha256"]
        folder = root / "Tasks" / folder_name
        selection = owner.capacity_policy(folder)
        assert selection["task_path"] == (folder.relative_to(root) / "task.json").as_posix()
        assert (selection["state_max_bytes"], selection["intent_max_bytes"]) == expected
        assert selection["encoding_cutover_bytes"] == GENERIC_MAX
    assert owner.capacity_policy(root / "Tasks" / "unrelated") is None
    assert owner.MAX_JSON_BYTES == owner.MAX_PAYLOAD_BYTES == GENERIC_MAX and owner.MAX_RESPONSE_BYTES == 250000
    print("Unchanged reviewed policy bytes select qualification 2000000/2000000 and "
          "migration 24000000/25000000. Generic JSON/request 1000000 and response/evidence 250000 remain in force.")


def local_roles(root, current, retained):
    selected = current["orchestration"]["assignments"]
    for aid in (MANAGER, WORKER):
        for path_key, digest_key in [("agents_path", "agents_sha256"), ("role_path", "role_sha256")]:
            role = selected[aid]["role"]
            clone(root, role[path_key])
            assert sha((root / role[path_key]).read_bytes()) == role[digest_key]
    role = load("capacity_fixture_catalog", root / ".agents/skills/manage-subagent-roles/scripts/role_catalog.py")
    index = root / "Roles/INDEX.md"
    index.write_text(role.render_index(role.build_catalog(root)))
    catalog = root / "FixtureEvidence/role-catalog.json"
    put(catalog, compact(role.build_catalog(root).to_dict()))
    # Only the disposable post-ancestor copies bind the locally generated catalog.
    for state in (current, retained):
        for aid in (MANAGER, WORKER):
            state["orchestration"]["assignments"][aid]["role"]["catalog"] = ref(root, catalog)


def test_admission(root, owner, current, retained, exact):
    orch = owner.orch
    folder = root / TASK_PATH.parent
    live_path = root / TASK_PATH
    prior = live_path.read_bytes()
    before = copy.deepcopy(retained)
    live = copy.deepcopy(exact)
    local_roles(root, live, before)
    live["thread_refs"][-1]["title"] += "x" * (STATE_MAX - len(compact(live)))
    live = owner.canonical_state(live)
    raw = owner.task_json_text(live, folder).encode()
    assert GENERIC_MAX < len(raw) <= STATE_MAX
    put(live_path, raw)
    clone(root, orch._EDITION_PLAN["path"])
    o = live["orchestration"]
    a = o["assignments"][WORKER]
    work = a["fit"]["writes"][0]
    binding = orch._edition_binding(a, o, TASK_PATH.as_posix())
    policy = root / "FixtureEvidence/edition-asset-policy.json"
    put(policy, compact(dict(schema_version=1, kind="edition_asset_policy", project=PROJECT_ID,
                             plan=orch._EDITION_PLAN, task_path=TASK_PATH.as_posix(), task_id=TASK_ID,
                             execution=EXECUTION, generation=GENERATION, manager_assignment=MANAGER,
                             manager_actor=MANAGER_ACTOR, subtask=a["subtask_id"], operation="part_build",
                             allowed_roles=[a["role"]["name"]])))
    admission = root / work / "fixture-admission.json"
    before = owner.canonical_state(before)
    old_raw = owner.task_json_text(before, folder).encode()
    assert GENERIC_MAX < len(old_raw) < STATE_MAX
    put(admission, old_raw)
    check = orch._EditionAssetEvidence(live, o, a, root, folder, ref(root, policy), "write")
    check.current()
    assert check.admission(ref(root, admission), binding, current_worker=True) == work

    detached = copy.deepcopy(before)
    # The stored event hash excludes its revision. A different retained revision
    # still passes the owner's structural check and is rejected by the prefix check.
    detached["orchestration"]["events"][0]["revision"] += 1
    put(admission, compact(detached))
    with rejects(orch.OrchestrationError, "ORCH_EDITION_ASSET"):
        check.admission(ref(root, admission), binding, current_worker=True)
    put(admission, old_raw + b" " * (STATE_MAX + 1 - len(old_raw)))
    with rejects(orch.OrchestrationError, "ORCH_EDITION_ASSET"):
        check.admission(ref(root, admission), binding, current_worker=True)
    put(admission, old_raw)
    with rejects(orch.OrchestrationError, "ORCH_EDITION_ASSET"):
        check.owned_json(ref(root, admission))
    put(live_path, raw + b" " * (STATE_MAX + 1 - len(raw)))
    with rejects(orch.OrchestrationError, "ORCH_EDITION_ASSET"):
        orch._EditionAssetEvidence(live, o, a, root, folder, ref(root, policy), "write")
    put(live_path, prior)
    print(f"Actual isolated current edition admission accepted {len(raw)} bytes and retained admission "
          f"accepted {len(old_raw)} bytes. Both reject {STATE_MAX+1}, and detached events and generic metadata remain bounded.")


def test_readers(root, owner, current):
    sys.path.insert(0, str(root / COLLAB / "scripts"))
    from collaboration_install import assess_project
    from collaboration_task import CollaborationError, Context, provider_profile
    inventory = {p.relative_to(root).as_posix(): sha(p.read_bytes())
                 for p in (root / COLLAB).rglob("*") if p.is_file() and "__pycache__" not in p.parts}
    assessed = assess_project(root, expected_inventory=inventory)
    assert assessed["ready"] and assessed["owner_profile"] == "current", assessed["diagnostics"]
    profile, pinned = provider_profile(root)
    assert profile == "current" and len(pinned) == 7
    policy_path = root / POLICY_PATH
    asset = policy_path.read_bytes()
    policy_path.unlink()
    with rejects(CollaborationError, "COLLAB_OWNER_UNSUPPORTED"):
        provider_profile(root)
    put(policy_path, asset)
    assert provider_profile(root)[0] == profile

    live_path = root / TASK_PATH
    pre_read = live_path.read_bytes()
    active = copy.deepcopy(current)
    local_roles(root, active, copy.deepcopy(active))
    put(live_path, owner.task_json_text(owner.canonical_state(active), live_path.parent).encode())
    manager_dir = active["orchestration"]["assignments"][MANAGER]["fit"]["writes"][1]
    board = root / manager_dir / "fixture-capacity-policy.json"
    put(board, compact({
        "version": 1, "project": str(root), "task": TASK_ID, "execution": EXECUTION,
        "generation": GENERATION, "manager": MANAGER, "topology": "common-store-cooperative",
        "participants": {MANAGER: {"namespace": manager_dir + "/collaboration", "subtask_id": None}},
        "subtasks": {}, "bounds": {"record_bytes": 65536, "output_bytes": 32768, "page_items": 20},
    }))
    artifact = "fixture-capacity-collaboration"
    registered = append(root, 130, "artifact.register", "Capacity-Board-Registration",
                        {"artifact_id": artifact, "assignment_id": MANAGER,
                         "source_path": board.relative_to(root).as_posix()})
    assert registered["revision_after"] == 131
    state = json.loads(live_path.read_bytes())["orchestration"]
    registered_path = live_path.parent / state["artifacts"][artifact]["path"]
    ctx = Context(root, TASK_PATH.as_posix(), MANAGER, MANAGER_ACTOR, EXECUTION, GENERATION,
                  ref(root, registered_path))
    ctx.current()
    assert ctx.task_sha256 == sha(live_path.read_bytes())
    assert GENERIC_MAX < len(live_path.read_bytes()) <= STATE_MAX

    sys.path.insert(0, str(root / APP / "scripts"))
    from project_app_sources import AppError
    from project_app_work import compatibility, owner_read
    reader = SimpleNamespace(root=root, package_root=root / APP, project_id=PROJECT_ID)
    commands, task_closure = compatibility(reader, "task")
    assert commands["commands"] == ["status", "list", "show", "continue"]
    _, memory_closure = compatibility(reader, "memory")
    assert str(POLICY_PATH) in task_closure and str(POLICY_PATH) in memory_closure
    continued, continue_output = command(root, "continue", TASK_ID)
    canonical = live_path.read_bytes()
    packet = continued["continuation"]
    assert packet["sha256"] == sha(canonical) and packet["canonical_bytes"] == len(canonical)
    assert "task" not in continued and "orchestration" not in packet and continue_output < 32768
    assert owner_read(reader, "task", "continue", TASK_ID)["continuation"] == packet
    shown, show_output = command(root, "show", TASK_ID)
    assert shown["task"] == json.loads(canonical) and show_output > continue_output
    if show_output <= 2_000_000:
        assert owner_read(reader, "task", "show", TASK_ID)["task"] == shown["task"]
    else:
        with rejects(AppError, "owner_output_limit"):
            owner_read(reader, "task", "show", TASK_ID)
    asset_raw = policy_path.read_bytes()
    put(policy_path, asset_raw + b" ")
    for package in ("task", "memory"):
        with rejects(AppError, "owner_incompatible"):
            compatibility(reader, package)
    put(policy_path, asset_raw)

    sys.path.insert(0, str(root / ".agents/skills/memory/scripts"))
    from memory_core import default_config
    put(root / "memory.yaml", compact(default_config(PROJECT_ID, "Æther-Flow capacity fixture")))
    put(root / "README.md", b"# Capacity fixture\nA disposable evidence note for the owner check.\n")
    timestamp = "2026-11-15T00:00:00Z"
    identifier = "MEM-20261115-CAFE0001"
    note = root / f"MEMORY/{identifier}.md"
    meta = {
        "schema_version": 1, "id": identifier, "project_id": PROJECT_ID, "type": "lesson",
        "title": "A disposable capacity finding", "state": "active", "created": timestamp, "modified": timestamp,
        "claim": {"level": "historical_context", "summary": "This note identifies the disposable capacity origin."},
        "applicability": ["Isolated owner read"], "limitations": [], "confidence": "high",
        "sources": [{"path": "README.md", "sha256": sha((root / "README.md").read_bytes()),
                     "kind": "source", "locator": "section:Capacity fixture"}],
        "origin": {"task_id": TASK_ID, "task_path": TASK_PATH.as_posix(), "execution_id": EXECUTION,
                   "generation": GENERATION, "role": None},
        "lifecycle": {"supersedes": [], "superseded_by": None, "reason": None},
        "publication": {"actor_id": "/fixture", "actor_kind": "director",
                        "operation_id": "fixture-capacity-read", "approved_at": timestamp},
    }
    put(note, b"---\n" + compact(meta) + b"---\nFixture note.\n")
    memory = owner_read(reader, "memory", "read", note.relative_to(root).as_posix())
    assert memory["metadata"]["id"] == identifier
    assert memory["evidence"]["diagnostics"] == [], memory["evidence"]["diagnostics"]
    assert live_path.read_bytes() == canonical and pre_read != canonical
    print(f"Complete collaboration profile validated and read the {len(canonical)}-byte Task. "
          f"App bounded continue {continue_output} output bytes and raw show {show_output} output bytes "
          "used the actual isolated Runner. App memory read verified the note's exact current Task origin; "
          "modified/missing policy checks failed closed.")


def main():
    # Every temporary copy and App mirror lives under this assignment's evidence directory.
    tempfile.tempdir = str(WORK)
    with tempfile.TemporaryDirectory(prefix="isolated-", dir=WORK) as scratch:
        root = Path(scratch).resolve()
        first, raw = prepare(root)
        owner = load("capacity_fixture_task_owner", root / TASK_SCRIPT)
        retained, current, intent, path = test_lineage_and_transactions(root, owner, first, raw)
        exact = test_exact_bounds(root, owner, current, intent, path)
        test_earlier_policies(root, owner)
        test_admission(root, owner, current, retained, exact)
        test_readers(root, owner, current)


if __name__ == "__main__":
    main()
