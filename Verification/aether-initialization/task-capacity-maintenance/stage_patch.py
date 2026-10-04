from pathlib import Path
import json, hashlib, difflib
E=Path(__file__).resolve().parent
S=E/'staged'; helper=S/'.agents/skills/agent-task/scripts/task_state.py'
text=helper.read_text(); pin=(E/'policy-sha.txt').read_text().strip()
text=text.replace('MAX_JSON_BYTES = 1_000_000\n','MAX_JSON_BYTES = 1_000_000\nTASK_ENCODING_CUTOVER_BYTES = 1_000_000\n# Exact selected-project maintenance input; no caller-controlled capacity flag.\nCAPACITY_POLICY_SHA256 = "'+pin+'"\nCAPACITY_TASK_FOLDER = "Task-qualify-the-aether-flow-physics-research-workflow-2026-10-02--B64A749D"\n')
start=text.index('def task_json_text(');end=text.index('\n\ndef canonical_state',start)
text=text[:start]+'''def capacity_policy(folder: Path | None) -> dict[str, Any] | None:
    """Resolve only the reviewed selected Task policy, including in an owner mirror."""
    if folder is None or folder.name != CAPACITY_TASK_FOLDER or folder.parent.name != "Tasks":
        return None
    path = Path(__file__).resolve().parent.parent / "assets/task-capacity-exceptions.json"
    if not path.exists():
        return None
    check_regular_file(path, "Task capacity policy")
    with path.open("rb") as handle:
        raw = handle.read(16_385)
    if len(raw) > 16_384 or hashlib.sha256(raw).hexdigest() != CAPACITY_POLICY_SHA256:
        raise TaskError(EXIT_INTEGRITY, "TASK_CAPACITY_POLICY", "Task capacity policy is not the exact reviewed input.")
    policy = json.loads(raw)
    entry = policy["exceptions"][0]
    project, _ = read_json_file(folder.parent.parent / "project.json", "project identity")
    if (project.get("project_id") != entry["project_id"]
            or folder.is_symlink() or folder.parent.is_symlink()
            or entry["task_path"] != f"Tasks/{folder.name}/task.json"):
        raise TaskError(EXIT_INTEGRITY, "TASK_CAPACITY_IDENTITY", "Task capacity project or path binding differs.")
    return entry


def capacity_digest(value: Any) -> str:
    return hashlib.sha256(json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")).hexdigest()


def state_capacity(state: dict[str, Any], folder: Path | None) -> int:
    entry = capacity_policy(folder)
    if entry is None:
        return MAX_JSON_BYTES
    extension = state.get("orchestration", {})
    revision = state.get("revision")
    events = extension.get("events", [])
    if (state.get("task_id") != entry["task_id"]
            or type(revision) is not int or revision < entry["admitted_revision"]
            or any(extension.get(key) != entry[key] for key in ("writer", "execution_id", "generation", "manager_id"))
            or capacity_digest({key: state.get(key) for key in entry["identity_fields"]}) != entry["identity_sha256"]
            or not isinstance(events, list) or len(events) < entry["events_count"]
            or capacity_digest(events[:entry["events_count"]]) != entry["events_sha256"]
            or capacity_digest(extension.get("history")) != entry["history_sha256"]):
        raise TaskError(EXIT_INTEGRITY, "TASK_CAPACITY_ANCESTRY", "Task differs from the admitted identity, writer, generation or history.")
    if revision == entry["admitted_revision"]:
        raw = json.dumps(canonical_state(state), ensure_ascii=False, separators=(",", ":")) + "\\n"
        if hashlib.sha256(raw.encode("utf-8")).hexdigest() != entry["admitted_sha256"]:
            raise TaskError(EXIT_INTEGRITY, "TASK_CAPACITY_PREIMAGE", "The admitted Task revision differs from its exact preimage.")
    return entry["state_max_bytes"]


def task_json_text(state: dict[str, Any], folder: Path | None = None) -> str:
    """The fixed formatting cutover is independent of the selected state cap."""
    limit = state_capacity(state, folder)
    content = json_text(state)
    if len(content.encode("utf-8")) <= TASK_ENCODING_CUTOVER_BYTES:
        return content
    content = json.dumps(state, ensure_ascii=False, separators=(",", ":")) + "\\n"
    if len(content.encode("utf-8")) > limit:
        raise TaskError(EXIT_INVALID, "ORCH_STATE_LIMIT", "Canonical state exceeds its bounded size; preserve history and report a resource blocker.")
    return content
''' + text[end:]
start=text.index('def transaction_intent_text(');end=text.index('\n\ndef template_root',start)
text=text[:start]+'''def intent_capacity(value: dict[str, Any], folder: Path | None) -> int:
    entry = capacity_policy(folder)
    if entry is None or value.get("task_id") != entry["task_id"]:
        return MAX_JSON_BYTES
    planned = value.get("planned_state")
    if (value.get("schema_version") != 2 or not isinstance(planned, dict)
            or any(value.get(key) != entry[bound] for key, bound in (("actor", "writer"), ("execution_id", "execution_id"), ("generation", "generation")))
            or type(value.get("expected_revision")) is not int
            or value["expected_revision"] < entry["admitted_revision"]
            or planned.get("revision") != value["expected_revision"] + 1
            or (value["expected_revision"] == entry["admitted_revision"] and value.get("pre_state_sha256") != entry["admitted_sha256"])):
        raise TaskError(EXIT_INTEGRITY, "TASK_CAPACITY_INTENT", "Intent differs from the selected Task owner or admitted revision.")
    state_capacity(planned, folder)
    if hashlib.sha256(task_json_text(planned, folder).encode("utf-8")).hexdigest() != value.get("post_state_sha256"):
        raise TaskError(EXIT_INTEGRITY, "TASK_CAPACITY_INTENT", "Intent post-state digest differs from the selected encoding.")
    return entry["intent_max_bytes"]


def transaction_intent_text(value: dict[str, Any], folder: Path | None = None) -> str:
    """Bound durable intent bytes without adding indentation to embedded state."""
    limit = intent_capacity(value, folder)
    content = json.dumps(value, ensure_ascii=False, separators=(",", ":")) + "\\n"
    if len(content.encode("utf-8")) > limit:
        raise TaskError(EXIT_INVALID, "ORCH_INTENT_LIMIT", "Transaction evidence exceeds bounded intent size.")
    return content


def decode_json_file(data: bytes, path: Path, label: str) -> tuple[dict[str, Any], str]:
    try:
        text = data.decode("utf-8")
        value = json.loads(text, object_pairs_hook=no_duplicate_object)
    except (UnicodeDecodeError, json.JSONDecodeError, ValueError) as exc:
        raise TaskError(EXIT_INTEGRITY, "MALFORMED_JSON", f"{label} is malformed: {exc}", details={"path": str(path)}) from exc
    if not isinstance(value, dict):
        raise TaskError(EXIT_INTEGRITY, "JSON_OBJECT_REQUIRED", f"{label} must contain one JSON object.")
    return value, text


def read_json_file(path: Path, label: str) -> tuple[dict[str, Any], str]:
    check_regular_file(path, label)
    data = path.read_bytes()
    if len(data) > MAX_JSON_BYTES:
        raise TaskError(EXIT_INTEGRITY, "JSON_TOO_LARGE", f"{label} exceeds the size limit.", details={"path": str(path)})
    return decode_json_file(data, path, label)


def read_task_json(folder: Path) -> tuple[dict[str, Any], str]:
    path = folder / "task.json"
    entry = capacity_policy(folder)
    limit = entry["state_max_bytes"] if entry else MAX_JSON_BYTES
    check_regular_file(path, "task.json")
    with path.open("rb") as handle:
        raw = handle.read(limit + 1)
    if len(raw) > limit:
        raise TaskError(EXIT_INTEGRITY, "JSON_TOO_LARGE", "task.json exceeds the size limit.")
    state, text = decode_json_file(raw, path, "task.json")
    state_capacity(state, folder)
    return state, text


def read_transaction_intent(path: Path, tasks_root: Path) -> tuple[dict[str, Any], str]:
    # Only this existing transaction namespace can use the selected intent cap.
    if path.parent != tasks_root / ".tmp" or not OPERATION_ID_RE.fullmatch(path.stem) or path.suffix != ".json":
        raise TaskError(EXIT_INTEGRITY, "TRANSACTION_INTENT_SCHEMA", "Transaction intent path is invalid.")
    folder = tasks_root / CAPACITY_TASK_FOLDER
    entry = capacity_policy(folder) if folder.is_dir() else None
    limit = entry["intent_max_bytes"] if entry else MAX_JSON_BYTES
    check_regular_file(path, "transaction intent")
    with path.open("rb") as handle:
        raw = handle.read(limit + 1)
    if len(raw) > limit:
        raise TaskError(EXIT_INTEGRITY, "JSON_TOO_LARGE", "Transaction intent exceeds the size limit.")
    value, text = decode_json_file(raw, path, "transaction intent")
    if len(raw) > intent_capacity(value, folder if entry else None):
        raise TaskError(EXIT_INTEGRITY, "JSON_TOO_LARGE", "Transaction intent exceeds its selected size limit.")
    return value, text
''' + text[end:]
# Every canonical owner call supplies its already-resolved Task folder; defaults remain fixed for other callers.
text=text.replace('task_json_text(canonical_state(state))','task_json_text(canonical_state(state), folder)')
text=text.replace('state, raw_text = read_json_file(task_json, "task.json")','state, raw_text = read_task_json(folder)')
text=text.replace('read_json_file(entry, "transaction intent")','read_transaction_intent(entry, tasks_root)')
text=text.replace('read_json_file(intent_path, "transaction intent")','read_transaction_intent(intent_path, tasks_root)')
for state in ['updated','planned']:
 text=text.replace('task_json_text('+state+')','task_json_text('+state+', folder)')
