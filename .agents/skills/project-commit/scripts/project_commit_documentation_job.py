"""Documentation stage jobs: reserve one, record its native launch and its delivered result.

At most one job exists at a time. A reservation that has not launched is replaced when
newer source commits arrive, so the job always works from the newest pending commit. A
running job stays in the checkpoint across invocations; `begin` and `status` report it
until `record-documentation` collects it or `documentation-abandon` drops it. A push
never waits for a job.

The job reads an export of only the committed files its packet names, written with
`git archive` into a private checkpoint directory, and writes only to its staging folder.
"""
import io
import json
from pathlib import Path
import posixpath
import re
import shutil
import subprocess
import sys
import tarfile
import uuid

from project_commit_git import Hold, atomic_bytes, decode_json, digest, encode, file_bytes, load_json, require
import project_commit_documentation as packets
import project_commit_receipts as receipts

ROLE_FILES = ("Roles/documentation-curator/AGENTS.md", "Roles/documentation-curator/ROLE.md")
CONTEXT_FILES = (*ROLE_FILES, "SOUL.md", "CURATOR.md", "Policies/agent-markdown.md")
PREFIX = "documentation"
ACTOR = re.compile(r"/root(?:/[a-z0-9_]+)+")
PROPOSAL_KINDS = ("agent-markdown", "documentation", "tool")
PROPOSAL_ID = re.compile(r"[a-z0-9][a-z0-9-]{0,79}")
EXPORT_LIMIT = 64_000_000
LINT_TOOL = "tools/agent_markdown.py"
RESULT_LIMIT = 4_000_000


def stage(cp):
    return cp.state.setdefault("documentation", {"job": None, "branches": {}, "recorded": [], "proposals": {}})


def job_directory(cp, job):
    require(re.fullmatch(r"documentation-[0-9a-f]{32}", job["directory"]), "checkpoint_corrupt",
            "Unknown documentation workspace.")
    return cp.directory / job["directory"]


def job_view(cp, job):
    directory = job_directory(cp, job)
    return {"token": job["token"], "source": job["source"], "base": job["base"], "branch": job["branch"],
            "state": job["state"], "description": f"{PREFIX}_{job['token']}", "packet_sha256": job["packet_sha256"],
            "packet_file": str(directory / "packet.json"), "export": str(directory / "export"),
            "staging": str(directory / "staging"), "role_files": job["role_files"],
            "lint": {**job["lint"], "file": str(directory / job["lint"]["file"])} if job.get("lint") else None,
            "actor": job["native"]["actor"] if job["native"] else None}


def _export_paths(repo, tree, packet):
    paths = {item["path"] for item in packet["agent_markdown"] if item["status"] != "deleted"}
    paths |= {row["source"] for row in packet["twins"]}
    for row in packet["documentation"]:
        paths.add(row["path"])
        paths.update(row["references"])
    paths.update(CONTEXT_FILES)
    entries = repo.tree_entries(tree, sorted(paths))
    return sorted(p for p, e in entries.items() if e.mode in ("100644", "100755"))


def _twin_packets(repo, tree, source, packet, folder):
    helper = packets._helper(repo.root)
    if helper is None:
        return []
    written = []
    for row in packet["twins"]:
        raw = packets._blob(repo, tree, row["source"], packets.TEXT_LIMIT)
        if raw is None:
            continue
        value = {"format": helper.FORMAT, "source": row["source"], "twin": row["twin"], "commit": source,
                 "source_sha256": digest(raw), "translation_format": helper.TRANSLATION_FORMAT,
                 "sections": [{**s, "literals": helper.literals(s["text"])}
                              for s in helper.sections(raw.decode("utf-8"))]}
        target = folder / (row["twin"] + ".json")
        target.parent.mkdir(parents=True, exist_ok=True)
        atomic_bytes(target, encode(value))
        written.append(row["twin"] + ".json")
    return written


