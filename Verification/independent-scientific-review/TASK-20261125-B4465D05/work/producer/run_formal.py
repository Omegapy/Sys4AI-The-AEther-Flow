"""Fresh, selected review evidence using the existing admitted producer.

Run from the project root under the active Task binding. Each stage has a unique
owner folder. On continuation the driver reopens immutable existing outcomes.
Pass "audit" for structural type and dependency readback after the native runs.
"""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path.cwd()
sys.path.insert(0, str(ROOT / "tools/physics"))
import formal_check as formal
import run_confined as native
from source_records import admitted_scope, reference, task_record, RecordError

TASK = "TASK-20261125-B4465D05"
TASK_PATH = next((ROOT / "Tasks").glob("*--B4465D05/task.json")).relative_to(ROOT)
ACTOR = "/root/review_manager/producer"
BINDING = {"task_path": str(TASK_PATH), "assignment": "producer", "actor": ACTOR,
           "execution": "independent-review-20261125", "generation": 1}
REVIEW = ROOT / "Verification/independent-scientific-review" / TASK
OUT = REVIEW / "work/producer"
SCOPE = ROOT / "Verification/aether-lean-typst-migration" / TASK / "work/producer"
SOURCE_ROOT = Path("aether-flow-ontology/lean")
QUALIFICATION = REVIEW / "manager/qualification-input.json"
SELECTION = REVIEW / "manager/evidence/formal-selection.json"
STAGES = OUT / "stages"


def now():
    return datetime.now(timezone.utc).isoformat()


def load(path):
    return json.loads(Path(path).read_bytes())


