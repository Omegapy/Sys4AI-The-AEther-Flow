"""Exercise the exact selected Task reader in a mirror with an enforced read boundary."""

import argparse
from contextlib import contextmanager
from copy import deepcopy
import errno
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import sys

TASK = "TASK-20261115-13533EC8"
EXECUTION = "EXEC-20261115-1065D00E-R2"
FOLDER = Path("Tasks/Task-ther-flow-human-readable-research-workflow-plan-20261115-106-2026-11-15--13533EC8")
TASK_STATE = ".agents/skills/agent-task/scripts/task_state.py"
ORCHESTRATION = ".agents/skills/agent-task/scripts/orchestration_state.py"
ADMISSION = "EDITION-ADMISSION"
DEPENDENT = "PART-DELIVERY-ADAPTER"
VERIFICATIONS = {
    ADMISSION: "20cab9b07ef9ec869810868523d328bc7f99d14a8f8a32cffb28693c3f96c213",
    DEPENDENT: "3d9e8ac17c6634d4c63720262007221f968be101485707f7c94fa3dd93d3d82d",
}
EVENTS = {
    88: "896c7dac5d0ed4777125b9b3180ce17bbdfcc0ee88f6d8edfc3a1bd7a8a734a7",
    242: "01f7a09d3f3ce11b5449896845abd833967f2bac5d809c6283e215c80bd83d09",
}


def require(condition, detail):
    if not condition:
        raise RuntimeError(detail)


def file_sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_provider(root):
    spec = importlib.util.spec_from_file_location("sealed_task_state", root / TASK_STATE)
    provider = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = provider
    spec.loader.exec_module(provider)
    require(Path(provider.orch.__file__) == root / ORCHESTRATION, "Wrong orchestration module")
    require(
        Path(provider.orch.native.__file__).parent == (root / ORCHESTRATION).parent,
        "Wrong native observation module",
    )
    return provider


def confine(project, root):
    task = project / FOLDER / "task.json"
    try:
        fd = os.open(task, os.O_RDONLY)
    except OSError as error:
        require(error.errno in {errno.EACCES, errno.EPERM}, "Unexpected confinement error")
    else:
        os.close(fd)
        raise RuntimeError("Host confinement permitted opening the live Task")

    observed = set()

    def audit(kind, args):
        if kind != "open" or isinstance(args[0], int):
            return
        path = Path(os.fsdecode(args[0])).absolute().resolve()
        if path.is_relative_to(project):
            require(path.is_relative_to(root), "Project operand opened outside fixture")
            observed.add(path.relative_to(root).as_posix())

    sys.addaudithook(audit)
    return observed


def read_task(provider, root):
    folder = root / FOLDER
    task, raw = provider.read_task_json(folder)
    require(not provider.validate_state_shape(task, folder, raw), "Noncanonical Task fixture")
    return task


def verify_original(provider, root, task):
    owner = task["orchestration"]
    require(task["task_id"] == TASK, "Detached Task")
    require(owner["execution_id"] == EXECUTION and owner["generation"] == 2, "Detached execution")
    relevant = {
        event["revision"]: event for event in owner["events"] if event["revision"] in EVENTS
    }
    require({rev: event["sha256"] for rev, event in relevant.items()} == EVENTS, "Detached events")
    result = relevant[88]["data"]
    verification = relevant[242]["data"]
    require(owner["results"][result["result_id"]] == result, "Replaced original result")
    require(owner["subtasks"][ADMISSION]["verified"][-1] == verification, "Replaced original verification")
    require(
        owner["subtasks"][DEPENDENT]["dependency_versions"][ADMISSION] == VERIFICATIONS[ADMISSION],
        "Changed dependent binding",
    )
    observed = {}
    for sid, expected in VERIFICATIONS.items():
        actual = provider.orchestration_call(
            provider.orch.verified_current, owner, sid, task, root, root / FOLDER
        )
        observed[sid] = provider.orch.hash_json(actual)
        require(observed[sid] == expected, f"Changed {sid} verification")
    return observed


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("project", type=Path)
    parser.add_argument("root", type=Path)
    parser.add_argument("--staged", action="store_true")
    options = parser.parse_args()
    root = options.root
    os.chdir(root)
    opened = confine(options.project, root)
    provider = load_provider(root)
    task = read_task(provider, root)
    if options.staged:
        report = check_candidate(provider, root, task)
        report.update(
            outside_fixture_project_opens=0,
            live_task_open="denied by host",
            requested_project_leaf_names=len(opened),
        )
        print(json.dumps(report, indent=2, sort_keys=True))
        return
    observed = verify_original(provider, root, task)
    print(json.dumps({
        "fixture": root.name,
        "revision": task["revision"],
        "task_sha256": file_sha(root / FOLDER / "task.json"),
        "verified": observed,
        "selected_events": EVENTS,
        "fixture_project_operands_opened": sorted(opened),
        "outside_fixture_project_opens": 0,
        "live_task_open": "denied by host",
    }, indent=2, sort_keys=True))


