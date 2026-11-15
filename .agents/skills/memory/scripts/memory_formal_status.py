"""Read the selected Aether-Flow formal-status projection as owner evidence data."""
from pathlib import PurePosixPath
import re

from memory_core import decode_json_yaml, digest, exact, reject_sensitive, sha256
from memory_evidence import read_task
from memory_paths import MemoryError, corpus_allowed, relative_path, require, safe_read_bytes

STATUS_PATH = "Research/formal-status.json"
PILOT_SOURCE = "aether-flow-ontology/lean/AEtherFlow/GRBenchmark/RestSpace.lean"
PROJECT_ID = "sys4ai-the-aether-flow"
TASK_PATH = "Tasks/Task-full-lean-4-and-typst-migration-2026-10-10--66C3AADA/task.json"
TASK_ID = "TASK-20261010-66C3AADA"
EXECUTION = "EXEC-LEAN-TYPST-20261010"
GENERATION = 6
PRODUCERS = (
    ("KNOWLEDGE-INTEGRATION", "G6-KNOWLEDGE-INTEGRATION-WORKER",
     "G6-RESULT-KNOWLEDGE-INTEGRATION-R1", "G6-KNOWLEDGE-INTEGRATION-FORMAL-STATUS"),
    ("MEMORY-FORMATS", "G6-MEMORY-FORMATS-WORKER", "G6-RESULT-MEMORY-FORMATS-R1", "G6-MEMORY-FORMATS-FORMAL-STATUS"),
)
DIMENSIONS = ("statement", "proof", "scientific_review", "correspondence", "delivery")
STATES = {"current", "stale", "unavailable", "historical", "unverified"}
RECORD_LIMIT = 65_536
BASIS_LIMIT = 2_000_000
PILOT_REVIEW_DIRECTORY = PurePosixPath(TASK_PATH).parent / (
    "artifacts/orchestration/work/G6-FOUNDATIONS-RB/round6/ordered-projector-review-r1792"
)
PILOT_REVIEW_INPUTS = {
    str(PILOT_REVIEW_DIRECTORY / name)
    for name in (
        "scientific_review.json", "nonvacuity_review.json",
        "scientific-review-details.json", "nonvacuity-review-details.json",
        "independent-typed-and-witness-inspection.json", "first-current-assessment.json",
    )
}
PILOT_PUBLICATION_INPUTS = {
    "aether-flow-ontology/publication/shared/paper.typ",
    "aether-flow-ontology/publication/shared/bibliography.yml",
}


def selected(config, path):
    return path in config["corpus"]["include"] and corpus_allowed(path, config)


def enabled(config):
    return config["project"]["id"] == PROJECT_ID and selected(config, STATUS_PATH)


def _ref(value):
    exact(value, ("path", "sha256"))
    relative_path(value["path"])
    digest(value["sha256"])
    return value


def _text_list(rows, maximum, length):
    require(isinstance(rows, list) and len(rows) <= maximum and
            all(isinstance(row, str) and row.strip() and len(row) <= length for row in rows),
            "formal_status_shape", "Formal status text is out of bounds.")


