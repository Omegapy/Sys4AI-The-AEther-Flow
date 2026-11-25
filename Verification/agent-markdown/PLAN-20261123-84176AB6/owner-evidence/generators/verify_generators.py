from __future__ import annotations

from collections import Counter
from copy import deepcopy
from dataclasses import replace
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import json
import re
import sys

ROOT = Path("/Volumes/P-SSD/AngryOwl/Sys4AI/Projects/Sys4AI-The-AEther-Flow").resolve()
WORK = Path(__file__).resolve().parent
FROZEN = WORK / "frozen"
if WORK != Path("/tmp/aether-markdown.yRy9SLOs/independent/generated").resolve():
    raise RuntimeError("Unexpected evidence directory.")

PLAN_DIR = Path("Implementation_Plans/Plan_aether-flow-compact-agent-markdown_2026-11-23_84176AB6")
TRD_DIR = Path("TRDs")
TASK_DIR = Path("Tasks")
TASK_NAMES = (
    "Task-implement-human-readable-writing-in-ther-flow-2026-11-23--CBC11726",
    "Task-qualify-60-second-native-physics-runner-cleanup-2026-11-14--8242A6AF",
    "Task-verify-retained-formal-records-from-relocated-clones-2026-11-15--2A6A0F5D",
)
TASK_PKG = Path(".agents/skills/agent-task")
PLAN_PKG = Path(".agents/skills/to-implementation-plan")
TRD_PKG = Path(".agents/skills/to-trd")
OWNER_FILES = {
    TASK_PKG: (
        "scripts/task_state.py", "scripts/orchestration_state.py",
        "scripts/native_observations.py", "scripts/publication_evidence.py",
        "assets/TASK.md.template", "assets/INDEX.md.template", "assets/Task-Response.md.template",
        "references/task-system-contract.md",
    ),
    PLAN_PKG: (
        "scripts/plan_state.py", "assets/plan-overview-template.md", "assets/phase-template.md",
        "assets/traceability-template.md", "references/plan-contract.md",
    ),
    TRD_PKG: ("scripts/trd.py", "assets/trd-body-template.md", "references/trd-contract.md"),
}
REQUIRED_READS = (
    "SOUL.md", "Roles/project-sub-agent/AGENTS.md", "Roles/project-sub-agent/ROLE.md",
    "SPECS.md", "Policies/physics-research.md", "Policies/physics-publication.md",
)
PLACEHOLDER = re.compile(r"\{\{[^{}\r\n]+\}\}")
LINK = re.compile(r"\[([^\]\n]+)\]\((<[^>\n]+>|[^()\n]+)\)")


def digest(raw: bytes) -> str:
    return sha256(raw).hexdigest()


def write_local(path: Path, raw: bytes) -> None:
    if not path.resolve().is_relative_to(WORK):
        raise RuntimeError(f"Refusing write outside evidence directory: {path}")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(raw)


def freeze(path: Path) -> bytes:
    target = FROZEN / path
    if target.is_file():
        return target.read_bytes()
    raw = (ROOT / path).read_bytes()
    write_local(target, raw)
    return raw


def load_owner(name: str, path: Path):
    spec = spec_from_file_location(name, FROZEN / path)
    module = module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def one_row(text: str, identity: str) -> str:
    return next(line for line in text.splitlines() if line.startswith(f"| {identity} |"))


def exact_link(output: Path, target: str, expected: Path) -> None:
    relative = Path(target)
    assert target == str(relative) and ".." not in relative.parts and not relative.is_absolute()
    assert (output.parent / relative).resolve(strict=True) == expected.resolve(strict=True)
    current = output.parent
    for element in relative.parts:
        assert element in {entry.name for entry in current.iterdir()}, (target, element)
        current /= element


def check_markdown(raw: bytes, path: Path) -> str:
    text = raw.decode("utf-8")
    assert not text.startswith("\ufeff") and "\r" not in text
    assert text.endswith("\n") and not text.endswith("\n\n"), path
    assert not PLACEHOLDER.search(text), (path, PLACEHOLDER.search(text))
    return text