def inspect(provider, root, task, sid=DEPENDENT):
    return provider.orch.verified_current(task["orchestration"], sid, task, root, root / FOLDER)


def ref(root, relative):
    return {"path": str(relative), "sha256": file_sha(root / relative)}


def encode(value):
    return (json.dumps(value, sort_keys=True, indent=2) + "\n").encode()


def put(root, relative, data):
    p = root / relative
    p.parent.mkdir(parents=True, exist_ok=True)
    with p.open("xb") as stream:
        stream.write(data)
    return ref(root, relative)


def commit_technical_result(provider, root, task):
    """Append a synthetic independent outcome through the actual owner transforms."""

    o = provider.orch
    sid = o._EDITION_INSPECTION_TECHNICAL
    aid = o._EDITION_INSPECTION_TECH_ASSIGNMENT
    rid = o._EDITION_INSPECTION_TECH_RESULT
    artifact = o._EDITION_INSPECTION_OUTCOME
    scope = o._EDITION_WORK + "/" + aid
    archive = o._EDITION_INSPECTION_ARCHIVE
    folder = root / FOLDER
    initial = deepcopy(task)
    task = deepcopy(task)
    owner = task["orchestration"]

    def apply(kind, data):
        current = task["orchestration"]
        event = {
            "event_id": f"staged-technical-r{task['revision'] + 1}",
            "actor": current["writer"],
            "execution_id": current["execution_id"],
            "generation": current["generation"],
            "kind": kind,
            "data": data,
        }
        advanced, writes = o.apply(task, event, root, folder)
        task.update(orchestration=advanced, revision=task["revision"] + 1)
        for output in writes:
            put(root, FOLDER / output["path"], output["content"])

    original = initial["orchestration"]["subtasks"][ADMISSION]["verified"][-1]
    old = {item["path"]: item for item in original["inspection"]}
    paths = (ORCHESTRATION, TASK_STATE)
    rows = [{
        "original": old[path],
        "retained": ref(root, f"{archive}/retained/{path}"),
        "reviewed": ref(root, f"{archive}/reviewed/{path}"),
        "installed": ref(root, path),
    } for path in paths]
    checks = [row[field] for row in rows for field in ("retained", "reviewed", "installed")]
    for row in rows:
        require(row["retained"]["sha256"] == row["original"]["sha256"], "Wrong fixture preimage")
        require(row["reviewed"]["sha256"] == row["installed"]["sha256"], "Wrong fixture postimage")
        require(row["installed"]["sha256"] != row["original"]["sha256"], "Missing staged change")

    criterion = "The exact staged reviewed and installed inspection replacements match their retained preimages."
    baseline = {
        "objective": "Check the staged technical outcome independently of the original verification.",
        "requirements": ["PLAN-20261115-1065D00E r2 / TASK-007"],
        "inputs": [o._EDITION_PLAN],
        "dependencies": [],
        "criteria": [criterion],
        "category": "generic",
        "rationale": "This deterministic technical producer is distinct in the fixture ledger.",
        "reads": [*paths, archive],
        "writes": [scope],
        "protected": ["Tasks"],
        "authority": "Synthetic closed fixture only.",
        "implementation_required": True,
        "deliverable": "Registered exact staged operand outcome.",
        "stop": "Return after the fixture technical closure.",
        "slots": [{"slot": "technician", "function": "worker", "perspective": "Review staged package bytes", "solver_slot": None}],
    }
    apply("subtask.define", {"subtask_id": sid, "baseline": baseline})

    # The sealed reader closure excludes the live catalog and runtime-grant
    # inputs needed to make a new reservation. Seed a reserved assignment only.
    # The subsequent receipts, registration, observation and verification go
    # through the real Task transform. They do not attest any live native run.
    owner = task["orchestration"]
    prior = owner["assignments"]["part-adapter-successor-check"]
    digest = owner["subtasks"][sid]["digest"]
    source_baseline = (FOLDER / f"artifacts/orchestration/baseline_{digest}.json").as_posix()
    assigned = deepcopy(prior)
    assigned.update(
        assignment_id=aid, subtask_id=sid, slot="technician", baseline=digest,
        round=1, state="reserved", role_reads=None, input_receipt=None,
        native_id=None, native_receipt=None, observations=[],
        context=[ref(root, source_baseline), o._EDITION_PLAN],
        fit={**prior["fit"], "reads": baseline["reads"], "writes": [scope],
             "authority": "Synthetic mirror technical verification only."},
    )
    owner["assignments"][aid] = assigned
    actor = owner["writer"] + "/staged_inspection_technical"
    apply("assignment.receipt", {"assignment_id": aid, "receipt": {
        "tool": "collaboration.spawn_agent", "result": {"task_name": actor},
    }})
    apply("assignment.reads", {"assignment_id": aid, "role_reads": {
        "agents_sha256": assigned["role"]["agents_sha256"],
        "role_sha256": assigned["role"]["role_sha256"],
        "evidence": "Synthetic fixture receipt for the pinned historical role fields.",
    }})

    value = {
        "schema_version": 1,
        "kind": "staged_edition_inspection_outcome",
        "original_result": o._EDITION_INSPECTION_RESULT_BODY,
        "original_verification": VERIFICATIONS[ADMISSION],
        "replacements": rows,
    }
    source = put(root, f"{scope}/outcome.json", encode(value))
    apply("artifact.register", {"artifact_id": artifact, "assignment_id": aid, "source_path": source["path"]})
    apply("result.record", {
        "result_id": rid, "assignment_id": aid, "acceptance_id": None, "baseline": digest, "round": 1,
        "artifact_ids": [artifact], "changes": [source], "checks": checks,
        "limitations": ["Synthetic technical closure limited to the isolated mirror."],
    })
    apply("assignment.observe", {
        "assignment_id": aid, "changes": [source],
        "receipt": {"tool": "collaboration.list_agents", "result": {"agents": [
            {"agent_name": actor, "agent_status": "completed"},
        ]}},
    })
    apply("subtask.verify", {
        "subtask_id": sid, "baseline": digest, "round": 1, "result_id": rid, "acceptance_id": None,
        "artifacts": [artifact], "criteria": [{"criterion": criterion, "evidence": "Checked exact bytes in the isolated mirror."}],
        "inspection": checks,
    })
    final = task["orchestration"]
    previous = initial["orchestration"]
    for field, data in previous.items():
        if field in ("subtasks", "results", "artifacts", "assignments"):
            require(all(final[field][key] == value for key, value in data.items()), f"Changed original {field}")
        elif field == "events":
            require(final[field][:len(data)] == data, "Changed canonical event prefix")
        else:
            require(final[field] == data, f"Changed original {field}")
    raw = provider.task_json_text(provider.canonical_state(task), folder).encode()
    (folder / "task.json").write_bytes(raw)
    return read_task(provider, root), value


