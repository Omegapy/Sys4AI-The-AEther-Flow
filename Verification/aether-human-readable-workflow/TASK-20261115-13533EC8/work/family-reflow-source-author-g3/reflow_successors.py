"""Stage the four exact source successors selected by the current reflow assignment."""

from __future__ import annotations

import ast
from collections import Counter
import hashlib
import json
import os
from pathlib import Path
import posixpath
import re
import sys
from urllib.parse import urlsplit

ROOT = Path.cwd()
TASK = (
    "Tasks/Task-ther-flow-human-readable-research-workflow-plan-20261115-106-2026-11-15--13533EC8/task.json"
)
AREA = "Verification/aether-human-readable-workflow/TASK-20261115-13533EC8"
ASSIGNMENT = "family-reflow-source-author-g3"
ACTOR = "/root/human_readable_manager_g3/family_reflow_source_author_g3"
SUBTASK = "FAMILY-REFLOW-SOURCES"
BASELINE = "0079b78fe4043af61688cb8288f9901a9bebc5cfbf4741ed9d4a54c16911648e"
WORKER = f"{AREA}/work/{ASSIGNMENT}"
STAGE = "aether-flow-ontology/publication/human-readable-r2-g2/task-space"
BINDING = {"task_path": TASK, "assignment": ASSIGNMENT, "actor": ACTOR,
           "execution": "EXEC-20261115-1065D00E-R2", "generation": 3}
EXPECTED = (1, 4, 5, 6)
NAVIGATION = "aether-flow-ontology/publication/human-readable-r2-g2/task-fix/reading-navigation.typ"
OPENING = re.compile(r"(?:edition|part-\d{4})\.typ")
IMPORT = re.compile(r'(#(?:import|include) ")/([^"]+)(")')
FRAGMENTS = re.compile(r'\("([^"]+/)", "([^"]+/)", "([^"]+/guide\.md)"\)')
NEIGHBOR = re.compile(r'(previous|next): "(part-\d{4}\.pdf)"')
LINK = re.compile(r"\[([^\[\]\r\n]+)\]\(([^()\r\n]+)\)")
MATH = re.compile(rb"\$[^$]*\$", re.DOTALL)
OPAQUE = re.compile(r"(^|/)(?:admission|scope-incident)(?:[./_-]|$)", re.I)
BEFORE_KEYS = {"before", "historical_formal_selection_unopened", "exact_prior_support",
               "previous", "original", "retained_editions", "retained_edition", "prior"}
OPAQUE_KEYS = {"historical_formal_selection_unopened", "exact_prior_support"}

sys.path.insert(0, "tools/physics")
import edition_records as editions
import native_delivery as native
import records_v2 as records
from source_records import admitted_scope, local_path, safe_relative


def require(condition, detail):
    if not condition:
        raise ValueError(detail)


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def encode(value):
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2) + "\n").encode()


def ref_of(path, raw):
    return {"path": str(path), "sha256": digest(raw)}


make_ref = ref_of


def beneath(path, scope):
    return path == scope or path.startswith(scope.rstrip("/") + "/")


def resolve(parent, literal):
    return str(safe_relative(posixpath.normpath(posixpath.join(parent, literal))))


def substitute(text, before, after, *, count=1):
    require(text.count(before) == count, f"expected_exact_edit_anchor:{before}")
    return text.replace(before, after)


def canonical():
    raw = local_path(ROOT / TASK, regular=True).read_bytes()
    task = json.loads(raw)
    state = task["orchestration"]
    own = state["assignments"][ASSIGNMENT]
    require((task["task_id"], task["status"], state["stage"], state["execution_id"], state["generation"])
            == ("TASK-20261115-13533EC8", "open", "active", BINDING["execution"], 3),
            "active_exact_task")
    require((own["native_id"], own["generation"], own["state"], own["baseline"], own["round"],
             own["subtask_id"]) == (ACTOR, 3, "active", BASELINE, 1, SUBTASK)
            and own["role_reads"] and own["fit"]["writes"] == [WORKER, STAGE]
            and own["native_receipt"]["result"]["task_name"] == ACTOR, "active_exact_assignment")
    require(state["subtasks"][SUBTASK]["digest"] == BASELINE, "current_exact_baseline")
    return task, own, ref_of(TASK, raw)


