"""Read a saved Codex goal as input. This reader does not authorize or start it."""

from datetime import datetime
import os
from pathlib import Path
import re
import stat
from uuid import UUID

from goal_state import GoalError, MAX_BYTES, digest, require, sha256


_POINTER = re.compile(r"Read the Codex goal objective file at ([^\r\n]+) before continuing\.")


def _nanoseconds(moment):
    return int(moment.timestamp()) * 1_000_000_000 + moment.microsecond * 1000


def _attachment(path, home, *, selected_at=None):
    folder = home / "attachments"
    require(path.is_absolute() and path.parent.parent == folder and path.name == "goal-objective.md",
            "codex_objective", "Use the objective attachment selected by this Codex profile.")
    try:
        require(str(UUID(path.parent.name)) == path.parent.name,
                "codex_objective", "Use the exact Codex attachment directory.")
        flags = os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW
        parent = os.open(home, flags)
        try:
            for part in ("attachments", path.parent.name):
                child = os.open(part, flags, dir_fd=parent)
                os.close(parent)
                parent = child
            fd = os.open(path.name, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK, dir_fd=parent)
        finally:
            os.close(parent)
        with os.fdopen(fd, "rb") as stream:
            before = os.fstat(stream.fileno())
            require(stat.S_ISREG(before.st_mode) and before.st_nlink == 1 and before.st_uid == os.getuid()
                    and 0 < before.st_size <= MAX_BYTES, "codex_objective", "Expected a bounded objective file.")
            data = stream.read(MAX_BYTES + 1)
            after = os.fstat(stream.fileno())
            require(len(data) == before.st_size == after.st_size and before.st_mtime_ns == after.st_mtime_ns
                    and before.st_ctime_ns == after.st_ctime_ns,
                    "codex_objective", "The saved objective changed during inspection.")
            if selected_at is not None:
                require(max(after.st_mtime_ns, after.st_ctime_ns) <= _nanoseconds(selected_at),
                        "codex_objective", "The objective attachment changed after the goal editor selected it.")
        return data.decode("utf-8"), max(after.st_mtime_ns, after.st_ctime_ns)
    except (OSError, ValueError, UnicodeError) as exc:
        raise GoalError("codex_objective", "The selected Codex objective could not be read.") from exc


def inspect_selection(recorded, live, thread, home, command, store, cwd):
    """Join the native thread notification to get_goal(). Return source and mandate pins separately."""
    require(isinstance(recorded, dict) and isinstance(live, dict) and
            recorded.get("threadId") == live.get("threadId") == thread and
            recorded.get("status") == live.get("status") == "active" and
            type(recorded.get("createdAt")) is int and recorded["createdAt"] == live.get("createdAt") and
            isinstance(recorded.get("objective"), str) and recorded["objective"] == live.get("objective"),
            "codex_goal", "The live Codex goal and active selection for this root chat must agree.")
    objective = live["objective"]
    first, _, remainder = objective.partition("\n")
    pointer = _POINTER.fullmatch(first)
    if pointer:
        body, _ = _attachment(Path(pointer[1]), home)
        source = "attachment"
    else:
        body = objective
        source = "inline"
    require(len(body.encode()) <= MAX_BYTES, "codex_objective", "The goal objective exceeds its read limit.")
    chip = re.match(r"^\[\$pursue-goal\]\(([^)]+)\)", body.lstrip())
    if chip:
        skill = store.root / ".agents/skills/pursue-goal/SKILL.md"
        require((store.root / chip[1]).resolve() == skill.resolve(), "project",
                "The saved skill link selects another checkout.")
    action, goal_id, document_ref = command(body, store, cwd)
    require(action == "start", "codex_goal", "The saved research goal must select a start.")
    # Keep pins written in the native objective distinct from file content.
    # The host can bind the latter to an attributable editor selection at start.
    native_ref = document_ref if not pointer else None
    if pointer and remainder.strip():
        native_action, native_id, native_ref = command(remainder, store, cwd)
        require(native_action == "start" and native_id == goal_id and native_ref is not None and
                (document_ref is None or document_ref == native_ref),
                "codex_goal", "The native mandate selection must agree with the attached goal.")
    return {
        "thread_id": thread, "goal_id": goal_id, "source": source,
        "objective_sha256": digest(objective), "brief_sha256": sha256(body.encode()),
        "document_mandate": document_ref, "native_mandate": native_ref, "created_at": live["createdAt"],
    }


