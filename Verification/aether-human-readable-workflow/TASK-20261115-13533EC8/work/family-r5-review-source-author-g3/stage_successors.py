"""Produce the seven r5 source successors from their exact admitted operands."""

from collections import Counter
from dataclasses import dataclass
from hashlib import sha256
import json
from pathlib import Path
import posixpath
import re
import sys
from urllib.parse import urlsplit

from scientific_edits import EDITS, LIMITS

sys.path.insert(0, str(Path.cwd() / "tools/physics"))
import edition_records as editions
from source_records import ROOT, admitted_scope, local_path, safe_relative

AREA = "Verification/aether-human-readable-workflow/TASK-20261115-13533EC8"
ASSIGNMENT = "family-r5-review-source-author-g3"
RELEASE = {
    "path": f"{AREA}/manager/g3-r5-source-author-native-release.json",
    "sha256": "a00cd3b2ae06d98c21b9ed8b4de60abb864e8efaed48157c0a49348665cf5dc0",
}
WORK = f"{AREA}/work/{ASSIGNMENT}"
EDITABLE = "aether-flow-ontology/publication/human-readable-r2-g2/task-space/r5-corrections-g3"
POSITIONS = (1, 4, 5, 6, 7, 8, 9)
CARRIED = (2, 3)
IMPORT = re.compile(r'(#(?:import|include) ")([^"]+)(")')
FRAGMENTS = re.compile(r'\("([^"]+)", "([^"]+)", "([^"]+/guide\.md)"\)')
NEIGHBOR = re.compile(r'(previous|next): "(part-\d{4}\.pdf)"')
LINK = re.compile(r"\[([^\[\]\r\n]+)\]\(([^()\r\n]+)\)")
CITATION = re.compile(r'@([A-Za-z][A-Za-z0-9_:.+-]*)|#cite\(<([^>]+)>')
KEEP = {
    "before", "predecessor_edition", "previous", "previous_coverage", "previous_stage_row",
    "retained_edition", "retained_editions", "historical_formal_selection_unopened", "exact_prior_support",
}


def require(condition, detail):
    if not condition:
        raise ValueError(detail)


def under(path, base):
    return path == base or path.startswith(base + "/")


def digest(data):
    return sha256(data).hexdigest()


def encode(value):
    return (json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True) + "\n").encode()


def ref(path, data):
    return {"path": path, "sha256": digest(data)}


def raw(path):
    return local_path(ROOT / safe_relative(path), regular=True).read_bytes()


def exact(item):
    data = raw(item["path"])
    require(digest(data) == item["sha256"], f"Changed exact input {item}")
    return data


def admission():
    release = json.loads(exact(RELEASE))
    binding = release["binding"]
    require(binding["task_path"] == release["task"]["path"], "Exact Task path")
    task = json.loads(exact(release["task"]))
    orch = task["orchestration"]
    a = orch["assignments"][ASSIGNMENT]
    require((task["revision"], task["status"], orch["stage"], orch["execution_id"], orch["generation"]) ==
            (2388, "open", "active", binding["execution"], binding["generation"]), "Current Task field binding")
    require((a["native_id"], a["state"], a["baseline"], a["round"], a["generation"]) ==
            (binding["actor"], "active", release["baseline"], release["round"], binding["generation"]),
            "Admitted native author")
    require(a["native_receipt"]["result"]["task_name"] == binding["actor"] and a["role_reads"] and
            a["fit"]["writes"] == release["writes"] == [WORK, EDITABLE] and
            any(under(RELEASE["path"], read) for read in a["fit"]["reads"]), "Exact release fit")
    return release, task["task_id"], a


def write_exact(path, data):
    require(path != WORK and path != EDITABLE and any(under(path, p) for p in (WORK, EDITABLE)), f"Write outside fit {path}")
    output = local_path(ROOT / safe_relative(path))
    output.parent.mkdir(parents=True, exist_ok=True)
    try:
        with output.open("xb") as stream:
            stream.write(data)
    except FileExistsError:
        require(data == raw(path), f"Staged collision {path}")
    return ref(path, data)


def resolve(parent, target):
    return safe_relative(posixpath.normpath(posixpath.join(parent, target))).as_posix()


