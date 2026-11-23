"""Prepare and statically verify the exact family guide route successor."""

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
from stat import S_ISREG
import sys
from urllib.parse import urlsplit

ROOT = Path.cwd()
TASK = ("Tasks/Task-ther-flow-human-readable-research-workflow-plan-"
        "20261115-106-2026-11-15--13533EC8/task.json")
TASK_SHA = "e35d0bee1ab869d6ee241d83305a7b97303a4a4670021410b0b71c1b06207730"
REVISION = 1087
BASELINE = "0f81093481ef3825701006d91497367f0c5f709028bff23535ac312b84177e55"
SUBTASK = "FAMILY-GUIDE-PROSE-ROUTE"
AREA = "Verification/aether-human-readable-workflow/TASK-20261115-13533EC8"
WORKER = f"{AREA}/work/family-guide-prose-author"
STAGE = "aether-flow-ontology/publication/human-readable-r2-g2/task-route"
MACRO = "aether-flow-ontology/publication/human-readable-r2-g2/task-fix/reading-navigation.typ"
BINDING = {
    "task_path": TASK,
    "assignment": "family-guide-prose-author",
    "actor": "/root/human_readable_manager_g2/family_guide_prose_author",
    "execution": "EXEC-20261115-1065D00E-R2",
    "generation": 2,
}
OLD_RESULT = "family-qualified-layout-author-g2-result"
OPENING = re.compile(r"(?:edition|part-\d{4})\.typ")
IMPORT = re.compile(rb'(#(?:import|include) ")/([^"]+)(")')
LINK = re.compile(r"\[([^\[\]\r\n]+)\]\(([^()\r\n]+)\)")
FRAGMENTS = re.compile(r'\("([^"]+/)", "([^"]+/)", "([^"]+/guide\.md)"\)')
NEIGHBOR = re.compile(r'(previous|next): "(part-\d{4}\.pdf)"')
CHECKOUT = re.compile(r'\x60(aether-flow-ontology/[^ \x60]+)\x60')
OPAQUE_PATH = re.compile(r"(^|/)(?:admission|scope-incident)(?:[./_-]|$)", re.I)
MATH = re.compile(rb"\$[^$]*\$", re.DOTALL)
REPLACEMENT = "The part table links to this edition’s PDFs in the project checkout."

sys.path.insert(0, str(ROOT / "tools/physics"))
import edition_records as editions
import native_delivery as native
import records_v2 as records
from source_records import _task_snapshot, admitted_scope, local_path, safe_relative


def require(condition, detail):
    if not condition:
        raise ValueError(detail)


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def encode(value):
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2) + "\n").encode()


def ref_of(path, raw):
    return {"path": path, "sha256": digest(raw)}


def beneath(path, root):
    return path == root or path.startswith(root + "/")


def resolve(parent, relative):
    return str(safe_relative(posixpath.normpath(posixpath.join(parent, relative))))


def changed_lines(before, after):
    old, new = before.splitlines(keepends=True), after.splitlines(keepends=True)
    require(len(old) == len(new), "protected_line_count")
    return [i for i, (a, b) in enumerate(zip(old, new, strict=True), 1) if a != b]


def accepted():
    require(admitted_scope(BINDING) == ROOT / WORKER, "source_author_admitted_scope")
    task, _, _, exact = _task_snapshot(BINDING)
    own = task["orchestration"]["assignments"][BINDING["assignment"]]
    require(digest(exact) == TASK_SHA and task["revision"] == REVISION
            and own["baseline"] == BASELINE and own["round"] == 1
            and own["subtask_id"] == SUBTASK and own["fit"]["writes"] == [WORKER, STAGE],
            "current_source_author_binding")
    return task, own


