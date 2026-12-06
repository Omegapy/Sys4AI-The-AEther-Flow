"""Join exact, independently accepted research and delivery to local Git review."""
from __future__ import annotations

import json
from pathlib import Path
import re
import subprocess
import sys

from project_commit_git import (
    Hold, SHA256, decode_json, digest, encode, file_bytes, load_json, path_name, require, safe_file,
)


ARTICLE_SCHEMA = {"schema_version", "project_id", "article_id", "task", "delivery", "primary_sources"}
SEPARATE_SCIENCE = {"scientific_task", "editorial_equivalence"}
EDITORIAL_SCHEMA = {"schema_version", "kind", "article_id", "scientific_task", "scientific_acceptance",
                    "reviewer_assignment", "predecessor", "decision", "reason", "changes", "primary_sources"}
ARTICLE_ID = re.compile(r"[a-z0-9][a-z0-9-]{0,79}")
VERSIONED_DELIVERY_FILE = re.compile(rf"delivery-{ARTICLE_ID.pattern}\.json")
TASK_PATH = re.compile(r"Tasks/Task-[^/]+/task\.json")
KEEP_ROLES = {"source", "include", "bibliography", "figure", "data", "code"}
MAX_INPUT = 32_000_000
RESEARCH_EDITION_PATH = re.compile(r"Research/Problems/[a-z0-9-]+(?:/migration-v2)?")
TASK_FIELDS = ("task", "scientific_task")
TASK_RESPONSE_FIELDS = {"revision", "status", "response_count", "last_response", "updated_at", "current_summary", "next_step"}
TASK_FINISH_FIELDS = {"event_id", "actor", "execution_id", "generation", "kind", "data"}


def reference_path(ref):
    require(isinstance(ref, dict) and set(ref) == {"path", "sha256"}
            and isinstance(ref["sha256"], str) and SHA256.fullmatch(ref["sha256"]),
            "article_reference", "Select an exact article or owner record path and SHA-256.")
    return path_name(ref["path"])


def read_reference(repo, ref):
    path = reference_path(ref)
    raw = file_bytes(safe_file(repo.root, path), optional=True, limit=MAX_INPUT)
    require(raw is not None and digest(raw) == ref["sha256"],
            "article_stale", "The accepted article or its selected evidence is missing or changed.", path=path)
    return raw


def read_record(repo, ref):
    value = decode_json(read_reference(repo, ref))
    require(isinstance(value, dict), "article_reference", "The selected owner record must be a JSON object.",
            path=ref["path"])
    return value


def task_fingerprint(task, event_count, verification_count):
    orchestration = task["orchestration"]
    retained = {key: value for key, value in task.items() if key not in TASK_RESPONSE_FIELDS}
    retained["orchestration"] = {key: value for key, value in orchestration.items() if key != "stage"}
    retained["orchestration"].update(events=orchestration["events"][:event_count],
                                     verifications=orchestration["verifications"][:verification_count])
    return digest(encode(retained))


def delivered_finish(orchestration, revision):
    events, verifications = orchestration["events"], orchestration["verifications"]
    if not events or not verifications:
        return False
    event, verification = events[-1], verifications[-1]
    if (not isinstance(event, dict) or set(event) != TASK_FINISH_FIELDS | {"revision", "sha256"}
        or not isinstance(verification, dict)):
        return False
    payload = {key: event[key] for key in TASK_FINISH_FIELDS}
    encoded = json.dumps(payload, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False).encode()
    return (event["kind"] == "execution.finish" and event["actor"] == orchestration["writer"]
            and event["execution_id"] == orchestration["execution_id"] and event["generation"] == orchestration["generation"]
            and event["revision"] == revision and event["sha256"] == digest(encoded)
            and isinstance(event["event_id"], str) and bool(event["event_id"])
            and all(previous.get("event_id") != event["event_id"] for previous in events[:-1])
            and event["data"] == verification and set(verification) == {"outcome", "criteria", "inspection"}
            and verification["outcome"] == "delivered" and bool(verification["criteria"]) and bool(verification["inspection"]))


def freeze_task_origins(repo, handoff):
    """Remember only the exact Task state needed to prove its ordinary closeout."""
    origins = {}
    for key in TASK_FIELDS:
        if key not in handoff:
            continue
        ref = handoff[key]
        task = read_record(repo, ref)
        orchestration = task.get("orchestration", {})
        stage = orchestration.get("stage")
        if (task.get("schema_version") != 2 or task.get("status") != "open" or stage not in {"active", "finished"}
            or not isinstance(task.get("task_id"), str) or type(task.get("revision")) is not int
            or type(task.get("response_count")) is not int
            or not all(isinstance(orchestration.get(name), list) for name in ("events", "verifications"))):
            continue
        manager = orchestration.get("assignments", {}).get(orchestration.get("manager_id"), {})
        if (not manager.get("native_receipt") or not manager.get("role_reads") or not manager.get("native_id")
            or manager.get("native_id") != orchestration.get("writer") or manager.get("function") != "manager"
            or manager.get("generation") != orchestration.get("generation") or manager.get("state") not in {"active", "completed"}):
            continue
        if stage == "finished" and not delivered_finish(orchestration, task["revision"]):
            continue
        events = len(orchestration["events"])
        verifications = len(orchestration["verifications"])
        origins[ref["path"]] = {"sha256": ref["sha256"], "revision": task["revision"],
                                 "response_count": task["response_count"], "stage": stage,
                                 "events": events, "verifications": verifications,
                                 "fingerprint": task_fingerprint(task, events, verifications)}
    return origins


