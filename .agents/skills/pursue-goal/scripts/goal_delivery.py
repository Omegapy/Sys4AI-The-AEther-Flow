"""Run selected goal decisions through the project commit coordinator."""

from contextlib import contextmanager
from copy import deepcopy
from pathlib import Path
import sys

from goal_state import GoalError, digest, utc_now


_SKILLS = Path(__file__).resolve().parents[2]
_BRIDGE = _SKILLS / "agent-task/scripts"
if str(_BRIDGE) not in sys.path:
    sys.path.insert(0, str(_BRIDGE))

import goal_owner_bridge as bridge

if Path(bridge.__file__).resolve() != _BRIDGE / "goal_owner_bridge.py":
    raise ImportError("The protected goal bridge belongs to another installation.")

_ENTRY = _SKILLS.parents[1] / "tools/project_commit.py"
_OWNER = "project-commit"
_COMMANDS = {"begin", "register-research", "article-policy-adopt", "article-followup", "push"}


def _open(root):
    flow = bridge._load_module("goal_commit_entry", _ENTRY).workflow()
    return flow, flow.checkpoint(root)


def _input(cp, name):
    from project_commit_git import digest as sha256, file_bytes, safe_file

    data = file_bytes(safe_file(cp.repo.root, name), limit=32_000_000)
    return {"path": name, "sha256": sha256(data)}, data


def _selected(root, argv, flow):
    from project_commit_git import require

    require(isinstance(argv, (list, tuple)) and argv and argv[0] in _COMMANDS
            and all(isinstance(value, str) for value in argv), "goal_commit_command",
            "Select an existing delegated coordinator command and exact arguments.")
    try:
        return flow.arguments(["--project-root", str(root), *argv])
    except SystemExit as exc:
        raise GoalError("goal_commit_command", "The selected coordinator arguments are invalid.") from exc


def _git_paths(repo, outgoing):
    paths = set()
    for commit in outgoing:
        for parent in repo.commit_info(commit)["parents"] or [None]:
            paths.update(change["path"] for change in repo.diff(parent, commit))
    return paths


