"""Recount the seven studies' first scientific decisions from recorded Task events.

Run from any directory with Python 3.9 or later:
    python3 check-first-scientific-reviews.py

The adjacent first-scientific-review-events.json contains the 56 original selected
event objects. Optionally pass --project-root PATH to check the selection against
the full live event histories and reopen all 28 original candidate and review
files. Subsequent Task revisions can follow the captured events.
"""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path


EXPECTED_BUNDLE = "6a9b03c4dd4d0dc63a7738554c7891959a07fcb88b75c9ee24685599d4ef7703"
EVENT_DIGEST_FIELDS = ("event_id", "actor", "execution_id", "generation", "kind", "data")
VERDICTS = {"pass": "passed", "passed": "passed", "rejected": "rejected"}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def check_event(event, study, kind):
    body = {key: event[key] for key in EVENT_DIGEST_FIELDS}
    encoded = json.dumps(body, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode()
    require(sha(encoded) == event["sha256"], f"Event digest differs for {event['event_id']}")
    require(event["kind"] == kind and event["actor"] == study["manager"]
            and event["execution_id"] == study["execution_id"], "Different event ownership")
    return event["data"]


def project_file(root, name):
    path = (root / name).resolve()
    require(path.is_relative_to(root) and path.is_file(), f"Missing project source {name}")
    return path


def check_case(study, case, native_actors, ledger, root):
    events = case["events"]
    candidate = check_event(events["candidate"], study, "candidate.record")
    review = check_event(events["review"], study, "review.record")
    require(review["candidate_id"] == candidate["candidate_id"]
            and review["baseline"] == candidate["baseline"]
            and review["round"] == candidate["round"] == 1, "Different candidate or baseline")
    require(events["candidate"]["revision"] < events["review"]["revision"], "Review precedes candidate")
    for key, row in (("solver_launch", candidate), ("reviewer_launch", review)):
        launch = check_event(events[key], study, "assignment.receipt")
        require(launch["assignment_id"] == row["assignment_id"], "Different assignment")
        receipt = launch["receipt"]
        actor = receipt["result"]["task_name"]
        require(receipt["tool"] == "collaboration.spawn_agent" and actor not in native_actors,
                "Missing or reused native participant")
        native_actors.add(actor)
    require(case["artifacts"]["candidate"]["id"] == candidate["artifact_id"]
            and case["artifacts"]["review"]["id"] == review["findings"], "Different registered artifacts")
    originals = {}
    for name, data in (("candidate", candidate), ("review", review)):
        record = case["artifacts"][name]
        reg = record["registered"]
        original = record["file"]
        require(reg["assignment_id"] == data["assignment_id"] and reg["sha256"] == original["sha256"]
                and str(Path(study["ledger_path"]).parent / reg["path"]) == original["path"],
                f"Different registered {name} version")
        if ledger is not None:
            require(ledger["artifacts"][record["id"]] == reg, f"Registration differs for {name}")
            raw = project_file(root, original["path"]).read_bytes()
            require(sha(raw) == reg["sha256"] and len(raw) == reg["size"], f"Different file {name}")
            originals[name] = json.loads(raw)
    field, value = next(iter(case["attributed_report_field"].items()))
    require(len(case["attributed_report_field"]) == 1 and VERDICTS[value.lower()] == review["outcome"],
            "The reviewer field and registered outcome differ")
    if ledger is not None:
        require(all(event in ledger["events"] for event in events.values()), "The source ledger differs")
        candidates = [e for e in ledger["events"] if e["kind"] == "candidate.record"
                      and e["data"]["assignment_id"] == candidate["assignment_id"] and e["data"]["round"] == 1]
        reviews = [e for e in ledger["events"] if e["kind"] == "review.record"
                   and e["data"]["candidate_id"] == candidate["candidate_id"]]
        require(min(candidates, key=lambda e: e["revision"]) == events["candidate"]
                and min(reviews, key=lambda e: e["revision"]) == events["review"],
                "A later candidate or review was substituted")
        require(originals["review"][field] == value, "Reviewer document has a different verdict")
        for launch_key, data, function in (("solver_launch", candidate, "solver"),
                                           ("reviewer_launch", review, "reviewer")):
            assignment = ledger["assignments"][data["assignment_id"]]
            require(assignment["function"] == function and assignment["subtask_id"] == "science"
                    and assignment["native_id"] == events[launch_key]["data"]["receipt"]["result"]["task_name"],
                    "Different scientific assignment")
            require(all(assignment["settings"][k] == v for k, v in case["effective_settings"].items()),
                    "Different recorded model settings")
    return review["outcome"]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--events", type=Path,
                        default=Path(__file__).with_name("first-scientific-review-events.json"))
    parser.add_argument("--project-root", type=Path, help="Also verify original Task history and file bytes.")
    args = parser.parse_args()
    root = args.project_root.resolve() if args.project_root else None
    raw = args.events.read_bytes()
    packet = json.loads(raw)
    studies = packet["studies"]
    require(packet["schema_version"] == 1 and [s["study"] for s in studies] == list(range(1, 8)),
            "Different study cohort")
    outcomes = Counter()
    actors = set()
    settings = set()
    individual = []
    for study in studies:
        ledger = None
        if root is not None:
            original = json.loads(project_file(root, study["ledger_path"]).read_bytes())
            require(original["task_id"] == study["task_id"]
                    and original["revision"] >= study["ledger_revision_inspected"], "Different Task")
            ledger = original["orchestration"]
            solvers = {a["assignment_id"] for a in ledger["assignments"].values()
                       if a["function"] == "solver" and a["subtask_id"] == "science"}
            require(solvers == {c["events"]["candidate"]["data"]["assignment_id"] for c in study["cases"]},
                    "Study has a different scientific cohort")
        require(len(study["cases"]) == 2, "A study needs both initial candidates")
        counts = Counter()
        for case in study["cases"]:
            counts[check_case(study, case, actors, ledger, root)] += 1
            settings.add((case["effective_settings"]["model"], case["effective_settings"]["effort"]))
        outcomes.update(counts)
        individual.append({"study": study["study"], "outcomes": dict(counts)})
    require(sha(raw) == EXPECTED_BUNDLE, "The selected study packet has different bytes")
    print(json.dumps({"studies": individual, "first_outcomes": dict(outcomes),
                      "selected_events": 4 * sum(outcomes.values()), "distinct_native_participants": len(actors),
                      "model_and_effort": sorted(settings), "checked_original_files": 2 * sum(outcomes.values()) if root else 0},
                     sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