def matches_task_closeout(task, origin):
    orchestration = task.get("orchestration", {})
    status = task.get("status")
    if (not isinstance(orchestration, dict) or orchestration.get("stage") != "finished"
        or status not in {"open", "completed"}
        or not all(isinstance(orchestration.get(key), list) for key in ("events", "verifications"))):
        return False
    transitions = int(origin["stage"] == "active")
    finish_revision = origin["revision"] + transitions
    steps = transitions + int(status == "completed")
    response = task.get("last_response") or {}
    return (steps > 0 and task.get("revision") == origin["revision"] + steps
            and task.get("response_count") == origin["response_count"] + steps
            and isinstance(response, dict)
            and response.get("sequence") == task["response_count"] and response.get("created_at") == task.get("updated_at")
            and isinstance(response.get("path"), str) and response["path"].startswith("responses/Task-Response-")
            and (status != "completed" or task.get("next_step") is None)
            and len(orchestration["events"]) == origin["events"] + transitions
            and len(orchestration["verifications"]) == origin["verifications"] + transitions
            and task_fingerprint(task, origin["events"], origin["verifications"]) == origin["fingerprint"]
            and delivered_finish(orchestration, finish_revision))


def read_article_task(repo, ref, origins):
    path = reference_path(ref)
    require(TASK_PATH.fullmatch(path), "article_acceptance_owner", "Select an exact canonical Task.")
    origin = (origins or {}).get(path)
    if not origin or origin.get("sha256") != ref["sha256"]:
        return read_record(repo, ref)
    raw = file_bytes(safe_file(repo.root, path), optional=True, limit=MAX_INPUT)
    try:
        value = decode_json(raw) if raw is not None else None
    except (UnicodeError, ValueError) as exc:
        raise Hold("article_stale", "The selected canonical Task can no longer be read exactly.", path=path) from exc
    require(isinstance(value, dict) and (digest(raw) == ref["sha256"] or matches_task_closeout(value, origin)),
            "article_stale", "The selected canonical Task has no exact accepted closeout continuation.", path=path)
    return value


def only_document(documents, identity, name):
    selected = [doc for doc in documents if doc.get(name) == identity] if isinstance(documents, list) else []
    require(len(selected) == 1, "article_delivery", "Select one exact article in the accepted delivery.")
    return selected[0]


def committed_files(repo, scope, refs, *, metadata):
    files = {}
    for ref in refs:
        raw = read_reference(repo, ref)
        require(ref["path"].startswith(scope), "article_source_scope",
                "Article source selection cannot contain non-article inputs.", path=ref["path"])
        if ref in metadata:
            require(not any(marker in raw for marker in (b"MEMORY/", b".sys4ai/memory/", b"urn:sys4ai:memory:")),
                    "article_private_evidence", "Retain local memory and its link metadata outside committed evidence.",
                    path=ref["path"])
        require(files.setdefault(ref["path"], ref) == ref, "article_source_scope",
                "The same path selects different accepted versions.", path=ref["path"])
    return [files[p] for p in sorted(files)]


def primary_references(repo, handoff, scope):
    primary = handoff["primary_sources"]
    require(isinstance(primary, list) and 0 < len(primary) <= 100,
            "article_primary_scope", "Select exact accepted primary evidence within this article.")
    for ref in primary:
        read_reference(repo, ref)
        require(ref["path"].startswith(scope), "article_primary_scope", "The primary evidence is outside this article.",
                path=ref["path"])
    require(len({ref["path"] for ref in primary}) == len(primary), "article_primary_scope",
            "Select each primary path exactly once.")
    return primary


