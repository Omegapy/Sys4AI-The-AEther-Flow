"""Immutable recommendation submissions and attributed goal-owner dispositions."""

from dataclasses import dataclass
import re

from goal_state import (
    GoalError, _actor, digest, identifier, require, strict_keys, text, timestamp,
    utc_now, validate_reference,
)


FIELDS = (
    "criterion_id", "route_id", "question", "study", "contribution", "sources", "assumptions",
    "conditions", "dependencies", "alternatives", "cost", "acceptance", "stop_rule", "hypothesis",
    "repeat_basis",
)


@dataclass(frozen=True, kw_only=True)
class RecommendationAssignment:
    """Exact assignment observation from the goal host's native role route."""

    assignment_id: str
    role: str
    author: str
    goal_id: str
    goal_revision: int
    goal_sha256: str
    cycle: int
    evidence: dict
    observed_at: str


class RecommendationProjectionPending(GoalError):
    def __init__(self, reference):
        super().__init__("projection_pending",
                         "Recommendation is durable. Reopen it and repair its generated index.")
        self.reference = reference


def _prefix(store, goal_id):
    store._goal(goal_id)
    return f"RECOMMENDATIONS/{goal_id}"


def read_recommendation(store, goal_id, reference):
    validate_reference(reference)
    prefix = _prefix(store, goal_id)
    pattern = re.escape(prefix) + r"/[A-Za-z0-9][A-Za-z0-9_-]{0,95}/[0-9a-f]{64}\.json"
    require(re.fullmatch(pattern, reference["path"]), "scope", "Expected an exact recommendation version.")
    result, checksum = store._json(reference["path"])
    require(checksum == reference["sha256"] and reference["path"].endswith("/" + checksum + ".json")
            and result.get("schema_version") == 1 and result.get("goal_id") == goal_id,
            "stale_recommendation", "Recommendation source changed.")
    return result


def _proposal(store, snapshot, payload):
    strict_keys(payload, FIELDS, "recommendation")
    identifier(payload["route_id"], "study route identity")
    criterion = snapshot.state["checkpoint"]["criteria"].get(
        identifier(payload["criterion_id"], "criterion identity")
    )
    require(criterion is not None and criterion["status"] != "met",
            "criteria", "A recommendation must contribute to a remaining criterion.")
    for key in ("question", "study", "contribution", "cost", "acceptance", "stop_rule", "hypothesis"):
        text(payload[key], key)
    for key in ("assumptions", "conditions", "dependencies", "alternatives"):
        require(isinstance(payload[key], list), "shape", f"Supply {key} as a list.")
        for value in payload[key]:
            text(value, key)
    store.check_references(payload["sources"], required=True)
    basis = payload["repeat_basis"]
    if basis is not None:
        strict_keys(basis, ("kind", "reason"), "repeat basis")
        require(basis["kind"] in {"new-evidence", "changed-conditions", "distinct-hypothesis"},
                "shape", "Select a materially different basis.")
        text(basis["reason"], "repeat justification")


def _normalized_words(value):
    return " ".join(value.casefold().split())


def _check_repeat(store, snapshot, payload):
    goal_id = snapshot.state["goal_id"]
    for row in snapshot.state["recommendations"].values():
        if row["status"] != "failed":
            continue
        previous = read_recommendation(store, goal_id, row["recommendation"])["proposal"]
        same_question = _normalized_words(payload["question"]) == _normalized_words(previous["question"])
        if previous["route_id"] != payload["route_id"] and not same_question:
            continue
        basis = payload["repeat_basis"]
        require(basis is not None, "repeat", "A failed route needs a materially different basis.")
        if basis["kind"] == "new-evidence":
            distinct = {ref["sha256"] for ref in payload["sources"]} - {
                ref["sha256"] for ref in previous["sources"]
            }
        elif basis["kind"] == "changed-conditions":
            distinct = {_normalized_words(item) for item in payload["conditions"]} != {
                _normalized_words(item) for item in previous["conditions"]
            }
        else:
            distinct = _normalized_words(payload["hypothesis"]) != _normalized_words(previous["hypothesis"])
        require(bool(distinct), "repeat", "The claimed difference is absent from this version.")


