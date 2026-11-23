"""Prepare the eight admitted source-only layout successors."""

import json
from collections import Counter
from concurrent.futures import ProcessPoolExecutor, as_completed
from hashlib import sha256
from multiprocessing import get_context
from pathlib import Path
import posixpath
import re
import sys
from urllib.parse import urlsplit


PROJECT = Path.cwd()
AREA = "Verification/aether-human-readable-workflow/TASK-20261115-13533EC8"
ASSIGNMENT = "family-qualified-layout-author"
ACTOR = "/root/human_readable_manager_g2/family_qualified_layout_author"
SUBTASK = "FAMILY-QUALIFIED-LAYOUT-SUCCESSOR"
WORKER = f"{AREA}/work/{ASSIGNMENT}"
STAGE = "aether-flow-ontology/publication/human-readable-r2-g2/task-clear"
TASK = ("Tasks/Task-ther-flow-human-readable-research-workflow-plan-"
        "20261115-106-2026-11-15--13533EC8/task.json")
TASK_SHA = "d2acd08ad88e1ec5c586c3850fec298f4b4edd74247c255f16b7500a700044ce"
BASELINE = "5cb85e97d2b7ddc67741482585260d7c05e1884862b161c0f62e7b72fc75f2f5"
EXECUTION = "EXEC-20261115-1065D00E-R2"
BINDING = {"task_path": TASK, "assignment": ASSIGNMENT, "actor": ACTOR,
           "execution": EXECUTION, "generation": 2}
PRIOR = {
    "path": f"{AREA}/work/family-final-guide-author/navigation-rebase.py",
    "sha256": "65172ad6e5b5b9c8df5e3405b64b7a24956d01f7ebd4ffa9f2e46f5b39210133",
}
PREVIOUS_CHECKS = {
    "path": f"{AREA}/work/family-guide-link-author/source-findings.json",
    "sha256": "1b35855b68d9b71015fbec375ba6daa0f50ba0c3b5a631ba58ee70610feeaccc",
}
OLD_MACRO = "aether-flow-ontology/publication/shared/human-readable-r2-g2/task-017/reading-navigation.typ"
CURRENT_MACRO = "aether-flow-ontology/publication/human-readable-r2-g2/task-fix/reading-navigation.typ"
FAMILY_FRAGMENT = "aether-flow-ontology/publication/shared/family-map.typ"
PAPER_STYLE = "aether-flow-ontology/publication/shared/paper.typ"
SOURCE = re.compile(r"(?:edition|part-\d{4})(?:-material)?\.typ")
OPENING = re.compile(r"(?:edition|part-\d{4})\.typ")
LINK = re.compile(r"\[([^\[\]\r\n]+)\]\(([^()\r\n]+)\)")
IMPORT = re.compile(r'(#(?:import|include) ")/([^"]+)(")')
MATH = re.compile(rb"\$[^$]*\$", re.DOTALL)
NAV_LINE = "#reading-navigation("
GUIDE_TUPLE = re.compile(r'\("([^"]+/)", "([^"]+/)", "([^"]+/guide\.md)"\)')
DETAILS = re.compile(r"`([^\x60]+\.png)` \(SHA-256 `([a-f0-9]{64})`\)|"
                     r"`([^\x60]+\.png)` SHA-256 `([a-f0-9]{64})`")

# Each row identifies the exact current held page, source line prefix and
# reversible spacing change. The Flagship paragraph has two contact points.
CONTACTS = {
    (1, "part-0001-material.typ"): (
        ("part-0001", 14, "No source evolution law is specified.", "gap", 1),
        ("part-0001", 19, "#block(below: 0.55em)[Write $K=", "block-above", 1),
    ),
    (1, "part-0002-material.typ"): (
        ("part-0002", 10, "Using $w^(2) = - c^(2)$ gives", "gap", 1),
    ),
    (1, "part-0003-material.typ"): (
        ("part-0003", 3, "A source rule that admitted only a subset", "gap", 1),
    ),
    (4, "part-0001.typ"): (
        ("part-0001", 6, "For a weak vacuum transverse-traceless wave about Minkowski", "leading", 2),
    ),
    (6, "family-map.typ"): (
        ("part-0001", 4, "  *Dynamics.* The second technical paper", "leading", 1),
    ),
}


