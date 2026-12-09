#!/usr/bin/env python3
"""Copy a Claude Code host observation out of a session transcript.

The ontology and memory owners accept a Director grant whose `native_receipt` is a
Claude Code observation: fields copied verbatim from one ListAgents tool call made
by the host session and its result, plus the SHA-256 of both raw transcript lines.
This tool reads the transcript and prints that receipt with the matching
`observed_at`. It writes nothing. It never makes up a record: it fails when the
transcript has no matching call.

Usage:
  claude_code_receipts.py observation --transcript SESSION.jsonl [--tool-use-id ID]

Without --tool-use-id it takes the latest ListAgents call that has a result.
Make the call, then run this at once: the owners accept the grant for at most
five minutes after the result time.
"""
import argparse
import hashlib
import json
import sys


def _records(path):
    with open(path, "rb") as handle:
        for raw in handle.read().split(b"\n"):
            if raw.strip():
                yield raw, json.loads(raw)


def _content(record):
    message = record.get("message")
    content = message.get("content") if isinstance(message, dict) else None
    return content if isinstance(content, list) else []


def observation(transcript, tool_use_id=None):
    calls, results = {}, {}
    for raw, record in _records(transcript):
        if record.get("isSidechain") is not False:
            continue
        for part in _content(record):
            if not isinstance(part, dict):
                continue
            if record.get("type") == "assistant" and part.get("type") == "tool_use" and part.get("name") == "ListAgents":
                calls[part["id"]] = (raw, record)
            if record.get("type") == "user" and part.get("type") == "tool_result" and part.get("tool_use_id") in calls:
                results[part["tool_use_id"]] = (raw, record)
    chosen = tool_use_id or next((key for key in reversed(list(calls)) if key in results), None)
    if chosen not in calls or chosen not in results:
        raise SystemExit("No host-session ListAgents call with a result" + (f" for {tool_use_id}." if tool_use_id else "."))
    (use_raw, use), (result_raw, result) = calls[chosen], results[chosen]
    if use.get("sessionId") != result.get("sessionId") or result.get("sourceToolAssistantUUID") != use.get("uuid"):
        raise SystemExit("The call and its result do not belong together.")
    receipt = {
        "runtime": "claude-code",
        "tool": "claude-code.list-agents",
        "session_id": use["sessionId"],
        "tool_use": {"uuid": use["uuid"], "id": chosen, "name": "ListAgents",
                     "timestamp": use["timestamp"], "isSidechain": use["isSidechain"]},
        "tool_result": {"uuid": result["uuid"], "sourceToolAssistantUUID": result["sourceToolAssistantUUID"],
                        "tool_use_id": chosen, "timestamp": result["timestamp"], "isSidechain": result["isSidechain"]},
        "records_sha256": [hashlib.sha256(use_raw).hexdigest(), hashlib.sha256(result_raw).hexdigest()],
    }
    return {"native_receipt": receipt, "observed_at": result["timestamp"]}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    commands = parser.add_subparsers(dest="command", required=True)
    observe = commands.add_parser("observation", help="Print the receipt for one host-session ListAgents call.")
    observe.add_argument("--transcript", required=True)
    observe.add_argument("--tool-use-id")
    args = parser.parse_args(argv)
    json.dump(observation(args.transcript, args.tool_use_id), sys.stdout, indent=1)
    sys.stdout.write("\n")


if __name__ == "__main__":
    main()