class Direct:
    """Check direct source reads against the admitted fit and exact role limits."""

    def path(self, path, *, body=False):
        path = str(safe_relative(path))
        require(any(beneath(path, r) for r in self.reads), f"read_fit:{path}")
        if body:
            require(not OPAQUE_PATH.search(path) and "/editions/" not in path,
                    f"opaque_body:{path}")
        return local_path(ROOT / path)

    def read_current(self, path):
        file = self.path(path, body=True)
        with open(os.open(file, os.O_RDONLY | os.O_NOFOLLOW), "rb") as handle:
            a = os.fstat(handle.fileno())
            require(S_ISREG(a.st_mode) and a.st_nlink == 1, f"read_regular:{path}")
            raw = handle.read()
            b = os.fstat(handle.fileno())
        require((a.st_size, a.st_mtime_ns, a.st_ctime_ns) ==
                (len(raw), b.st_mtime_ns, b.st_ctime_ns), f"read_changed:{path}")
        return raw

    def read(self, path):
        if path not in self.old_bytes:
            self.old_bytes[path] = self.read_current(path)
        return self.old_bytes[path]

    def open_ref(self, ref):
        raw = self.read(ref["path"])
        require(digest(raw) == ref["sha256"], f"frozen_operand_digest:{ref['path']}")
        return raw

    def load(self, ref):
        return json.loads(self.open_ref(ref))

    def inspect_file(self, path):
        file = self.path(path)
        info = file.stat()
        require(S_ISREG(info.st_mode), f"local_destination_regular:{path}")
        return {"status": "existing_local_file", "bytes": info.st_size}


def load_methods(direct, ref, class_name, names, namespace):
    """Load only named graph methods from the digest-checked predecessor."""
    tree = ast.parse(direct.open_ref(ref), ref["path"])
    definition = next(n for n in tree.body if isinstance(n, ast.ClassDef) and n.name == class_name)
    definition.bases = []
    definition.body = [n for n in definition.body if isinstance(n, ast.FunctionDef) and n.name in names]
    require({n.name for n in definition.body} == names, f"bound_graph_methods:{ref['path']}")
    for key in ("BEFORE_KEYS", "OPAQUE_KEYS"):
        for statement in tree.body:
            if isinstance(statement, ast.Assign) and any(
                isinstance(t, ast.Name) and t.id == key for t in statement.targets
            ):
                namespace[key] = ast.literal_eval(statement.value)
    exec(compile(ast.Module(body=[definition], type_ignores=[]), ref["path"], "exec"), namespace)
    return namespace[class_name]


