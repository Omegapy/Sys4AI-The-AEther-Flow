"""Read the live Codex app session used by the goal owner."""

from dataclasses import dataclass, field, replace
from datetime import datetime
import json
import os
from pathlib import Path
import re
import shlex
import stat
import subprocess
import sys
from uuid import UUID

from goal_codex_selection import (
    continuation_steps, editor_message, inspect_selection, match_editor, post_task_edit,
    root_goal_turn, selected_attachment, selection_mandate,
)
from goal_recovery import _process_identity, _process_start
from goal_state import (
    ACTOR, ActorObservation, GoalError, RUNTIME, UserInvocation, canonical_bytes, digest,
    identifier, require, sha256, sha_value, strict_keys, text, timestamp, unique_object,
    validate_reference,
)


_ACTIONS = {"start", "resume", "pause", "cancel", "revoke", "amend"}
_TURN_END = {"task_complete", "task_finished", "turn_aborted"}
_EDITOR_ACTIVE = '<codex_internal_context source="user_goal">\nUser set goal status: "active".\n</codex_internal_context>'
_EVENT_BYTES = 64 * 1024 * 1024
_ROLE_FIELDS = ("agents_sha256", "role_sha256")
_CAPACITY_CHOICES = {
    "Authorize the Task-specific capacity update": "task_capacity_choice",
    "Allow independently approved research PDFs in this project up to 2,000,000 bytes": "research_pdf_capacity_choice",
}
_MEMORY_RELEASE_CHOICE = {
    "title": ("The research goal is active. The registered memory helper exceeded its five-minute grant in two "
              "stable runs, which holds the Git push. Installing the tested indexing change requires a separate "
              "project-wide integrity update outside the research mandate. Do you authorize qualification and "
              "installation of that one helper through the project’s existing guarded release process?"),
    "options": ["Qualify and install the scoped helper update", "Keep the current helper and queue the push"],
}
NATIVE_DISPATCH = f"{RUNTIME}/native-dispatch"
_STARTUP = "Codex goal startup v1"
_STARTUP_FIELDS = ("project_root", "task_name", "assignment_id", "role", "reads", "explicit_fork")
_STARTUP_INSTRUCTIONS = (
    "This is the read-only startup turn. Read SOUL.md first and read both assigned role files in the "
    "selected checkout. Independently hash both full files. Import startup_ack from goal_native_host. "
    "Pass the exact delivered payload, your actual native actor path and both observed read digests. "
    "Return only its JSON as your final answer. Wait for the parent to send the exact work packet."
)


def _uuid(value):
    try:
        return isinstance(value, str) and str(UUID(value)) == value
    except (TypeError, ValueError):
        return False


def _json(raw):
    return json.loads(raw, object_pairs_hook=unique_object)


def _codex_home():
    configured = os.environ.get("CODEX_HOME")
    home = Path(configured) if configured else Path.home() / ".codex"
    require(home.is_absolute(), "native_session", "Use the attached runtime's absolute Codex home.")
    return home


def _session_file(thread):
    require(_uuid(thread), "native_session", "The Codex tool context has no exact thread ID.")
    base = _codex_home() / "sessions"
    matches = list(base.rglob(f"rollout-*-{thread}.jsonl"))
    require(len(matches) == 1 and matches[0].resolve() == matches[0],
            "native_session", "A unique supported Codex-owned session record was not found.")
    return matches[0]


def _events(path):
    try:
        with os.fdopen(os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK), "rb") as stream:
            info = os.fstat(stream.fileno())
            require(stat.S_ISREG(info.st_mode) and info.st_uid == os.getuid() and info.st_nlink == 1,
                    "native_session", "The Codex session record has an unsupported file binding.")
            remaining = info.st_size
            while remaining:
                line = stream.readline(min(remaining, _EVENT_BYTES + 1))
                require(line and len(line) <= _EVENT_BYTES, "native_session",
                        "The Codex session record contains an unsupported event size.")
                remaining -= len(line)
                if not line.endswith(b"\n"):
                    break
                event = _json(line)
                require(isinstance(event, dict) and isinstance(event.get("payload"), dict),
                        "native_session", "The Codex session event format changed.")
                yield event
    except (OSError, ValueError, UnicodeError) as exc:
        raise GoalError("native_session", "The Codex-owned session record could not be reopened.") from exc


@dataclass
class _Turn:
    meta: dict | None = None
    start: dict | None = None
    context: dict | None = None
    ended: dict | None = None
    user: dict | None = None
    user_events: list = field(default_factory=list)
    thread_goal: dict | None = None
    goal_editor: dict | None = None
    editor_reactivation: dict | None = None
    calls: dict = field(default_factory=dict)
    questions: dict = field(default_factory=dict)
    activities: dict = field(default_factory=dict)


def _status_reactivation(turn, message, prior, goal, announced_at):
    """Join a status-only editor action to its composer turn and a fresh native readback."""
    if not message or message[2] != _EDITOR_ACTIVE or not isinstance(goal, dict) or goal.get("status") != "active":
        return None
    start = turn.start or {}
    attr = start.get("turn_attribution") or {}
    identity = ("threadId", "createdAt", "objective")
    if (turn.ended or len(turn.user_events) != 1 or attr.get("turn_trigger") != "composer"
            or not start.get("turn_id") or attr.get("turn_id") != attr.get("root_turn_id")
            or attr.get("turn_id") != start["turn_id"]
            or attr.get("parent_turn_id", False) is not None or attr.get("initiating_agent_path", False) is not None
            or prior.get("status") not in {"blocked", "paused", "active"}
            or any(prior.get(k) != goal.get(k) for k in identity)):
        return None
    # A host tool stop need not emit a desktop announcement. An active-to-active
    # announcement must carry a newer update in addition to the explicit user action.
    if prior["status"] == "active" and (type(prior.get("updatedAt")) is not int
            or type(goal.get("updatedAt")) is not int or goal["updatedAt"] <= prior["updatedAt"]):
        return None
    editor_at, editor_id, _ = message
    companion = turn.user_events[0]
    at = datetime.fromisoformat(editor_at)
    if not (datetime.fromisoformat(companion["timestamp"]) <= at <= datetime.fromisoformat(announced_at)
            and int(at.timestamp()) == goal.get("updatedAt")):
        return None
    item, checksum, _ = _user_request(companion)
    return {"turn_id": start["turn_id"], "previous_announced_status": prior["status"],
            "editor_event_id": editor_id, "editor_observed_at": editor_at, "announced_at": announced_at,
            "editor_message_sha256": digest([{"type": "input_text", "text": message[2]}]),
            "companion_event_id": text(item.get("client_id") or item.get("id"), "user event ID", 160),
            "companion_sha256": checksum, "companion_observed_at": companion["timestamp"]}


def _read_turn(path, thread, *, selected=None):
    current = _Turn()
    pending = {}
    pending_editor = None
    for event in _events(path):
        kind, payload = event["type"], event["payload"]
        if kind == "response_item" and payload.get("role") == "user":
            if message := editor_message(event):
                pending_editor = message
                if message[2] == _EDITOR_ACTIVE and (current.ended or len(current.user_events) != 1):
                    pending_editor = None
        if kind == "session_meta" and payload.get("id") == thread:
            current.meta = payload
        elif (kind == "event_msg" and payload.get("threadId") == thread and (selected is None or current.ended is None)
              and payload.get("type") in {"thread_goal_updated", "thread_goal_cleared"}):
            if payload.get("type") == "thread_goal_updated":
                goal = payload.get("goal")
                observed = match_editor(pending_editor, goal, event["timestamp"])
                prior = current.thread_goal or {}
                reactivated = _status_reactivation(current, pending_editor, prior, goal, event["timestamp"])
                if observed or reactivated or any(prior.get(k) != (goal or {}).get(k)
                                                  for k in ("threadId", "createdAt", "objective", "status")):
                    current.goal_editor = observed
                    current.editor_reactivation = reactivated
                current.thread_goal = goal
            else:
                current.thread_goal = current.goal_editor = current.editor_reactivation = None
            pending_editor = None
        elif kind == "event_msg" and payload.get("type") == "task_started":
            if pending_editor and pending_editor[2] == _EDITOR_ACTIVE:
                pending_editor = None
            if selected is None or payload.get("turn_id") == selected:
                current = _Turn(meta=current.meta, start=payload, thread_goal=current.thread_goal,
                                goal_editor=current.goal_editor)
                pending.clear()
        if current.start is None:
            continue
        turn_id = current.start.get("turn_id")
        if kind == "turn_context" and payload.get("turn_id") == turn_id:
            current.context = payload
        elif kind == "event_msg" and payload.get("turn_id") == turn_id:
            if payload.get("type") in _TURN_END:
                current.ended = event
            elif payload.get("type") == "item_completed" and payload.get("thread_id") == thread:
                item = payload.get("item", {})
                if item.get("type") == "UserMessage":
                    current.user = event
                    current.user_events.append(event)
                elif item.get("type") == "SubAgentActivity" and item.get("kind") == "started":
                    call_id = text(item.get("id"), "native call identity", 160)
                    require(call_id not in current.activities and current.ended is None,
                            "native_tools", "The native turn contains an ambiguous launch activity.")
                    current.activities[call_id] = event
        elif kind == "response_item":
            metadata = payload.get("internal_chat_message_metadata_passthrough")
            if not isinstance(metadata, dict) or metadata.get("turn_id") != turn_id or current.ended is not None:
                continue
            call_id = payload.get("call_id")
            is_question = (payload.get("name") == "request_user_input_async"
                           and payload.get("namespace") in (None, "functions"))
            if (payload.get("type") == "function_call" and isinstance(call_id, str)
                    and (payload.get("namespace") == "collaboration" or is_question)):
                require(call_id not in pending and call_id not in current.calls and call_id not in current.questions,
                        "native_tools", "The current turn contains an ambiguous native tool call.")
                pending[call_id] = payload
            elif payload.get("type") == "function_call_output" and call_id in pending:
                call = pending.pop(call_id)
                collection = current.calls if call.get("namespace") == "collaboration" else current.questions
                collection[call_id] = (call, event)
    return current