def _index(store, goal_id):
    prefix = _prefix(store, goal_id)
    directory = store.root / prefix
    links = ["# Recommendations", ""]
    snapshot = store.show(goal_id)
    store.check_scope_path(prefix)
    if directory.is_dir():
        for bundle in sorted(directory.iterdir()):
            if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]{0,95}", bundle.name):
                continue
            store.check_scope_path(f"{prefix}/{bundle.name}")
            if not bundle.is_dir():
                continue
            for path in sorted(bundle.iterdir()):
                if not re.fullmatch(r"[0-9a-f]{64}\.json", path.name):
                    continue
                pointer = {"path": f"{prefix}/{bundle.name}/{path.name}", "sha256": path.stem}
                version = read_recommendation(store, goal_id, pointer)
                row = snapshot.state["recommendations"].get(path.stem)
                status = row["status"] if row else "submitted"
                links.append(f"- [{bundle.name} v{version['version']}](./{bundle.name}/{path.name}) ({status})")
    store._write(f"{prefix}/INDEX.md", ("\n".join(links) + "\n").encode("utf-8"))
    goals = sorted(path.name for path in (store.root / "RECOMMENDATIONS").iterdir()
                   if re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]{0,95}", path.name)
                   and not store._missing(f"RECOMMENDATIONS/{path.name}/INDEX.md"))
    index = "# Recommendations\n\n" + "\n".join(f"- [{name}](./{name}/INDEX.md)" for name in goals) + "\n"
    store._write("RECOMMENDATIONS/INDEX.md", index.encode("utf-8"))


def _project(store, goal_id, pointer):
    try:
        _index(store, goal_id)
    except (OSError, GoalError) as exc:
        raise RecommendationProjectionPending(pointer) from exc


def rebuild_recommendation_indexes(store, goal_id, expected_revision, expected_sha256):
    """Repair navigation after checking the exact goal. Leave submitted bytes intact."""
    with store._locked():
        store._expect(goal_id, expected_revision, expected_sha256)
        _index(store, goal_id)