def _lint(repo, source, packet):
    """Run the density lint on the committed bytes of changed agent Markdown; None when there is none.

    The lint runs in its own process, reads only the source commit and writes nothing.
    A lint failure is reported in the result and does not stop the job.
    """
    paths = [item["path"] for item in packet["agent_markdown"] if item["status"] != "deleted"]
    if not paths:
        return None
    tool = Path(repo.root) / LINT_TOOL
    if not tool.is_file() or tool.is_symlink():
        return {"state": "tool_unavailable", "tool": LINT_TOOL, "paths": paths}
    try:
        done = subprocess.run([sys.executable, "-B", str(tool), "--project-root", str(repo.root), "lint",
                               "--commit", source, "--budgets", packet["settings"]["density_budgets"], *paths],
                              capture_output=True, timeout=300)
        report = json.loads(done.stdout)
    except (subprocess.TimeoutExpired, ValueError, UnicodeError):
        report = None
    if not isinstance(report, dict) or "state" not in report:
        return {"state": "held", "code": "lint_output", "tool": LINT_TOOL, "paths": paths}
    return report


def lint_summary(report, file):
    if report is None:
        return None
    return {"state": report["state"], "file": file, "sha256": digest(encode(report)),
            **{k: report[k] for k in ("over_budget", "without_budget", "tokenizer", "code") if k in report}}


def reserve(cp, branch, source, base, result):
    repo = cp.repo
    token = uuid.uuid4().hex
    name = f"documentation-{token}"
    directory = cp.directory / name
    directory.mkdir(mode=0o700)
    try:
        packet = result["packet"]
        tree = repo.commit_info(source)["tree"]
        paths = _export_paths(repo, tree, packet)
        export = directory / "export"
        export.mkdir(mode=0o700)
        if paths:
            archive = repo.git("archive", "--format=tar", source, "--", *paths)
            require(len(archive) <= EXPORT_LIMIT, "documentation_export", "The job export exceeds its bound.")
            with tarfile.open(fileobj=io.BytesIO(archive)) as tar:
                tar.extractall(export, filter="data")
        (directory / "staging").mkdir(mode=0o700)
        twin_inputs = _twin_packets(repo, tree, source, packet, directory / "twin-packets")
        atomic_bytes(directory / "packet.json", encode(packet))
        role_files = {p: digest(packets._blob(repo, tree, p, packets.TEXT_LIMIT)) for p in ROLE_FILES}
        require(all(role_files.values()), "documentation_role", "The committed documentation-curator role pair is missing.")
        report = _lint(repo, source, packet)
        if report is not None:
            atomic_bytes(directory / "lint.json", encode(report))
    except BaseException:
        shutil.rmtree(directory, ignore_errors=True)
        raise
    job = {"token": token, "branch": branch, "worktree": cp.worktree_key, "source": source, "base": base,
           "packet": packet, "packet_sha256": result["packet_sha256"], "directory": name,
           "export_paths": paths, "twin_packets": twin_inputs, "role_files": role_files,
           "lint": lint_summary(report, "lint.json"), "state": "reserved", "native": None}
    stage(cp)["job"] = job
    cp.save()
    return job


def discard(cp, job):
    shutil.rmtree(job_directory(cp, job), ignore_errors=True)
    stage(cp)["job"] = None


def next_documentation(cp, source=None):
    repo = cp.repo
    cp.run_binding()
    branch, head = repo.head()
    state = stage(cp)
    target = head if source is None else repo.oid(source)
    require(repo.ancestor(target, head), "documentation_source", "Select a commit on the current branch.", source=target)
    job = state["job"]
    if job and job["state"] == "running":
        return {"status": "documentation_running", **job_view(cp, job)}
    if job and job["state"] == "reserved":
        if (job["branch"], job["source"]) == (branch, target):
            return {"status": "documentation_reserved", **job_view(cp, job)}
        discard(cp, job)
    marker = state["branches"].get(branch, {}).get("processed")
    if marker == target:
        cp.save()
        return {"status": "no_documentation_needed", "source": target, "processed": marker}
    base = marker if marker and repo.ancestor(marker, target) else None
    result = packets.build_packet(repo, target, base)
    if result["packet"]["class"] != "work":
        state["branches"][branch] = {"processed": target, "class": result["packet"]["class"],
                                     "packet_sha256": result["packet_sha256"]}
        cp.save()
        return {"status": "documentation_not_needed", "source": target, "base": base,
                "class": result["packet"]["class"], "packet_sha256": result["packet_sha256"], "model_calls": 0}
    job = reserve(cp, branch, target, base, result)
    return {"status": "documentation_reserved", **job_view(cp, job)}


def lease(cp, source, token):
    job = stage(cp)["job"]
    require(job is not None and job["source"] == source and job["token"] == token,
            "documentation_lease", "The supplied source and token do not select the current documentation job.")
    require(job["worktree"] == cp.worktree_key and job["branch"] == cp.repo.head()[0], "documentation_lease",
            "Use the documentation job from its own worktree and branch.")
    return job