def _producer(root):
    state, _ = read_task(root, TASK_PATH)
    orchestration = state["orchestration"]
    require(state["task_id"] == TASK_ID and orchestration["execution_id"] == EXECUTION
            and type(orchestration["generation"]) is int and orchestration["generation"] == GENERATION,
            "formal_status_owner", "The exact formal status execution is unavailable.")
    selected = next((spec for spec in PRODUCERS if spec[0] in orchestration["subtasks"]), None)
    if selected is None:
        return None
    subtask_id, assignment_id, result_id, artifact_id = selected
    subtask = orchestration["subtasks"][subtask_id]
    result = orchestration["results"].get(result_id, {})
    producer = orchestration["assignments"].get(assignment_id, {})
    require(producer.get("generation") == GENERATION and producer.get("state") == "completed"
            and producer.get("subtask_id") == subtask_id and producer.get("function") == "worker"
            and producer.get("native_receipt") and producer.get("role_reads")
            and result.get("assignment_id") == assignment_id and subtask.get("verified"),
            "formal_status_owner", "No exact completed result exists for the selected formal status producer.")
    verification = subtask["verified"][-1]
    require(verification["result_id"] == result_id
            and verification["baseline"] == subtask["digest"] == result["baseline"]
            and verification["round"] == subtask["round"] == result["round"],
            "formal_status_owner", "The projection is outside the currently verified owner round.")

    events = [event for event in orchestration["events"]
              if event["execution_id"] == EXECUTION and event["generation"] == GENERATION
              and event["actor"] == orchestration["writer"] and event["kind"] in ("result.record", "subtask.verify")]
    registered = [event for event in events if event["kind"] == "result.record"
                  and orchestration["assignments"][event["data"]["assignment_id"]]["subtask_id"] == subtask_id
                  and event["data"]["baseline"] == verification["baseline"] and event["data"]["round"] == verification["round"]]
    require(registered and registered[-1]["data"] == result and any(
        event["kind"] == "subtask.verify" and event["data"] == verification
        and event["revision"] > registered[-1]["revision"] for event in events
    ), "formal_status_owner", "No matching canonical result and verification events.")
    rows = orchestration["artifacts"]
    require(artifact_id in result["artifact_ids"] and artifact_id in verification["artifacts"]
            and artifact_id in rows, "formal_status_owner", "No verified exact projection artifact.")
    artifact = rows[artifact_id]
    require(artifact["generation"] == GENERATION and artifact["assignment_id"] == assignment_id
            and artifact["path"] == f"artifacts/orchestration/{artifact_id}.json",
            "formal_status_owner", "The projection artifact belongs to a different owner or generation.")
    archived = (PurePosixPath(TASK_PATH).parent / artifact["path"]).as_posix()
    raw = safe_read_bytes(root, archived, max_bytes=RECORD_LIMIT)
    require(len(raw) == artifact["size"] and sha256(raw) == artifact["sha256"],
            "formal_status_owner", "The projection artifact could not be reopened exactly.")
    return raw, {"execution_id": EXECUTION, "generation": GENERATION, "subtask_id": subtask_id,
                 "result_id": result_id, "artifact_id": artifact_id}


def _basis(row):
    exact(row, ("reference", "affects"))
    reference = _ref(row["reference"])
    path = reference["path"]
    require((path in PILOT_REVIEW_INPUTS or path in PILOT_PUBLICATION_INPUTS or path.startswith((
                "aether-flow-ontology/lean/", "Research/Problems/observer-rest-projector/",
                "Verification/aether-lean-typst-migration/" + TASK_ID + "/", "control_records/physics/",
                "tools/physics/", "Policies/physics-", ".sys4ai/physics/runtime/")))
            and path != STATUS_PATH and ".lake" not in PurePosixPath(path).parts,
            "formal_status_scope", "The private digest basis includes an unselected source class.")
    affects = row["affects"]
    require(isinstance(affects, list) and affects and all(x in DIMENSIONS for x in affects)
            and len(set(affects)) == len(affects), "formal_status_shape", "The input has an invalid status scope.")
    return reference, affects