def accepted_edition(cp, handoff, research, *, reopen_delivery, origins):
    """Read a published v3 research edition through its installed owners."""
    repo, identity = cp.repo, handoff["article_id"]
    research_ref = handoff["delivery"]
    root = research.get("root")
    require(isinstance(root, str) and RESEARCH_EDITION_PATH.fullmatch(root)
            and research_ref["path"] == root + "/research-manifest-v3.json",
            "article_acceptance_route", "Select the current published native research-article manifest.")
    scope = root + "/"
    document = only_document(research.get("documents"), identity, "document_id")
    require(document.get("channel") == "accepted_result" and isinstance(document.get("edition"), dict),
            "article_scientific_acceptance", "The research edition must carry an accepted scoped scientific result.")
    published = read_record(repo, document["edition"])
    require(published.get("work_id") == identity and published.get("kind") == "published_edition"
            and published.get("owner") == research.get("owner", {}).get("binding"),
            "article_delivery_acceptance", "The current edition does not match the published research result.")
    task = read_article_task(repo, handoff["task"], origins)
    task_path = handoff["task"]["path"]
    require(TASK_PATH.fullmatch(task_path) and published["owner"]["task_path"] == task_path
            and task.get("schema_version") == 2,
            "article_acceptance_owner", "The research edition must bind the exact canonical delivery Task.")
    accepted = read_record(repo, published["accepted_edition"])
    approval_ref = accepted["internal_acceptance"]
    approval = read_record(repo, approval_ref)
    require(accepted["work_id"] == identity and accepted["edition_id"] == published["edition_id"]
            and approval["manager"]["task_path"] == task_path
            and approval["manager"]["actor"] != published["owner"]["actor"],
            "article_acceptance_owner", "Independent scientific/edition acceptance and delivery provenance are required.")
    composition = read_record(repo, document["composition"])
    require(composition.get("document_id") == identity and composition.get("entrypoint") == document["entrypoint"],
            "article_delivery", "The accepted native composition differs from the selected research document.")
    sources = [document["entrypoint"]]
    for key in ("includes", "bibliography", "figures", "templates", "data"):
        sources.extend(ref for ref in composition[key] if ref["path"].startswith(scope))
    primary = primary_references(repo, handoff, scope)
    require(all(ref in [*sources, research["results"]] for ref in primary),
            "article_primary_scope", "Select primary evidence from the exact accepted edition or its result register.")
    helper = repo.root / "tools/physics"
    safe_file(repo.root, "tools/physics/edition_records.py")
    try:
        process = subprocess.run(
            [sys.executable, "-B", str(safe_file(repo.root, "tools/physics/validate_research.py")), research_ref["path"]],
            cwd=repo.root, capture_output=True, timeout=180) if reopen_delivery else None
        observation = decode_json(process.stdout) if process else {}
    except (subprocess.TimeoutExpired, UnicodeError, ValueError) as exc:
        raise Hold("article_edition_unavailable", "The native research edition owner returned no current result.") from exc
    if process:
        require(process.returncode == 0 and observation.get("status") == "valid_source_linked_records"
                and observation.get("schema_version") == 3,
                "article_edition_stale", "The installed owner could not verify current native edition delivery.",
                owner_code=observation.get("code"))
        register = read_record(repo, research["results"])
        expected = {row["result_id"] for row in register["results"] if row["document_id"] == identity}
        checked = {row["result_id"] for row in observation["results"] if row["result_id"] in expected
                   and row["statuses"]["scientific_review"]["state"] == "checked_within_stated_scope"
                   and row["statuses"]["scientific_review"]["independence"] == "supported"
                   and row["lifecycle"]["state"] == "current" and row["build_observation"] == "current"}
        require(expected and expected == checked, "article_scientific_acceptance",
                "The current edition lacks the separately supported scientific acceptance for its selected results.")
    # Use the delivery owner's bounded, exact installed-parts reader. The native
    # validator above checks the whole publication and its separate review gates.
    script = Path(__file__).with_name("project_commit_article_edition.py")
    try:
        parts = subprocess.run([sys.executable, "-B", str(script), str(helper),
                                json.dumps(document["edition"]), json.dumps(published["accepted_edition"])],
                               cwd=repo.root, capture_output=True, timeout=30)
        observed = decode_json(parts.stdout)
    except (subprocess.TimeoutExpired, UnicodeError, ValueError) as exc:
        raise Hold("article_edition_parts", "The current installed edition parts could not be read.") from exc
    require(parts.returncode == 0 and observed.get("status") == "current" and observed.get("pdfs"),
            "article_edition_parts", "The current installed edition parts could not be verified.",
            owner_code=observed.get("code"))
    artifacts = observed["pdfs"]
    metadata = [research_ref, research["results"], document["composition"], document["edition"], *document["correspondence"]]
    committed = committed_files(repo, scope, [*sources, *primary, *artifacts,
                                              *(ref for ref in metadata if ref["path"].startswith(scope))],
                                metadata=metadata)
    read_article_task(repo, handoff["task"], origins)
    for ref in (research_ref, published["accepted_edition"], approval_ref, *committed):
        read_reference(repo, ref)
    version = digest(encode({"article_id": identity, "editable": sources, "artifacts": artifacts}))
    return {"article_id": identity, "version": version, "handoff": handoff, "scope": scope,
            "files": committed, "primary_sources": primary, "scientific_acceptance": approval_ref,
            "native_delivery": {"document_id": identity, "manifest": accepted["manifest"],
                                "record": document["edition"], "pdf": artifacts[0]}}


def validate_native_delivery(repo, binding, native):
    """Invoke the installed delivery owner using its fixed read-only route."""
    script = safe_file(repo.root, "tools/physics/validate_delivery.py")
    args = [sys.executable, "-B", str(script), native["manifest"]["path"], "--binding-json",
            json.dumps(binding), "--checkpoint", "final_delivery", "--record", native["record"]["path"]]
    try:
        result = subprocess.run(args, cwd=repo.root, capture_output=True, timeout=180)
        observed = decode_json(result.stdout)
    except (subprocess.TimeoutExpired, UnicodeError, ValueError) as exc:
        raise Hold("article_delivery_unavailable", "The installed final-delivery owner returned no current result.") from exc
    require(result.returncode == 0 and isinstance(observed, dict)
            and observed.get("status") == "current" and observed.get("checkpoint") == "final_delivery"
            and isinstance(observed.get("record"), dict)
            and all(observed["record"].get(k) == v for k, v in native["record"].items()),
            "article_delivery_stale", "The installed owner could not confirm this exact final delivery.",
            owner_code=observed.get("code") if isinstance(observed, dict) else None)


def task_manager(orchestration, *, current):
    manager = orchestration.get("assignments", {}).get(orchestration.get("manager_id"), {})
    require(orchestration.get("stage") in {"active", "finished"} and manager.get("function") == "manager"
            and manager.get("role_reads") and manager.get("state") in {"active", "completed"}
            and manager.get("generation") == orchestration.get("generation")
            and (not current or manager.get("native_receipt") and manager.get("native_id") == orchestration.get("writer")),
            "article_acceptance_owner", "Select a Task with an attributable scientific or delivery manager.")
    return manager["native_id"]


def owner_events(orchestration, actor, kind):
    return [event.get("data") for event in orchestration.get("events", [])
            if event.get("kind") == kind and event.get("actor") == actor
            and event.get("execution_id") == orchestration.get("execution_id")
            and event.get("generation") == orchestration.get("generation")]


def verified_results(orchestration, *, current):
    subtasks = orchestration.get("subtasks", {})
    results = orchestration.get("results", {})
    if not current:
        verified_ids = {row.get("result_id") for subtask in subtasks.values() for row in subtask.get("verified", [])}
        return [result for identifier, result in results.items() if identifier in verified_ids]
    manager = orchestration["writer"]
    recorded = owner_events(orchestration, manager, "result.record")
    checked = owner_events(orchestration, manager, "subtask.verify")
    assignments = orchestration.get("assignments", {})
    for_subtask = {}
    for result in recorded:
        assignment = assignments.get(result.get("assignment_id"), {})
        sid = assignment.get("subtask_id")
        subtask = subtasks.get(sid, {})
        if subtask and result.get("baseline") == subtask.get("digest") and result.get("round") == subtask.get("round"):
            for_subtask[sid] = (result, assignment)
    verified = []
    for sid, subtask in subtasks.items():
        if sid not in for_subtask or not subtask.get("verified"):
            continue
        result, assignment = for_subtask[sid]
        check = subtask["verified"][-1]
        if (check in checked and check.get("subtask_id") == sid and check.get("baseline") == subtask["digest"]
            and check.get("round") == subtask["round"] and check.get("result_id") == result.get("result_id")
            and results.get(check["result_id"]) == result
            and assignment.get("native_id") and assignment.get("native_receipt") and assignment.get("role_reads")
            and assignment.get("state") in {"active", "completed"}
            and assignment.get("generation") == orchestration.get("generation")):
            verified.append(result)
    return verified