def _app_ancestor():
    runtime = os.environ.get("CODEX_APP_RUNTIME_CLI_PATH")
    require(runtime and Path(runtime).is_file() and os.environ.get("CODEX_TOOL_CALL_ID"),
            "native_session", "Use an attached Codex app tool invocation.")
    executable = Path(runtime).resolve()
    pid = os.getppid()
    try:
        while pid > 1:
            result = subprocess.run(["/bin/ps", "-p", str(pid), "-o", "ppid=,comm="],
                                    capture_output=True, text=True, timeout=3, check=True)
            parent, command = result.stdout.strip().split(maxsplit=1)
            if Path(command).resolve() == executable:
                return _process_identity(pid)
            next_pid = int(parent)
            require(next_pid != pid, "native_session", "The Codex process ancestry could not be verified.")
            pid = next_pid
    except (OSError, ValueError, subprocess.SubprocessError) as exc:
        raise GoalError("native_session", "The live Codex process ancestry could not be verified.") from exc
    raise GoalError("native_session", "This process has no live Codex app ancestor.")


def _role(store, name, mode):
    helper = store.root / ".agents/skills/manage-subagent-roles/scripts/role_catalog.py"
    try:
        result = subprocess.run(
            [sys.executable, "-B", str(helper), "--repo-root", str(store.root),
             "show", name, "--mode", mode, "--format", "json"],
            capture_output=True, text=True, timeout=20, check=True,
        )
        # The catalog omits its default child mode after successful selection.
        entry = {"mode": "child", **_json(result.stdout)}
        require(entry["name"] == name and entry["mode"] == mode and entry["valid"] is True,
                "native_role", "The current role owner did not select the required role and mode.")
        for kind, field in (("agents", "agents_file"), ("role", "role_file")):
            store.check_reference({"path": entry[field], "sha256": entry[f"{kind}_sha256"]})
        return {field: entry[field] for field in ("name", "mode", *_ROLE_FIELDS)}
    except (OSError, KeyError, TypeError, ValueError, subprocess.SubprocessError) as exc:
        raise GoalError("native_role", "The current role owner could not verify the exact role pair.") from exc


def _native_pair(pair):
    call, output = pair
    try:
        result = _json(output["payload"]["output"])
        require(isinstance(result, dict), "native_tools", "The native tool result has an unsupported shape.")
        return call, result, timestamp(output["timestamp"])
    except (KeyError, TypeError, ValueError) as exc:
        raise GoalError("native_tools", "The current native tool result could not be read.") from exc


def _roster_result(pair):
    call, result, observed = _native_pair(pair)
    rows = result.get("agents")
    require(isinstance(rows, list) and all(isinstance(row, dict) and
            isinstance(row.get("agent_name"), str) and ACTOR.fullmatch(row["agent_name"])
            and "agent_status" in row for row in rows), "native_tools",
            "The current Codex roster has an unsupported shape.")
    names = {row["agent_name"]: row["agent_status"] for row in rows}
    require(len(names) == len(rows) and names.get("/root") == "running", "native_tools",
            "The current Codex roster does not observe the running root host.")
    return names, {"call_id": call["call_id"], "sha256": digest(result), "observed_at": observed}


def _unfiltered_roster(call):
    return call.get("name") == "list_agents" and _json(call.get("arguments", "{}")) == {}


def _roster(turn):
    for pair in reversed(tuple(turn.calls.values())):
        if _unfiltered_roster(pair[0]):
            return _roster_result(pair)
    raise GoalError("native_tools", "Obtain an actual unfiltered list_agents result in the current turn.")


def _spawn_arguments(binding):
    strict_keys(binding, _STARTUP_FIELDS, "native startup binding")
    root = text(binding["project_root"], "native project root", 1024)
    name = identifier(binding["task_name"], "native task name")
    require(Path(root).is_absolute() and re.fullmatch(r"[a-z0-9_]+", name)
            and type(binding["explicit_fork"]) is bool, "native_tools",
            "Use the exact project root, native task name and fork selection.")
    identifier(binding["assignment_id"], "native assignment identity")
    identifier(binding["role"], "native child role")
    strict_keys(binding["reads"], _ROLE_FIELDS, "native child role reads")
    for key in _ROLE_FIELDS:
        sha_value(binding["reads"][key])
    message = f"{_STARTUP}\n{canonical_bytes(binding).decode('utf-8')}{_STARTUP_INSTRUCTIONS}"
    arguments = {"task_name": name, "message": message}
    if binding["explicit_fork"]:
        arguments["fork_turns"] = "all"
    return arguments


def spawn_arguments(project_root, task_name, *, role, assignment_id, reads, explicit_fork=False):
    """Build the single read-only launch frame for the actual native tool."""
    return _spawn_arguments({"project_root": str(project_root), "task_name": task_name, "role": role,
                             "assignment_id": assignment_id, "reads": reads, "explicit_fork": explicit_fork})


def _startup_binding(message):
    try:
        header, raw, _ = message.split("\n", 2)
        binding = _json(raw)
        require(header == _STARTUP and message == _spawn_arguments(binding)["message"],
                "native_tools", "Use the exact read-only native startup payload.")
        return binding
    except (AttributeError, TypeError, ValueError) as exc:
        raise GoalError("native_tools", "Use the exact read-only native startup payload.") from exc


def _ack(binding, arguments_sha256):
    return {"kind": "goal-native-startup-ack-v1", "actor": f"/root/{binding['task_name']}",
            "assignment_id": binding["assignment_id"], "role": binding["role"],
            **binding["reads"], "arguments_sha256": arguments_sha256}


def startup_ack(delivered_message, *, actor, reads):
    """Compute the digest from the recipient's exact delivered plaintext."""
    binding = _startup_binding(delivered_message)
    strict_keys(reads, _ROLE_FIELDS, "observed child role reads")
    require(f"/root/{binding['task_name']}" == actor and binding["reads"] == reads, "native_role",
            "The actual recipient or full paired reads differ from the delivered startup binding.")
    return _ack(binding, digest(_spawn_arguments(binding)))


def _at(event):
    return datetime.fromisoformat(timestamp(event["timestamp"]))


def _origin_roster(turn, actor, call_id, terminal_text, ended):
    after_spawn = False
    for pair in turn.calls.values():
        call = pair[0]
        if call["call_id"] == call_id:
            after_spawn = True
            continue
        if not after_spawn:
            continue
        if call.get("name") in {"send_message", "followup_task"}:
            arguments = _json(call["arguments"])
            if arguments.get("target") == actor:
                break
        if _unfiltered_roster(call) and _at(pair[1]) >= _at(ended):
            if pair[1]["payload"].get("output") == "aborted before dispatch":
                continue
            roster, receipt = _roster_result(pair)
            if roster.get(actor) == {"completed": terminal_text}:
                return receipt
    raise GoalError("native_tools", "The original native turn lacks a settled startup roster before follow-up.")