text=text.replace('transaction_intent_text(intent)','transaction_intent_text(intent, folder)')
# New Task creation stays on the existing generic default; selected policy cannot create another admitted identity.
helper.write_text(text)
contract=S/'.agents/skills/agent-task/references/task-system-contract.md'
c=contract.read_text();marker='Schema version 1 contains these fields in this order:'
insert='''### Selected Æther-Flow capacity maintenance exception

The separately approved local policy `assets/task-capacity-exceptions.json`
permits only `TASK-20261002-B64A749D` to use up to 2,000,000 canonical-state
bytes and 2,000,000 transaction-intent bytes. The helper pins the exact policy
SHA256. The project identity, canonical path, original writer, execution,
generation, manager and revision-244 SHA256 are bound in that policy. Installation
is the reviewed maintenance operation and does not rewrite the admitted Task.

The 1,000,000-byte pretty/compact selection boundary remains fixed. The admitted
994,930-byte compact revision stays byte-identical. Later states must retain the
admitted Task identity and complete existing event prefix under the same writer,
execution and generation; normal shape, append, artifact, actor and recovery
checks still apply. The exception creates no schema field or CLI size override.
Missing policy keeps default caps; a changed policy or selected identity fails
closed. Other Tasks and generic JSON, request, lock, response, artifact and
bootstrap limits remain unchanged. Intent recovery uses the same bound policy
and selected encoding. A 2,000,000-byte overflow remains a resource blocker.

The app's reviewed Task-owner inputs include the exact policy asset and helper.
Its existing isolated mirror receives those bytes through the compatibility
manifest. No filesystem search or app time/output-limit change is required.
Preserve the original helper and admitted state as rollback evidence. Before a
larger append, the old helper may be restored only with its corresponding app
package; after a larger append, retain readable capacity support and never
restore an older Task over newer history.

'''
assert marker in c;c=c.replace(marker,insert+marker);contract.write_text(c)
compat=S/'.agents/skills/ontology/assets/project-app/owner-compatibility.json';m=json.loads(compat.read_text());m['owners']['task']['files']['.agents/skills/agent-task/scripts/task_state.py']=hashlib.sha256(helper.read_bytes()).hexdigest();m['owners']['task']['files']['.agents/skills/agent-task/assets/task-capacity-exceptions.json']=pin;compat.write_text(json.dumps(m,indent=2)+'\n')
print('Staged source, policy, contract and authored app binding; live files untouched.')