@contextmanager
def bytes_at(path, replacement):
    original = path.read_bytes()
    path.write_bytes(replacement)
    try:
        yield
    finally:
        path.write_bytes(original)


@contextmanager
def revised_outcome(provider, root, task, outcome):
    """Keep registry/result links coherent so malformed row coverage reaches its gate."""
    altered = deepcopy(task)
    o = provider.orch
    state = altered["orchestration"]
    aid = o._EDITION_INSPECTION_TECH_ASSIGNMENT
    artifact = state["artifacts"][o._EDITION_INSPECTION_OUTCOME]
    result = state["results"][o._EDITION_INSPECTION_TECH_RESULT]
    source = result["changes"][0]["path"]
    immutable = FOLDER / artifact["path"]
    observed = state["assignments"][aid]["observations"][-1]
    raw = encode(outcome)
    new_ref = {"path": source, "sha256": o.sha(raw)}
    artifact.update(sha256=new_ref["sha256"], size=len(raw))
    result["changes"] = observed["changes"] = [new_ref]
    for event in state["events"]:
        if event["kind"] == "result.record" and event["data"].get("result_id") == result["result_id"]:
            event["data"] = result
        elif event["kind"] == "assignment.observe" and event["data"]["assignment_id"] == aid:
            event["data"] = {"assignment_id": aid, **observed}
        else:
            continue
        event["sha256"] = o.hash_json({k: v for k, v in event.items() if k not in ("sha256", "revision")})
    o.validate(state)
    with bytes_at(root / source, raw), bytes_at(root / immutable, raw):
        yield altered