def scientific_claim(orchestration, identifier, primary, *, delivery_assignment, current):
    manager = task_manager(orchestration, current=current)
    require(isinstance(identifier, str), "article_scientific_acceptance", "Select the exact scientific acceptance.")
    scientific = orchestration.get("acceptances", {}).get(identifier, {})
    require(scientific.get("acceptance_id") == identifier
            and scientific.get("inspection") and owner_events(orchestration, manager, "acceptance.record").count(scientific) == 1
            and scientific.get("synthesis_id") in orchestration.get("syntheses", {}),
            "article_scientific_acceptance", "A current attributable scientific acceptance is required.")
    science_results = [result for result in verified_results(orchestration, current=current)
                       if result.get("acceptance_id") == identifier and result.get("assignment_id") != delivery_assignment]
    evidence = [ref for result in science_results for ref in result.get("changes", [])]
    require(science_results and all(ref in evidence for ref in primary),
            "article_scientific_acceptance", "The selected primary evidence does not match the verified scientific result.")
    assignments = orchestration.get("assignments", {})
    producers = {assignments.get(row["assignment_id"], {}).get("native_id") for row in science_results}
    return evidence, producers | {manager}


def delivery_results(orchestration, binding, receipt, receipt_ref, *, current):
    manager = task_manager(orchestration, current=current)
    build = orchestration.get("assignments", {}).get(binding["assignment"], {})
    require(binding["execution"] == orchestration.get("execution_id")
            and binding["generation"] == orchestration.get("generation")
            and build.get("native_id") == binding["actor"] and build.get("role_reads")
            and build.get("generation") == binding["generation"] and manager != binding["actor"]
            and build.get("state") in {"active", "completed"} and (not current or build.get("native_receipt")),
            "article_acceptance_owner", "The selected Task does not own the delivered execution.")
    results = verified_results(orchestration, current=current)
    delivered = [result for result in results if result.get("assignment_id") == binding["assignment"]
                 and receipt_ref in result.get("changes", []) and receipt["pdf"] in result["changes"]]
    require(len(delivered) == 1, "article_delivery_acceptance",
            "The confirmed delivery owner did not verify this exact receipt and delivered artifact.")
    return results


def in_writes(path, writes):
    return any(path == grant or path.startswith(grant.rstrip("/") + "/") for grant in writes)


def editorial_review(repo, handoff, orchestration, current_results, authors, science, extra, evidence, scope):
    ref = handoff["editorial_equivalence"]
    equivalence = read_record(repo, ref)
    primary = handoff["primary_sources"]
    code = "article_editorial_equivalence"
    require(set(equivalence) == EDITORIAL_SCHEMA and type(equivalence["schema_version"]) is int
            and equivalence["schema_version"] == 1 and equivalence["kind"] == "article_editorial_equivalence"
            and equivalence["article_id"] == handoff["article_id"] and equivalence["decision"] == "science_preserved"
            and isinstance(equivalence["reason"], str) and equivalence["reason"].strip()
            and equivalence["scientific_task"] == handoff["scientific_task"]
            and equivalence["scientific_acceptance"] == science
            and equivalence["primary_sources"] == primary and isinstance(equivalence["reviewer_assignment"], str),
            code, "Select the exact independent review of unchanged science and its primary evidence.")
    changes = equivalence["changes"]
    require(isinstance(changes, list) and len(changes) == len(extra) and all(
        isinstance(change, dict) and set(change) == {"before", "after"}
        and isinstance(change["before"], dict) and set(change["before"]) == {"path", "sha256"}
        and change["before"] in evidence and change["before"] not in primary
        and change["before"]["path"].startswith(scope)
        and isinstance(change["after"], dict) and isinstance(change["after"].get("path"), str)
        and extra.get(change["after"]["path"], {}).get("source") == change["after"] for change in changes
    ), code, "The review must cover every changed scientific input and only those inputs.")
    predecessor = repo.oid(equivalence["predecessor"])
    _, head = repo.head()
    require(repo.ancestor(predecessor, head), code, "The reviewed previous source must be in the current article history.")
    paths = [change["before"]["path"] for change in changes]
    require(len(set(paths)) == len(changes) and set(extra) == {change["after"]["path"] for change in changes},
            code, "Match each old and new source exactly once.")
    old_files = repo.tree_entries(predecessor, paths)
    for change in changes:
        before, after = change["before"], change["after"]
        dependency = extra[after["path"]]
        logical = path_name(dependency.get("logical_path"))
        old = old_files.get(before["path"])
        require(before["path"].endswith("/" + logical) and after["path"].endswith("/" + logical)
                and old and old.mode in {"100644", "100755"} and digest(repo.blob(old, limit=MAX_INPUT)) == before["sha256"],
                code, "The review must bind the committed predecessor and the current manuscript source role.")
    reviewer_id = equivalence["reviewer_assignment"]
    reviewer = orchestration.get("assignments", {}).get(reviewer_id, {})
    writes = reviewer.get("fit", {}).get("writes", [])
    source_paths = [*extra, *paths, *(source["path"] for source in primary)]
    require(reviewer.get("native_id") and reviewer["native_id"] not in authors
            and reviewer.get("native_receipt") and reviewer.get("role_reads")
            and reviewer.get("generation") == orchestration.get("generation")
            and reviewer.get("state") in {"active", "completed"}
            and in_writes(ref["path"], writes) and not any(in_writes(path, writes) for path in source_paths)
            and sum(result.get("assignment_id") == reviewer_id and ref in result.get("changes", [])
                    for result in current_results) == 1,
            code, "The independently assigned reviewer must verify the exact report within its granted scope.")