def section(text: str, heading: str) -> str:
    match = re.search(rf"^## {re.escape(heading)}\n\n(.*?)(?=\n## |\Z)", text, re.M | re.S)
    assert match is not None, heading
    return match.group(1).strip()


def frozen_response_inputs(owner, state: dict, path: Path, text: str) -> tuple:
    table, errors = owner.parse_response_text(path, text)
    assert not errors, errors
    response = state["last_response"]
    assert table["Task ID"] == state["task_id"] and table["Status after"] == state["status"]
    assert table["Response ID"] == response["response_id"] and table["Timestamp"] == response["created_at"]
    assert table["Thread reference"] == "Not available" and table["Supersedes"] == "None"
    orchestration = re.fullmatch(
        r"Actor: ([^;]+); execution: ([^;]+); generation: (\d+); writer after: (.+)\.",
        section(text, "Orchestration receipt"),
    )
    assert orchestration is not None
    actor, execution, generation, writer = orchestration.groups()
    assert writer == state["orchestration"]["writer"]
    assert execution == state["orchestration"]["execution_id"]
    assert int(generation) == state["orchestration"]["generation"]
    relevant_files = []
    for row in section(text, "Relevant files").splitlines():
        file = re.fullmatch(r"- `([^`]+)` - (.+)", row)
        assert file is not None, row
        relevant_files.append({"path": file[1], "note": file[2]})
    payload = {
        "work_completed": [
            line.removeprefix("- ") for line in section(text, "Work completed this turn").splitlines()
        ],
        "verification_evidence": [
            line.removeprefix("- ") for line in section(text, "Verification and evidence").splitlines()
        ],
        "user_response_summary": section(text, "User-facing response summary"),
        "relevant_files": relevant_files,
        "actor": actor,
        "execution_id": execution,
        "generation": int(generation),
    }
    return ({"status": table["Status before"]}, state, payload, response["response_id"], response["created_at"])


def find_digest_paths(value, wanted: set[str], result: dict[str, set[str]]) -> None:
    if isinstance(value, list):
        for item in value:
            find_digest_paths(item, wanted, result)
    elif isinstance(value, dict):
        path = value.get("path")
        if isinstance(path, str) and path in wanted and isinstance(value.get("sha256"), str):
            result.setdefault(path, set()).add(value["sha256"])
        for item in value.values():
            find_digest_paths(item, wanted, result)