def capture_admission():
    before, own, task_ref = canonical()
    require(admitted_scope(BINDING) == ROOT / WORKER, "installed_current_source_admission")
    after, confirmed, reread = canonical()
    require(own["context"] == confirmed["context"] and own["role_reads"] == confirmed["role_reads"],
            "material_assignment_context_changed")
    return own, {"binding": BINDING, "baseline": BASELINE, "round": own["round"],
                 "read_started_at_revision": before["revision"], "read_ended_at_revision": after["revision"],
                 "task_before": task_ref, "task_after": reread, "scope": WORKER,
                 "operation": "tools/physics/source_records.py admitted_scope", "role_reads": own["role_reads"]}


def load_methods(ref, name, methods, reads):
    """Import only named reusable methods from exact granted predecessor source."""
    path = ref["path"]
    require(any(beneath(path, grant) for grant in reads), f"reusable_method_grant:{path}")
    raw = local_path(ROOT / safe_relative(path), regular=True).read_bytes()
    require(digest(raw) == ref["sha256"], f"reusable_method_preimage:{path}")
    nodes = ast.parse(raw, path).body
    node = next(n for n in nodes if isinstance(n, ast.ClassDef) and n.name == name)
    node.bases = []
    node.body = [fn for fn in node.body if isinstance(fn, ast.FunctionDef) and fn.name in methods]
    require({fn.name for fn in node.body} == methods, f"reusable_method_selection:{path}")
    scope = dict(globals())
    if name == "Rebase":
        for stmt in nodes:
            if isinstance(stmt, ast.Assign) and isinstance(stmt.targets[0], ast.Name):
                key = stmt.targets[0].id
                if key in {"BEFORE_KEYS", "OPAQUE_KEYS"}:
                    scope[key] = ast.literal_eval(stmt.value)
    exec(compile(ast.Module(body=[node], type_ignores=[]), path, "exec"), scope)
    return scope[name]