def save(path, value):
    raw = (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode()
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        if path.read_bytes() != raw:
            raise ValueError(f"Immutable review evidence differs at {path}")
    else:
        with path.open("xb") as stream:
            stream.write(raw)
    return native.native_ref(path)


def checked_assignment():
    state = task_record(BINDING)
    assignment = state["orchestration"]["assignments"]["producer"]
    assert state["task_id"] == TASK and assignment["native_id"] == ACTOR
    assert assignment["state"] == "active" and assignment["role_reads"]
    assert admitted_scope(BINDING) == SCOPE
    assert {str(SCOPE.relative_to(ROOT)), str(OUT.relative_to(ROOT))} == set(assignment["fit"]["writes"])
    for item in assignment["context"]:
        reference(item)
    return assignment


def board(name, assignment):
    path = OUT / (name + ".json")
    if path.exists():
        return native.native_ref(path)
    policy = next(r for r in assignment["context"] if r["path"].endswith("/formal_board_policy.json"))
    argv = [sys.executable, "-B", ".agents/skills/collaborate/scripts/collaborate.py",
            "--project-root", str(ROOT), "--task-path", str(TASK_PATH),
            "--assignment", "producer", "--actor", ACTOR,
            "--execution", BINDING["execution"], "--generation", "1",
            "--policy-path", policy["path"], "--policy-sha256", policy["sha256"],
            "list", "--unread", "--items", "20"]
    result = json.loads(subprocess.check_output(argv, text=True))
    return save(path, {"observed_at": now(), "result": result})


def source_path(module):
    return ROOT / SOURCE_ROOT / Path(*module.split(".")).with_suffix(".lean")


def graph(selected):
    """Return complete project imports in dependency order for each module."""
    deps, transitive = {}, {}

    def visit(module):
        if module in transitive:
            return
        imports = re.findall(r"^import\s+(\S+)", source_path(module).read_text(), re.M)
        deps[module] = imports
        ordered = []
        for dependency in imports:
            if dependency.startswith("AEtherFlow."):
                visit(dependency)
                for name in (*transitive[dependency], dependency):
                    if name not in ordered:
                        ordered.append(name)
        transitive[module] = ordered

    for module in selected:
        visit(module)
    return deps, transitive


def tag(module, stage):
    return stage + "-" + module.split(".")[-1]


def stage_path(module, kind):
    return STAGES / (tag(module, kind) + ".json")


def get_stage(module, stage):
    return load(stage_path(module, stage))


def attempt(module, kind, function, common, **arguments):
    if "compile_module_name" in arguments:
        arguments["module"] = arguments.pop("compile_module_name")
    path = stage_path(module, kind)
    stem = tag(module, kind)
    folder = SCOPE / ("native-" + stem)
    if path.exists():
        item = load(path)
        for ref in [item.get("execution"), item.get("observation")]:
            if ref:
                reference(ref)
        return item
    if folder.exists():
        raise ValueError(f"Existing owner folder without a collected outcome: {folder}")
    item = {"module": module, "operation": kind, "started_at": now()}
    print(f"start {kind} {module}", flush=True)
    try:
        produced = function(**common, tag=stem, **arguments)
        item["execution"] = produced
        item["status"] = "passed"
    except (RecordError, ValueError, OSError) as error:
        item["status"] = "blocked"
        item["gate"] = f"{type(error).__name__}: {error}"
        if (folder / "execution.json").is_file():
            item["execution"] = native.native_ref(folder / "execution.json")
    if (folder / "run.json").is_file():
        item["observation"] = native.native_ref(folder / "run.json")
        observation = load(folder / "run.json")
        item["process"] = {key: observation.get(key) for key in (
            "status", "exit_code", "elapsed_seconds", "peak_rss_bytes", "peak_staging_bytes",
            "peak_processes", "terminal_reaped", "descendants_terminal", "errors", "stderr")}
        item["process"]["stderr"] = (item["process"]["stderr"] or "")[-1400:]
    if item.get("execution"):
        execution = load(reference(item["execution"]))
        if execution["output"]:
            item["output"] = execution["output"]
            item["output_bytes"] = (ROOT / execution["output"]["path"]).stat().st_size
    item["finished_at"] = now()
    save(path, item)
    print(f"{kind} {module}: {item['status']} {item.get('gate', '')} {item.get('output_bytes', '')}", flush=True)
    return item


def blocked(module, kind, reason):
    path = stage_path(module, kind)
    if path.exists():
        return
    save(path, {"module": module, "operation": kind, "status": "not_run",
                "gate": reason, "finished_at": now()})


def produce():
    assignment = checked_assignment()
    SCOPE.mkdir(parents=True, exist_ok=True)
    board("board-shared-interface", assignment)
    qualifications = load(QUALIFICATION)
    profile = qualifications["profile"]
    boundary = qualifications["native_qualification"]
    env = {"profile": profile, "qualification": boundary, "toolchain": native.NATIVE_SELECTION}
    formal._import_qualification(qualifications["import_qualification"], env)
    session = native.NativeSession(profile, binding=BINDING, qualification=boundary)
    common = dict(binding=BINDING, profile=profile, qualification=boundary, session=session)
    print("Live bound scientific consumer and complete prepared runtime verified", flush=True)
    selected = load(SELECTION)["modules"]
    priority = ["AEtherFlow.Recovery.LogicalScope", "AEtherFlow.Recovery.ModelIdentity",
                "AEtherFlow.GRBenchmark.EinsteinEquation", "AEtherFlow.Source.Arena",
                "AEtherFlow.GRBenchmark.Spacetime", "AEtherFlow.GRBenchmark.WeakField",
                "AEtherFlow.GRBenchmark.ProperTime"]
    assert set(priority) == set(selected)
    direct, transitive = graph(priority)
    save(OUT / "module-inputs.json", {"selected": selected, "direct_imports": direct,
         "transitive_project_imports": transitive,
         "source_bytes": {k: native.native_ref(source_path(k)) for k in direct},
         "runtime_inventory": session.inventory, "qualification": native.native_ref(QUALIFICATION)})
    compiled = {}
    for module, deps in transitive.items():
        if any(d not in compiled for d in deps):
            blocked(module, "compile", "A required project import did not compile: " + ", ".join(d for d in deps if d not in compiled))
            continue
        result = attempt(module, "compile", formal.compile_module, common, source=native.native_ref(source_path(module)),
                         compile_module_name=module, source_root=str(SOURCE_ROOT), imports=[compiled[d] for d in deps])
        if result["status"] == "passed":
            compiled[module] = result["execution"]
    for module in priority:
        if module not in compiled:
            for kind in ("replay", "export"):
                blocked(module, kind, "Required module compilation unavailable; see compile stage.")
            continue
        deps = [compiled[d] for d in transitive[module]]
        args = dict(compiled=compiled[module], imports=deps)
        attempt(module, "replay", formal.replay_module, common, **args)
    for module in priority:
        if module in compiled:
            deps = [compiled[d] for d in transitive[module]]
            attempt(module, "export", formal.export_module, common, compiled=compiled[module],
                    selected=selected[module], imports=deps)


def audit(module):
    selected = load(SELECTION)["modules"][module]
    path = STAGES / ("read-" + module.split(".")[-1] + ".json")
    if path.exists():
        return
    item = {"module": module, "operation": "structural_read", "started_at": now(), "declarations": {}}
    export = get_stage(module, "export")
    if export["status"] != "passed":
        item.update(status="not_run", gate=export.get("gate", export["status"]))
    else:
        print("Reading authenticated structural export " + module, flush=True)
        try:
            _, header, rows = formal._raw_export(export["execution"])
            item.update(status="passed", row_count=len(rows), owned_count=len(header["owned_declarations"]),
                        imported_module_count=len(header["modules"]))
            graph_info = {}
            for declaration in selected:
                root = rows[declaration]
                visited = set()
                todo = [declaration]
                axioms = set()
                while todo:
                    key = todo.pop()
                    if key in visited:
                        continue
                    visited.add(key)
                    if key not in graph_info:
                        row = rows[key]
                        graph_info[key] = row["kind"], row["dependencies"]
                    kind, dependencies = graph_info[key]
                    if kind == "axiom":
                        axioms.add(key)
                    todo.extend(dependencies)
                out = OUT / "types" / (declaration + ".json")
                typed = save(out, {k: root[k] for k in ("name", "name_structure", "origin", "kind", "universes",
                                                        "universe_names", "type", "extra")})
                item["declarations"][declaration] = dict(kind=root["kind"], elaborated_type=typed, axiom_dependencies=sorted(axioms),
                    contains_sorryAx="sorryAx" in axioms, visited_declarations=len(visited), origin=root["origin"],
                    direct_dependencies=root["dependencies"])
        except (RecordError, ValueError, OSError, RecursionError) as error:
            item.update(status="blocked", gate=f"{type(error).__name__}: {error}")
    item["finished_at"] = now()
    save(path, item)
    print(f"read {module}: {item['status']} {item.get('gate', '')}", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["produce", "audit"])
    parser.add_argument("modules", nargs="*")
    args = parser.parse_args()
    if args.mode == "produce":
        produce()
    else:
        checked_assignment()
        for mod in args.modules or load(SELECTION)["modules"]:
            audit(mod)