def _proposal(flow, cp, args, paths, destination, original):
    from project_commit_git import decode_json, digest as sha256, encode, path_name, require

    repo = cp.repo
    branch, head = repo.head()
    operation = args.command
    command = {k: v for k, v in vars(args).items() if k != "project_root"}
    require(isinstance(paths, (list, tuple)), "goal_commit_scope", "Select exact project-relative paths.")
    paths = {path_name(path) for path in paths}
    explicit = sorted(paths)
    files = {}
    facts = {"branch": branch, "head": head}
    target = {"id": branch, "path": None, "revision": head, "sha256": None}
    selected_destination = push = None
    details = {}
    checks = ()
    reuse_lean_sources = False
    lineage = cp.state["git_transaction"]

    def bind(key, path):
        ref, data = _input(cp, path)
        files[key] = ref
        return decode_json(data)

    if operation == "begin":
        if args.selection:
            absolute = Path(args.selection)
            name = absolute.relative_to(repo.root).as_posix() if absolute.is_absolute() else args.selection
            command["selection"] = path_name(name)
            selection = bind("selection", name)
            paths.update(path_name(entry["path"]) for entry in selection["entries"])
            reuse_lean_sources = selection.get("lean_scope") == "project" and not selection["entries"]
            if not reuse_lean_sources:
                target["id"] = "source-commit:" + sha256(encode({"selection": selection, "message": args.message}))
            details["selection"] = selection
            checks = ("verified_git_selection",)
        if args.mode == "push":
            selected_destination, _ = flow.resolve_destination(repo, args.remote, args.ref)
            require(selected_destination == destination, "push_selection_changed",
                    "Use the current mandate's exact push destination.")
    elif operation == "register-research":
        from project_commit_article import article_for_handoff

        handoff = bind("handoff", args.handoff)
        key = sha256(encode(handoff))
        prior = article_for_handoff(cp, handoff, key)
        target["id"] = (prior or {}).get("review_id") or (prior or {}).get("source") or "research-" + key
        paths.update(path_name(ref["path"]) for ref in handoff["primary_sources"])
        if args.source_ref:
            facts["source_tip"] = repo.tracking_tip(args.source_ref)
        details["handoff"] = handoff
        checks = ("scientific_acceptance", "research_owner")
        if "delivery" in handoff:
            checks += ("final_article_delivery",)
    elif operation in ("article-policy-adopt", "article-followup"):
        from project_commit_article_operations import ADOPTION, CONFIG, POLICY, followup_actions

        bind("approval", args.approval)
        authority = bind("authority", args.authority)
        bind("configuration", CONFIG)
        if authority.get("actor_kind") == "director":
            details["native_actor"] = authority["actor_id"]
        if operation == "article-policy-adopt":
            from project_commit_owners import current

            bind("policy", args.policy)
            paths.update((POLICY, ADOPTION))
            facts["preimages"] = {path: current(repo, path) for path in (POLICY, ADOPTION)}
            target["id"] = POLICY
            lineage = cp.state.get("article_policy_intents", {}).get(str(repo.root))
            checks = ("separate_publication_policy_authority",)
        else:
            from project_commit_proof import receipt_path

            review = flow.review_row(cp, args.source)
            require(review.get("article_publication", {}).get("state") == "published" and review.get("completion"),
                    "article_local_pending", "Reopen the independent review and verified local publication.")
            source = review["packet"]["source"]
            paths.add(receipt_path(source, review["packet"].get("review_id")))
            paths.update(path for action in followup_actions(review).values() for path in action["changes"])
            facts["review"] = {"source": source, "packet_sha256": review["packet_sha256"],
                               "decision_sha256": review["decision_sha256"],
                               "publication": review["article_publication"]["local"]}
            target["id"] = args.source
            details["review"] = facts["review"]
            checks = ("independent_knowledge_review", "local_publication_readback", "separate_git_followup_authority")
    else:
        require(destination is not None, "push_selection_changed",
                "Bind the current authorized destination before reading it.")
        push, _, _, _ = flow.delivery_context(cp, selected_destination=destination)
        paths.update(_git_paths(repo, push["outgoing"]))
        facts = push
        selected_destination = push["destination"]
        checks = ("verified_git_selection", "selected_delivery_range")
        details["delivery"] = push

    paths.update(ref["path"] for key, ref in files.items() if key != "configuration")
    if operation in ("begin", "register-research") and not reuse_lean_sources:
        exact = files.get("selection" if operation == "begin" else "handoff")
        if exact is not None:
            target.update(exact)

    request = digest({"argv": command, "files": files, "paths": explicit})
    arguments = {"request_sha256": request, "current": facts}
    prior_intent = lineage.get("goal_intent") if lineage else None
    if original is not None:
        require(operation in {"begin", "article-policy-adopt", "article-followup"}
                and prior_intent is not None and prior_intent["decision"] == original
                and prior_intent["request_sha256"] == request,
                "goal_recovery_required", "Select the exact original arguments and current interrupted owner intent.")
        operation = "recover-transaction"
        arguments.update(original=original, transaction_sha256=digest(lineage))
        details["original"] = original
        checks += ("owner_transaction_disposition",)
    elif lineage is not None and operation in {"begin", "article-policy-adopt", "article-followup"}:
        require(not prior_intent, "goal_recovery_required",
                "Reconcile the saved exact goal intent before selecting another operation.")
        require(operation == "article-policy-adopt", "git_transaction_pending",
                "Reconcile the coordinator's prior transaction under its original authority.")

    call = bridge._authority().owner_call(_OWNER, operation, target, arguments, sorted(paths), selected_destination)
    details["input_files"] = files
    return call, request, prior_intent, checks, details, push