class Reflow:
    def __init__(self, own):
        self.reads = own["fit"]["reads"]
        self.context = {Path(ref["path"]).name: ref for ref in own["context"]}
        self.old_bytes, self.raw_updates, self.outputs, self.rebased = {}, {}, {}, {}
        self.copy_targets, self.record_roots, self.external_refs = {}, {}, {}
        self.in_progress, self.opaque_refs = set(), set()
        self.span_counts, self.edges = Counter(), Counter()
        for ref in own["context"]:
            self.open_ref(ref)
        self.operand_ref = self.context["g3-family-reflow-layout-inputs.json"]
        self.operand = self.load(self.operand_ref)
        self.prior = self.operand["previous"]
        self.old_map = self.load(self.prior)
        require(self.operand["worker"] == ASSIGNMENT and self.operand["editable_root"] == STAGE
                and self.old_map["plan"] == self.operand["plan"]
                and self.load(self.operand["plan"])["revision"] == 2
                and tuple(self.operand["affected_positions"]) == EXPECTED
                and self.operand["material_positions"] == [1]
                and self.operand["guide_only_positions"] == [4, 5, 6], "exact_scope_and_plan")
        require([item["position"] for item in self.old_map["rows"]] == list(range(1, 10)), "exact_ordered_family")
        repair = self.load(self.operand["repair"])
        require(repair["previous"] == self.prior and repair["observations"] == self.operand["groups"],
                "repair_frozen_owner_observations")
        self.edit, = repair["edits"]
        require((self.edit["position"], self.edit["line"], self.edit["old"], self.edit["new"])
                == (1, 242, "above: 0.25em", "above: 0.65em")
                and Path(self.edit["source"]["path"]).name == "part-0003-material.typ",
                "exact_literal_spacing_repair")
        for ref in self.edit["findings"]:
            self.open_ref(ref)
        self.open_ref(self.edit["source"])
        self.guides = self.operand["current_guides"]
        for ref in self.guides:
            self.open_ref(ref)
        self.current_targets = {ref["path"]: pos for pos, ref in enumerate(self.guides, 1)}
        self.expected_edges = Counter()
        for edge in self.operand["current_guide_edges"]:
            if edge["reader"] in EXPECTED:
                self.current_targets[edge["path"]] = edge["target"]
                self.expected_edges[(edge["reader"], edge["target"], edge["label"], edge["path"])] += 1
        self.rows, self.checks = [], {}
        self.row = None
        self.changed = self.rows
        self.spacing_edits = []
        self.macro = ref_of(NAVIGATION, self.read(NAVIGATION))
        require(b"join these path lines without spaces." in self.read(NAVIGATION), "existing_printed_guide_convention")
        for pos in EXPECTED:
            self.select(self.old_map["rows"][pos - 1])

    def select(self, old):
        build = self.load(old["build_inputs"])
        position, work_id = old["position"], old["work_id"]
        guide = self.guides[position - 1]
        require(build["guide"] == guide and build["logical_composition"] == old["composition"]
                and build["work_id"] == work_id, f"selected_source_binding:{position}")
        old_id = build["edition_id"]
        new_id = digest(encode({"work": work_id, "before": old["build_inputs"],
                                "operands": self.operand_ref, "root": STAGE}))[:32]
        require(new_id != old_id, "immutable_edition_identity")
        old_stage = Path(guide["path"]).parent.as_posix()
        old_ev = Path(old["build_inputs"]["path"]).parent.as_posix()
        new_stage = f"{STAGE}/{work_id}/{new_id}"
        new_ev = f"{WORKER}/works/{work_id}/{new_id}"
        row = {"position": position, "work_id": work_id, "old": old, "build": build, "guide": guide,
               "edition_id": old_id, "new_id": new_id, "old_stage": old_stage, "new_stage": new_stage,
               "old_ev": old_ev, "new_ev": new_ev, "sources": [],
               "old_pdf": editions.package_root("manuscript", work_id, old_id),
               "new_pdf": editions.package_root("manuscript", work_id, new_id)}
        self.record_roots[old_stage] = new_stage
        self.record_roots[old_ev] = new_ev
        self.rows.append(row)
        for file in sorted(self.path(old_stage).iterdir()):
            if file.suffix in {".typ", ".md"}:
                self.add_source(row, file.relative_to(ROOT).as_posix(), f"{new_stage}/{file.name}")
        require(guide["path"] in row["sources"] and old["entrypoint"]["path"] in row["sources"],
                f"selected_editable_membership:{position}")

    def rebase_ref(self, ref, prior=False):
        path = ref["path"]
        if prior or self.rebased_path(path) == path or OPAQUE.search(path):
            self.external_refs[path, ref["sha256"]] = ref
            if OPAQUE.search(path):
                self.opaque_refs.add(path)
            return ref
        return super().rebase_ref(ref, prior=prior)

    def typography_changes(self, row, source, text):
        if source != self.edit["source"]["path"]:
            return text
        require(row["position"] == 1, "spacing_owner_position")
        lines = text.splitlines(keepends=True)
        number = self.edit["line"]
        old_line = lines[number - 1]
        require(old_line.count(self.edit["old"]) == 1 and self.edit["new"] not in old_line,
                "spacing_source_preimage")
        lines[number - 1] = old_line.replace(self.edit["old"], self.edit["new"], 1)
        self.spacing_edits.append({"source": self.edit["source"], "line": number,
                                   "from": self.edit["old"], "to": self.edit["new"]})
        return "".join(lines)

    def printed_route(self, row, source, line):
        old = FRAGMENTS.search(line)
        prefix = f'#reading-navigation("{row["edition_id"]}", "{row["work_id"]}", '
        guide = f'{row["new_stage"]}/guide.md'
        require(old is not None and line.startswith(prefix)
                and resolve(row["old_pdf"], "".join(old.groups())) == row["guide"]["path"],
                f"original_printed_route:{source}")
        relative = posixpath.relpath(guide, row["new_pdf"])
        base = posixpath.dirname(posixpath.dirname(posixpath.dirname(relative)))
        fragments = (f"{base}/", f'{row["work_id"]}/', f'{row["new_id"]}/guide.md')
        require("".join(fragments) == relative and max(map(len, fragments)) <= 56
                and all(" " not in item for item in fragments) and resolve(row["new_pdf"], relative) == guide,
                f"current_printed_route:{source}")
        output = line.replace(old.group(), "(" + ", ".join(map(json.dumps, fragments)) + ")", 1)
        output = output.replace(prefix, prefix.replace(row["edition_id"], row["new_id"]), 1)
        require(NEIGHBOR.findall(output) == NEIGHBOR.findall(line), f"same_part_neighbors:{source}")
        result = {"source": self.copy_targets[source], "previous_fragments": list(old.groups()),
                  "fragments": list(fragments), "guide": guide, "next_and_previous": NEIGHBOR.findall(line)}
        if Path(source).name != "edition.typ":
            result["destination"] = f'{row["new_pdf"]}/{Path(source).stem}.pdf'
        return output, result

    def prepare(self):
        for row in self.rows:
            self.row = row
            check = {"position": row["position"], "work_id": row["work_id"], "before": row["old"],
                     "old_edition_id": row["edition_id"], "edition_id": row["new_id"],
                     "files": [], "links": [], "printed_routes": [], "typography_lines": []}
            for source in row["sources"]:
                old = self.read(source)
                update = self.typst if source.endswith(".typ") else self.markdown
                new = update(row, source, old, check)
                destination = self.copy_targets[source]
                require(len(old.splitlines()) == len(new.splitlines()), f"source_line_count:{source}")
                self.raw_updates[source] = destination, new
                self.outputs[destination] = new
                changed = [i for i, (left, right) in enumerate(zip(old.splitlines(keepends=True),
                           new.splitlines(keepends=True), strict=True), 1) if left != right]
                check["files"].append({"before": ref_of(source, old), "after": ref_of(destination, new),
                                       "changed_lines": changed})
            self.checks[row["position"]] = check
        require(self.spacing_edits == [{"source": self.edit["source"], "line": 242,
                                         "from": "above: 0.25em", "to": "above: 0.65em"}],
                "single_material_typst_edit")
        require(self.edges == self.expected_edges, f"exact_guide_edges:{self.edges - self.expected_edges}")
        selected_positions = {row["position"]: row for row in self.rows}
        newer = []
        for old in self.old_map["rows"]:
            position = old["position"]
            if position not in selected_positions:
                newer.append(old)
                continue
            self.row = selected_positions[position]
            after = dict(old)
            for key in ("composition", "build_inputs", "coverage", "entrypoint"):
                after[key] = self.rebase_ref(old[key])
            self.checks[position]["after"] = after
            newer.append(after)
        self.row = None
        require([item["position"] for item, old in zip(newer, self.old_map["rows"], strict=True) if item != old]
                == list(EXPECTED), "exact_changed_family_rows")
        return {**self.old_map, "previous": self.prior, "rows": newer}

    def verify_work(self, row):
        self.row = row
        position = row["position"]
        check = self.checks[position]
        before = self.owner_read(check["before"], row["old_ev"])
        after = self.owner_read(check["after"], row["new_ev"])
        require(before["bibliography"] == after["bibliography"]
                and [item["labels"] for item in before["labels"]] == [item["labels"] for item in after["labels"]],
                f"identical_bibliography_and_ordered_label_inventory:{position}")
        require([(item["unit_id"], item["original"]) for item in before["content"]] ==
                [(item["unit_id"], item["original"]) for item in after["content"]],
                f"same_ordered_source_content_identity:{position}")
        check["scientific_question"] = self.verify_question(row, before["scientific_question"],
                                                             after["scientific_question"])
        for prior, current in zip(before["parts"], after["parts"], strict=True):
            require(all(prior[key] == current[key] for key in ("position", "part_id", "title"))
                    and self.rebased_path(prior["destination"]) == current["destination"],
                    f"native_part_order_and_targets:{position}")
        parts = {part["destination"] for part in after["parts"]}
        printed = {route["destination"] for route in check["printed_routes"] if "destination" in route}
        guide_targets = {link["target"] for link in check["links"] if link["file"] == after["guide"]["path"]}
        require(parts == printed and parts <= guide_targets, f"declared_ordered_guide_targets:{position}")
        for link in check["links"]:
            if link["target"] in parts:
                link["status"] = "declared_future_pdf_destination"
            elif any(beneath(link["target"], grant) for grant in self.reads) and not OPAQUE.search(link["target"]):
                link["target_ref"] = ref_of(link["target"], self.read(link["target"]))
                link["status"] = "reopened_current_source"
            else:
                require(link["target"] == link["before"], f"changed_ungranted_guide_target:{link['target']}")
                link["status"] = "preserved_exact_link_target"
        for label in after["labels"]:
            composition = records.composition(label["composition"], self.reads)
            declared = [composition["entrypoint"], *composition["includes"], *composition["templates"]]
            paths = {ref["path"] for ref in declared}
            for ref in declared:
                if beneath(ref["path"], row["new_stage"]):
                    for _, target, _ in IMPORT.findall(self.open_ref(ref).decode()):
                        require(target in paths, f"current_declared_typst_dependency:{position}:{target}")
        check["plan_units"] = self.unit_audit(check["before"], check["after"])
        check["installed_owner"] = {**after, "content": len(after["content"]),
                                    "label_counts": [len(item["labels"]) for item in after["labels"]]}
        check["new_cross_work_current_targets"] = [
            {"label": link["label"], "before": link["before"], "after": link["target"]}
            for link in check["links"] if link["file"] == after["guide"]["path"]
            and link["before"] in self.current_targets and self.current_targets[link["before"]] != position
            and link["before"] != link["target"]
        ]
        self.row = None
        return check