def relative(parent, target):
    value = posixpath.relpath(target, parent)
    require(resolve(parent, value) == target, f"Unresolved relative target {target}")
    return value


@dataclass(frozen=True)
class Work:
    row: dict
    build: dict
    old_stage: str
    new_stage: str
    old_records: str
    new_records: str
    old_pdf: str
    new_pdf: str
    edition: str

    @property
    def position(self):
        return self.row["position"]

    @property
    def name(self):
        return self.row["work_id"]


class Successors:
    def __init__(self):
        self.release, self.task, self.assignment = admission()
        self.fit = self.assignment["fit"]["reads"]
        self.originals = {}
        self.outputs = {}
        self.paths = {}
        self.editions = {}
        self.work = {}
        self.rebound = {}
        self.in_progress = set()
        self.routes = []
        self.navigation = []
        self.changes = []
        self.coverage = []
        self.local_companions = {}
        self.current_pdf = set()
        self.context = {Path(r["path"]).name: r for r in self.assignment["context"]}
        self.previous_ref = self.release["previous_source_map"]
        self.previous = self.load(self.previous_ref)
        self.issue_ref = self.release["issue_packet"]
        self.issues = self.load(self.issue_ref)
        self.prior_corrections = self.context["correction-index.json"]
        self.prior_attribution = self.context["attribution-index.json"]
        self.paired = self.load(self.issues["paired_review_disposition"])
        self.readback = self.load(self.issues["same_class_reopening"])
        self.prior_attr = self.load(self.prior_attribution)
        self.public = self.issues["protection"]["published_predecessor"]
        self.read(self.public)
        require(self.previous_ref == self.issues["previous_exact_source_map"] and
                self.previous["predecessor_family"] == self.public == self.paired["published_predecessor"] and
                self.issues["approved_plan"] == self.previous["plan"], "Bound previous family and adopted plan")
        require(list(range(1, 10)) == [r["position"] for r in self.previous["rows"]], "Exact family ordering")
        require(list(POSITIONS) == self.release["affected_positions"] ==
                [r["position"] for r in self.issues["affected_current_handoffs"]], "Exact seven scoped successors")
        require(list(CARRIED) == self.release["carried_positions"] == self.issues["protection"]["unchanged_source_positions"],
                "Exact carried positions")
        for item in self.assignment["context"]:
            self.read(item)
        programs = [f"{WORK}/{name}" for name in ("scientific_edits.py", "stage_successors.py")]
        program_refs = [ref(p, raw(p)) for p in programs]
        for ordered in self.issues["affected_current_handoffs"]:
            position = ordered["position"]
            row = self.previous["rows"][position - 1]
            build = self.load(row["build_inputs"])
            require(row["build_inputs"] == ordered["source_handoff"] and build["guide"] == ordered["guide"] and
                    build["edition_id"] == ordered["current_edition"] and row["work_id"] == ordered["work_id"] ==
                    build["work_id"], f"Exact selected handoff at {position}")
            require(row["entrypoint"] == self.load(row["composition"])["entrypoint"] and
                    row["composition"] == build["logical_composition"], f"Exact logical composition at {position}")
            for selected in ordered["same_work_sources"]:
                self.read(selected)
            edition = digest(encode({
                "assignment": ASSIGNMENT, "baseline": self.release["baseline"], "predecessor": row["build_inputs"],
                "issues": self.issue_ref, "programs": program_refs,
            }))[:32]
            name = row["work_id"]
            work = Work(row, build,
                        str(Path(build["guide"]["path"]).parent), f"{EDITABLE}/{name}/{edition}",
                        str(Path(row["build_inputs"]["path"]).parent), f"{WORK}/works/{name}/{edition}",
                        editions.package_root("manuscript", name, build["edition_id"]),
                        editions.package_root("manuscript", name, edition), edition)
            require(work.old_stage == ordered["previous_editable_root"] and
                    work.old_records == ordered["previous_records_root"], f"Bound input roots {position}")
            self.work[position] = work
            self.paths.update({work.old_stage: work.new_stage, work.old_records: work.new_records, work.old_pdf: work.new_pdf})
            self.editions[build["edition_id"]] = edition

    def may_read(self, path):
        return any(under(path, r) for r in self.fit)

    def read_path(self, path):
        require(self.may_read(path), f"Unadmitted exact operand {path}")
        if path not in self.originals:
            self.originals[path] = raw(path)
        return self.originals[path]

    def read(self, item):
        path = item["path"]
        data = self.outputs[path] if path in self.outputs else self.read_path(path)
        require(ref(path, data) == item, f"Exact input mismatch {item}")
        return data

    def load(self, item):
        return json.loads(self.read(item))

    def mapped(self, path):
        for before, after in self.paths.items():
            if under(path, before):
                return after + path[len(before):]
        return path

    def stage(self, path, data):
        require(any(under(path, scope) and path != scope for scope in (WORK, EDITABLE)), f"Stage outside fit {path}")
        require(path not in self.outputs or self.outputs[path] == data, f"Competing bytes {path}")
        self.outputs[path] = data
        return ref(path, data)

    def evidence(self, leaf, record):
        return self.stage(f"{WORK}/{leaf}", encode(record))

    def span(self, item, first, last):
        lines = self.read(item).splitlines(keepends=True)
        require(1 <= first <= last <= len(lines), f"Bad span {item['path']}:{first}-{last}")
        return {"source": item, "start_line": first, "end_line": last,
                "span_sha256": digest(b"".join(lines[first - 1:last]))}

    def change(self, group, work, before, after, line):
        self.changes.append({"group": group, "position": work.position, "work_id": work.name,
                             "before": self.span(before, line, line), "after": self.span(after, line, line)})

    def typst(self, w, path, source):
        to = self.mapped(path)
        old = ref(path, source)
        lines = source.decode().splitlines(keepends=True)
        edited = []
        for (position, leaf, line), (group, prefix, update) in EDITS.items():
            if (position, leaf) != (w.position, Path(path).name):
                continue
            before = lines[line - 1].removesuffix("\n")
            require(before.startswith(prefix), f"Exact edit preimage {path}:{line}")
            after = update(before)
            require(before != after and "\n" not in after, f"Local line replacement {path}:{line}")
            lines[line - 1] = after + "\n"
            edited.append((group, line))

        def rebase(match):
            prefix, literal, suffix = match.groups()
            if literal.startswith("@"):
                return match.group()
            private = literal.startswith("/")
            origin = str(Path(path).parent)
            destination = str(Path(to).parent)
            before = literal[1:] if private else resolve(origin, literal)
            after = self.mapped(before)
            return prefix + ("/" + after if private else relative(destination, after)) + suffix

        for i, line in enumerate(lines):
            after = IMPORT.sub(rebase, line)
            if line.startswith("#reading-navigation("):
                intro = f'#reading-navigation("{w.build["edition_id"]}", "{w.name}", '
                fragments = FRAGMENTS.search(line)
                require(line.startswith(intro) and fragments is not None, f"Current printed guide binding {path}")
                before = resolve(w.old_pdf, "".join(fragments.groups()))
                require(before == w.build["guide"]["path"], f"Prior printed guide {path}")
                destination = self.mapped(before)
                href = relative(w.new_pdf, destination)
                split = (len(href) + 2) // 3
                chunks = [href[i:i + split] for i in range(0, len(href), split)]
                require(len(chunks) == 3 and max(map(len, chunks)) <= 56, f"Printable route {path}")
                neighbors = NEIGHBOR.findall(line)
                after = (after.replace(fragments.group(), "(" + ", ".join(map(json.dumps, chunks)) + ")", 1)
                         .replace(intro, f'#reading-navigation("{w.edition}", "{w.name}", ', 1))
                require(NEIGHBOR.findall(after) == neighbors, "Existing ordered neighbors")
                self.navigation.append({"position": w.position, "source": to, "previous_source": path,
                                        "line": i + 1, "before": before, "after": destination, "from_pdf": w.new_pdf,
                                        "fragments": chunks, "neighbors": neighbors})
            lines[i] = after
        new = "".join(lines).encode()
        require(len(new.splitlines()) == len(source.splitlines()), f"Line coordinates preserved {path}")
        require(Counter(CITATION.findall(source.decode())) == Counter(CITATION.findall(new.decode())),
                f"Preserved citations {path}")
        current = self.stage(to, new)
        for group, line in edited:
            self.change(group, w, old, current, line)

    def markdown(self, w, path, source):
        guide = path == w.build["guide"]["path"]
        to = self.mapped(path)
        origin = str(Path(path).parent)
        destination = str(Path(to).parent)

        def route(label, old, before, after, tail=""):
            current = relative(destination, after) + tail
            self.routes.append({"position": w.position, "source": to, "previous_source": path, "guide": guide,
                                "label": label, "before": before, "target": after, "previous_href": old, "href": current})
            return f"[{label}]({current})"

        def link(match):
            label, href = match.groups()
            parts = urlsplit(href)
            if parts.scheme or parts.netloc or not parts.path:
                return match.group()
            before = resolve(origin, parts.path)
            # A retained source/companion remains bound to its historical bytes.
            historical = any(mark in label.lower() for mark in ("preceding", "retained", "predecessor", "earlier", "archived"))
            after = before if historical else self.mapped(before)
            return route(label, href, before, after, href[len(parts.path):])

        lines = LINK.sub(link, source.decode()).splitlines(keepends=True)
        old = w.build["edition_id"]
        if guide:
            require(lines[2].count(old) == 1, f"Exact current guide header {path}")
            lines[2] = lines[2].replace(old, w.edition, 1)
            lines = [line.replace(w.old_pdf + "/", w.new_pdf + "/") for line in lines]
            if w.position == 7:
                link_text = route("Argument and evidence for this edition", None, None, f"{w.new_stage}/argument-evidence.md")
                lines.extend(["\n", link_text + "\n"])
        elif w.position == 7 and Path(path).name == "argument-evidence.md":
            previous_header = "3367e63f511c5706787e1bfdc4c3be59"
            require(lines[2].count(previous_header) == 1, "Exact Foundations companion header")
            previous = route("Preceding companion", None, None, path)
            lines[2] = (f"Work `{w.name}`. Edition `{w.edition}`. {previous} in source edition `{old}` "
                        f"keeps its original `{previous_header}` header and SHA-256 `{digest(source)}`.\n")
            self.local_companions[path] = previous_header
        elif Path(path).name in ("projector-evidence.md", "technical-evidence.md") and old in lines[2]:
            require(lines[2].count(old) == 1, f"Exact active companion edition header {path}")
            previous = route("Immediate preceding route", None, None, path)
            lines[2] = (lines[2].rstrip("\n").replace(old, w.edition, 1)
                        + f" {previous} identifies edition `{old}` at SHA-256 `{digest(source)}`.\n")
            spans = re.findall(r"carries the original evidence edition `([0-9a-f]{32})`", lines[2])
            require(len(spans) == 1, f"Exact retained evidence provenance {path}")
            self.local_companions[path] = spans[0]
        current = self.stage(to, "".join(lines).encode())
        if w.position == 7 and Path(path).name == "argument-evidence.md":
            self.change("foundations-companion-edition", w, ref(path, source), current, 3)

    def rebind(self, old):
        path = old["path"]
        target = self.mapped(path)
        if target == path:
            return old
        key = (path, old["sha256"])
        if key in self.rebound:
            return self.rebound[key]
        original = self.read(old)
        if target in self.outputs:
            result = ref(target, self.outputs[target])
        else:
            require(path.endswith(".json") and key not in self.in_progress, f"Unstaged editable input or reference cycle {path}")
            self.in_progress.add(key)
            value = self.transform(json.loads(original))
            if any(w.row["coverage"] == old for w in self.work.values()):
                value.update(assignment=ASSIGNMENT, baseline=self.release["baseline"], previous_coverage=old,
                             native_actor=self.release["binding"]["actor"], rendered_label_query_pending=True,
                             source_mode="Corrections to selected scientific source, companion attribution and edition navigation",
                             reason="Address exact round-five findings and bind current reader routes")
            result = self.stage(target, encode(value))
            self.in_progress.remove(key)
        self.rebound[key] = result
        return result

    def transform(self, value):
        if isinstance(value, dict):
            if set(value) == {"path", "sha256"}:
                return self.rebind(value)
            result = {k: v if k in KEEP or k.startswith(("original", "prior_")) else self.transform(v)
                      for k, v in value.items()}
            if {"source", "start_line", "end_line", "span_sha256"}.issubset(value) and result["source"] != value["source"]:
                first, last = value["start_line"], value["end_line"]
                require(self.span(value["source"], first, last)["span_sha256"] == value["span_sha256"],
                        f"Observed exact prior span {value['source']['path']}:{first}-{last}")
                result["span_sha256"] = self.span(result["source"], first, last)["span_sha256"]
            return result
        if isinstance(value, list):
            return [self.transform(v) for v in value]
        if isinstance(value, str):
            return self.editions.get(value, self.mapped(value))
        return value

    def cover(self, old, new):
        before, after = self.load(old["coverage"]), self.load(new["coverage"])
        require(before["total_dispositions"] == after["total_dispositions"], "Exact prior coverage counts")
        changed = 0
        count = 0
        retained = 0
        for a, b in zip(before["exact_unit_shards"], after["exact_unit_shards"], strict=True):
            for x, y in zip(self.load(a)["rows"], self.load(b)["rows"], strict=True):
                require(all(x[k] == y[k] for k in ("unit_id", "before", "disposition", "kind", "citations", "label_tokens")),
                        f"Preserved original unit {x['unit_id']}")
                count += 1
                for left, right in zip(x["after"], y["after"], strict=True):
                    start, end = right["start_line"], right["end_line"]
                    require((left["start_line"], left["end_line"]) == (start, end), "Preserved line coordinates")
                    path = right["source"]["path"]
                    if path not in self.outputs and not self.may_read(path):
                        require(left == right, f"Unadmitted changed span {path}")
                        retained += 1
                        continue
                    require(self.span(right["source"], start, end) == right, f"Checked destination span {x['unit_id']}")
                    changed += right["span_sha256"] != left["span_sha256"]
        require(count == sum(before["total_dispositions"].values()), "Full ordered original-unit coverage")
        self.coverage.append({"position": old["position"], "units": count, "changed_destination_spans": changed,
                              "historical_spans_carried": retained, "before": old["coverage"], "after": new["coverage"]})

    def correction_index(self, family_ref, attr_ref):
        rows = []
        for g in self.issues["groups"]:
            group = g["group"]
            first, fidelity = g["original_first_findings"], g["fidelity_findings"]
            for finding in first + fidelity:
                self.read(finding)
            edits = [x for x in self.changes if x["group"] == group]
            require(edits, f"Exact targeted correction {group}")
            for entry in edits:
                after = entry["after"]
                index = after["start_line"] - 1
                entry["corrected_text"] = self.read(after["source"]).decode().splitlines()[index]
            occurrences = []
            for case in g["exact_affected_spans"]:
                first_line, last_line = case["start_line"], case["end_line"]
                require(self.span(case["source"], first_line, last_line) == case, f"Exact issue span {group}")
                current = self.rebind(case["source"])
                require(current != case["source"], f"Versioned issue span {group}")
                if case["source"]["path"].endswith("/part-0004-material.typ") and group == "geometry-monopole-premise":
                    require(self.read(current).decode().splitlines()[589].startswith("Uniform spatial derivative bounds"),
                            "Reopened Comprehensive positive-mass claim note")
                occurrences.append({"before": case, "after": self.span(current, first_line, last_line)})
            retained = []
            for operand in g["existing_comparison_or_retained_spans"]:
                a, b = operand["start_line"], operand["end_line"]
                require(self.span(operand["source"], a, b) == operand, f"Preserved comparison span {group}")
                current = self.rebind(operand["source"])
                fresh = self.span(current, a, b)
                reviewed_route = any(
                    edit["before"]["source"] == operand["source"] and a <= edit["before"]["start_line"] <= b
                    for edit in edits
                )
                require(fresh["span_sha256"] == operand["span_sha256"] or reviewed_route,
                        f"Exact comparator content or an explicit affected claim-note edit {group}")
                retained.append({"before": operand, "after": fresh})
            note = self.evidence(f"notes/{group}.json", {
                "group": group, "source_map": family_ref, "original_first_findings": first, "fidelity_findings": fidelity,
                "exact_edits": edits, "affected_occurrences": occurrences, "retained_comparisons": retained,
                "scientific_limit": LIMITS[group],
            })
            rows.append({"group": group, "status": "resolved_in_current_source",
                         "findings": first + fidelity, "notes": [note]})
        return self.evidence("correction-index.json", {
            "task": self.task, "assignment": ASSIGNMENT, "baseline": self.release["baseline"],
            "previous_source_map": self.previous_ref, "source_map": family_ref, "issue_packet": self.issue_ref,
            "issues": rows, "attribution": attr_ref, "source_edit_count": len(self.changes),
            "preserved_prior_evidence": [self.prior_corrections, self.issues["paired_review_disposition"],
                                         self.issues["same_class_reopening"]],
            "scientific_edit_mode": "Targeted review corrections and bounded supporting calculations",
        })

    def attribution_index(self, family_ref):
        versioned = []
        retained = list(self.prior_attr["retained_support"])
        for old_path, edition in sorted(self.local_companions.items()):
            w = next(w for w in self.work.values() if under(old_path, w.old_stage))
            before = ref(old_path, self.originals[old_path])
            to = self.mapped(old_path)
            edge = [r for r in self.routes if r["guide"] and r["target"] == to and r["position"] == w.position]
            require(len(edge) == 1, f"Exact active companion guide route {to}")
            historical = next((r for r in self.prior_attr["versioned_routes"] if r["position"] == w.position), None)
            if historical is None:
                historical = next(r for r in retained if r["before"] == before)
            route = {"current_guide_link": Path(to).name, "logical_composition": False,
                     "part_input": False, "typed_companion": False}
            versioned.append({"work": w.name, "position": w.position, "before": before, "after": ref(to, self.outputs[to]),
                              "guide_edge": edge[0], "new_delivery_edition": w.edition, "route": route,
                              "retained_evidence_edition": edition, "historical_provenance": historical})
            if not any(r["before"] == before for r in retained):
                retained.append({"work": w.name, "before": before,
                                 "current_route": {**route, "current_guide_link": None},
                                 "disposition": "preserve_prior_guide_provenance",
                                 "retained_origin_edition": w.build["edition_id"], "prior_route": historical})
        require({r["position"] for r in versioned} == {1, 4, 5, 6, 7, 8}, "Active companion routes")
        return self.evidence("attribution-index.json", {
            "source": self.prior_attribution, "source_map": family_ref, "versioned_routes": versioned,
            "retained_support": retained,
        })

    def route_inventory(self, family_ref):
        for route in self.routes:
            path = route["source"]
            dest = route["target"]
            require(resolve(str(Path(path).parent), urlsplit(route["href"]).path) == dest, f"Exact route {path}")
            if dest in self.outputs:
                route["readback"] = ref(dest, self.outputs[dest])
            elif dest in self.current_pdf:
                route["readback"] = "Declared current PDF destination pending native build"
            elif self.may_read(dest):
                route["readback"] = ref(dest, self.read_path(dest))
            else:
                require(dest == route["before"], f"Unadmitted required successor route {dest}")
                route["readback"] = "Exact retained historical destination outside the assigned read scope"
        for item in self.issues["affected_current_handoffs"]:
            for edge in item["current_cross_work_guides"]:
                self.read(edge["from"])
                self.read(edge["leaf"])
                at = edge["dependent"]
                after = self.mapped(edge["leaf"]["path"])
                path = self.work[at].new_stage + "/guide.md"
                require(any(r["source"] == path and r["label"] == edge["label"] and r["target"] == after and
                            r["previous_href"] == edge["link"] for r in self.routes), f"Rebound current cross-work path {edge}")
        require(len(self.navigation) == 11, "Four physical volume parts, the logical composition, and six standalone routes")
        for nav in self.navigation:
            require(resolve(nav["from_pdf"], "".join(nav["fragments"])) == nav["after"], "Resolved printed guide route")
            require(nav["after"] in self.outputs, "Staged printed guide destination")
            nav["guide"] = ref(nav["after"], self.outputs[nav["after"]])
            nav["source_ref"] = ref(nav["source"], self.outputs[nav["source"]])
            for _, leaf in nav["neighbors"]:
                require(resolve(nav["from_pdf"], leaf) in self.current_pdf, "Declared adjacent part")
        return self.evidence("route-inventory.json", {"source_map": family_ref, "routes": self.routes,
                                                      "printed_navigation": self.navigation})

    def prepare(self):
        for w in self.work.values():
            require(self.may_read(w.old_stage), f"Admitted editable preimage {w.old_stage}")
            for file in sorted((ROOT / w.old_stage).glob("*")):
                if file.suffix in (".typ", ".md"):
                    p = file.relative_to(ROOT).as_posix()
                    source = self.read_path(p)
                    (self.typst if p.endswith(".typ") else self.markdown)(w, p, source)
        require(len(self.changes) == len(EDITS) + 1, "Every exact source edit was applied")
        rows = []
        carried = []
        for row in self.previous["rows"]:
            if row["position"] in CARRIED:
                selected = self.context[f"g3-r5-exact-retained-work-{row['position']:02d}-r2374.json"]
                receipt = self.load(selected)
                require(receipt["exact_source_row"] == row and receipt["previous_source_map"] == self.previous_ref,
                        "Exact carried-work source row and selected map")
                for k in ("entrypoint", "composition", "coverage", "build_inputs"):
                    self.read(row[k])
                rows.append(row)
                carried.append(selected)
                continue
            now = {k: self.rebind(v) if k in ("entrypoint", "composition", "coverage", "build_inputs") else v
                   for k, v in row.items()}
            self.cover(row, now)
            rows.append(now)
            build = self.load(now["build_inputs"])
            table = self.load(build["parts"])
            require(table["count"] == (4 if row["position"] == 1 else 1), "Original number of physical parts")
            pdf = self.work[row["position"]].new_pdf
            self.current_pdf.update(f"{pdf}/{editions.part_identifier(i)}.pdf" for i in range(1, table["count"] + 1))
        require(all(rows[i - 1] == self.previous["rows"][i - 1] for i in CARRIED), "Byte-equivalent exact carried rows")
        family_ref = self.evidence("family-map.json", {**self.previous, "previous": self.previous_ref, "rows": rows})
        routes = self.route_inventory(family_ref)
        attribution = self.attribution_index(family_ref)
        corrections = self.correction_index(family_ref, attribution)
        self.evidence("staging-checks.json", {
            "family_map": family_ref, "attribution": attribution, "corrections": corrections, "route_inventory": routes,
            "coverage": self.coverage, "carried_positions": list(CARRIED), "carried_evidence": carried,
            "previous_source_map": self.previous_ref, "issue_packet": self.issue_ref,
            "staged_work_positions": list(POSITIONS), "staged_files_before_receipt": len(self.outputs),
        })
        return family_ref


def main():
    s = Successors()
    for checkpoint in ("start", "shared-interface", "candidate"):
        receipt = json.loads(raw(f"{WORK}/board-before-{checkpoint}.json"))
        require(receipt["checkpoint"] == checkpoint and receipt["task"] == s.release["task"] and
                receipt["task_sha256_after"] == s.release["task"]["sha256"] and
                receipt["board"]["remaining"] == receipt["board"]["total"] == 0, "Current collaboration checkpoint")
    family = s.prepare()
    print(json.dumps({"family": family, "edits": len(s.changes), "files": len(s.outputs), "links": len(s.routes),
                      "covered_units": [x["units"] for x in s.coverage]}, ensure_ascii=False), flush=True)
    if sys.argv[1:] == ["--write"]:
        require(admitted_scope(s.release["binding"]) == ROOT / WORK, "Current source-owner write grant")
        admission()
        for path, data in s.originals.items():
            require(data == raw(path), f"Preimage changed {path}")
        for path, data in s.outputs.items():
            write_exact(path, data)
        admission()
        for path, data in s.originals.items():
            require(data == raw(path), f"Preimage changed after source writes {path}")
    else:
        require(not sys.argv[1:], "Pass --write for admitted staging")


if __name__ == "__main__":
    main()