def exact(ref):
    raw = (PROJECT / ref["path"]).read_bytes()
    if sha256(raw).hexdigest() != ref["sha256"]:
        raise ValueError(f"changed_exact_input:{ref['path']}")
    return raw


# Reuse only the neutral bounded reference/record rebaser from the reviewed
# predecessor. Its old assignment's entrypoint never runs.
sys.path.insert(0, str(PROJECT / "tools/physics"))
neutral = {"__name__": "bound_navigation_rebase"}
exec(compile(exact(PRIOR), PRIOR["path"], "exec"), neutral)
neutral.update(WORKER=WORKER, STAGE=STAGE)
editions = neutral["editions"]
records = neutral["records_v2"]
native = neutral["native_delivery"]
require = neutral["require"]
ref_of = neutral["make_ref"]
digest = neutral["digest"]
encode = neutral["encode"]
resolve = neutral["resolve_literal"]
inside = neutral["beneath"]
local_path = neutral["local_path"]
diff_lines = neutral["diff_lines"]

from source_records import admitted_scope

_reader_graph = None


def read_scoped_work(row):
    return _reader_graph.verify_work(row)


def current_assignment():
    task = json.loads(exact({"path": TASK, "sha256": TASK_SHA}))
    run = task["orchestration"]
    mine = run["assignments"][ASSIGNMENT]
    require(task["revision"] == 979 and task["task_id"] == "TASK-20261115-13533EC8"
            and run["execution_id"] == EXECUTION
            and run["generation"] == mine["generation"] == 2
            and mine["native_id"] == ACTOR and mine["state"] == "active"
            and mine["subtask_id"] == SUBTASK and mine["baseline"] == BASELINE
            and mine["fit"]["writes"] == [WORKER, STAGE],
            "current_layout_author_lease")
    return mine


def add_spacing(line, change):
    if change == "gap":
        return "#v(0.55em) " + line
    if change == "block-above":
        return line.replace("#block(below:", "#block(above: 0.75em, below:", 1)
    require(change == "leading", f"unknown_spacing:{change}")
    text = line.lstrip(" ")
    indent = line[:len(line) - len(text)]
    return indent + "#block[#set par(leading: 1.0em); " + text.rstrip("\n") + "]\n"


