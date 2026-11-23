"""Stage and reopen one additive nine-work source edition."""

import ast
from collections import Counter
from concurrent.futures import ProcessPoolExecutor, as_completed
import hashlib
import json
from multiprocessing import get_context
import os
from pathlib import Path
import posixpath
import re
import sys
from urllib.parse import urlsplit


ROOT = Path.cwd()
TASK = "Tasks/Task-ther-flow-human-readable-research-workflow-plan-20261115-106-2026-11-15--13533EC8/task.json"
TASK_SHA = "fbf9e601ddab150c461dd602a61803d5a3454aa081599e57418cf3cb2830eeea"
BASELINE = "73e5b39aa32952cd96ddef60fda61be8bb8c3808835f1d21482ebf56f23d6af7"
SUBTASK = "FAMILY-TYPOGRAPHY-SOURCES"
ASSIGNMENT = "family-typography-author"
AREA = "Verification/aether-human-readable-workflow/TASK-20261115-13533EC8"
WORKER = f"{AREA}/work/{ASSIGNMENT}"
STAGE = "aether-flow-ontology/publication/human-readable-r2-g2/task-types"
BINDING = {
    "task_path": TASK, "assignment": ASSIGNMENT,
    "actor": "/root/human_readable_manager_g2/family_typography_author",
    "execution": "EXEC-20261115-1065D00E-R2", "generation": 2,
}
PAPER = "aether-flow-ontology/publication/shared/paper.typ"
BIBLIOGRAPHY = "aether-flow-ontology/publication/shared/bibliography.yml"
NAVIGATION = "aether-flow-ontology/publication/human-readable-r2-g2/task-fix/reading-navigation.typ"
VARIATION = (
    "aether-flow-ontology/publication/shared/human-readable-r2-g2/"
    "task-018/dynamics-variation.typ"
)
STYLE = f"{STAGE}/paper-spacing.typ"
COMP_APPENDIX = "part-0004-material.typ"
MATH = re.compile(rb"\$[^$]*\$", re.DOTALL)
IMPORT = re.compile(r'(#(?:import|include) ")/([^"]+)(")')
LINK = re.compile(r"\[([^\[\]\r\n]+)\]\(([^()\r\n]+)\)")
FRAGMENTS = re.compile(r'\("([^"]+/)", "([^"]+/)", "([^"]+/guide\.md)"\)')
NEIGHBOR = re.compile(r'(previous|next): "(part-\d{4}\.pdf)"')
OPENING = re.compile(r"(?:edition|part-\d{4})\.typ")
OPAQUE = re.compile(r"(^|/)(?:admission|scope-incident)(?:[./_-]|$)", re.I)
DEFAULT_PAR = "par(justify: true, first-line-indent: 1.3em, spacing: 0.2em, leading: 0.65em)"
BODY_PAR = DEFAULT_PAR.replace("spacing: 0.2em, leading: 0.65em",
                              "spacing: 0.65em, leading: 1.05em")
ORIGINAL_DISPLAY = "#show math.equation.where(block: true): set block(above: 0.65em, below: 0.65em)"
BODY_DISPLAY = ORIGINAL_DISPLAY.replace("0.65em", "1.0em")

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
    return {"path": path, "sha256": digest(raw)}


def beneath(path, scope):
    return path == scope or path.startswith(scope + "/")


def resolve(parent, literal):
    return str(safe_relative(posixpath.normpath(posixpath.join(parent, literal))))


def substitute(text, before, after, *, count=1):
    require(text.count(before) == count, f"expected_exact_style_anchor:{before}")
    return text.replace(before, after)