def graph_type(own):
    refs = {Path(ref["path"]).name: ref for ref in own["context"]}
    source = load_methods(refs["prepare-typography-successors.py"], "SourceGraph",
                          {"path", "read_current", "read", "open_ref", "load", "add_source",
                           "typst", "markdown", "write", "put"}, own["fit"]["reads"])
    typed = load_methods(refs["navigation-rebase.py"], "Rebase",
                         {"rebased_path", "rebase_ref", "transform"}, own["fit"]["reads"])
    checks = load_methods(refs["prepare-layout-successors.py"], "Successors",
                          {"owner_read", "unit_audit", "verify_question"}, own["fit"]["reads"])
    return type("CurrentReflow", (Reflow, source, typed, checks), {})


def main():
    mode, = sys.argv[1:]
    require(mode in {"inspect", "write-and-check"}, "selected_operation")
    for checkpoint in ("before-start", "before-interface"):
        receipt = local_path(ROOT / WORKER / f"board-{checkpoint}.json", regular=True)
        require(json.loads(receipt.read_bytes())["board"]["total"] == 0, f"permitted_checkpoint:{checkpoint}")
    own, admission = capture_admission()
    graph = graph_type(own)(own)
    family = graph.prepare()
    inventory = [ref_of(path, data) for path, data in sorted(graph.outputs.items())]
    print(json.dumps({"assignment": ASSIGNMENT, "operation": mode, "planned_files": len(inventory),
                      "changed_positions": list(EXPECTED), "guide_edges": sum(graph.edges.values()),
                      "rebound_spans": dict(graph.span_counts)}, sort_keys=True), flush=True)
    if mode == "inspect":
        return
    receipt = local_path(ROOT / WORKER / "board-before-candidate.json", regular=True)
    require(json.loads(receipt.read_bytes())["board"]["total"] == 0, "permitted_before_candidate_checkpoint")
    canonical()
    graph.write()
    positions = {}
    for row in graph.rows:
        check = graph.verify_work(row)
        pos = row["position"]
        positions[pos] = graph.put(f"checks/work-{pos:02d}.json", check)
        print(f"Source, explanation, labels and routes verified for work {pos:02d}.", flush=True)
    changed_routes = [route for check in graph.checks.values() for route in check["new_cross_work_current_targets"]]
    require(len(changed_routes) == 5 and all(route["after"].endswith("/guide.md") for route in changed_routes),
            "exact_changed_inbound_guide_links_and_cascade")
    require(sum("/aether-flow-ontology/" in route["after"] for route in changed_routes) == 3,
            "one_inbound_current_comprehensive_guide_per_selected_standalone")
    untouched = {p: digest(data) for p, data in graph.old_bytes.items()
                 if not beneath(p, WORKER) and not beneath(p, STAGE) and p != TASK}
    for path, h in untouched.items():
        require(digest(graph.read_current(path)) == h, f"original_input_preserved:{path}")
    canonical()
    map_ref = graph.put("family-map.json", family)
    inventory_refs = [graph.put(f"checks/inventory-{start // 150 + 1:02d}.json", inventory[start:start + 150])
                      for start in range(0, len(inventory), 150)]
    status = graph.put("source-checks.json", {
        "family_map": map_ref, "predecessor_family_map": graph.prior, "work_checks": list(positions.values()),
        "source_admission": admission, "original_source_files_unchanged": len(untouched),
        "versioned_inventory_count": len(inventory), "versioned_inventory_shards": inventory_refs,
        "changed_positions": list(EXPECTED),
        "exact_retained_positions": [2, 3, 7, 8, 9], "material_spacing_edit": graph.spacing_edits[0],
        "guide_links_rebound": changed_routes, "unchanged_navigation_labels_and_order": True,
        "source_span_counts": dict(graph.span_counts),
        "installed_operations": ["source_records.admitted_scope", "records_v2.composition",
                                 "edition_records.inspect_explanation", "edition_records._part_scope",
                                 "native_delivery.label_inventory"],
        "scope": "Source and guide verification. Current native PDF build, visual observations and final delivery require their separate owners."
    })
    graph.write()
    print(json.dumps({"family_map": map_ref, "source_checks": status, "planned_files_reopened": len(inventory),
                      "unchanged_original_inputs": len(untouched)}, sort_keys=True), flush=True)


if __name__ == "__main__":
    main()