def prepare(root, argv, *, paths=(), destination=None, original=None):
    """Read the coordinator target and derive the exact call for a new decision."""
    root = Path(root)
    flow, cp = _open(root)
    args = _selected(root, argv, flow)
    cp.read_state()
    return _proposal(flow, cp, args, paths, destination, original)[0]


def run(root, argv, *, store, reference, observe, verify, paths=(), original=None):
    """Use an enrolled host and the current coordinator's ordinary owner paths."""
    root = Path(root)
    flow, cp = _open(root)
    from project_commit_git import Hold, require

    try:
        require(cp.repo.root == store.root, "goal_commit_project", "Select the current goal's exact project root.")
        args = _selected(root, argv, flow)
        with cp.locked(), bridge.delegated(store, reference, observe=observe, verify=verify,
                                          recovering=original is not None):
            destination = store.show(reference["goal_id"]).mandate["scope"]["destination"]
            proposal = _proposal(flow, cp, args, paths, destination, original)
            call, request, prior, checks, details, push = proposal

            @contextmanager
            def admission():
                with bridge.commit(root, deepcopy(call), checks=checks, details=deepcopy(details)):
                    if push is None:
                        current = _proposal(flow, cp, args, paths, destination, original)
                        require(current[0] == call, "goal_commit_changed",
                                "The current selection or owner inputs changed at admission.")
                    cp.goal_intent = prior if original is not None else {
                        "decision": dict(reference), "call_sha256": digest(call), "request_sha256": request,
                    }
                    yield

            return flow.execute_locked(cp, args, admission=admission, expected_push=push, inputs=details)
    except Hold as exc:
        return exc.result
    except (bridge.DelegationError, GoalError) as exc:
        return {"status": "pending", "code": getattr(exc, "code", "goal_commit_authority"), "message": str(exc)}
    except (AttributeError, IndexError, KeyError, ValueError, TypeError, UnicodeError, OSError) as exc:
        return {"status": "pending", "code": "invalid_or_unavailable_input", "error_type": type(exc).__name__,
                "message": "A selected coordinator input is malformed or unavailable."}


def _matches(journal, call, reference):
    marker = journal.get("goal_intent") if journal else None
    return (marker and marker["decision"] == reference and marker["call_sha256"] == digest(call)
            and call["owner"] == _OWNER)


def observe_delivery(root, call, *, reference):
    """Reopen the selected push journal and its current ref without pushing."""
    flow, cp = _open(root)
    from project_commit_git import Hold, require

    cp.read_state()
    try:
        binding = cp.run_binding()
        journal = binding.get("last_push")
        head, destination = call["target"]["revision"], call["destination"]
        require(call["operation"] == "push" and _matches(journal, call, reference)
                and journal.get("head", journal.get("observed_commit")) == head
                and journal["destination"] == destination,
                "push_intent_unobserved", "No current push journal matches the original goal decision.")
        configured, endpoint = flow.resolve_destination(cp.repo, destination["remote"], destination["ref"])
        require(configured == destination, "remote_changed", "The selected configured push endpoint changed.")
        observed = flow.observe_destination(cp.repo, endpoint, destination["ref"])
        require(observed == head, "push_readback_pending", "The intended commit is absent at the selected destination.",
                observed_commit=observed, destination=destination, head=head)
    except Hold as exc:
        return exc.result
    return {**journal, "status": "delivered", "observed_commit": head, "observed_at": utc_now()}


