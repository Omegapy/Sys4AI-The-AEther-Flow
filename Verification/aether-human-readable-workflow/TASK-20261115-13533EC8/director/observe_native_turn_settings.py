"""Read the effective settings of exact observed native child actors."""
import argparse
from datetime import date
import json
from pathlib import Path
import re
import sys
from uuid import UUID


def observed_actor(path, parent_thread, actors):
    with path.open(encoding="utf-8") as stream:
        try:
            header = json.loads(stream.readline())
        except json.JSONDecodeError:
            return None
        if header.get("type") != "session_meta":
            return None
        meta = header["payload"]
        source = meta.get("source")
        if not isinstance(source, dict):
            return None
        spawn = source.get("subagent", {}).get("thread_spawn", {})
        actor = spawn.get("agent_path")
        if spawn.get("parent_thread_id") != parent_thread or actor not in actors:
            return None
        turns = []
        for line in stream:
            if '"type":"turn_context"' not in line:
                continue
            try:
                item = json.loads(line)
            except json.JSONDecodeError:
                if line.endswith("\n"):
                    raise
                break
            if item.get("type") != "turn_context":
                continue
            context = item["payload"]
            turns.append({
                "turn_id": context.get("turn_id"),
                "observed_at_utc": item.get("timestamp"),
                "model": context.get("model"),
                "effort": context.get("effort") or context.get("reasoning_effort"),
            })
    return {
        "actor": actor,
        "thread_id": meta["id"],
        "parent_thread_id": parent_thread,
        "depth": spawn.get("depth"),
        "turns": turns,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--day", required=True, type=date.fromisoformat)
    parser.add_argument("--parent-thread-id", required=True)
    parser.add_argument("--native-id", required=True, action="append")
    parser.add_argument("--model", required=True)
    parser.add_argument("--effort", required=True)
    args = parser.parse_args()
    parent = str(UUID(args.parent_thread_id))
    actors = set(args.native_id)
    if len(actors) != len(args.native_id) or not all(
        re.fullmatch(r"/root(?:/[A-Za-z0-9_-]+)+", name) for name in actors
    ):
        parser.error("Supply distinct exact native child paths.")
    folder = Path.home() / ".codex/sessions" / args.day.strftime("%Y/%m/%d")
    observed = {}
    for path in sorted(folder.glob("rollout-*.jsonl")):
        if path.is_symlink():
            continue
        candidate = observed_actor(path, parent, actors)
        if candidate is None:
            continue
        actor = candidate["actor"]
        if actor in observed:
            raise SystemExit(f"Multiple native sessions match {actor}.")
        observed[actor] = candidate

    missing = sorted(actors - observed.keys())
    mismatch = []
    for actor, observation in observed.items():
        if not observation["turns"] or any(
            turn["model"] != args.model or turn["effort"] != args.effort
            for turn in observation["turns"]
        ):
            mismatch.append(actor)
    result = {
        "status": "passed" if not missing and not mismatch else "unconfirmed",
        "source": "Actual native session header and turn-context metadata",
        "parent_thread_id": parent,
        "missing": missing,
        "mismatch": sorted(mismatch),
        "children": [observed[actor] for actor in sorted(observed)],
    }
    print(json.dumps(result, ensure_ascii=False, sort_keys=True))
    return 0 if result["status"] == "passed" else 1


if __name__ == "__main__":
    sys.exit(main())