def verify_separate_science(repo, handoff, receipt, declaration, orchestration, current_results, scope, origins):
    science_ref = handoff["scientific_task"]
    science_task = read_article_task(repo, science_ref, origins)
    require(TASK_PATH.fullmatch(science_ref["path"]) and science_ref["path"] != handoff["task"]["path"]
            and science_task.get("schema_version") == 2,
            "article_acceptance_owner", "Select the separate exact canonical scientific Task.")
    science = receipt["scientific_acceptance"]
    evidence, authors = scientific_claim(science_task.get("orchestration", {}), science, handoff["primary_sources"],
                                         delivery_assignment=None, current=True)
    builder = receipt["binding"]["actor"]
    require(builder not in authors, "article_acceptance_owner",
            "The current delivery builder must be independent of the retained scientific result.")
    composition = read_record(repo, receipt["composition"])
    require(composition.get("entrypoint") == receipt["entrypoint"], "article_delivery",
            "The final composition must select the exact manuscript entrypoint.")
    dependencies = declaration["dependencies"]
    require(any(dep["source"] == receipt["entrypoint"] and dep["role"] == "source"
                and dep.get("logical_path") == declaration["entrypoint"] for dep in dependencies),
            "article_delivery", "The accepted dependency closure must bind the exact manuscript entrypoint.")
    changed = {}
    for dependency in dependencies:
        role, source = dependency["role"], dependency["source"]
        if role not in KEEP_ROLES:
            continue
        require(dependency.get("non_secret") is True and source["path"].startswith(scope),
                "article_source_scope", "Every scientific input must be a permitted article source.", path=source["path"])
        # The native source composition separately identifies and validates its generated label inventory.
        if role == "data" and dependency.get("logical_path") == "labels.json" and composition.get("label_inventory") == source:
            continue
        if source not in evidence:
            changed[source["path"]] = dependency
    require(bool(changed) == ("editorial_equivalence" in handoff),
            "article_editorial_equivalence", "An exact review is required for a changed scientific input.")
    if changed:
        editorial_review(repo, handoff, orchestration, current_results, authors | {builder, orchestration["writer"]},
                         science, changed, evidence, scope)



def verified_result_inspection(orchestration, result):
    assignment = orchestration["assignments"][result["assignment_id"]]
    checked = orchestration["subtasks"][assignment["subtask_id"]]["verified"][-1]
    require(checked["result_id"] == result["result_id"],
            "research_approval", "Select the inspection of the exact verified result.")
    return checked["inspection"]


def reviewed_science_and_delivery(repo, task, receipt, primary, verified):
    """Open the independently recorded science and final delivery of one implementation."""
    science = receipt["scientific_acceptance"]
    require(set(science) == {"id", "task_revision", "inspection"} and type(science["task_revision"]) is int,
            "article_scientific_acceptance", "Select an exact recorded scientific acceptance.")
    orchestration = task["orchestration"]
    manager = task_manager(orchestration, current=True)
    scientific = orchestration["acceptances"].get(science["id"], {})
    events = [event for event in orchestration["events"]
              if event["kind"] == "acceptance.record" and event["actor"] == manager
              and event["execution_id"] == orchestration["execution_id"]
              and event["generation"] == orchestration["generation"]
              and event["revision"] == science["task_revision"] and event["data"] == scientific]
    require(len(events) == 1 and scientific.get("acceptance_id") == science["id"]
            and science["inspection"] in scientific.get("inspection", [])
            and scientific.get("synthesis_id") in orchestration["syntheses"],
            "article_scientific_acceptance", "The exact scientific acceptance is missing or superseded.")
    read_reference(repo, science["inspection"])
    review = receipt["local_acceptance"]
    approval = read_record(repo, review)
    exact = [result for result in verified if result["assignment_id"] == receipt["binding"]["assignment"]
             and result["acceptance_id"] == science["id"]
             and all(ref in result["changes"] for ref in [*primary, receipt["results"], receipt["pdf"]])]
    require(len(exact) == 1 and review in verified_result_inspection(orchestration, exact[0]),
            "article_delivery_acceptance", "The owner did not verify the final approval against the exact scientific result.")
    require(approval.get("accepted_local_research_draft") is True
            and approval["manager"] == manager and approval["task"] == task["task_id"]
            and approval["execution"] == orchestration["execution_id"]
            and approval["generation"] == orchestration["generation"]
            and approval["edition"] == receipt["edition"]
            and approval["scientific_acceptance"] == science["id"]
            and approval["science_acceptance_inspection"] == science["inspection"]
            and not approval["unresolved_material_findings"]
            and all(ref in approval["fixed_edition_core"] for ref in (receipt["entrypoint"], receipt["pdf"])),
            "article_delivery_acceptance", "The final approval does not bind the accepted science and exact edition.")
    reader, fidelity = receipt["final_reader"], receipt["final_technical_fidelity"]
    participants = {a.get("native_id"): a for a in orchestration["assignments"].values()
                    if a.get("native_receipt") and a.get("role_reads") and a["state"] in {"active", "completed"}
                    and a["generation"] == orchestration["generation"]}
    require(reader["status"] == fidelity["status"] == "passed"
            and reader["edition"] == fidelity["edition"] == receipt["edition"]
            and len({manager, receipt["binding"]["actor"], reader["observer"], fidelity["observer"]}) == 4
            and reader["observer"] in participants and fidelity["observer"] in participants
            and approval["reader_first"] == reader["first_account"]
            and approval["reader_current_affected_review"] == reader["affected_recheck"]
            and approval["technical_fidelity"] == fidelity["report"],
            "article_scientific_acceptance", "The exact edition needs its independent reader and fidelity evidence.")
    for ref in (approval["native_delivery"], reader["first_account"], reader["affected_recheck"], fidelity["report"]):
        read_reference(repo, ref)
    return science["id"]


