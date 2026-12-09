"""Rule check of governance twins.

A twin of a root governance file or a Policies file needs a rule check before the
follow-up commit accepts it. A second `documentation-curator` subagent reads only
the twin's plain-English text and lists every rule it states, each with the exact
passage of that text that states it. The stage checks every passage, so a checker
cannot list a rule the text dropped, even one it knows from its own startup
instructions. The Director then
compares that list with the Markdown rule by rule in a ledger. The ledger quotes
each Markdown rule exactly from its section and names the checker rules that state
it. A twin is accepted only when every quoted rule is matched and the checker
found no added rule. A matching count alone is never accepted. A row may instead
be `misread`: the checker's statement gets the rule wrong, but the plain-English
text keeps it, and the row quotes the passage of that text that states it. Such a
row does not reject the twin; it is kept with the ledger and listed in the
follow-up receipt for review.
"""
from pathlib import Path
import re
import shutil
import uuid

from project_commit_git import Hold, atomic_bytes, decode_json, digest, encode, file_bytes, require
import project_commit_documentation as packets
import project_commit_receipts as receipts
from project_commit_documentation_job import (RESULT_LIMIT, ROLE_FILES, delivered, native_completion,
                                              native_launch, staged_bytes)

PREFIX = "rulecheck"
LEDGER_KIND = "documentation-rule-ledger"
RULE_ID = re.compile(r"R[1-9][0-9]{0,3}")
VERDICTS = ("match", "missing", "altered", "misread")
ROW_FIELDS = {"source_rule", "check_rules", "verdict", "note"}
UNMATCHED = ("restated", "added")
LEDGER_FIELDS = {"schema_version", "kind", "source", "twin", "reading_sha256", "rules_sha256", "reviewer", "rows",
                 "unmatched"}


def _flat(value):
    return " ".join(value.split())


def governance(path):
    """Root governance files and Policies files need the rule check."""
    return path.endswith(".md") and ("/" not in path or path.startswith("Policies/"))


def _folder(cp, check):
    require(re.fullmatch(r"rulecheck-[0-9a-f]{32}", check["directory"]), "checkpoint_corrupt",
            "Unknown rule-check workspace.")
    return cp.directory / check["directory"]


def view(cp, row):
    check = row["rulecheck"]
    folder = _folder(cp, check)
    return {"source": row["source"], "token": check["token"], "state": check["state"],
            "description": f"{PREFIX}_{check['token']}", "role": str(folder / "role"), "input": str(folder / "input"),
            "staging": str(folder / "staging"), "role_files": row["role_files"],
            "twins": {t: {k: r[k] for k in ("source", "input", "reading_sha256")} for t, r in check["twins"].items()},
            "actor": check["native"]["actor"] if check["native"] else None,
            "ledgers": {t: ledger["decision"] for t, ledger in check["ledgers"].items()}}


def _readings(cp, row):
    from project_commit_documentation_followup import build_pages

    helper, pages, _ = build_pages(cp, row)
    return helper, {p["twin"]: (p, helper.reading(p["data"]).encode("utf-8")) for p in pages if governance(p["source"])}