def _receiver_meta(meta, parent, actor):
    require(meta is not None, "native_tools", "The exact native receiver session is unavailable.")
    try:
        source = meta["source"]["subagent"]["thread_spawn"]
    except (KeyError, TypeError) as exc:
        raise GoalError("native_tools", "The native receiver source is unavailable.") from exc
    require(isinstance(source, dict), "native_tools", "The native receiver source is unavailable.")
    require(meta.get("thread_source") == "subagent" and meta.get("agent_path") == actor
            and meta.get("session_id") == parent["session_id"] and meta.get("parent_thread_id") == parent["id"]
            and meta.get("forked_from_id") == parent["id"]
            and type(meta.get("subagent_history_start_ordinal")) is int
            and meta["subagent_history_start_ordinal"] >= 0 and source.get("parent_thread_id") == parent["id"]
            and source.get("agent_path") == actor and source.get("depth") == 1,
            "native_tools", "The native receiver did not inherit the exact root thread and full history.")


def _first_receiver(thread, actor, parent, settings):
    meta = start = ended = None
    contexts, deliveries, finals = [], [], []
    for ordinal, event in enumerate(_events(_session_file(thread))):
        kind, payload = event["type"], event["payload"]
        event_type = payload.get("type")
        if kind == "session_meta" and payload.get("id") == thread:
            require(meta is None, "native_tools", "The native receiver session identity is ambiguous.")
            meta = payload
            _receiver_meta(meta, parent, actor)
        if meta is None or ordinal < meta["subagent_history_start_ordinal"]:
            continue
        if kind == "event_msg" and event_type == "task_started":
            if ended is not None:
                break
            require(start is None, "native_tools", "The first native receiver turn is still unsettled.")
            start = event
        if start is None:
            continue
        turn_id = start["payload"]["turn_id"]
        if kind == "turn_context" and payload.get("turn_id") == turn_id:
            contexts.append(payload)
        elif kind == "response_item" and event_type == "agent_message":
            metadata = payload.get("internal_chat_message_metadata_passthrough")
            content = payload.get("content")
            if (isinstance(metadata, dict) and metadata.get("turn_id") == turn_id
                    and isinstance(content, list) and content and isinstance(content[0], dict)
                    and content[0].get("type") == "input_text" and isinstance(content[0].get("text"), str)
                    and content[0]["text"].startswith("Message Type: NEW_TASK\n")):
                deliveries.append(event)
        elif kind == "event_msg" and payload.get("turn_id") == turn_id:
            if event_type in _TURN_END:
                require(ended is None, "native_tools", "The first native receiver terminal state is ambiguous.")
                ended = event
            elif event_type == "item_completed":
                item = payload.get("item", {})
                if item.get("type") == "AgentMessage" and item.get("phase") == "final_answer":
                    finals.append(event)
    require(meta and start and ended and contexts and len(deliveries) == len(finals) == 1,
            "native_tools", "Reopen the first delivered and completed native receiver turn.")
    origin_root, origin_turn = parent["root_turn_id"], parent["turn_id"]
    body = start["payload"]
    attribution = body.get("turn_attribution", {})
    expected = {"parent_turn_id": origin_turn, "root_turn_id": origin_root,
                "turn_id": body["turn_id"], "initiating_agent_path": "/root"}
    require(body.get("root_turn_id") == origin_root and _uuid(body["turn_id"]) and body["turn_id"] != origin_turn
            and all(attribution.get(key) == value for key, value in expected.items())
            and all(context.get("root_turn_id") == origin_root and
                    all(context.get(key) == value for key, value in settings.items()) for context in contexts),
            "native_settings", "The first receiver turn differs from the original launch or inherited settings.")
    delivery, final = deliveries[0], finals[0]
    finished = ended["payload"]
    content = final["payload"]["item"].get("content")
    terminal_text = finished.get("last_agent_message")
    require(finished.get("type") == "task_complete" and finished.get("root_turn_id") == origin_root
            and final["payload"].get("thread_id") == thread and isinstance(terminal_text, str)
            and content == [{"type": "Text", "text": terminal_text}]
            and _at(start) <= _at(delivery) <= _at(final) <= _at(ended),
            "native_tools", "The first native terminal message and completion do not agree.")
    return delivery, final, ended, terminal_text


def _encrypted_launch(turn, call, arguments, binding, arguments_sha256):
    actor = f"/root/{binding['task_name']}"
    event = turn.activities.get(call["call_id"])
    require(event is not None, "native_tools", "Reopen the actual native launch activity for the call.")
    activity = event["payload"]["item"]
    thread = activity.get("agent_thread_id")
    settings = {name: turn.context.get(name) for name in ("model", "effort")}
    require(activity.get("agent_path") == actor and _uuid(thread) and
            (activity.get("model"), activity.get("reasoning_effort")) == (settings["model"], settings["effort"]),
            "native_settings", "The observed launched actor, receiver or inherited settings differ.")
    parent = {key: turn.meta[key] for key in ("id", "session_id")}
    parent["turn_id"] = turn.start["turn_id"]
    parent["root_turn_id"] = turn.start.get("root_turn_id", parent["turn_id"])
    require(parent["root_turn_id"] == parent["turn_id"], "native_tools",
            "The launched child must belong to the selected user-facing root turn.")
    delivery, final, ended, terminal_text = _first_receiver(thread, actor, parent, settings)
    payload = delivery["payload"]
    metadata = payload.get("internal_chat_message_metadata_passthrough", {})
    content = [
        {"type": "input_text",
         "text": f"Message Type: NEW_TASK\nTask name: {actor}\nSender: /root\nPayload:\n"},
        {"type": "encrypted_content", "encrypted_content": arguments["message"]},
    ]
    provenance = {"provenance": {"type": "tool", "namespace": "collaboration"}}
    require(payload.get("author") == "/root" and payload.get("recipient") == actor
            and metadata.get("turn_id") == ended["payload"]["turn_id"]
            and metadata.get("content_item_metadata") == [provenance, provenance]
            and payload.get("content") == content and _at(event) <= _at(delivery),
            "native_tools", "The actual receiver envelope or opaque startup payload does not match.")
    try:
        ack = _json(terminal_text)
    except (TypeError, ValueError) as exc:
        raise GoalError("native_tools", "Require the native child's structured first acknowledgement.") from exc
    require(ack == _ack(binding, arguments_sha256), "native_tools",
            "The native child did not acknowledge the exact received argument digest and role binding.")
    roster = _origin_roster(turn, actor, call["call_id"], terminal_text, ended)
    return {"thread": thread, "turn": ended["payload"]["turn_id"], "settings": settings,
            "activity_sha256": digest(event), "delivery_sha256": digest(delivery),
            "final_sha256": digest(final), "terminal_sha256": digest(ended),
            "ack_sha256": sha256(terminal_text.encode("utf-8")),
            "completed_at": timestamp(ended["timestamp"]), "roster": roster}


def _user_request(event):
    require(event is not None, "invocation", "Await an explicit user request in the current Codex turn.")
    item = event["payload"]["item"]
    content = item.get("content")
    require(isinstance(content, list) and all(isinstance(part, dict) for part in content),
            "invocation", "The current user event has an unsupported content format.")
    body = "\n".join(part["text"] for part in content if part.get("type") in {"text", "input_text"}
                     and isinstance(part.get("text"), str))
    return item, digest(content), body.strip()


def _command(body, store, cwd, *, saved_start_id=None):
    first, newline, detail = body.strip().partition("\n")
    # The composer also serializes a Markdown hard line break as a backslash.
    if newline and first.endswith("\\") and not first.endswith("\\\\"):
        first = first[:-1].rstrip()
    # The app may serialize an explicit skill chip as a Markdown link.
    first = re.sub(r"^\[\$pursue-goal\]\([^)]*pursue-goal/SKILL\.md\)", "$pursue-goal", first, count=1)
    try:
        argv = shlex.split(first)
    except ValueError as exc:
        raise GoalError("invocation", "Use the exact goal command on the first line.") from exc
    require(len(argv) >= 3 and len(argv) % 2 == 1 and argv[0] == "$pursue-goal" and argv[1] in _ACTIONS,
            "invocation", "Use an explicit goal command and exact goal ID on the first line.")
    action, goal_id = argv[1:3]
    options = dict(zip(argv[3::2], argv[4::2]))
    require(len(options) == len(argv[3::2]) and set(options) <= {"--project-root", "--mandate"},
            "invocation", "Use each supported goal command option at most once.")
    if "--project-root" in options:
        require(options["--project-root"] == str(store.root),
                "project", "The user command selects another resolved project root.")
    else:
        require(str(store.root) == cwd, "project",
                "Select this checkout explicitly with --project-root in the user command.")
    mandate = None
    if "--mandate" in options:
        require(action in {"start", "amend"}, "invocation", "Choose a mandate only for start or amend.")
        path, separator, checksum = options["--mandate"].rpartition("@")
        require(bool(separator), "invocation", "Use the project-relative mandate path followed by @SHA256.")
        mandate = validate_reference({"path": path, "sha256": checksum})
    saved_start = action == "start" and goal_id == saved_start_id
    require(action not in {"start", "amend"} or mandate is not None or bool(detail.strip()) or saved_start, "invocation",
            "The exact goal command needs the user's mandate or scope change.")
    return action, identifier(goal_id, "goal identity"), mandate


