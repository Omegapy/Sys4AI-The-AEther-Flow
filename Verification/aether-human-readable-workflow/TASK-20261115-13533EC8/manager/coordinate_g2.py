"""Run this execution's bounded operations through the installed Task owner."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys

AREA = Path(__file__).resolve().parent.parent.relative_to(Path.cwd())
HERE = AREA / "manager"
BRIEF = json.loads((HERE / "g2-delegation.json").read_bytes())
TASK = BRIEF["task_id"]
EXECUTION = BRIEF["execution_id"]
GENERATION = BRIEF["generation"]
MANAGER = BRIEF["assignment_id"]
ACTOR = "/root/human_readable_manager_g2"
TASK_PATH = Path(BRIEF["canonical_task_path"])
TASK_DIR = TASK_PATH.parent
HELPER = [".venv/bin/python", "-B", ".agents/skills/agent-task/scripts/task_state.py", "--project-root", "."]
COLLABORATE = [".venv/bin/python", "-B", ".agents/skills/collaborate/scripts/collaborate.py", "--project-root", str(Path.cwd())]
ROLE_CATALOG = [".venv/bin/python", "-B", ".agents/skills/manage-subagent-roles/scripts/role_catalog.py", "--repo-root", ".", "list", "--format", "json"]


def read(path):
    return json.loads(Path(path).read_bytes())


def write(path, value):
    path = Path(path)
    data = (json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True) + "\n").encode()
    if path.exists():
        assert path.read_bytes() == data, f"changed evidence at {path}"
    else:
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("xb") as file:
            file.write(data)
    return ref(path)


def ref(path):
    path = Path(path)
    return {"path": path.as_posix(), "sha256": hashlib.sha256(path.read_bytes()).hexdigest()}


def current():
    state = read(TASK_PATH)
    o = state["orchestration"]
    assert state["task_id"] == TASK and o["writer"] == ACTOR
    assert (o["execution_id"], o["generation"], o["manager_id"]) == (EXECUTION, GENERATION, MANAGER)
    assert o["assignments"][MANAGER]["native_id"] == ACTOR
    return state


def artifact(identifier):
    row = current()["orchestration"]["artifacts"][identifier]
    evidence = ref(TASK_DIR / row["path"])
    assert row["sha256"] == evidence["sha256"]
    return evidence


def current_capacity_health():
    artifacts = current()['orchestration']['artifacts']
    if 'g2-analytical-capacity-provider-outcome' in artifacts:
        assert current()['orchestration']['subtasks']['EDITION-CAPACITY-ANALYTICAL-READBACK']['verified']
        return HERE / 'g2-capacity-analytical-collaboration-health.json'
    if 'g2-capacity-successor-live-adoption' in artifacts:
        return HERE / 'g2-capacity-successor-collaboration-health.json'
    return HERE / 'g2-capacity-live-collaboration-health.json'


def selected_pilot_build():
    orchestration = current()['orchestration']
    subtask = orchestration['subtasks']['PILOT-NATIVE-BUILD']
    checked = subtask['verified'][-1]
    assert checked['baseline'] == subtask['digest'] and checked['round'] == subtask['round']
    owner_result = orchestration['results'][checked['result_id']]
    report, = [artifact(identifier) for identifier in owner_result['artifact_ids'] if identifier.endswith('-report')]
    inspection, = [item for item in checked['inspection']
                   if Path(item['path']).name.startswith('g2-pilot-native-build')
                   and Path(item['path']).name.endswith('verification.json')]
    assert ref(inspection['path']) == inspection
    build = read(inspection['path'])
    assert build['report']['sha256'] == report['sha256'] and build['assignment'] == owner_result['assignment_id']
    return report, inspection, build


def selected_pilot_source_crosswalk():
    _, _, build = selected_pilot_build()
    analytical_sources = {
        'pilot-analytical-builder': ('PILOT-ANALYTICAL-SOURCE-REPAIR','g2-pilot-analytical-source-verification.json'),
        'pilot-analytical-layout-builder': ('PILOT-ANALYTICAL-LAYOUT-SOURCE','g2-pilot-analytical-layout-source-verification.json'),
    }
    sid, name = analytical_sources.get(build['assignment'],('PILOT-EXPLANATORY-SOURCES',None))
    source = current()['orchestration']['subtasks'][sid]
    verified = source['verified'][-1]
    assert (verified['baseline'], verified['round']) == (source['digest'], source['round'])
    inspection_path = HERE/'g2-pilot-correction-verification.json'
    if name:
        inspection_path = HERE/name
        assert ref(inspection_path) in verified['inspection']
    elif source['round'] == 4:
        inspection_path = HERE/'g2-pilot-notation-source-completion-verification.json'
        assert ref(inspection_path) in verified['inspection']
    crosswalk = read(inspection_path)['release_crosswalk']
    assert ref(crosswalk['path']) == crosswalk
    assert read(crosswalk['path'])['document']['composition']==read(build['manifest']['path'])['logical_composition']
    return crosswalk


def command(args, packet=None, timeout=90):
    run = subprocess.run(args, input=json.dumps(packet) if packet is not None else None,
                         text=True, capture_output=True, timeout=timeout)
    try:
        result = json.loads(run.stdout)
    except json.JSONDecodeError as exc:
        raise RuntimeError(f"{args[2]} exit={run.returncode} {run.stderr[:2000]} {run.stdout[:1500]}") from exc
    if run.returncode or result.get("errors") or result.get("recovery_required"):
        raise RuntimeError(json.dumps({k: result.get(k) for k in ("status", "errors", "warnings", "recovery_required", "revision_after")}))
    return result


def response(summary, next_step, paths=(), checks=(), blockers=()):
    return {
        "work_completed":[summary], "verification_evidence": list(checks) or [summary],
        "user_response_summary": summary, "current_summary": summary,
        "next_step": next_step, "blockers": list(blockers), "open_questions": [],
        "relevant_files": [{"path": str(p), "note": "Inspected Task source or evidence"} for p in paths],
    }


def submit(operation, packet):
    before = current()
    receipt = command(HELPER + [operation, TASK, "--expected-revision", str(before["revision"])], packet)
    after = current()
    assert after["revision"] == receipt["revision_after"] == before["revision"] + 1
    print(f"{after['revision']} {operation} {after['orchestration']['events'][-1]['kind']} {after['orchestration']['stage']}", flush=True)
    return receipt


def event(kind, name, data, summary, next_step, paths=(), checks=(), blockers=()):
    return submit("orchestrate", {"event": {
        "event_id": name, "actor": ACTOR, "execution_id": EXECUTION, "generation": GENERATION,
        "kind": kind, "data": data,
    }, "response": response(summary, next_step, paths, checks, blockers)})


def register(identifier, producer, path, summary, next_step):
    event("artifact.register", f"register-{identifier}",
          {"artifact_id":identifier, "assignment_id":producer, "source_path":str(path)},
          summary, next_step, [path])
    return artifact(identifier)


def worker_area(assignment):
    return AREA / "work" / assignment


def candidate_area(assignment):
    return TASK_DIR / "artifacts/orchestration/work" / assignment


def policy(subtask, participants, phase, stop, *, independent=False, blinded_review=False, edition=1,
           separate_manager_namespace=False):
    identifier = f"{subtask}-board-g{GENERATION}" + (f"-v{edition}" if edition > 1 else "")
    path = HERE / f"{identifier}.json"
    namespace = HERE / "g2-boards" / subtask
    if separate_manager_namespace:
        namespace /= f"policy-v{edition}"
    write(path, {
        "version":1, "project":str(Path.cwd()), "task":TASK, "execution":EXECUTION,
        "generation":GENERATION, "manager":MANAGER,
        "participants":{
            MANAGER:{"namespace":str(namespace / "collaboration"),"subtask_id":None},
            **{a:{"namespace":str(Path(w)/"collaboration"),"subtask_id":subtask} for a,w in participants.items()},
        },
        "subtasks":{subtask:{
            "phase":phase, "audience":[MANAGER,*participants],
            "independent_first_pass":independent, "reviewer_first_pass":blinded_review,
            "exchange_stop":stop,
        }},
        "bounds":{"record_bytes":65536, "output_bytes":32768, "page_items":20},
        "topology":"common-store-cooperative",
    })
    if identifier not in current()["orchestration"]["artifacts"]:
        register(identifier, MANAGER, path, f"Registered the scoped collaboration policy for {subtask}.", "Bind policy and exact inputs in the subtask baseline.")
    return artifact(identifier)


def baseline_ref(subtask):
    row = current()["orchestration"]["subtasks"][subtask]
    evidence = ref(TASK_DIR / "artifacts/orchestration" / f"baseline_{row['digest']}.json")
    assert row["digest"] == evidence["sha256"]
    return evidence


def reserve(subtask, assignment, slot, role_name, fit, roster_path, additional_inputs=(), *, health_path=None):
    o = current()["orchestration"]
    roster = read(roster_path)
    active = sum(row["agent_status"] == "running" for row in roster["agents"])
    assert any(row["agent_name"] == ACTOR and row["agent_status"] == "running" for row in roster["agents"])
    available = 4 - active
    assert available > 0
    catalog = command(ROLE_CATALOG)
    catalog_ref = write(HERE / f"{assignment}-catalog-r{current()['revision']}.json", catalog)
    assert catalog["index_status"] == "current"
    selected = next(entry for entry in catalog["valid_roles"] if entry["name"] == role_name)
    assert ref(selected["agents_file"])["sha256"] == selected["agents_sha256"]
    assert ref(selected["role_file"])["sha256"] == selected["role_sha256"]
    role = {"name":role_name, "agents_path":selected["agents_file"], "role_path":selected["role_file"],
            "agents_sha256":selected["agents_sha256"], "role_sha256":selected["role_sha256"], "catalog":catalog_ref}
    context = [baseline_ref(subtask), *o["subtasks"][subtask]["baseline"]["inputs"], *additional_inputs]
    assert all(r == ref(r["path"]) for r in context)
    health = Path(health_path) if health_path is not None else HERE/"g2-collaboration-health.json"
    assert read(health)["ready"] is True
    runtime = {"tools":o["assignments"][MANAGER]["runtime"]["tools"], "depth":2,
               "available_slots":available, "evidence":[ref(roster_path),ref(health)]}
    event("assignment.reserve", f"{assignment}-reserve", {"assignment_id":assignment,"subtask_id":subtask,
          "slot":slot,"role":role,"fit":fit,"runtime":runtime,"settings":o["settings"],"context":context},
          f"Reserved one {role_name} for the {slot} function in {subtask}.",
          "Launch the reserved native agent with inherited model and reasoning effort, then bind its actual receipt and role reads.",
          [catalog_ref["path"],context[0]["path"],roster_path])
    print(json.dumps({"baseline":context[0],"role":role,"context":context},ensure_ascii=False),flush=True)


def bind_launch(assignment, task_name):
    event("assignment.receipt", f"{assignment}-launch",
          {"assignment_id":assignment,"receipt":{"tool":"collaboration.spawn_agent","result":{"task_name":task_name}}},
          f"Bound the observed native launch for {assignment}.","Confirm both role-file reads before starting work.")


def bind_reads(assignment, agents_sha, role_sha):
    event("assignment.reads", f"{assignment}-reads", {"assignment_id":assignment,"role_reads":{
        "agents_sha256":agents_sha,"role_sha256":role_sha,
        "evidence":"Exact pair read and digests acknowledged in the actual assigned agent's native return."}},
          f"Confirmed both assigned role reads for {assignment}.", "Run the bounded assignment under its current policy and exact inputs.")


def board(subtask, operation, args=(), payload=None, *, prior_policy=None):
    s = current()["orchestration"]["subtasks"][subtask]
    if prior_policy is None:
        prefix = f"{subtask}-board-g{GENERATION}"
        p, = [ref for ref in s["baseline"]["inputs"] if Path(ref["path"]).name.startswith(prefix)]
        namespace = subtask
    else:
        assert any(prior_policy in version['baseline']['inputs'] for version in s['versions'])
        assert ref(prior_policy['path']) == prior_policy
        p = prior_policy
        namespace = f'{subtask}-prior-policy'
    command_args = COLLABORATE + ["--task-path",str(TASK_PATH),"--assignment",MANAGER,"--actor",ACTOR,
             "--execution",EXECUTION,"--generation",str(GENERATION),"--policy-path",p["path"],
             "--policy-sha256",p["sha256"],operation,*args]
    if payload is not None:
        name = payload.get("operation_id") or f"r{current()['revision']}"
        evidence = write(HERE / f"g2-{namespace}-{operation}-{name}.json",payload)
        command_args.extend(["--payload-file",evidence["path"]])
    return command(command_args)


if __name__ == "__main__":
    operation, *args = sys.argv[1:]
    if operation == "launch":
        bind_launch(*args)
    elif operation == "reads":
        bind_reads(*args)
    elif operation == "board":
        subtask, operation, *extra = args
        print(json.dumps(board(subtask,operation,extra)))
    elif operation == "event":
        data = read(args[0])
        event(**data)
    else:
        raise ValueError(operation)