class Successors(neutral["Rebase"]):
    def __init__(self):
        mine = current_assignment()
        self.reads = mine["fit"]["reads"]
        self.old_bytes, self.raw_updates, self.outputs = {}, {}, {}
        self.rebased, self.in_progress = {}, set()
        self.copy_targets, self.record_roots = {}, {}
        self.span_counts = Counter()
        self.external_refs, self.opaque_refs = {}, set()
        self.handoffs, self.row, self.changed = {}, None, []
        self.phase = "exact release and observations"
        self.context = {Path(ref["path"]).name: ref for ref in mine["context"]}
        for ref in mine["context"]:
            self.open_ref(ref)
        self.format = self.context["g2-family-qualified-layout-successor-format.md"]
        self.operands = self.context["g2-family-qualified-layout-successor-operands.json"]
        operand = self.load(self.operands)
        self.operand = operand
        self.new_macro = self.context["reading-navigation.typ"]
        require(self.new_macro["path"] == CURRENT_MACRO
                and b"join these path lines without spaces." in self.open_ref(self.new_macro),
                "proven_joinable_navigation")
        self.old_map = self.load(operand["previous_family_map"])
        self.package_index = self.load(operand["selected_package_index"])
        require(self.old_map["plan"] == operand["plan"] and self.load(operand["plan"])["revision"] == 2
                and self.package_index["family_map"] == operand["previous_family_map"]
                and operand["editable_root"] == STAGE and operand["worker"] == ASSIGNMENT
                and operand["changed_positions"] == list(range(1, 9))
                and operand["retained_positions"] == [9],
                "bound_plan_and_eight_editions")
        self.live = self.load(PREVIOUS_CHECKS)["preserved_live_family_and_canonical_pdfs"]
        require(len(self.live) == 10 and self.live[0]["sha256"] == self.old_map["predecessor_family"]["sha256"],
                "live_family_and_alias_preimages")
        for ref in [*self.live, self.old_map["predecessor_family"]]:
            self.open_ref(ref)
        self.paper_style = ref_of(PAPER_STYLE, self.read(PAPER_STYLE))
        self.observations, self.title_observations = self.open_holds()
        self.guides = {}
        for old, package in zip(self.old_map["rows"], self.package_index["rows"], strict=True):
            require(all(old[k] == package[k] for k in ("position", "work_id")), "ordered_package_identity")
            self.add_work(old, package)
        require([row["position"] for row in self.old_map["rows"]] == list(range(1, 10)),
                "nine_work_order")
        for row in self.changed:
            for f in sorted(Path(row["old_stage"]).rglob("*")):
                if f.is_file():
                    old = f.as_posix()
                    self.read(old)
                    if f.parent.as_posix() == row["old_stage"] and (SOURCE.fullmatch(f.name) or f.suffix == ".md"):
                        self.copy_targets[old] = f"{row['new_stage']}/{f.name}"
        self.expected_edges = Counter(
            (edge["reader"], edge["target"], edge["href"])
            for edge in self.title_observations["current_guide_edges"]
        )
        for edge in self.title_observations["current_guide_edges"]:
            self.open_ref(edge["ref"])
            require(self.guides[edge["ref"]["path"]] == edge["target"], "selected_guide_edge")
        require(sum(self.expected_edges.values()) == 20, "frozen_twenty_guide_links")
        self.edges = Counter()

    def load(self, ref):
        return json.loads(self.open_ref(ref))

    def open_holds(self):
        observed = {}
        self.outcome_refs = []
        for ref in self.operand["current_actual_holds"]:
            hold = self.load(ref)
            for key in ("prior", "report", "rechecks", "native_completed_roster", "original_owner_read"):
                self.open_ref(hold[key])
                self.outcome_refs.append(hold[key])
            for work in hold["held"] + hold["passing"]:
                for key in ("layout", "package", "dispatch"):
                    self.open_ref(work[key])
                for defect in work["defects"]:
                    finding = self.open_ref(defect["findings"]).decode()
                    for key in ("pdf", "preview"):
                        self.open_ref(defect[key])
                    details = []
                    for a, b, c, d in DETAILS.findall(finding):
                        detail = {"path": a or c, "sha256": b or d}
                        self.open_ref(detail)
                        details.append(detail)
                    observed[(work["work_id"], defect["part_id"], defect["page"])] = {
                        **defect, "selected_detail_refs": details,
                    }
            if hold["passing"]:
                require(len(hold["passing"]) == 1
                        and hold["passing"][0]["work_id"] == "aether-flow-relativistic-recovery",
                        "recovery_exact_pass_operand")
                self.recovery_layout = hold["passing"][0]
        other = self.load(self.operand["additional_exact_title_page_findings"])
        for finding in other["visual_observations"]:
            for key in ("extraction", "guide", "image", "old_independent_disposition", "pdf"):
                self.open_ref(finding[key])
            require(finding["disposition"] == "material_printed_route" and not finding["literal_target_exists"],
                    "confirmed_retained_title_route")
        closure = self.load(self.operand["current_guide_and_companion_closure"])
        self.open_ref(closure["prior_local_pilot"])
        self.open_ref(closure["source_history"])
        for work in closure["rows"]:
            self.open_ref(work["guide"])
            for ref in work["companions"]:
                self.open_ref(ref)
        return observed, other

    def add_work(self, old, package):
        for name in ("entrypoint", "composition", "coverage"):
            self.open_ref(old[name])
        build = self.load(old["build_inputs"])
        package_value = self.load(package["package"])
        self.open_ref(package["observed"])
        require(build["logical_composition"] == old["composition"]
                and build["work_id"] == old["work_id"]
                and package_value["guide"] == build["guide"]
                and package_value["reader_profile"] == build["reader_profile"],
                f"exact_selected_package:{old['work_id']}")
        self.open_ref(build["guide"])
        work, edition = old["work_id"], build["edition_id"]
        self.guides[build["guide"]["path"]] = old["position"]
        old_stage = str(Path(build["guide"]["path"]).parent)
        old_ev = str(Path(old["build_inputs"]["path"]).parent)
        if old["position"] == 9:
            require(self.recovery_layout["package"] == package["package"], "recovery_package_exact")
            for member in Path(old_stage).rglob("*"):
                if member.is_file():
                    self.read(member.as_posix())
            self.recovery = (old, build, old_ev, package)
            return
        identity = {"work": work, "previous": old["build_inputs"], "format": self.format,
                    "operands": self.operands, "root": STAGE}
        new_id = digest(encode(identity))[:32]
        new_stage, new_ev = f"{STAGE}/{work}/{new_id}", f"{WORKER}/works/{work}/{new_id}"
        self.changed.append({**old, "old_row": old, "build": build, "package": package,
                             "edition_id": edition, "new_id": new_id, "old_stage": old_stage,
                             "new_stage": new_stage, "old_ev": old_ev, "new_ev": new_ev,
                             "old_pdf": editions.package_root("manuscript", work, edition),
                             "new_pdf": editions.package_root("manuscript", work, new_id)})
        self.record_roots[old_stage] = new_stage
        self.record_roots[old_ev] = new_ev

    def rebased_path(self, path):
        if self.row and self.row["position"] != 1 and path == OLD_MACRO:
            return CURRENT_MACRO
        if self.row and self.row["position"] == 6 and path == FAMILY_FRAGMENT:
            return f"{self.row['new_stage']}/family-map.typ"
        return super().rebased_path(path)

    def rebase_ref(self, ref, prior=False):
        if not prior and self.rebased_path(ref["path"]) == CURRENT_MACRO and ref["path"] == OLD_MACRO:
            self.open_ref(ref)
            return self.new_macro
        return super().rebase_ref(ref, prior=prior)

    def navigation(self, path, line, check):
        row = self.row
        old_id, new_id = row["edition_id"], row["new_id"]
        if row["position"] == 1:
            match = GUIDE_TUPLE.search(line)
            require(match is not None, f"comprehensive_route:{path}")
            before = match.groups()
            old_arg = match.group()
        else:
            before = tuple(fragment.decode() for fragment in neutral["RAW_PATH"].findall(line.encode()))
            old_arg = "[" + " ".join(f'#raw("{f}")' for f in before) + "]"
        require(len(before) == 3 and resolve(row["old_pdf"], "".join(before)) == row["build"]["guide"]["path"]
                and line.count(old_arg) == 1 and line.startswith(f'{NAV_LINE}"{old_id}",'),
                f"current_printed_path:{path}")
        relative = posixpath.relpath(f"{row['new_stage']}/guide.md", row["new_pdf"])
        fragments = (f"{posixpath.dirname(posixpath.dirname(posixpath.dirname(relative)))}/",
                     f"{row['work_id']}/", f"{new_id}/guide.md")
        require("".join(fragments) == relative and all(" " not in f for f in fragments)
                and len(max(fragments, key=len)) <= 56,
                f"three_unbroken_print_fragments:{path}")
        target = f"{row['new_stage']}/guide.md"
        require(resolve(row["new_pdf"], relative) == target, f"guide_from_versioned_pdf:{path}")
        new_arg = "(" + ", ".join(json.dumps(f) for f in fragments) + ")"
        new = line.replace(old_arg, new_arg, 1).replace(old_id, new_id, 1)
        require(new.replace(new_arg, old_arg, 1).replace(new_id, old_id, 1) == line,
                f"retained_opening_context:{path}")
        check["printed_guide_paths"].append({
            "source": self.rebased_path(path), "fragments": fragments, "joined": relative,
            "pdf_directory": row["new_pdf"], "destination": target,
            "join_instruction": self.new_macro, "before": "".join(before),
        })
        return new

    def typst(self, path, raw, check):
        row = self.row
        lines = raw.decode().splitlines(keepends=True)
        expected = set()
        routes_before = len(check["printed_guide_paths"])
        for i, line in enumerate(lines):
            if line.startswith(NAV_LINE):
                lines[i] = self.navigation(path, line, check)
            else:
                lines[i] = IMPORT.sub(lambda m: f"{m[1]}/{self.rebased_path(m[2])}{m[3]}", line)
            if lines[i] != line:
                expected.add(i + 1)
        if OPENING.fullmatch(Path(path).name) and path != FAMILY_FRAGMENT:
            require(len(check["printed_guide_paths"]) == routes_before + 1, f"single_opening_route:{path}")
        for part, page, prefix, change, contacts in CONTACTS.get((row["position"], Path(path).name), ()):
            matches = [i for i, line in enumerate(lines) if line.startswith(prefix)]
            require(len(matches) == 1, f"exact_spacing_anchor:{path}:{prefix}")
            i = matches[0]
            require(i + 1 not in expected, f"independent_spacing_anchor:{path}:{i+1}")
            original = lines[i]
            lines[i] = add_spacing(original, change)
            expected.add(i + 1)
            predecessor = self.observations[(row["work_id"], part, page)]
            require(predecessor["selected_detail_refs"], f"material_predecessor_detail:{part}:{page}")
            check["spacing"].append({
                "predecessor": predecessor, "observed_glyph_contacts": contacts,
                "original": ref_of(path, raw), "successor_path": self.rebased_path(path),
                "line": i + 1, "placement": change, "source_anchor": prefix,
                "before_line_sha256": digest(original.encode()),
                "after_line_sha256": digest(lines[i].encode()),
                "readiness": "Source spacing is staged. Confirm the exact rebuilt region at readable resolution.",
            })
        revised = "".join(lines).encode()
        require(set(diff_lines(raw, revised)) == expected and MATH.findall(raw) == MATH.findall(revised),
                f"exact_layout_only_typst_changes:{path}")
        return revised

    def markdown(self, path, raw, check):
        row = self.row
        old_root, new_root = row["old_stage"], row["new_stage"]
        name = Path(path).name
        text = raw.decode()
        old_id, new_id = row["edition_id"], row["new_id"]
        old_heading, new_heading = f"Edition `{old_id}`", f"Edition `{new_id}`"
        if name == "guide.md":
            require(text.count(old_heading) == 1, f"one_edition_heading:{path}")
        # A companion may already cite an earlier edition's evidence. Preserve
        # that explicit historical ID and rebase only clicked current locations.
        text = text.replace(old_heading, new_heading)

        def rebind(match):
            label, literal = match.groups()
            url = urlsplit(literal)
            if url.scheme or url.netloc or not url.path:
                return match[0]
            before = resolve(old_root, url.path)
            if "retained source" in label:
                require(before not in self.copy_targets, f"historical_source_exact:{path}:{literal}")
            after = self.rebased_path(before)
            if name == "guide.md" and before in self.guides and before != row["build"]["guide"]["path"]:
                edge = (row["position"], self.guides[before], literal)
                require(self.edges[edge] < self.expected_edges[edge], f"exact_current_guide_edge:{edge}")
                self.edges[edge] += 1
            new_url = url if resolve(new_root, url.path) == after else url._replace(
                path=posixpath.relpath(after, new_root))
            require(resolve(new_root, new_url.path) == after, f"guide_link_resolves:{path}:{literal}")
            check["links"].append({"source_name": name, "label": label, "prior": before,
                                   "target": after, "before_literal": literal,
                                   "after_literal": new_url.geturl()})
            return f"[{label}]({new_url.geturl()})"

        return LINK.sub(rebind, text).encode()

    def stage(self):
        for row in self.changed:
            self.row = row
            self.phase = f"source variants:{row['work_id']}"
            check = {"position": row["position"], "work_id": row["work_id"], "before_row": row["old_row"],
                     "before_edition_id": row["edition_id"], "after_edition_id": row["new_id"],
                     "printed_guide_paths": [], "spacing": [], "files": [], "links": []}
            sources = [path for path in self.copy_targets if inside(path, row["old_stage"])]
            if row["position"] == 6:
                sources.append(FAMILY_FRAGMENT)
            for path in sources:
                raw = self.read(path)
                updated = self.typst(path, raw, check) if path.endswith(".typ") else self.markdown(path, raw, check)
                dest = self.rebased_path(path)
                self.raw_updates[path] = (dest, updated)
                self.outputs[dest] = updated
                check["files"].append({"before": ref_of(path, raw), "after": ref_of(dest, updated),
                                       "changed_lines": diff_lines(raw, updated)})
            self.handoffs[row["position"]] = check

        revised = list(self.old_map["rows"])
        for row in self.changed:
            self.row = row
            self.phase = f"typed closure:{row['work_id']}"
            after = {**row["old_row"]}
            for field in ("composition", "build_inputs", "coverage", "entrypoint"):
                after[field] = self.rebase_ref(after[field])
            self.handoffs[row["position"]]["after_row"] = after
            revised[row["position"] - 1] = after
        self.row = None
        require(self.edges == self.expected_edges and revised[8] == self.old_map["rows"][8],
                "twenty_guide_edges_and_exact_recovery")
        require(sum(len(c["printed_guide_paths"]) for c in self.handoffs.values()) == 12
                and sum(s["observed_glyph_contacts"] for c in self.handoffs.values() for s in c["spacing"]) == 7,
                "five_comprehensive_seven_standalone_openings_and_seven_contacts")
        for row in self.changed:
            self.phase = f"preflight guide and companion destinations:{row['work_id']}"
            for link in self.handoffs[row["position"]]["links"]:
                target = link["target"]
                if target not in self.outputs and not inside(target, row["new_pdf"]):
                    self.read(target)
        return {**self.old_map, "previous": self.operand["previous_family_map"], "rows": revised}

    def owner_read(self, row, scope):
        build = self.load(row["build_inputs"])
        current = editions.table_binding(row["build_inputs"], scope)
        comp = records.composition(row["composition"], self.reads)
        require(comp["entrypoint"] == row["entrypoint"]
                and build["logical_composition"] == row["composition"], "edition_source_binding")
        exp = editions.inspect_explanation(build["explanation"], row["composition"], self.reads, current=current)
        require(exp["reader_profile"] == build["reader_profile"], "edition_profile_binding")
        companions = list(editions.iter_rows(build["companions"], current, reads=self.reads, row_kind="source",
                                            subject=row["composition"]))
        for item in companions:
            self.open_ref(item["source"])
        profile = self.load(build["reader_profile"])
        prerequisites = list(editions.iter_rows(profile["prerequisites"], current, reads=self.reads,
                                                row_kind="source", subject=row["composition"]))
        parts = list(editions._part_scope(build, row["build_inputs"], scope, self.reads))
        refs = [row["composition"], *(part["composition"] for part in parts)]
        labels = []
        for ref in dict((ref["path"], ref) for ref in refs).values():
            inv = native.label_inventory(ref)
            labels.append({"composition": ref, "labels": [item["label"] for item in inv["labels"]]})
        content = list(editions.indexed_rows(exp["content_map"], current, row_kind="content", key="unit_id",
                                            subject=row["composition"], reads=self.reads))
        return {"build": row["build_inputs"], "guide": build["guide"], "explanation": build["explanation"],
                "profile": build["reader_profile"], "companions": companions, "prerequisites": prerequisites,
                "parts": parts, "labels": labels, "bibliography": comp["bibliography"],
                "scientific_question": exp["question"], "content": content, "scope": scope}

    def unit_audit(self, old, new):
        previous, successor = (self.load(r) for r in (old["coverage"], new["coverage"]))
        require(previous["total_dispositions"] == successor["total_dispositions"], "plan_unit_dispositions")
        expected = sum(previous["total_dispositions"].values())
        unit_ids = []
        for before_ref, after_ref in zip(previous["exact_unit_shards"], successor["exact_unit_shards"], strict=True):
            before, after = (self.load(r) for r in (before_ref, after_ref))
            for a, b in zip(before["rows"], after["rows"], strict=True):
                require(all(a.get(k) == b.get(k) for k in
                            ("unit_id", "before", "disposition", "kind", "citations", "label_tokens")),
                        f"exact_source_unit:{a['unit_id']}")
                unit_ids.append(a["unit_id"])
                require(len(a["after"]) == len(b["after"]), f"ordered_unit_destinations:{a['unit_id']}")
                for span in b["after"]:
                    data = self.open_ref(span["source"]).splitlines(keepends=True)
                    start, end = span["start_line"], span["end_line"]
                    require(1 <= start <= end <= len(data)
                            and digest(b"".join(data[start - 1:end])) == span["span_sha256"],
                            f"current_source_unit_span:{a['unit_id']}:{span['source']['path']}")
        require(len(unit_ids) == expected, f"all_plan_units:{old['work_id']}:{len(unit_ids)}:{expected}")
        return {"count": len(unit_ids), "distinct_ids": len(set(unit_ids)),
                "ordered_unit_ids_sha256": digest(encode(unit_ids)),
                "before": old["coverage"], "after": new["coverage"]}

    def verify_question(self, row, before, after):
        if before == after:
            self.open_ref(before)
            return "original_reference"
        old = self.open_ref(before)
        new = self.open_ref(after)
        original_path = f"{row['old_stage']}/reader-prerequisites.md"
        current_path = f"{row['new_stage']}/reader-prerequisites.md"
        require(self.read(original_path) == self.read(current_path),
                f"same_byte_question_prerequisite:{row['work_id']}")
        rounded = json.loads(new.replace(current_path.encode(), original_path.encode()))
        require(rounded == json.loads(old), f"question_fields_exact:{row['work_id']}")
        return "rebound_same_byte_prerequisite_only"

    def verify_work(self, row):
        self.row = row
        original_cache = set(self.old_bytes)
        check = self.handoffs[row["position"]]
        old, new = check["before_row"], check["after_row"]
        print(f"installed source and explanation owners:{row['work_id']}", flush=True)
        before = self.owner_read(old, row["old_ev"])
        after = self.owner_read(new, row["new_ev"])
        require(before["bibliography"] == after["bibliography"]
                and [x["labels"] for x in before["labels"]] == [x["labels"] for x in after["labels"]],
                f"protected_bibliography_and_labels:{row['work_id']}")
        check["scientific_question_readback"] = self.verify_question(
            row, before["scientific_question"], after["scientific_question"])
        for a, b in zip(before["parts"], after["parts"], strict=True):
            require(all(a[k] == b[k] for k in ("position", "part_id", "title"))
                    and b["destination"] == self.rebased_path(a["destination"]),
                    f"ordered_pdf_destinations:{row['work_id']}")
        require([(r["unit_id"], r["original"]) for r in before["content"]] ==
                [(r["unit_id"], r["original"]) for r in after["content"]],
                f"ordered_explanation_unit_coverage:{row['work_id']}")
        check["plan_units"] = self.unit_audit(old, new)
        check["before_owner"] = {**before, "content": len(before["content"])}
        check["after_owner"] = {**after, "content": len(after["content"])}
        self.check_references(row, check, after)
        observed = {p: digest(raw) for p, raw in self.old_bytes.items() if p not in original_cache
                    and not inside(p, WORKER) and not inside(p, STAGE)}
        return check, observed

    def verify(self, family_map):
        global _reader_graph
        _reader_graph = self
        additional_reads = {}
        # These owners only read exact source records. Bound parallelism lets
        # the smaller works finish while the comprehensive owner checks run.
        with ProcessPoolExecutor(max_workers=3, mp_context=get_context("fork")) as executor:
            jobs = {executor.submit(read_scoped_work, row): row["position"] for row in self.changed}
            for future in as_completed(jobs):
                position = jobs[future]
                self.phase = f"current installed owner readback:{position}"
                check, observed = future.result()
                self.handoffs[position] = check
                additional_reads.update(observed)
                path = f"{WORKER}/checks/work-{position:02d}.json"
                raw = encode(check)
                require(len(raw) <= 250_000, f"bounded_evidence:{path}")
                target = local_path(PROJECT / path)
                target.parent.mkdir(parents=True, exist_ok=True)
                if target.exists():
                    require(target.read_bytes() == raw, f"immutable_work_check:{path}")
                else:
                    with target.open("xb") as handle:
                        handle.write(raw)
                print(f"installed readback passed:{position}:{digest(raw)}", flush=True)
        _reader_graph = None
        self.row = None
        self.phase = "retained Recovery and publication readback"
        old, _, scope, package = self.recovery
        require(family_map["rows"][8] == old and encode(family_map["rows"][8]) == encode(old),
                "byte_exact_recovery_map_row")
        recovery = self.owner_read(old, scope)
        evidence = {"row": old, "row_sha256": digest(encode(old)), "package": package,
                    "layout": self.recovery_layout,
                    "installed_readback": {**recovery, "content": len(recovery["content"])}}
        preserved = {
            path: digest(raw) for path, raw in self.old_bytes.items()
            if not inside(path, WORKER) and not inside(path, STAGE)
        }
        for path, checksum in additional_reads.items():
            require(preserved.setdefault(path, checksum) == checksum, f"same_readback_bytes:{path}")
        for path, checksum in preserved.items():
            exact({"path": path, "sha256": checksum})
        return evidence, preserved, sum(len(check["links"]) for check in self.handoffs.values())

    def check_references(self, row, check, current):
        comp_refs = [item["composition"] for item in current["labels"]]
        for comp_ref in comp_refs:
            comp = records.composition(comp_ref, self.reads)
            refs = [comp["entrypoint"], *comp["includes"], *comp["templates"]]
            paths = {ref["path"] for ref in refs}
            require(CURRENT_MACRO in paths and (OLD_MACRO in paths) == (row["position"] == 1),
                    f"exact_navigation_template_input:{comp_ref['path']}")
            for ref in refs:
                if not inside(ref["path"], row["new_stage"]):
                    continue
                imports = [match[1] for match in IMPORT.findall(self.open_ref(ref).decode())]
                require(set(imports) <= paths, f"declared_source_imports:{ref['path']}:{set(imports) - paths}")
        prospective = {part["destination"] for part in current["parts"]}
        for link in check["links"]:
            target = link["target"]
            if target in prospective:
                link["status"] = "prospective_reviewed_pdf_destination"
            else:
                link["target_ref"] = ref_of(target, self.read(target))
        require(prospective <= {link["target"] for link in check["links"]},
                f"guide_covers_all_parts:{row['work_id']}")
        self.open_ref(current["guide"])
        if row["position"] == 3:
            path = f"{row['new_stage']}/reader-prerequisites.md"
            typed = {item["source"]["sha256"] for item in current["prerequisites"]}
            public = ref_of(path, self.read(path))
            require(public["sha256"] in typed
                    and any(link["source_name"] == "guide.md" and link["target"] == path for link in check["links"]),
                    "dynamics_public_prerequisite_same_bytes")
            check["dynamics_prerequisite"] = {"public_destination": public,
                "retained_typed_sources": current["prerequisites"]}

    def save_evidence(self, family_map, admission, recovery, preserved, link_count):
        def put(name, value):
            path = f"{WORKER}/{name}"
            raw = encode(value)
            require(len(raw) <= 250_000, f"bounded_evidence:{path}")
            self.outputs[path] = raw
            return ref_of(path, raw)

        map_ref = put("family-map.json", family_map)
        recovery_ref = put("checks/work-09-recovery.json", recovery)
        work_refs = [put(f"checks/work-{pos:02d}.json", check) for pos, check in self.handoffs.items()]
        prior_refs = []
        entries = sorted(preserved.items())
        for start in range(0, len(entries), 150):
            prior_refs.append(put(f"checks/preserved-{start // 150 + 1:02d}.json",
                                  dict(entries[start:start + 150])))
        findings_ref = put("source-findings.json", {
            "family_map": map_ref, "bound_operands": self.operands, "format": self.format,
            "admission": admission, "work_checks": work_refs, "retained_recovery": recovery_ref,
            "prior_visual_rechecks_and_holds": self.outcome_refs,
            "retained_title_observations": self.operand["additional_exact_title_page_findings"],
            "source_owner_operations": ["records_v2.composition", "edition_records.inspect_explanation",
                                        "edition_records._part_scope", "native_delivery.label_inventory"],
            "old_family_and_nine_current_aliases": self.live, "old_shared_style": self.paper_style,
            "preserved_byte_refs": prior_refs, "preserved_file_count": len(entries),
            "current_guide_edges": sum(self.edges.values()), "guide_and_companion_local_links": link_count,
            "rebound_records": len(self.rebased), "span_counts": dict(self.span_counts),
            "ready_for": "Qualified native staging and independent current all-page review",
        })
        self.write_outputs()
        print(json.dumps({"map": map_ref, "findings": findings_ref, "works": work_refs,
                          "recovery": recovery_ref}), flush=True)