def _explicit_request(event, store, cwd):
    item, message_sha, body = _user_request(event)
    action, goal_id, mandate = _command(body, store, cwd)
    return action, goal_id, item, message_sha, mandate


def _selected_option(turn, body):
    """Resolve a real root UserMessage reply to the exact option offered in this turn."""
    opening, closing = "<send_user_message_question_reply>", "</send_user_message_question_reply>"
    if not body.startswith(opening):
        return body, None
    require(body.endswith(closing), "invocation", "Incomplete goal selection reply.")
    try:
        replies = _json(body[len(opening):-len(closing)])
        require(isinstance(replies, list) and len(replies) == 1, "invocation", "Select one exact goal mandate.")
        reply = replies[0]
        strict_keys(reply, ("questionItemId", "question", "answer"), "goal selection reply")
        tool, call_id, index = _json(reply["questionItemId"])
        require(tool == "request_user_input_async" and isinstance(call_id, str) and type(index) is int and index >= 0
                and call_id in turn.questions, "invocation", "The selection has no matching question in this turn.")
        call, output = turn.questions[call_id]
        questions = _json(call["arguments"])["questions"]
        offered = questions[index]
        require(_json(output["payload"]["output"]).get("accepted") is True and _at(output) <= _at(turn.user)
                and offered["title"] == reply["question"] and isinstance(offered["options"], list)
                and isinstance(reply["answer"], str) and reply["answer"] in offered["options"],
                "invocation", "The user reply must select an exact offered mandate.")
        return reply["answer"], {"call_id": call_id, "index": index, "question_sha256": digest(offered)}
    except (KeyError, IndexError, TypeError, ValueError, AttributeError) as exc:
        raise GoalError("invocation", "The native goal selection reply could not be verified.") from exc


def _status_question(body):
    return body.casefold().removesuffix("?") in {
        "status", "what is happening", "what's happening", "what is the status", "what's the status",
    }


def _science_input(turn, control_id, handled_steering=None):
    """Reopen the original human invocation and any separate, same-turn delivery decision."""
    events = turn.user_events
    anchor = [i for i, event in enumerate(events)
              if (event["payload"]["item"].get("client_id") or event["payload"]["item"].get("id")) == control_id]
    require(len(anchor) == 1, "invocation", "Reopen the exact human research invocation.")
    selected = replace(turn, user=events[anchor[0]])
    choices = []
    for event in events[anchor[0] + 1:]:
        item, message_sha, body = _user_request(event)
        if _status_question(body):
            choices.append({"event_id": item.get("client_id") or item.get("id"),
                            "message_sha256": message_sha, "status_inquiry": True})
            continue
        completed = handled_steering(turn, event, control_id) if handled_steering else None
        if completed is not None:
            kind = completed.get("kind", "completed_push")
            choices.append({"event_id": item.get("client_id") or item.get("id"), "message_sha256": message_sha,
                            kind: completed})
            continue
        answer, offered = _selected_option(replace(turn, user=event), body)
        require(offered and offered["question_sha256"] == digest(_MEMORY_RELEASE_CHOICE),
                "invocation", "Handle the intervening human instruction before dispatch.")
        choices.append({"event_id": item.get("client_id") or item.get("id"), "message_sha256": message_sha,
                        "choice": answer, "question": offered})
    return selected, choices