def accepted_finding(cp, handoff, *, origins=None):
    repo = cp.repo
    fields = {"schema_version", "kind", "project_id", "article_id", "finding_id", "task",
              "result_id", "approval", "primary_sources"}
    identity = handoff.get("article_id")
    finding_id = handoff.get("finding_id")
    require(set(handoff) == fields and type(handoff["schema_version"]) is int
            and handoff["schema_version"] == 1 and handoff["project_id"] == cp.project
            and isinstance(identity, str) and ARTICLE_ID.fullmatch(identity)
            and isinstance(finding_id, str) and ARTICLE_ID.fullmatch(finding_id),
            "finding_handoff", "Use this project's exact standalone scientific finding handoff.")
    scope = f"Research/Problems/{identity}/"
    primary = primary_references(repo, handoff, scope)
    task = read_article_task(repo, handoff["task"], origins)
    require(task.get("schema_version") == 2, "research_approval", "Select the exact canonical scientific Task.")
    orchestration = task["orchestration"]
    task_manager(orchestration, current=True)
    results = [result for result in verified_results(orchestration, current=True)
               if result["result_id"] == handoff["result_id"] and all(ref in result["changes"] for ref in primary)]
    require(len(results) == 1 and handoff["approval"] in verified_result_inspection(orchestration, results[0]),
            "research_approval", "The current Task owner must verify this exact finding and its approval evidence.")
    read_reference(repo, handoff["approval"])
    version = digest(encode({"article_id": identity, "finding_id": finding_id, "primary_sources": primary}))
    return {"article_id": identity, "version": version, "handoff": handoff, "scope": scope,
            "files": committed_files(repo, scope, primary, metadata=[]), "primary_sources": primary,
            "scientific_acceptance": handoff["approval"], "native_delivery": None, "route": "standalone-v1",
            "finding_ids": [finding_id]}


def result_ids(repo, ref, identity):
    register = read_record(repo, ref)
    rows = register.get("results")
    if not isinstance(rows, list):
        return []
    selected = [row["result_id"] for row in rows
                if isinstance(row, dict) and row.get("document_id", identity) == identity
                and row.get("lifecycle", {}).get("state", "current") == "current"]
    require(all(isinstance(name, str) and ARTICLE_ID.fullmatch(name) for name in selected)
            and len(set(selected)) == len(selected) <= 100,
            "research_finding_inventory", "Select the exact current result identifiers for the research review.")
    return sorted(selected)


def accepted_article(cp, handoff, *, reopen_delivery=True, origins=None):
    repo = cp.repo
    if handoff.get("kind") == "scientific-finding":
        return accepted_finding(cp, handoff, origins=origins)
    require(ARTICLE_SCHEMA <= set(handoff) <= (ARTICLE_SCHEMA | SEPARATE_SCIENCE)
            and ("editorial_equivalence" not in handoff or "scientific_task" in handoff)
            and type(handoff["schema_version"]) is int
            and handoff["schema_version"] == 1 and handoff["project_id"] == cp.project,
            "article_handoff", "Use this project's versioned accepted-article handoff.")
    separate = "scientific_task" in handoff
    identity = handoff["article_id"]
    require(isinstance(identity, str) and ARTICLE_ID.fullmatch(identity), "article_id", "Use the stable article ID.")
    scope = f"Research/Problems/{identity}/"
    delivery_ref = handoff["delivery"]
    receipt = read_record(repo, delivery_ref)
    if receipt.get("schema_version") == 3 and receipt.get("kind") == "research_manifest":
        require(not separate, "article_acceptance_route", "Use the published edition's native scientific acceptance.")
        return accepted_edition(cp, handoff, receipt, reopen_delivery=reopen_delivery, origins=origins)
    require(receipt.get("kind") == "qualified_local_research_delivery", "article_acceptance_route",
            "Select a qualified final research delivery or published v3 research article.")
    receipt_path = delivery_ref["path"]
    versioned = (separate and receipt_path.startswith(scope)
                 and VERSIONED_DELIVERY_FILE.fullmatch(receipt_path[len(scope):]))
    require((receipt_path == scope + "delivery.json" or versioned)
            and receipt.get("kind") == "qualified_local_research_delivery"
            and receipt.get("status") == "accepted_local_research_draft"
            and receipt.get("validation_checkpoint") == "final_delivery" and receipt.get("validator_status") == "current",
            "article_delivery_acceptance", "Use the article's qualified final delivery receipt.")
    binding = receipt.get("binding")
    task = read_article_task(repo, handoff["task"], origins)
    require(isinstance(binding, dict) and set(binding) == {"task_path", "assignment", "actor", "execution", "generation"}
            and binding["task_path"] == handoff["task"]["path"] and TASK_PATH.fullmatch(binding["task_path"])
            and (not separate or task.get("schema_version") == 2),
            "article_acceptance_owner", "Select the delivery owner's exact canonical Task.")
    primary = primary_references(repo, handoff, scope)
    orchestration = task.get("orchestration", {})
    scientific = receipt.get("scientific_acceptance")
    rich = isinstance(scientific, dict)
    current_results = delivery_results(orchestration, binding, receipt, delivery_ref, current=separate or rich)
    native = receipt.get("delivery", {})
    require(set(native) == {"document_id", "manifest", "record", "pdf"} and native["document_id"] == identity,
            "article_delivery", "The receipt does not select exactly this native article.")
    manifest = read_record(repo, native["manifest"])
    record = read_record(repo, native["record"])
    declaration = only_document(manifest.get("documents"), identity, "id")
    summary = only_document(record.get("documents"), identity, "id")
    require(manifest.get("schema_version") == 2 and manifest.get("owner") == binding
            and record.get("manifest") == native["manifest"] and record.get("state") == "accepted"
            and record.get("owner") == binding and native["pdf"] in summary.get("outputs", [])
            and isinstance(receipt.get("pdf"), dict) and receipt["pdf"]["path"] == declaration["canonical_pdf"]
            and receipt["pdf"]["sha256"] == native["pdf"]["sha256"],
            "article_delivery", "The accepted native manifest, reviewed record and delivered PDF differ.")
    manifest_ref = receipt.get("research_manifest")
    research = read_record(repo, manifest_ref)
    research_doc = only_document(research.get("documents"), identity, "document_id")
    require(research.get("problem_id") == identity and research_doc.get("delivery") == native
            and research_doc.get("entrypoint") == receipt["entrypoint"],
            "article_scientific_acceptance", "The exact scientific record does not identify this delivery and entrypoint.")
    editable = [dep["source"] for dep in declaration["dependencies"]
                if dep.get("role") in KEEP_ROLES and dep.get("non_secret") is True
                and dep["source"]["path"].startswith(scope)]
    require(receipt["entrypoint"] in editable, "article_delivery", "The accepted version lacks a selected native source.")
    require(declaration["composition"] == receipt["composition"], "article_delivery",
            "The accepted delivery composition differs.")
    if separate:
        verify_separate_science(repo, handoff, receipt, declaration, orchestration, current_results, scope, origins)
    elif rich:
        scientific = reviewed_science_and_delivery(repo, task, receipt, primary, current_results)
    else:
        scientific_claim(orchestration, scientific, primary, delivery_assignment=binding["assignment"], current=False)
    metadata = [delivery_ref, manifest_ref, receipt["composition"], receipt["results"], receipt["correspondence"]]
    files = committed_files(repo, scope, [*editable, *primary, receipt["pdf"], *metadata], metadata=metadata)
    read_reference(repo, native["pdf"])
    if reopen_delivery:
        validate_native_delivery(repo, binding, native)
        for key in TASK_FIELDS:
            if key in handoff:
                read_article_task(repo, handoff[key], origins)
        if "editorial_equivalence" in handoff:
            read_reference(repo, handoff["editorial_equivalence"])
        for ref in (native["manifest"], native["record"], native["pdf"], *files):
            read_reference(repo, ref)
    version = digest(encode({"article_id": identity, "editable": editable, "artifact": receipt["pdf"]}))
    return {"article_id": identity, "version": version, "handoff": handoff, "scope": scope,
            "files": files, "primary_sources": primary,
            "scientific_acceptance": scientific, "native_delivery": native,
            **({"finding_ids": result_ids(repo, receipt["results"], identity)} if rich else {})}