class GuideGraph(Direct):
    def configure(self, task, own):
        self.reads = own["fit"]["reads"]
        self.old_bytes, self.raw_updates, self.outputs, self.rebased = {}, {}, {}, {}
        self.copy_targets, self.record_roots, self.external_refs, self.opaque_refs = {}, {}, {}, set()
        self.in_progress, self.span_counts = set(), Counter()
        self.work, self.handoffs, self.guides = [], {}, {}
        self.edges = []
        self.phase = "released source graph"
        self.context = {Path(ref["path"]).name: ref for ref in own["context"]}
        self.format = self.context["g2-family-guide-prose-route-successor-format.md"]
        self.operands = self.context["g2-family-guide-prose-route-operands.json"]
        self.operand = self.load(self.operands)
        self.diagnostic = self.load(self.operand["diagnostic"])
        self.printed = self.load(self.diagnostic["printed_text_paths"])
        self.old_map = self.load(self.operand["previous_family_map"])
        self.retained_v2 = self.context["g2-family-v2-retained-owner-preflight-r532.json"]
        retained_v2 = self.load(self.retained_v2)
        self.open_ref(self.format)
        require(self.operand["editable_root"] == STAGE
                and self.operand["worker"] == BINDING["assignment"]
                and self.operand["changed_positions"] == list(range(1, 9))
                and self.operand["prose_positions"] == [1, 2, 3, 7, 8]
                and self.operand["retained_positions"] == [9]
                and self.old_map["plan"] == self.operand["plan"]
                and self.load(self.operand["plan"])["revision"] == 2,
                "bound_plan_and_work_selection")
        result = task["orchestration"]["results"][OLD_RESULT]
        self.prior_report = next(r for r in result["changes"] if r["path"].endswith("/source-findings.json"))
        self.prior = self.load(self.prior_report)
        require(self.prior["family_map"] == self.operand["previous_family_map"]
                and len(self.prior["work_checks"]) == 8
                and all(r in result["checks"] for r in [*self.prior["work_checks"], self.prior["retained_recovery"]]),
                "exact_qualified_source_checks")
        self.live = self.prior["old_family_and_nine_current_aliases"]
        require(len(self.live) == 10
                and self.live[0] == retained_v2["live_family"] == self.diagnostic["observed_publication_predecessor"]
                and self.old_map["predecessor_family"] == retained_v2["frozen_family"],
                "bound_retained_publication")
        for ref in [*self.live, self.old_map["predecessor_family"]]:
            self.open_ref(ref)
        self.recovery = self.load(self.prior["retained_recovery"])
        require(self.recovery["row"] == self.old_map["rows"][8]
                and self.recovery["row_sha256"] == digest(encode(self.old_map["rows"][8]))
                and self.recovery["layout"]["disposition"] == "passed",
                "bound_retained_recovery")
        macro_raw = self.read(MACRO)
        self.macro = ref_of(MACRO, macro_raw)
        require(b"join these path lines without spaces." in macro_raw, "unchanged_join_instruction")
        for i, (map_row, diagnostic) in enumerate(
            zip(self.old_map["rows"], self.diagnostic["rows"], strict=True), 1
        ):
            require(map_row["position"] == i and map_row["work_id"] == diagnostic["work"], "exact_family_order")
            check = self.load(self.prior["work_checks"][i - 1]) if i <= 8 else None
            self.add_work(map_row, diagnostic, check)
        require(len(self.work) == 9 and len(self.printed["rows"]) == 12, "nine_works_twelve_parts")

    def add_work(self, map_row, diagnostic, check):
        build = self.load(map_row["build_inputs"])
        work, edition = map_row["work_id"], build["edition_id"]
        guide = build["guide"]
        require(build["work_id"] == work and build["logical_composition"] == map_row["composition"]
                and guide == diagnostic["guide"], "exact_build_and_guide")
        self.open_ref(guide)
        old_stage = str(Path(guide["path"]).parent)
        old_ev = str(Path(map_row["build_inputs"]["path"]).parent)
        old_pdf = editions.package_root("manuscript", work, edition)
        require(old_pdf == diagnostic["directory"], "exact_old_pdf_directory")
        new_id, new_stage, new_ev, new_pdf = edition, old_stage, old_ev, old_pdf
        source_refs = []
        if check is not None:
            require(check["after_row"] == map_row and check["after_edition_id"] == edition
                    and check["after_owner"]["guide"] == guide, "bound_previous_source_variant")
            identity = {"work": work, "previous": map_row["build_inputs"],
                        "format": self.format, "operands": self.operands, "root": STAGE}
            new_id = digest(encode(identity))[:32]
            new_stage, new_ev = f"{STAGE}/{work}/{new_id}", f"{WORKER}/works/{work}/{new_id}"
            new_pdf = editions.package_root("manuscript", work, new_id)
            require(new_id != edition and beneath(old_stage, STAGE.rsplit("/", 1)[0] + "/task-clear"),
                    f"versioned_guide_root:{work}")
            self.record_roots[old_stage], self.record_roots[old_ev] = new_stage, new_ev
            for member in check["files"]:
                ref = member["after"]
                path = Path(ref["path"])
                require(path.parent.as_posix() == old_stage and path.suffix in {".md", ".typ"},
                        f"selected_source_member:{ref['path']}")
                self.open_ref(ref)
                self.copy_targets[ref["path"]] = f"{new_stage}/{path.name}"
                source_refs.append(ref)
            require(guide in source_refs and map_row["entrypoint"] in source_refs, "selected_opening_and_guide")
        row = {**map_row, "old_row": map_row, "prior_check": check, "diagnostic": diagnostic,
               "build": build, "edition_id": edition, "new_id": new_id,
               "old_stage": old_stage, "new_stage": new_stage, "old_ev": old_ev, "new_ev": new_ev,
               "old_pdf": old_pdf, "new_pdf": new_pdf, "source_refs": source_refs}
        self.work.append(row)
        self.guides[guide["path"]] = row

    def rebase_ref(self, ref, prior=False):
        path = ref["path"]
        if prior or self.rebased_path(path) == path or OPAQUE_PATH.search(path):
            self.external_refs[path, ref["sha256"]] = ref
            return ref
        return super().rebase_ref(ref, prior=prior)

    def printed_route(self, row, source, line, revised):
        old = FRAGMENTS.search(line)
        require(old is not None and line.count(old.group()) == 1, f"three_print_fragments:{source}")
        prefix = f'#reading-navigation("{row["edition_id"]}", "{row["work_id"]}", '
        require(line.startswith(prefix)
                and resolve(row["old_pdf"], "".join(old.groups())) == row["build"]["guide"]["path"],
                f"bound_old_printed_route:{source}")
        guide = f"{row['new_stage']}/guide.md"
        relative = posixpath.relpath(guide, row["new_pdf"])
        current = (posixpath.dirname(posixpath.dirname(posixpath.dirname(relative))) + "/",
                   f"{row['work_id']}/", f"{row['new_id']}/guide.md")
        require("".join(current) == relative and resolve(row["new_pdf"], relative) == guide
                and all(" " not in f for f in current)
                and [len(f) for f in current] == [len(f) for f in old.groups()],
                f"future_pdf_guide_resolution:{source}")
        new = line.replace(old.group(), "(" + ", ".join(json.dumps(f) for f in current) + ")", 1)
        new = new.replace(prefix, prefix.replace(row["edition_id"], row["new_id"], 1), 1)
        require(new == line or revised, f"recovery_opening_exact:{source}")
        evidence = {"before_fragments": list(old.groups()), "fragments": list(current),
                    "guide": guide, "relative_to": row["new_pdf"], "joined": relative,
                    "before_source": source, "source": self.rebased_path(source),
                    "navigation_template": self.macro}
        if Path(source).name != "edition.typ":
            before_pdf = f"{row['old_pdf']}/{Path(source).stem}.pdf"
            observed = next(r for r in self.printed["rows"] if r["destination"] == before_pdf)
            actual = [[key.title(), file] for key, file in NEIGHBOR.findall(line)]
            require(observed["guide"] == row["build"]["guide"] and observed["printed_join_instruction"]
                    and observed["extracted_path"].splitlines() == list(old.groups())
                    and observed["joined_path"] == "".join(old.groups()) and observed["neighbors"] == actual,
                    f"qualified_predecessor_printed_path:{source}")
            evidence.update(destination=f"{row['new_pdf']}/{Path(source).stem}.pdf",
                            prior_qualified_print_observation=observed)
        return new, evidence

    def typst(self, row, source, raw, check):
        lines = raw.splitlines(keepends=True)
        routes = [i for i, line in enumerate(lines) if line.startswith(b"#reading-navigation(")]
        require(len(routes) == bool(OPENING.fullmatch(Path(source).name)), f"source_opening_count:{source}")
        expected = set()
        for i, line in enumerate(lines):
            if i in routes:
                changed, binding = self.printed_route(row, source, line.decode(), True)
                check["printed_guide_paths"].append(binding)
                new = changed.encode()
            else:
                new = IMPORT.sub(lambda m: m[1] + b"/" + self.rebased_path(m[2].decode()).encode() + m[3], line)
            if new != line:
                expected.add(i + 1)
                lines[i] = new
        revised = b"".join(lines)
        require(set(changed_lines(raw, revised)) == expected and MATH.findall(raw) == MATH.findall(revised),
                f"only_source_navigation_and_import_lines:{source}")
        return revised

    def markdown(self, row, source, raw, check):
        guide = source == row["build"]["guide"]["path"]
        old_heading, new_heading = (f"Edition {chr(96)}{row[k]}{chr(96)}" for k in ("edition_id", "new_id"))
        old, new = row["old_stage"], row["new_stage"]
        nhead = nprose = 0
        stale = row["diagnostic"]["literal_project_checkout_paths"]
        selected = guide and row["position"] in self.operand["prose_positions"]
        lines = []
        for number, line in enumerate(raw.decode().splitlines(keepends=True), 1):
            if line.startswith(old_heading):
                line = line.replace(old_heading, new_heading, 1)
                nhead += 1
            if selected and number == stale[0]["line"]:
                require(len(stale) == 1 and line.rstrip("\r\n") == stale[0]["text"] and not stale[0]["selected"],
                        f"exact_prose_operand:{source}:{number}")
                first, delimiter, rest = line.partition(". ")
                require(first.startswith("After reviewed installation the PDFs use ")
                        and delimiter and rest.startswith("Within that directory "),
                        f"exact_existing_sentence_remainder:{source}:{number}")
                change = REPLACEMENT + delimiter[1:] + rest
                check["prose_change"] = {"line": number, "before": line.rstrip("\r\n"),
                                         "after": change.rstrip("\r\n"), "retained_remainder": rest.rstrip("\r\n")}
                line, nprose = change, nprose + 1

            def rebind(match):
                label, literal = match.groups()
                url = urlsplit(literal)
                if url.scheme or url.netloc or not url.path:
                    return match[0]
                before = resolve(old, url.path)
                after = self.copy_targets.get(before, before)
                if before in row["diagnostic"]["parts"]:
                    after = f"{row['new_pdf']}/{Path(before).name}"
                if "retained source" in label:
                    require(after == before, f"explicit_retained_link:{source}:{number}")
                if guide and before in self.guides:
                    target_row = self.guides[before]
                    edge = {"line": number, "target": before, "work": target_row["work_id"]}
                    require(edge in row["diagnostic"]["current_guide_links"]
                            and after == f"{target_row['new_stage']}/guide.md",
                            f"selected_current_cross_guide:{source}:{number}")
                    self.edges.append({**edge, "reader": row["work_id"], "selected_target": after,
                                       "rebound": after != before})
                dest = url if resolve(new, url.path) == after else url._replace(path=posixpath.relpath(after, new))
                require(resolve(new, dest.path) == after, f"local_navigation_target:{source}:{number}")
                check["links"].append({"file": Path(source).name, "line": number, "label": label,
                                       "before_literal": literal, "literal": dest.geturl(),
                                       "previous": before, "target": after})
                return f"[{label}]({dest.geturl()})"

            require(line.count("](") == len(LINK.findall(line)), f"visible_markdown_link_forms:{source}:{number}")
            lines.append(LINK.sub(rebind, line))
        require((not guide or nhead == 1) and nprose == int(selected), f"bounded_markdown_edits:{source}")
        return "".join(lines).encode()

    def stage(self):
        self.changed = self.work[:8]
        revised = self.old_map["rows"].copy()
        for row in self.changed:
            self.phase = f"source variants:{row['work_id']}"
            check = {"position": row["position"], "work_id": row["work_id"], "before_row": row["old_row"],
                     "before_edition_id": row["edition_id"], "after_edition_id": row["new_id"],
                     "files": [], "links": [], "printed_guide_paths": []}
            for source in row["source_refs"]:
                old = source["path"]
                raw = self.open_ref(source)
                data = self.typst(row, old, raw, check) if old.endswith(".typ") else self.markdown(row, old, raw, check)
                new = self.copy_targets[old]
                self.raw_updates[old] = new, data
                self.outputs[new] = data
                check["files"].append({"before": source, "after": ref_of(new, data),
                                       "changed_lines": changed_lines(raw, data), "lines": len(raw.splitlines())})
            self.handoffs[row["position"]] = check
        expected_edges = [(r["work_id"], e) for r in self.work for e in r["diagnostic"]["current_guide_links"]]
        require([(e["reader"], {k:e[k] for k in ("line", "target", "work")}) for e in self.edges] == expected_edges
                and len(self.edges) == 20 and sum(e["rebound"] for e in self.edges) == 17
                and sum("prose_change" in c for c in self.handoffs.values()) == 5,
                "twenty_semantic_edges_and_five_prose_edits")
        for row in self.changed:
            self.phase = f"typed closure:{row['work_id']}"
            updated = {**row["old_row"]}
            for key in ("composition", "build_inputs", "coverage", "entrypoint"):
                updated[key] = self.rebase_ref(updated[key])
            self.handoffs[row["position"]]["after_row"] = updated
            revised[row["position"] - 1] = updated
        require(revised[8] == self.recovery["row"], "exact_recovery_row")
        return {**self.old_map, "previous": self.operand["previous_family_map"], "rows": revised}

    def verify_guide(self, row, check, current):
        ref = current["guide"]
        raw = self.open_ref(ref)
        lines = raw.decode().splitlines()
        pdfs = {p["destination"] for p in current["parts"]}
        audit = []
        for n, line in enumerate(lines, 1):
            require(line.count("](") == len(LINK.findall(line)), f"all_guide_hrefs:{ref['path']}:{n}")
            for label, literal in LINK.findall(line):
                url = urlsplit(literal)
                require(url.path and not url.scheme and not url.netloc, f"local_guide_href:{ref['path']}:{n}")
                target = resolve(row["new_stage"], url.path)
                if target in pdfs:
                    require(not self.path(target).exists(), f"future_destination_occupied:{target}")
                    status = {"status": "declared_future_pdf_destination"}
                else:
                    status = self.inspect_file(target)
                audit.append({"line": n, "label": label, "literal": literal, "target": target, **status})
        require(pdfs == {x["target"] for x in audit if x["status"] == "declared_future_pdf_destination"},
                f"guide_covers_each_part:{row['work_id']}")
        require(not re.search(r"<(?:a|img)[ \t]|^\s*\[[^\]]+\]:", raw.decode(), re.M),
                f"no_unchecked_html_or_reference_link:{ref['path']}")
        prose = [{"line": n, "target": route.rstrip("/")}
                 for n, line in enumerate(lines, 1) for route in CHECKOUT.findall(line)]
        if row["position"] == 9:
            require(prose == [{"line": item["line"], "target": item["literal_directory"]}
                              for item in row["diagnostic"]["literal_project_checkout_paths"]]
                    and all(item["target"] == row["new_pdf"] for item in prose), "exact_recovery_checkout_path")
            for item in prose:
                require(not self.path(item["target"]).exists(), "recovery_future_directory_observation")
                item["status"] = "declared_future_pdf_directory"
        else:
            require(not prose, f"no_stale_backticked_guide_checkout_route:{row['work_id']}")
        if row["position"] in self.operand["prose_positions"]:
            n = check["prose_change"]["line"]
            pdf_table = {r["target"] for r in audit if r["line"] < n and lines[r["line"] - 1].startswith("| ")}
            require(lines[n - 1] == check["prose_change"]["after"] and lines[n - 1].startswith(REPLACEMENT)
                    and pdfs <= pdf_table, f"part_table_prose_resolves:{row['work_id']}")
        check["local_guide_hrefs"], check["literal_project_checkout_paths"] = audit, prose

    def verify_work(self, row, map_row):
        position = row["position"]
        check = self.handoffs.get(position, {"position": position, "work_id": row["work_id"], "row": map_row})
        current = self.owner_read(map_row, row["new_ev"])
        if position == 9:
            before = self.recovery["installed_readback"]
            require({**current, "content": len(current["content"])} == before, "retained_recovery_owner_readback")
            old = self.open_ref(map_row["entrypoint"])
            nav, = [line for line in old.decode().splitlines(keepends=True) if line.startswith("#reading-navigation(")]
            _, evidence = self.printed_route(row, map_row["entrypoint"]["path"], nav, False)
            check["printed_guide_paths"] = [evidence]
            check["retained_recovery"] = self.prior["retained_recovery"]
        else:
            before = row["prior_check"]["after_owner"]
            require(current["bibliography"] == before["bibliography"]
                    and [x["labels"] for x in current["labels"]] == [x["labels"] for x in before["labels"]],
                    f"protected_bibliography_and_ordered_labels:{row['work_id']}")
            check["scientific_question_readback"] = self.verify_question(
                row, before["scientific_question"], current["scientific_question"])
            parts = current["parts"]
            require(len(parts) == len(before["parts"])
                    and all(all(a[k] == b[k] for k in ("position", "part_id", "title"))
                            and b["destination"] == self.rebased_path(a["destination"])
                            for a, b in zip(before["parts"], parts, strict=True)),
                    f"ordered_part_identity:{row['work_id']}")
            b = row["build"]
            before_current = editions.table_binding(row["build_inputs"], row["old_ev"])
            before_content = list(editions.indexed_rows(self.load(b["explanation"])["content_map"], before_current,
                                                       row_kind="content", key="unit_id",
                                                       subject=row["composition"], reads=self.reads))
            unit_ids = [(u["unit_id"], u["original"]) for u in current["content"]]
            require(unit_ids == [(u["unit_id"], u["original"]) for u in before_content]
                    and len(unit_ids) == before["content"], f"ordered_explanation_content:{row['work_id']}")
            check["content_originals_sha256"] = digest(encode(unit_ids))
            check["plan_units"] = self.unit_audit(row["old_row"], map_row)
            require(check["plan_units"]["ordered_unit_ids_sha256"] ==
                    row["prior_check"]["plan_units"]["ordered_unit_ids_sha256"], "retained_exact_plan_coverage")
            for link in check["links"]:
                if link["target"] not in {p["destination"] for p in parts}:
                    self.inspect_file(link["target"])
            for inv in current["labels"]:
                comp = records.composition(inv["composition"], self.reads)
                sources = [comp["entrypoint"], *comp["includes"], *comp["templates"]]
                require(self.macro in sources, f"composition_keeps_navigation_macro:{inv['composition']['path']}")
                for ref in sources:
                    if beneath(ref["path"], row["new_stage"]):
                        actual = {m[1].decode() for m in IMPORT.findall(self.open_ref(ref))}
                        require(actual <= {r["path"] for r in sources}, f"exact_import_closure:{ref['path']}")
            if position == 3:
                literal = f"{row['new_stage']}/reader-prerequisites.md"
                local = ref_of(literal, self.read(literal))
                require(current["prerequisites"] == before["prerequisites"]
                        and any(self.open_ref(p["source"]) == self.open_ref(local)
                                for p in current["prerequisites"])
                        and any(link["file"] == "guide.md" and link["target"] == literal for link in check["links"]),
                        "dynamics_prerequisite_same_bytes")
                check["literal_prerequisite"] = {"public": local, "typed": current["prerequisites"]}
        expected_parts = [part["destination"] for part in current["parts"]]
        require([r["destination"] for r in check["printed_guide_paths"] if "destination" in r] == expected_parts,
                f"printed_guide_paths_cover_ordered_parts:{row['work_id']}")
        self.verify_guide(row, check, current)
        check["installed_owner"] = {**current, "content": len(current["content"])}
        return check

    def write_outputs(self):
        for path, raw in sorted(self.outputs.items()):
            require(beneath(path, WORKER) or beneath(path, STAGE), f"write_fit:{path}")
            target = self.path(path, body=True)
            if target.exists():
                require(self.read_current(path) == raw, f"immutable_collision:{path}")
                continue
            target.parent.mkdir(parents=True, exist_ok=True)
            with open(os.open(target, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o644), "wb") as handle:
                handle.write(raw)
                handle.flush()
                os.fsync(handle.fileno())
            require(self.read_current(path) == raw, f"write_readback:{path}")

    def put(self, name, value):
        path = f"{WORKER}/{name}"
        raw = encode(value)
        require(len(raw) <= 250_000, f"task_evidence_limit:{path}")
        self.outputs[path] = raw
        return ref_of(path, raw)

    def handoff(self, family, checks):
        self.phase = "protected and qualified predecessor readback"
        preserved = {p: digest(raw) for p, raw in self.old_bytes.items()
                     if not (beneath(p, WORKER) or beneath(p, STAGE))}
        for p, sha in preserved.items():
            require(digest(self.read_current(p)) == sha, f"preserved_source_bytes:{p}")
        refs = []
        ordered = sorted(preserved.items())
        for i in range(0, len(ordered), 150):
            refs.append(self.put(f"checks/preserved-{i // 150 + 1:02d}.json", dict(ordered[i:i + 150])))
        check_refs = [self.put(f"checks/work-{p:02d}.json", checks[p]) for p in range(1, 10)]
        self.phase = "bound source-only handoff"
        map_ref = self.put("family-map.json", family)
        evidence = self.put("source-findings.json", {
            "binding": BINDING, "revision": REVISION, "canonical_sha256": TASK_SHA, "baseline": BASELINE,
            "admitted_scope": WORKER, "mode": "fill-only guide navigation",
            "family_map": map_ref, "format": self.format, "bound_operands": self.operands,
            "prior_qualified_source_findings": self.prior_report,
            "retained_recovery": self.prior["retained_recovery"], "retained_v2_preflight": self.retained_v2,
            "prior_qualified_printed_paths": self.diagnostic["printed_text_paths"],
            "protected_family_and_aliases": self.live, "work_checks": check_refs,
            "preserved_direct_files": len(preserved), "preserved_direct_refs": refs,
            "retained_distinct_exact_external_refs": len(self.external_refs),
            "retained_opaque_refs_unopened": sorted(self.opaque_refs),
            "typed_record_count": len(self.rebased), "span_checks": dict(self.span_counts),
            "semantic_edges": self.edges, "guide_href_count": sum(len(c["local_guide_hrefs"]) for c in checks.values()),
            "distinct_future_pdf_count": len({r["destination"] for c in checks.values()
                                              for r in c["printed_guide_paths"] if "destination" in r}),
            "source_owner_operations": ["records_v2.composition", "edition_records.inspect_explanation",
                                        "edition_records._part_scope", "edition_records.indexed_rows",
                                        "native_delivery.label_inventory"],
            "prior_graph_operand_refs": [self.context[p] for p in ("navigation-rebase.py", "prepare-layout-successors.py")],
            "native_edition_status": "Source-only. The eight changed works require current qualified builds and page review.",
        })
        require(digest(self.read_current(TASK)) == TASK_SHA, "canonical_binding_changed_before_handoff")
        self.write_outputs()
        return map_ref, evidence, check_refs