def documentation_rulecheck(cp, args):
    """Reserve one rule check for the governance twins of a recorded job; its input is plain English only."""
    from project_commit_documentation_followup import _row

    repo = cp.repo
    cp.run_binding()
    source = repo.oid(args.source)
    row = _row(cp, source)
    require(row["followup"] is None, "documentation_followup_done", "The follow-up is already recorded.")
    _, readings = _readings(cp, row)
    if not readings:
        return {"status": "rule_check_not_needed", "source": source}
    current = {twin: digest(text) for twin, (_, text) in readings.items()}
    check = row.get("rulecheck")
    if check:
        same = {t: r["reading_sha256"] for t, r in check["twins"].items()} == current
        if same and not args.again:
            return {"status": f"rule_check_{check['state']}", **view(cp, row)}
        require(args.again or check["state"] != "running", "rule_check_running",
                "The pages changed while a rule check runs. Record it, or pass --again to drop it.")
        row.setdefault("rulecheck_dropped", []).append(
            {"token": check["token"], "state": check["state"], "actor": check["native"]["actor"] if check["native"]
             else None, "ledgers": {t: ledger["decision"] for t, ledger in check["ledgers"].items()},
             "reason": "again" if args.again else "pages_changed"})
        shutil.rmtree(_folder(cp, check), ignore_errors=True)
    token = uuid.uuid4().hex
    folder = cp.directory / f"{PREFIX}-{token}"
    tree = repo.commit_info(source)["tree"]
    try:
        for sub in ("input", "staging", "role"):
            (folder / sub).mkdir(parents=True, mode=0o700)
        for path in ROLE_FILES:
            raw = packets._blob(repo, tree, path, packets.TEXT_LIMIT)
            require(digest(raw) == row["role_files"][path], "documentation_role", "The committed role pair changed.")
            atomic_bytes(folder / "role" / Path(path).name, raw)
        twins = {}
        for twin, (page, text) in sorted(readings.items()):
            relative = twin[len(packets.MIRROR):-len(".html")] + ".txt"
            target = folder / "input" / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            atomic_bytes(target, text)
            twins[twin] = {"source": page["source"], "input": relative, "reading_sha256": digest(text),
                           "page_sha256": digest(page["data"])}
    except BaseException:
        shutil.rmtree(folder, ignore_errors=True)
        raise
    row["rulecheck"] = {"token": token, "directory": folder.name, "state": "reserved", "twins": twins,
                        "native": None, "result": None, "ledgers": {}}
    cp.save()
    return {"status": "rule_check_reserved", **view(cp, row)}


def _lease(cp, args):
    from project_commit_documentation_followup import _row

    row = _row(cp, cp.repo.oid(args.source))
    check = row.get("rulecheck")
    require(check is not None and check["token"] == args.token and row["followup"] is None, "rule_check_lease",
            "The supplied source and token do not select the current rule check.")
    return row, check


def _agent(native):
    """The native agent behind a launch: the Claude Code agent ID, or the Codex task name."""
    launch = native["launch"]
    return receipts.launch_identity(launch)[1] if "runtime" in launch else native["actor"]


def rulecheck_start(cp, args):
    """Record the actual launch of the second subagent."""
    row, check = _lease(cp, args)
    observed = native_launch(args, PREFIX, row["role_files"])
    require(_agent(observed) != _agent(row["native"]), "rule_check_actor",
            "The rule check needs a second agent, not the translator.")
    require(check["native"] in (None, observed), "rule_check_assigned",
            "The rule check already has a different actual native receipt.")
    check.update(native=observed, state="running")
    cp.save()
    return {"status": "rule_check_running", **view(cp, row)}


def _rule_list(value, twin, sections):
    rules = value.get("rules") if isinstance(value, dict) else None
    require(isinstance(value, dict) and set(value) == {"twin", "rules"} and value["twin"] == twin
            and isinstance(rules, list) and rules and all(
                isinstance(r, dict) and set(r) == {"id", "section", "rule", "quote"} and isinstance(r["id"], str)
                and RULE_ID.fullmatch(r["id"]) and isinstance(r["section"], str) and isinstance(r["quote"], str)
                and isinstance(r["rule"], str) and 0 < len(r["rule"].strip()) <= 2000 for r in rules)
            and len({r["id"] for r in rules}) == len(rules), "rule_check_result",
            "A rule list names its twin and distinct rules R1, R2, ... with section, statement and quote.", twin=twin)
    for rule in rules:
        quote = _flat(rule["quote"])
        require(len(quote) >= 3 and any(heading == rule["section"] and quote in _flat(f"{heading} {body}")
                                        for heading, body in sections), "rule_check_quote",
                "Each listed rule quotes, exactly, the plain-English passage of its section that states it.",
                twin=twin, rule=rule["id"])
    return rules