def check_candidate(provider, root, initial):
    o = provider.orch
    code = o._EDITION_INSPECTION_CODE
    events = []

    def rejects(label, expected, operation):
        try:
            operation()
        except o.OrchestrationError as error:
            require(error.code == expected, f"{label} refused with wrong reason {error.code}: {error}")
            events.append({"case": label, "code": error.code, "observed": str(error)})
        else:
            raise RuntimeError(label + " was accepted")

    rejects("cutover before technical closure", code, lambda: inspect(provider, root, initial))
    final, outcome = commit_technical_result(provider, root, initial)
    verified = verify_original(provider, root, final)
    technical = inspect(provider, root, final, o._EDITION_INSPECTION_TECHNICAL)
    owner = final["orchestration"]
    ordinary_id = "EDITION-RECORDS"
    ordinary = inspect(provider, root, final, ordinary_id)
    require(ordinary == initial["orchestration"]["subtasks"][ordinary_id]["verified"][-1], "Ordinary verification changed")

    original_result = owner["results"][o._EDITION_INSPECTION_RESULT]
    original_check = next(item for item in owner["subtasks"][ADMISSION]["verified"][-1]["inspection"] if item["path"] == ORCHESTRATION)
    rejects("selected operand in the wrong evidence field", "ORCH_EVIDENCE_CHANGED", lambda: o._current_result_references(
        [original_check], original_result, final, owner, root, root / FOLDER, field="checks", nonempty=True,
    ))

    for name, location, value, expected in (
        ("detached task ID", ("task_id",), "TASK-20261115-00000000", "ORCH_EVIDENCE_CHANGED"),
        ("detached writer", ("orchestration", "writer"), "/root/wrong_writer", "ORCH_EVIDENCE_CHANGED"),
        ("detached execution", ("orchestration", "execution_id"), "EXEC-DETACHED", "ORCH_VERIFICATION_STALE"),
        ("detached generation", ("orchestration", "generation"), 3, "ORCH_VERIFICATION_STALE"),
        ("detached original verification", ("orchestration", "subtasks", ADMISSION, "verified", -1, "acceptance_id"), "detached", code),
        ("detached result body", ("orchestration", "results", o._EDITION_INSPECTION_RESULT, "limitations"), ["Detached."], code),
        ("original role provenance withdrawn", ("orchestration", "assignments", o._EDITION_INSPECTION_ASSIGNMENT, "role_reads"), None, "ORCH_PRODUCER"),
        ("technical work unverified", ("orchestration", "subtasks", o._EDITION_INSPECTION_TECHNICAL, "verified"), [], code),
        ("technical work active", ("orchestration", "assignments", o._EDITION_INSPECTION_TECH_ASSIGNMENT, "state"), "active", code),
        ("technical work lacks exact read grant", ("orchestration", "assignments", o._EDITION_INSPECTION_TECH_ASSIGNMENT, "fit", "reads"), [], code),
        ("technical work depends on original", ("orchestration", "subtasks", o._EDITION_INSPECTION_TECHNICAL, "baseline", "dependencies"), [ADMISSION], code),
    ):
        changed = deepcopy(final)
        target = changed
        for part in location[:-1]:
            target = target[part]
        target[location[-1]] = value
        rejects(name, expected, lambda: inspect(provider, root, changed))

    detached = deepcopy(final)
    event = next(row for row in detached["orchestration"]["events"] if row["revision"] == 242)
    event["actor"] = "/root/detached_manager"
    event["sha256"] = o.hash_json({k: v for k, v in event.items() if k not in ("sha256", "revision")})
    rejects("same verification body attributed to a different actor", code, lambda: inspect(provider, root, detached))

    fixed = outcome["replacements"]
    receipt_row = deepcopy(fixed[0])
    receipt_row["original"]["path"] = "control_records/collaboration-installation.json"
    mixed = deepcopy(fixed[0])
    mixed["reviewed"] = fixed[1]["reviewed"]
    outside = deepcopy(fixed[0])
    outside["retained"]["path"] = ".agents/skills/agent-task/scripts/orchestration_state.py"
    for name, rows in (
        ("missing operand in technical outcome", fixed[:1]),
        ("extra operand in technical outcome", fixed + [receipt_row]),
        ("receipt substituted for one of the six operands", [receipt_row, fixed[1]]),
        ("duplicated operand in technical outcome", [fixed[0], fixed[0]]),
        ("mixed postimage in technical outcome", [mixed, fixed[1]]),
        ("retained reference outside archive", [outside, fixed[1]]),
    ):
        with revised_outcome(provider, root, final, {**outcome, "replacements": rows}) as staged:
            rejects(name, code, lambda: inspect(provider, root, staged))

    for field in ("retained", "reviewed", "installed"):
        operand = root / fixed[0][field]["path"]
        with bytes_at(operand, operand.read_bytes() + b"\n"):
            expected = code if field == "installed" else "ORCH_EVIDENCE_CHANGED"
            rejects(f"changed exact {field} bytes", expected, lambda: inspect(provider, root, final))

    unchanged_nominee = next(path for path in o._EDITION_INSPECTION_OPERANDS if path.endswith("collaboration_task.py"))
    with bytes_at(root / unchanged_nominee, (root / unchanged_nominee).read_bytes() + b"\n"):
        rejects("additional changed original operand lacks independent proof", code, lambda: inspect(provider, root, final))

    ordinary_check = ordinary["inspection"][0]["path"]
    with bytes_at(root / ordinary_check, (root / ordinary_check).read_bytes() + b"\n"):
        rejects("ordinary verification rejects operand drift", "ORCH_EVIDENCE_CHANGED", lambda: inspect(provider, root, final, ordinary_id))

    check = original_result["checks"][0]["path"]
    with bytes_at(root / check, (root / check).read_bytes() + b"\n"):
        rejects("original result check drift still refuses", "ORCH_EVIDENCE_CHANGED", lambda: inspect(provider, root, final))

    project_file = root / "project.json"
    project = json.loads(project_file.read_bytes())
    with bytes_at(project_file, encode({**project, "project_id": "detached-project"})):
        old = owner["subtasks"][ADMISSION]["verified"][-1]["inspection"]
        rejects("detached project", code, lambda: o._current_result_references(
            old, original_result, final, owner, root, root / FOLDER, field="inspection", nonempty=True,
        ))

    require(verify_original(provider, root, final) == verified, "Controls changed the final positive state")
    return {
        "scope": "Isolated deterministic Task-reader proof with synthetic technical reservation and receipts.",
        "selected_events": EVENTS,
        "unchanged_verification_bodies": verified,
        "original_result_body": o.hash_json(original_result),
        "original_dependent_binding": owner["subtasks"][DEPENDENT]["dependency_versions"][ADMISSION],
        "ordinary_verification_body": o.hash_json(ordinary),
        "synthetic_closure": {
            "revision": final["revision"],
            "task": ref(root, FOLDER / "task.json"),
            "verification_body": o.hash_json(technical),
            "event_kinds": [event["kind"] for event in owner["events"] if event["revision"] > initial["revision"]],
            "artifact": owner["artifacts"][o._EDITION_INSPECTION_OUTCOME],
            "replacements": outcome["replacements"],
        },
        "negative_controls": events,
    }


if __name__ == "__main__":
    main()