def editor_message(event):
    """Read the desktop's attribution for a user action in the goal editor."""
    p = event["payload"]
    meta = p.get("internal_chat_message_metadata_passthrough") or {}
    content = p.get("content")
    if (event["type"] == "response_item" and p.get("type") == "message" and p.get("role") == "user"
            and isinstance(meta, dict) and meta.get("content_item_kinds") == ["user.goal"]
            and meta.get("content_item_metadata") == [{"provenance": {"type": "harness", "hook": False}}]
            and isinstance(p.get("id"), str) and p["id"].startswith("msg_")
            and isinstance(content, list) and len(content) == 1 and isinstance(content[0], dict)
            and set(content[0]) == {"type", "text"} and content[0]["type"] == "input_text"
            and isinstance(content[0]["text"], str)):
        return event["timestamp"], p["id"], content[0].get("text")
    return None


def match_editor(message, goal, announced_at):
    if (not message or not isinstance(goal, dict) or goal.get("status") != "active"
            or not isinstance(goal.get("objective"), str)):
        return None
    at, event_id, body = message
    expected = ('<codex_internal_context source="user_goal">\nUser set the goal: "'
                + goal["objective"] + '"\nUser set goal status: "active".\n</codex_internal_context>')
    if (body == expected and int(datetime.fromisoformat(at).timestamp()) == goal.get("updatedAt")
            and datetime.fromisoformat(at) <= datetime.fromisoformat(announced_at)):
        return {"event_id": event_id, "observed_at": at, "announced_at": announced_at}
    return None


def selected_attachment(live, selection, editor, home):
    """Reopen the exact file version present at an attributable native selection."""
    pointer = _POINTER.fullmatch(live["objective"])
    if not pointer or not editor:
        return False
    body, changed = _attachment(Path(pointer[1]), home)
    require(sha256(body.encode()) == selection["brief_sha256"], "codex_objective",
            "The selected goal text changed during admission.")
    return changed <= _nanoseconds(datetime.fromisoformat(editor["observed_at"]))


def selection_mandate(selection):
    pin = selection.get("user_mandate") or selection.get("native_mandate")
    if pin is None and selection.get("attachment_editor"):
        pin = selection.get("document_mandate")
    return pin


def root_goal_turn(start):
    if not isinstance(start, dict) or not start.get("turn_id"):
        return False
    attribution = start.get("turn_attribution")
    return (isinstance(attribution, dict) and attribution.get("turn_trigger") == "goal"
            and attribution.get("turn_id") == attribution.get("root_turn_id") == start.get("root_turn_id") == start["turn_id"]
            and attribution.get("parent_turn_id", False) is None
            and attribution.get("initiating_agent_path", False) is None)


def post_task_edit(events, admitted, live, selected, home, root):
    """Observe an editor append that preserves the entire admitted research brief and its mandate pin."""
    require(admitted["source"] == selected["source"] == "attachment"
            and (admitted.get("user_mandate") or admitted.get("attachment_editor"))
            and all(admitted[k] == selected[k] for k in ("goal_id", "thread_id", "created_at", "document_mandate", "native_mandate")),
            "codex_goal", "An edited goal needs the same research identity and previously selected mandate.")
    thread = admitted["thread_id"]
    previous = editor = accepted = None
    active = False
    for event in events:
        p = event["payload"]
        if event["type"] == "response_item" and p.get("type") == "message":
            if active and (message := editor_message(event)):
                editor = message
            continue
        if event["type"] != "event_msg":
            continue
        if p.get("type") == "item_completed" and p.get("thread_id") == thread:
            item = p.get("item") or {}
            if item.get("type") == "UserMessage" and (item.get("client_id") or item.get("id")) == admitted["user_event_id"]:
                require(not active and previous and previous.get("threadId") == thread
                        and previous.get("createdAt") == admitted["created_at"] and previous.get("status") == "active"
                        and digest(previous.get("objective")) == admitted["objective_sha256"],
                        "codex_goal", "Reopen the native goal at the original human selection.")
                original = previous["objective"]
                active = True
            continue
        if p.get("threadId") != thread or p.get("type") not in {"thread_goal_updated", "thread_goal_cleared"}:
            continue
        previous = p.get("goal") if p["type"] == "thread_goal_updated" else None
        if not active:
            continue
        require(previous and previous.get("threadId") == thread and previous.get("createdAt") == admitted["created_at"]
                and previous.get("status") == "active", "codex_goal", "The admitted native goal was interrupted.")
        if previous["objective"] == original and not accepted:
            continue
        require(previous["objective"] == live["objective"], "codex_goal", "Another native goal revision intervened.")
        if not accepted:
            accepted = match_editor(editor, previous, event["timestamp"])
            require(accepted,
                    "codex_goal", "Reopen the actual user's goal editor selection.")
            edited_at = datetime.fromisoformat(accepted["observed_at"])
    require(accepted, "codex_goal", "The current goal lacks a matching editor revision.")
    left, right = _POINTER.fullmatch(original), _POINTER.fullmatch(live["objective"])
    require(left and right and left[1] != right[1], "codex_goal", "Reopen both distinct native goal attachments.")
    old, _ = _attachment(Path(left[1]), home)
    new, _ = _attachment(Path(right[1]), home, selected_at=edited_at)
    require(sha256(old.encode()) == admitted["brief_sha256"] and sha256(new.encode()) == selected["brief_sha256"],
            "codex_goal", "The old or current goal text differs from its observed version.")
    skill = root / ".agents/skills/project-commit-push/SKILL.md"
    line = f"Use [$project-commit-push]({skill}) to push to the remote. Do it after a task is done."
    body, _, addition = new.rstrip("\r\n").rpartition("\n")
    # The desktop editor can remove the blank immediately before a fenced prompt.
    def brief(value):
        return re.sub(r"\n\n(?=```text\n)", "\n", value.rstrip("\r\n"))
    require(skill.is_file() and addition == line and brief(body) == brief(old),
            "codex_goal", "The edited research text or delivery instruction requires a different scope.")
    return original, {**accepted, "previous_objective_sha256": admitted["objective_sha256"],
                      "previous_brief_sha256": admitted["brief_sha256"], "objective_sha256": selected["objective_sha256"],
                      "brief_sha256": selected["brief_sha256"], "skill": ".agents/skills/project-commit-push/SKILL.md",
                      "condition": "after-task-completion", "instruction_sha256": sha256(line.encode())}