def record_rulecheck(cp, args):
    """Record the checker's rule lists after its actual completion cites the result file."""
    row, check = _lease(cp, args)
    require(check["native"], "rule_check_unstarted", "Record the actual launch and role reads first.")
    observation, completed = native_completion(check["native"], args.receipt, "rule_check_running")
    raw = file_bytes(Path(args.result), limit=RESULT_LIMIT)
    try:
        result = decode_json(raw)
    except (ValueError, UnicodeError) as exc:
        raise Hold("rule_check_result", "The delivered result must be strict JSON.") from exc
    require(isinstance(result, dict) and set(result) == {"source", "actor", "rules"}
            and result["source"] == row["source"] and result["actor"] == check["native"]["actor"]
            and isinstance(result["rules"], list), "rule_check_result",
            "The result names its source, actor and one rule list per twin.")
    helper, readings = _readings(cp, row)
    require({t: digest(text) for t, (_, text) in readings.items()}
            == {t: r["reading_sha256"] for t, r in check["twins"].items()}, "rule_check_changed",
            "The pages changed after the rule check was reserved. Request it again with --again.")
    staging = _folder(cp, check) / "staging"
    lists = {}
    for item in result["rules"]:
        require(isinstance(item, dict) and set(item) == {"twin", "file", "sha256"} and item["twin"] in check["twins"]
                and item["twin"] not in lists, "rule_check_result", "Each twin has exactly one rule list.")
        try:
            listed = decode_json(staged_bytes(staging, item["file"], item["sha256"]))
        except (ValueError, UnicodeError) as exc:
            raise Hold("rule_check_result", "A rule list must be strict JSON.", file=item["file"]) from exc
        lists[item["twin"]] = {"file": item["file"], "sha256": item["sha256"], "rules": _rule_list(
            listed, item["twin"], helper.reading_sections(readings[item["twin"]][0]["data"]))}
    require(set(lists) == set(check["twins"]), "rule_check_result", "Each twin needs its rule list.")
    sha, raw_sha = delivered(observation, raw, result, "rule_check_delivery_unbound")
    check.update(state="recorded", result={"sha256": sha, "file_sha256": raw_sha, "lists": lists},
                 native_completion=observation, native_completion_sha256=digest(encode(completed)))
    cp.save()
    return {"status": "rule_check_recorded", "source": row["source"], "result_file_sha256": raw_sha,
            "rules": {twin: len(value["rules"]) for twin, value in lists.items()}}