def submit_recommendation(store, goal_id, expected_revision, expected_sha256, *, recommendation_id,
                          assignment, actor, proposal, supersedes=None):
    """Accept evidence only from the assigned distinct recommendation author."""
    prefix = _prefix(store, goal_id)
    identifier(recommendation_id, "recommendation identity")
    with store._locked():
        snapshot = store._expect(goal_id, expected_revision, expected_sha256)
        observed = _actor(store, actor)
        binding = snapshot.state["execution"]
        require(snapshot.state["status"] == "active" and not snapshot.state["revoked"],
                "goal_inactive", "The goal is not accepting new recommendations.")
        require(isinstance(assignment, RecommendationAssignment)
                and assignment.role == "recommendations-formulator"
                and assignment.goal_id == goal_id and assignment.goal_revision == snapshot.revision
                and assignment.goal_sha256 == snapshot.sha256
                and assignment.cycle == snapshot.state["checkpoint"]["cycle"]
                and observed["actor"] == assignment.author
                and observed["actor"].startswith(binding["actor"] + "/")
                and observed["generation"] == binding["generation"]
                and observed["session_sha256"] == binding["session_sha256"],
                "actor", "Use the exact current distinct recommendation assignment.")
        identifier(assignment.assignment_id, "recommendation assignment")
        timestamp(assignment.observed_at)
        store.check_reference(assignment.evidence)
        require(store._repository() == snapshot.state["project"], "repository", "Goal worktree binding changed.")
        _proposal(store, snapshot, proposal)
        _check_repeat(store, snapshot, proposal)
        version = 1
        if supersedes is not None:
            previous = read_recommendation(store, goal_id, supersedes)
            require(previous["recommendation_id"] == recommendation_id and supersedes["path"].startswith(
                f"{prefix}/{recommendation_id}/"), "scope", "The predecessor belongs to another recommendation.")
            version = previous["version"] + 1
        value = {"schema_version": 1, "goal_id": goal_id, "goal_revision": snapshot.revision,
                 "goal_sha256": snapshot.sha256, "mandate": snapshot.state["mandate"],
                 "cycle": assignment.cycle, "recommendation_id": recommendation_id, "version": version,
                 "author": assignment.author, "assignment_id": assignment.assignment_id,
                 "observed_at": assignment.observed_at, "assignment_evidence": assignment.evidence,
                 "supersedes": supersedes, "proposal": proposal}
        folder = f"{prefix}/{recommendation_id}"
        pointer = {"path": f"{folder}/{digest(value)}.json", "sha256": digest(value)}
        if not store._missing(pointer["path"]):
            require(read_recommendation(store, goal_id, pointer) == value,
                    "stale_recommendation", "An exact submission already differs.")
            return pointer
        store.check_scope_path(folder)
        for path in (store.root / folder).glob("*.json"):
            if re.fullmatch(r"[0-9a-f]{64}\.json", path.name):
                old = read_recommendation(store, goal_id, {"path": f"{folder}/{path.name}", "sha256": path.stem})
                require(old["version"] < version, "supersession", "Select the latest immutable predecessor.")
        store._object(pointer["path"], value)
        _project(store, goal_id, pointer)
        return pointer


def record_disposition(store, goal_id, expected_revision, expected_sha256, *, actor,
                       recommendation, status, rationale, evidence):
    require(status in {"accepted", "rejected", "revise", "failed", "superseded"},
            "shape", "Select an attributable disposition.")
    text(rationale, "recommendation disposition")
    with store._locked():
        snapshot = store._expect(goal_id, expected_revision, expected_sha256)
        observed = store._authorize_actor(snapshot, actor)
        current = read_recommendation(store, goal_id, recommendation)
        store.check_references(evidence, required=True)
        rows = snapshot.state["recommendations"]
        key = recommendation["sha256"]
        old = rows.get(key)
        if old is None:
            require(status in {"accepted", "rejected", "revise"},
                    "lifecycle", "Record an initial selection or rejection first.")
        else:
            require(status in {"failed", "superseded"} and old["status"] == "accepted",
                    "lifecycle", "Only an accepted recommendation can fail or be superseded.")
        if status == "accepted":
            require(current["goal_revision"] == snapshot.revision
                    and current["goal_sha256"] == snapshot.sha256
                    and current["cycle"] == snapshot.state["checkpoint"]["cycle"]
                    and current["mandate"] == snapshot.state["mandate"],
                    "stale_recommendation", "Use a recommendation for the current goal version.")
            _proposal(store, snapshot, current["proposal"])
            _check_repeat(store, snapshot, current["proposal"])
            require(not any(row["status"] == "accepted" and row["cycle"] == current["cycle"]
                            for row in rows.values()), "lifecycle", "Resolve the selected recommendation first.")
        record = {"schema_version": 1, "recommendation": recommendation, "status": status,
                  "goal_revision": snapshot.revision, "mandate": snapshot.state["mandate"],
                  "actor": observed["actor"], "generation": observed["generation"],
                  "observed_at": utc_now(), "previous": old["disposition"] if old else None,
                  "rationale": rationale, "evidence": evidence}
        pointer = store._object(f"{store._goal(goal_id)}/recommendations/{digest(record)}.json", record)
        updated = store._updated(snapshot, recommendations={**rows, key: {"recommendation": recommendation,
                                  "status": status, "disposition": pointer, "cycle": current["cycle"]}})
        _project(store, goal_id, recommendation)
        return updated