def load_methods(raw, path, name, methods, namespace):
    """Reuse the neutral routines without importing the predecessor's assignment."""
    node = next(n for n in ast.parse(raw, path).body
                if isinstance(n, ast.ClassDef) and n.name == name)
    node.bases = []
    node.body = [n for n in node.body if isinstance(n, ast.FunctionDef) and n.name in methods]
    require({n.name for n in node.body} == methods, f"bound_source_methods:{path}")
    for stmt in ast.parse(raw, path).body:
        if isinstance(stmt, ast.Assign) and isinstance(stmt.targets[0], ast.Name):
            key = stmt.targets[0].id
            if key in {"BEFORE_KEYS", "OPAQUE_KEYS"}:
                namespace[key] = ast.literal_eval(stmt.value)
    exec(compile(ast.Module(body=[node], type_ignores=[]), path, "exec"), namespace)
    return namespace[name]


class SourceGraph:
    def __init__(self, own):
        self.reads = own["fit"]["reads"]
        self.context = {Path(ref["path"]).name: ref for ref in own["context"]}
        self.old_bytes, self.raw_updates, self.outputs, self.rebased = {}, {}, {}, {}
        self.copy_targets, self.record_roots, self.external_refs = {}, {}, {}
        self.in_progress, self.opaque_refs = set(), set()
        self.span_counts, self.edges = Counter(), Counter()
        self.rows, self.checks = [], {}
        self.phase = "frozen typography operands"
        for ref in own["context"]:
            self.open_ref(ref)
        self.operand_ref = self.context["g2-family-typography-operands.json"]
        self.format_ref = self.context["g2-family-typography-source-format.md"]
        self.operand = self.load(self.operand_ref)
        self.old_map = self.load(self.operand["previous_family_map"])
        self.package_index = self.load(self.operand["previous_package_index"])
        self.printed = self.load(self.operand["old_printed_routes"])["rows"]
        self.retained = self.load(self.context["g2-family-v2-retained-owner-preflight-r532.json"])
        self.open_ref(self.operand["exact_prior_rechecks"])
        self.expected_edges = Counter((r["reader"], r["target"], r["label"], r["path"])
                                      for r in self.operand["current_edges"])
        self.style = self.prepare_style()
        self.macro = ref_of(NAVIGATION, self.read(NAVIGATION))
        self.typography = set(self.operand["typography_positions"])
        require(self.operand["worker"] == ASSIGNMENT and self.operand["editable_root"] == STAGE
                and self.operand["changed_positions"] == list(range(1, 10))
                and self.typography == {1, 2, 3, 4, 7, 8, 9}
                and self.operand["route_only_positions"] == [5, 6]
                and self.package_index["family_map"] == self.operand["previous_family_map"]
                and self.old_map["plan"] == self.operand["plan"]
                and self.load(self.operand["plan"])["revision"] == 2,
                "exact_plan_and_family_operands")
        require(self.macro and b"join these path lines without spaces." in self.read(NAVIGATION),
                "exact_navigation_join_instruction")
        require(len(self.printed) == 12 and sum(self.expected_edges.values()) == 44
                and sum(n for edge, n in self.expected_edges.items() if edge[3].endswith("/guide.md")) == 20,
                "twelve_parts_twenty_guide_and_twenty_four_editable_edges")
        self.protected = [self.retained["live_family"], self.retained["frozen_family"]]
        for item in self.retained["rows"]:
            self.protected += [item["current_alias"], item["retained_pdf"]]
        for ref in self.protected:
            self.open_ref(ref)
        require(self.retained["frozen_family"] == self.old_map["predecessor_family"],
                "retained_family_predecessor")
        for old, member, package in zip(self.old_map["rows"], self.operand["rows"],
                                        self.package_index["rows"], strict=True):
            self.add_row(old, member, package)
        self.current_targets = {
            row["guide"]["path"]: row["position"] for row in self.rows
        } | {row["old"]["entrypoint"]["path"]: row["position"] for row in self.rows
             if row["position"] != 1}
        # The comprehensive guide's editable target can be the aggregate or a part.
        comprehensive = self.rows[0]
        for original in comprehensive["sources"]:
            if OPENING.fullmatch(Path(original).name):
                self.current_targets[original] = 1
        self.changed = self.rows
        self.row = None

    def path(self, path, *, contents=False):
        path = str(safe_relative(path))
        require(any(beneath(path, grant) for grant in self.reads), f"read_fit:{path}")
        if contents:
            require(not OPAQUE.search(path) and not beneath(path, "aether-flow-ontology/editions"),
                    f"opaque_operand:{path}")
        return local_path(ROOT / path)

    def read_current(self, path):
        return local_path(self.path(path, contents=True), regular=True).read_bytes()

    def read(self, path):
        if path not in self.old_bytes:
            self.old_bytes[path] = self.read_current(path)
        return self.old_bytes[path]

    def open_ref(self, ref):
        data = self.read(ref["path"])
        require(digest(data) == ref["sha256"], f"frozen_reference:{ref['path']}")
        return data

    def load(self, ref):
        return json.loads(self.open_ref(ref))

    def prepare_style(self):
        original = self.read(PAPER)
        text = original.decode()
        text = substitute(text, f"set {DEFAULT_PAR}", f"set {BODY_PAR}")
        font_rule = 'show math.equation: set text(font: "New Computer Modern Math")'
        text = substitute(text, font_rule, f"{font_rule}; {BODY_DISPLAY.removeprefix('#')}")
        text = substitute(text, 'bibliography("bibliography.yml",', f'bibliography("/{BIBLIOGRAPHY}",')
        self.outputs[STYLE] = text.encode()
        require(len(text.splitlines()) == len(original.splitlines()), "same_template_line_inventory")
        self.raw_updates[PAPER] = STYLE, self.outputs[STYLE]
        self.style_origin = ref_of(PAPER, original)
        return ref_of(STYLE, self.outputs[STYLE])

    def add_row(self, old, member, package):
        position, work = old["position"], old["work_id"]
        require(all(d["position"] == position and d["work_id"] == work for d in (member, package))
                and all(member["previous"][key] == old[key] for key in old), f"source_membership:{work}")
        build = self.load(old["build_inputs"])
        guide = build["guide"]
        require(guide == member["guide"] and build["edition_id"] == member["edition_id"]
                and build["logical_composition"] == old["composition"],
                f"previous_source_binding:{work}")
        self.open_ref(guide)
        self.open_ref(old["entrypoint"])
        old_stage = Path(guide["path"]).parent.as_posix()
        old_ev = Path(old["build_inputs"]["path"]).parent.as_posix()
        original = build["edition_id"]
        identity = {"work": work, "source": old["build_inputs"], "format": self.format_ref,
                    "operands": self.operand_ref, "style": self.style, "root": STAGE}
        edition = digest(encode(identity))[:32]
        require(edition != original, f"immutable_edition_id:{work}")
        new_stage, new_ev = f"{STAGE}/{work}/{edition}", f"{WORKER}/works/{work}/{edition}"
        predecessor = editions.package_root("manuscript", work, original)
        destination = editions.package_root("manuscript", work, edition)
        row = {"position": position, "work_id": work, "old": old, "build": build, "guide": guide,
               "edition_id": original, "new_id": edition, "old_stage": old_stage, "new_stage": new_stage,
               "old_ev": old_ev, "new_ev": new_ev, "old_pdf": predecessor, "new_pdf": destination,
               "findings": member["findings"], "sources": []}
        self.rows.append(row)
        self.record_roots[old_stage], self.record_roots[old_ev] = new_stage, new_ev
        logical = self.load(old["composition"])
        require(logical["entrypoint"] == old["entrypoint"]
                and logical["bibliography"] and logical["bibliography"][0]["path"] == BIBLIOGRAPHY,
                f"source_entry_and_bibliography:{work}")
        for file in sorted(self.path(old_stage).iterdir()):
            if file.suffix in {".typ", ".md"}:
                self.add_source(row, file.relative_to(ROOT).as_posix(), f"{new_stage}/{file.name}")
        if position == 1:
            appendix, = [ref for ref in logical["includes"] if Path(ref["path"]).name == COMP_APPENDIX]
            self.open_ref(appendix)
            self.add_source(row, appendix["path"], f"{new_stage}/{COMP_APPENDIX}")
        if position == 3:
            variation, = [ref for ref in logical["includes"] if ref["path"] == VARIATION]
            self.open_ref(variation)
            self.add_source(row, VARIATION, f"{STAGE}/dynamics-variation.typ")
        require(guide["path"] in row["sources"] and old["entrypoint"]["path"] in row["sources"],
                f"editable_membership:{work}")

    def add_source(self, row, prior, current):
        require(prior not in self.copy_targets, f"duplicate_source:{prior}")
        self.read(prior)
        self.copy_targets[prior] = current
        row["sources"].append(prior)

    def rebased_path(self, path):
        if path == PAPER and self.row["position"] in self.typography:
            return STYLE
        return super().rebased_path(path)

    def rebase_ref(self, ref, prior=False):
        path = ref["path"]
        if not prior and path == PAPER and self.row["position"] in self.typography:
            self.open_ref(ref)
            return self.style
        if prior or self.rebased_path(path) == path or OPAQUE.search(path):
            self.external_refs[path, ref["sha256"]] = ref
            if OPAQUE.search(path):
                self.opaque_refs.add(path)
            return ref
        return super().rebase_ref(ref, prior=prior)

    def printed_route(self, row, source, line):
        old = FRAGMENTS.search(line)
        prefix = f'#reading-navigation("{row["edition_id"]}", "{row["work_id"]}", '
        guide = f'{row["new_stage"]}/guide.md'
        relative = posixpath.relpath(guide, row["new_pdf"])
        parent = posixpath.dirname(posixpath.dirname(posixpath.dirname(relative)))
        parts = (f"{parent}/", f'{row["work_id"]}/', f'{row["new_id"]}/guide.md')
        require(old is not None and line.startswith(prefix)
                and "".join(old.groups()) == posixpath.relpath(row["guide"]["path"], row["old_pdf"])
                and "".join(parts) == relative and len(max(parts, key=len)) <= 56
                and all(" " not in fragment for fragment in parts)
                and resolve(row["new_pdf"], relative) == guide, f"printed_guide_route:{source}")
        rewritten = line.replace(old.group(), "(" + ", ".join(map(json.dumps, parts)) + ")", 1)
        rewritten = rewritten.replace(prefix, prefix.replace(row["edition_id"], row["new_id"]), 1)
        evidence = {"source": self.copy_targets[source], "before_fragments": list(old.groups()),
                    "fragments": list(parts), "resolved_guide": guide, "join_instruction": self.macro}
        if Path(source).name != "edition.typ":
            name = f"{Path(source).stem}.pdf"
            previous, = [part for part in self.printed if part["destination"] == f'{row["old_pdf"]}/{name}']
            require(previous["guide"] == row["guide"] and previous["printed_join_instruction"]
                    and previous["extracted_path"].splitlines() == list(old.groups())
                    and previous["neighbors"] == [[k.title(), v] for k, v in NEIGHBOR.findall(line)]
                    and NEIGHBOR.findall(rewritten) == NEIGHBOR.findall(line),
                    f"exact_printed_predecessor:{source}")
            self.open_ref(previous["text"])
            evidence.update(destination=f'{row["new_pdf"]}/{name}', previous_printed_evidence=previous)
        return rewritten, evidence

    def typography_changes(self, row, source, text):
        position, name = row["position"], Path(source).name
        if position not in self.typography:
            return text
        if position == 1 and OPENING.fullmatch(name):
            text = substitute(text, DEFAULT_PAR, BODY_PAR)
            text = substitute(text, ORIGINAL_DISPLAY, BODY_DISPLAY)
            if name in {"edition.typ", "part-0001.typ"}:
                text = substitute(text, "#set par(leading: 0.5em)", "#set par(leading: 1.05em)")
        if name == COMP_APPENDIX:
            count = text.count("#block(above: 0.66em)")
            require(count > 0, "comprehensive_appendix_local_blocks")
            text = substitute(text, "#block(above: 0.66em)", "#block(above: 1.0em)", count=count)
        if source == VARIATION:
            text = substitute(text, "spacing: 0.65em, leading: 0.95em",
                              "spacing: 0.75em, leading: 1.10em")
            for value, count in [("0.65em", 3), ("0.5em", 2)]:
                text = substitute(text, f"above: {value}, below: {value}",
                                  "above: 1.0em, below: 1.0em", count=count)
        if position == 4 and name == "part-0001.typ":
            text = substitute(text, "#set par(spacing: 0.5em, leading: 0.54em)",
                              "#set par(spacing: 0.65em, leading: 1.05em)")
            text = substitute(text, "above: 0.45em, below: 0.55em, body",
                              "above: 1.0em, below: 1.0em, body")
            text = substitute(text, "leading: 1.0em); For a weak vacuum",
                              "leading: 1.65em); For a weak vacuum")
            text = substitute(text, 'expansion is $O(epsilon_h^2/T)$. With the curvature convention',
                              'expansion is $O(epsilon_h^2/T)$. #linebreak() With the curvature convention')
        if position == 9 and name == "part-0001.typ":
            text = substitute(text, "above: 0.55em, below: 0.6em, body",
                              "above: 1.0em, below: 1.0em, body")
            text = substitute(text, "leading: 1.05em); In the orthonormal tangent frame",
                              "leading: 1.25em); In the orthonormal tangent frame")
        return text

    def typst(self, row, source, data, check):
        text = data.decode()
        styled = self.typography_changes(row, source, text)
        for n, (old, new) in enumerate(zip(text.splitlines(), styled.splitlines(), strict=True), 1):
            if old != new:
                check["typography_lines"].append({"prior": source, "line": n,
                                                 "before": old, "after": new})
        lines = []
        start = len(check["printed_routes"])
        for line in styled.splitlines(keepends=True):
            if line.startswith("#reading-navigation("):
                line, route = self.printed_route(row, source, line)
                check["printed_routes"].append(route)
            else:
                line = IMPORT.sub(lambda m: f"{m[1]}/{self.rebased_path(m[2])}{m[3]}", line)
            lines.append(line)
        require(len(check["printed_routes"]) - start == bool(OPENING.fullmatch(Path(source).name)),
                f"exact_navigation_opening:{source}")
        updated = "".join(lines).encode()
        require(MATH.findall(updated) == MATH.findall(data), f"exact_mathematics:{source}")
        return updated

    def markdown(self, row, source, data, check):
        guide = source == row["guide"]["path"]
        text = data.decode()
        if guide:
            text = substitute(text, f'Edition `{row["edition_id"]}`', f'Edition `{row["new_id"]}`')
        if row["position"] == 9 and guide:
            text = substitute(text, f'`{row["old_pdf"]}/`', f'`{row["new_pdf"]}/`')
        lines = []
        for number, line in enumerate(text.splitlines(keepends=True), 1):
            require(line.count("](") == len(LINK.findall(line)), f"markdown_link_syntax:{source}:{number}")

            def rebind(match):
                label, literal = match.groups()
                url = urlsplit(literal)
                if url.scheme or url.netloc or not url.path:
                    require(not guide, f"portable_guide_link:{source}:{number}")
                    return match[0]
                old = resolve(row["old_stage"], url.path)
                retained = "retained source" in label
                target = old if retained else self.rebased_path(old)
                if guide and old in self.current_targets and self.current_targets[old] != row["position"]:
                    edge = (row["position"], self.current_targets[old], label, old)
                    require(not retained and self.edges[edge] < self.expected_edges[edge],
                            f"exact_current_reader_edge:{edge}")
                    self.edges[edge] += 1
                uri = url if resolve(row["new_stage"], url.path) == target else url._replace(
                    path=posixpath.relpath(target, row["new_stage"]))
                require(resolve(row["new_stage"], uri.path) == target, f"exact_link_resolution:{source}:{number}")
                check["links"].append({"file": self.copy_targets[source], "line": number, "label": label,
                                       "before_literal": literal, "literal": uri.geturl(),
                                       "before": old, "target": target})
                return f"[{label}]({uri.geturl()})"

            lines.append(LINK.sub(rebind, line))
        return "".join(lines).encode()

    def plan(self):
        for row in self.rows:
            self.row = row
            self.phase = f'planned exact source deltas:{row["work_id"]}'
            check = {"position": row["position"], "work_id": row["work_id"], "before": row["old"],
                     "old_edition_id": row["edition_id"], "edition_id": row["new_id"],
                     "variant": "typography-and-routes" if row["position"] in self.typography else "routes-only",
                     "files": [], "links": [], "printed_routes": [], "typography_lines": []}
            for source in row["sources"]:
                before = self.read(source)
                after = (self.typst if source.endswith(".typ") else self.markdown)(row, source, before, check)
                destination = self.copy_targets[source]
                self.raw_updates[source] = destination, after
                self.outputs[destination] = after
                lines = [{"line": i, "before_sha256": digest(a), "after_sha256": digest(b)}
                         for i, (a, b) in enumerate(zip(before.splitlines(keepends=True),
                                                        after.splitlines(keepends=True), strict=True), 1)
                         if a != b]
                check["files"].append({"before": ref_of(source, before), "after": ref_of(destination, after),
                                       "deltas": lines})
            self.checks[row["position"]] = check
        require(self.edges == self.expected_edges, f"ordered_reader_edges:{self.edges - self.expected_edges}")
        revised = []
        for row in self.rows:
            self.row = row
            self.phase = f'typed source closure:{row["work_id"]}'
            current = dict(row["old"])
            for key in ("composition", "build_inputs", "coverage", "entrypoint"):
                current[key] = self.rebase_ref(current[key])
            self.checks[row["position"]]["after"] = current
            revised.append(current)
        self.row = None
        return {**self.old_map, "previous": self.operand["previous_family_map"], "rows": revised}

    def verify_work(self, position):
        row = self.rows[position - 1]
        self.row = row
        check = self.checks[position]
        old, new = check["before"], check["after"]
        after = self.owner_read(new, row["new_ev"])
        before_scope = editions.table_binding(old["build_inputs"], row["old_ev"])
        previous = self.load(row["build"]["explanation"])
        old_parts = list(editions.iter_rows(row["build"]["parts"], before_scope, reads=self.reads,
                                           row_kind="part", subject=old["composition"]))
        old_content = list(editions.indexed_rows(previous["content_map"], before_scope,
                                                 row_kind="content", key="unit_id",
                                                 subject=old["composition"], reads=self.reads))
        require([(r["unit_id"], r["original"]) for r in old_content] ==
                [(r["unit_id"], r["original"]) for r in after["content"]],
                f"ordered_exact_original_units:{position}")
        comp_refs = [old["composition"], *(p["composition"] for p in old_parts)]
        original_labels = []
        for ref in dict((r["path"], r) for r in comp_refs).values():
            composition = self.load(ref)
            inventory = self.load(composition["label_inventory"])
            original_labels.append([r["label"] for r in inventory["labels"]])
        require(original_labels == [item["labels"] for item in after["labels"]]
                and self.load(old["composition"])["bibliography"] == after["bibliography"],
                f"exact_ordered_labels_and_bibliography:{position}")
        for a, b in zip(old_parts, after["parts"], strict=True):
            require(all(a[key] == b[key] for key in ("part_id", "title", "position"))
                    and b["destination"] == self.rebased_path(a["destination"]),
                    f"fixed_part_order_and_destination:{position}")
        for item in after["labels"]:
            composition = records.composition(item["composition"], self.reads)
            declared = [composition["entrypoint"], *composition["includes"], *composition["templates"]]
            paths = {r["path"] for r in declared}
            require(NAVIGATION in paths and (STYLE in paths) == (position in self.typography)
                    and (PAPER in paths) == (position not in self.typography),
                    f"exact_style_and_navigation_closure:{item['composition']['path']}")
            for ref in declared:
                if beneath(ref["path"], STAGE):
                    for _, target, _ in IMPORT.findall(self.open_ref(ref).decode()):
                        require(target in paths, f"exact_incident_include:{ref['path']}:{target}")
        parts = {p["destination"] for p in after["parts"]}
        actual_parts = {r["destination"] for r in check["printed_routes"] if "destination" in r}
        guide_pdf_links = set()
        for link in check["links"]:
            target = link["target"]
            if target in parts:
                require(not self.path(target).exists(), f"future_pdf_occupied:{target}")
                if link["file"] == after["guide"]["path"]:
                    guide_pdf_links.add(target)
                link["status"] = "declared_future_pdf"
            elif OPAQUE.search(target):
                require(self.path(target).is_file(), f"missing_opaque_link_operand:{target}")
                link["status"] = "exact_opaque_link_destination"
            elif beneath(target, "aether-flow-ontology/editions"):
                require(self.path(target).is_file(), f"missing_retained_edition_operand:{target}")
                link["status"] = "exact_retained_edition_destination"
            else:
                link["status"] = "reopened_exact_file"
                link["reference"] = ref_of(target, self.read(target))
        require(parts == guide_pdf_links == actual_parts, f"closed_guide_pdf_routes:{position}")
        if position == 3:
            path = f'{row["new_stage"]}/reader-prerequisites.md'
            require(any(self.open_ref(p["source"]) == self.read(path) for p in after["prerequisites"])
                    and any(l["target"] == path for l in check["links"]), "dynamics_prerequisite_alias")
            check["dynamics_prerequisite_alias"] = ref_of(path, self.read(path))
        if position == 9:
            guide = self.open_ref(after["guide"]).decode()
            require(len(re.findall(r'`aether-flow-ontology/editions/[^\x60]+`', guide)) == 1
                    and f'`{row["new_pdf"]}/`' in guide, "recovery_literal_guide_path")
        check["plan_units"] = self.unit_audit(old, new)
        check["question_readback"] = self.verify_question(row, previous["question"], after["scientific_question"])
        check["installed_owner"] = {
            **after, "content": len(after["content"]),
            "label_counts": [len(v["labels"]) for v in after["labels"]],
        }
        return check, {p: digest(raw) for p, raw in self.old_bytes.items()
                       if not (beneath(p, WORKER) or beneath(p, STAGE))}

    def write(self):
        for path, data in sorted(self.outputs.items()):
            require(beneath(path, WORKER) or beneath(path, STAGE), f"write_fit:{path}")
            destination = self.path(path, contents=True)
            if destination.exists():
                require(self.read_current(path) == data, f"immutable_collision:{path}")
                continue
            destination.parent.mkdir(parents=True, exist_ok=True)
            with open(os.open(destination, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o644),
                      "wb") as stream:
                stream.write(data)
                stream.flush()
                os.fsync(stream.fileno())
            require(self.read_current(path) == data, f"created_source_readback:{path}")

    def put(self, name, value):
        path, data = f"{WORKER}/{name}", encode(value)
        require(len(data) <= 250_000, f"task_evidence_size:{path}")
        self.outputs[path] = data
        return ref_of(path, data)