def continuation_steps(events, thread, origin, current, control_id, selection, settings, *, edited=None,
                       delivery_replies=()):
    """Prove an uninterrupted sequence of desktop-generated turns after the admitted human event."""
    turn_id = None
    previous_goal = None
    admitted = ended = checked_context = False
    count = 0
    seen = set()
    remaining_replies = set(delivery_replies)
    expected = edited[0] if edited else selection
    for event in events:
        payload = event["payload"]
        if event["type"] == "turn_context" and count and payload.get("turn_id") == turn_id:
            require(all(payload.get(k) == v for k, v in settings.items()), "native_settings",
                    "An automatic goal turn changed the selected model or reasoning effort.")
            checked_context = True
        if event["type"] != "event_msg":
            continue
        kind = payload.get("type")
        if payload.get("threadId") == thread and kind in {"thread_goal_updated", "thread_goal_cleared"}:
            value = payload.get("goal") if kind == "thread_goal_updated" else None
            previous_goal = ((value.get("threadId"), value.get("createdAt"), value.get("objective"), value.get("status"))
                             if isinstance(value, dict) else None)
            if admitted:
                if edited and event["timestamp"] == edited[1] and previous_goal == selection:
                    expected = selection
                require(previous_goal == expected, "codex_continuation", "The native goal changed after admission.")
        elif kind == "task_started":
            if turn_id is None:
                if payload.get("turn_id") == origin:
                    turn_id = origin
                    seen.add(origin)
            else:
                require(admitted and ended and root_goal_turn(payload) and previous_goal == expected
                        and (not count or checked_context) and payload["turn_id"] not in seen,
                        "codex_continuation", "Only consecutive desktop goal turns can continue this execution.")
                turn_id = payload["turn_id"]
                seen.add(turn_id)
                count += 1
                ended = checked_context = False
        elif turn_id is not None and payload.get("turn_id") == turn_id:
            if kind in {"task_complete", "task_finished", "turn_aborted"}:
                require(kind != "turn_aborted" and not ended, "codex_continuation",
                        "The preceding goal turn was interrupted or its end is ambiguous.")
                ended = True
            elif kind == "item_completed" and payload.get("thread_id") == thread:
                item = payload.get("item") or {}
                if item.get("type") == "UserMessage":
                    identity = item.get("client_id") or item.get("id")
                    if turn_id == origin and admitted and not ended and identity in remaining_replies:
                        remaining_replies.remove(identity)
                        continue
                    require(turn_id == origin and not admitted and not ended, "codex_continuation",
                            "A later human message requires its own current handling.")
                    admitted = identity == control_id
    require(admitted and not remaining_replies and count and checked_context and turn_id == current and not ended and previous_goal == selection,
            "codex_continuation", "The current open turn lacks an uninterrupted native goal continuation.")
    return count