def _read(root, config):
    selection_raw = safe_read_bytes(root, STATUS_PATH, max_bytes=4096)
    selection = decode_json_yaml(selection_raw)
    exact(selection, ("schema_version", "kind", "project_id", "source_path"))
    require(type(selection["schema_version"]) is int and selection["schema_version"] == 1
            and selection["kind"] == "formal_status_selection" and selection["project_id"] == PROJECT_ID
            and selection["source_path"] == PILOT_SOURCE,
            "formal_status_scope", "The current formal status selection is invalid.")
    produced = _producer(root)
    if produced is None:
        return {"status": "unverified"}
    raw, owner = produced
    reject_sensitive(raw.decode("utf-8"))
    report = decode_json_yaml(raw)
    exact(report, ("schema_version", "kind", "project_id", "owner", "generator", "validation", "source",
                   "module", "domain", "declarations", "assumptions", "limits", "input_basis"))
    require(type(report["schema_version"]) is int and report["schema_version"] == 1
            and report["kind"] == "formal_status_projection" and report["project_id"] == PROJECT_ID,
            "formal_status_shape", "The formal status projection identity is invalid.")
    require(report["owner"] == owner and type(report["owner"]["generation"]) is int,
            "formal_status_owner", "The report does not match its verified Task owner.")
    source = _ref(report["source"])
    require(source["path"] == PILOT_SOURCE and selected(config, source["path"]),
            "formal_status_scope", "The formal source is not exactly selected.")
    require(isinstance(report["module"], str) and re.fullmatch(r"[A-Za-z0-9_.]{1,200}", report["module"])
            and report["domain"] in ("source_ontology", "adopted_gr_benchmark", "explicit_reconstruction"),
            "formal_status_shape", "The formal module or scientific domain is invalid.")
    for key, count, length in (("assumptions", 10, 300), ("limits", 10, 500)):
        _text_list(report[key], count, length)
    declarations = report["declarations"]
    require(isinstance(declarations, list) and 0 < len(declarations) <= 40,
            "formal_status_shape", "The selected declarations exceed the read bound.")
    by_name = {}
    for row in declarations:
        exact(row, ("name", "start_line", "end_line", "disposition", "observations"))
        require(isinstance(row["name"], str) and re.fullmatch(r"[A-Za-z0-9_.]{1,200}", row["name"])
                and row["name"] not in by_name and type(row["start_line"]) is int and type(row["end_line"]) is int
                and 0 < row["start_line"] <= row["end_line"]
                and row["disposition"] in ("formalized_checked", "formalized_conditional", "formal_statement_only"),
                "formal_status_shape", "A selected declaration identity, line span or disposition is invalid.")
        by_name[row["name"]] = row
        exact(row["observations"], DIMENSIONS)
        for observation in row["observations"].values():
            exact(observation, ("state", "applicability"))
            require(isinstance(observation["state"], str) and re.fullmatch(r"[a-z_]{1,80}", observation["state"])
                    and observation["applicability"] in STATES,
                    "formal_status_shape", "A recorded dimension observation is invalid.")

    items = report["input_basis"]
    require(isinstance(items, list) and 1 <= len(items) <= 80,
            "formal_status_shape", "The selected local basis exceeds its record bound.")
    basis = [_basis(row) for row in items]
    keys = {key["path"].casefold() for key, _ in basis}
    immutable = [source, _ref(report["generator"]), _ref(report["validation"])]
    all_dimensions = set(DIMENSIONS)
    require(len(keys) == len(basis) and all(any(ref == key and set(affects) == all_dimensions
                                              for key, affects in basis) for ref in immutable),
            "formal_status_scope", "The exact source, generator and validation must bind every status dimension.")
    check = {key: "current" for key in DIMENSIONS}
    remaining, source_raw = BASIS_LIMIT, None
    for reference, affects in basis:
        try:
            data = safe_read_bytes(root, reference["path"], max_bytes=remaining)
        except MemoryError:
            for dim in affects:
                if check[dim] == "current":
                    check[dim] = "unavailable"
            continue
        remaining -= len(data)
        if sha256(data) != reference["sha256"]:
            check.update({dim: "stale" for dim in affects})
        elif reference == source:
            source_raw = data

    if source_raw is not None:
        count = len(source_raw.decode("utf-8").splitlines())
        require(all(row["end_line"] <= count for row in declarations), "formal_status_shape",
                "An accepted declaration locator exceeds the selected source.")
    require(safe_read_bytes(root, STATUS_PATH, max_bytes=4096) == selection_raw,
            "formal_status_owner", "The formal status selection changed during observation.")
    visible = {key: report[key] for key in ("source", "module", "domain", "assumptions", "limits", "declarations")}
    return {**visible, "path": STATUS_PATH, "sha256": sha256(raw), "selection_sha256": sha256(selection_raw),
            "local_basis": check,
            "freshness_scope": "Selected local bytes rechecked. Full proof, review and delivery observations were recorded separately by their owners."}


def read_status(root, config):
    if not enabled(config):
        return {"status": "unverified"}
    try:
        report = _read(root, config)
    except (MemoryError, ValueError, TypeError, KeyError, OSError, RecursionError):
        return {"status": "unavailable"}
    if "local_basis" not in report:
        return report
    states = set(report["local_basis"].values())
    status = "stale" if "stale" in states else "unavailable" if "unavailable" in states else "current"
    return {**report, "status": status}