def documentation_ledger(cp, args):
    """Check the Director's rule-by-rule ledger for one twin and record its decision."""
    from project_commit_documentation_followup import _row

    repo = cp.repo
    cp.run_binding()
    row = _row(cp, repo.oid(args.source))
    check = row.get("rulecheck")
    require(check is not None and check["state"] == "recorded" and row["followup"] is None, "rule_check_unrecorded",
            "Record the rule check first.")
    raw = file_bytes(Path(args.ledger), limit=RESULT_LIMIT)
    try:
        ledger = decode_json(raw)
    except (ValueError, UnicodeError) as exc:
        raise Hold("rule_ledger", "The ledger must be strict JSON.") from exc
    require(isinstance(ledger, dict) and set(ledger) == LEDGER_FIELDS and ledger["schema_version"] == 1
            and ledger["kind"] == LEDGER_KIND and ledger["source"] == row["source"]
            and ledger["twin"] in check["twins"] and isinstance(ledger["reviewer"], str) and ledger["reviewer"].strip()
            and isinstance(ledger["rows"], list) and ledger["rows"] and isinstance(ledger["unmatched"], list),
            "rule_ledger", "The ledger names its source, twin, reviewer, rows and unmatched checker rules.")
    twin = ledger["twin"]
    listed = check["result"]["lists"][twin]
    require(ledger["reading_sha256"] == check["twins"][twin]["reading_sha256"]
            and ledger["rules_sha256"] == listed["sha256"], "rule_ledger",
            "The ledger must name the exact reading and rule list it compares.")
    rules = {r["id"] for r in listed["rules"]}
    tree = repo.commit_info(row["source"])["tree"]
    text = packets._blob(repo, tree, check["twins"][twin]["source"], packets.TEXT_LIMIT).decode("utf-8")
    helper = packets._helper(repo.root)
    require(helper is not None, "twin_helper_missing", f"Install {packets.HELPER} first.")
    sections = helper.sections(text)
    reading = file_bytes(_folder(cp, check) / "input" / check["twins"][twin]["input"], limit=packets.TEXT_LIMIT)
    require(digest(reading) == check["twins"][twin]["reading_sha256"], "checkpoint_corrupt",
            "The rule check's input text changed.")
    reading = _flat(reading.decode("utf-8"))
    used, mismatches, misreads = set(), [], []
    for number, entry in enumerate(ledger["rows"]):
        rule = entry.get("source_rule") if isinstance(entry, dict) else None
        quote, section = (rule.get("quote"), rule.get("section")) if isinstance(rule, dict) else (None, None)
        misread = isinstance(entry, dict) and entry.get("verdict") == "misread"
        require(isinstance(entry, dict) and set(entry) == ROW_FIELDS | ({"reading_quote"} if misread else set())
                and isinstance(entry["source_rule"], dict) and set(entry["source_rule"]) == {"section", "quote"}
                and type(section) is int and 0 <= section < len(sections) and isinstance(quote, str) and quote.strip()
                and _flat(quote) in _flat(sections[section]["text"]) and isinstance(entry["note"], str)
                and entry["verdict"] in VERDICTS and isinstance(entry["check_rules"], list)
                and set(entry["check_rules"]) <= rules and (entry["verdict"] == "missing") == (not entry["check_rules"]),
                "rule_ledger", "Each row quotes one Markdown rule exactly from its section and names its checker rules.",
                row=number)
        used.update(entry["check_rules"])
        if misread:
            passage = entry["reading_quote"]
            require(isinstance(passage, str) and passage.strip() and _flat(passage) in reading and entry["check_rules"]
                    and entry["note"].strip(), "rule_ledger",
                    "A misread row quotes the input passage that keeps the rule and says what the checker misread.",
                    row=number)
            misreads.append({"row": number, "quote": quote, "check_rules": entry["check_rules"],
                             "reading_quote": passage, "note": entry["note"]})
        elif entry["verdict"] != "match":
            mismatches.append({"row": number, "verdict": entry["verdict"], "quote": quote, "note": entry["note"]})
    unmatched = ledger["unmatched"]
    require(all(isinstance(u, dict) and set(u) == {"id", "verdict", "note"} and u["verdict"] in UNMATCHED
                and isinstance(u["note"], str) for u in unmatched)
            and sorted(u["id"] for u in unmatched) == sorted(rules - used), "rule_ledger",
            "List every checker rule that no row uses, as restated or added.")
    mismatches += [{"rule": u["id"], "verdict": "added", "note": u["note"]} for u in unmatched if u["verdict"] == "added"]
    decision = "rejected" if mismatches else "accepted"
    check["ledgers"][twin] = {"sha256": digest(raw), "path": str(Path(args.ledger).resolve()), "decision": decision,
                              "reviewer": ledger["reviewer"], "rows": len(ledger["rows"]), "mismatches": mismatches,
                              "misreads": misreads}
    cp.save()
    return {"status": "rule_ledger_recorded", "source": row["source"], "twin": twin, "decision": decision,
            "rows": len(ledger["rows"]), "mismatches": mismatches, "misreads": misreads}


def accepted_ledgers(row, pages, helper):
    """Ledger hashes of the governance pages about to be committed; hold unless each is accepted for its exact page."""
    ledgers, pending = {}, []
    check = row.get("rulecheck") or {"twins": {}, "ledgers": {}}
    for page in pages:
        if not governance(page["source"]):
            continue
        twin = page["twin"]
        ledger = check["ledgers"].get(twin)
        reading = digest(helper.reading(page["data"]).encode("utf-8"))
        if (ledger is None or ledger["decision"] != "accepted"
                or check["twins"].get(twin, {}).get("reading_sha256") != reading):
            pending.append({"twin": twin, "ledger": ledger["decision"] if ledger else None})
            continue
        ledgers[twin] = {"sha256": ledger["sha256"], "reading_sha256": reading,
                         "rules_sha256": check["result"]["lists"][twin]["sha256"], "reviewer": ledger["reviewer"],
                         "misreads": ledger.get("misreads", [])}
    require(not pending, "rule_check_pending",
            "Each governance twin needs an accepted rule ledger for its exact page.", twins=pending)
    return ledgers


def status_view(state):
    return [{"source": row["source"], "state": row["rulecheck"]["state"],
             "ledgers": {t: ledger["decision"] for t, ledger in row["rulecheck"]["ledgers"].items()}}
            for row in state["recorded"] if row.get("rulecheck") and row["followup"] is None]
