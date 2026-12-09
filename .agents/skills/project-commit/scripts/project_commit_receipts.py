"""Claude Code reviewer receipts for the knowledge review.

A Claude Code receipt declares `"runtime": "claude-code"` and carries verbatim harness
transcript records of one background Agent launch and its completion. Codex receipts
carry no runtime field and keep their native `collaboration.*` checks in the flow.
Receipts are cooperative evidence of an observed run; they grant no authority.
"""
import re

from project_commit_git import require

RUNTIME = "claude-code"
LAUNCH = "claude-code.agent-launch"
COMPLETION = "claude-code.agent-completion"
ACTOR_ROOT = "/root/claude_code/"
AGENT_ID = re.compile(r"[A-Za-z0-9_-]{1,100}")
STRUCTURE = "receipt_runtime"
STRUCTURE_TEXT = "The declared Claude Code runtime does not match this receipt's structure."


def _content(record):
    message = record.get("message")
    content = message.get("content") if isinstance(message, dict) else None
    return content if isinstance(content, list) else []


def _tag(text, name):
    found = re.findall(f"<{name}>([^<]*)</{name}>", text)
    return found[0] if len(found) == 1 else None


def launch_identity(value):
    """Return (tool_use id, agent id, description, session id) of a structural launch."""
    require(value.get("runtime") == RUNTIME and value.get("tool") == LAUNCH
            and set(value) == {"runtime", "tool", "tool_use", "tool_result"}, STRUCTURE, STRUCTURE_TEXT)
    use, result = value["tool_use"], value["tool_result"]
    require(isinstance(use, dict) and isinstance(result, dict), STRUCTURE, STRUCTURE_TEXT)
    calls = [p for p in _content(use) if isinstance(p, dict) and p.get("type") == "tool_use"]
    require(use.get("type") == "assistant" and len(calls) == 1 and calls[0].get("name") == "Agent"
            and isinstance(calls[0].get("id"), str) and isinstance(calls[0].get("input"), dict),
            STRUCTURE, STRUCTURE_TEXT)
    call = calls[0]
    returned = [p for p in _content(result) if isinstance(p, dict) and p.get("type") == "tool_result"]
    info = result.get("toolUseResult")
    session = use.get("sessionId")
    require(result.get("type") == "user" and len(returned) == 1 and returned[0].get("tool_use_id") == call["id"]
            and isinstance(use.get("uuid"), str) and result.get("sourceToolAssistantUUID") == use["uuid"]
            and isinstance(session, str) and result.get("sessionId") == session
            and isinstance(info, dict) and info.get("status") == "async_launched"
            and isinstance(info.get("agentId"), str) and AGENT_ID.fullmatch(info["agentId"])
            and isinstance(info.get("description"), str) and call["input"].get("description") == info["description"],
            STRUCTURE, STRUCTURE_TEXT)
    return call["id"], info["agentId"], info["description"], session


def launch_actor(value, token, prefix="knowledge"):
    """Bind a Claude Code launch to the reserved task name and return its actor."""
    _, _, description, _ = launch_identity(value)
    name = f"{prefix}_{token}"
    words = description.split()
    require(bool(words) and words[0] == name, "native_receipt",
            "The actual launch must use the reserved task name.", expected_name=name)
    return ACTOR_ROOT + name


def launch_inherits_settings(value):
    """A Claude Code launch inherits the session's model and effort: its Agent input names neither."""
    launch_identity(value)
    call = next(p for p in _content(value["tool_use"]) if isinstance(p, dict) and p.get("type") == "tool_use")
    require(not {"model", "effort"} & set(call["input"]), "native_settings",
            "The launch overrode the inherited model or reasoning effort.")


def resume_identity(value, agent, session, launched):
    """Return the tool_use id and time of one host SendMessage that resumed the launched agent."""
    require(isinstance(value, dict) and set(value) == {"tool_use", "tool_result"}, STRUCTURE, STRUCTURE_TEXT)
    use, result = value["tool_use"], value["tool_result"]
    require(isinstance(use, dict) and isinstance(result, dict), STRUCTURE, STRUCTURE_TEXT)
    calls = [p for p in _content(use) if isinstance(p, dict) and p.get("type") == "tool_use"]
    require(use.get("type") == "assistant" and len(calls) == 1 and calls[0].get("name") == "SendMessage"
            and isinstance(calls[0].get("id"), str) and isinstance(calls[0].get("input"), dict),
            STRUCTURE, STRUCTURE_TEXT)
    call = calls[0]
    returned = [p for p in _content(result) if isinstance(p, dict) and p.get("type") == "tool_result"]
    info = result.get("toolUseResult")
    times = [r.get("timestamp") for r in (use, result)]
    require(result.get("type") == "user" and len(returned) == 1 and returned[0].get("tool_use_id") == call["id"]
            and isinstance(use.get("uuid"), str) and result.get("sourceToolAssistantUUID") == use["uuid"]
            and use.get("sessionId") == session and result.get("sessionId") == session
            and not use.get("isSidechain") and not result.get("isSidechain")
            and call["input"].get("to") == agent
            and isinstance(info, dict) and info.get("success") is True and info.get("resumedAgentId") == agent
            and all(isinstance(t, str) for t in times) and min(times) > launched,
            "review_running", "The completion follows no observed resume of the launched agent.")
    return call["id"], max(times)


def completion_observation(value, launch, actor):
    """Bind a Claude Code completion to the recorded launch; return the observed completion.

    After a host SendMessage resumes the launched agent, its notification cites that call. The
    receipt then adds `resume`, the verbatim SendMessage call and result records.
    """
    fields = {"runtime", "tool", "notification", "handback"}
    require(value.get("runtime") == RUNTIME and value.get("tool") == COMPLETION
            and set(value) in (fields, fields | {"resume"}), STRUCTURE, STRUCTURE_TEXT)
    note, back = value["notification"], value["handback"]
    require(all(isinstance(r, dict) and r.get("type") == "queue-operation" and r.get("operation") == "enqueue"
                and isinstance(r.get("content"), str) and isinstance(r.get("timestamp"), str) for r in (note, back)),
            STRUCTURE, STRUCTURE_TEXT)
    use_id, agent, _, session = launch_identity(launch)
    started = max(launch["tool_use"].get("timestamp") or "", launch["tool_result"].get("timestamp") or "")
    if "resume" in value:
        require(bool(started), "review_running", "The launched reviewer has no observed native completion.")
        use_id, started = resume_identity(value["resume"], agent, session, started)
    text = note["content"]
    require(note.get("sessionId") == session and back.get("sessionId") == session
            and _tag(text, "task-id") == agent and _tag(text, "tool-use-id") == use_id
            and _tag(text, "status") == "completed"
            and back["content"].startswith(f'<agent-message from="{agent}">')
            and bool(started) and min(note["timestamp"], back["timestamp"]) > started,
            "review_running", "The launched reviewer has no observed native completion.")
    return {"runtime": RUNTIME, "agent_name": actor, "agent_id": agent,
            "agent_status": {"completed": back["content"]}}