def observe_commit(root, call, *, reference):
    """Reopen an exact selected source or follow-up commit in the owner checkpoint."""
    _, cp = _open(root)
    from project_commit_git import Hold, require

    cp.read_state()
    try:
        branch, head = cp.repo.head()
        results = [row for row in cp.state["published_git"] if _matches(row, call, reference)]
        require(len(results) == 1, "commit_intent_unobserved", "No single current commit matches this goal decision.")
        row = results[0]
        info = cp.repo.commit_info(row["source"])
        require(row["branch"] == branch and cp.repo.ancestor(row["source"], head)
                and all(row[key] == value for key, value in info.items()),
                "commit_readback_pending", "The selected local commit or branch differs from its owner record.")
        if row["kind"] == "followup":
            from project_commit_proof import verify_followup

            require(verify_followup(cp.repo, cp.project, row["source"]), "commit_readback_pending",
                    "The selected knowledge follow-up proof cannot be reopened.")
    except Hold as exc:
        return exc.result
    return {"status": "committed", "result": row, "observed_at": utc_now()}


def observe_begin(root, call, *, reference):
    """Reopen a coordinator begin that reused existing committed sources."""
    if call["target"]["path"] is not None:
        return observe_commit(root, call, reference=reference)

    _, cp = _open(root)
    from project_commit_git import Hold, require

    cp.read_state()
    try:
        binding = cp.run_binding()
        marker = binding.get("goal_begin")
        head = call["target"]["revision"]
        require(call["operation"] == "begin" and _matches(marker, call, reference)
                and marker["head"] == head and binding["branch"] == call["target"]["id"]
                and binding["destination"] == call["destination"]
                and cp.repo.ancestor(head, cp.repo.head()[1]),
                "begin_intent_unobserved", "No current coordinator binding matches the original goal decision.")
    except Hold as exc:
        return exc.result
    return {"status": "ready", "head": head, "destination": binding["destination"], "observed_at": utc_now()}


def observe_policy(root, call, *, reference):
    """Reopen the adopted policy and its exact separately admitted receipt."""
    _, cp = _open(root)
    from project_commit_article_operations import ADOPTION, POLICY, adopted
    from project_commit_owners import current
    from project_commit_git import Hold, decode_json, require

    cp.read_state()
    try:
        _, policy_sha256, _ = adopted(cp)
        receipt, data = _input(cp, ADOPTION)
        require(call["operation"] == "article-policy-adopt" and call["target"]["id"] == POLICY
                and _matches(decode_json(data), call, reference) and current(cp.repo, POLICY) == policy_sha256,
                "article_policy_readback_pending", "The adopted policy differs from the exact goal operation.")
    except Hold as exc:
        return exc.result
    return {"status": "adopted", "policy": {"path": POLICY, "sha256": policy_sha256}, "receipt": receipt,
            "observed_at": utc_now()}


def research_checkpoint(root, handoff, *, receipts=()):
    """Derive the thin current research link from its existing registration."""
    flow, cp = _open(root)
    from project_commit_article import (
        article_for_handoff, read_record, read_reference, verify_accepted_article, verify_article_source,
    )
    from project_commit_git import digest as sha256, encode, require

    cp.read_state()
    value = read_record(cp.repo, handoff)
    row = article_for_handoff(cp, value, sha256(encode(value)))
    branch, _ = cp.repo.head()
    require(row and (row["worktree"], row["branch"]) == (cp.worktree_key, branch),
            "research_intake_pending", "Reopen the current owner's exact research registration.")
    verify_accepted_article(cp, row, reopen_delivery=False)
    source = row["source"]
    review_id = row.get("review_id", source)
    if source is not None:
        verify_article_source(cp, row)
        owner_review = cp.state["reviews"].get(review_id)
        review = flow.source_status(owner_review)
        gate = review["status"]
        if gate == "complete":
            gate = None if flow.source_complete(cp, review_id, cp.repo.head()[1]) else "followup_unreachable"
        elif review.get("article_publication"):
            from project_commit_article_operations import result_for

            result = result_for(owner_review)
            gate = result.get("code") or result.get("next_step") or gate
    else:
        gate = "awaiting_source_commit"
    for receipt in receipts:
        read_reference(cp.repo, receipt)
    return {"handoff": handoff, "review_id": review_id, "source": source,
            "pending_gate": gate, "receipts": list(receipts)}
