"""Withdraw an unacted memory reuse from an unfinished ordinary source review."""
from pathlib import Path
import re

from project_commit_flow import ACTOR, ROLE_FILES, hash_value
from project_commit_git import Hold, decode_json, digest, encode, file_bytes, require
from project_commit_owners import checked_memory_record, owner, read_memory_reuse, reuse_reference
import project_commit_receipts as receipts


def cites(completion, sha):
    return isinstance(completion, str) and re.search(r"(?<![0-9a-fA-F])" + sha + r"(?![0-9a-fA-F])", completion)


def launch_binds(launch, actor, token):
    """Reopen the recorded launch: Codex task name, or a Claude Code launch with the reserved name."""
    if "runtime" not in launch:
        return launch["tool"] == "collaboration.spawn_agent" and launch["result"].get("task_name") == actor
    try:
        return receipts.launch_actor(launch, token) == actor
    except Hold:
        return False


def changed_reuse(previous, decision):
    old, new = previous["subjects"], decision["subjects"]
    require(len(old) == len(new), "correction_scope", "Preserve every reviewed subject in order.")
    changed = [index for index in range(len(old)) if encode(old[index]) != encode(new[index])]
    require(len(changed) == 1, "correction_scope", "Select one changed memory disposition.")
    index = changed[0]
    before, after = old[index]["memory"], new[index]["memory"]
    expected = list(old)
    expected[index] = {**old[index], "memory": after}
    require(encode({**previous, "subjects": expected}) == encode(decision)
            and before["decision"] == "reuse" and set(after) == {"decision", "reason"}
            and after["decision"] == "none", "correction_scope",
            "Only one ordinary memory reuse may change to a reasoned nonselection.")
    reason = after["reason"]
    require(reason.strip() != before["reason"].strip() and len(reason.split()) > 1, "correction_reason",
            "Explain why this subject no longer selects the historical note.")
    return old[index]


def rejected_reuse(repo, memory):
    path, sha = memory["note"], memory["sha256"]
    found = owner(repo, "memory", "read", path)
    try:
        checked_memory_record(found, path, sha)
    except Hold as exc:
        if exc.result.get("code") != "memory_readback":
            raise
        require(set(exc.result["diagnostics"]) == {"role_changed"}, "correction_readback",
                "The ordinary reuse must be held solely for historical role provenance.", path=path)
    else:
        raise Hold("correction_readback", "The memory owner can currently verify this selection.", path=path)

    evidence = found["evidence"]
    require(found["path"] == path and found["sha256"] == sha and found["metadata"]["state"] == "active"
            and {d["code"] for d in found["diagnostics"]} == {"role_changed"}
            and evidence["historical_support"] == "supported" and evidence["durable"] is True
            and evidence["current_applicability"] == "unverified" and evidence["verified_current"] is False,
            "correction_readback", "Reopen the unchanged active note and its durable historical evidence.", path=path)
    return {**reuse_reference(repo, memory, found["metadata"]["id"]), "code": "memory_readback",
            "diagnostics": ["role_changed"], "evidence_sha256": digest(encode(evidence))}


def predecessor_file_sha256(version, actor, previous_file):
    prior = version["native_completion"]
    canonical = encode(version["decision"])
    sealed = version["decision_sha256"]
    require(digest(canonical) == sealed and prior["agent_name"] == actor, "correction_predecessor",
            "Reopen the sealed predecessor decision and its original reviewer.")
    completion = prior["agent_status"]["completed"]
    file_sha = hash_value(version.get("decision_file_sha256"), "previous_decision_file_sha256", allow_none=True)
    if previous_file is not None:
        raw = file_bytes(Path(previous_file), limit=32_000_000)
        supplied = digest(raw)
        bound = (file_sha == supplied) if file_sha is not None else cites(completion, supplied)
        require(encode(decode_json(raw)) == canonical and bound,
                "correction_predecessor", "The original file must match the sealed decision and its recorded delivery.")
        file_sha = supplied
    require(cites(completion, sealed) or file_sha is not None and cites(completion, file_sha),
            "correction_predecessor", "Reopen the predecessor's bound native completion. For an older raw-only receipt, "
            "supply the original file with --previous-decision.")
    return file_sha


def correct_memory_reuse(cp, row, supersedes, decision, raw_sha, observation, receipt_sha, *, previous_file=None):
    hash_value(supersedes, "supersedes")
    packet, native = row["packet"], row["native"]
    require(row["decision"] and "article" not in packet and "review_id" not in packet
            and "article_publication" not in row and "findings" not in row["decision"], "correction_source",
            "Select a sealed ordinary source review.")
    actor = native["actor"]
    launch = native["launch"]
    roles = {path: packet["context_files"][path] for path in ROLE_FILES}
    require(ACTOR.fullmatch(actor) and actor.rsplit("/", 1)[-1] == "knowledge_" + row["token"]
            and launch_binds(launch, actor, row["token"])
            and native["role_reads"] == {"actor": actor, "role_files": roles}
            and observation["agent_name"] == actor and cites(observation["agent_status"]["completed"], raw_sha),
            "correction_delivery", "Bind the exact successor file to the same launched reviewer and frozen role reads.")

    sealed = row["decision_sha256"]
    require(sealed == digest(encode(row["decision"])), "correction_predecessor",
            "Reopen the exact sealed decision before selecting a successor.")
    history = row.get("decision_revisions", [])
    sha = digest(encode(decision))
    if history and sealed == sha and history[-1]["decision_sha256"] == supersedes:
        require(row["decision_file_sha256"] == raw_sha and row["native_completion"] == observation,
                "correction_retry", "Retry the exact recorded successor file and native completion.")
        predecessor_file_sha256(history[-1], actor, previous_file)
        return
    require(supersedes == sealed, "correction_predecessor", "Select the exact current predecessor decision SHA-256.")
    previous_sha = predecessor_file_sha256(row, actor, previous_file)
    require(row["completion"] is None and cp.state.get("git_transaction") is None
            and not any(g["kind"] == "followup" and g.get("linked_source") == packet["source"]
                        for g in cp.state["published_git"]), "correction_source",
            "Select an unfinished ordinary source before its follow-up commit.")
    subject = changed_reuse(row["decision"], decision)
    require(subject["id"] + "/memory" not in row["actions"], "correction_acted",
            "The selected memory reuse already has a recorded action.", subject=subject["id"])
    evidence = rejected_reuse(cp.repo, subject["memory"])
    for other in decision["subjects"]:
        if other["memory"]["decision"] == "reuse":
            read_memory_reuse(cp.repo, other["memory"])

    revision = {key: row[key] for key in ("decision", "decision_sha256", "native_completion", "native_completion_sha256")}
    if previous_sha is not None:
        revision["decision_file_sha256"] = previous_sha
    row.setdefault("decision_revisions", []).append({**revision, "subject": subject["id"], "readback": evidence,
                                                    "successor_sha256": sha, "successor_file_sha256": raw_sha})
    row.update(decision=decision, decision_sha256=sha, decision_file_sha256=raw_sha,
               native_completion=observation, native_completion_sha256=receipt_sha)
    cp.save()