def native_launch(args, prefix, role_files):
    """The actual launch named `<prefix>_<token>` that inherits settings, with its reads of both role files."""
    from project_commit_flow import native_value

    launch = load_json(Path(args.receipt))
    if "runtime" in launch:
        actor = receipts.launch_actor(launch, args.token, prefix=prefix)
        receipts.launch_inherits_settings(launch)
    else:
        launch = native_value(launch, "collaboration.spawn_agent")
        actor = launch["result"].get("task_name")
    name = f"{prefix}_{args.token}"
    require(isinstance(actor, str) and ACTOR.fullmatch(actor) and actor.rsplit("/", 1)[-1] == name,
            "native_receipt", "The actual launch must use the reserved task name.", expected_name=name)
    reads = load_json(Path(args.role_reads))
    require(reads == {"actor": actor, "role_files": role_files}, "role_reads",
            "Record the actual reads of both committed role files.")
    return {"actor": actor, "launch": launch, "role_reads": reads}


def native_completion(native, receipt_file, running_code):
    """The observed completion of a recorded launch, and the completion record."""
    from project_commit_flow import native_value, same_runtime

    completed = load_json(Path(receipt_file))
    actor = native["actor"]
    same_runtime(native["launch"], completed)
    if "runtime" in completed:
        observed = [receipts.completion_observation(completed, native["launch"], actor)]
    else:
        completed = native_value(completed, "collaboration.list_agents")
        agents = completed["result"].get("agents")
        observed = [a for a in agents if a.get("agent_name") == actor] if isinstance(agents, list) else []
    require(len(observed) == 1 and isinstance(observed[0].get("agent_status"), dict)
            and "completed" in observed[0]["agent_status"], running_code,
            "The launched agent has no observed native completion.")
    return observed[0], completed


def delivered(observed, raw, value, unbound_code):
    """Require the final native text to cite the delivered file's SHA-256 or its canonical one."""
    sha, raw_sha = digest(encode(value)), digest(raw)
    final = observed["agent_status"]["completed"]
    require(isinstance(final, str) and (sha in final or raw_sha in final), unbound_code,
            "The actual native completion must cite the exact delivered result SHA-256.")
    return sha, raw_sha


def documentation_start(cp, args):
    job = lease(cp, args.source, args.token)
    observed = native_launch(args, PREFIX, job["role_files"])
    require(job["native"] in (None, observed), "documentation_assigned",
            "The job already has a different actual native receipt.")
    job.update(native=observed, state="running")
    cp.save()
    return {"status": "documentation_running", **job_view(cp, job)}


def documentation_abandon(cp, args):
    """Drop the current job and accept nothing from it.

    Use when the job's agent is gone: its session ended, or the host reports that it
    stopped without a result. The processed marker stays, so the next
    `next-documentation` reserves the same range again. The dropped token can record
    nothing, so a late result from the old agent is ignored.
    """
    job = lease(cp, args.source, args.token)
    actor = job["native"]["actor"] if job["native"] else None
    stage(cp).setdefault("abandoned", []).append(
        {"token": job["token"], "source": job["source"], "base": job["base"], "branch": job["branch"],
         "state": job["state"], "actor": actor, "packet_sha256": job["packet_sha256"]})
    discard(cp, job)
    cp.save()
    return {"status": "documentation_abandoned", "source": job["source"], "token": job["token"],
            "previous_state": job["state"], "actor": actor}


def staged_bytes(staging, relative, expected):
    require(isinstance(relative, str) and relative and not relative.startswith("/")
            and ".." not in relative.split("/") and posixpath.normpath(relative) == relative,
            "documentation_result", "A result file must be a plain path inside the staging folder.", path=relative)
    path = staging / relative
    require(not any(p.is_symlink() for p in (path, *path.parents) if staging in (p, *p.parents)),
            "documentation_result", "A result file must not traverse a link.", path=relative)
    raw = file_bytes(path, limit=RESULT_LIMIT)
    require(digest(raw) == expected, "documentation_result", "A staged result file differs from its declared SHA-256.",
            path=relative)
    return raw