def current_owner():
    path = ROOT / TASK
    raw = path.read_bytes()
    require(digest(raw) == TASK_SHA, "changed_assigned_task_revision")
    require(admitted_scope(BINDING) == ROOT / WORKER, "installed_author_admission")
    task = json.loads(raw)
    own = task["orchestration"]["assignments"][ASSIGNMENT]
    require(path.read_bytes() == raw and task["revision"] == 1238
            and own["baseline"] == BASELINE and own["round"] == 1 and own["subtask_id"] == SUBTASK
            and own["fit"]["writes"] == [WORKER, STAGE], "exact_author_assignment")
    return own


def verify_work(position):
    return graph.verify_work(position)


def main():
    global graph
    own = current_owner()
    context = {Path(ref["path"]).name: ref for ref in own["context"]}
    namespace = dict(globals(), editions=editions, native=native, records=records, make_ref=ref_of)
    routines = [
        ("navigation-rebase.py", "Rebase", {"rebased_path", "rebase_ref", "transform"}),
        ("prepare-layout-successors.py", "Successors", {"owner_read", "unit_audit", "verify_question"}),
    ]
    inherited = []
    for name, kind, methods in routines:
        ref = context[name]
        require(any(beneath(ref["path"], path) for path in own["fit"]["reads"]), f"method_fit:{ref['path']}")
        raw = local_path(ROOT / safe_relative(ref["path"]), regular=True).read_bytes()
        require(digest(raw) == ref["sha256"], f"exact_predecessor_methods:{ref['path']}")
        inherited.append(load_methods(raw, ref["path"], kind, methods, namespace))
    graph = type("TypographySourceGraph", (SourceGraph, *inherited), {})(own)
    family = graph.plan()
    print(json.dumps({"planned_files": len(graph.outputs), "reference_spans": graph.span_counts,
                      "edition_ids": [r["new_id"] for r in graph.rows]}, sort_keys=True), flush=True)
    if sys.argv[1:] == ["inspect"]:
        return
    require(sys.argv[1:] == ["write-and-check"], "operation")
    require(digest((ROOT / TASK).read_bytes()) == TASK_SHA, "canonical_revision_changed_before_writes")
    graph.write()
    by_position, readbacks = {}, {}
    with ProcessPoolExecutor(max_workers=3, mp_context=get_context("fork")) as pool:
        work = {pool.submit(verify_work, row["position"]): row for row in graph.rows}
        for future in as_completed(work):
            row = work[future]
            try:
                check, observed = future.result()
            except (OSError, ValueError) as exc:
                raise ValueError(f'installed_source_owner:{row["work_id"]}:{exc}') from exc
            for path, sha256 in observed.items():
                require(readbacks.setdefault(path, sha256) == sha256, f"retained_read_disagreement:{path}")
            by_position[row["position"]] = graph.put(f'checks/work-{row["position"]:02d}.json', check)
            print(f'source owner passed {row["position"]} {row["work_id"]}', flush=True)
    for path, sha256 in readbacks.items():
        require(digest(graph.read_current(path)) == sha256, f"prior_bytes_changed:{path}")
    require(digest((ROOT / TASK).read_bytes()) == TASK_SHA, "canonical_revision_changed_before_source_handoff")
    family_ref = graph.put("family-map.json", family)
    evidence = graph.put("source-checks.json", {
        "family_map": family_ref, "work_checks": [by_position[i] for i in range(1, 10)],
        "task_revision": 1238, "task_sha256": TASK_SHA, "task_bytes": 7604595,
        "admission": "installed source_records.admitted_scope",
        "preserved_selected_prior_files": len(readbacks), "protected_live_and_prior_refs": graph.protected,
        "retained_reference_count": len(graph.external_refs), "raw_admission_references_opaque": sorted(graph.opaque_refs),
        "style": graph.style, "previous_style": graph.style_origin, "navigation": graph.macro,
        "typography_positions": sorted(graph.typography), "route_only_positions": [5, 6], "retained_rows": [],
        "guide_edges": 20, "editable_edges": 24, "part_destinations": 12, "versioned_source_spans": graph.span_counts,
        "applied_paragraph_spacing_em": 0.65, "applied_line_leading_em": 1.05, "applied_display_clearance_em": 1.0,
        "scope": "Static source and route evidence; native builds and all-page visual checks belong to the assigned owners.",
    })
    graph.write()
    print(json.dumps({"family_map": family_ref, "source_checks": evidence}, sort_keys=True), flush=True)


if __name__ == "__main__":
    main()