def main():
    graph = Successors()
    try:
        family_map = graph.stage()
        print(json.dumps({"versioned_file_count": len(graph.outputs), "spans": graph.span_counts,
                          "editions": {r["work_id"]: r["new_id"] for r in graph.changed}}), flush=True)
        if sys.argv[1:] == ["inspect"]:
            return
        require(sys.argv[1:] == ["write-and-verify"], "specified_operation")
        graph.phase = "installed write admission"
        current_assignment()
        require(admitted_scope(BINDING) == PROJECT / WORKER, "installed_source_owner_scope")
        admission = {"binding": BINDING, "admitted_scope": WORKER, "canonical_revision": 979,
                     "canonical_sha256": TASK_SHA, "baseline": BASELINE}
        current_assignment()
        graph.phase = "versioned write"
        for name, raw in graph.outputs.items():
            path = local_path(PROJECT / name)
            require(not path.exists() or path.read_bytes() == raw, f"immutable_collision:{name}")
        graph.write_outputs()
        recovery, preserved, link_count = graph.verify(family_map)
        graph.phase = "direct result evidence"
        current_assignment()
        graph.save_evidence(family_map, admission, recovery, preserved, link_count)
    except (OSError, ValueError) as exc:
        raise SystemExit(f"{graph.phase}: {exc}") from exc


if __name__ == "__main__":
    main()