def article_for_source(cp, source):
    selected = [row for row in cp.state.get("articles", {}).values()
                if row.get("review_id", row["source"]) == source and row["source"]]
    require(len(selected) <= 1, "article_source_conflict", "A source commit has multiple article handoffs.")
    return selected[0] if selected else None


def article_for_handoff(cp, handoff, key):
    articles = cp.state.get("articles", {})
    if key in articles:
        return articles[key]
    selected = []
    for row in articles.values():
        previous = row["accepted"]["handoff"]
        if set(previous) != set(handoff):
            continue
        updated = {name: handoff[name] for name in TASK_FIELDS if name in handoff}
        if {**previous, **updated} != handoff:
            continue
        if all(reference_path(ref) == previous[name]["path"] for name, ref in updated.items()):
            selected.append(row)
    require(len(selected) <= 1, "article_handoff_conflict", "The exact handoff matches multiple article checkpoints.")
    if not selected:
        return None
    row = selected[0]
    previous = row["accepted"]["handoff"]
    origins = row.get("task_origins", {})
    for name in TASK_FIELDS:
        if name in handoff and handoff[name] != previous[name]:
            require(previous[name]["path"] in origins, "article_stale",
                    "The existing article checkpoint requires its original exact Task reference.")
            read_reference(cp.repo, handoff[name])
            read_article_task(cp.repo, previous[name], origins)
    return row


def verify_article_source(cp, row):
    repo, source, accepted = cp.repo, row["source"], row["accepted"]
    binding = cp.run_binding()
    _, head = repo.head()
    require(row["branch"] == binding["branch"] and row["worktree"] == cp.worktree_key
            and ("review_id" not in row or source != cp.state["baseline"] and repo.ancestor(cp.state["baseline"], source)),
            "article_source_unreachable", "The accepted article source belongs to another worktree or branch.")
    if not repo.ancestor(source, head):
        source_ref = row.get("source_ref")
        require(source_ref is not None and repo.ancestor(source, repo.tracking_tip(source_ref)),
                "article_source_unreachable", "The accepted source is outside the branch and its selected tracking history.")
    info = repo.commit_info(source)
    parents = row["parents"] if "review_id" in row else [row["selection"]["head"]]
    require(info["parents"] == parents,
            "article_source_changed", "The committed source has an unexpected parent.")
    refs = {file["path"]: file["sha256"] for file in accepted["files"]}
    observed = repo.tree_entries(source, list(refs))
    require(set(observed) == set(refs), "article_source_changed", "The source tree is missing accepted article inputs.")
    for path, entry in observed.items():
        require(entry.mode in {"100644", "100755"} and digest(repo.blob(entry, limit=MAX_INPUT)) == refs[path],
                "article_source_changed", "The committed blob differs from its accepted article bytes.", path=path)
    if "review_id" not in row:
        require(all(change["path"] in refs for change in repo.diff(info["parents"][0], source)),
                "article_source_scope", "The committed source includes non-article inputs.")
    return info