def result_shape(job, result, staging):
    require(isinstance(result, dict) and set(result) <= {"source", "packet_sha256", "actor", "twins", "proposals", "lint",
                                                          "notes"}
            and {"source", "packet_sha256", "actor", "twins", "proposals"} <= set(result),
            "documentation_result", "The result has missing or unknown fields.")
    require(result["source"] == job["source"] and result["packet_sha256"] == job["packet_sha256"]
            and result["actor"] == job["native"]["actor"], "documentation_mismatch",
            "The result differs from the assigned actor or frozen packet.")
    expected = {row["source"] for row in job["packet"]["twins"]}
    twins = result["twins"]
    require(isinstance(twins, list) and all(isinstance(t, dict) and set(t) == {"source", "translation", "sha256"}
                                            for t in twins), "documentation_result", "Each twin names source, translation and sha256.")
    require(len({t["source"] for t in twins}) == len(twins) and {t["source"] for t in twins} <= expected,
            "documentation_result", "Twins must be distinct packet twin sources.")
    proposals = result["proposals"]
    require(isinstance(proposals, list) and all(
        isinstance(p, dict) and set(p) == {"id", "kind", "paths", "summary", "file", "sha256"}
        and isinstance(p["id"], str) and PROPOSAL_ID.fullmatch(p["id"]) and p["kind"] in PROPOSAL_KINDS
        and isinstance(p["paths"], list) and p["paths"] and all(isinstance(x, str) and x for x in p["paths"])
        and isinstance(p["summary"], str) and 0 < len(p["summary"]) <= 2000 for p in proposals),
        "documentation_result", "Each proposal names id, kind, paths, summary, file and sha256.")
    require(len({p["id"] for p in proposals}) == len(proposals), "documentation_result", "Proposal IDs must be distinct.")
    for item in [*twins, *proposals]:
        staged_bytes(staging, item.get("translation", item.get("file")), item["sha256"])


def record_documentation(cp, args):
    job = lease(cp, args.source, args.token)
    require(job["native"], "documentation_unstarted", "Record the actual native launch and role reads first.")
    actor = job["native"]["actor"]
    observation, completed = native_completion(job["native"], args.receipt, "documentation_running")
    observed = [observation]
    raw = file_bytes(Path(args.result), limit=RESULT_LIMIT)
    try:
        result = decode_json(raw)
    except (ValueError, UnicodeError) as exc:
        raise Hold("documentation_result", "The delivered result must be strict JSON.") from exc
    staging = job_directory(cp, job) / "staging"
    result_shape(job, result, staging)
    sha, raw_sha = delivered(observed[0], raw, result, "documentation_delivery_unbound")
    state = stage(cp)
    recorded = {**job, "state": "recorded", "result": result, "result_sha256": sha, "result_file_sha256": raw_sha,
                "native_completion": observed[0], "native_completion_sha256": digest(encode(completed)),
                "followup": None}
    state["recorded"].append(recorded)
    for proposal in result["proposals"]:
        state["proposals"][f"{job['token']}:{proposal['id']}"] = {
            "state": "open", "source": job["source"], "kind": proposal["kind"], "paths": proposal["paths"],
            "summary": proposal["summary"], "file": str(staging / proposal["file"]), "sha256": proposal["sha256"]}
    state["branches"][job["branch"]] = {"processed": job["source"], "class": "work", "packet_sha256": job["packet_sha256"]}
    state["job"] = None
    cp.save()
    return {"status": "documentation_recorded", "source": job["source"], "actor": actor, "result_sha256": sha,
            "result_file_sha256": raw_sha, "twins": [t["source"] for t in result["twins"]], "proposals": sorted(
                k for k in state["proposals"] if k.startswith(job["token"] + ":"))}


def status(cp):
    """Report the stage for `begin` and `status`; None when the stage has never run here."""
    from project_commit_documentation_followup import approved_view, proposals_view
    from project_commit_documentation_rules import status_view as rules_view

    state = cp.state.get("documentation")
    if state is None:
        return None
    branch = cp.repo.head()[0]
    job = state["job"]
    latest = job or (state["recorded"][-1] if state["recorded"] else None)
    return {"job": job_view(cp, job) if job else None,
            "lint": latest.get("lint") if latest else None,
            "processed": state["branches"].get(branch, {}).get("processed"),
            "followups_pending": [r["source"] for r in state["recorded"]
                                  if r["followup"] is None and r["result"]["twins"]],
            "open_proposals": proposals_view(state), "approved_proposals": approved_view(cp.repo, state),
            "rule_checks": rules_view(state)}