def main() -> None:
    for path in REQUIRED_READS:
        freeze(Path(path))
    for owner_dir, paths in OWNER_FILES.items():
        for path in paths:
            freeze(owner_dir / path)
    for name in TASK_NAMES:
        folder = TASK_DIR / name
        state = json.loads(freeze(folder / "task.json"))
        freeze(folder / "TASK.md")
        freeze(folder / state["last_response"]["path"])
    for path in (TASK_DIR / "INDEX.md", PLAN_DIR.parent / "INDEX.md", TRD_DIR / "INDEX.md"):
        freeze(path)
    trd_paths = sorted(path.relative_to(ROOT) for path in (ROOT / TRD_DIR).glob("trd_*.md"))
    for path in trd_paths:
        freeze(path)

    inputs = {
        str(path.relative_to(FROZEN)): digest(path.read_bytes())
        for path in sorted(FROZEN.rglob("*")) if path.is_file()
    }
    initial_drift = {
        path: digest((ROOT / path).read_bytes())
        for path, expected in inputs.items()
        if digest((ROOT / path).read_bytes()) != expected
    }
    task = load_owner("isolated_task_renderer", TASK_PKG / "scripts/task_state.py")
    plan = load_owner("isolated_plan_renderer", PLAN_PKG / "scripts/plan_state.py")
    trd = load_owner("isolated_trd_renderer", TRD_PKG / "scripts/trd.py")
    task_index_frozen = (FROZEN / TASK_DIR / "INDEX.md").read_text()
    task_index_timestamp = re.search(r"^- Generated: (.+)$", task_index_frozen, re.M)[1]
    plan_index_frozen = (FROZEN / PLAN_DIR.parent / "INDEX.md").read_text()
    source_report = {}
    runs: list[dict[str, dict]] = []

    for turn in (1, 2):
        out = WORK / f"render-{turn}"
        outputs = {}

        def emit(path: Path, raw: bytes, baseline: Path | None = None, *, mode: str = "exact") -> str:
            text = check_markdown(raw, path)
            write_local(out / path, raw)
            record = {"sha256": digest(raw), "bytes": len(raw), "comparison": mode}
            if baseline:
                baseline_bytes = (FROZEN / baseline).read_bytes()
                record["baseline_sha256"] = digest(baseline_bytes)
                if mode == "exact":
                    record["equals_baseline"] = raw == baseline_bytes
            outputs[str(path)] = record
            return text

        states = []
        task_checks = []
        for name in TASK_NAMES:
            folder = TASK_DIR / name
            state = json.loads((FROZEN / folder / "task.json").read_bytes())
            states.append(state)
            path = folder / "TASK.md"
            text = emit(path, task.render_task_markdown(state).encode(), path)
            assert f"| Task ID | {state['task_id']} |" in text
            assert f"| Revision | {state['revision']} |" in text
            assert f"| Status | {state['status']} |" in text
            latest = state["last_response"]
            link = next((label, target) for label, target in LINK.findall(text) if label == latest["response_id"])
            response_path = folder / latest["path"]
            response_bytes = (FROZEN / response_path).read_bytes()
            write_local(out / response_path, response_bytes)
            exact_link(out / path, link[1], out / response_path)
            response_text = response_bytes.decode()
            table, findings = task.parse_response_text(FROZEN / folder / latest["path"], response_text)
            assert not findings and table["Task ID"] == state["task_id"]
            assert table["Response ID"] == latest["response_id"] and table["Timestamp"] == latest["created_at"]
            task_checks.append({
                "task_id": state["task_id"], "schema": state["schema_version"],
                "revision": state["revision"], "status": state["status"], "response": latest["response_id"],
                "link": link[1],
            })

        index_path = TASK_DIR / "INDEX.md"
        text = emit(index_path, task.render_index_markdown(states, task_index_timestamp).encode(), index_path, mode="sampled rows")
        for state in states:
            row = one_row(text, state["task_id"])
            assert row == one_row(task_index_frozen, state["task_id"])
            label, target = LINK.search(row).groups()
            assert label == state["last_response"]["response_id"]
            exact_link(out / index_path, target, out / TASK_DIR / state["folder_name"] / state["last_response"]["path"])

        exemplar = states[1]
        exemplar_path = TASK_DIR / exemplar["folder_name"] / exemplar["last_response"]["path"]
        response_args = frozen_response_inputs(task, exemplar, exemplar_path, (FROZEN / exemplar_path).read_text())
        response = emit(exemplar_path, task.render_response_markdown(*response_args).encode(), exemplar_path)
        evidence_locators = [entry["path"] for entry in response_args[2]["relevant_files"]]
        for evidence in evidence_locators:
            assert f"`{evidence}`" in response
        digest_refs = {}
        find_digest_paths(exemplar["orchestration"], set(evidence_locators), digest_refs)
        task_checks[1]["response_evidence_locators"] = evidence_locators
        task_checks[1]["locators_with_canonical_hashes"] = {
            path: sorted(hashes) for path, hashes in sorted(digest_refs.items())
        }

        canonical_path = FROZEN / PLAN_DIR / "plan.json"
        raw = canonical_path.read_bytes()
        model = plan.decode_json_bytes(raw, "frozen compact plan")
        assert raw == plan.canonical_bytes(model)
        root_stat = ROOT.stat()
        plan_context = plan.Context(ROOT, ROOT / PLAN_DIR.parent, (root_stat.st_dev, root_stat.st_ino))
        plan.ensure_structurally_valid(model, plan_context, directory_name=PLAN_DIR.name,
                                       input_context=False, check_snapshot=True)
        stat = canonical_path.parent.stat()
        record = plan.PlanRecord(PLAN_DIR.name, canonical_path.parent, canonical_path,
                                 model, raw, digest(raw), (stat.st_dev, stat.st_ino))
        projections = plan.expected_plan_projections(record)
        assert set(projections) == {
            *(FROZEN / PLAN_DIR).glob("*.md"), *(FROZEN / PLAN_DIR / "phases").glob("*.md")
        }
        overview_path = PLAN_DIR / "PLAN.md"
        trace_path = PLAN_DIR / "TRACEABILITY.md"
        for generated, generated_contents in sorted(projections.items()):
            path = generated.relative_to(FROZEN)
            text = emit(path, generated_contents, path)
            revision = "| Revision | " if path == overview_path else "| Canonical revision | "
            assert f"{revision}{model['revision']} |" in text and model["plan_id"] in text, path
        overview = projections[FROZEN / overview_path].decode()
        assert f"| Canonical SHA-256 | `{digest(raw)}` |" in overview
        assert f"| Status | `{model['status']}` |" in overview
        trace = projections[FROZEN / trace_path].decode()
        for source in model["sources"]:
            assert f"| `{source['source_id']}` |" in overview and f"| `{source['source_id']}` |" in trace
            if source["locator"] is not None:
                assert plan.md_cell(source["locator"]) in overview
            if source["digest"] is not None:
                assert plan.md_cell(source["digest"]) in overview
        for fact in model["project"]["baseline_facts"]:
            assert plan.md_cell(fact["evidence_locator"]) in overview
        for requirement in model["requirements"]:
            assert f"| `{requirement['requirement_id']}` |" in overview
            assert f"| `{requirement['requirement_id']}` |" in trace
        for phase in model["phases"]:
            path = next(path for path in projections if path.name.startswith(phase["phase_id"] + "_"))
            text = projections[path].decode()
            assert f"# {phase['phase_id']} -" in text
            assert f"| Phase status | `{phase['status']}` |" in text
            for task_id in phase["task_ids"]:
                assert f"## {task_id} -" in text and f"| `{task_id}` |" in trace
        plan_index_path = PLAN_DIR.parent / "INDEX.md"
        index = emit(plan_index_path, plan.render_index([record]), plan_index_path, mode="sampled row")
        assert one_row(index, f"`{model['plan_id']}`") == one_row(plan_index_frozen, f"`{model['plan_id']}`")

        fixture = deepcopy(model)
        fixture_task = next(item for item in fixture["tasks"] if item["task_id"] == "TASK-016")
        relative_locator = "fixtures/planned-check.md"
        fixture_task["evidence"].append({
            "evidence_id": "EVID-001",
            "timestamp": model["updated_at"],
            "evidence_type": "planned_check",
            "result_status": "planned",
            "verification_level": "planned",
            "observation_source": "agent",
            "target_digest": plan.target_definition_digest(fixture_task, "task", fixture),
            "description": "Synthetic rendering fixture for a plan evidence row",
            "observed_result": "Synthetic planned check",
            "locator_or_command": relative_locator,
        })
        fixture_phase = next(item for item in fixture["phases"] if item["phase_id"] == fixture_task["phase_id"])
        fixture_output = Path("fixture") / PLAN_DIR / "phases" / "phase-with-planned-evidence.md"
        fixture_target = fixture_output.parent / relative_locator
        write_local(out / fixture_target, b"# Synthetic relative locator target\n")
        fixture_text = emit(fixture_output, plan.render_phase(fixture, fixture_phase), mode="synthetic phase")
        fixture_evidence = fixture_task["evidence"][0]
        fixture_row = one_row(fixture_text, "`EVID-001`")
        assert relative_locator in fixture_row and fixture_evidence["target_digest"] in fixture_row
        assert "| planned_check | planned | planned |" in fixture_row
        assert (out / fixture_output.parent / relative_locator).resolve(strict=True) == (out / fixture_target).resolve(strict=True)

        records = []
        trd_checks = []
        for path in trd_paths:
            trd_raw = (FROZEN / path).read_bytes()
            item = trd.parse_document(FROZEN / path, trd_raw)
            records.append(item)
            rendered = trd.render_document(item.meta, item.body).encode()
            text = emit(path, rendered, path)
            reloaded = trd.parse_document(FROZEN / path, rendered)
            assert reloaded.meta == item.meta and reloaded.requirements == item.requirements
            assert reloaded.body == item.body
            trd_checks.append({
                "path": str(path), "id": item.meta["trd_id"],
                "revision": item.meta["revision"], "status": item.meta["status"],
                "requirements": [entry["id"] for entry in item.requirements],
                "body_links": len(LINK.findall(item.body)),
            })
            assert LINK.findall(text) == LINK.findall(trd_raw.decode())
        index_path = TRD_DIR / "INDEX.md"
        index = emit(index_path, trd.render_index(records).encode(), index_path)
        for record in records:
            row = one_row(index, record.meta["trd_id"])
            assert row.endswith(f"| {record.meta['revision']} |")
            assert f"| {record.meta['status']} |" in row
            _, target = LINK.search(row).groups()
            exact_link(out / index_path, target, out / TRD_DIR / record.path.name)
        compact = next(item for item in records if item.meta["trd_id"] == "TRD-20261123-1DC73B68")
        assert {entry["id"] for entry in compact.requirements} == {row["requirement_id"] for row in model["requirements"]}

        source_report = {
            "tasks": task_checks,
            "task_index_sampled_generation_timestamp": task_index_timestamp,
            "plan": {
                "id": model["plan_id"], "revision": model["revision"], "status": model["status"],
                "sha256": digest(raw), "sources": len(model["sources"]),
                "requirements": len(model["requirements"]), "phases": len(model["phases"]),
                "tasks": len(model["tasks"]), "baseline_facts": len(model["project"]["baseline_facts"]),
                "canonical_evidence_records": sum(len(record["evidence"]) for record in model["tasks"] + model["requirements"]),
                "fixture_row": fixture_row,
            },
            "trds": trd_checks,
        }
        runs.append(outputs)

    assert runs[0] == runs[1]
    for path in runs[0]:
        assert (WORK / "render-1" / path).read_bytes() == (WORK / "render-2" / path).read_bytes(), path
    final_drift = {}
    for path, expected in inputs.items():
        frozen_digest = digest((FROZEN / path).read_bytes())
        assert frozen_digest == expected, path
        current = digest((ROOT / path).read_bytes())
        if current != expected:
            final_drift[path] = current
    comparison_counts = Counter(item["comparison"] for item in runs[0].values())
    failures = [path for path, item in runs[0].items() if item.get("equals_baseline") is False]
    result = {
        "runtime": sys.version.split()[0],
        "frozen_inputs_sha256": inputs,
        "initial_live_drift_from_frozen": initial_drift,
        "final_live_drift_from_frozen": final_drift,
        "frozen_sources_unchanged": True,
        "two_renders_byte_identical": True,
        "comparison_counts": comparison_counts,
        "mismatches_against_frozen_bytes": failures,
        "source_checks": source_report,
        "outputs": runs[0],
    }
    write_local(WORK / "observations.json", (json.dumps(result, indent=2, ensure_ascii=False) + "\n").encode())
    print(json.dumps({key: result[key] for key in (
        "runtime", "initial_live_drift_from_frozen", "final_live_drift_from_frozen",
        "comparison_counts", "mismatches_against_frozen_bytes",
    )}, indent=2))
    if failures:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