class CodexHost:
    """Transport for the root host. Native calls stay with the live Codex tool."""

    def __init__(self, store, role_reads, *, codex_goal=None):
        self.store = store
        # The readback from get_goal is a selector, never a user invocation.
        self.codex_goal = codex_goal
        self.thread = os.environ.get("CODEX_THREAD_ID")
        self.session = os.environ.get("CODEX_SESSION_ID")
        require(_uuid(self.session), "native_session", "The Codex app context has no exact session ID.")
        self.rollout = _session_file(self.thread)
        self.process = _app_ancestor()
        self.turn_id = None
        turn = self.current_turn()
        self.turn_id = turn.context["turn_id"]
        strict_keys(role_reads, _ROLE_FIELDS, "goal host role reads")
        self.role = _role(store, "goal-manager", "host")
        require(all(self.role[key] == role_reads[key] for key in _ROLE_FIELDS),
                "native_role", "Reopen both exact selected host role files before activation.")
        self.identity = digest({"thread": self.thread, "session": self.session, "turn": self.turn_id,
                                "process": self.process, "root": str(store.root)})

    def current_turn(self):
        require(_app_ancestor() == self.process, "native_session", "The Codex app process binding changed.")
        turn = _read_turn(self.rollout, self.thread)
        meta, context = turn.meta, turn.context
        require(meta and meta.get("session_id") == self.session and meta.get("thread_source") == "user"
                and not meta.get("parent_thread_id") and not meta.get("agent_path"),
                "native_session", "Only the actual Codex user-facing root can enter the goal host mode.")
        require(turn.start and context and turn.ended is None and (
                self.turn_id is None or context.get("turn_id") == self.turn_id)
                and isinstance(context.get("model"), str) and isinstance(context.get("effort"), str),
                "native_session", "The exact observed Codex turn or its effective settings are unavailable.")
        roots = meta.get("runtime_workspace_roots")
        require(isinstance(roots, list) and any(isinstance(root, str) and Path(root).is_absolute()
                and self.store.root.is_relative_to(Path(root)) for root in roots),
                "project", "This checkout is outside the current Codex workspace roots.")
        return turn

    def saved_goal(self):
        """Inspect the current native selection without reserving or starting work."""
        return self._saved_goal(self.current_turn())

    def start_option(self, mandate):
        """Prepare a version choice. Only the user's subsequent selection can activate it."""
        selection = self.saved_goal()
        ref = self.store.check_reference(mandate)
        require(all(pin is None or ref == pin for pin in (selection["document_mandate"], selection["native_mandate"])),
                "codex_goal", "The proposed scope differs from the selected goal.")
        return f"Start {selection['goal_id']} using {ref['path']}@{ref['sha256']}"

    def _saved_goal(self, turn):
        return inspect_selection(turn.thread_goal, self.codex_goal, self.thread, _codex_home(),
                                 _command, self.store, turn.context["cwd"])

    def _edited_selection(self, admitted, turn):
        selected = self._saved_goal(turn)
        previous, receipt = post_task_edit(_events(self.rollout), admitted, self.codex_goal, selected,
                                           _codex_home(), self.store.root)
        return selected, previous, receipt

    def _resumed_selection(self, turn, goal_id, command):
        """Carry a matching native selection into a new, explicitly resumed generation."""
        snapshot = self.store.show(goal_id)
        prior = self.store.check_reference(snapshot.state["execution"]["evidence"])
        old = self.store._json(prior["path"])[0].get("codex_goal")
        live = self.codex_goal
        if not old or not isinstance(live, dict):
            return None
        if (live.get("threadId"), live.get("createdAt"), live.get("status")) != (
                old["thread_id"], old["created_at"], "active"):
            return None
        if digest(live.get("objective")) == old["objective_sha256"]:
            selected = self._saved_goal(turn)
            require(all(old.get(k) == v for k, v in selected.items()), "codex_goal",
                    "The saved native brief differs from the previously selected version.")
            if old.get("post_task_delivery"):
                selected["post_task_delivery"] = old["post_task_delivery"]
        else:
            selected, _, receipt = self._edited_selection(old, turn)
            selected["post_task_delivery"] = receipt
        require(selected["goal_id"] == goal_id, "codex_goal", "Resume the originally admitted research goal.")
        pin = selection_mandate(old)
        if pin is not None:
            scope, _ = self.store._json(self.store.check_reference(pin)["path"], canonical=False)
            if scope != snapshot.mandate["scope"]:
                return None
        elif snapshot.state["mandate"] != snapshot.state["original_mandate"]:
            return None
        if old.get("user_mandate"):
            selected["user_mandate"] = old["user_mandate"]
        if old.get("attachment_editor"):
            selected["attachment_editor"] = old["attachment_editor"]
        item = command[2]
        selected.update(activation_action="resume", project_mandate=snapshot.state["mandate"],
                        user_event_id=text(item.get("client_id") or item.get("id"), "user event ID", 160),
                        user_message_sha256=command[3])
        return selected

    def _resume_checkpoint(self, goal_id, target, selection):
        """Bind a user-linked pause checkpoint to the matching native resume."""
        path = Path(target)
        if path.is_absolute():
            require(path.is_relative_to(self.store.root), "project",
                    "Select a checkpoint in the current project.")
            path = path.relative_to(self.store.root)
        try:
            checkpoint, checksum = self.store._json(path.as_posix(), canonical=False)
        except OSError as exc:
            raise GoalError("resume_checkpoint", "The selected project checkpoint could not be opened.") from exc
        reference = {"path": path.as_posix(), "sha256": checksum}
        saved = checkpoint.get("project_goal")
        native = checkpoint.get("native_goal")
        require(checkpoint.get("goal") == goal_id and isinstance(saved, dict) and saved.get("status") == "paused"
                and isinstance(native, dict) and native.get("thread") == self.thread and native.get("status") == "paused",
                "resume_checkpoint", "The checkpoint must identify this paused project goal and Codex chat.")
        snapshot = self.store.show(goal_id)
        if snapshot.state["status"] == "paused":
            require((saved.get("revision"), saved.get("sha256")) == (snapshot.revision, snapshot.sha256),
                    "resume_checkpoint", "Select the checkpoint for the current paused revision.")
        else:
            prior = self.store.check_reference(snapshot.state["execution"]["evidence"])
            admitted = self.store._json(prior["path"])[0].get("codex_goal") or {}
            control = snapshot.state["control"]
            require(snapshot.state["status"] == "active" and control["action"] == "resume"
                    and control["event_id"] == selection["user_event_id"]
                    and control["message_sha256"] == selection["user_message_sha256"]
                    and admitted.get("resume_checkpoint") == reference,
                    "resume_checkpoint", "The active resume must retain the same user event and checkpoint bytes.")
        return reference

    def _push_message(self, turn, event):
        if event is None:
            return None
        item, checksum, body = _user_request(event)
        skill = self.store.root / ".agents/skills/project-commit-push/SKILL.md"
        link = f"[$project-commit-push]({skill})"
        if link not in body:
            if not re.fullmatch(r"(?i:(?:(?:can|could) you |please )?push to (?:the )?remote)[.!?]?", body):
                return None
            earlier = turn.user_events[:turn.user_events.index(event)]
            if not any(link in _user_request(prior)[2] for prior in earlier):
                return None
        return {"thread": self.thread, "turn": turn.context["turn_id"], "project": self.store.project_id,
                "event_id": text(item.get("client_id") or item.get("id"), "user event ID", 160),
                "message_sha256": checksum}

    def _handled_steering(self, turn, event, control_id=None):
        message = self._push_message(turn, event)
        if message is None:
            return self._capacity_choice(turn, event, control_id)
        path = f"{RUNTIME}/handled-delivery/{digest(message)}.json"
        if self.store._missing(path):
            return None
        record, checksum = self.store._json(path)
        strict_keys(record, ("message", "resume_event_id", "goal_id", "source", "delivery"), "handled delivery")
        require(record["message"] == message and record["goal_id"] == self._saved_goal(turn)["goal_id"]
                and (control_id is None or record["resume_event_id"] == control_id),
                "invocation", "Reopen the same handled delivery instruction and original resume.")
        receipt, _ = self.store._json(self.store.check_reference(record["delivery"])["path"])
        require(receipt.get("status") == "delivered" and receipt.get("exit_code") == 0
                and receipt.get("head") == receipt.get("observed_commit") and record["source"] in receipt.get("outgoing", []),
                "delivery_pending", "Reopen the verified source in the completed delivery.")
        return {"handled": {"path": path, "sha256": checksum}, "resume_event_id": record["resume_event_id"]}

    def _capacity_choice(self, turn, event, control_id):
        if event is None:
            return None
        item, checksum, body = _user_request(event)
        if not body.startswith("<send_user_message_question_reply>"):
            return None
        answer, question = _selected_option(replace(turn, user=event), body)
        if answer not in _CAPACITY_CHOICES or question is None:
            return None
        key = {"thread": self.thread, "turn": turn.context["turn_id"], "event": item.get("client_id") or item.get("id"),
               "message_sha256": checksum, "question": question}
        path = f"{RUNTIME}/handled-maintenance/{digest(key)}.json"
        if self.store._missing(path):
            return None
        value, checksum = self.store._json(path)
        require(value["key"] == key and value["goal_id"] == self._saved_goal(turn)["goal_id"]
                and (control_id is None or value["resume_event_id"] == control_id),
                "invocation", "Reopen the separate maintenance decision for this goal and resume.")
        record, _ = self.store._json(self.store.check_reference(value["authority"])["path"], canonical=False)
        kind = self._capacity_kind(answer, record)
        return {"kind": kind, "handled": {"path": path, "sha256": checksum},
                "resume_event_id": value["resume_event_id"]}

    def _capacity_kind(self, answer, record):
        kind = _CAPACITY_CHOICES.get(answer)
        require(kind is not None and record.get("answer") == answer,
                "invocation", "Reopen the recorded Task maintenance choice.")
        if kind == "research_pdf_capacity_choice":
            policy = record.get("approved_research_pdf_policy")
            require(policy == {"project_id": self.store.project_id,
                               "document_type": "independently-approved-research-pdf",
                               "maximum_bytes": 2_000_000} and type(policy["maximum_bytes"]) is int,
                    "invocation", "Bind the research PDF allowance to this project and exact byte limit.")
        return kind

    def record_capacity_choice(self, goal_id, *, resume_event_id, authority):
        """Attribute a scoped Task maintenance choice separately from research consent."""
        turn = self.current_turn()
        item, checksum, body = _user_request(turn.user)
        answer, question = _selected_option(turn, body)
        record, _ = self.store._json(self.store.check_reference(authority)["path"], canonical=False)
        identity = item.get("client_id") or item.get("id")
        require(question and answer in _CAPACITY_CHOICES and answer == record.get("answer")
                and record.get("native_question_binding") == question and digest(record.get("offered_question")) == question["question_sha256"]
                and (record.get("actual_user_event"), record.get("user_message_sha256"), record.get("native_thread"),
                     record.get("turn"), record.get("goal_id")) == (identity, checksum, self.thread, turn.context["turn_id"], goal_id),
                "invocation", "Reopen the actual user selection recorded by the scoped Task maintenance owner.")
        self._capacity_kind(answer, record)
        task, _ = self.store._json(self.store.check_reference(record["frozen_task"])["path"], canonical=False)
        snapshot = self.store.show(goal_id)
        execution = task.get("orchestration", {})
        require(record.get("project") == self.store.project_id and task["task_id"] == record["task_id"]
                and (execution.get("writer"), execution.get("execution_id"), execution.get("generation")) ==
                    (record["manager"], record["current_execution"], record["task_generation"])
                and record["canonical_task"]["sha256"] == record["frozen_task"]["sha256"]
                and any(link["owner"] == "task" and link["target_id"] == task["task_id"]
                        and link["receipt"]["path"] == record["canonical_task"]["path"] for link in snapshot.state["checkpoint"]["owner_links"]),
                "invocation", "Bind the maintenance decision to the existing study Task.")
        earlier = [e for e in turn.user_events[:-1] if
                   (e["payload"]["item"].get("client_id") or e["payload"]["item"].get("id")) == resume_event_id]
        require(len(earlier) == 1, "invocation", "Reopen the earlier human resume in this turn.")
        command, selected = self._request(replace(turn, user=earlier[0]), "resume", goal_id)
        require(command[:2] == ("resume", goal_id) and selected, "invocation", "Select the original human resume.")
        key = {"thread": self.thread, "turn": turn.context["turn_id"], "event": identity,
               "message_sha256": checksum, "question": question}
        return self.store._object(f"{RUNTIME}/handled-maintenance/{digest(key)}.json",
                                  {"key": key, "resume_event_id": resume_event_id, "goal_id": goal_id, "authority": authority})

    def record_handled_push(self, goal_id, *, resume_event_id, source, push_event_id=None):
        """Acknowledge a separately fulfilled user Git instruction after its real resume."""
        from goal_delivery import _open

        turn = self.current_turn()
        if push_event_id is not None:
            positions = [i for i, event in enumerate(turn.user_events) if
                         (event["payload"]["item"].get("client_id") or event["payload"]["item"].get("id")) == push_event_id]
            require(len(positions) == 1, "invocation", "Select the exact handled user push instruction.")
            events = turn.user_events[:positions[0] + 1]
            turn = replace(turn, user=events[-1], user_events=events)
        message = self._push_message(turn, turn.user)
        require(message is not None and message["event_id"] != resume_event_id,
                "invocation", "Select the distinct user instruction that requested this project push.")
        earlier = [event for event in turn.user_events[:-1] if
                   (event["payload"]["item"].get("client_id") or event["payload"]["item"].get("id")) == resume_event_id]
        require(len(earlier) == 1, "invocation", "Reopen the earlier human resume in this turn.")
        preceding = replace(turn, user=earlier[0], user_events=turn.user_events[:-1])
        _science_input(preceding, resume_event_id, self._handled_steering)
        command, selected = self._request(preceding, "resume", goal_id)
        require(command[:2] == ("resume", goal_id) and selected and selected.get("post_task_delivery"),
                "invocation", "The native resume must retain the originally selected goal and Git direction.")
        flow, coordinator = _open(self.store.root)
        with coordinator.locked():
            run = coordinator.run_binding()
            observed = run.get("last_push") or {}
            head = observed.get("observed_commit")
            require(run["mode"] == "push" and observed.get("status") == "delivered"
                    and observed.get("exit_code") == 0 and head == observed.get("head")
                    and observed.get("destination") == run["destination"] and source in observed.get("outgoing", [])
                    and flow.source_complete(coordinator, source, head),
                    "delivery_pending", "Reopen the completed coordinator push for the selected source.")
            current, _, _, _ = flow.delivery_context(coordinator, selected_destination=run["destination"])
            require(current["before"] == head, "delivery_pending", "Reopen the observed destination commit.")
        delivery = self.store._object(f"{RUNTIME}/handled-delivery/receipts/{digest(observed)}.json", observed)
        record = {"message": message, "resume_event_id": resume_event_id, "goal_id": goal_id,
                  "source": source, "delivery": delivery}
        return self.store._object(f"{RUNTIME}/handled-delivery/{digest(message)}.json", record)

    def _editor_resume(self, turn, goal_id, item, checksum, body):
        observed = getattr(turn, "editor_reactivation", None)
        if (not observed or observed["companion_event_id"] != (item.get("client_id") or item.get("id"))
                or observed["companion_sha256"] != checksum or body.startswith(("$pursue-goal", "[$pursue-goal", "/goal"))
                or re.search(r"\b(?:pause|stop|cancel|revoke|suspend|halt)\b"
                             r"|\b(?:do not|don['’]t|never)\s+(?:resume|restart|continue|reactivate)\b", body, re.I)):
            return None
        snapshot = self.store.show(goal_id)
        prior = self.store.check_reference(snapshot.state["execution"]["evidence"])
        admitted = self.store._json(prior["path"])[0].get("codex_goal") or {}
        require(admitted.get("objective_sha256") == digest(self.codex_goal["objective"]),
                "codex_goal", "Reopen the originally admitted brief for the native status change.")
        earlier = admitted.get("editor_reactivation")
        if earlier and earlier["transition"] == observed:
            require(snapshot.state["status"] == "active" and snapshot.state["control"]["action"] == "resume"
                    and snapshot.state["control"]["event_id"] == observed["companion_event_id"],
                    "invocation", "The previous editor action cannot resume a later stop.")
            return earlier
        require(snapshot.state["status"] in {"paused", "blocked"}
                and observed["previous_announced_status"] in {snapshot.state["status"], "active"}
                and datetime.fromisoformat(snapshot.state["updated_at"]) <= datetime.fromisoformat(observed["editor_observed_at"]),
                "invocation", "The native reactivation must follow the current project stop.")
        return {"transition": observed, "stopped_project": {"revision": snapshot.revision, "sha256": snapshot.sha256,
                                                           "status": snapshot.state["status"]}}

    def _request(self, turn, action, goal_id):
        if action == "resume" and self.codex_goal is not None:
            if turn.user is not None and _status_question(_user_request(turn.user)[2]):
                previous = next((event for event in reversed(turn.user_events[:-1])
                                 if not _status_question(_user_request(event)[2])), None)
                require(previous is not None, "invocation", "A status question alone cannot resume a goal.")
                turn = replace(turn, user=previous)
            handled = self._handled_steering(turn, turn.user)
            if handled is not None:
                turn, _ = _science_input(turn, handled["resume_event_id"], self._handled_steering)
            item, message_sha, body = _user_request(turn.user)
            linked = re.fullmatch(r"(?i:resume from) \[[^\]\r\n]+\]\((?:<([^<>\r\n]+)>|([^()<>\r\n]+))\)[.!]?", body)
            explicit_resume = linked or body.casefold() in {"resume", "resume."}
            reactivation = None if explicit_resume else self._editor_resume(turn, goal_id, item, message_sha, body)
            if explicit_resume or reactivation:
                require(turn.context["cwd"] == str(self.store.root), "project",
                        "Resume the saved Codex goal in its selected checkout.")
                command = ("resume", goal_id, item, message_sha, None)
                selection = self._resumed_selection(turn, goal_id, command)
                require(selection is not None, "codex_goal",
                        "A short resume needs the same previously authorized Codex goal and mandate.")
                if linked:
                    selection["resume_checkpoint"] = self._resume_checkpoint(goal_id, linked[1] or linked[2], selection)
                if reactivation:
                    selection["editor_reactivation"] = reactivation
                return command, selection
        if self.codex_goal is None or action != "start":
            command = _explicit_request(turn.user, self.store, turn.context["cwd"])
            if self.codex_goal is not None and action == "resume" and command[:2] == ("resume", goal_id):
                return command, self._resumed_selection(turn, goal_id, command)
            return command, None
        selection = self._saved_goal(turn)
        require(selection["goal_id"] == goal_id, "codex_goal", "The active Codex goal selects another project goal.")
        item, message_sha, body = _user_request(turn.user)
        selection["user_event_id"] = text(item.get("client_id") or item.get("id"), "user event ID", 160)
        selection["user_message_sha256"] = message_sha
        mandate = selection["native_mandate"]
        has_native_scope = selection["source"] == "inline" or mandate is not None
        native_set = body == "/goal " + self.codex_goal["objective"]
        named = re.fullmatch(r"(?:[Pp]lease )?[Ss]tart ([A-Za-z0-9][A-Za-z0-9_-]{0,95})[.!]?", body)
        answer, question = _selected_option(turn, body)
        offered = re.fullmatch(r"Start ([A-Za-z0-9][A-Za-z0-9_-]{0,95}) using ([^\r\n]+)@([0-9a-f]{64})", answer)
        if body.startswith(("$pursue-goal", "[$pursue-goal]")):
            selected, selected_id, explicit_ref = _command(
                body, self.store, turn.context["cwd"], saved_start_id=goal_id)
            command = (selected, selected_id, item, message_sha, explicit_ref)
        elif offered:
            ref = validate_reference({"path": offered[2], "sha256": offered[3]})
            command = ("start", offered[1], item, message_sha, ref)
        else:
            command = None
        unpinned_start = command is not None and command[:2] == ("start", goal_id) and command[4] is None
        short_start = unpinned_start and not body.partition("\n")[2].strip()
        needs_brief = (native_set or (named and named[1] == goal_id) or short_start
                       or (unpinned_start and selection["document_mandate"] is not None))
        if not has_native_scope and needs_brief:
            editor = getattr(turn, "goal_editor", None)
            if selected_attachment(self.codex_goal, selection, editor, _codex_home()):
                selection["attachment_editor"] = editor
                mandate = selection_mandate(selection)
                has_native_scope = True
        if command is not None:
            require(not short_start or has_native_scope, "codex_mandate_unbound",
                    "Reopen the selected attachment version or the user's exact mandate.")
            effective_ref = command[4] or mandate
            require(command[:2] == ("start", goal_id) and
                    all(ref is None or effective_ref == ref for ref in (mandate, selection["document_mandate"])),
                    "codex_goal", "The user start and Codex goal must select the same mandate.")
            if command[4] is not None:
                selection["user_mandate"] = command[4]
            if question is not None:
                selection["question"] = question
            return (*command[:4], effective_ref), selection
        require(has_native_scope, "codex_mandate_unbound",
                "The saved Codex goal is recognized. Its native revision has no exact mandate pin "
                "and the selected attachment version could not be verified.")
        require(native_set or (named and named[1] == goal_id), "invocation",
                "This turn has no explicit user start for the saved Codex goal.")
        return ("start", goal_id, item, message_sha, mandate), selection

    def invocation(self, action, goal_id, request):
        turn = self.current_turn()
        (selected, goal, item, message_sha, mandate), selection = self._request(turn, action, goal_id)
        require((selected, goal) == (action, goal_id), "invocation",
                "The current explicit user event selects another goal or action.")
        if mandate is not None:
            value, checksum = self.store._json(mandate["path"], canonical=False)
            scope = request["scope"] if action == "amend" else request
            require(checksum == mandate["sha256"] and value == scope, "invocation",
                    "The requested scope differs from the user's exact mandate bytes.")
        self._start_selection = selection
        self._continuing = None
        self._edited = None
        event_id = item.get("client_id") or item.get("id")
        observed = turn.user
        if observed["payload"]["item"] != item:
            observed = next(event for event in turn.user_events if event["payload"]["item"] == item)
        return UserInvocation(action=action, goal_id=goal_id, event_id=text(event_id, "user event ID", 160),
                              message_sha256=message_sha, request_sha256=digest(request),
                              observed_at=timestamp(observed["timestamp"]))

    def _continuation(self, turn, old, control_id, *, edited=None):
        require(self.codex_goal is not None and old.get("codex_goal") and root_goal_turn(turn.start)
                and turn.user is None and old.get("actor") == "/root"
                and (old.get("thread"), old.get("session"), old.get("process"), old.get("root"))
                == (self.thread, self.session, self.process, str(self.store.root)),
                "codex_continuation", "Continue an admitted goal only in the same running app, chat and checkout.")
        selected = self._saved_goal(turn)
        require(edited is not None or all(old["codex_goal"].get(k) == v for k, v in selected.items()),
                "codex_goal", "The live goal or its brief differs from the admitted version.")
        identity = (self.thread, selected["created_at"], self.codex_goal["objective"], "active")
        original = _read_turn(self.rollout, self.thread, selected=old["turn"])
        require(original.meta and original.meta.get("session_id") == self.session and original.context
                and original.context.get("turn_id") == old["turn"] and original.ended,
                "codex_continuation", "The original user authorization turn could not be reopened.")
        choices = []
        if edited or old["codex_goal"].get("post_task_delivery"):
            original, choices = _science_input(original, control_id, self._handled_steering)
        count = continuation_steps(_events(self.rollout), self.thread, old["turn"], self.turn_id,
                                   control_id, identity, old["settings"], edited=edited,
                                   delivery_replies={row["event_id"] for row in choices})
        observed = {"activation_turn": old["turn"], "user_event_id": control_id, "goal_turns": count}
        if choices:
            observed["delivery_maintenance_choices"] = choices
        return original, observed

    def actor(self, generation, *, actor="/root", native=None):
        turn = self.current_turn()
        require(self.role == _role(self.store, "goal-manager", "host"), "native_role",
                "The selected host role pair changed.")
        _, roster = _roster(turn)
        require(actor == "/root" or native and native["actor"] == actor, "native_tools",
                "Use the observed native child assignment.")
        observation = {
            "thread": self.thread, "session": self.session, "turn": self.turn_id,
            "process": self.process, "root": str(self.store.root), "role": self.role, "actor": actor,
            "settings": {name: turn.context[name] for name in ("model", "effort")}, "roster": roster,
        }
        source_turn = turn
        session_identity = self.identity
        if edited_binding := getattr(self, "_edited", None):
            old, control, mandate_ref = edited_binding
            admitted = old["codex_goal"]
            selected, previous, receipt = self._edited_selection(admitted, turn)
            if self.turn_id != old["turn"]:
                old_identity = (self.thread, selected["created_at"], previous, "active")
                source_turn, observed = self._continuation(turn, old, control["event_id"],
                                                          edited=(old_identity, receipt["announced_at"]))
                observation["continuation"] = observed
                session_identity = digest({k: old[k] for k in ("thread", "session", "turn", "process", "root")})
            else:
                source_turn, choices = _science_input(turn, control["event_id"], self._handled_steering)
                if choices:
                    observation["delivery_maintenance_choices"] = choices
            item, message_sha, _ = _user_request(source_turn.user)
            require((item.get("client_id") or item.get("id")) == admitted["user_event_id"] == control["event_id"]
                    and message_sha == admitted["user_message_sha256"] == control["message_sha256"],
                    "invocation", "Reopen the human invocation that selected this research mandate.")
            pin = selection_mandate(admitted)
            if pin:
                scope, _ = self.store._json(self.store.check_reference(pin)["path"], canonical=False)
                require(self.store._mandate(admitted["goal_id"], mandate_ref)["scope"] == scope,
                        "codex_goal", "The native edit must retain the complete approved scientific mandate.")
            else:
                require(admitted.get("attachment_editor")
                        and mandate_ref == self.store.show(admitted["goal_id"]).state["original_mandate"],
                        "codex_goal", "The editor append must preserve the original admitted prose mandate.")
            observation.update(codex_goal=admitted, current_codex_selection=selected, post_task_delivery=receipt)
        elif binding := getattr(self, "_continuing", None):
            old, control = binding
            source_turn, observed = self._continuation(turn, old, control["event_id"])
            observation["continuation"] = observed
            session_identity = digest({k: old[k] for k in ("thread", "session", "turn", "process", "root")})
        if getattr(self, "_start_selection", None) is not None:
            action = self._start_selection.get("activation_action", "start")
            if self._start_selection.get("post_task_delivery"):
                source_turn, choices = _science_input(source_turn, self._start_selection["user_event_id"], self._handled_steering)
                if choices:
                    observation["delivery_maintenance_choices"] = choices
            _, current = self._request(source_turn, action, self._start_selection["goal_id"])
            require(current == self._start_selection, "codex_goal",
                    "The selected Codex goal changed after the start was admitted.")
            if ref := selection_mandate(current):
                self.store.check_reference(ref)
            observation["codex_goal"] = self._start_selection
        if native is not None:
            observation["child"] = native
        ref = self.store._object(f"{RUNTIME}/native/{digest(observation)}.json", observation)
        return ActorObservation(actor=actor, generation=generation, session=session_identity,
                                observed_at=roster["observed_at"], evidence=ref)

    def bound(self, snapshot, *, active=True):
        turn = self.current_turn()
        state = snapshot.state
        activation = self.store.check_reference(state["execution"]["evidence"])
        old = self.store._json(activation["path"])[0]
        self._continuing = self._edited = self._start_selection = None
        if (active and old.get("codex_goal") and isinstance(self.codex_goal, dict) and
                digest(self.codex_goal.get("objective")) != old["codex_goal"]["objective_sha256"]):
            require(old["codex_goal"]["goal_id"] == state["goal_id"], "codex_goal", "Reopen the admitted goal.")
            self._edited = old, state["control"], state["mandate"]
        elif (old.get("turn") != self.turn_id and old.get("codex_goal")
                and state["status"] == "active" and not state["revoked"]):
            selection = old["codex_goal"]
            require(selection.get("goal_id") == state["goal_id"]
                    and selection.get("user_event_id") == state["control"]["event_id"]
                    and selection.get("user_message_sha256") == state["control"]["message_sha256"],
                    "invocation", "The original human start and the active project mandate must agree.")
            self._continuing = old, state["control"]
            self._start_selection = selection
        elif active:
            if old.get("codex_goal") is not None:
                action = old["codex_goal"].get("activation_action", "start")
                source = (_science_input(turn, state["control"]["event_id"], self._handled_steering)[0]
                          if old["codex_goal"].get("post_task_delivery") else turn)
                (action, goal, item, message_sha, _), selection = self._request(source, action, state["goal_id"])
                require(selection == old["codex_goal"], "codex_goal",
                        "The active Codex goal differs from the admitted native selection.")
                if ref := selection_mandate(selection):
                    self.store.check_reference(ref)
                self._start_selection = selection
            else:
                action, goal, item, message_sha, _ = _explicit_request(turn.user, self.store, turn.context["cwd"])
            require(action in {"start", "resume"} and goal == state["goal_id"]
                    and state["control"]["event_id"] == (item.get("client_id") or item.get("id"))
                    and state["control"]["message_sha256"] == message_sha,
                    "invocation", "New work needs the exact active goal invocation or explicit resume.")
        require(old.get("settings") == {name: turn.context[name] for name in ("model", "effort")}
                and old.get("role") == self.role, "native_settings",
                "Reopen and reconcile existing writers before changing settings or the host role.")
        actor = self.actor(state["execution"]["generation"])
        self.store._authorize_actor(snapshot, actor, active=active)
        return actor

    def observe(self, store, reference, call):
        """Current actor callback for the existing delegated owner bridge."""
        require(store is self.store, "project", "The owner call selects another goal store.")
        return self.bound(store.show(reference["goal_id"]))

    def prepare_launch(self, arguments):
        """Verify the role-backed startup frame without retaining its plaintext."""
        require(isinstance(arguments, dict), "native_tools", "Supply the exact native arguments.")
        binding = _startup_binding(arguments.get("message"))
        require(_spawn_arguments(binding) == arguments and binding["project_root"] == str(self.store.root),
                "native_settings", "Use the exact project and a full-history native launch with inherited settings.")
        self._check_child_binding(binding)
        return {"kind": "goal-native-dispatch-v1", "binding": binding, "arguments_sha256": digest(arguments)}

    def _check_child_binding(self, binding):
        entry = _role(self.store, binding["role"], "child")
        require(binding["reads"] == {key: entry[key] for key in _ROLE_FIELDS}, "native_role",
                "The startup binding differs from the current exact child role pair.")
        return entry

    def launch(self, actor, *, arguments_sha256, origin=None, dispatch=None, historical_role=None):
        """Join the exact direct native launch to its original host turn."""
        turn = self.current_turn()
        if origin is not None:
            self.store.check_reference(origin)
            saved, _ = self.store._json(origin["path"])
            require(saved.get("root") == str(self.store.root) and saved.get("actor") == "/root",
                    "native_tools", "The saved native intent belongs to another host or checkout.")
            turn = _read_turn(_session_file(saved["thread"]), saved["thread"], selected=saved["turn"])
            require(turn.meta and turn.start and turn.context and turn.meta.get("session_id") == saved["session"]
                    and turn.meta.get("thread_source") == "user" and not turn.meta.get("parent_thread_id")
                    and not turn.meta.get("agent_path") and
                    {key: turn.context.get(key) for key in ("model", "effort")} == saved.get("settings"),
                    "native_tools", "Reopen the exact original native launch session.")
        expected = None
        if dispatch is not None:
            expected = _spawn_arguments(dispatch["binding"])
            require(self.prepare_launch(expected) == dispatch and dispatch["arguments_sha256"] == arguments_sha256
                    and actor == f"/root/{expected['task_name']}", "native_tools",
                    "The launch differs from the admitted role, actor and arguments.")
        found = []
        for pair in turn.calls.values():
            if pair[0].get("name") != "spawn_agent":
                continue
            call, result, observed_at = _native_pair(pair)
            if result.get("task_name") == actor:
                arguments = _json(call["arguments"])
                require(isinstance(arguments, dict) and set(arguments) <= {"task_name", "message", "fork_turns"}
                        and arguments.get("fork_turns", "all") == "all"
                        and actor == f"/root/{arguments.get('task_name')}"
                        and isinstance(arguments.get("message"), str),
                        "native_tools", "The actual native launch differs from its original admitted intent.")
                receipt = {"actor": actor, "call_id": call["call_id"], "sha256": digest(result),
                           "call_sha256": digest(call), "result_event_sha256": digest(pair[1]),
                           "observed_at": observed_at, "arguments_sha256": arguments_sha256}
                if digest(arguments) == arguments_sha256:
                    if historical_role is not None:
                        require(all(re.search(rf"(?<![\w-]){re.escape(value)}(?![\w-])", arguments["message"])
                                    for value in historical_role),
                                "native_role", "The predecessor plaintext did not bind this exact child assignment.")
                    receipt["transport"] = "plaintext"
                else:
                    require(expected is not None and arguments == {**expected, "message": arguments["message"]},
                            "native_tools", "The actual native launch differs from its original admitted intent.")
                    receipt["transport"] = "encrypted"
                    receipt["startup"] = _encrypted_launch(turn, call, arguments, dispatch["binding"],
                                                          arguments_sha256)
                if dispatch is not None:
                    receipt["dispatch"] = dispatch
                found.append(receipt)
        require(len(found) == 1, "native_tools", "Reconcile the exact original launch without repeating it.")
        return found[0]

    def child(self, actor, *, role, reads, returned, assignment_id, launch, legacy_origin=None):
        """Join the saved startup receipt to the current native work completion."""
        turn = self.current_turn()
        roster, roster_ref = _roster(turn)
        state = roster.get(actor)
        require(isinstance(actor, str) and actor.count("/") == 2 and actor.startswith("/root/")
                and isinstance(state, dict) and set(state) == {"completed"}
                and isinstance(state["completed"], str), "native_tools",
                "Observe the exact distinct child complete in the current native roster.")
        strict_keys(reads, _ROLE_FIELDS, "native child role reads")
        entry = self._check_child_binding({"role": role, "reads": reads})
        self.store.check_reference(returned)
        dispatch = launch.get("dispatch")
        if dispatch is None:
            require(legacy_origin is not None, "native_tools", "Reopen the exact predecessor plaintext origin.")
            previous = self.launch(actor, arguments_sha256=launch["arguments_sha256"], origin=legacy_origin,
                                   historical_role=(role, assignment_id, *reads.values()))
            require(all(previous[key] == launch[key] for key in ("actor", "call_id", "sha256", "observed_at")),
                    "native_tools", "The original plaintext launch receipt differs from the saved observation.")
            launch = previous
        else:
            binding = dispatch["binding"]
            require(launch["actor"] == actor == f"/root/{binding['task_name']}"
                    and (binding["assignment_id"], binding["role"], binding["reads"]) == (assignment_id, role, reads)
                    and self.prepare_launch(_spawn_arguments(binding)) == dispatch,
                    "native_role", "Reopen the exact reconciled launch of this child assignment and role.")
        require(all(reads[key] in state["completed"] for key in _ROLE_FIELDS)
                and returned["sha256"] in state["completed"] and assignment_id in state["completed"],
                "native_tools", "The actual child completion lacks the exact read and result acknowledgement.")
        completion = sha256(state["completed"].encode("utf-8"))
        if launch["transport"] == "encrypted":
            startup = launch["startup"]
            require(startup["ack_sha256"] != completion and
                    datetime.fromisoformat(roster_ref["observed_at"]) >= datetime.fromisoformat(startup["completed_at"]),
                    "native_tools", "The current roster has no distinct completed work result after startup.")
        return {"actor": actor, "role": entry, "assignment_id": assignment_id, "result": returned,
                "launch": launch, "roster": roster_ref, "completion_sha256": completion}

    def prior_stop(self, snapshot):
        """Observe the exact previous turn ended, or its same-host process ended."""
        self.current_turn()
        reference = snapshot.state["execution"]["evidence"]
        self.store.check_reference(reference)
        old, _ = self.store._json(reference["path"])
        require(old.get("root") == str(self.store.root) and old.get("actor") == "/root",
                "native_session", "The previous goal host evidence does not match this checkout.")
        process = old.get("process", {})
        require(process.get("host") == self.process["host"] and _uuid(process.get("boot")),
                "native_session", "The previous host is foreign or uncertain.")
        stop = None
        if process["boot"] != self.process["boot"]:
            stop = "previous_boot_ended"
        else:
            try:
                pid = process["pid"]
                require(type(pid) is int and pid > 1 and isinstance(process.get("start"), list)
                        and process["start"], "native_session", "The previous process evidence is incomplete.")
                os.kill(pid, 0)
                if _process_start(pid) != process["start"]:
                    stop = "previous_process_ended"
            except ProcessLookupError:
                stop = "previous_process_ended"
            except (OSError, ValueError, TypeError, KeyError) as exc:
                raise GoalError("native_session", "The previous Codex owner liveness is uncertain.") from exc
            if stop is None:
                prior = _read_turn(_session_file(old.get("thread")), old["thread"], selected=old.get("turn"))
                if (prior.meta and prior.meta.get("session_id") == old.get("session") and prior.ended
                        and prior.start.get("turn_id") == old.get("turn")):
                    if selection := old.get("codex_goal"):
                        latest = _read_turn(_session_file(old["thread"]), old["thread"])
                        current_goal = latest.thread_goal or {}
                        require(latest.ended is not None or not root_goal_turn(latest.start)
                                or current_goal.get("status") != "active"
                                or current_goal.get("createdAt") != selection["created_at"],
                                "native_session", "A later automatic turn of the previous goal is still active.")
                    stop = "native_turn_ended"
        require(stop is not None, "native_session", "The previous Codex owner is still live or uncertain.")
        value = {"prior": reference, "current_turn": self.turn_id, "observation": stop}
        return self.store._object(f"{RUNTIME}/native/{digest(value)}.json", value)