def verify_accepted_article(cp, row, *, reopen_delivery=True):
    original = row["accepted"]
    current = accepted_article(cp, original["handoff"], reopen_delivery=reopen_delivery, origins=row.get("task_origins"))
    require(current == original, "article_stale", "The exact accepted article changed. Review the current delivery before writing.")
    return original


def verify_article_row(cp, review, *, reopen_delivery=True):
    from project_commit_flow import verified_packet

    packet = verified_packet(cp, review)
    row = article_for_source(cp, packet.get("review_id", packet["source"]))
    decision = review.get("decision")
    native = review.get("native")
    completion = review.get("native_completion")
    final = (completion or {}).get("agent_status", {}).get("completed")
    require(row is not None and decision and native and completion
            and digest(encode(decision)) == review.get("decision_sha256")
            and decision["source"] == packet["source"] and decision["packet_sha256"] == review["packet_sha256"]
            and decision["actor"] == native["actor"] == completion["agent_name"]
            and isinstance(final, str)
            and any(value in final for value in (review["decision_sha256"], review["decision_file_sha256"])),
            "article_review_pending", "Reopen the exact completed native review before advancing publication.")
    verify_accepted_article(cp, row, reopen_delivery=reopen_delivery)
    return row


def begin_article(cp, args):
    from project_commit_flow import next_review

    from project_commit_git import ScopedCheckpoint
    if isinstance(cp, ScopedCheckpoint):
        handoff = decode_json(cp.input_bytes(args.handoff, limit=MAX_INPUT))
        require(isinstance(handoff, dict), "invalid_json", "Expected an exact article handoff object.")
        cp.rejoin()
    else:
        handoff = load_json(safe_file(cp.repo.root, args.handoff))
    key = digest(encode(handoff))
    row = article_for_handoff(cp, handoff, key)
    if row and row["source"]:
        info = verify_article_source(cp, row)
        verify_accepted_article(cp, row, reopen_delivery=False)
        return {"status": "article_ready", "article": row["accepted"], "source_commit": info,
                "review": next_review(cp, row.get("review_id", row["source"]))}
    require(not row or "review_id" not in row, "research_source_uncommitted",
            "Select the registered research source bytes in a normal project commit.")
    accepted = verify_accepted_article(cp, row) if row else accepted_article(cp, handoff)
    repo = cp.repo
    branch, parent = repo.head()
    baseline = repo.oid(args.baseline)
    require(repo.ancestor(baseline, parent) and cp.state["baseline"] in (None, baseline),
            "baseline_changed", "The article must use the reachable authorized rollout baseline.")
    require(not row or row["worktree"] == cp.worktree_key and row["branch"] == branch
            and row["accepted"] == accepted,
            "article_handoff_conflict", "Reopen the exact same accepted handoff and branch to continue.")
    previous = cp.state["worktrees"].get(cp.worktree_key)
    txn = cp.state["git_transaction"]
    require(not txn or row and txn["kind"] == "source" and txn["request"] == row["request"],
            "git_transaction_pending", "Reconcile the unrelated Git transaction first.")
    require(not previous or previous.get("branch") == branch, "branch_changed",
            "Select the original checked-out branch for this article handoff.")
    cp.state["baseline"] = baseline
    if previous is None:
        cp.state["worktrees"][cp.worktree_key] = {"branch": branch, "mode": "local", "replay": None, "destination": None}
    if row is None:
        files = accepted["files"]
        current = repo.tree_entries(parent, [ref["path"] for ref in files])
        entries = []
        for ref in files:
            path = ref["path"]
            existing = current.get(path)
            mode = "100755" if safe_file(repo.root, path).stat().st_mode & 0o100 else "100644"
            require(not existing or existing.mode in {"100644", "100755"}, "article_source_scope",
                    "An accepted source cannot replace a non-regular Git entry.", path=path)
            entries.append({**ref, "blob_sha256": ref["sha256"], "from": "worktree", "mode": mode})
        selection = {"branch": branch, "head": parent, "entries": entries}
        message = f"Record accepted article {accepted['article_id']}"
        request = digest(encode({"selection": selection, "message": message}))
        row = {"worktree": cp.worktree_key, "branch": branch, "accepted": accepted,
               "task_origins": freeze_task_origins(repo, handoff),
               "selection": selection, "message": message, "request": request, "source": None}
        cp.state.setdefault("articles", {})[key] = row
        cp.save()
    existing = next((entry for entry in cp.state["published_git"]
                     if entry["kind"] == "source" and entry["request"] == row["request"]
                     and entry["branch"] == branch), None)
    if existing is None:
        selection = row["selection"]
        if not txn and selection["head"] != parent:
            paths = [ref["path"] for ref in accepted["files"]]
            require(repo.ancestor(selection["head"], parent)
                    and repo.tree_entries(selection["head"], paths) == repo.tree_entries(parent, paths),
                    "article_selection_conflict", "The accepted paths changed before the recorded commit.")
            prior = row.setdefault("prior_selections", [])
            require(len(prior) < 25, "article_selection_history", "Reconcile the prior scoped commit selections.")
            prior.append({"request": row["request"], "selection": selection})
            row["selection"] = {**selection, "head": parent}
            row["request"] = digest(encode({"selection": row["selection"], "message": row["message"]}))
            cp.save()
        existing = cp.resume_commit() if txn else cp.commit(row["selection"], row["message"], kind="source")
        require(existing is not None, "article_commit_selection", "The exact accepted selection produced no source commit.")
        cp.finish_commit(existing)
    require(repo.ancestor(existing["source"], repo.head()[1]),
            "article_source_unreachable", "The recorded accepted source has left the current branch.")
    row["source"] = existing["source"]
    verify_article_source(cp, row)
    cp.save()
    return {"status": "article_ready", "article": accepted, "source_commit": existing,
            "review": next_review(cp, row["source"])}