_graph = None
_family = None


def check_work(i):
    return _graph.verify_work(_graph.work[i - 1], _family["rows"][i - 1])


def main():
    global _graph, _family
    task, own = accepted()
    direct = Direct()
    direct.reads, direct.old_bytes = own["fit"]["reads"], {}
    context = {Path(r["path"]).name: r for r in own["context"]}
    namespace = {"editions": editions, "records": records, "native": native, "require": require, "json": json,
                 "digest": digest, "encode": encode, "make_ref": ref_of, "beneath": beneath}
    rebase = load_methods(direct, context["navigation-rebase.py"], "Rebase",
                          {"rebased_path", "rebase_ref", "transform"}, namespace)
    verify = load_methods(direct, context["prepare-layout-successors.py"], "Successors",
                          {"owner_read", "unit_audit", "verify_question"}, namespace)
    graph = type("VersionedGuideGraph", (GuideGraph, rebase, verify), {})()
    graph.phase = "released source graph"
    try:
        graph.configure(task, own)
        graph.old_bytes.update(direct.old_bytes)
        _family = graph.stage()
        print(json.dumps({"source_plan_file_count": len(graph.outputs), "spans": dict(graph.span_counts),
                          "edition_ids": {r["work_id"]: r["new_id"] for r in graph.work}}), flush=True)
        if sys.argv[1:] == ["inspect"]:
            return
        require(sys.argv[1:] == ["write-and-verify"], "selected_operation")
        graph.phase = "versioned source writes"
        require(digest(graph.read_current(TASK)) == TASK_SHA, "canonical_binding_changed_before_writes")
        for path, data in graph.outputs.items():
            if graph.path(path).exists():
                require(graph.read_current(path) == data, f"planned_immutable_collision:{path}")
        graph.write_outputs()
        _graph = graph
        checks = {}
        with ProcessPoolExecutor(max_workers=3, mp_context=get_context("fork")) as pool:
            futures = {pool.submit(check_work, i): i for i in range(1, 10)}
            for future in as_completed(futures):
                i = futures[future]
                graph.phase = f"installed source and guide check:{i:02d}"
                checks[i] = future.result()
                print(f"{graph.phase} passed", flush=True)
        map_ref, evidence, work_refs = graph.handoff(_family, checks)
        print(json.dumps({"map": map_ref, "findings": evidence, "checks": work_refs}), flush=True)
    except (OSError, ValueError) as exc:
        raise SystemExit(f"{graph.phase}: {exc}") from exc


if __name__ == "__main__":
    main()
